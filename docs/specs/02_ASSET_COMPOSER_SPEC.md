# 02 — 子專案 1：美術資產收集器與合成器規格

> **定位**：對應 Monorepo **Sub-project 1（Asset Composer）**。負責逆向解析二進位兵模／貼圖、`Mesh × Skin` 雙維度質檢、換皮與 `ug` 升甲、盾徽 UV 貼合、純離線 WebGL 3D 預覽，以及「動作 → 骨架 → Mesh → 騎乘/Attach」視覺化合成輸出。

---

## 1. 二進位格式解析與雙維度質檢

| 格式 | 解析模組 | 關鍵原理與實測成果 |
| :--- | :--- | :--- |
| **`.pack` v3** | `factory/parsers/packfile.py` | Little-Endian 檔頭 + LZO1X-1 區塊解壓，免解壓包體即可直接索引與抽檔 |
| **`.mesh`** | `factory/parsers/mesh.py` | Boost 二進位序列化 SoA 陣列（`UV 8B`、`BoneWeights 8B`、`Pos 12B`、`BoneIndices 4B`、`Normals/Tangents/Binormals`）；通用偵測演算法於 200 筆真實 LOD0 實測 **199/200（99.5%）** 準確解碼 |
| **`.texture`（雙層貼圖規範）** | `factory/parsers/quality.py` / `reskin.py` | 48-byte 標頭 + DDS。**Body 與 `AttachmentSets` 皆採雙層貼圖**：<br>1. **Diffuse 層**（如 `*_hre.texture`、`*_diff.texture`）：勢力顏色與徽章（未來 AI 換皮主要替換目標）。<br>2. **Normal/Gloss 層**（如 `*_normal.texture`、`*_norm.texture`）：**RGB 通道＝法線（Normal Map）、Alpha 通道＝鏡面光澤強度（Gloss）**。3D 預覽須正確拆解雙層與各自渲染參數，不可將 Alpha 當作透明度，亦須支援關閉光影比對雙層貼圖基準。 |
| **`battle_models.modeldb`** | `factory/parsers/modeldb.py` | 長度前綴可能含空格與 off-by-1 偏移。每個勢力條目固定包含 **Body 雙貼圖槽（Diffuse + `_normal.texture`）+ `.spr` 遠距精靈（Billboard Sprite，非骨架）**，以及 **`AttachmentSets` 雙貼圖槽（`_diff.texture` + `_norm.texture`）**；動作骨架組（如 `MTW2_Slow_2HSwordsman`）位於區塊尾段。 |
| **`descr_mount.txt`** | `factory/parsers/mount.py` | 解析 `rider_offset`、`y_offset`、`class`、`model` 等坐騎數值並去重存入 `config_records` |
| **`.cas` 骨架與動作** | `factory/parsers/cas_anim.py` | 解析 `_skeletons/*.cas` 骨骼階層（`world_pos` / `inv_bind`）與 `pack.dat` 關鍵影格四元數（`nframes × nbones`），並支援 `descr_skeleton.txt` 槽位繼承與 hit events 檢查 |

- **`Mesh × Skin` 雙維度評級**（全庫 1,705 兵種已評級）：
  - **Mesh 素體（單兵 LOD0 三角面數）**：`S` ≥ 1,200、`A` 700–1,199、`B` 350–699、`C` < 350。
  - **Skin 外皮（貼圖尺寸）**：`A` ≥ 1,024px、`B` 512–1,023px、`C` < 512px；篩選 **`💎 優質換皮素體`**。
- **武器 Submesh 拆裝與骨骼（Rig）相容性檢查**：
  - **武器零件與隨身套件分離**：可將 `primaryactive*`、`secondaryactive*`、`primaryinactive*`、`secondaryinactive*`、`shield*` 及隨身配件（`quiver` / `qu`、`bolts`、`scabbard`、`holster`、`equipment0`）連同其壓縮頂點緩衝（Positions、UVs、BoneWeights、BoneIndices）獨立抽出與重組（`experiments/verify_weapon_split_roundtrip.py` 實測 98/98 無損通過）；組裝時以 **Weapon Kit** 連動配對（例如「弓 + 長箭袋」、「十字弓 + 弩箭袋」、「劍 + 劍鞘」），避免無箭袋或錯配穿幫。
  - **骨骼編號簽章檢查**：解析 SoA 尾段 `BoneIndices`（`4x uint8`，`255` 為未使用的第二骨骼槽位）可自動區分標準人形骨架（`max_bone ≤ 20`、`head` 綁定骨頭 `6`、武器綁定骨頭 `20`）、擴充弓弩／火槍／坐騎骨架（`max_bone = 21–25`）與異常改模（如 `max_bone = 254` 或 `head` 遺失骨頭 `6`）。

---

## 2. 換皮、`ug` 升甲與盾徽美術管線（`factory reskin`）

1. **一模多吃（0 額外 VRAM 邏輯重複）**：
   - 同模型跨勢力獨立命名：共用同一組 `.mesh` + `.texture`，各自掛不同名稱與數值（如「一數值多皮」或「同皮多數值」）。
   - 多段升甲（`armour_ug_models`：`ug0` → `ug1` → `ug2`）：透過 `reskin make-ug` 柔光分級染色與對比調整生成多階貼圖。
2. **貼圖互轉與無頭攝影棚兵牌**：
   - `reskin extract / pack`：`.texture` ↔ `.png` 雙向無損封裝（區分 Diffuse 與 `_normal.texture` 通道）。
   - `reskin make-card` / `m2tw-studio`：未來合成 Mod 之大小戰術兵牌（`#UnitName.tga` / `_info.tga`）一律透過**固定 3/4 視角、固定距離與標準打光條件的無頭 3D 拍攝**自動產出，預設支援 **`48x64`（`#unit.tga`）、`160x210`（`_info.tga`）及 HD `256x336` Alpha 半身胸像（Bust）** 規格；既有萃取之兵牌則於 DB 標記 `role_tag='derived_unit_card'` 並隔離存放於 `asset-vault/unit_cards/`，以便新 Mod 剔除或供原樣還原。
   - 盾徽 UV 貼合（規劃 P0）：上傳盾徽 PNG、拖曳 UV 框位置、即時 3D 預覽並批次補齊缺卡。

---

## 3. 純離線 WebGL 3D 檢視器、原版先行 Debug 基準與原子合成工作流

- **原版先行 Debug 標準（Vanilla-First Baseline）**：
  - **執行時序**：待 Repo 整併與 `vanilla@m2tw` 純原版資料庫清理完成後，立即啟動紙娃娃深度垂直解析與無頭兵牌渲染實作。
  - 在紙娃娃雙層貼圖（`Body` 與 `AttachmentSets` 之 Diffuse + `_normal.texture` RGB 法線 / Alpha 光澤）與渲染參數完成 Debug 並鎖定基準前，**僅允許匯入原版（`vanilla@m2tw`）資料**。
  - Debug 優先鎖定原版中光影最複雜且最多勢力共用的模型（`dismounted_gothic_knights`）進行深度垂直解析：WebGL 檢視器須提供 **Unlit（純 Diffuse 關閉光影）** 與 **Normal (RGB) + Gloss (Alpha)** 切換開關，並解析 `.mesh` 材質旗標（如 Alpha-test 鏤空／高光參數），確認基準後才開放後續擴充。
- **純 SHA-256 內部連結**：紙娃娃預覽器與合成器內部一律以 **`sha256`** 呼叫與組裝資產（禁止以檔名／路徑進行內部關聯）。
- **現有 WebGL 1.0 預覽器**：零 CDN 純離線運行，支援 `Body + AttachmentSet` 雙層貼圖（Diffuse + Normal/Gloss）、雙面半球光、1024px 高清貼圖、即時部位開關與變體切換（`#m3dPartsBar`）。
- **漏斗式分層即時合成工作流（先捏士兵、最後決定步／騎乘，可一鍵雙出上／下馬版）**：
  1. **Layer 1｜相容士兵本體（`geometry`）**：以標準人形骨架相容群（`humanoid_std` / 剝離後的 `humanoid_ext`）為基底挑選士兵本體（或鎖定之特殊模型）。
  2. **Layer 2｜外皮與升甲（`surface` + `ug0/1/2`）**：即時套用勢力染色與升甲階級。
  3. **Layer 3｜外觀配件與武器套件（`weapon_kit` / `body`）**：獨立挑選武器、盾牌、箭袋或替換相容士兵本體；跨圖集混搭時由 `factory/composer.py` 自動合圖並重算 UV。
  4. **Layer 4｜步／騎乘與坐騎疊加（獨立選單，最後決定）**：獨立坐騎縮圖牆與「步戰（卸下坐騎）」切換；依 `config_records (kind='modeldb')` 精準綁定坐騎貼圖與塗裝切換選單（`#mountTexSel`），並依 `config_records (kind='mount')` 的 `rider_offset` 加上坐騎根骨骼座標（`bones[0].world_pos`）精準對位騎士，亦可一鍵同時輸出上馬／下馬成對兵種。
  5. **Layer 5｜即時骨架動作播放（已實作）**：結合 `.mesh` `BoneWeights` / `BoneIndices`（`bPrim = bi[v*2+1]` 配 `wPrim = bw[v*2]`）與 `.cas` 關鍵影格軌跡，於 WebGL 內同步播放騎士（`MTW2_*`）與坐騎（`fs_heavy_horse` / `fs_camel`，含 `fs_horse` 槽位繼承回退）動畫。
  6. **輸出**：標準化 **JSON / YAML 資產宣告包**（交由子專案 2 Mod 產生器編譯）。
