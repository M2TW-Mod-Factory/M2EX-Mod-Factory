# `factory/parsers/quality.py` 說明文件

- **原始碼路徑**：`factory/parsers/quality.py`
- **所屬層級**：Layer 1 貼圖尺寸快速解析與雙維度 `Mesh × Skin` 質檢評分器
- **相依模組**：`parsers.mesh`

## 1. 設計原理
在支解（`ingest`）階段不依賴 Pillow，直接解析二進位標頭完成每個兵種的完整品質檢驗：
1. **極速貼圖尺寸讀取（`read_texture_dimensions`）**：
   - `.texture` / `.dds`：讀取前 256 bytes，定位 `b"DDS "` 後於 `+12..+20` 解包 `<II` 取得 `(height, width)`；
   - `.tga`：於位移 `12..16` 解包 `<HH` 取得 `(width, height)`。
2. **關鍵檔 vs 遠景精靈檔分離**：將 `.spr` 缺漏歸類至 `missing_sprites` 而非 `missing_critical`，避免 2048px 高清兵模因沿用原版 `.spr` 而被誤降 C 級。
3. **官方 `.pack` 回退支援（`official_fallback_paths`）**：若 Mod 未自帶某模型／貼圖但存在於官方回退名單中，視為合法繼承而不計入缺檔。
4. **雙維度評級輸出**：同時產出 `mesh_grade`（S/A/B/C，呼叫 `mesh.py`）、`skin_grade`（A/B/C）、`reskin_candidate`（高模老皮潛力股）與向後相容之 `overall_grade`。

## 2. 公開函式 API
- `read_texture_dimensions(path: Path) -> tuple[int, int] | None`
- `load_skeleton_names(skel_path: Path) -> set[str]`：從 `descr_skeleton.txt` 抽出所有合法動作骨骼名。
- `evaluate_unit_quality(unit, mdb_models, known_skeletons, source_dir, *, grade_a_px=1024, grade_b_px=512, official_fallback_paths=None) -> tuple[str, dict, list[str]]`：回傳 `(overall_grade, checks_dict, sorted_dependency_rel_paths)`。
