🌐 **言語**: [English](README.md) | [繁體中文](README.zh-TW.md) | **日本語**

# M2EX-Mod-Factory

> ***Medieval II: Total War* (M2EX x64) 向けのオープンソース Mod ツールチェーン：CAS 重複排除、モジュラー M2EX コンパイラ、No-Code キャンペーン編集、リアルタイム WebGL 3D ペーパードールスタジオ。**

[![License: Apache 2.0](https://img.shields.io/badge/License-Apache%202.0-blue.svg)](LICENSE)
[![Engine: M2EX x64](https://img.shields.io/badge/Engine-M2EX%20x64-green.svg)](#)
[![Stack: Python 3.11 + FastAPI + WebGL](https://img.shields.io/badge/Stack-Python%203.11%20%2B%20FastAPI%20%2B%20WebGL-yellow.svg)](#)
[![Docker: Simple | Traefik | External](https://img.shields.io/badge/Docker-Simple%20%7C%20Traefik%20%7C%20External-blueviolet.svg)](docker-compose.yml)

---

## 主な機能

1. **CAS 重複排除とメッシュ分割（`m2tw-indexer`, `m2tw-mesh`）**
   - ローカル Mod を SHA-256 で重複排除して格納し、独立した `factory.db` ボリューム（`M2EX_CATALOG_DB`）で管理します。
   - `.mesh` を本体と `weapon_kit` パーツに分割して組み換え可能にします。
2. **リアルタイム WebGL 3D ペーパードールスタジオ（`shells/web/static/composer.html`）**
   - 歩兵／騎兵の自動分割デュアル 3D ビューポート、32-bit `.tga` ユニットカード撮影、および **シールド紋章 UV ドラッグボックスプレビュー** を搭載。
3. **公式 M2EX モジュラーエクスポーター & 下馬対応（`orchestrator/m2ex_modules.py`, `mod_exporter.py`）**
   - M2EX 公式モジュールと `can_dismount` / `dismount_*` のシリアライズ、事前 Linter チェックを提供。
4. **No-Code キャンペーン編集・増分デルタ・ブロックマージ（`campaign_service.py`, `campaign.html`）**
   - バニラの `map_regions.tga` + `descr_regions.txt`（112 プロビンス）を解析し、`.tga` 非同梱の DB-only 環境でもプロビンス選択が可能。
   - 4 次元編集、`.nut` 増分デルタ出力、**ブロックのエクスポート／Diff／競合マージ**、**Demo 用アセットレス `.zip` ダウンロード**（Vanilla + 4 Kingdoms DLC 対応）を実装。
5. **レシピ + 必要アセットパックによる自己ビルド配布（`orchestrator/recipe_builder.py`）**
   - `include_runner=True`（自己ビルド `build_mod.py` 同梱）と `include_runner=False`（レシピ単体）の 2 形式に対応。
6. **3 つの動作モード & 3 つの Docker Compose 構成（`M2EX_APP_MODE`）**
   - **`single_user`** / **`multi_user`** / **`demo`**（読み取り専用 Showcase + アセットレスレシピ `.zip` 出力）。
   - [`docker-compose.simple.yml`](docker-compose.simple.yml)（単体 `:8765`）、[`docker-compose.yml`](docker-compose.yml)（Traefik v3 SSL 同梱）、[`docker-compose.external-traefik.yml`](docker-compose.external-traefik.yml)（既存 Traefik 連携）、および [`Dockerfile.remote`](Dockerfile.remote)。
7. **統合 Web スタジオ（`en` / `zh-TW` / `ja`）**
   - 建築スタジオ、キャンペーンエディタ、ボイススタジオ、JSON デバッガ、3 言語マニュアル（`/manual`）、著作権ポリシー（`/copyright`）を収録。

---

## クイックスタート

```bash
# 1. Simple 構成 (:8765)
docker compose -f docker-compose.simple.yml up -d --build

# 2. Traefik v3 SSL 同梱構成 (HTTPS 443)
M2EX_DOMAIN=factory.example.com ACME_EMAIL=you@example.com docker compose up -d --build

# 3. 既存の外部 Traefik ネットワーク連携構成
TRAEFIK_NETWORK=traefik M2EX_DOMAIN=m2ex.example.com docker compose -f docker-compose.external-traefik.yml up -d --build

# 公開 Demo Showcase モード（上記いずれにも適用可能）:
M2EX_APP_MODE=demo M2EX_VAULT_MOUNT_MODE=ro docker compose -f docker-compose.simple.yml up -d --build
```

---

## 著作権・アセットポリシー

ソースコードは [Apache License 2.0](LICENSE) です。ゲーム本体のバイナリアセット（`.dds`, `.tga`, `.mesh`, `.cas`, `.pack`）は一切再配布しません。詳細は [`COPYRIGHT_AND_ASSETS.ja.md`](COPYRIGHT_AND_ASSETS.ja.md) をご覧ください。
