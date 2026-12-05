🌐 **語言**: [English](CONTRIBUTING.md) | **繁體中文** | [日本語](CONTRIBUTING.ja.md)

# 參與 M2EX-Mod-Factory 開發指南

歡迎參與！`M2EX-Mod-Factory` 是為 **Medieval II: Total War** 與 **M2EX x64** 引擎（以及未來 OpenM2 生態系）設計的開源工具鏈。

---

## 架構邊界規範

請遵守 [ARCHITECTURE.md](ARCHITECTURE.md) 定義的三層單向依賴：

1. **`packages/m2tw-*`** — 純領域函式庫（不含 UI、不可跨套件循環引用）：
   - `m2tw-core`：大小寫不敏感路徑解析、設定載入、CAS/SQLite 工具
   - `m2tw-indexer`：`.pack` / `.txt` / `.xml` / `modeldb` / `descr_mount` / `EDB` 解析器
   - `m2tw-mesh`：`.mesh` 與 `.cas` 幾何、骨架與 `weapon_kit` 拆裝
   - `m2tw-modeldb`：`battle_models.modeldb` 解析與序列化
   - `m2tw-atlas`：`.texture` ↔ `.png`、`ug0/1/2` 升甲與 32-bit `.tga` 兵牌
   - `m2tw-linter`：零 SQLite 依賴的獨立靜態檢查器
   - `m2tw-studio`：紙娃娃 3D 預覽、語音／建築／戰役工作室服務
2. **`orchestrator/`** — 跨套件管線（`mod_exporter.py`、`m2ex_modules.py`、`nut_compiler.py`、`release_packager.py` 等）。
3. **`shells/`** — CLI（`shells/cli/`）與 Web 介面（`shells/web/`）。

---

## 開發環境與測試

```bash
# Windows
setup_env.bat

# Linux / macOS
bash setup_env.sh
```

提交 PR 前請先執行完整測試：

```bash
python -m unittest discover -s tests -q
```

---

## 新增 M2EX 官方特性支援流程

1. **設定模組（`orchestrator/m2ex_modules.py`）**：於 `M2EX_OFFICIAL_MODULES` 註冊模組鍵與目標路徑並加入序列化邏輯。
2. **EDU / ModelDB 匯出（`orchestrator/mod_exporter.py`）**：在 `_serialize_edu_doc()` 補上新 EDU 欄位。
3. **靜態 Lint 規則（`packages/m2tw-linter/m2tw_linter/linter.py`）**：在 `lint_mod_dir()` / `lint_standalone_mod_baseline()` 補上防呆檢查。
4. **測試（`tests/`）**：補齊單元測試。

---

## 素材與版權紅線

嚴禁將遊戲原版檔案、`.mesh`、`.texture`、`.dds`、`.tga` 或第三方 Mod 資產提交進本倉庫，詳見 [COPYRIGHT_AND_ASSETS.zh-TW.md](COPYRIGHT_AND_ASSETS.zh-TW.md)。
