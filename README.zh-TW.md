🌐 **語言**: [English](README.md) | **繁體中文** | [日本語](README.ja.md)

# M2EX-Mod-Factory

> **專為《中世紀 2：全面戰爭》（M2EX x64）打造的開源 Mod 工具鏈：支援 CAS 資產去重、模組化 M2EX 編譯器、No-Code 戰役積木編輯器與即時 WebGL 3D 紙娃娃工坊。**

[![License: Apache 2.0](https://img.shields.io/badge/License-Apache%202.0-blue.svg)](LICENSE)
[![Engine: M2EX x64](https://img.shields.io/badge/Engine-M2EX%20x64-green.svg)](#)
[![Stack: Python 3.11 + FastAPI + WebGL](https://img.shields.io/badge/Stack-Python%203.11%20%2B%20FastAPI%20%2B%20WebGL-yellow.svg)](#)
[![Docker: Simple | Traefik | External Traefik](https://img.shields.io/badge/Docker-Simple%20%7C%20Traefik%20%7C%20External-blueviolet.svg)](docker-compose.yml)

---

## 核心能力

1. **CAS 內容定址去重與網格拆分（`m2tw-indexer`, `m2tw-mesh`）**
   - 將本機 Mod（`.pack`、`.zip/.7z/.rar`、資料夾）掃描進 SHA-256 去重倉庫，保留可逆轉的 `<mod_name>@<version>.json` 清單。
   - 自動拆分 `.mesh` 為主體骨架與獨立 `weapon_kit` 武器/盾牌配件，供混搭組裝；`factory.db` 獨立掛載（`M2EX_CATALOG_DB`）。
2. **即時 WebGL 3D 紙娃娃工坊（`shells/web/static/composer.html`）**
   - 零 CDN WebGL 1.0 渲染器（支援 **Unlit / Vanilla / Enhanced ACESFilmic + Normal**）、32-bit RGBA `.tga` 兵牌截圖、步騎雙視角自動切換與 **盾徽 UV 拖拉框預覽**。
3. **M2EX 官方模組化匯出與戰術下馬（`orchestrator/m2ex_modules.py`, `mod_exporter.py`）**
   - 可選擇性組合匯出 M2EX 官方模組，並完整支援原版引擎 `can_dismount` / `dismount_*` 與靜態 Linter 檢查閘門。
4. **No-Code 戰役快照編輯器、增量抽換與積木合併（`campaign_service.py`, `campaign.html`）**
   - 解析真實原版 `map_regions.tga` + `descr_regions.txt`（112 個行省），並支援無圖資 DB-only 省份選取模式。
   - 支援 4 維度編輯（民族、文化、宗教、資源）即時推導 AOR `hidden_resources` 與建築／兵種、Scoped Incremental Delta（如條頓轉普魯士 `.nut`）、**積木匯出 / 語意 Diff / 逐衝突 Merge**，以及 **Demo 模式一鍵下載無素材自解 `.zip`**（支援 Vanilla + 4 大 Kingdoms DLC）。
5. **「定義 + 自解行程 + 必要美術包」自建 Mod（`orchestrator/recipe_builder.py`）**
   - 支援**附帶自解腳本（`include_runner=True`）**與**純配方版（`include_runner=False`）**兩種發布形式；玩家在本機執行 `build_mod.py` 即可結合原版／DLC 資產自動長出可玩 Mod。
6. **三種應用模式與三種 Docker Compose 部署（`M2EX_APP_MODE`）**
   - **`single_user`**（單機個人）、**`multi_user`**（團隊協作）、**`demo`**（公開展示唯讀，允許試玩與下載無素材配方 `.zip`，寫檔 API 回傳 `HTTP 403`）。
   - 三套 Compose：[`docker-compose.simple.yml`](docker-compose.simple.yml)（直連 `:8765`）、[`docker-compose.yml`](docker-compose.yml)（內含 Traefik v3 SSL）、[`docker-compose.external-traefik.yml`](docker-compose.external-traefik.yml)（掛入主機既有 Traefik），另附遠端 `git clone` 專用 [`Dockerfile.remote`](Dockerfile.remote)。
7. **整合式三語 Web 工坊（`zh-TW` / `en` / `ja`）**
   - 含建築工坊、戰役編輯器、語音工作室、JSON Debugger、三語手冊（`/manual`）與版權政策頁（`/copyright`）。

---

## 快速啟動

### 本機執行（Windows / Linux）

```bat
:: Windows
setup_env.bat
python -m unittest discover -s tests -q
Launch_GUI.bat
```

```bash
# Linux / headless
bash setup_env.sh
python3 -m unittest discover -s tests -q
uvicorn shells.web.api:create_app --factory --host 0.0.0.0 --port 8765
```

### Docker 部署（Simple / 內含 Traefik / 既有外部 Traefik）

```bash
# 1. Simple 單機直連版 (:8765)
docker compose -f docker-compose.simple.yml up -d --build

# 2. 內含 Traefik v3 SSL 版 (HTTPS 443)
M2EX_DOMAIN=factory.example.com ACME_EMAIL=you@example.com docker compose up -d --build

# 3. 搭配主機既有 Traefik 網路版
TRAEFIK_NETWORK=traefik M2EX_DOMAIN=m2ex.example.com docker compose -f docker-compose.external-traefik.yml up -d --build

# 公開唯讀 Demo Showcase（可搭配任一套 Compose）：
M2EX_APP_MODE=demo M2EX_VAULT_MOUNT_MODE=ro docker compose -f docker-compose.simple.yml up -d --build
```

---

## 版權聲明與素材邊界

本專案程式碼採 [Apache License 2.0](LICENSE) 開源；Release 可隨附淨化後之原版／Kingdoms DLC／M2EX 結構化索引 DB（由 [`scripts/export_release_db.py`](scripts/export_release_db.py) 產生），**絕不含任何受版權保護之二進位遊戲美術與模型資產**。完整致謝與政策請見 [`COPYRIGHT_AND_ASSETS.zh-TW.md`](COPYRIGHT_AND_ASSETS.zh-TW.md)。
