"""Recipe bundle: Definition + Builder Process + Required Art Pack -> self-growing mod.

``export_recipe_bundle`` writes a lightweight redistributable bundle::

    recipe.json   mod_spec (+ campaign_workspace) + asset SHA manifest
    art_pack/     only non-vanilla incremental binary files
    build_mod.py  standalone runner

``build_mod_from_recipe`` rebuilds a playable mod from such a bundle.
"""

from __future__ import annotations

import hashlib
import json
import shutil
from pathlib import Path
from typing import Any, Mapping

from m2tw_core.cas import object_path
from m2tw_core.config import FactoryConfig
from m2tw_linter.linter import lint_mod_dir, lint_standalone_mod_baseline
from orchestrator.mod_exporter import compile_mod_from_spec_json

RECIPE_SCHEMA = "m2ex.recipe.v1"
_NUT_REL = "script/modules/m2ex_campaign_deltas.nut"

_RUNNER = '''\
#!/usr/bin/env python3
"""Standalone runner: python build_mod.py <out_mod_dir> [--factory-root DIR]"""
import json, os, sys
from pathlib import Path

here = Path(__file__).resolve().parent
args = [a for a in sys.argv[1:]]
root = os.environ.get("M2EX_FACTORY_ROOT")
if "--factory-root" in args:
    i = args.index("--factory-root")
    root = args[i + 1]
    del args[i:i + 2]
if root:
    for sub in ("", "packages/m2tw-core", "packages/m2tw-indexer", "packages/m2tw-linter", "packages/m2tw-studio"):
        sys.path.insert(0, str(Path(root) / sub))
if not args:
    sys.exit("usage: build_mod.py <out_mod_dir> [--factory-root DIR]")

from orchestrator.recipe_builder import build_mod_from_recipe  # noqa: E402

cfg = None
try:
    from m2tw_core.config import FactoryConfig
    cfg = FactoryConfig.default(dev_root=Path(root)) if root else None
except Exception:
    cfg = None
report = build_mod_from_recipe(here, args[0], cfg=cfg)
print(json.dumps(report, indent=2, default=str))
sys.exit(0 if report.get("ok") else 1)
'''

_INSTALLER_BAT = r'''@echo off
setlocal
chcp 65001 >nul
echo ============================================================
echo   M2EX Mod Factory - Standalone Mod Installer (No Tool Req)
echo ============================================================
echo.

set "BUNDLE_DIR=%~dp0"
if "%BUNDLE_DIR:~-1%"=="\" set "BUNDLE_DIR=%BUNDLE_DIR:~0,-1%"
set "TARGET_M2TW=%~1"
set "INSTALLER_PATH=%~f0"

powershell -NoProfile -ExecutionPolicy Bypass -Command "$c = [IO.File]::ReadAllText($env:INSTALLER_PATH, [Text.Encoding]::UTF8); $i = $c.LastIndexOf('#__PS_START__'); if ($i -lt 0) { exit 1 }; & ([scriptblock]::Create($c.Substring($i)))"
if errorlevel 1 (
    echo.
    echo [ERROR] Installation failed. See message above.
    echo.
    pause
    exit /b 1
)
echo.
echo [OK] Cleaning up installer...
pause
(goto) 2>nul & del /f /q "%~f0"
exit /b 0

#__PS_START__
$ErrorActionPreference = 'Stop'
$bundle = $env:BUNDLE_DIR
$recipePath = Join-Path $bundle 'recipe.json'
if (-not (Test-Path $recipePath)) {
    Write-Error 'recipe.json not found in bundle folder.'
    exit 1
}
$recipe = Get-Content -Raw -Encoding UTF8 $recipePath | ConvertFrom-Json
$rawName = $null
if ($recipe.mod_spec) {
    if ($recipe.mod_spec.mod_id) { $rawName = [string]$recipe.mod_spec.mod_id }
    elseif ($recipe.mod_spec.mod_name) { $rawName = [string]$recipe.mod_spec.mod_name }
}
if (-not $rawName) { $rawName = 'custom_m2ex_mod' }
$modName = ($rawName -replace '[^A-Za-z0-9_.-]+', '_').Trim('_')
if (-not $modName) { $modName = 'custom_m2ex_mod' }

function Test-M2TW($p) {
    if (-not $p) { return $false }
    $p = $p.Trim('"').Trim()
    if (-not (Test-Path $p -PathType Container)) { return $false }
    return (Test-Path (Join-Path $p 'medieval2.exe')) -or (Test-Path (Join-Path $p 'kingdoms.exe'))
}

$m2tw = $env:TARGET_M2TW
if (-not (Test-M2TW $m2tw)) { $m2tw = $env:M2TW_ROOT }
if (-not (Test-M2TW $m2tw)) {
    $candidates = New-Object System.Collections.Generic.List[string]
    try {
        $steamReg = (Get-ItemProperty -Path 'HKCU:\Software\Valve\Steam' -ErrorAction SilentlyContinue).SteamPath
        if ($steamReg) {
            $candidates.Add((Join-Path $steamReg 'steamapps\common\Medieval II Total War'))
            $vdf = Join-Path $steamReg 'steamapps\libraryfolders.vdf'
            if (Test-Path $vdf) {
                Select-String -Path $vdf -Pattern '"path"\s+"([^"]+)"' -AllMatches | ForEach-Object {
                    foreach ($m in $_.Matches) {
                        $lib = $m.Groups[1].Value -replace '\\\\', '\'
                        $candidates.Add((Join-Path $lib 'steamapps\common\Medieval II Total War'))
                    }
                }
            }
        }
    } catch {}
    foreach ($p in @(
        'C:\Program Files (x86)\Steam\steamapps\common\Medieval II Total War',
        'C:\Program Files\Steam\steamapps\common\Medieval II Total War',
        'D:\SteamLibrary\steamapps\common\Medieval II Total War',
        'E:\SteamLibrary\steamapps\common\Medieval II Total War',
        'C:\GOG Games\Medieval II Total War'
    )) { $candidates.Add($p) }
    foreach ($c in $candidates) { if (Test-M2TW $c) { $m2tw = $c; break } }
}

while (-not (Test-M2TW $m2tw)) {
    Write-Host '[!] Could not auto-detect Medieval II: Total War folder.' -ForegroundColor Yellow
    $m2tw = Read-Host 'Enter or drag-and-drop your Medieval II Total War folder path (Ctrl+C to cancel)'
    $m2tw = $m2tw.Trim('"').Trim()
    if (-not (Test-M2TW $m2tw)) {
        Write-Host '    medieval2.exe / kingdoms.exe not found there. Try again.' -ForegroundColor Red
    }
}

Write-Host "[+] M2TW Root : $m2tw" -ForegroundColor Green
$modDir = Join-Path $m2tw (Join-Path 'mods' $modName)
New-Item -ItemType Directory -Force -Path (Join-Path $modDir 'data') | Out-Null
Write-Host "[+] Mod Target: $modDir" -ForegroundColor Green

$csPackCode = @'
using System;
using System.Collections.Generic;
using System.IO;
using System.Text;

public static class M2PackExtractor {
    private static void CopyMatch(List<byte> dst, int mOff, int mLen) {
        int start = dst.Count - mOff;
        if (start < 0) throw new InvalidOperationException("LZO1X lookbehind out of bounds");
        for (int k = 0; k < mLen; k++) {
            dst.Add(dst[start + k]);
        }
    }

    public static byte[] DecompressLzo1x(byte[] src) {
        var dst = new List<byte>(65536);
        int ip = 0, n = src.Length;
        if (ip >= n) return dst.ToArray();

        bool gotoFirstLiteral = false, gotoMatch = false;
        int t = src[ip];
        if (t > 17) {
            ip++;
            t -= 17;
            if (t < 4) {
                for (int i = 0; i < t; i++) dst.Add(src[ip++]);
                t = src[ip++];
                gotoMatch = true;
            } else {
                for (int i = 0; i < t; i++) dst.Add(src[ip++]);
                gotoFirstLiteral = true;
            }
        }

        while (true) {
            if (!gotoMatch && !gotoFirstLiteral) {
                t = src[ip++];
                if (t < 16) {
                    if (t == 0) {
                        while (src[ip] == 0) { t += 255; ip++; }
                        t += 15 + src[ip++];
                    }
                    int litLen = t + 3;
                    for (int i = 0; i < litLen; i++) dst.Add(src[ip++]);
                    gotoFirstLiteral = true;
                } else {
                    gotoMatch = true;
                }
            }

            if (gotoFirstLiteral) {
                gotoFirstLiteral = false;
                t = src[ip++];
                if (t < 16) {
                    int mOff = 1 + 0x0800 + (t >> 2) + (src[ip++] << 2);
                    CopyMatch(dst, mOff, 3);
                    int t2 = src[ip - 2] & 3;
                    if (t2 == 0) continue;
                    for (int i = 0; i < t2; i++) dst.Add(src[ip++]);
                    t = src[ip++];
                    gotoMatch = true;
                } else {
                    gotoMatch = true;
                }
            }

            while (gotoMatch) {
                if (t >= 64) {
                    int mOff = 1 + ((t >> 2) & 7) + (src[ip++] << 3);
                    int mLen = (t >> 5) - 1 + 2;
                    CopyMatch(dst, mOff, mLen);
                } else if (t >= 32) {
                    t &= 31;
                    if (t == 0) {
                        while (src[ip] == 0) { t += 255; ip++; }
                        t += 31 + src[ip++];
                    }
                    int b0 = src[ip++], b1 = src[ip++];
                    int mOff = 1 + (b0 >> 2) + (b1 << 6);
                    CopyMatch(dst, mOff, t + 2);
                } else if (t >= 16) {
                    int mOff = (t & 8) << 11;
                    t &= 7;
                    if (t == 0) {
                        while (src[ip] == 0) { t += 255; ip++; }
                        t += 7 + src[ip++];
                    }
                    int b0 = src[ip++], b1 = src[ip++];
                    mOff += (b0 >> 2) + (b1 << 6);
                    if (mOff == 0) return dst.ToArray();
                    mOff += 0x4000;
                    CopyMatch(dst, mOff, t + 2);
                } else {
                    int mOff = 1 + (t >> 2) + (src[ip++] << 2);
                    CopyMatch(dst, mOff, 2);
                }
                int tNext = src[ip - 2] & 3;
                if (tNext == 0) { gotoMatch = false; break; }
                for (int i = 0; i < tNext; i++) dst.Add(src[ip++]);
                t = src[ip++];
            }
        }
    }

    public static int ExtractNeeded(string[] packFiles, Dictionary<string, string> wantedToDest) {
        int extracted = 0;
        if (wantedToDest.Count == 0) return 0;
        var pending = new Dictionary<string, string>(StringComparer.OrdinalIgnoreCase);
        foreach (var kv in wantedToDest) pending[kv.Key] = kv.Value;

        foreach (var packPath in packFiles) {
            if (pending.Count == 0 || !File.Exists(packPath)) continue;
            using (var fs = new FileStream(packPath, FileMode.Open, FileAccess.Read, FileShare.Read))
            using (var br = new BinaryReader(fs)) {
                if (fs.Length < 20) continue;
                var magic = Encoding.ASCII.GetString(br.ReadBytes(4));
                if (magic != "PACK") continue;
                uint ver = br.ReadUInt32();
                uint count = br.ReadUInt32();
                uint tblSize = br.ReadUInt32();
                uint numBlocks = br.ReadUInt32();
                var offs = new uint[count];
                for (uint i = 0; i < count; i++) offs[i] = br.ReadUInt32();
                var blks = new uint[numBlocks];
                for (uint i = 0; i < numBlocks; i++) blks[i] = br.ReadUInt32();
                var tbl = br.ReadBytes((int)tblSize);

                for (uint i = 0; i < count; i++) {
                    int o = (int)offs[i];
                    uint doff = BitConverter.ToUInt32(tbl, o);
                    uint sblk = BitConverter.ToUInt32(tbl, o + 4);
                    uint usz = BitConverter.ToUInt32(tbl, o + 8);
                    uint csz = BitConverter.ToUInt32(tbl, o + 12);
                    int endNul = Array.IndexOf(tbl, (byte)0, o + 16);
                    if (endNul < 0) continue;
                    string rel = Encoding.GetEncoding(1252).GetString(tbl, o + 16, endNul - (o + 16)).Replace('\\', '/').TrimStart('/');
                    string destPath;
                    if (!pending.TryGetValue(rel, out destPath)) continue;

                    uint eblk = (i + 1 < count) ? BitConverter.ToUInt32(tbl, (int)offs[i + 1] + 4) : numBlocks;
                    fs.Seek(doff, SeekOrigin.Begin);
                    byte[] data;
                    if (usz == 0) {
                        data = new byte[0];
                    } else if (csz == usz || sblk >= eblk) {
                        data = br.ReadBytes((int)usz);
                    } else {
                        using (var ms = new MemoryStream((int)usz)) {
                            uint remaining = usz;
                            for (uint b = sblk; b < eblk; b++) {
                                uint bsz = blks[b];
                                uint expected = Math.Min(65536u, remaining);
                                byte[] chunk = br.ReadBytes((int)bsz);
                                if (bsz == expected) ms.Write(chunk, 0, chunk.Length);
                                else {
                                    byte[] dec = DecompressLzo1x(chunk);
                                    ms.Write(dec, 0, dec.Length);
                                }
                                remaining -= expected;
                            }
                            data = ms.ToArray();
                        }
                    }
                    Directory.CreateDirectory(Path.GetDirectoryName(destPath));
                    File.WriteAllBytes(destPath, data);
                    pending.Remove(rel);
                    extracted++;
                }
            }
        }
        return extracted;
    }
}

public static class M2MeshMerger {
    private static bool IsAsciiIdent(byte[] buf, int off, int len) {
        for (int i = 0; i < len; i++) {
            byte b = buf[off + i];
            if (b < 32 || b > 126) return false;
        }
        return true;
    }

    private sealed class SubmeshInfo {
        public string Group;
        public int Start;
        public int P3;
        public bool HasFirstPrefix;
        public int TriCount;
        public ushort[] Indices;
        public int IdxEnd;
        public int NextStart;
    }

    private static List<SubmeshInfo> WalkSubmeshes(byte[] raw, out int maxVert, out int tailOffset, out int firstPos) {
        var list = new List<SubmeshInfo>();
        maxVert = 0; tailOffset = 0; firstPos = -1;
        int n = raw.Length;
        if (n < 80) return list;
        if (!Encoding.ASCII.GetString(raw, 4, 22).Equals("serialization::archive", StringComparison.Ordinal)) return list;

        int pos = -1;
        int limit = Math.Min(0x90, n - 16);
        for (int probe = 0x34; probe < limit; probe++) {
            int l1 = BitConverter.ToInt32(raw, probe);
            if (l1 >= 1 && l1 <= 48 && probe + 4 + l1 + 4 < n && IsAsciiIdent(raw, probe + 4, l1)) {
                int p2 = probe + 4 + l1;
                int l2 = BitConverter.ToInt32(raw, p2);
                if (l2 >= 1 && l2 <= 64 && p2 + 4 + l2 + 8 < n && IsAsciiIdent(raw, p2 + 4, l2)) {
                    pos = probe;
                    break;
                }
            }
        }
        if (pos == -1) return list;
        firstPos = pos;
        bool first = true;

        while (pos + 12 < n) {
            int smStart = pos;
            int l1 = BitConverter.ToInt32(raw, pos);
            if (l1 < 1 || l1 > 48 || pos + 4 + l1 + 4 >= n || !IsAsciiIdent(raw, pos + 4, l1)) break;
            int p2 = pos + 4 + l1;
            int l2 = BitConverter.ToInt32(raw, p2);
            if (l2 < 1 || l2 > 64 || p2 + 4 + l2 + 4 >= n || !IsAsciiIdent(raw, p2 + 4, l2)) break;

            int p3 = p2 + 4 + l2;
            bool hasFirstPrefix = false;
            if (first && p3 + 6 <= n && raw[p3] == 0 && raw[p3 + 1] == 0) {
                uint tcHere = BitConverter.ToUInt32(raw, p3);
                uint tcSkip = BitConverter.ToUInt32(raw, p3 + 2);
                if ((tcHere == 0 || tcHere > 80000) && tcSkip >= 1 && tcSkip <= 80000) {
                    p3 += 2;
                    hasFirstPrefix = true;
                }
            }
            if (p3 + 4 > n) break;
            int triCount = BitConverter.ToInt32(raw, p3);
            int idxEnd = p3 + 4 + triCount * 6;
            if (triCount < 0 || triCount > 120000 || idxEnd > n) break;

            var idxs = new ushort[triCount * 3];
            for (int i = 0; i < idxs.Length; i++) {
                ushort v = BitConverter.ToUInt16(raw, p3 + 4 + i * 2);
                idxs[i] = v;
                if (v > maxVert) maxVert = v;
            }

            var sm = new SubmeshInfo {
                Group = Encoding.ASCII.GetString(raw, pos + 4, l1).ToLowerInvariant(),
                Start = smStart,
                P3 = p3,
                HasFirstPrefix = hasFirstPrefix,
                TriCount = triCount,
                Indices = idxs,
                IdxEnd = idxEnd,
                NextStart = 0
            };
            list.Add(sm);
            tailOffset = idxEnd;
            first = false;

            bool foundNext = false;
            int scanLimit = Math.Min(idxEnd + 1024, n - 12);
            for (int scan = idxEnd; scan < scanLimit; scan++) {
                int nl1 = BitConverter.ToInt32(raw, scan);
                if (nl1 >= 1 && nl1 <= 48 && scan + 4 + nl1 + 4 < n && IsAsciiIdent(raw, scan + 4, nl1)) {
                    byte c0 = raw[scan + 4];
                    if (c0 >= 65 || c0 == 95) {
                        int np2 = scan + 4 + nl1;
                        int nl2 = BitConverter.ToInt32(raw, np2);
                        if (nl2 >= 1 && nl2 <= 64 && np2 + 4 + nl2 + 4 < n && IsAsciiIdent(raw, np2 + 4, nl2)) {
                            int ntc = BitConverter.ToInt32(raw, np2 + 4 + nl2);
                            if (ntc >= 1 && ntc <= 80000 && np2 + 4 + nl2 + 4 + ntc * 6 <= n) {
                                sm.NextStart = scan;
                                pos = scan;
                                foundNext = true;
                                break;
                            }
                        }
                    }
                }
            }
            if (!foundNext) break;
        }
        return list;
    }

    private static List<int> FindSoaHits(byte[] raw, int vcount, int tailOffset) {
        var hits = new List<int>();
        byte[] vc = BitConverter.GetBytes(vcount);
        for (int i = Math.Max(0, tailOffset); i <= raw.Length - 4; i++) {
            if (raw[i] == vc[0] && raw[i + 1] == vc[1] && raw[i + 2] == vc[2] && raw[i + 3] == vc[3]) {
                hits.Add(i);
            }
        }
        return hits;
    }

    public static bool TryMergeToFile(string bodyPath, string attachPath, string outPath) {
        if (!File.Exists(bodyPath)) return false;
        byte[] bodyRaw = File.ReadAllBytes(bodyPath);
        Directory.CreateDirectory(Path.GetDirectoryName(outPath));
        if (string.IsNullOrEmpty(attachPath) || !File.Exists(attachPath) || string.Equals(Path.GetFullPath(bodyPath), Path.GetFullPath(attachPath), StringComparison.OrdinalIgnoreCase)) {
            File.WriteAllBytes(outPath, bodyRaw);
            return true;
        }
        try {
            byte[] attachRaw = File.ReadAllBytes(attachPath);
            int maxVa, tailA, firstA;
            int maxVb, tailB, firstB;
            var subsA = WalkSubmeshes(bodyRaw, out maxVa, out tailA, out firstA);
            var subsB = WalkSubmeshes(attachRaw, out maxVb, out tailB, out firstB);
            if (subsA.Count == 0 || subsB.Count == 0 || firstA < 4) {
                File.WriteAllBytes(outPath, bodyRaw);
                return false;
            }
            int vcountA = maxVa + 1, vcountB = maxVb + 1;
            var hitsA = FindSoaHits(bodyRaw, vcountA, tailA);
            var hitsB = FindSoaHits(attachRaw, vcountB, tailB);
            if (hitsA.Count < 8 || hitsB.Count < 8) {
                File.WriteAllBytes(outPath, bodyRaw);
                return false;
            }

            var addedB = new List<SubmeshInfo>();
            var addedGroups = new HashSet<string>(StringComparer.OrdinalIgnoreCase);
            foreach (var sm in subsB) {
                if (sm.Group == "primaryactive0" || sm.Group == "primaryactive1" || sm.Group == "shield") {
                    addedB.Add(sm);
                    addedGroups.Add(sm.Group);
                }
            }
            if (addedB.Count == 0) {
                File.WriteAllBytes(outPath, bodyRaw);
                return false;
            }

            var keptA = new List<SubmeshInfo>();
            foreach (var sm in subsA) {
                if (sm.Group == "body" || !addedGroups.Contains(sm.Group)) keptA.Add(sm);
            }
            if (keptA.Count == 0) keptA.Add(subsA[0]);

            byte[] interTrailer = new byte[0];
            if (subsA.Count >= 2 && subsA[0].NextStart > subsA[0].IdxEnd) {
                int len = subsA[0].NextStart - subsA[0].IdxEnd;
                interTrailer = new byte[len];
                Array.Copy(bodyRaw, subsA[0].IdxEnd, interTrailer, 0, len);
            } else if (subsB.Count >= 2 && subsB[0].NextStart > subsB[0].IdxEnd) {
                int len = subsB[0].NextStart - subsB[0].IdxEnd;
                interTrailer = new byte[len];
                Array.Copy(attachRaw, subsB[0].IdxEnd, interTrailer, 0, len);
            }
            int endLen = hitsA[0] - tailA;
            byte[] endTrailer = new byte[endLen];
            Array.Copy(bodyRaw, tailA, endTrailer, 0, endLen);

            using (var ms = new MemoryStream(bodyRaw.Length + attachRaw.Length)) {
                ms.Write(bodyRaw, 0, firstA - 4);
                byte[] cntBytes = BitConverter.GetBytes(keptA.Count + addedB.Count);
                ms.Write(cntBytes, 0, 4);

                int total = keptA.Count + addedB.Count;
                for (int idx = 0; idx < total; idx++) {
                    bool isA = idx < keptA.Count;
                    var sm = isA ? keptA[idx] : addedB[idx - keptA.Count];
                    byte[] srcRaw = isA ? bodyRaw : attachRaw;
                    bool isLast = (idx == total - 1);
                    if (isA) {
                        ms.Write(srcRaw, sm.Start, sm.IdxEnd - sm.Start);
                    } else {
                        int hdrEnd = sm.P3 - ((sm.HasFirstPrefix && idx > 0) ? 2 : 0);
                        ms.Write(srcRaw, sm.Start, hdrEnd - sm.Start);
                        byte[] tc = BitConverter.GetBytes(sm.TriCount);
                        ms.Write(tc, 0, 4);
                        for (int t = 0; t < sm.Indices.Length; t++) {
                            int shiftedIdx = sm.Indices[t] + vcountA;
                            if (shiftedIdx > 65535) {
                                File.WriteAllBytes(outPath, bodyRaw);
                                return false;
                            }
                            byte[] vb = BitConverter.GetBytes((ushort)shiftedIdx);
                            ms.Write(vb, 0, 2);
                        }
                    }
                    if (isLast) {
                        ms.Write(endTrailer, 0, endTrailer.Length);
                    } else if (sm.NextStart > sm.IdxEnd) {
                        ms.Write(srcRaw, sm.IdxEnd, sm.NextStart - sm.IdxEnd);
                    } else {
                        ms.Write(interTrailer, 0, interTrailer.Length);
                    }
                }

                int vcountNew = vcountA + vcountB;
                ms.Write(BitConverter.GetBytes(vcountNew), 0, 4);
                ms.Write(bodyRaw, hitsA[0] + 4, hitsA[1] - (hitsA[0] + 4));

                int[] strides = new int[] { 8, 8, 12, 4, 4, 4, 4 };
                for (int k = 1; k <= 7; k++) {
                    int ha = hitsA[k], hb = hitsB[k];
                    int nextA = (k + 1 < hitsA.Count) ? hitsA[k + 1] : bodyRaw.Length;
                    int vaBytes = vcountA * strides[k - 1];
                    int vbBytes = vcountB * strides[k - 1];
                    ms.Write(BitConverter.GetBytes(vcountNew), 0, 4);
                    ms.Write(bodyRaw, ha + 4, vaBytes);
                    ms.Write(attachRaw, hb + 4, vbBytes);
                    ms.Write(bodyRaw, ha + 4 + vaBytes, nextA - (ha + 4 + vaBytes));
                }
                File.WriteAllBytes(outPath, ms.ToArray());
                return true;
            }
        } catch {
            File.WriteAllBytes(outPath, bodyRaw);
            return false;
        }
    }
}

public static class M2ModelDbPatcher {
    private static string Lp(string s) {
        if (string.IsNullOrEmpty(s)) return "0";
        return s.Length + " " + s;
    }

    public static int AppendEntries(string mdbPath, List<string> newBlocks) {
        if (!File.Exists(mdbPath) || newBlocks.Count == 0) return 0;
        var enc = Encoding.GetEncoding(1252);
        string text = File.ReadAllText(mdbPath, enc);
        var m = System.Text.RegularExpressions.Regex.Match(text, @"^(22 serialization::archive 3 0 0 0 0 )(\d+)(\s)");
        if (!m.Success) return 0;
        int oldCount = int.Parse(m.Groups[2].Value);
        string updatedHeader = m.Groups[1].Value + (oldCount + newBlocks.Count) + m.Groups[3].Value;
        text = updatedHeader + text.Substring(m.Length);
        text = text.TrimEnd() + " " + string.Join(" ", newBlocks) + "\r\n";
        File.WriteAllText(mdbPath, text, enc);
        return newBlocks.Count;
    }

    public static string BuildBlock(string name, string meshRelNoData, string[] texRows, string[] attRows, string mountType, string skel1, string priAnim) {
        var sb = new StringBuilder();
        sb.Append(Lp(name)).Append(" 1 1 ");
        sb.Append(Lp(meshRelNoData)).Append(" 10000 ");
        sb.Append(texRows.Length).Append(' ');
        for (int i = 0; i < texRows.Length; i++) sb.Append(texRows[i]).Append(' ');
        sb.Append(attRows.Length).Append(' ');
        for (int i = 0; i < attRows.Length; i++) sb.Append(attRows[i]).Append(' ');
        sb.Append("1 ").Append(Lp(mountType)).Append(' ');
        sb.Append(Lp(skel1)).Append(" 0 ");
        sb.Append("1 ").Append(Lp(priAnim)).Append(" 0 ");
        sb.Append("16 -0.090000004 0 0 -0.34999999 0.80000001 0.60000002");
        return sb.ToString();
    }
}
'@
Add-Type -TypeDefinition $csPackCode -Language CSharp

$copiedVanilla = 0
$packedVanilla = 0
$packWanted = New-Object 'System.Collections.Generic.Dictionary[string,string]'
$searchRoots = @(
    $m2tw,
    (Join-Path $m2tw 'mods\americas'),
    (Join-Path $m2tw 'mods\britannia'),
    (Join-Path $m2tw 'mods\crusades'),
    (Join-Path $m2tw 'mods\teutonic')
)
foreach ($a in @($recipe.assets)) {
    if (-not $a -or -not $a.path) { continue }
    $relPosix = ([string]$a.path).Replace('\', '/').TrimStart('/')
    $rel = $relPosix -replace '/', '\'
    $artFile = Join-Path (Join-Path $bundle 'art_pack') $rel
    if (Test-Path $artFile -PathType Leaf) { continue }
    $found = $null
    foreach ($sr in $searchRoots) {
        $cand = Join-Path $sr $rel
        if (Test-Path $cand -PathType Leaf) { $found = $cand; break }
    }
    $dest = Join-Path $modDir $rel
    if ($found) {
        New-Item -ItemType Directory -Force -Path (Split-Path -Parent $dest) | Out-Null
        Copy-Item -Force $found $dest
        $copiedVanilla++
    } else {
        $packWanted[$relPosix] = $dest
    }
}
if ($packWanted.Count -gt 0) {
    $packFiles = New-Object System.Collections.Generic.List[string]
    foreach ($sr in $searchRoots) {
        $pdir = Join-Path $sr 'packs'
        if (Test-Path $pdir -PathType Container) {
            Get-ChildItem -Path $pdir -Filter '*.pack' -File | Sort-Object Name -Descending | ForEach-Object { $packFiles.Add($_.FullName) }
        }
    }
    if ($packFiles.Count -gt 0) {
        $extractedFromPack = [M2PackExtractor]::ExtractNeeded($packFiles.ToArray(), $packWanted)
        $copiedVanilla += $extractedFromPack
        $packedVanilla = [Math]::Max(0, $packWanted.Count - $extractedFromPack)
    } else {
        $packedVanilla = $packWanted.Count
    }
}

$synthesizedMeshes = 0
$mdbAppended = 0
if ($recipe.mesh_syntheses -and @($recipe.mesh_syntheses).Count -gt 0) {
    $mdbBlocks = New-Object System.Collections.Generic.List[string]
    foreach ($msyn in @($recipe.mesh_syntheses)) {
        if (-not $msyn -or -not $msyn.model_name -or -not $msyn.out_mesh) { continue }
        $bodyFull = Join-Path $modDir (([string]$msyn.body_mesh) -replace '/', '\')
        $attachFull = if ($msyn.attach_mesh) { Join-Path $modDir (([string]$msyn.attach_mesh) -replace '/', '\') } else { '' }
        $outFull = Join-Path $modDir (([string]$msyn.out_mesh) -replace '/', '\')
        if ([M2MeshMerger]::TryMergeToFile($bodyFull, $attachFull, $outFull)) {
            $synthesizedMeshes++
            $meshRelNoData = ([string]$msyn.out_mesh) -replace '^data/', ''
            $texRows = @()
            foreach ($tr in @($msyn.tex_rows)) { if ($null -ne $tr -and [string]$tr -ne '') { $texRows += [string]$tr } }
            $attRows = @()
            foreach ($ar in @($msyn.att_rows)) { if ($null -ne $ar -and [string]$ar -ne '') { $attRows += [string]$ar } }
            if ($texRows.Count -gt 0) {
                $blk = [M2ModelDbPatcher]::BuildBlock(
                    [string]$msyn.model_name,
                    $meshRelNoData,
                    [string[]]$texRows,
                    [string[]]$attRows,
                    [string]$msyn.mount_type,
                    [string]$msyn.skeleton_pri,
                    [string]$msyn.pri_anim
                )
                $mdbBlocks.Add($blk)
            }
        }
    }
    $mdbPath = Join-Path $modDir 'data\unit_models\battle_models.modeldb'
    if (Test-Path $mdbPath -PathType Leaf) {
        $mdbAppended = [M2ModelDbPatcher]::AppendEntries($mdbPath, $mdbBlocks)
    }
}

$copiedArt = 0
$artRoot = Join-Path $bundle 'art_pack'
if (Test-Path $artRoot -PathType Container) {
    Get-ChildItem -Path $artRoot -Recurse -File | ForEach-Object {
        $rel = $_.FullName.Substring($artRoot.Length).TrimStart('\')
        $dest = Join-Path $modDir $rel
        if ([System.IO.Path]::GetFullPath($_.FullName) -ne [System.IO.Path]::GetFullPath($dest)) {
            New-Item -ItemType Directory -Force -Path (Split-Path -Parent $dest) | Out-Null
            Copy-Item -Force $_.FullName $dest
        }
        $copiedArt++
    }
}

$copiedData = 0
$dataRoot = Join-Path $bundle 'data'
if (Test-Path $dataRoot -PathType Container) {
    Get-ChildItem -Path $dataRoot -Recurse -File | ForEach-Object {
        $rel = $_.FullName.Substring($dataRoot.Length).TrimStart('\')
        $dest = Join-Path (Join-Path $modDir 'data') $rel
        if ([System.IO.Path]::GetFullPath($_.FullName) -ne [System.IO.Path]::GetFullPath($dest)) {
            New-Item -ItemType Directory -Force -Path (Split-Path -Parent $dest) | Out-Null
            Copy-Item -Force $_.FullName $dest
        }
        $copiedData++
    }
}

$scriptRoot = Join-Path $bundle 'script'
if (Test-Path $scriptRoot -PathType Container) {
    Get-ChildItem -Path $scriptRoot -Recurse -File | ForEach-Object {
        $rel = $_.FullName.Substring($scriptRoot.Length).TrimStart('\')
        $dest = Join-Path (Join-Path $modDir 'script') $rel
        if ([System.IO.Path]::GetFullPath($_.FullName) -ne [System.IO.Path]::GetFullPath($dest)) {
            New-Item -ItemType Directory -Force -Path (Split-Path -Parent $dest) | Out-Null
            Copy-Item -Force $_.FullName $dest
        }
        $copiedData++
    }
}

if ([System.IO.Path]::GetFullPath($bundle).TrimEnd('\') -eq [System.IO.Path]::GetFullPath($modDir).TrimEnd('\')) {
    Remove-Item -Recurse -Force -ErrorAction SilentlyContinue (Join-Path $bundle 'art_pack')
    Remove-Item -Force -ErrorAction SilentlyContinue (Join-Path $bundle 'build_mod.py'), (Join-Path $bundle 'recipe.json')
}

$staleMdb = Join-Path $modDir 'data\unit_models\battle_models.modeldb'
if ((-not $recipe.mesh_syntheses -or @($recipe.mesh_syntheses).Count -eq 0) -and -not (Test-Path (Join-Path $bundle 'data\unit_models\battle_models.modeldb')) -and (Test-Path $staleMdb)) {
    Remove-Item -Force -ErrorAction SilentlyContinue $staleMdb
}
$staleEdu = Join-Path $modDir 'data\export_descr_unit.txt'
if ((-not (Test-Path (Join-Path $bundle 'data\export_descr_unit.txt'))) -and (Test-Path (Join-Path $bundle 'script\manifest.nut')) -and (Test-Path $staleEdu)) {
    Remove-Item -Force -ErrorAction SilentlyContinue $staleEdu
}

$cfgPath = Join-Path $modDir "$modName.cfg"
$cfgText = "[features]`r`nmod = mods/$modName`r`n[io]`r`nfile_first = 1`r`n[log]`r`nto = system.log.txt`r`nlevel = * warning`r`n"
[System.IO.File]::WriteAllText($cfgPath, $cfgText, [System.Text.Encoding]::ASCII)

$exeName = if (Test-Path (Join-Path $m2tw 'M2EX.exe')) { 'M2EX.exe' } elseif (Test-Path (Join-Path $m2tw 'kingdoms.exe')) { 'kingdoms.exe' } else { 'medieval2.exe' }
if ($exeName -ne 'M2EX.exe') {
    $eduPath = Join-Path $modDir 'data\export_descr_unit.txt'
    if (Test-Path $eduPath -PathType Leaf) {
        $eduRaw = [System.IO.File]::ReadAllText($eduPath, [System.Text.Encoding]::UTF8)
        $eduClean = $eduRaw -replace '(?m)^dismount_\w+.*\r?\n', ''
        $eduClean = $eduClean -replace '(?:,\s*|\b)can_dismount(?:,\s*)?', '' -replace '(?:,\s*|\b)dismount_\w+=[^,\r\n]+(?:,\s*)?', ''
        [System.IO.File]::WriteAllText($eduPath, $eduClean, [System.Text.Encoding]::UTF8)
        Write-Host '[i] M2EX.exe not found; stripped M2EX dismount tokens for vanilla compatibility.' -ForegroundColor Yellow
    }
}
$launchPath = Join-Path $m2tw "launch_$modName.bat"
$launchText = "@echo off`r`ncd /d `"%~dp0`"`r`n$exeName @mods\$modName\$modName.cfg`r`n"
[System.IO.File]::WriteAllText($launchPath, $launchText, [System.Text.Encoding]::ASCII)

Write-Host ''
Write-Host "[OK] Installed '$modName' successfully!" -ForegroundColor Cyan
Write-Host "     - Custom art files : $copiedArt"
Write-Host "     - Compiled data    : $copiedData"
Write-Host "     - Vanilla copied   : $copiedVanilla (packed fallback: $packedVanilla)"
Write-Host "     - Synthesized mesh : $synthesizedMeshes (modeldb appended: $mdbAppended)"
Write-Host "     - Launcher created : $launchPath" -ForegroundColor Green
'''


def _sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _norm_rel(rel: str) -> str:
    n = str(rel).replace("\\", "/").lstrip("/")
    parts = [p for p in n.split("/") if p not in ("", ".")]
    if any(p == ".." for p in parts):
        raise ValueError(f"Unsafe asset path: {rel!r}")
    return "/".join(parts)


def _vault_bytes(cfg: FactoryConfig | None, sha: str) -> bytes | None:
    """Return vanilla/DLC bytes for ``sha`` from cfg's media or data vault."""
    if cfg is None:
        return None
    import gzip

    for root in (cfg.media_objects_dir, cfg.data_objects_dir):
        try:
            p = object_path(root, sha)
        except Exception:
            continue
        if not p.is_file():
            p = p.with_suffix(".gz")
        if p.is_file():
            raw = p.read_bytes()
            return gzip.decompress(raw) if p.suffix == ".gz" else raw
    return None


def _art_bytes(v: Any) -> bytes:
    if isinstance(v, (bytes, bytearray)):
        return bytes(v)
    return Path(v).read_bytes()


def export_recipe_bundle(
    cfg: FactoryConfig | None,
    mod_spec: dict[str, Any],
    out_dir: str | Path,
    *,
    campaign_workspace: dict[str, Any] | None = None,
    art_files: Mapping[str, Any] | None = None,
    extra_vanilla_assets: list[str] | None = None,
    mesh_syntheses: list[dict[str, Any]] | None = None,
    include_runner: bool = True,
    include_installer: bool = True,
) -> dict[str, Any]:
    """Export a lightweight recipe bundle (with or without ``build_mod.py`` / ``install_mod.bat``)."""
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    art_dir = out / "art_pack"

    assets: list[dict[str, Any]] = []
    included = 0
    vanilla = 0
    for rel, src in sorted((art_files or {}).items()):
        nrel = _norm_rel(rel)
        data = _art_bytes(src)
        sha = _sha256(data)
        is_vanilla = _vault_bytes(cfg, sha) is not None
        assets.append({"path": nrel, "sha256": sha, "size": len(data), "vanilla": is_vanilla})
        if is_vanilla:
            vanilla += 1
            continue
        dest = art_dir / nrel
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(data)
        included += 1

    seen_asset_paths = {a["path"] for a in assets}
    for vrel in extra_vanilla_assets or []:
        vnrel = _norm_rel(vrel)
        if vnrel not in seen_asset_paths:
            seen_asset_paths.add(vnrel)
            assets.append({"path": vnrel, "sha256": "", "size": 0, "vanilla": True})
            vanilla += 1

    recipe: dict[str, Any] = {
        "schema_version": RECIPE_SCHEMA,
        "mod_spec": mod_spec,
        "assets": assets,
    }
    if mesh_syntheses:
        recipe["mesh_syntheses"] = mesh_syntheses
    if campaign_workspace is not None:
        recipe["campaign_workspace"] = campaign_workspace
    recipe_path = out / "recipe.json"
    recipe_path.write_text(json.dumps(recipe, indent=2, ensure_ascii=False, sort_keys=True), encoding="utf-8")
    runner = out / "build_mod.py"
    if include_runner:
        runner.write_text(_RUNNER, encoding="utf-8")
    elif runner.exists():
        runner.unlink()
    installer = out / "install_mod.bat"
    if include_installer:
        installer.write_bytes(_INSTALLER_BAT.replace("\n", "\r\n").encode("utf-8"))
    elif installer.exists():
        installer.unlink()
    art_dir.mkdir(parents=True, exist_ok=True)
    return {
        "bundle_dir": str(out),
        "recipe_path": str(recipe_path),
        "build_script": str(runner) if include_runner else None,
        "installer_bat": str(installer) if include_installer else None,
        "include_runner": include_runner,
        "include_installer": include_installer,
        "art_pack_dir": str(art_dir),
        "assets_total": len(assets),
        "art_pack_files": included,
        "vanilla_referenced": vanilla,
    }


def build_mod_from_recipe(
    recipe_dir: str | Path,
    out_mod_dir: str | Path,
    *,
    cfg: FactoryConfig | None = None,
) -> dict[str, Any]:
    """Rebuild a mod from a recipe bundle and return a structured build report."""
    rdir = Path(recipe_dir)
    out = Path(out_mod_dir)
    recipe = json.loads((rdir / "recipe.json").read_text(encoding="utf-8"))
    if recipe.get("schema_version") != RECIPE_SCHEMA:
        raise ValueError(f"Unsupported recipe schema: {recipe.get('schema_version')!r}")
    out.mkdir(parents=True, exist_ok=True)
    (out / "data").mkdir(parents=True, exist_ok=True)

    errors: list[str] = []
    warnings: list[str] = []
    resolved_vanilla: list[str] = []
    from_art_pack: list[str] = []
    missing: list[str] = []

    # 1. Assets: art_pack override > vanilla vault resolution.
    art_dir = rdir / "art_pack"
    for a in recipe.get("assets") or []:
        rel = _norm_rel(a["path"])
        sha = a.get("sha256", "")
        dest = out / rel
        pack = art_dir / rel
        data: bytes | None = None
        if pack.is_file():
            data = pack.read_bytes()
            kind = from_art_pack
            if sha and _sha256(data) != sha:
                warnings.append(f"art_pack file differs from recorded sha256: {rel}")
        else:
            data = _vault_bytes(cfg, sha) if sha else None
            kind = resolved_vanilla
        if data is None:
            missing.append(rel)
            continue
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(data)
        kind.append(rel)
    for m in missing:
        errors.append(f"unresolved asset (not in art_pack, not in vanilla vault): {m}")

    # 2. Compile spec.
    if cfg is None:
        import tempfile

        cfg = FactoryConfig.default(dev_root=Path(tempfile.mkdtemp(prefix="m2ex_recipe_")))
        cfg.ensure_dirs()
    compile_report: dict[str, Any] | None = None
    try:
        compile_report = compile_mod_from_spec_json(cfg, recipe.get("mod_spec") or {}, out, check_lint=False)
    except Exception as exc:  # noqa: BLE001
        errors.append(f"compile_mod_from_spec_json failed: {exc}")

    # 3. Campaign workspace snapshot.
    campaign_report: dict[str, Any] | None = None
    ws = recipe.get("campaign_workspace")
    if ws is not None:
        try:
            from m2tw_studio.campaign_service import compile_snapshot_workspace

            snap = compile_snapshot_workspace(ws)
            nut = out / _NUT_REL
            nut.parent.mkdir(parents=True, exist_ok=True)
            nut.write_bytes(str(snap.get("nut_script_text", "")).encode("utf-8"))
            campaign_report = {k: v for k, v in snap.items() if k != "nut_script_text"}
            campaign_report["nut_written"] = str(nut)
        except Exception as exc:  # noqa: BLE001
            errors.append(f"compile_snapshot_workspace failed: {exc}")

    # 4. Remove stale map.rwm (must be regenerated by the game/tools).
    stale = out / "data" / "world" / "maps" / "base" / "map.rwm"
    stale_removed = False
    if stale.is_file():
        stale.unlink()
        stale_removed = True

    # 5. Lint.
    lint_rep = lint_mod_dir(out)
    baseline = lint_standalone_mod_baseline(out)
    lint_errors = [i for i in lint_rep.issues if str(getattr(i, "severity", "")).lower().endswith("error")]
    lint = {
        "is_valid": bool(lint_rep.is_valid),
        "issues": [i.to_dict() if hasattr(i, "to_dict") else str(i) for i in lint_rep.issues],
        "error_count": len(lint_errors),
        "standalone_baseline_issues": [
            i.to_dict() if hasattr(i, "to_dict") else str(i) for i in baseline
        ],
    }
    if not lint_rep.is_valid:
        errors.append(f"lint_mod_dir reported {len(lint_errors) or 'some'} blocking issue(s)")

    return {
        "ok": not errors,
        "schema_version": "m2ex.recipe_build_report.v1",
        "out_mod_dir": str(out),
        "assets_from_art_pack": from_art_pack,
        "assets_from_vanilla": resolved_vanilla,
        "assets_missing": missing,
        "compile": compile_report,
        "campaign": campaign_report,
        "stale_map_rwm_removed": stale_removed,
        "lint": lint,
        "warnings": warnings,
        "errors": errors,
    }
