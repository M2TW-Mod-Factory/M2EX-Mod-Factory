# sigh_of_empire@1.0 二擇一腳本與全部事件整理

- **主腳本**: `data/world/maps/campaign/imperial_campaign/campaign_script.txt`
- **編年史事件檔**: `data/world/maps/campaign/imperial_campaign/descr_events.txt`
- **Lua / Squirrel 腳本數**: 0

---

## 1. 二擇一選項腳本（`historic_event <id> true`，共 1 個）

| 事件 ID | 遊戲內標題 (`TITLE`) | 觸發條件與分支效果 | 遊戲內說明 (`BODY` 節錄) | 中文說明 |
| :--- | :--- | :--- | :--- | :--- |
| `script_test` | Thanks for assistance! | `monitor_event FactionTurnStart I_TurnNumber = 184` / `hide_all_revealed_tiles`; `terminate_monitor` | Sigh of Empire Script activation is successful  | 【二擇一/腳本觸發】帝國之嘆息腳本啟動測試通知（第 184 回合觸發並隱藏戰爭迷霧） |

---

## 2. `descr_events.txt` 編年史固定事件（共 62 條）

| 事件 ID | 參數（年份/圖片） | 遊戲內標題 (`TITLE`) | 中文說明 |
| :--- | :--- | :--- | :--- |
| `timurids_invasion_warn` | `` | Yaluo incident | 亞羅事件（第二次鴉片戰爭導火線之一） |
| `weixin` | `` | Meiji reforms | 日本明治維新（近代化改革） |
| `yangwuyundong` | `` | Using foreign exp. | 洋務運動（引進西方技術與聘用洋員） |
| `treaty_tianjin` | `` | - | 簽訂《天津條約》（編年史事件） |
| `dungan_revolt` | `` | - | 同治陝甘回變（編年史事件） |
| `xinjiang` | `` | - | 左宗棠收復新疆 / 新疆戰事（編年史事件） |
| `quanjude_duck` | `` | - | 全聚德烤鴨創立（編年史文化事件） |
| `death_lai_wenguang` | `` | - | 捻軍領袖賴文光戰敗被俘逝世 |
| `taiping_battle_of_shanghai` | `` | - | 太平軍進攻上海戰役 |
| `tianjin_massacre` | `` | - | 天津教案（1870 年天津反洋教衝突） |
| `death_of_protet` | `` | - | 法軍司令卜羅德（Protet）於奉賢戰死 |
| `eulenburg_expedition` | `` | - | 普魯士艾林波遠征團來華簽約（《中德通商條約》） |
| `taiping_battle_of_hubei` | `` | - | 太平軍湖北戰役 |
| `ma_xinyi_appointed` | `` | - | 馬新貽獲任命為兩江總督 |
| `chinese_education_mission` | `` | - | 清廷派遣幼童留美（中國留美幼童計畫） |
| `ma_xinyi_death` | `` | - | 刺馬案：兩江總督馬新貽遇刺身亡 |
| `gelaohui` | `` | - | 哥老會興起（近代中國秘密會黨） |
| `warship_yangwu_launched` | `` | - | 福州船政局兵船「揚武」號下水 |
| `mongols_invasion_warn` | `` | Taiwan Expedition of 1874 | 1874 年牡丹社事件（日本出兵台灣） |
| `japanese_land_mudan` | `` | - | 日軍登陸牡丹社 |
| `japanese_mudan_withdraw` | `` | - | 日軍自牡丹社撤軍 |
| `queen_victoria_empress_india` | `` | - | 維多利亞女王加冕為印度女皇 |
| `DINGYUAN_ARRIVES` | `` | - | 北洋水師主力鐵甲艦「定遠」艦抵華 |
| `zhongfazhanzheng` | `` | The Sino-French War | 中法戰爭爆發 |
| `dingyuan_suspended` | `` | - | 「定遠」艦因中法戰爭暫緩交船 |
| `battle_gia_cuc` | `` | - | 中法戰爭：紙橋/嘉橘之戰（黑旗軍擊敗法軍） |
| `battle_fuzhou` | `` | - | 中法戰爭：馬江海戰（福州海戰，法軍突襲福建水師） |
| `battle_keelung_tamsui` | `` | - | 中法戰爭：西仔反（基隆、淡水保衛戰） |
| `dong_dang_aftermath` | `` | - | 中法戰爭：同登之戰後續戰報 |
| `battle_bang_bo` | `` | - | 中法戰爭：鎮南關之戰（馮子材大敗法軍） |
| `treaty_tientsin` | `` | - | 簽訂《中法新約》（李巴條約/天津條約） |
| `jules_ferry_collapsed` | `` | - | 鎮南關戰敗後法國茹費理內閣倒台 |
| `nagasaki_incident` | `` | - | 長崎事件（1886 年北洋水師水兵與日本警民衝突） |
| `THE_SICILY_EMERGE` | `` | - | 西西里/義大利勢力登場或相關史實事件 |
| `SIKKIM_EXPEDITION` | `` | - | 英軍遠征錫金（隆吐山戰役） |
| `US_EXCLUSION_ACT` | `` | - | 美國通過《排華法案》（1882） |
| `EIFFEL_TOWER` | `` | - | 巴黎艾菲爾鐵塔落成（1889） |
| `MEIJI_CONSTITUTION` | `` | - | 日本頒布《大日本帝國憲法》（明治憲法） |
| `REVIVE_CHINA_SOCIETY` | `` | - | 孫中山創立興中會（1894） |
| `SINO_JAPANESE_WAR` | `` | - | 甲午戰爭（中日甲午戰爭）爆發 |
| `BATTLE_PYONGYANG_AFTERMATH` | `` | - | 甲午戰爭：平壤之戰後續 |
| `YALU_NAVAL_AFTERMATH` | `` | - | 甲午戰爭：黃海海戰（大東溝海戰）後續 |
| `BATTLE_JIULIANCHENG_AFTERMATH` | `` | - | 甲午戰爭：九連城之戰（鴨綠江防線失守）後續 |
| `BATTLE_LUSHUNKOU` | `` | - | 甲午戰爭：旅順口之戰 |
| `BATTLE_LUSHUNKOU_MASSACRE` | `` | - | 甲午戰爭：旅順大屠殺 |
| `BATTLE_WEIHAIWEI` | `` | - | 甲午戰爭：威海衛之戰（北洋水師全軍覆沒） |
| `BATTLE_YINGKOU` | `` | - | 甲午戰爭：營口之戰 |
| `PESCADORE_INVASION` | `` | - | 甲午戰爭：日軍攻占澎湖群島 |
| `GUANGZHOU_UPRISING` | `` | - | 乙未廣州起義（1895 年孫中山首次反清起義） |
| `SUN_YATSEN_ESCAPED` | `` | - | 孫中山倫敦蒙難後成功脫險 |
| `HUNDRED_DAYS_REFORM` | `` | - | 戊戌變法（百日維新）啟動 |
| `CIXI_COUP` | `` | - | 戊戌政變（慈禧太后發動政變幽禁光緒帝） |
| `KANGYOUWEI_FLED` | `` | - | 戊戌政變後康有為流亡海外 |
| `EIGHT_NATIONS_ALLIANCE` | `` | - | 八國聯軍侵華 |
| `BATTLE_LANGFANG` | `` | - | 八國聯軍：廊坊阻擊戰（義和團與清軍阻擊聯軍） |
| `BATTLE_TAKU_FORT` | `` | - | 八國聯軍：大沽口砲台之戰 |
| `dianqigeming` | `` | Secomd industrial revolution | 第二次工業革命（電氣革命） |
| `xinanzhanzheng` | `` | Boshin War | 日本戊辰戰爭（或西南戰爭） |
| `jianjiao` | `` | Consulate foundation | 設立駐外使領館（清廷開始近代外交建交） |
| `wuyijun` | `` | Military reforms | 軍事改革（建立新式軍隊與武毅軍等新軍） |
| `yihetuan` | `` | Yihetuan Movement | 義和團運動興起 |
| `beiyangshuishi` | `` | Creating of Beiyang fleet | 北洋水師成軍 |

---

## 3. `campaign_script.txt` 全部 `historic_event` 清單（共 79 個不重複 ID）

| # | 事件 ID | 遊戲內標題 (`TITLE`) | 說明節錄 (`BODY`) | 中文說明 |
| ---: | :--- | :--- | :--- | :--- |
| 1 | `YUANMINGYUAN` | Palace burning | The Old Summer Palace, known in Chinese  | 火燒圓明園：英法聯軍劫掠並焚毀圓明園 |
| 2 | `TOUMINGZHUANG` | Sworn brothers | Three men had the same allies and the same enemies,  | 《投名狀》/結義兄弟典故事件（太平天國時期軍閥結盟） |
| 3 | `TREATY_TIANJIN` | - | - | 《天津條約》簽訂（腳本觸發事件） |
| 4 | `DUNGAN_REVOLT` | - | - | 同治陝甘回變（腳本觸發事件） |
| 5 | `TAIPING_BATTLE_OF_SHANGHAI` | - | - | 太平軍上海戰役（腳本觸發事件） |
| 6 | `XINJIANG` | - | - | 收復新疆戰事（腳本觸發事件） |
| 7 | `tianjin_massacre` | - | - | 天津教案（1870 年天津反洋教衝突） |
| 8 | `EULENBURG_EXPEDITION` | - | - | 普魯士艾林波遠征團事件（腳本觸發） |
| 9 | `TAIPING_BATTLE_OF_HUBEI` | - | - | 太平軍湖北戰役（腳本觸發） |
| 10 | `QUANJUDE_DUCK` | - | - | 全聚德烤鴨開業（腳本觸發） |
| 11 | `BATTLE_OF_FUJIAN` | - | - | 福建戰役（腳本觸發） |
| 12 | `BATTLE_OF_INLONG_RIVER` | - | - | 飲龍河/太平軍與湘軍水師戰役（腳本觸發） |
| 13 | `DEATH_LAI_WENGUANG` | - | - | 賴文光逝世（腳本觸發） |
| 14 | `MA_XINYI_APPOINTED` | - | - | 馬新貽任兩江總督（腳本觸發） |
| 15 | `CHINESE_EDUCATION_MISSION_FILM` | - | - | 清廷派遣留美幼童過場影片事件 |
| 16 | `CHINESE_EDUCATION_MISSION` | - | - | 清廷派遣留美幼童（腳本觸發） |
| 17 | `DEATH_ZHANG_GUOLIANG` | - | - | 清軍江南大營名將張國樑戰死 |
| 18 | `MA_XINYI_DEATH` | - | - | 馬新貽遇刺（刺馬案，腳本觸發） |
| 19 | `GELAOHUI_FILM` | - | - | 哥老會興起過場影片事件 |
| 20 | `gelaohui` | - | - | 哥老會興起（近代中國秘密會黨） |
| 21 | `WARSHIP_YANGWU_LAUNCHED` | - | - | 「揚武」號兵船下水（腳本觸發） |
| 22 | `mongols_invasion_warn` | Taiwan Expedition of 1874 | The Mudan incident of 1871 was the massacre of 54 Ryūkyūan sailors in Qing-era Taiwan,  | 1874 年牡丹社事件（日本出兵台灣） |
| 23 | `JAPANESE_LAND_MUDAN` | - | - | 日軍登陸牡丹社（腳本觸發） |
| 24 | `JAPANESE_MUDAN_WITHDRAW` | - | - | 日軍撤出台灣牡丹社（腳本觸發） |
| 25 | `ZUO_TRAIN_FILM` | - | - | 左宗棠相關過場影片事件 |
| 26 | `queen_victoria_empress_india` | - | - | 維多利亞女王加冕為印度女皇 |
| 27 | `player_first_huge_cathedral` | Worlds First Huge Cathedral | If there were any lingering doubts as to the power of the church, they were dispelled once the people gazed upon God’s g... | 世界首座巨型大教堂落成 |
| 28 | `player_first_great_jama` | - | - | 世界首座宏偉大清真寺落成 |
| 29 | `DINGYUAN_LAUNCHED_FILM` | - | - | 「定遠」艦下水過場影片事件 |
| 30 | `ZHONGFAZHANZHENG_FILM` | - | - | 中法戰爭過場影片事件 |
| 31 | `ZHONGFAZHANZHENG` | The Sino-French War | In 1858, France began their colonial campaign laying the foundations for its later colonial empire in Indochina.  | 中法戰爭正式爆發（腳本觸發） |
| 32 | `DINGYUAN_ARRIVES` | - | - | 北洋水師主力鐵甲艦「定遠」艦抵華 |
| 33 | `DINGYUAN_SUSPENDED` | - | - | 「定遠」艦暫緩交付（腳本觸發） |
| 34 | `BATTLE_GIA_CUC` | - | - | 紙橋/嘉橘之戰（腳本觸發） |
| 35 | `BATTLE_FUZHOU` | - | - | 馬江海戰（腳本觸發） |
| 36 | `BATTLE_KEELUNG_TAMSUI` | - | - | 基隆、淡水之戰（腳本觸發） |
| 37 | `COURBET_DEATH` | - | - | 法軍遠東艦隊司令孤拔（Courbet）病逝澎湖 |
| 38 | `BATTLE_DONG_DANG` | - | - | 中法戰爭：同登之戰 |
| 39 | `DONG_DANG_AFTERMATH` | - | - | 同登之戰後續（腳本觸發） |
| 40 | `BATTLE_BANG_BO` | - | - | 鎮南關之戰（腳本觸發） |
| 41 | `TREATY_TIENTSIN` | - | - | 《中法新約》簽訂（腳本觸發） |
| 42 | `JULES_FERRY_COLLAPSED` | - | - | 茹費理內閣倒台（腳本觸發） |
| 43 | `NAGASAKI_INCIDENT` | - | - | 長崎事件（腳本觸發） |
| 44 | `YELLOW_RIVER_FLOOD_FILM` | - | - | 黃河決口水災過場影片事件 |
| 45 | `wuyijun` | Military reforms | The majority of the ruling elite still subscribed to a conservative.   | 軍事改革（建立新式軍隊與武毅軍等新軍） |
| 46 | `THE_SICILY_EMERGE_FILM` | - | - | 西西里勢力登場過場影片事件 |
| 47 | `THE_SICILY_EMERGE` | - | - | 西西里/義大利勢力登場或相關史實事件 |
| 48 | `SIKKIM_EXPEDITION` | - | - | 英軍遠征錫金（隆吐山戰役） |
| 49 | `US_EXCLUSION_ACT` | - | - | 美國通過《排華法案》（1882） |
| 50 | `EIFFEL_TOWER` | - | - | 巴黎艾菲爾鐵塔落成（1889） |
| 51 | `MEIJI_CONSTITUTION` | - | - | 日本頒布《大日本帝國憲法》（明治憲法） |
| 52 | `DR_SUN_YATSEN_FILM` | - | - | 孫中山先生登場過場影片事件 |
| 53 | `REVIVE_CHINA_SOCIETY` | - | - | 孫中山創立興中會（1894） |
| 54 | `THE_MONGOLS_EMERGE` | Mongolian invasion! | Mongolia army has crossed the Yellow River  | 蒙古軍隊渡過黃河入侵通知事件 |
| 55 | `SINO_JAPANESE_WAR` | - | - | 甲午戰爭（中日甲午戰爭）爆發 |
| 56 | `BATTLE_PYONGYANG_AFTERMATH` | - | - | 甲午戰爭：平壤之戰後續 |
| 57 | `HUANGHAIDAZHAN` | Battle of the Yalu River | This battle was the largest naval engagement of  | 黃海海戰（甲午海戰最大規模艦隊決戰） |
| 58 | `YALU_NAVAL_AFTERMATH` | - | - | 甲午戰爭：黃海海戰（大東溝海戰）後續 |
| 59 | `BATTLE_JIULIANCHENG` | - | - | 九連城之戰（腳本觸發） |
| 60 | `BATTLE_JIULIANCHENG_AFTERMATH` | - | - | 甲午戰爭：九連城之戰（鴨綠江防線失守）後續 |
| 61 | `BATTLE_LUSHUNKOU` | - | - | 甲午戰爭：旅順口之戰 |
| 62 | `BATTLE_LUSHUNKOU_MASSACRE` | - | - | 甲午戰爭：旅順大屠殺 |
| 63 | `WEIHAIWEI_FILM` | - | - | 威海衛之戰過場影片事件 |
| 64 | `BATTLE_WEIHAIWEI` | - | - | 甲午戰爭：威海衛之戰（北洋水師全軍覆沒） |
| 65 | `BATTLE_YINGKOU` | - | - | 甲午戰爭：營口之戰 |
| 66 | `PESCADORE_INVASION` | - | - | 甲午戰爭：日軍攻占澎湖群島 |
| 67 | `MAGUANTIAOYUE` | Republic of Taiwan | Republic of Taiwan) was a short-lived republic that existed   | 《馬關條約》與台灣民主國成立事件 |
| 68 | `GUANGZHOU_UPRISING` | - | - | 乙未廣州起義（1895 年孫中山首次反清起義） |
| 69 | `SUN_YATSEN_ESCAPED` | - | - | 孫中山倫敦蒙難後成功脫險 |
| 70 | `HUNDRED_DAYS_REFORM` | - | - | 戊戌變法（百日維新）啟動 |
| 71 | `CIXI_COUP` | - | - | 戊戌政變（慈禧太后發動政變幽禁光緒帝） |
| 72 | `KANGYOUWEI_FLED` | - | - | 戊戌政變後康有為流亡海外 |
| 73 | `YIHETUAN_FILM` | - | - | 義和團運動過場影片事件 |
| 74 | `yihetuan` | Yihetuan Movement | The Boxer Rebellion or Yihetuan  | 義和團運動興起 |
| 75 | `EIGHT_NATIONS_ALLIANCE_FILM` | - | - | 八國聯軍過場影片事件 |
| 76 | `EIGHT_NATIONS_ALLIANCE` | - | - | 八國聯軍侵華 |
| 77 | `BATTLE_LANGFANG` | - | - | 八國聯軍：廊坊阻擊戰（義和團與清軍阻擊聯軍） |
| 78 | `BATTLE_TAKU_FORT` | - | - | 八國聯軍：大沽口砲台之戰 |
| 79 | `script_test` | Thanks for assistance! | Sigh of Empire Script activation is successful  | 【二擇一/腳本觸發】帝國之嘆息腳本啟動測試通知（第 184 回合觸發並隱藏戰爭迷霧） |
