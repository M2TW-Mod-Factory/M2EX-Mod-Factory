# UV Island 跨模組換頭合成與配件配套規格書

> 本文件彙整 2026-12-20 隔離實驗驗證通過的 **「UV Island 肢解 → 圖集重排 → DirectX UV 轉換 → 嚴格邊界檢查」** 規則與實測數據，作為 `packages/m2tw-atlas/m2tw_atlas/uv_island_packer.py` 與 `packages/m2tw-linter/m2tw_linter/mesh_pairing.py` 的正式規格依據。

---

## 一、實測結論：適用邊界到底在哪？

**結論：不限於「同軀幹（`torso_sha256`）」，真正的技術邊界是「同標準人形骨架家族（`rig_family == "humanoid_std"`）」。**

只要來源身體與供體頭部共享相同的 M2TW 標準人形骨架（脖子關節骨座標一致），**跨 Mod、跨文化圈、不同盔甲身體、露臉／全罩頭盔、UV 在不同貼圖槽（`slot 0` 主貼圖或 `slot 1` 附件貼圖）**，全部都能透過 `composite_island_atlas()` 自動無縫合成。

### 4 組隔離實驗實測紀錄
| 案例 | 身體 (A) | 頭部 (B) | 結果與數據 |
| :--- | :--- | :--- | :--- |
| **同素體換色** | `roc_lma_ix` (`d6a5ea51`) | `crpfr` (`2930f083`) | 頭部 UV **`IoU = 1.0000`**，僅佔 `0.76%` 面積，可直接貼 patch。 |
| **同 Mod 自製換頭** | `crpfr` `adv_chivalric_knights` | `crpfr` `adv_dismounted_english_knights` (`slot 0+1`) | 原本 `IoU = 0.2258`（硬貼會失敗）；改用 Slot-Aware **54 塊 UV Island** 打包後縮為單張 **`1024×1024`（只用 `566 px` 高）**，零接縫無瑕疵。 |
| **跨 Mod 雙露臉** | `sship` `armored_swordsmen_ug1` | `roc_lma_ix` `irish_hammermen_ug1` | **22 塊 UV Island** 塞進單張 **`1024×1024`（只用 `591 px` 高）**，暗紅布甲＋愛爾蘭臉部五官／鐵盔 100% 清晰無破圖。 |
| **極限：跨文化異體** | `crpfr` 歐陸全板甲騎士 | `fall_of_constantinople` `sipahi_horse_archers` | **51 塊 UV Island**（`1024×2048`）成功接上頭部與五官；唯一瑕疵是長頭巾垂尾（`head_y_min` 低 `0.197 m`）輕微穿進寬肩甲。 |

---

## 二、嚴格使用條件與硬性防呆（Boundary Guards）

實作於 [`uv_island_packer.py`](../../packages/m2tw-atlas/m2tw_atlas/uv_island_packer.py)：

1. **骨架相容（必要前提）**：僅允許同骨架家族（如 `humanoid_std`）混搭；非人形／坐騎／怪獸骨架禁止直接套用。
2. **DirectX Top-Down UV 轉換（關鍵約定）**：M2TW / `tpose_render` 使用 `x = u × (W - 1)`、`y = v × (H - 1)`（**不做 `1 - v` 翻轉**）。
3. **逐子網格貼圖槽感知（Slot-Aware）**：先依 `u_min >= 0.49` 判斷該子網格落在 `slot 0`（主貼圖）或 `slot 1`（附件貼圖），從正確的貼圖來源裁切（否則會出現下巴內側缺色／黑塊）。
4. **禁止平鋪 Wrap UV 直接裁切（`has_wrapped_uv`）**：子網格若有頂點 UV 超出 `[0, 1]`（例如靠重複平鋪的鎖子甲／布料），`strict=True` 時直接拋出 `ValueError`。
5. **Diffuse + Normal 同步搬移與尺寸檢查**：同一張遮罩同步裁切 Diffuse 與 Normal，且尺寸不符時 `strict=True` 擋下。
6. **共用頂點拆分（`find_shared_vertices`）**：脖子接縫若同時被身體與頭部三角形共用，寫回 `.mesh` 前必須拆點。
7. **圖集尺寸上限（`max_atlas_size = 2048`）**：防止無限膨脹。
8. **長飾物穿模提醒**：若供體 `head_y_min` 顯著低於目標身體 `body_y_max`（例如長頭巾垂尾、大披風，實測差值 `0.197 m`），建議提示人工目視檢查肩甲處是否穿模。

---

## 三、合成階段配件配套檢查閘門

實作於 [`mesh_pairing.py`](../../packages/m2tw-linter/m2tw_linter/mesh_pairing.py)：

- `sword_requires_scabbard`：劍／刀／`dao` → 必須配套劍鞘（`scabbard` / `sheath` / `fodero` / `nozhn` / `saya`）
- `bow_requires_quiver`：弓 → 配套箭袋（`quiver` / `arrow` / `kolchan`）
- `crossbow_requires_bolts`：弩 → 配套弩箭／箭袋（`bolt` / `quarrel` / `quiver`）
- `firearm_requires_kit`：火器 → 配套槍套／彈藥包／火藥角／通條（`holster` / `pouch` / `bandolier` / `ramrod` / `horn` / `sumka`）
- `mounted_requires_tack`（`error` 級）：騎兵 → 必須包含馬蹬／馬鞍／馬具（`stirrup` / `saddle` / `harness` / `bridle` / `barding`）
- `check_texture_bundle()`：確保 `diffuse_sha256`、`normal_sha256`、`att_sha256` 成對與 `uv_hash` 相容。
