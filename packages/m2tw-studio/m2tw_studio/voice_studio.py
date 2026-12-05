"""Offline-first Multi-Language AI Voice Studio for M2TW mod voice packs.

Loads the 136-vocal semantic manifest (``voice_semantics.json``), abstracts
offline-first TTS engines (``piper`` -> ``kokoro`` -> ``edge-tts`` ->
deterministic pure-Python PCM ``.wav`` synthesizer fallback), and generates
M2TW-compatible ``.wav`` assets plus ``export_descr_sounds_units_voice.txt``
accent/class/vocal/event blocks.
"""

from __future__ import annotations

import hashlib
import importlib.util
import io
import json
import math
import shutil
import struct
import subprocess
import sys
import wave
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Sequence

from m2tw_indexer.voice_semantics import DEFAULT_MANIFEST_PATH, VOICE_SEMANTIC_TABLE

ENGINE_PRIORITY: tuple[str, ...] = ("piper", "kokoro", "edge-tts", "synth")
VALID_GENDERS: frozenset[str] = frozenset({"male", "female", "neutral"})
DEFAULT_SAMPLE_RATE = 22050
DEFAULT_VOICE_FOLDER = "data/sounds/Voice/Human/Localized/Battle_Map"

CULTURE_ACCENT_PRESETS: dict[str, dict[str, Any]] = {
    "northern_european": {
        "default_accent": "English",
        "accents": ["English", "Scottish", "French", "German"],
        "default_language": "en",
    },
    "southern_european": {
        "default_accent": "Mediterranean",
        "accents": ["Mediterranean"],
        "default_language": "en",
    },
    "eastern_european": {
        "default_accent": "East_European",
        "accents": ["East_European"],
        "default_language": "en",
    },
    "middle_eastern": {
        "default_accent": "Arabic",
        "accents": ["Arabic"],
        "default_language": "en",
    },
    "steppe": {
        "default_accent": "Mongolian",
        "accents": ["Mongolian"],
        "default_language": "zh-TW",
    },
}


@dataclass(frozen=True)
class VoicePackSpec:
    """Configuration for generating an M2TW unit voice pack."""

    culture: str = "northern_european"
    accent: str = "English"
    unit_classes: tuple[str, ...] = ("General",)
    gender: str = "male"
    pitch: float = 1.0
    language: str = "en"
    engine: str = "auto"
    vocal_keys: tuple[str, ...] | None = None
    variants_per_vocal: int = 1
    folder_rel: str = DEFAULT_VOICE_FOLDER
    model_path: str | None = None
    edge_voice: str | None = None
    custom_lines: dict[str, list[str]] = field(default_factory=dict)


def load_voice_semantics_manifest(manifest_path: Path | str | None = None) -> dict[str, Any]:
    """Load ``voice_semantics.json`` (136 vocals), falling back to ``VOICE_SEMANTIC_TABLE`` if absent."""
    target = Path(manifest_path) if manifest_path is not None else DEFAULT_MANIFEST_PATH
    if target.is_file():
        data = json.loads(target.read_text(encoding="utf-8"))
        if isinstance(data, dict) and "vocals" in data:
            return data

    # Fallback in isolated environments without m2ex-data-vault
    vocals = {
        key: {
            "vocal_key": key,
            **entry,
            "observed_accents": ["English"],
            "observed_classes": ["General", "Heavy", "Light"],
            "vanilla_sample_count": 2,
        }
        for key, entry in sorted(VOICE_SEMANTIC_TABLE.items())
    }
    return {
        "schema": "m2tw-voice-semantics/v1",
        "mod_id": "builtin@fallback",
        "vocal_count": len(vocals),
        "all_accents": [
            "Arabic",
            "East_European",
            "English",
            "French",
            "German",
            "Mediterranean",
            "Mongolian",
            "Scottish",
        ],
        "all_classes": ["General", "Heavy", "Light"],
        "vocals": vocals,
    }


def detect_available_engines() -> list[dict[str, Any]]:
    """Probe available TTS engines in offline-first priority order."""
    has_piper = shutil.which("piper") is not None
    has_kokoro = shutil.which("kokoro") is not None or importlib.util.find_spec("kokoro") is not None
    has_edge = shutil.which("edge-tts") is not None or importlib.util.find_spec("edge_tts") is not None

    return [
        {
            "id": "piper",
            "label": "Piper (Offline Local Neural TTS)",
            "offline": True,
            "available": has_piper,
            "priority": 1,
        },
        {
            "id": "kokoro",
            "label": "Kokoro (Offline Local Neural TTS)",
            "offline": True,
            "available": has_kokoro,
            "priority": 2,
        },
        {
            "id": "edge-tts",
            "label": "Edge-TTS (Optional Online Fallback)",
            "offline": False,
            "available": has_edge,
            "priority": 3,
        },
        {
            "id": "synth",
            "label": "Deterministic PCM Synthesizer (Built-in Offline)",
            "offline": True,
            "available": True,
            "priority": 4,
        },
    ]


def select_tts_engine(requested: str = "auto", *, allow_fallback: bool = True) -> str:
    """Select the highest-priority available TTS engine."""
    req = (requested or "auto").strip().lower()
    engines = {e["id"]: e for e in detect_available_engines()}

    if req == "auto":
        for name in ENGINE_PRIORITY:
            if engines[name]["available"]:
                return name
        return "synth"

    if req not in engines:
        raise ValueError(f"Unknown TTS engine {requested!r}; expected one of {list(ENGINE_PRIORITY) + ['auto']}")

    if engines[req]["available"]:
        return req
    if allow_fallback:
        for name in ENGINE_PRIORITY:
            if engines[name]["available"]:
                return name
        return "synth"
    raise RuntimeError(f"Requested TTS engine {req!r} is not installed/available")


def build_tts_command(
    engine: str,
    *,
    text: str,
    output_wav: Path | str,
    language: str = "en",
    gender: str = "male",
    pitch: float = 1.0,
    model_path: str | None = None,
    edge_voice: str | None = None,
) -> tuple[list[str], str | None]:
    """Build CLI command + optional stdin text for external TTS engines (``piper``, ``kokoro``, ``edge-tts``)."""
    out = str(output_wav)
    if engine == "piper":
        cmd = ["piper", "--output_file", out]
        if model_path:
            cmd.extend(["--model", model_path])
        return cmd, text

    if engine == "kokoro":
        cmd = ["kokoro", "--text", text, "--output", out, "--lang", language]
        if model_path:
            cmd.extend(["--model", model_path])
        return cmd, None

    if engine == "edge-tts":
        voice = edge_voice
        if not voice:
            if language.lower().startswith("zh"):
                voice = "zh-TW-YunJheNeural" if gender == "male" else "zh-TW-HsiaoChenNeural"
            else:
                voice = "en-GB-RyanNeural" if gender == "male" else "en-GB-SoniaNeural"
        pct = int(round((pitch - 1.0) * 50.0))
        pitch_arg = f"{pct:+d}Hz"
        cmd = [sys.executable, "-m", "edge_tts", "--voice", voice, "--text", text, "--pitch", pitch_arg, "--write-media", out]
        return cmd, None

    raise ValueError(f"Engine {engine!r} does not use an external CLI command")


def synthesize_pcm_wav_bytes(
    text: str,
    *,
    vocal_key: str = "Unit_Move",
    culture: str = "northern_european",
    accent: str = "English",
    gender: str = "male",
    pitch: float = 1.0,
    language: str = "en",
    sample_rate: int = DEFAULT_SAMPLE_RATE,
) -> bytes:
    """Deterministic pure-Python 16-bit mono PCM ``.wav`` synthesizer.

    Produces an M2TW-compatible RIFF/WAVE PCM file whose cadence, fundamental
    frequency, and harmonic profile are deterministically derived from the
    line text, vocal event, accent, gender, and pitch.
    """
    gender_norm = gender.strip().lower()
    if gender_norm not in VALID_GENDERS:
        raise ValueError(f"Invalid gender {gender!r}; expected one of {sorted(VALID_GENDERS)}")

    pitch_clamped = max(0.5, min(2.0, float(pitch)))
    base_hz = {"male": 118.0, "female": 210.0, "neutral": 160.0}[gender_norm] * pitch_clamped

    seed_bytes = hashlib.sha256(
        f"{vocal_key}|{culture}|{accent}|{language}|{text}".encode("utf-8")
    ).digest()

    # Derive 3..6 syllable-like bursts proportional to text length
    syllable_count = max(3, min(8, max(1, len(text.strip()) // 6)))
    syllable_dur = 0.14
    gap_dur = 0.03
    total_dur = syllable_count * (syllable_dur + gap_dur)
    total_frames = int(total_dur * sample_rate)

    frames = bytearray()
    for i in range(total_frames):
        t = i / sample_rate
        slot = int(t / (syllable_dur + gap_dur))
        local_t = t - slot * (syllable_dur + gap_dur)

        if local_t >= syllable_dur or slot >= syllable_count:
            sample_val = 0
        else:
            # Smooth attack/decay envelope per syllable
            norm_t = local_t / syllable_dur
            env = math.sin(math.pi * norm_t) ** 0.7
            semitone_shift = ((seed_bytes[slot % len(seed_bytes)] % 9) - 4) * 0.45
            freq = base_hz * (2.0 ** (semitone_shift / 12.0))
            # Subtle pitch contour fall on final syllable
            if slot == syllable_count - 1:
                freq *= 1.0 - 0.12 * norm_t
            sig = (
                0.62 * math.sin(2.0 * math.pi * freq * t)
                + 0.25 * math.sin(2.0 * math.pi * freq * 2.0 * t)
                + 0.13 * math.sin(2.0 * math.pi * freq * 3.0 * t)
            )
            sample_val = int(max(-32767, min(32767, sig * env * 22000.0)))

        frames.extend(struct.pack("<h", sample_val))

    buf = io.BytesIO()
    with wave.open(buf, "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(sample_rate)
        wf.writeframes(bytes(frames))
    return buf.getvalue()


def synthesize_line_to_wav(
    text: str,
    output_wav: Path | str,
    *,
    vocal_key: str = "Unit_Move",
    culture: str = "northern_european",
    accent: str = "English",
    gender: str = "male",
    pitch: float = 1.0,
    language: str = "en",
    engine: str = "auto",
    model_path: str | None = None,
    edge_voice: str | None = None,
    allow_fallback: bool = True,
) -> dict[str, Any]:
    """Synthesize a single voice line to a ``.wav`` file using the selected engine."""
    out_path = Path(output_wav)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    chosen = select_tts_engine(engine, allow_fallback=allow_fallback)

    if chosen != "synth":
        cmd, stdin_text = build_tts_command(
            chosen,
            text=text,
            output_wav=out_path,
            language=language,
            gender=gender,
            pitch=pitch,
            model_path=model_path,
            edge_voice=edge_voice,
        )
        try:
            res = subprocess.run(
                cmd,
                input=stdin_text.encode("utf-8") if stdin_text is not None else None,
                capture_output=True,
                timeout=30,
                check=False,
            )
            if res.returncode == 0 and out_path.is_file() and out_path.stat().st_size > 44:
                return {
                    "engine_used": chosen,
                    "fallback": False,
                    "wav_path": str(out_path),
                    "bytes": out_path.stat().st_size,
                }
        except Exception:  # noqa: BLE001
            if not allow_fallback:
                raise

    wav_bytes = synthesize_pcm_wav_bytes(
        text,
        vocal_key=vocal_key,
        culture=culture,
        accent=accent,
        gender=gender,
        pitch=pitch,
        language=language,
    )
    out_path.write_bytes(wav_bytes)
    return {
        "engine_used": "synth",
        "fallback": chosen != "synth",
        "wav_path": str(out_path),
        "bytes": len(wav_bytes),
    }


def _pick_templates_for_vocal(
    entry: dict[str, Any],
    *,
    language: str,
    variants: int,
    custom_lines: dict[str, list[str]] | None = None,
) -> list[str]:
    vkey = entry["vocal_key"]
    if custom_lines and vkey in custom_lines and custom_lines[vkey]:
        pool = [str(x).strip() for x in custom_lines[vkey] if str(x).strip()]
    elif language.lower().startswith("zh"):
        pool = list(entry.get("zh_tw_templates") or entry.get("en_templates") or [vkey])
    else:
        pool = list(entry.get("en_templates") or entry.get("zh_tw_templates") or [vkey])

    count = max(1, variants)
    if len(pool) >= count:
        return pool[:count]
    return [pool[i % len(pool)] for i in range(count)]


def render_units_voice_txt(
    accent: str,
    unit_classes: Sequence[str],
    vocal_samples: dict[str, Any],
    *,
    folder_rel: str = DEFAULT_VOICE_FOLDER,
    bank_name: str = "unit_voice",
) -> str:
    """Render an M2TW ``export_descr_sounds_units_voice.txt`` block for accent/class/vocal/event."""
    clean_folder = folder_rel.strip().replace("\\", "/").rstrip("/")
    lines: list[str] = [f"BANK: {bank_name}", f"         accent {accent}"]
    for uclass in unit_classes:
        lines.append(f"                  class {uclass}")
        per_class = vocal_samples.get(uclass) if isinstance(vocal_samples.get(uclass), dict) else vocal_samples
        for vocal_key, sample_names in per_class.items():
            lines.append(f"                           vocal {vocal_key}")
            lines.append("                                    event")
            lines.append(f"                                             folder {clean_folder}")
            for sname in sample_names:
                lines.append(f"                                                  {sname}")
            lines.append("                                    end")
    return "\n".join(lines) + "\n"


def generate_voice_pack(
    spec: VoicePackSpec,
    output_dir: Path | str,
    *,
    manifest_path: Path | str | None = None,
) -> dict[str, Any]:
    """Generate M2TW ``.wav`` files and ``export_descr_sounds_units_voice.txt`` for ``spec``."""
    out_root = Path(output_dir)
    out_root.mkdir(parents=True, exist_ok=True)

    manifest = load_voice_semantics_manifest(manifest_path)
    all_vocals: dict[str, dict[str, Any]] = manifest.get("vocals", {})

    if spec.vocal_keys is not None:
        selected_keys = [k for k in spec.vocal_keys if k in all_vocals]
        missing = [k for k in spec.vocal_keys if k not in all_vocals]
        if missing:
            raise ValueError(f"Unknown vocal_keys: {missing}")
    else:
        selected_keys = list(all_vocals.keys())

    if not selected_keys:
        raise ValueError("No vocals selected for voice pack generation")

    unit_classes = tuple(spec.unit_classes) if spec.unit_classes else ("General",)
    clean_folder = spec.folder_rel.strip().replace("\\", "/").strip("/")
    wav_dir = out_root / clean_folder
    wav_dir.mkdir(parents=True, exist_ok=True)

    generated_wavs: list[str] = []
    engines_used: set[str] = set()
    class_vocal_samples: dict[str, dict[str, list[str]]] = {}

    for uclass in unit_classes:
        vocal_map: dict[str, list[str]] = {}
        for vkey in selected_keys:
            entry = all_vocals[vkey]
            texts = _pick_templates_for_vocal(
                entry,
                language=spec.language,
                variants=spec.variants_per_vocal,
                custom_lines=spec.custom_lines,
            )
            sample_names: list[str] = []
            for idx, line_text in enumerate(texts, start=1):
                fname = f"{spec.accent}_{uclass}_{vkey}_{idx}.wav"
                wav_path = wav_dir / fname
                res = synthesize_line_to_wav(
                    line_text,
                    wav_path,
                    vocal_key=vkey,
                    culture=spec.culture,
                    accent=spec.accent,
                    gender=spec.gender,
                    pitch=spec.pitch,
                    language=spec.language,
                    engine=spec.engine,
                    model_path=spec.model_path,
                    edge_voice=spec.edge_voice,
                )
                engines_used.add(res["engine_used"])
                sample_names.append(fname)
                generated_wavs.append(f"{clean_folder}/{fname}")
            vocal_map[vkey] = sample_names
        class_vocal_samples[uclass] = vocal_map

    txt_content = render_units_voice_txt(
        spec.accent,
        unit_classes,
        class_vocal_samples,
        folder_rel=clean_folder,
    )

    txt_path = out_root / "data" / "export_descr_sounds_units_voice.txt"
    txt_path.parent.mkdir(parents=True, exist_ok=True)
    txt_path.write_text(txt_content, encoding="utf-8")

    return {
        "schema": manifest.get("schema", "m2tw-voice-semantics/v1"),
        "culture": spec.culture,
        "accent": spec.accent,
        "unit_classes": list(unit_classes),
        "gender": spec.gender,
        "pitch": spec.pitch,
        "language": spec.language,
        "engines_used": sorted(engines_used),
        "vocal_count": len(selected_keys),
        "wav_count": len(generated_wavs),
        "txt_path": str(txt_path),
        "txt_rel_path": "data/export_descr_sounds_units_voice.txt",
        "wav_files": generated_wavs,
        "output_dir": str(out_root),
    }


_DEFAULT_LINE_TONES: dict[str, str] = {
    "select": "calm, stern, disciplined medieval commander, crisp pacing",
    "move": "urgent, brisk battlefield order, fast decisive pace",
    "charge": "roaring at the top of his lungs, explosive war-movie battle cry, fast and hoarse",
    "attack": "fierce aggressive war shout, rapid and intense",
    "hold": "desperate fierce shout over clashing steel, intense and urgent",
    "retreat": "panicked urgent yell, fast and breathless",
}


_BATCH_EVENT_NAMES: list[str] = [
    "Unit_Select_01.wav",
    "Unit_Move_01.wav",
    "Unit_Run_01.wav",
    "Unit_Attack_01.wav",
    "Unit_Charge_01.wav",
    "Unit_Fire_01.wav",
    "Unit_Hold_01.wav",
    "Unit_Retreat_01.wav",
]

_FACTION_VOICE_SPECS: tuple[dict[str, str], ...] = (
    # --- Vanilla (24 factions) ---
    {"faction": "england", "zh": "英格蘭", "source": "vanilla", "accent": "English", "lang": "en",
     "cue": "rough rural Northern English working-class accent, dropped H's and G's, Gladiator-arena grit, zero indoor politeness", "cry": "St. George! For England!"},
    {"faction": "france", "zh": "法蘭西", "source": "vanilla", "accent": "French", "lang": "en", "native": "fr",
     "cue": "heavy medieval French accent in English with guttural rolled R's, fierce pride, zero softness", "cry": "Montjoie! Saint Denis!"},
    {"faction": "hre", "zh": "神聖羅馬帝國", "source": "vanilla", "accent": "German", "lang": "en", "native": "de",
     "cue": "heavy guttural German accent in English, clipped hard consonants, iron battlefield discipline", "cry": "Hie Reich! Gott mit uns!"},
    {"faction": "spain", "zh": "西班牙", "source": "vanilla", "accent": "Mediterranean", "lang": "en", "native": "es",
     "cue": "fiery Castilian Spanish accent in English, rolled R's, sun-baked conquistador fury", "cry": "Santiago y cierra, España!"},
    {"faction": "venice", "zh": "威尼斯", "source": "vanilla", "accent": "Mediterranean", "lang": "en", "native": "it",
     "cue": "rough Northern Italian Venetian accent in English, gravelly mercenary captain roar", "cry": "Viva San Marco!"},
    {"faction": "sicily", "zh": "西西里", "source": "vanilla", "accent": "Mediterranean", "lang": "en", "native": "it",
     "cue": "coarse Southern Italian Norman-Sicilian accent in English, fierce Mediterranean grit", "cry": "Dex aie! For Sicily!"},
    {"faction": "milan", "zh": "米蘭", "source": "vanilla", "accent": "Mediterranean", "lang": "en", "native": "it",
     "cue": "hard Lombard Northern Italian accent in English, barking mercenary steel", "cry": "Sant'Ambrogio!"},
    {"faction": "scotland", "zh": "蘇格蘭", "source": "vanilla", "accent": "Scottish", "lang": "en", "native": "gd",
     "cue": "raw Highland Scottish brogue, thick rolled R's, mud-and-claymore fury", "cry": "Alba gu bràth!"},
    {"faction": "byzantium", "zh": "拜占庭", "source": "vanilla", "accent": "Mediterranean", "lang": "en", "native": "el",
     "cue": "stern Eastern Roman Greek accent in English, imperial iron authority", "cry": "Stauros nika! Basileus!"},
    {"faction": "russia", "zh": "羅斯", "source": "vanilla", "accent": "East_European", "lang": "en", "native": "ru",
     "cue": "deep frost-bitten Slavic Russian accent in English, hard consonants, brutal winter grit", "cry": "Za Rus'!"},
    {"faction": "moors", "zh": "摩爾", "source": "vanilla", "accent": "Arabic", "lang": "en", "native": "ar",
     "cue": "hoarse Andalusian Maghrebi Arabic accent in English, fierce desert warrior cadence", "cry": "Allahu Akbar!"},
    {"faction": "turks", "zh": "土耳其", "source": "vanilla", "accent": "Arabic", "lang": "en", "native": "tr",
     "cue": "fierce Anatolian Turkish accent in English, guttural battlefield roar", "cry": "Allahu Akbar! Ya Allah!"},
    {"faction": "egypt", "zh": "埃及", "source": "vanilla", "accent": "Arabic", "lang": "en", "native": "ar",
     "cue": "hoarse Egyptian Arabic warlord accent in English, sun-parched desert thunder", "cry": "Allahu Akbar!"},
    {"faction": "denmark", "zh": "丹麥", "source": "vanilla", "accent": "German", "lang": "en", "native": "da",
     "cue": "harsh Norse Danish accent in English, sea-raider throat grit, clipped consonants", "cry": "For Danmark!"},
    {"faction": "portugal", "zh": "葡萄牙", "source": "vanilla", "accent": "Mediterranean", "lang": "en", "native": "pt",
     "cue": "rough Iberian Portuguese accent in English, weathered seafarer and crusader grit", "cry": "São Jorge! Por Portugal!"},
    {"faction": "poland", "zh": "波蘭", "source": "vanilla", "accent": "East_European", "lang": "en", "native": "pl",
     "cue": "fierce West Slavic Polish accent in English, thundering heavy-lancer fury", "cry": "Bogurodzica!"},
    {"faction": "hungary", "zh": "匈牙利", "source": "vanilla", "accent": "East_European", "lang": "en", "native": "hu",
     "cue": "rough Magyar Hungarian accent in English, hard steppe-border warlord grit", "cry": "Isten velünk!"},
    {"faction": "papal_states", "zh": "教皇國 (拉丁語)", "source": "vanilla", "accent": "Mediterranean", "lang": "la",
     "cue": "stern Roman Ecclesiastical Latin warlord pronunciation, rolled R's, booming battlefield zeal", "cry": "Deus vult!"},
    {"faction": "aztecs", "zh": "阿茲特克", "source": "vanilla", "accent": "Mongolian", "lang": "en",
     "cue": "raw Mesoamerican Nahuatl-inflected English, fierce jaguar-warrior war-cry", "cry": "Mexihco! For Huitzilopochtli!"},
    {"faction": "mongols", "zh": "蒙古", "source": "vanilla", "accent": "Mongolian", "lang": "en", "native": "mn",
     "cue": "raspy Steppe Mongolian-accented English, wind-burned throat grit, relentless pace", "cry": "Урагшаа! Их Хааны төлөө!"},
    {"faction": "timurids", "zh": "帖木兒", "source": "vanilla", "accent": "Mongolian", "lang": "en", "native": "fa",
     "cue": "brutal Turko-Mongol Steppe warlord accent in English, terrifying chest roar", "cry": "Allahu Akbar! Leave none alive!"},
    {"faction": "normans", "zh": "諾曼", "source": "vanilla", "accent": "French", "lang": "en", "native": "fr",
     "cue": "rough Anglo-Norman French-accented English, iron-fisted shock-cavalry bark", "cry": "Dex aie!"},
    {"faction": "saxons", "zh": "撒克遜", "source": "vanilla", "accent": "English", "lang": "en",
     "cue": "muddy Old English Anglo-Saxon rustic accent, shieldwall-brawler roughness", "cry": "Out! Olicrosse!"},
    {"faction": "slave", "zh": "叛軍 / 自由民", "source": "vanilla", "accent": "English", "lang": "en",
     "cue": "lawless outlaw brigand rough rustic English, snarling desperation and defiance", "cry": "No masters! Take everything!"},
    # --- Kingdoms: Americas DLC (+5) ---
    {"faction": "mayans", "zh": "馬雅", "source": "americas", "accent": "Mongolian", "lang": "en",
     "cue": "fierce jungle Mesoamerican Mayan-inflected English, sharp ambush war-cry", "cry": "Bleed them in the jungle!"},
    {"faction": "apachean", "zh": "阿帕契", "source": "americas", "accent": "Mongolian", "lang": "en",
     "cue": "lean fierce North American Apache-inflected English, swift canyon raider yell", "cry": "Strike like lightning!"},
    {"faction": "chichimeca", "zh": "奇奇梅克", "source": "americas", "accent": "Mongolian", "lang": "en",
     "cue": "wild desert Mesoamerican raider accent in English, untamed warband howl", "cry": "Break them!"},
    {"faction": "tlaxcalans", "zh": "特拉斯卡拉", "source": "americas", "accent": "Mongolian", "lang": "en",
     "cue": "fierce highland Mesoamerican warrior accent in English, proud unyielding roar", "cry": "For Tlaxcala!"},
    {"faction": "tarascans", "zh": "塔拉斯科", "source": "americas", "accent": "Mongolian", "lang": "en",
     "cue": "copper-forged Mesoamerican warrior accent in English, hard unbreakable grit", "cry": "For the Eagle!"},
    # --- Kingdoms: British Isles DLC (+4) ---
    {"faction": "barons_alliance", "zh": "男爵同盟", "source": "british_isles", "accent": "English", "lang": "en",
     "cue": "rebel English baronial war-leader accent, coarse Northern grit, bitter fury", "cry": "Down with the tyrant!"},
    {"faction": "wales", "zh": "威爾斯", "source": "british_isles", "accent": "Scottish", "lang": "en", "native": "cy",
     "cue": "rough Welsh hill-fighter accent in English, fast lyrical grit, longbowman fire", "cry": "Cymru am byth!"},
    {"faction": "ireland", "zh": "愛爾蘭", "source": "british_isles", "accent": "Scottish", "lang": "en", "native": "ga",
     "cue": "raw Gaelic Irish brogue in English, wild fearless gallowglass roar", "cry": "Faugh a Ballagh!"},
    {"faction": "norway", "zh": "挪威", "source": "british_isles", "accent": "German", "lang": "en", "native": "no",
     "cue": "harsh Norse Norwegian Viking-descended accent in English, cold axe-man roar", "cry": "Fram, fram, Kristmenn!"},
    # --- Kingdoms: Crusades DLC (+2) ---
    {"faction": "jerusalem", "zh": "耶路撒冷王國", "source": "crusades", "accent": "French", "lang": "en", "native": "fr",
     "cue": "sun-cracked Outremer Frankish crusader accent in English, desperate holy-land grit", "cry": "Deus vult!"},
    {"faction": "antioch", "zh": "安條克公國", "source": "crusades", "accent": "French", "lang": "en", "native": "fr",
     "cue": "gritty Norman-Crusader Outremer accent in English, scarred siege-veteran bark", "cry": "Deus vult! Dex aie!"},
    # --- Kingdoms: Teutonic DLC (+4) ---
    {"faction": "teutonic_order", "zh": "條頓騎士團", "source": "teutonic", "accent": "German", "lang": "en", "native": "de",
     "cue": "grim Baltic-crusading German knight accent in English, ruthless cold iron", "cry": "Gott mit uns! Deus vult!"},
    {"faction": "lithuania", "zh": "立陶宛", "source": "teutonic", "accent": "East_European", "lang": "en", "native": "lt",
     "cue": "pagan Baltic forest-warrior accent in English, fierce unbowed roar", "cry": "Už Lietuvą!"},
    {"faction": "novgorod", "zh": "諾夫哥羅德", "source": "teutonic", "accent": "East_European", "lang": "en", "native": "ru",
     "cue": "cold Northern Rus Slavic accent in English, ice-hardened boyar command", "cry": "Za Novgorod!"},
    {"faction": "kalmar_union", "zh": "卡爾馬同盟", "source": "teutonic", "accent": "German", "lang": "en", "native": "da",
     "cue": "Nordic Scandinavian coalition accent in English, sea-wind grit and iron", "cry": "For Norden!"},
)

_UNIT_CLASS_PROFILES: dict[str, dict[str, Any]] = {
    "General": {
        "zh": "將軍",
        "role_male": "dirt-stained, hoarse veteran battlefield GENERAL screaming army-wide orders from horseback over roaring men and clashing steel",
        "role_female": "battle-scarred, hoarse female war-COMMANDER screaming army-wide orders from horseback over clashing steel",
        "en_lines": [
            "Shouting hoarsely over battlefield din, gruff impatient yell | Yeah, we're bloody ready! Give the damn word!",
            "Tight urgent army command across mud and hooves, fast harsh roar | Advance the banner! Keep 'em tight, you bastards!",
            "Screaming at full sprint pace, breathless and rough | Double time! Move yer bloody arses!",
            "Furious aggressive war shout over clashing iron | Into 'em! Cut every last dog down!",
            "Absolute maximum lung-power battle roar, throat tearing, explosive | {cry} Tear 'em apart!",
            "Sharp barking command to missile troops over wind | Archers! Loose and rain hell on 'em!",
            "Desperate full-volume battlefield scream, raw and fierce | Hold the bloody line! Nobody runs!",
            "Hoarse urgent yell amid chaos, fast and breathless | Fall back! Reform on the ridge!",
        ],
        "la_lines": [
            "Hoarse commanding Latin battlefield roar, rolled R's, impatient | Adsumus! Impera nunc!",
            "Fast urgent Latin command across hooves and steel | Signa inferte! Ordines servate!",
            "Breathless sprint yell in harsh Latin | Cursu! Occupate collem!",
            "Furious aggressive Latin war shout | Caedite hostes! Nulli parcite!",
            "Maximum lung-power Latin battle roar, throat tearing | {cry} Impetum facite!",
            "Sharp barking Latin volley order | Sagittarii, mittite! Obruite eos!",
            "Desperate full-volume Latin scream | State firmi! Ne pedem quidem retro!",
            "Urgent breathless Latin retreat bark | Recedite! Ad signa coeamus!",
        ],
        "zh_lines": [
            "戰場噪音中粗啞暴躁大吼，沙場老將語氣，絕不唸稿 | 少廢話！人馬都齊了，快下令！",
            "馬蹄與金屬碰撞聲中急促下令，語速快、帶火氣 | 中軍壓上！陣形別散了，混帳東西！",
            "全速急行軍邊跑邊吼，帶喘氣與緊迫感 | 跑起來！全軍搶佔高地！",
            "兵器碰撞聲中殺氣騰騰地暴喝 | 殺進去！一個不留！",
            "撕裂喉嚨的最高音量衝鋒戰吼，極快極炸 | 隨我衝鋒！踏平他們！",
            "對弓弩手急促大喊 | 弓箭手齊射！壓死這幫混蛋！",
            "生死關頭嘶啞死守的怒吼 | 死守陣線！誰敢退後一步！",
            "混亂中急促喘氣撤退喊話 | 撤！往山坡後重整隊形！",
        ],
    },
    "Heavy": {
        "zh": "重型",
        "role_male": "iron-clad HEAVY shock knight / armored infantryman screaming from inside a steel helm over shattering shields and mud",
        "role_female": "armored HEAVY shieldmaiden / knight captain screaming from inside iron over shattering shields",
        "en_lines": [
            "Deep muffled-helm roar over grinding iron, impatient | Steel's ready! Point us at the bastards!",
            "Heavy rhythmic marching bark over clanking plate | Shields locked! Grind forward, boys!",
            "Panting under heavy armor at charge trot, rough shout | Push! Ram 'em through the mud!",
            "Brutal close-quarters melee roar | Hack 'em down! Break their bones!",
            "Maximum lung-power shock impact roar, throat tearing | {cry} Lower lances—CRUSH 'EM!",
            "Gravelly heavy-crossbow / volley bark | Heavy bolts! Punch through their plate!",
            "Unbreakable iron-wall scream under impact | Brace shields! Hold the iron—not one step back!",
            "Grim breathless extraction bark under heavy pressure | Pull back in formation! Keep shields up!",
        ],
        "la_lines": [
            "Deep armored-helm Latin roar over clanking iron | Ferrum paratum est! Duc nos!",
            "Heavy marching Latin bark, stern and iron-voiced | Scuta tollite! Progredimini!",
            "Panting under heavy mail at charge trot, harsh Latin | Pellite eos! Perfringite aciem!",
            "Brutal close-quarters Latin melee roar | Ferite! Concidite scuta!",
            "Maximum lung-power Latin shock impact roar | {cry} Hastas demittite! Conterite eos!",
            "Gravelly Latin heavy-crossbow bark | Ballistarii, iacite! Perfigite loricas!",
            "Unbreakable Latin shieldwall scream | Scuta iungite! Moriemur hic!",
            "Grim breathless Latin extraction bark | Ordine recedite! Terga protegite!",
        ],
        "zh_lines": [
            "重甲頭盔下低沉嘶吼，殺氣騰騰 | 重甲已披掛完畢！指哪打哪！",
            "鐵甲碰撞聲中沉重齊步吼叫 | 舉盾推進！一步一步碾過去！",
            "負重奔襲邊喘邊吼 | 頂住呼吸衝過去！撞碎他們！",
            "近身肉搏的暴虐怒喝 | 砍翻這群軟腳蝦！砸爛他們的盾！",
            "重騎重步破陣最高音量嘶吼 | {cry} 放低長槍！給我撞穿！",
            "重弩齊射的冷酷短喝 | 重弩上弦！射穿他們的鐵甲！",
            "盾牆死扛衝擊的撕裂怒吼 | 頂死盾牆！寸步不退！",
            "重壓下掩護撤退的沙啞吼聲 | 舉盾後撤！別露出後背！",
        ],
    },
    "Light": {
        "zh": "輕型",
        "role_male": "lean, breathless LIGHT skirmisher / archer / raider screaming across wind and whistling arrows, fast and vicious",
        "role_female": "fierce, breathless LIGHT skirmisher / archer captain screaming across wind and whistling arrows, sharp and fast",
        "en_lines": [
            "Fast, cocky rough yell over wind | Bows strung, blades loose—let's hunt!",
            "Quick snappy flank-maneuver bark | Move light! Slip round their bloody flank!",
            "Breathless full-sprint yell, fast cadence | Run, run! Beat 'em to the treeline!",
            "Vicious opportunistic skirmish shout | Bleed 'em! Cut the stragglers down!",
            "Wild howling ambush roar, fast and sharp | {cry} Swarm the bastards!",
            "Rapid-fire barking command over bowstrings | Loose, loose! Blacken the bloody sky!",
            "Tense desperate scream when pinned | Keep shooting! Don't let their horse reach us!",
            "Panicked fast scatter yell | Scatter! Fall back fast—don't get caught!",
        ],
        "la_lines": [
            "Fast fierce Latin skirmisher yell over wind | Arcus intenti sunt! Venemur!",
            "Quick snappy Latin flank-maneuver bark | Cito ad latus! Circumvenite!",
            "Breathless full-sprint Latin yell | Currite! Praevertite equites!",
            "Vicious Latin skirmish shout | Carpite fugientes! Sanguinem fundite!",
            "Wild Latin ambush roar | {cry} Ruite in eos!",
            "Rapid-fire Latin archery command | Mittite tela! Obscurate caelum!",
            "Tense desperate Latin scream | Iacite sine mora! Prohibete equos!",
            "Fast breathless Latin scatter yell | Dispergimini! Cito retro!",
        ],
        "zh_lines": [
            "風聲中急促俐落的挑釁喊話 | 弓弦拉滿了！這群獵物歸我們了！",
            "輕裝側翼包抄的快節奏吼叫 | 輕裝繞過去！咬住他們側翼！",
            "全速奔跑的急促催喊，極快 | 跑快點！搶在敵騎前進樹林！",
            "側擊襲擾的狠辣喊殺 | 專挑落單的砍！放乾他們的血！",
            "伏兵突襲的尖銳戰吼 | {cry} 一窩蜂撲上去！",
            "連珠箭齊發的急促短喝 | 快放箭！射黑這片天！",
            "被逼近時焦急嘶吼 | 別停箭！絕不能讓騎兵貼臉！",
            "極速拉開距離的喘氣喊話 | 散開後撤！別被重騎咬住！",
        ],
    },
}


_NATIVE_LINES: dict[str, tuple[str, ...]] = {
    "fr": ("Nous sommes prêts ! Donnez l'ordre !", "En avant ! Serrez les rangs !", "Plus vite ! Prenez la colline !", "Tuez-les tous ! Sans pitié !", "{cry} Baissez les lances ! CHARGEZ !", "Archers, tirez ! Noircissez le ciel !", "Tenez bon ! Pas un pas en arrière !", "Repli ! Reformez-vous là-haut !"),
    "de": ("Wir sind bereit! Gebt den Befehl!", "Vorrücken! Schilde hoch, fest bleiben!", "Lauft, ihr Hunde! Nehmt den Hügel!", "Schlagt zu! Keiner bleibt am Leben!", "{cry} Lanzen runter! ANGRIFF!", "Armbrüste, schießt! Durchbrecht die Rüstung!", "Linie halten! Keinen Schritt zurück!", "Zurück! Sammelt euch beim Banner!"),
    "it": ("Siamo pronti! Date l'ordine!", "Avanti! Serrate i ranghi, bastardi!", "Correte! Prendete quella collina!", "Ammazzateli! Nessuna pietà!", "{cry} Abbassate le lance! CARICA!", "Balestrieri, tirate! Oscurate il cielo!", "Tenete la linea! Non cedete!", "Indietro! Riformatevi sulla cresta!"),
    "es": ("¡Estamos listos! ¡Dad la orden!", "¡Adelante! ¡Cerrad las filas!", "¡Más rápido! ¡Tomad la colina!", "¡Matadlos a todos! ¡Sin piedad!", "{cry} ¡Bajan las lanzas! ¡A LA CARGA!", "¡Ballesteros, tirad! ¡Lluvia de hierro!", "¡Resistid! ¡Ni un paso atrás!", "¡Retirada! ¡Reagrupaos arriba!"),
    "pt": ("Estamos prontos! Dai a ordem!", "Avancem! Cerrem as fileiras!", "Depressa! Tomem a colina!", "Cortem-nos ao meio! Sem piedade!", "{cry} Baixem as lanças! CARGA!", "Besteiros, atirem! Cubram o céu!", "Segurem a linha! Nem um passo atrás!", "Recuem! Reagrupem na crista!"),
    "pl": ("Jesteśmy gotowi! Dajcie rozkaz!", "Naprzód! Zewrzyjcie szyki!", "Szybciej! Zdobyć wzgórze!", "Rąbać ich! Bez litości!", "{cry} Kopie w dół! SZARŻA!", "Łucznicy, ognia! Zasypać ich!", "Trzymać linię! Ani kroku w tył!", "Odwrót! Zbiórka pod sztandarem!"),
    "ru": ("Мы готовы! Давай приказ!", "Вперёд! Сомкнуть ряды!", "Быстрее! Занять высоту!", "Руби их! Никого не щадить!", "{cry} Копья к бою! В АТАКУ!", "Лучники, залп! Закройте небо!", "Держать строй! Ни шагу назад!", "Отходим! Перестроиться на гребне!"),
    "hu": ("Készen állunk! Add ki a parancsot!", "Előre! Zárjátok a sorokat!", "Gyorsabban! Foglaljátok el a dombot!", "Vágjátok le őket! Kegyelem nélkül!", "{cry} Lándzsát szegezz! ROHAM!", "Íjászok, lőjetek! Sötétítsétek el az eget!", "Tartsátok a sort! Egy lépést se hátra!", "Vissza! Rendeződjetek a gerincen!"),
    "el": ("Είμαστε έτοιμοι! Δώσε διαταγή!", "Εμπρός! Κλείστε τις τάξεις!", "Τρέξτε! Πάρτε τον λόφο!", "Σφάξτε τους! Κανένα έλεος!", "{cry} Χαμηλώστε τα δόρατα! ΕΦΟΔΟΣ!", "Τοξότες, ρίξτε! Σκοτεινιάστε τον ουρανό!", "Κρατήστε τη γραμμή! Μην υποχωρείτε!", "Υποχώρηση! Ανασύνταξη στην κορυφή!"),
    "ar": ("نحن جاهزون! أعطِ الأمر!", "تقدموا! سدّوا الصفوف!", "أسرعوا! احتلوا التل!", "اضربوهم! لا رحمة لأحد!", "{cry} اخفضوا الرماح! اهجموا!", "يا رماة، أطلقوا! أمطروهم بالسهام!", "اثبتوا في الصف! لا تراجع!", "انسحبوا! أعيدوا التجمع فوق التل!"),
    "tr": ("Hazırız! Emri ver!", "İleri! Safları sıklaştırın!", "Daha hızlı! Tepeyi alın!", "Vurun! Hiçbirini sağ bırakmayın!", "{cry} Mızrakları indirin! HÜCUM!", "Okçular, atın! Göğü karartın!", "Hattı tutun! Bir adım geri yok!", "Geri çekilin! Sırtta toplanın!"),
    "da": ("Vi er klar! Giv ordren!", "Fremad! Hold skjoldmuren tæt!", "Løb! Tag bakken nu!", "Hug dem ned! Ingen nåde!", "{cry} Lanser ned! ANGREB!", "Bueskytter, skyd! Formørk himlen!", "Hold linjen! Ikke et skridt tilbage!", "Tilbage! Saml jer på kammen!"),
    "no": ("Vi er klare! Gi ordren!", "Fram! Lås skjoldene!", "Løp! Ta høyden nå!", "Hogg dem ned! Vis ingen nåde!", "{cry} Senk lansene! ANGREP!", "Bueskyttere, skyt! Fyll himmelen!", "Hold linjen! Ikke et steg tilbake!", "Trekk tilbake! Samle dere på ryggen!"),
    "mn": ("Бэлэн байна! Тушаалаа өг!", "Морин цэрэг урагш! Эгнээгээ битгий эвд!", "Хурдлаарай! Тэр толгодыг эзэл!", "Дайран ор! Бүгдийг нь цавч!", "{cry} Дайр!", "Харваачид аа, харва! Тэнгэрийг харанхуйл!", "Эгнээгээ барь! Битгий ухар!", "Ухар! Нуруун дээр дахин жагс!"),
    "lt": ("Mes pasiruošę! Duok įsakymą!", "Pirmyn! Glauskite gretas!", "Greičiau! Užimkite kalvą!", "Kirskite juos! Jokio pasigailėjimo!", "{cry} Ietis žemyn! PUOLAM!", "Lankininkai, šaukit! Užtemdykit dangų!", "Laikykit liniją! Nė žingsnio atgal!", "Atgal! Rikiuokitės ant gūbrio!"),
    "cy": ("Rydyn ni'n barod! Rhowch y gorchymyn!", "Ymlaen! Caewch y rhengoedd!", "Cyflymach! Cipiwch y bryn!", "Torrwch nhw i lawr! Dim trugaredd!", "{cry} Gwaywffyn i lawr! YMOSOD!", "Saethwyr, rhowch ergyd! Tywyllwch yr awyr!", "Daliwch y llinell! Peidiwch â phlygu!", "Yn ôl! Ailffurfiwch ar y grib!"),
    "ga": ("Táimid réidh! Tabhair an t-ordú!", "Ar aghaidh! Dúnaigí na céimeanna!", "Níos tapúla! Gabhaigí an cnoc!", "Gearr síos iad! Gan trócaire!", "{cry} Sleánna síos! IONSÁIGH!", "Boghdóirí, scaoiligí! Dorchaígí an spéir!", "Coinnígí an líne! Ná géilligí!", "Siar! Athchóirigí ar an droim!"),
    "gd": ("Tha sinn deiseil! Thoir an àithne!", "Air adhart! Dùin na sreathan!", "Nas luaithe! Glac an cnoc!", "Gearr sìos iad! Gun tròcair!", "{cry} Sleaghan sìos! IONNSAIGH!", "Boghadairean, loisgibh! Dorchaich an speur!", "Cùm an loidhne! Na gabh cùl!", "Air ais! Cruinnichibh air an druim!"),
    "fa": ("آماده‌ایم! فرمان بده!", "به پیش! صف‌ها را ببندید!", "سریع‌تر! تپه را بگیرید!", "بزنیدشان! هیچ رحمی نکنید!", "{cry} نیزه‌ها پایین! حمله!", "کمانداران، شلیک کنید! آسمان را سیاه کنید!", "خط را نگه دارید! یک قدم عقب نروید!", "عقب‌نشینی! روی یال دوباره صف ببندید!"),
}


def _build_battlefield_script_presets() -> dict[str, dict[str, Any]]:
    """Generate Vanilla + 4 Kingdoms DLC x (English-accented + Native) x (General/Heavy/Light) x (Male/Female)."""
    presets: dict[str, dict[str, Any]] = {}
    source_tag = {
        "vanilla": "原版",
        "americas": "美洲DLC",
        "british_isles": "不列顛DLC",
        "crusades": "十字軍DLC",
        "teutonic": "條頓DLC",
        "custom": "拉丁語通用",
    }
    gender_tag = {"male": "男", "female": "女"}

    for spec in _FACTION_VOICE_SPECS:
        faction = spec["faction"]
        zh_name = spec["zh"]
        source = spec["source"]
        accent = spec["accent"]
        lang = spec["lang"]
        cue = spec["cue"]
        cry = spec["cry"]
        native_lang = spec.get("native")

        for ucls in ("General", "Heavy", "Light"):
            prof = _UNIT_CLASS_PROFILES[ucls]
            tpl_key = "la_lines" if lang == "la" else "en_lines"
            lines = [ln.format(cry=cry) for ln in prof[tpl_key]]
            en_tones = [ln.split("|", 1)[0].strip() for ln in prof["en_lines"]]
            style = "native" if lang == "la" else "accent_en"
            style_zh = "拉丁原音" if lang == "la" else "英語口音"

            for gender in ("male", "female"):
                pid = f"{faction}_{ucls.lower()}_{gender}"
                role_base = prof["role_male"] if gender == "male" else prof["role_female"]
                role = f"{role_base}, {cue}"
                presets[pid] = {
                    "label": f"[{source_tag[source]}] {zh_name} · {prof['zh']} · {style_zh} ({ucls} · {gender_tag[gender]})",
                    "faction": faction,
                    "source_mod": source,
                    "unit_class": ucls,
                    "style": style,
                    "accent": accent,
                    "gender": gender,
                    "language": lang,
                    "role": role,
                    "lines": lines,
                }

                # Also generate Native-language preset when supported by Flash TTS
                if native_lang and native_lang in _NATIVE_LINES:
                    nat_raw = _NATIVE_LINES[native_lang]
                    nat_lines = [
                        f"{tone} in {native_lang} | {txt.format(cry=cry)}"
                        for tone, txt in zip(en_tones, nat_raw)
                    ]
                    npid = f"{faction}_native_{ucls.lower()}_{gender}"
                    presets[npid] = {
                        "label": f"[{source_tag[source]}] {zh_name} · {prof['zh']} · 原音母語:{native_lang} ({ucls} · {gender_tag[gender]})",
                        "faction": faction,
                        "source_mod": source,
                        "unit_class": ucls,
                        "style": "native",
                        "accent": accent,
                        "gender": gender,
                        "language": native_lang,
                        "role": f"{role_base}, speaking native {native_lang} at full battlefield lung-power, {cue}",
                        "lines": nat_lines,
                    }

    # Backward-compatible short aliases pointing to canonical General presets
    legacy_aliases = {
        "english_male": "england_general_male",
        "english_female": "england_general_female",
        "german_male": "hre_general_male",
        "german_female": "hre_general_female",
        "french_male": "france_general_male",
        "french_female": "france_general_female",
        "arab_male": "egypt_general_male",
    }
    for alias, target in legacy_aliases.items():
        if target in presets:
            presets[alias] = dict(presets[target])

    return presets


BATTLEFIELD_SCRIPT_PRESETS: dict[str, dict[str, Any]] = _build_battlefield_script_presets()


def list_battlefield_script_presets() -> list[dict[str, Any]]:
    """Return all built-in Vanilla + 4 DLC faction x style x unit-class x male/female presets."""
    out = []
    for key, p in BATTLEFIELD_SCRIPT_PRESETS.items():
        out.append({
            "preset_id": key,
            "label": p["label"],
            "faction": p.get("faction", ""),
            "source_mod": p.get("source_mod", ""),
            "unit_class": p.get("unit_class", "General"),
            "style": p.get("style", "accent_en"),
            "accent": p["accent"],
            "gender": p["gender"],
            "language": p["language"],
            "role": p["role"],
            "lines": list(p["lines"]),
            "names": list(_BATCH_EVENT_NAMES),
        })
    return out


def build_batch_director_prompt(
    lines: list[dict[str, str]] | list[str],
    *,
    accent: str = "English",
    role: str = "medieval heavy cavalry knight",
) -> str:
    """Build a single-shot AI Studio Flash TTS prompt with per-line `<tone>` tags and 1.5s pauses."""
    blocks: list[str] = []
    for item in lines:
        if isinstance(item, dict):
            txt = str(item.get("text") or "").strip()
            tone = str(item.get("tone") or "").strip()
        else:
            raw = str(item).strip()
            if "|" in raw:
                tone_part, txt_part = raw.split("|", 1)
                tone, txt = tone_part.strip(), txt_part.strip()
            else:
                tone, txt = "", raw
        if not txt:
            continue
        if not tone:
            low = txt.lower()
            for kw, preset in _DEFAULT_LINE_TONES.items():
                if kw in low:
                    tone = preset
                    break
            if not tone:
                tone = "urgent, gritty war-movie battlefield shout, brisk pace"
        blocks.append(f"<{accent} {role}, {tone}:>\n{txt}")

    joined = "\n\n... ... ...\n\n".join(blocks)
    return (
        "<Perform each line below in character with its exact intensity and pacing. "
        "Leave a clear 1.5-second silent pause between lines:>\n\n" + joined
    )


_IMA_INDEX_TABLE: tuple[int, ...] = (
    -1, -1, -1, -1, 2, 4, 6, 8,
    -1, -1, -1, -1, 2, 4, 6, 8,
)
_IMA_STEP_TABLE: tuple[int, ...] = (
    7, 8, 9, 10, 11, 12, 13, 14, 16, 17, 19, 21, 23, 25, 28, 31, 34, 37, 41, 45,
    50, 55, 60, 66, 73, 80, 88, 97, 107, 118, 130, 143, 157, 173, 190, 209, 230,
    253, 279, 307, 337, 371, 408, 449, 494, 544, 598, 658, 724, 796, 876, 963,
    1060, 1166, 1282, 1411, 1552, 1707, 1878, 2066, 2272, 2499, 2749, 3024, 3327,
    3660, 4026, 4428, 4871, 5358, 5894, 6484, 7132, 7845, 8630, 9493, 10442, 11487,
    12635, 13899, 15289, 16818, 18500, 20350, 22385, 24623, 27086, 29794, 32767,
)


def _resample_mono_pcm16(samples: list[int], src_rate: int, dst_rate: int) -> list[int]:
    """Pure-Python linear resampler for 16-bit mono PCM."""
    if dst_rate <= 0 or src_rate <= 0 or src_rate == dst_rate or len(samples) < 2:
        return samples
    out_len = max(1, int(round(len(samples) * dst_rate / src_rate)))
    ratio = (len(samples) - 1) / max(1, out_len - 1) if out_len > 1 else 0.0
    out: list[int] = []
    for i in range(out_len):
        pos = i * ratio
        idx = int(pos)
        frac = pos - idx
        s0 = samples[idx]
        s1 = samples[min(idx + 1, len(samples) - 1)]
        out.append(int(round(s0 + (s1 - s0) * frac)))
    return out


def _encode_ima_adpcm_wav(samples: list[int], sample_rate: int, block_align: int = 256) -> bytes:
    """Encode 16-bit mono PCM to 4-bit IMA ADPCM RIFF WAV (format 0x0011, ~4x smaller)."""
    # 4-byte block header (pred: int16, step_idx: uint8, reserved: uint8) + (block_align - 4)*2 nibbles
    samples_per_block = 1 + (block_align - 4) * 2
    padded = list(samples)
    rem = len(padded) % samples_per_block
    if rem:
        padded.extend([0] * (samples_per_block - rem))

    data_chunks = bytearray()
    step_idx = 0
    for b_start in range(0, len(padded), samples_per_block):
        blk = padded[b_start : b_start + samples_per_block]
        pred = max(-32768, min(32767, blk[0]))
        data_chunks.extend(struct.pack("<hBB", pred, step_idx, 0))
        nibbles: list[int] = []
        for s in blk[1:]:
            step = _IMA_STEP_TABLE[step_idx]
            diff = s - pred
            sign = 0
            if diff < 0:
                sign = 8
                diff = -diff
            nibble = 0
            delta = step >> 3
            if diff >= step:
                nibble |= 4
                diff -= step
                delta += step
            if diff >= (step >> 1):
                nibble |= 2
                diff -= (step >> 1)
                delta += (step >> 1)
            if diff >= (step >> 2):
                nibble |= 1
                delta += (step >> 2)
            if sign:
                pred -= delta
            else:
                pred += delta
            pred = max(-32768, min(32767, pred))
            nibble |= sign
            step_idx = max(0, min(88, step_idx + _IMA_INDEX_TABLE[nibble]))
            nibbles.append(nibble)
        for i in range(0, len(nibbles), 2):
            lo = nibbles[i]
            hi = nibbles[i + 1] if (i + 1) < len(nibbles) else 0
            data_chunks.append((hi << 4) | lo)

    avg_bytes_per_sec = int(round(sample_rate * block_align / samples_per_block))
    fmt_chunk = struct.pack(
        "<HHIIHHHH",
        0x0011,  # WAVE_FORMAT_DVI_ADPCM / IMA_ADPCM
        1,       # mono
        sample_rate,
        avg_bytes_per_sec,
        block_align,
        4,       # bits per sample
        2,       # cbSize
        samples_per_block,
    )
    fact_chunk = struct.pack("<I", len(samples))
    riff_body = (
        b"WAVE"
        + b"fmt " + struct.pack("<I", len(fmt_chunk)) + fmt_chunk
        + b"fact" + struct.pack("<I", len(fact_chunk)) + fact_chunk
        + b"data" + struct.pack("<I", len(data_chunks)) + bytes(data_chunks)
    )
    return b"RIFF" + struct.pack("<I", len(riff_body)) + riff_body


def split_wav_by_silence(
    wav_bytes: bytes,
    *,
    min_silence_ms: int = 450,
    silence_thresh: int = 450,
    min_clip_ms: int = 250,
    pad_ms: int = 60,
    target_rate: int | None = 22050,
    encoding: str = "pcm16",
    out_dir: Path | str | None = None,
    names: list[str] | None = None,
) -> dict[str, Any]:
    """Pure-Python 16-bit PCM WAV silence splitter, resampler, and PCM16/IMA-ADPCM normalizer."""
    import io
    import wave

    with wave.open(io.BytesIO(wav_bytes), "rb") as wf:
        nch = wf.getnchannels()
        sampwidth = wf.getsampwidth()
        fr = wf.getframerate()
        nframes = wf.getnframes()
        raw = wf.readframes(nframes)

    if sampwidth != 2:
        raise ValueError(f"Expected 16-bit PCM WAV (sampwidth=2), got {sampwidth}")

    samples_all = struct.unpack(f"<{nframes * nch}h", raw)
    if nch == 1:
        mono = list(samples_all)
    else:
        mono = [
            int(sum(samples_all[i + c] for c in range(nch)) / nch)
            for i in range(0, len(samples_all), nch)
        ]

    win_frames = max(1, int(fr * 0.02))  # 20ms windows
    min_sil_wins = max(1, int(round(min_silence_ms / 20.0)))
    min_clip_wins = max(1, int(round(min_clip_ms / 20.0)))
    pad_frames = int(fr * (pad_ms / 1000.0))

    active_windows: list[bool] = []
    for start in range(0, len(mono), win_frames):
        seg = mono[start : start + win_frames]
        peak = max((abs(s) for s in seg), default=0)
        active_windows.append(peak >= silence_thresh)

    # Bridge short pauses inside a single sentence
    bridged = list(active_windows)
    i = 0
    while i < len(bridged):
        if not bridged[i]:
            j = i
            while j < len(bridged) and not bridged[j]:
                j += 1
            if (j - i) < min_sil_wins and i > 0 and j < len(bridged):
                for k in range(i, j):
                    bridged[k] = True
            i = j
        else:
            i += 1

    clips_out: list[dict[str, Any]] = []
    out_root = Path(out_dir) if out_dir is not None else None
    if out_root is not None:
        out_root.mkdir(parents=True, exist_ok=True)

    idx = 0
    w_i = 0
    while w_i < len(bridged):
        if not bridged[w_i]:
            w_i += 1
            continue
        w_j = w_i
        while w_j < len(bridged) and bridged[w_j]:
            w_j += 1
        if (w_j - w_i) >= min_clip_wins:
            f0 = max(0, w_i * win_frames - pad_frames)
            f1 = min(len(mono), w_j * win_frames + pad_frames)
            clip_samples = mono[f0:f1]
            out_rate = int(target_rate) if target_rate and target_rate > 0 else fr
            if out_rate != fr:
                clip_samples = _resample_mono_pcm16(clip_samples, fr, out_rate)
            enc_norm = (encoding or "pcm16").strip().lower()
            if enc_norm in {"ima_adpcm", "adpcm", "ima"}:
                clip_bytes = _encode_ima_adpcm_wav(clip_samples, out_rate)
            else:
                buf = io.BytesIO()
                with wave.open(buf, "wb") as ow:
                    ow.setnchannels(1)
                    ow.setsampwidth(2)
                    ow.setframerate(out_rate)
                    ow.writeframes(struct.pack(f"<{len(clip_samples)}h", *clip_samples))
                clip_bytes = buf.getvalue()
            cname = (
                names[idx]
                if names and idx < len(names)
                else f"voice_clip_{idx + 1:02d}.wav"
            )
            if not cname.lower().endswith(".wav"):
                cname += ".wav"
            written_path = None
            if out_root is not None:
                dest = out_root / cname
                dest.write_bytes(clip_bytes)
                written_path = str(dest)
            clips_out.append({
                "index": idx,
                "name": cname,
                "duration_ms": int(round(len(clip_samples) / out_rate * 1000)),
                "bytes": len(clip_bytes),
                "written_path": written_path,
                "wav_bytes": clip_bytes,
            })
            idx += 1
        w_i = w_j

    return {
        "sample_rate": int(target_rate) if target_rate and target_rate > 0 else fr,
        "encoding": (encoding or "pcm16").strip().lower(),
        "clip_count": len(clips_out),
        "clips": clips_out,
    }


__all__ = [
    "CULTURE_ACCENT_PRESETS",
    "DEFAULT_SAMPLE_RATE",
    "DEFAULT_VOICE_FOLDER",
    "ENGINE_PRIORITY",
    "VALID_GENDERS",
    "VoicePackSpec",
    "build_batch_director_prompt",
    "build_tts_command",
    "detect_available_engines",
    "generate_voice_pack",
    "list_battlefield_script_presets",
    "load_voice_semantics_manifest",
    "render_units_voice_txt",
    "select_tts_engine",
    "split_wav_by_silence",
    "synthesize_line_to_wav",
    "synthesize_pcm_wav_bytes",
]
