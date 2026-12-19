🌐 **語言**: [English](BACKLOG.md) | **繁體中文** | [日本語](BACKLOG.ja.md)

# M2EX-Mod-Factory — 開發進度與待辦清單（Backlog）

> **架構規範**：[../ARCHITECTURE.zh-TW.md](../ARCHITECTURE.zh-TW.md) ｜ **規格總覽**：[README.zh-TW.md](README.zh-TW.md)

---

## 0. 已完成之基礎設施與里程碑（`v0.1` – `test_v61`）

- [x] **四層解耦架構與資產邊界隔離**（`packages/m2tw-*` -> `orchestrator/` -> `shells/`，Apache 2.0 程式碼授權 + `COPYRIGHT_AND_ASSETS.zh-TW.md` 明確區分程式碼、淨化基礎 DB 與本機二進位資產）
- [x] **CAS 去重、網格拆分與淨化 Release DB 匯出（`test_v46`, `test_v50`, `scripts/export_release_db.py`）**
  - SHA-256 掃描與可逆清冊、`weapon_kit` 網格拆分、獨立 `M2EX_CATALOG_DB` Volume、分離式 `runtime.db`（`test_v44`），以及只含原版／DLC／M2EX 之淨化 DB 匯出（`test_v57`）。
- [x] **獨立資產膠囊、美術包與「配方自建 Mod」雙模式（`orchestrator/release_packager.py`, `orchestrator/recipe_builder.py`）**
  - `export_unit_capsule`、`export_art_pack`、`package_mod_release`，以及支援 `include_runner=True|False` 的 `export_recipe_bundle` + `build_mod_from_recipe`（`test_v40`, `test_v59`）。
- [x] **完整設定檔解析與雙向回寫（`test_v19` – `test_v39`, `orchestrator/mod_exporter.py`）**
  - `EDB`、`descr_strat`、`descr_regions`、`descr_sm_factions`、`strings.bin` / UTF-16LE `export_units.txt`、`battle_models.modeldb`。
- [x] **WebGL 3D 紙娃娃工坊、無頭 3D 兵牌與整合 Web Studio（`composer.html`, `index.html`, `api.py`）**
  - Unlit / Vanilla / Enhanced (ACESFilmic + Normal)、32-bit RGBA `.tga` 無頭 3D 兵牌渲染（`test_v52`）、步騎雙視角自動分割（`test_v23`）、**盾徽 UV 拖拉框預覽**（`test_v60`）、JSON Debugger（`test_v51`）、建築／戰役／語音分頁與三語手冊。
- [x] **No-Code 戰役快照編輯器、原版 112 行省解析與積木合併（`test_v53` – `test_v61`）**
  - 真實解析 `vanilla@m2tw` 的 `map_regions.tga` + `descr_regions.txt`（112/112 行省）並支援無圖資 DB-only 選省（`test_v56`）。
  - 4 維度編輯即時推導 AOR `hidden_resources` 與建築／兵種，並輸出 `descr_regions.txt` / `descr_strat_patch.txt` / `.nut`（`test_v58`）。
  - 可攜式積木匯出、語意 Diff 與逐衝突 Merge（`test_v55`）。
  - Demo 模式支援 Vanilla + 4 大 Kingdoms DLC 切換與無素材自解 `.zip` 下載（`test_v61`）。
- [x] **M2EX 官方模組匯出、原版下馬與三套 Docker Compose（`test_v47`, `test_v49`, `test_v54`）**
  - 9 個 M2EX 官方模組、已於 `M2EX.exe` 實機通過的 `Alt+3` 戰術下馬。
  - `M2EX_APP_MODE`（`single_user` / `multi_user` / `demo`）與 `docker-compose.simple.yml` / `docker-compose.yml` / `docker-compose.external-traefik.yml` + `Dockerfile.remote`。
- [x] **ROCSS / Belotool 深度健檢、8 線累積科技與 Re-arm 運行時（`v0.7.2`, `tests/unit` 100 passed）**
  - 整合 `rocss_audit.py` + `rocss_audit_rules.cue` + `/api/rocss/*` 自動化健檢與修復工具。
  - 新增 `orchestrator/squirrel_tech.py`（`m2ex_tech.nut` 8 科技線每回合累積、建築／資源產出與發明戰術解鎖）並對接 `squirrel_campaigns.py` / `squirrel_logistics.py`。
- [x] **30 Mod 視覺圖鑑（`codex.kiwireich.com`）與去重 Mesh 反向索引**
  - 完成 30 個 Mod 去重後 **10,704 個獨立 Mesh**、**24,542 組派系皮膚**之視覺圖鑑（含 `SK-STR` 戰略圖模型、坐騎／攻城器、頭盔變體去重與 `SK-01` 女性策展篩選）。
  - 實作 `enrich_roles.py`、`mesh_crossref.py`、`/api/catalog/meshes`、Web 端 Mesh 詳情與 `tree_blueprint.html` 2D 兵種矩陣產生器。
- [x] **`kiwi_mod_v1_0` 完整軍制、外交轉型與海陸攻城藍圖（[`docs/kiwi_mod_v1_0/`](../kiwi_mod_v1_0/README.md)）**
  - 完成 `UNIT_MATRIX_AND_TECH_BIAS.md`、`TECH_GOODS_AND_REARM_SPEC.md`、38 國 `military_systems/*.md`、`FACTION_UNIQUE_MECHANICS.md`、`ETHNICITIES.md`、`MERCENARIES_FRAMEWORK.md`、`NAVAL_FRAMEWORK.md`、`SIEGE_FRAMEWORK.md`、`KING_HERO_MESHES.md` 與 `UI_ARCHITECTURE_AND_MOD_CORPUS.md`。
- [x] **`teutonic_prussia_exp_b20` Re-arm 核心機制實機驗證通過（2026-12-16）**
  - 修正 `m2ex_rearm_ui.nut` 的 `sett.tileX` / `sett.tileY` 與 `sett.character(sci)` 皇室檢查後，`UNIT::retype` 原位換裝、每回合一次鎖定、不滿足條件返灰、冊封將軍與右鍵兵牌掛載均實機成功。
- [x] **心智圖藍圖工具架構重構（`shells/web/static/tree_blueprint.html`，2026-12-19）**
  - 改為 `專案 ▸ 勢力` 獨立快照＋「複製勢力…」（可選範圍／保留或清空美術包連結／ID 前綴），建築樹支援整枝拆除，兵種樹拆分「單向兵模升級 `→`」與「側向武器群組 `⇄`」，並將美術包與細節設定收進單一 Item 詳情視窗（已通過 `node --check`）。

---

## 1. 剩餘待辦項目

- [ ] **`m2ex_rearm_ui.nut` 面板美化與完整兵種變化矩陣**
  - `b20` 核心機制已跑通，待用 `::UI.pushStyle` 調整羊皮紙／暗金樣式、顯示金錢＋物資消耗／存量，並補齊完整兵種轉換線。
- [ ] **瀏覽器實機驗證新版 `tree_blueprint.html` 互動與 DB 同步**
  - 驗證專案／勢力切換、跨勢力複製、整枝拆除、側向武器增刪與 Item 細設視窗回寫專案 DB。
- [ ] **`kiwi_mod_v1_0`（`patch_05`）實機收尾與 `E1–E8` 壓測**
  - 補錄 `kiwi_mod_v1_0_patch_01–05.zip` 最新 `system.log` 戰役／戰鬥驗證結果。
- [ ] **多人模式（`multi_user`）積木審核與回滾持久化**
  - 將 `campaign_block.json` 的合併歷史寫入 `runtime.db` 以支援團隊審核（Approval）與回滾（Rollback）。
- [ ] **Layer 4 歷史 Mod 內容匯入整理**
  - 於使用者本機 Vault 匯入與分層整理歷史 Mod（如 *1648*、*Tsardoms*、*Italian Wars*、*Bulat Steel* 等）。
