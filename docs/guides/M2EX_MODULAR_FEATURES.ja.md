🌐 **言語**: [English](M2EX_MODULAR_FEATURES.md) | [繁體中文](M2EX_MODULAR_FEATURES.zh-TW.md) | **日本語**

# M2EX 公式モジュール機能・独立 DB Volume・Docker ガイド

---

## 1. M2EX 公式モジュールエクスポーター（`orchestrator/m2ex_modules.py`）

`M2EX_OFFICIAL_MODULES` により `caps_ex`, `toggles_ex`, `descr_ex`, `font_db_ex`, `water_ex`, `water_effects_ex`, `strategy_lighting_ex`, `campaign_ai_db_ex`, `squirrel_scripts` を選択的に出力できます。

## 2. ネイティブ下馬（Dismount）＆ Lint ベースライン

`orchestrator/mod_exporter.py` と `packages/m2tw-linter/m2tw_linter/linter.py` は `can_dismount` / `dismount_*` フィールドおよび `lint_standalone_mod_baseline` による事前検証に標準対応しています。

## 3. 純粋な SQLite `.db` 独立 Volume と SQL サーバー予約インターフェース

- `M2EX_CATALOG_DB`（`docker-compose.yml` では `/data/db/factory.db` として独立マウント）および `paths.catalog_db` により、スキャン済み `.db` ファイルを独立した Volume に保持できます。
- `resolve_db_backend()`（`M2EX_DB_BACKEND`、既定値 `sqlite`）は将来の外部 SQL サーバー拡張用のインターフェースを予約しつつ、現在は SQLite のみをサポートします。

## 4. Docker 中央管理ファクトリー＆オプション Showcase

- **既定（中央管理 Mod ファクトリー）**：`docker compose up -d`
- **オプション（読み取り専用 Showcase）**：`M2EX_VAULT_MOUNT_MODE=ro M2EX_SHOWCASE_READONLY=1 docker compose up -d`
