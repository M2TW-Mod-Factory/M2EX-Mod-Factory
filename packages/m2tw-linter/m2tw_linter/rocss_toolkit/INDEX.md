# `rocss_toolkit` AST Dependency Inventory

> 盤點日期：2026-12-20｜方式：由 `shells/web/rocss_api.py:17`（`factionaudit`, `mapcheck`, `mod`）出發的靜態 AST import 閉包。

本目錄共 **127 個模組**，**不可整批刪除或盲目重寫**，因為主線 `shells/web/rocss_api.py` 實際依賴其中 **73 個模組**，且其餘 **54 個獨立模組**中含有主線尚未替代的專項工具（例如戰略地圖生成／縮放、城牆／聚落機制、音效庫）。

## 1. 活躍依賴子集（`73` 個 — 不可刪除）

`ancillaries`, `animloose`, `animpack`, `banners`, `buildings`, `campaint`, `campevents`, `campfiles`, `campmap`, `campstrat`, `cas`, `casanim`, `changesets`, `cleaner`, `codeview`, `config`, `edbvocab`, `edit`, `edu`, `educeil`, `effects`, `engines`, `eop`, `factionaudit`, `factionclone`, `factions`, `flatrecord`, `gamepack`, `guilds`, `heroabilities`, `i18n`, `keyblock`, `leafxml`, `localization`, `logutil`, `luascan`, `mapcheck`, `mapquery`, `mapsnap`, `mapterrain`, `maptga`, `mapvocab`, `mercpools`, `mesh`, `meshwrite`, `minorfiles`, `mod`, `modeldb`, `modeltext`, `modfiles`, `modflags`, `mounts`, `namekeys`, `packhouse`, `projectiles`, `rawtext`, `renames`, `skelslots`, `sounds`, `spawns`, `spritesheet`, `stratchar`, `stratedit`, `stratmap`, `stratobj`, `strings`, `stringsbin`, `traits`, `transfer`, `triggers`, `unitrefs`, `vocab`, `winconds`

## 2. 未接入主線的獨立模組（`54` 個 — 保留作工具庫備用）

- **已被主線替代的舊殼／輔助**：`server`（6,274 行）、`cards`, `images`, `folder_dialog`, `projectzip`
- **尚未被主線完全替代的專項工具**：`animedit`, `animslot`, `animview`, `areaeffects`, `armbake`, `armlib`, `armory`, `armunit`, `bmdb`, `campdb`, `campimport`, `campnew`, `characters`, `climatenew`, `crashrules`, `dupes`, `edbimport`, `edusort`, `factionsites`, `fileswap`, `health`, `hordestart`, `icons`, `launchcheck`, `loosemesh`, `mapbundle`, `mapfe`, `mapgen`, `mapnew`, `mapnewreal`, `mapreal`, `mapresize`, `meshfolder`, `modelexport`, `osmmap`, `osmsites`, `pack`, `portrecords`, `rebelpools`, `regiondel`, `settlemech`, `settlemodel`, `sidefiles`, `soundbanks`, `soundscripts`, `sprites`, `startup`, `stratcamp`, `walls`

> 未來主線若需要地圖生成（`mapgen` / `mapresize` / `osmmap`）、聚落機制（`walls` / `settlemech`）或音效庫（`soundbanks`）時，可直接從上方第 2 區挑選接進 `orchestrator/`，不必重造輪子。
