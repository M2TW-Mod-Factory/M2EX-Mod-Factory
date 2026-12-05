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

---

## 1. 剩餘待辦項目

- [ ] **`M2EX.exe` 戰役層實機驗證（`E1`–`E8`）**
  - 實機壓測 449 省回合效能（`E3`）、條頓轉普魯士實機換皮（`E5`）、Squirrel 存檔持久化（`E6`）等項目。
- [ ] **多人模式（`multi_user`）積木審核與回滾持久化**
  - 將 `campaign_block.json` 的合併歷史寫入 `runtime.db` 以支援團隊審核（Approval）與回滾（Rollback）。
- [ ] **Layer 4 歷史 Mod 內容匯入整理**
  - 於使用者本機 Vault 匯入與分層整理歷史 Mod（如 *1648*、*Tsardoms*、*Italian Wars*、*Bulat Steel* 等）。
