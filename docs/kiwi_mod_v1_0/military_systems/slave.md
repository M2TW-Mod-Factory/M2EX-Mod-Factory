# `slave` 獨立勢力／自由城／海盜與叛軍（Rebels & Independents）— 多區塊定案軍制表

- **四碼代碼**：`slave`（M2EX 引擎唯一保留字）
- **定位**：全圖非 37 個主權國家的 **「在野武裝大集合（Superset）」**。
- **核心原則**：
  1. 各地區產出當地對應的 **基礎民兵（9 大外觀群）** 與 **地區民族（`aor_` 無甲～輕甲）**。
  2. 傭兵熱區混合配置 **職業傭兵（`merc_`）**。
  3. **純 Spawn 文化圈 `slave` 高階統治者精銳（不可招募）**：各文化區塊設 1–2 支 `ownership { slave }`、**不進任何 `EDB` 建築與 `descr_mercenaries.txt`**，專供開局 `descr_strat.txt` 名城守軍與大型起義 `spawn_army` 使用。
  4. **嚴格隔離**：絕不出現 37 主權國家的專屬名號軍團（如金羊毛、王家近衛、耶尼切里）。

---

## 一、`slave` 多區塊地理配置總表

| 地理區塊 | 覆蓋區域 | 基礎民兵／叛軍 | 地方 `aor_` 輕甲 | 傭兵熱區可混編 (`merc_`) | 純 Spawn 高階 `slave` 精銳（不可招募） |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **1. 不列顛／凱爾特區** | 英、蘇邊境、愛爾蘭、威爾斯 | 群 1 民兵／盜匪弓手 | `eth_welsh`、`eth_scottish_gael`、`eth_irish` | 愛爾蘭 `Kern`、高地 `Gallowglass` | `slv_brit_baron_knights`（不列顛叛亂男爵重騎＋`dismount`） |
| **2. 西歐／低地與自由市** | 法、低地、神羅西部自由市 | 群 2 / 群 3 民兵 | `eth_flemish_walloon`、`eth_swiss` | 自由連隊、`Landsknechte`、瑞士方陣 | `slv_west_free_knights`（帝國／自由市叛將鐵甲騎士）<br>`slv_west_city_guard`（自由市重裝戟衛） |
| **3. 伊比利／地中海島嶼** | 納瓦拉、南義、西西里、科西嘉 | 群 4 民兵 | `eth_basque`、`eth_andalusi` | `Almogávares`、熱那亞重弩 | `slv_med_rebel_knights`（地中海流亡騎士衛隊） |
| **4. 義大利獨立城邦區** | 北義／中義未歸順城市 | 群 5 義大利城市民兵 | `eth_italian_maritime` | `Condottieri` 重騎、大盾重弩 | `slv_ita_podesta_guard`（獨立城邦執政官重騎衛隊） |
| **5. 東歐／波羅的海與羅斯** | 波蘭、普魯士、立陶宛、羅斯、第聶伯 | 群 6 東歐民兵 | `eth_prussian_baltic`、`eth_cossack`、`eth_rus` | 烏什庫伊河盜、哥薩克傭兵 | `slv_east_boyar_rebels`（東歐叛亂波雅爾重騎）<br>`slv_cossack_hetman_guard`（獨立哥薩克蓋特曼火槍親衛，T3+） |
| **6. 巴爾幹／希臘與高加索** | 巴爾幹山區、愛琴海、高加索 | 群 7 拜占庭/巴爾幹民兵 | `eth_albanian`、`eth_vlach_bulgar`、`eth_greek`、`eth_georgian` | `Stradioti`、`Hajduks`、瓦蘭吉斧兵 | `slv_balkan_despot_guard`（巴爾幹獨立專制君主重騎） |
| **7. 伊斯蘭與北非沙漠區** | 馬格里布、阿拉伯、波斯邊區 | 群 8 伊斯蘭民兵 | `eth_berber`、`eth_bedouin_arab`、`eth_nubian`、`eth_kurd_daylamite` | 柏柏爾/貝都因駝騎、`Hashishim` | `slv_islamic_emir_guard`（獨立埃米爾／軍閥重裝馬穆魯克風格親衛） |
| **8. 大草原與河中邊疆** | 欽察草原、裏海北、中亞 | 群 9 草原牧民 | `eth_cuman_kipchak`、`eth_mongol_tatar`、`eth_tajik_afghan` | 庫曼／諾蓋弓騎、邊疆戰象 | `slv_steppe_noyan_guard`（獨立部落那顏／酋長重裝弓騎） |

---

## 二、海上 `slave`（海盜刷新）
- **北海／大西洋／波羅的海**：`pirate_ship`（海盜柯克帆船）
- **地中海／黑海**：`cors galley`、`grp_fusta`（巴巴里與愛琴海快槳海盜船）
- **將領單人 `.mesh`**：依區塊指派 `northern_captain`、`late_northern_captain`、`eastern_captain`、`mongol_captain`、`e_chris_captain`。
