# `factory/backup.py` 說明文件

- **原始碼路徑**：`factory/backup.py`
- **所屬層級**：Layer 1 雲端增量分卷備份打包器（`factory pack`）
- **外部工具相依**：`7z`（透過 `archive.find_7z` 自動偵測 Windows 7-Zip 或 Linux `p7zip-full`）
- **相依模組**：`archive`, `cas`, `config`

## 1. 設計原理
解決數十 GB 媒體素材庫（`asset-vault/objects/`）備份上雲或搬家至 Linux 的三大痛點：
1. **嚴格排除官方原版包**：`collect_third_party_media_objects()` 掃描全部索引，凡屬於 `tier == "official_base"`（Steam 原版／四大資料片）的雜湊一律排除，既合法又省下十幾 GB 空間。
2. **100% 增量備份**：透過 `asset-vault/cloud_backups/backup_manifest.json` 記錄所有已打包過的 `backed_up_sha256` 清單；往後每次新消化 Mod，只針對**新增物件**打增量批次包，絕不重傳舊檔案。
3. **固定單卷上限（預設 `2000 MB`）**：呼叫 `7z a -mx=1 -v2000m @listfile`，採低 CPU 開銷壓縮（因 DDS/OGG 已高度壓縮），保留相對路徑 `objects/<xx>/<sha256>`，解壓即可於任意 Windows / Linux 機器原位還原 `asset-vault`。
4. **選用 M2EX 引擎快照（`--include-m2ex`）**：額外將 `M2EX.exe`、DLL、`.nut` 等頂層小檔（`< 100 MB`）封存為 `M2EX_engine_<timestamp>.7z`。

## 2. 資料結構與公開函式
- `BackupReport`：`mode`, `backup_dir`, `total_third_party_objects`, `already_backed_up`, `new_objects_count`, `new_objects_bytes`, `volume_mb`, `archive_files`, `m2ex_archive`, `manifest_path`。
- `load_backup_manifest(config) -> dict`
- `collect_third_party_media_objects(config) -> tuple[dict[str, int], int]`
- `pack_cloud_backup(config, *, dry_run=False, volume_mb=2000, include_m2ex=False, compression_level=1) -> BackupReport`
