🌐 **言語**: [English](ARCHITECTURE.md) | [繁體中文](ARCHITECTURE.zh-TW.md) | **日本語**

# M2EX-Mod-Factory アーキテクチャ仕様書

## 1. コア設計原則
- **パターン**: マイクロカーネル／オーケストレータ ＋ データ指向契約（Data-Oriented Contracts）。
- **厳格な疎結合**: `packages/` 内の各サブモジュールはステートレスかつ純粋 I/O の Python パッケージとし、相互直接インポートを禁止し、`m2tw-core` の契約または JSON / SQLite カタログ経由でのみ連携します。
- **純粋 SHA-256 内部リンク**: 内部のアセット参照・関連・レシピ・DB 結合はすべて `sha256` のみで行い、M2TW の仮想ファイルパスは出力用メタデータとしてのみ保持します。
- **3 層データモデル**:
  1. **Tier 1 — 原子アセット（`sha256`）**: `.mesh`, `.texture`, `.cas`, `.spr`, 音声, パラメータ化可能スクリプトテンプレート。
  2. **Tier 2 — 関連・アセンブリグラフ（`sha256 <-> sha256`）**: `modeldb` バインディング、Weapon Kits、`uses` / `compatible_with` 関係。
  3. **Tier 3 — 構造化パラメータ（`config_records`）**: EDU 統計、`descr_mount`、`descr_skeleton`、EDB／キャンペーン設定。
- **来歴優先順位と著作権マニフェスト**: **`vanilla` > `official_dlc` > `third_party_mod`** の優先順位で重複排除し、生成された Mod ごとに `CopyrightManifest` を出力可能です。
- **2 段階出力境界**: **Factory（Composer）** は独立アセットカプセルを生成し、**Integrator（Compiler）** がターゲット Mod へ安全に統合・Linter 検証します。

---

## 2. アセット分類と処理方針

| 層 / カテゴリ | 例 | 処理方針 |
| :--- | :--- | :--- |
| **Tier 1: 合成・バイナリアトム** | `.mesh`, `.cas`, `.texture`, `.spr` | SoA バイナリ解析、サブメッシュ分割、アトラスパッキング、UV 再マッピング、CAS 重複排除。 |
| **Tier 1 (タグ付): ユニットカード** | `#unit.tga`, `_info.tga` | `derived_unit_card` として分離管理し、生成時は `m2tw-studio` のヘッドレス 3D レンダリングで統一生成。 |
| **Tier 1: 静的アトム** | キャンペーンマップ画像、UI、旗、音声 | `sha256` インデックス化とビルド時のオーバーレイ。 |
| **Tier 1 + Tier 3: スクリプト** | `.nut` (Squirrel) モジュール | 不変テンプレート（`sha256`）と可変パラメータ（`config_records`）の分離。 |
| **Tier 2 / Tier 3** | `modeldb` 関係 / EDU・EDB・キャンペーン設定 | 純粋 `sha256` グラフおよび正規化 `config_records`。 |

---

## 3. ディレクトリ構成

```text
D:\M2TW_Dev\
├── M2EX-Mod-Factory/   # [公開 Git] ツールコード、スキーマ、ドキュメント（ゲームアセット非同梱）
├── m2ex-data-vault/    # [プライベート] テキスト CAS、インデックス、factory.db、著作権マニフェスト
├── asset-vault/        # [ローカル] バイナリ CAS、フォント
├── projects/           # [プライベート] Layer 4 Mod プロジェクト
└── inbox/              # 取り込み待ち Mod ステージング
```

---

## 4. モジュール間データ契約（`m2tw-core`）
`DiagnosticReport`、`AssetIndexEntry`、`MeshDescriptor`、`AtlasResult`、`ModelDBPatch`、`CopyrightManifest` の 6 つの純粋データ契約を介して連携します。

## 5. 開発ガードレール
グローバル状態の禁止、純粋関数優先、厳格な型ヒント、テスト駆動検証（`unittest`）、および `packages/` -> `orchestrator/` -> `shells/` の 3 層境界厳守を徹底します。
