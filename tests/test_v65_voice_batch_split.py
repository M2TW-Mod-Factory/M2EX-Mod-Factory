import io
import math
import struct
import tempfile
import unittest
import wave
from pathlib import Path

from m2tw_studio.voice_studio import (
    build_batch_director_prompt,
    list_battlefield_script_presets,
    split_wav_by_silence,
)


def _make_multi_utterance_wav(sr: int = 22050) -> bytes:
    samples: list[int] = []
    # 3 tones (400ms each) separated by 600ms of silence
    for freq in (220.0, 330.0, 440.0):
        samples.extend([0] * int(sr * 0.6))
        for n in range(int(sr * 0.4)):
            samples.append(int(12000 * math.sin(2.0 * math.pi * freq * n / sr)))
    samples.extend([0] * int(sr * 0.6))
    buf = io.BytesIO()
    with wave.open(buf, "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(sr)
        wf.writeframes(struct.pack(f"<{len(samples)}h", *samples))
    return buf.getvalue()


class TestVoiceBatchSplit(unittest.TestCase):
    def test_batch_director_prompt(self) -> None:
        p = build_batch_director_prompt(
            ["calm, measured pace | Line A", "roaring war cry, fast | Charge!"],
            accent="German",
        )
        self.assertTrue(p.startswith("<"))
        self.assertIn("German", p)
        self.assertIn("roaring war cry, fast", p)
        self.assertIn("Line A", p)
        self.assertIn("... ... ...", p)

    def test_split_wav_by_silence_extracts_3_clips(self) -> None:
        wav_bytes = _make_multi_utterance_wav()
        with tempfile.TemporaryDirectory() as tmp:
            res = split_wav_by_silence(
                wav_bytes,
                out_dir=Path(tmp),
                names=["Unit_Select_01.wav", "Unit_Move_01.wav", "Unit_Charge_01.wav"],
            )
            self.assertEqual(res["clip_count"], 3)
            self.assertEqual([c["name"] for c in res["clips"]], [
                "Unit_Select_01.wav",
                "Unit_Move_01.wav",
                "Unit_Charge_01.wav",
            ])
            for c in res["clips"]:
                self.assertTrue(Path(c["written_path"]).is_file())

    def test_battlefield_script_presets_cover_cultures_languages_and_genders(self) -> None:
        presets = list_battlefield_script_presets()
        ids = {p["preset_id"] for p in presets}
        self.assertTrue({"english_male", "english_female", "german_male", "french_male", "arab_male"}.issubset(ids))
        # Verify Vanilla + 4 Kingdoms DLC factions x (General/Heavy/Light) x (male/female) + Latin
        required_factions = {
            "england", "france", "hre", "scotland", "papal_states", "mongols", "aztecs",
            "mayans", "apachean", "barons_alliance", "ireland", "jerusalem", "antioch",
            "teutonic_order", "lithuania", "novgorod", "kalmar_union",
        }
        for fac in required_factions:
            for ucls in ("general", "heavy", "light"):
                for g in ("male", "female"):
                    self.assertIn(f"{fac}_{ucls}_{g}", ids)
        latin_presets = [p for p in presets if p["language"] == "la"]
        self.assertEqual(len(latin_presets), 6)
        self.assertGreaterEqual(len(presets), 400)
        # Verify authentic historical battle cries are embedded
        by_id = {p["preset_id"]: p for p in presets}
        self.assertIn("Montjoie! Saint Denis!", "\n".join(by_id["france_general_male"]["lines"]))
        self.assertIn("Dex aie!", "\n".join(by_id["normans_heavy_male"]["lines"]))
        self.assertIn("Santiago y cierra, España!", "\n".join(by_id["spain_general_male"]["lines"]))
        self.assertIn("Deus vult!", "\n".join(by_id["papal_states_general_male"]["lines"]))
        # Verify native-language dual presets (e.g. French, Mongolian, Lithuanian, Welsh, Irish, Scottish Gaelic, Persian)
        self.assertTrue({"france_native_general_male", "mongols_native_general_male", "lithuania_native_general_male", "wales_native_general_male", "ireland_native_general_male", "scotland_native_general_male", "timurids_native_general_male"}.issubset(ids))
        self.assertEqual(by_id["mongols_native_general_male"]["language"], "mn")
        self.assertEqual(by_id["mongols_native_general_male"]["style"], "native")
        self.assertEqual(by_id["mongols_general_male"]["style"], "accent_en")
        for p in presets:
            self.assertEqual(len(p["lines"]), 8)
            self.assertEqual(len(p["names"]), 8)
            prompt = build_batch_director_prompt(p["lines"], accent=p["accent"], role=p["role"])
            self.assertIn("... ... ...", prompt)


if __name__ == "__main__":
    unittest.main()
