🌐 **言語**: [English](CONTRIBUTING.md) | [繁體中文](CONTRIBUTING.zh-TW.md) | **日本語**

# M2EX-Mod-Factory コントリビュートガイド

`M2EX-Mod-Factory` は **Medieval II: Total War** および **M2EX x64** エンジン（将来の OpenM2 エコシステムを含む）向けのオープンソース・ツールチェーンです。

---

## アーキテクチャ境界

[ARCHITECTURE.md](ARCHITECTURE.md) で定義された 3 層構造を遵守してください：

1. **`packages/m2tw-*`** — 純粋なドメインライブラリ（UI 非依存・循環参照禁止）
2. **`orchestrator/`** — 複数パッケージを協調させるパイプライン（`mod_exporter.py`, `m2ex_modules.py`, `release_packager.py` など）
3. **`shells/`** — CLI（`shells/cli/`）および FastAPI Web UI（`shells/web/`）

---

## セットアップとテスト

```bash
# Linux / macOS
bash setup_env.sh
python -m unittest discover -s tests -q
```

---

## 著作権・アセットに関するルール

ゲーム本体のファイルや `.mesh` / `.texture` / `.dds` / `.tga`、サードパーティ Mod のアセットをリポジトリにコミットしないでください。詳細は [COPYRIGHT_AND_ASSETS.ja.md](COPYRIGHT_AND_ASSETS.ja.md) を参照してください。
