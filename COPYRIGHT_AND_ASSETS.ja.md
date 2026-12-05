🌐 **言語**: [English](COPYRIGHT_AND_ASSETS.md) | [繁體中文](COPYRIGHT_AND_ASSETS.zh-TW.md) | **日本語**

# 著作権・謝辞およびアセットに関するポリシー

> **ツールコード・構造化 DB インデックス・M2EX 拡張・ゲーム本体バイナリアセットの明確な分離**

1. **オリジナルツールのみ収録（Apache License 2.0）**  
   本リポジトリ内のすべてのソースコード、JSON/CUE スキーマ、パーサー、コンパイラ、Linter、WebGL 3D ビューア、ドキュメントはオリジナル著作物であり、[Apache License 2.0](LICENSE) の下で提供されます。

2. **リリース同梱可能なベース DB インデックスおよび M2EX メタデータ**  
   公式リリースには、以下の公式ベースおよび M2EX 拡張に限定した**サニタイズ済みベース DB（`factory.db`）**（勢力キー、ユニット統計、事前計算済みプロビンス選択座標 `x/y/bbox`、SHA-256 インデックスハッシュ等の構造情報のみ）を同梱する場合があります：
   - **`vanilla@m2tw` および公式 *Kingdoms* DLC 4 作品**（Americas / British Isles / Crusades / Teutonic）— *Creative Assembly / SEGA*
   - **M2EX エンジン拡張（`m2ex@1.5.3.0`）および `.nut` スクリプトモジュール** — *M2EX 開発チーム・コントリビューター*  
   このベース DB にはテクスチャ・3D メッシュ・音声・`.pack` アーカイブ等のバイナリアセットは一切含まれません。

3. **ゲーム本体バイナリ・サードパーティ製 Mod アセットの非再配布**  
   本リポジトリおよびリリースは、**Creative Assembly / SEGA**、**M2EX 開発チーム**、または各コミュニティ Mod 制作者に帰属するバイナリアセット（`.dds`, `.tga`, `.cas`, `.mesh`, `.anim`, `.pack` 等）を**一切再配布しません**。

4. **ローカル運用と技術的分離**  
   - ユーザーは *Medieval II: Total War* を正規に入手し、サードパーティ製 Mod も制作元の公式配布元から取得する必要があります。
   - `scripts/export_release_db.py` はサードパーティ Mod・個人プロジェクト・ローカルパスを除外してリリース用 `factory.db` を生成します。
   - `orchestrator/release_packager.py` は `scope` と `source_tier` フィルタによりサードパーティ素材を自動的に除外します。
   - 公開 Showcase モード（`M2EX_APP_MODE=demo` / `M2EX_SHOWCASE_READONLY=1` + `:ro` マウント）では書き込み・出力 API はすべて `HTTP 403` を返します。

5. **謝辞**  
   *Medieval II: Total War* を生み出した **Creative Assembly / SEGA**、M2EX 拡張を開発された **M2EX 開発チーム**、および M2TW Mod コミュニティの皆様に深く感謝いたします。
