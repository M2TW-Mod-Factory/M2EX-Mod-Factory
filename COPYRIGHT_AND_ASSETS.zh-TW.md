🌐 **語言**: [English](COPYRIGHT_AND_ASSETS.md) | **繁體中文** | [日本語](COPYRIGHT_AND_ASSETS.ja.md)

# 版權聲明、致謝清單與素材立場

> **程式碼、基礎結構資料庫（DB）、M2EX 擴充與原始遊戲二進位素材之明確邊界**

1. **原創工具程式碼（Apache License 2.0 授權）**  
   本倉庫內所有程式碼、JSON/CUE Schema、解析器、編譯器、Linter、WebGL 3D 預覽器與技術文件皆為原創開發，採 [Apache License 2.0](LICENSE) 開源釋出。

2. **可隨 Release 發布之基礎索引 DB 與 M2EX 相關資料**  
   官方 Release 可隨附一份**淨化後的基礎中繼資料庫（`factory.db`）**，僅收錄結構化參考資料（勢力鍵值、兵種數值、預先烘焙的行省選取座標 `x/y/bbox` 與 SHA-256 索引雜湊），且範圍嚴格限定於：
   - **`vanilla@m2tw` 原版與官方 *Kingdoms* 四大資料片**（Americas、British Isles、Crusades、Teutonic）— *Creative Assembly / SEGA*
   - **M2EX 引擎擴充（`m2ex@1.5.3.0`）與 `.nut` 腳本模組資料** — *M2EX 引擎開發團隊與貢獻者*  
   此索引資料庫**不包含**任何原始遊戲美術貼圖、3D 模型、音效或 `.pack` 封包檔。

3. **絕不散發原始遊戲二進位檔與第三方 Mod 素材**  
   本倉庫與 Release **完全不包含、不打包、亦不提供下載**任何受版權保護之二進位資產（`.dds`、`.tga`、`.cas`、`.mesh`、`.anim`、`.pack`、`.bik`、`.mp3` 等），包含但不限於：
   - **Creative Assembly / SEGA**（*Medieval II: Total War* 主程式與 Kingdoms 資料片），
   - **M2EX 引擎開發團隊**（除明確授權可隨附之 SDK 文件/模組清單外），或
   - **任何社群歷史 Mod 作者群**（如 ROCSS、Stainless Steel、Tsardoms、1648、DLV 等）。

4. **使用者本機責任與程式層隔離機制**  
   - 所有使用者均須自行合法購買遊戲本體，並從原作者官方管道取得所需第三方 Mod。
   - 原始遊戲二進位資產僅存於使用者本機 CAS 資產庫（`asset-vault/`），永不納入本公開倉庫。
   - `scripts/export_release_db.py` 會在匯出發布用 `factory.db` 時自動移除第三方 Mod、個人專案與本機磁碟路徑。
   - 打包工具（`orchestrator/release_packager.py`）內建 `scope` 與 `source_tier` 過濾機制，預設排除第三方授權素材。
   - 公開部署線上 Showcase（`M2EX_APP_MODE=demo` / `M2EX_SHOWCASE_READONLY=1` + `:ro` 掛載）時，寫入與匯出 API 一律回傳 `HTTP 403`。

5. **致謝名單與即時處理**  
   謹此向 **Creative Assembly / SEGA**（*Medieval II: Total War* 原版與 *Kingdoms* 資料片）、**M2EX 引擎開發團隊**（現代化引擎擴充與 Squirrel 腳本執行期）以及長期耕耘 M2TW 社群的 Mod 前輩致敬。若對任何致謝標註或引用有疑慮，歡迎隨時透過 Issue 聯繫，我們會立即修正。
