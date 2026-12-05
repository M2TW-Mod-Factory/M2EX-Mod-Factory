# M2EX-Mod-Factory Dev Diary（開發日誌原始紀錄）

> 用途：記錄本專案開發過程中的關鍵決策、踩坑、結構重構、實測數據與待辦方向（保留原始開發脈絡，未經潤稿，供後續整理或改寫使用）。

---

## 1. 核心目標與架構哲學
- **最終目標**：建立一個「資料驅動（JSON-driven）」的 M2TW / M2EX Mod 工廠。除了不可再分割的最小原子單位（單一 `.mesh` / `.cas` / `.texture` / 骨架動畫等）外，整個 Mod 應可透過設定好的 JSON 規格直接重組生成一模一樣的 Mod，並區分原版（Vanilla）與 M2EX 擴充限制。
- **唯讀乾淨底座 + 嚴格 SHA-256 關聯**：
  - `vanilla@m2tw` 永遠保持唯讀純淨（共 `28,443` assets、`38,450` file refs），清除了早期混入的非原版垃圾（曾透過 GC 清掉 `20,063.4 MB` 非原版空間）。
  - 所有資源關聯（`asset_relations`）強制要求 **純 64 字元 SHA-256 邊**（`non_sha256_edges = 0`），不允許用檔名模糊比對或硬編碼猜測（曾抓出 `european_armored_horse_lod0.mesh` 是原版遺留未引用垃圾檔，而 `modeldb` 實際透過 SHA-256 連結到 `mount_armoured_horse_lod0.mesh`）。
- **原子化 Code 原則**：
  - 將原本耦合在 `factory/` 與 `gui/` 的程式碼重構拆為獨立原子套件：`packages/m2tw-core`、`m2tw-indexer`、`m2tw-mesh`、`m2tw-modeldb`、`m2tw-atlas`、`m2tw-linter`、`m2tw-studio`、`orchestrator`、`shells/{cli,web}`。
  - 通用功能抽成獨立小模組（如 `cas_idx.py`、`relations.py`、`engine_limits.py`、`material_upgrade.py`），上層只負責組裝調用。

---

## 2. 關鍵技術突破與實作紀錄

### A. 紙娃娃系統（Paperdoll 3D WebGL）與雙軌步騎分離
- 修正 2:1 UV 縮放、`modeldb` 貼圖配對、`envmap_generic.texture`、`skeletons.dat` fallback（共拉出 `111` 條骨架），並加入動畫法線與馬鞍 `rider_offset` 即時追蹤。
- 將原本混在一起的骨架拆為兩條平行軌道：
  - **步兵軌道（Infantry Track）** 與 **騎兵軌道（Cavalry Track + 坐騎選擇）**，各有獨立開關與垂直分隔線。
  - **武器與骨架連動**：切換步兵或騎兵骨架時，可選武器庫會自動依該骨架相容類型篩選。
- **重要發現（原版畫質真相）**：
  - 原本以為原版兵種糊是因為模型差，但實測將未經任何修改的原版 `Dismounted Gothic Knights`（`5,088` 頂點、`1024×1024` 原生貼圖）放進 Three.js WebGL（PBR `MeshStandardMaterial` + 完整 `_normal` 法線與 Alpha 高光遮罩解碼 + 三點棚拍光影 + `ACESFilmicToneMapping` + 抗鋸齒），畫面極度銳利立體。
  - 對比獨立隔離實驗（`D:\M2TW_Dev\_hd_experiment_gothic`，`Original / 1K / 2K / 4K`）後發現：純靠 Pillow Lanczos 插值放大對 `1024` 原圖視覺提升有限，真正拉開世代差距的是 **Renderer 的高光、法線倍率與 ACES 色調映射**。

### B. 建築工坊（`🏛 建築工坊`）與戰術建築 3D 解析
- 實作完整 `edb.py` + `buildings_text.py` 解析器，將 `export_descr_buildings.txt` 與 UTF-16LE 本地化名稱、建築圖示（`has_building_icon = 684`）、招募兵種（`recruits_unit = 486`）、前置建築關係（`requires_building`）結構化存入 `factory.db`。
- 實作靜態 `.cas` 3D 建築解析器（`cas_mesh.py`）與獨立服務/UI（`building_service.py`、`buildings_api.py`、`buildings.html`），可直接於 `http://192.168.31.31:8765/api/buildings/ui` 預覽建築樹、圖示與 3D `.cas` 模型。
- 確認戰術地圖大城市並非單一大模型，而是「積木拼裝」：`data/settlements/<culture>/...`（`.world` / `.worldpkgdesc` 等佈局）+ 模組化城牆/塔樓/城門 `.cas` + `descr_building_battle.txt` 對應建築 `.cas`。

### C. 文化、派系、宗教與原版 `modeldb` 健檢
- 實作動態文化解析（`cultures.py`、`factions.py`、`building_battle.py`），**不寫死原版 5 種文化 enum**，可支援 M2EX 任意擴充文化數。
- 重建 `factory.db` 後：`config_records` 涵蓋 `modeldb: 701`、`edu: 413`、`building_battle: 178`、`skeleton: 111`、`edb: 64`、`faction: 24`、`mount: 11`、`culture: 6`、`belief: 3`；`asset_relations` 共 `44,647` 條。
- 實測全庫 `701` 筆 `modeldb` 紀錄：**`MISSING_MESH_PATHS = 0`、`MISSING_TEX_PATHS = 0`**，原版核心關聯鏈 100% 完整。

### D. M2EX 版本追蹤與原版/擴充限制審核
- 本機實裝 M2EX 追蹤為 **`m2ex@1.5.3.0`**（官方版號：**`REX/M2EX HD Hotfix #1`**，`source_tier = "m2ex_ext"`），完整隔離寫入 `m2ex_version.json` 與 `m2ex@1.5.3.0.json`（含 `7` 個 `*_ex` 設定檔與 `38` 張 `data/ui_hd/` PNG），不污染 `vanilla@m2tw`。
- 建立 `engine_limits.py` + `engine_limits.json` + `limits_audit.py`，記錄並區分 `verified_in_local_ex`（本機實測）與 `documented_m2ex_release`（官方說明）：
  - **Vanilla 硬上限**：文化 `7`（本傳 `5`）、派系 `31`、宗教 `6`、單軍隊編制 `20`、EDU 兵種 `500`、EDB 建築樹 `128`、單樹等級 `9`、隱藏資源 `64`、地圖區域 `199`（`510×510` px）、特性 `9` 級 / 隨從 `8` 個。
  - **M2EX 放寬**：解除上述多數上限，支援 `20/40` 與 `40/40` 編制、`max_factions`、`universal` 3 級升甲、PBR 地形 / SSAO / Soft Shadows / Volumetrics / WaveWorks HD 水面等。
  - 組裝與 Linter 可依 `target_runtime="vanilla"` 或 `"m2ex"` 自動辨識違規與必填 `descr_ex.txt` / `descr_caps_ex.txt` 開關。

### E. 自動材質強化與 `.texture` 匯出工具（`upgrade-textures`）
- 針對 M2EX 尚未開放兵種 shader 高光/法線倍率的現況，建立純 SHA-256 驅動的 `material_upgrade.py` 與 `upgrade-textures` CLI。
- 原版統計：`vanilla@m2tw` 共 `6,743` 個 `.texture` 檔（`5,516` 個唯一 SHA，約 `2,494.97 MB`），其中 Normal 貼圖 `633` 個（`848.74 MB`）；兵種+坐騎關聯貼圖 `584` 個 SHA（其中 Normal `74` 個 SHA，約 `89.68 MB`）。
- 4 執行緒 `--dry-run` 實測：原解析度強化約 `210.05 ms/blob`（兵種+坐騎 `584` 個約 `122.7s`，全原版 `5,516` 個約 `1,158.7s`）；2K 升頻約 `247.04 ms/blob`（兵種+坐騎約 `144.3s`，全原版約 `1,362.7s`）。

---

## 3. 後續方向（待推進）
1. **戰術大城市 3D 拼積木預覽**：解析 `data/settlements/`（`.worldpkgdesc` / `.world`）與 `descr_building_battle.txt`，在 WebGL 裡依城市等級與建築清單拼出完整戰術城市。
2. **向 M2EX 作者（Pannoniae）提案純視覺 `descr_ex.txt` 參數**：隨 Showcase（雙軌紙娃娃 + 建築拼積木 + 原版 PBR/ACES 對比）一起提出 `unit_normal_strength`、`unit_specular_scale`、`unit_albedo_scale`、`tone_mapping_mode`，讓全遊戲不需重匯出 GB 級貼圖即可直出高質感。
3. **補齊剩餘結構化 Parser**：`descr_strat.txt`、`descr_regions.txt`、`export_descr_character_traits.txt`、`export_descr_ancillaries.txt`、`data/text/*.txt` 等，朝「全 Mod JSON 完整一鍵重建」前進。
