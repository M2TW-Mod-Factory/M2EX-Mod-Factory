# `tests/test_v05_reskin_backup_and_gui.py` 說明文件

- **原始碼路徑**：`tests/test_v05_reskin_backup_and_gui.py`
- **測試版本範圍**：v0.5 換皮工坊（`reskin.py`）與增量雲端備份（`backup.py`）

## 測試案例涵蓋
1. **`test_texture_roundtrip_ug_bundle_heraldry_and_tga_card`**：
   - 驗證 `encode_image_to_m2tw_texture` 產生標準 48-byte 檔頭＋`DDS `；
   - 驗證 `extract_texture_to_png` → `pack_png_to_texture` → `decode_texture_bytes` 完整往返無損保留寬高與 48-byte 檔頭；
   - 驗證 `generate_ug_reskin_bundle` 搭配普魯士藍 `#1d3557` 與盾徽 PNG 產出 `ug0/ug1/ug2` 三組 `.texture` 與 PNG 預覽圖；
   - 驗證 `clone_modeldb_block_for_reskin` 精確更新模型名稱與貼圖路徑之 Boost 字串長度前綴；
   - 驗證 `make_tga_unit_card` 產出 160×210 RGBA `.tga` 兵種卡。
2. **`test_incremental_cloud_backup_excludes_official_base`**：
   - 建立含 `official_base` 物件與第三方 Mod 物件之暫存雙倉；
   - 驗證 `pack_cloud_backup(dry_run=True)` 嚴格排除官方物件，只計入第三方新物件；
   - 若環境具備 `7z`，實際執行打包後驗證二次 `dry_run` 之 `new_objects_count == 0`（確認 100% 增量）。
