# `tem0` 聖殿騎士團（Knights Templar）— 定案軍制藍圖

- **四碼代碼**：`tem0`（後期轉型：`tem1` 世俗化／新教騎士團或海事分支）
- **時間軸**：`1080–1680`（`turns_per_year 4`）
- **引擎文化槽**：`southern_european` / **宗教**：`catholic`
- **民兵外觀群**：**群 4（伊比利／南義／十字軍民兵）**

---

## 一、開局統治民族主體與對應正規軍特徵
- **開局統治民族主體**：聖殿騎士團（西歐修會騎士與軍士）
- **境內邊區／少數民族（`aor_`）**：`eth_maronite_syrian`（聖地分部輔兵）
- **對應正規軍特徵**：**騎士團國家**——**不設其他外來騎士團，聖殿騎士團本身即等於君主直系**；偏重 **極高衝鋒與狂熱士氣的重裝騎兵突擊**，輔助軍士提供盾牆與遠程掩護。

---

## 二、最終定案兵種編制

### 1. 第一層：基礎民兵（群 4 母體 ＋ 修會屬民別名）
| 單位 ID | 顯示名稱 | 時代 | 甲級 |
| :--- | :--- | :---: | :---: |
| `std_ib_levy_spear` | 聖殿領地農勇矛兵 | T1 | 無甲 |
| `std_ib_levy_crossbow` | 修會民兵弩手 | T1–T2 | 無甲–輕甲 |
| `std_ib_militia_pike` | 修會長槍民兵 | T3 | 輕甲 |
| `std_ib_militia_musket` | 騎士團火繩民兵 | T4 | 輕甲 |

### 2. 第二層：地區民族（`aor_`）＆ 區域傭兵（`merc_`）
| 類別 | 單位 ID | 中文名稱 | 甲級 | 備註 |
| :--- | :--- | :--- | :---: | :--- |
| `aor_` | `aor_templar_turcopoles` | 聖殿土耳科普爾輕騎 | 輕甲 | `eth_maronite_syrian` / 黎凡特輔兵 |
| `merc_` | *(分部所在熱區池)* | 歐陸各分部資助的職業重弩手與長槍連隊 | 輕–重甲 | 財力雄厚 |

### 3. 第三層：君主直系（`tem0`＝聖殿騎士團自身，含輔助軍士層＋核心騎士層；`T1–T4` 獨立兵牌）
| 階級時代 | 近戰抗線（修會軍士→下馬重步） | 遠程壓制（軍士弩→火槍） | 機動突擊（紅十字重騎＋`dismount`） |
| :--- | :--- | :--- | :--- |
| **T1 早期聖殿修會** | `tem_t1_sergeants_spear`<br>**聖殿黑袍軍士矛兵** | `tem_t1_sergeants_crossbow`<br>**聖殿軍士弩手** | `tem_t1_templar_knights`<br>**聖殿鎖甲重裝騎士**（＋下馬劍盾） |
| **T2 盛期白袍紅十字** | `tem_t2_dismounted_templar`<br>**下馬聖殿劍盾騎士** | `tem_t2_heavy_crossbow`<br>**聖殿大盾鋼弩衛士** | `tem_t2_veteran_templars`<br>**聖殿精銳騎槍騎士**（極高衝鋒＋狂熱） |
| **T3 晚期大團長親衛** | `tem_t3_preceptor_halberds`<br>**聖殿大戰戟親衛** | `tem_t3_templar_handgun`<br>**修會火繩銃護衛** | `tem_t3_grandmaster_knights`<br>**聖殿大團長板甲重騎** |
| **T4 改制近代 (`tem1`)**<br>*(世俗化／新教軍事團)* | `tem1_t4_order_pikemen`<br>**改制聖殿長槍團** | `tem1_t4_order_musketeers`<br>**改制聖殿火繩槍團** | `tem1_t4_templar_cuirassiers`<br>**聖殿重裝胸甲騎士**（＋下馬馬刀） |
| **歸化民族轉正** | *(修會直系可納入吸納黎凡特／法蘭西／伊比利後的 `std_assim_*`)* | — | — |

---

## 三、砲兵、海軍與單人君主模型
- **砲兵（`west_eu`）**：至 `T4` `std_culverin`。
- **海軍**：`std_cog`、`std_galley` → `std_war_galley` → `std_carrack`。
- **單人君主／大團長 `.mesh`**：`templar_captain_flag_early_lod0.mesh`（`factory.db` 實測已有）、十字軍大團長模型。
