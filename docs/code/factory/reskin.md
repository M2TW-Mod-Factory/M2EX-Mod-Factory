# `factory/reskin.py` 說明文件

- **原始碼路徑**：`factory/reskin.py`
- **所屬層級**：Layer 1 貼圖換皮、`ug0/ug1/ug2` 甲冑升級、盾徽 UV 貼合與 TGA 圖卡工坊（`factory reskin`）
- **外部依賴**：`Pillow`（延遲匯入，不影響純 CLI 核心）
- **相依模組**：`cas`, `config`, `reconstruct`, `parsers.modeldb`

## 1. 設計原理
完整實作 [09_reskin_ug_and_heraldry_spec.md](../../09_reskin_ug_and_heraldry_spec.md) 規格：
- **M2TW `.texture` 雙向封裝**：解碼時自動偵測前 128 bytes 內的 `b"DDS "`，切出原始 48-byte M2TW 檔頭並交給 Pillow 解為 RGBA；封回時保留原檔頭並同步更新 `int[11] = width`（未提供範本則使用經過實測驗證的 `DEFAULT_M2TW_TEX_HEADER`）。
- **三段甲冑升甲色彩分級（`apply_reskin_style`）**：
  - `ug0`：降彩度、降亮度、微增對比，勢力染色減半；
  - `ug1`：提亮銳化＋Soft-Light 柔光勢力色（保留原始布紋與甲縫）；
  - `ug2`：高對比＋暖金 `#EEC65C` 柔光鍍金高光＋加強勢力色。
- **盾徽 UV 貼合**：以正規化 `heraldry_box=(x, y, w, h)` 定位，將 72% 實色盾徽與 28% 底紋 Multiply 混合，保留盾面木紋／刮痕質感。

## 2. 公開函式 API
| 函式 | 說明 |
| :--- | :--- |
| `decode_texture_bytes(raw)` | 支援 `.texture` / `.dds` / `.tga` / `.png`，回傳 `(PIL.Image RGBA, header_48)` |
| `encode_image_to_m2tw_texture(img, *, header_48=None)` | 轉存 DDS 並加上 48-byte M2TW 檔頭輸出為 `.texture` bytes |
| `extract_texture_to_png(src_texture, out_png)` | 轉成可編輯 PNG 並同時寫出 `.m2tex_hdr.bin` 檔頭備份 |
| `pack_png_to_texture(src_png, out_texture, *, template_texture=None)` | 將編修後 PNG 封回 `.texture`（優先採用 `template_texture` 或 `.m2tex_hdr.bin`） |
| `apply_reskin_style(img, *, tier, tint_hex, tint_strength, heraldry_img, heraldry_box)` | 執行 `ug0`/`ug1`/`ug2` 換皮與選用盾徽合成 |
| `clone_modeldb_block_for_reskin(template_block, old_model, new_model, old_tex, new_tex)` | 複製 `battle_models.modeldb` 條目並自動重算 Boost 字串長度前綴 |
| `generate_ug_reskin_bundle(src_texture_bytes, out_dir, base_name, ...)` | 一次產出 `ug0/ug1/ug2` 三份 `.texture` 與 512px PNG 預覽圖，並回傳 `armour_ug_models` 建議鍵名 |
| `make_tga_unit_card(src_image, out_tga, *, size=(160, 210))` | 等比置中產出 32-bit RGBA 兵種卡 `.tga` |
| `list_unit_textures_from_cas(unit_id, config)` | 從 CAS 找出指定兵種全部漫反射與法線 `.texture` 的 SHA-256 供 GUI 即時預覽 |
