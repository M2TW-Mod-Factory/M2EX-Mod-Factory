🌐 **言語**: [English](BACKLOG.md) | [繁體中文](BACKLOG.zh-TW.md) | **日本語**

# M2EX-Mod-Factory — バックログと実装状況

> **アーキテクチャ**: [../ARCHITECTURE.ja.md](../ARCHITECTURE.ja.md) ｜ **仕様ハブ**: [README.ja.md](README.ja.md)

---

## 0. 完了済みインフラとマイルストーン（`v0.1` – `test_v61`）

- [x] **4 層分離アーキテクチャとアセット境界の確立**（`packages/m2tw-*` -> `orchestrator/` -> `shells/`、Apache 2.0 + `COPYRIGHT_AND_ASSETS.ja.md`）
- [x] **CAS 重複排除・メッシュ分割・サニタイズ済みリリース DB 出力（`test_v46`, `test_v50`, `scripts/export_release_db.py`）**
  - SHA-256 取り込み、`weapon_kit` 分割、独立 `M2EX_CATALOG_DB`、分離 `runtime.db`（`test_v44`）、公式ベース限定 DB 出力（`test_v57`）。
- [x] **アセットカプセル・アートパック・レシピ自己ビルド配布（`orchestrator/release_packager.py`, `orchestrator/recipe_builder.py`）**
  - `export_unit_capsule`、`export_art_pack`、`package_mod_release`、および `include_runner=True|False` 対応 `export_recipe_bundle` + `build_mod_from_recipe`（`test_v40`, `test_v59`）。
- [x] **設定 DB パースと双方向ラウンドトリップ出力（`test_v19` – `test_v39`, `orchestrator/mod_exporter.py`）**
- [x] **WebGL 3D ペーパードールスタジオ・ヘッドレスユニットカード・統合 Web UI（`composer.html`, `index.html`, `api.py`）**
  - ヘッドレス 3D カード（`test_v52`）、歩兵／騎兵デュアルビューポート（`test_v23`）、**シールド紋章 UV ドラッグプレビュー**（`test_v60`）、JSON デバッガ（`test_v51`）。
- [x] **No-Code キャンペーン編集・バニラ 112 プロビンス解析・ブロックマージ（`test_v53` – `test_v61`）**
  - `map_regions.tga` + `descr_regions.txt`（112 プロビンス）解析 & DB-only 選択（`test_v56`）、4 次元編集 & `.nut` 出力（`test_v58`）、ブロック Diff/Merge（`test_v55`）、Demo 用アセットレス `.zip` ダウンロード（`test_v61`）。
- [x] **M2EX 公式モジュール・下馬機能・3 つの Docker Compose 構成（`test_v47`, `test_v49`, `test_v54`）**
- [x] **ROCSS / Belotool 監査・8 系統累積テクノロジー & Re-arm ランタイム（`v0.7.2`, `tests/unit` 100 passed）**
  - `rocss_audit.py` + `rocss_audit_rules.cue` + `/api/rocss/*`、および `orchestrator/squirrel_tech.py`（`m2ex_tech.nut`）を実装。
- [x] **30 Mod ビジュアル図鑑（`codex.kiwireich.com`）と重複排除メッシュ逆引き索引**
  - 30 Mod 重複排除 **10,704 メッシュ**・**24,542 スキン組合せ**を公開し、`enrich_roles.py`、`mesh_crossref.py`、`/api/catalog/meshes`、2D ユニットマトリクス生成器を実装。
- [x] **`kiwi_mod_v1_0` 軍制マトリクス・勢力固有機構・海戦/攻城設計書（[`docs/kiwi_mod_v1_0/`](../kiwi_mod_v1_0/README.md)）**
  - `UNIT_MATRIX_AND_TECH_BIAS.md`、`TECH_GOODS_AND_REARM_SPEC.md`、38 勢力 `military_systems/*.md`、`UI_ARCHITECTURE_AND_MOD_CORPUS.md` 等を整備。

---

## 1. 今後の残タスク

- [ ] **Phase 1 PIM 3 カラム UI と 2D マトリクス Mesh バインドパイプライン**
- [ ] **`M2EX.exe` キャンペーン実機ベンチマーク（`E1`–`E8`）**
- [ ] **`multi_user` モード向けブロック承認・ロールバック履歴の永続化**
- [ ] **Layer 4 歴史 Mod コンテンツのローカル Vault 整理**
