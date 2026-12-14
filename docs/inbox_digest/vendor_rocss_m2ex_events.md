# roc_lma_ix@1.0 二擇一腳本與全部事件整理

- **主腳本**: `Data/world/maps/campaign/imperial_campaign/campaign_script.txt`
- **編年史事件檔**: `Data/world/maps/campaign/imperial_campaign/descr_events.txt`
- **Lua / Squirrel 腳本數**: 2

---

## 1. 二擇一選項腳本（`historic_event <id> true`，共 15 個）

| 事件 ID | 遊戲內標題 (`TITLE`) | 觸發條件與分支效果 | 遊戲內說明 (`BODY` 節錄) | 中文說明 |
| :--- | :--- | :--- | :--- | :--- |
| `extra_cost` | Extra Army cost? | `monitor_event FactionTurnStart FactionIsLocal` / `historic_event extra_cost true`; `while_yield I_EventCounter extra_cost_accepted = 0`<br>**Accept**: `[('turn', '0')]` / **Decline**: `[('turn', '0')]` | An army is costly, especially in enemy lands, in Medieval times it wasn´t that much the supply that caused the extra cost as armies lived off the land, it was m... | 是否啟用「額外軍隊維護費」腳本：軍隊在敵境作戰時因補給困難而增加維護費。 |
| `training_info` | Veterans appear at the Court | `monitor_event FactionTurnStart FactionIsLocal ;Triggers at player turn start` / `and RandomPercent > 0`; `if RandomPercent >= 90` | Noble Veterans of many battles have appeared at your Court and there might be the Opportunity to that they share their Wisdom with your Generals. The Veteran wi... | 歷戰老兵現身宮廷，可指派其訓練首都附近的將領提升戰爭技藝。 |
| `agent_limit` | Agent Limit | `monitor_event FactionTurnStart FactionIsLocal` / `historic_event agent_limit true`; `while_yield I_EventCounter agent_limit_accepted = 0 ;;; while_yield-loop to pause the script until a decision is made`<br>**Accept**: `[]` / **Decline**: `[('spy_counter', '1'), ('assassin_counter', '1'), ('priest_counter', '1')]` | Do you want to play with the Agentlimit that limits the amount of agents for all factions to 3 Spies/Assassins, 25 Priest, 15 Merchants and 10 Diplomats click a... | 是否啟用「事務官數量上限」（如間諜 11 名等），以改善遊戲後期效能。 |
| `fire_and_water` | Volcanos and Floods | `monitor_event FactionTurnStart FactionIsLocal` / `historic_event fire_and_water true`; `while_yield I_EventCounter fire_and_water_accepted = 0 ;;; while_yield-loop to pause the script until a decision is made` | Until today natural disaster have a major impact on human live, even more in the middle ages. Would you like to play with additional 2 turn Flood events and Vul... | 是否啟用「火山與洪水」天災腳本，讓中世紀自然災害對領地造成額外衝擊。 |
| `black_death_hits1` | A Plague from the Far East | `monitor_event FactionTurnStart FactionIsLocal` / `historic_event black_death_hits1 true`; `while_yield I_EventCounter black_death_hits1_accepted = 0 ;;; while_yield-loop to pause the script until a decision is made` | Do you want to activate the Black death that will spread after turn 15? It will affect the whole map and cost many lives.   May God preserve us  Should have no ... | 是否啟用 1345 年後席捲全圖的黑死病瘟疫浪潮事件。 |
| `gnostic_templars` | Order recruitment rules? | `monitor_event FactionTurnStart FactionIsLocal` / `historic_event gnostic_templars true`; `while_yield I_EventCounter gnostic_templars_accepted = 0 ; while_yield-loop to pause the script until a decision is made`<br>**Accept**: `[]` / **Decline**: `[('Oslo_occupied', '1'), ('Arhus_occupied', '1'), ('Edinburgh_occupied', '1')]` | Do you want to feel the consequences of being excommunicated by being denied the recruitment of Knightly Orders? This affects not the Order Factions at the mome... | 聖殿騎士團在聖地接觸神秘異端知識後的墮落事件選擇（影響後續異端／流放劇情）。 |
| `capital_riot` | Capital Riot | `monitor_event FactionTurnStart FactionIsLocal` / `historic_event capital_riot true`; `while_yield I_EventCounter capital_riot_accepted = 0 ; while_yield-loop to pause the script until a decision is made`<br>**Accept**: `[]` / **Decline**: `[('Oslo_occupied', '0'), ('Arhus_occupied', '0'), ('Edinburgh_occupied', '0')]` | Should Capitals riot when they are occupied? If you accept faction Capitals and some other Settlements will get turmoil added when they get Occupied and also wh... | 是否啟用「首都暴動」腳本：外敵佔領勢力首都或重要城鎮時將引發額外動盪。 |
| `timurid_union` | The Timurid Threat | `monitor_event FactionTurnStart FactionIsLocal` / `and I_TurnNumber = 0 ; --- set here when you want to make the union`; `if not I_IsFactionAIControlled kwarezm ; terminate if kwarezm is player controlled` | Do you want to Union the Timurid and Ilkhanate Empire, to make Timurids stronger and give them a better start in campaign? (The Ilkhanate Empire can still Revol... | 是否讓帖木兒帝國與花剌子模（伊兒汗國）合併，強化帖木兒前期實力。 |
| `great_fair` | Great Trade Fair | `monitor_event EventCounter EventCounterType great_fair_counter` / `and EventCounter = 1`; `inc_counter awaiting_answer_ie 1` | Sire, a great trade fair could be held at your capital, do you wish to fund this?  It will cost 2500 Florins, but may give your Merchants and Governors a greate... | 是否花費 2,500 弗羅林於首都舉辦「大型貿易集市」，可提升商人與總督能力。 |
| `great_tourney` | Great Tournament | `monitor_event EventCounter EventCounterType great_tourney_counter` / `and EventCounter = 1`; `inc_counter awaiting_answer_ie 1` | Sire, A great tournament could be held at your capital, do you wish to fund this?  It will cost 3000 Florins, but may give your knights the fighting edge they n... | 是否花費 3,000 弗羅林於首都舉辦「盛大比武大會」，可提升騎士戰力。 |
| `troubadours_event` | Troubadours Arrive | `monitor_event EventCounter EventCounterType troubadours_event_counter` / `and EventCounter = 1`; `inc_counter awaiting_answer_ie 1` | A famous group of Troubadours wish to perform at your court, do you wish to fund their performance.  Doing so will cost you 1000, but could improve your image a... | 知名吟遊詩人團請求於宮廷獻藝，是否花費 1,000 弗羅林資助以提升聲望。 |
| `great_council` | Great Council | `monitor_event EventCounter EventCounterType great_council_counter` / `and EventCounter = 1`; `inc_counter awaiting_answer_ie 1` | Sire, a great council has been called. Local priests wish to attend. Do you wish to fund this?  It will cost 1500 Florins, but may aid your priests in attaining... | 是否花費 1,500 弗羅林資助「宗教大公會議」，有助本地神職人員提升能力。 |
| `pirates` | Trade Routes Attacked | `monitor_event EventCounter EventCounterType pirates_counter` / `and EventCounter = 1`; `inc_counter awaiting_answer_ie 1` | Sire, pirates and brigands have been attacking our trade routes.  We could fund some privateers to hunt them down for 5000 Florins, or take the risk and hope ou... | 海盜與強盜襲擊貿易路線，是否花費 5,000 弗羅林僱用私掠船清剿。 |
| `lithuania_conversion` | A New Faith for a New Era | `monitor_event FactionTurnStart FactionType lithuania` / `and I_NumberOfSettlements lithuania >= 1`; `and I_TurnNumber >= 58`<br>**Accept**: `[('ros_po_building', '0'), ('faction_emerge_id', '0'), ('me_crusader', '0')]` / **Decline**: `[('ros_po_building', '0'), ('faction_emerge_id', '0'), ('me_crusader', '0')]` | As the roots of the Roman Catholic Church spread throughout Europe, a number of our nobles are now suggesting that Lithuania should look to complete the actions... | 隨著羅馬天主教在歐洲擴張，立陶宛貴族提議改宗天主教，是否接受。 |
| `REEMERGING_FACTIONS` | Reemerging Factions | `monitor_event FactionTurnStart FactionIsLocal` / `historic_event REEMERGING_FACTIONS true`; `while_yield I_EventCounter REEMERGING_FACTIONS_accepted = 0 ;;; while_yield-loop to pause the script until a decision is made`<br>**Accept**: `[]` / **Decline**: `[('eu_crusader', '0'), ('me_crusader', '0'), ('edinburgh_riot', '1')]` | Do you want to play with the Reemerging Factions script? It will respawn Factions that have died out under the condition that a revolt takes place at certain Se... | 是否啟用「滅亡勢力復辟」腳本：特定城鎮叛亂時可讓已滅亡勢力重新崛起。 |

---

## 2. `descr_events.txt` 編年史固定事件（共 104 條）

| 事件 ID | 參數（年份/圖片） | 遊戲內標題 (`TITLE`) | 中文說明 |
| :--- | :--- | :--- | :--- |
| `doomsday_book` | `` | Doomsday Book Written | 編年史：《末日審判書》（Domesday Book）編成。 |
| `bologna_university` | `` | University of Bologna founded | 編年史：波隆那大學創立。 |
| `assassins` | `` | A New Deadly Sect | 編年史：阿薩辛派（刺客教團）興起。 |
| `council_of_clermont` | `` | Council of Clermont | 編年史：克萊蒙會議召開（號召第一次十字軍東征）。 |
| `cistercian_order` | `` | Cistercian Order founded | 編年史：熙篤會（白衣修士團）創立。 |
| `burned_stake` | `` | A Heretic Burned! | 編年史：異端分子遭火刑處決。 |
| `worms_concordat` | `` | Concordat of Worms | 編年史：《沃爾姆斯宗教協定》簽訂。 |
| `lateran_council1` | `` | The First Lateran Council | 編年史：第一次拉特蘭大公會議召開。 |
| `council_of_troyes` | `` | Council of Troyes | 編年史：特魯瓦會議召開（正式承認聖殿騎士團）。 |
| `artesian_well` | `` | First Artesian well dug | 編年史：歐洲開鑿第一口自流井（阿圖瓦井）。 |
| `religions_sects_book` | `` | A Treatise on Religion | 編年史：宗教派別論著問世。 |
| `first_windmill` | `` | Making the Wind Work | 編年史：歐洲出現首批風車，善用風力。 |
| `omar_khayyam` | `` | Omar Khayyam dies | 編年史：波斯學者與詩人奧瑪·海亞姆逝世。 |
| `omne_datum_optimum` | `` | Omne Datum Optimum | 編年史：教宗頒布《至善之賜》詔書，賦予聖殿騎士團特權。 |
| `lateran_council2` | `` | The Second Lateran Council | 編年史：第二次拉特蘭大公會議召開。 |
| `science_alchemy_book` | `` | Liber de Compositione Alchemiae | 編年史：《煉金術集成之書》（Liber de Compositione Alchemiae）譯出。 |
| `first_european_paper` | `` | European Paper | 編年史：歐洲開始自行造紙。 |
| `anna_comnena` | `` | Anna Comnena dies | 編年史：拜占庭歷史學家安娜·科穆寧娜逝世。 |
| `hildegard_of_bingen` | `` | Hildegard of Bingen dies | 編年史：德國修女與學者賓根的希爾德加德逝世。 |
| `the_book_of_sentences` | `` | The Book of Sentences | 編年史：彼得·倫巴德《四部語錄》（The Book of Sentences）問世。 |
| `hanseatic_league` | `` | Hanseatic League Founded | 編年史：漢薩同盟成立。 |
| `notre_dame` | `` | Notre Dame de Paris founded | 編年史：巴黎聖母院動工興建。 |
| `al_idrisi` | `` | Abu Abd Allah Muhammad al-Idrisi dies | 編年史：阿拉伯地理學家伊德里西逝世。 |
| `thomas_becket` | `` | Thomas Becket Murdered | 編年史：坎特伯里大主教托馬斯·貝克特遇刺身亡。 |
| `lateran_council3` | `` | The Third Lateran Council | 編年史：第三次拉特蘭大公會議召開。 |
| `first_rudder` | `` | Seafaring Innovation | 編年史：船尾舵技術改良，航海能力提升。 |
| `first_magnetic_compass` | `` | Scientific Breakthrough | 編年史：磁羅盤應用於航海，科學重大突破。 |
| `the_giralda` | `` | A Magnificent Minaret | 編年史：塞維利亞吉拉爾達宣禮塔建成。 |
| `battle_hattin` | `` | The Battle of Hattin | 編年史：哈丁戰役爆發（薩拉丁大敗十字軍）。 |
| `teutonic_order` | `` | Teutonic Order Founded | 編年史：條頓騎士團創立。 |
| `first_wheelbarrow` | `` | A Boon for Builders | 編年史：歐洲出現獨輪手推車，大幅助益工程建設。 |
| `science_maths_zero_europe` | `` | The Hero of Zero | 編年史：阿拉伯數字與「零」的概念傳入歐洲。 |
| `franciscan_order_founded` | `` | Franciscan Order Founded | 編年史：方濟各會創立。 |
| `magna_carta` | `` | Magna Carta Signed | 編年史：英格蘭簽署《大憲章》。 |
| `dominican_order_founded` | `` | Dominican Order Founded | 編年史：道明會（多明我會）創立。 |
| `HEAVY_MAIL_ARMOR` | `` | Heavy Mail | 軍事技術：重型鎖子甲問世。 |
| `lateran_council4` | `` | The Fourth Lateran Council | 編年史：第四次拉特蘭大公會議召開。 |
| `torre_del_oro` | `` | A Grand Tower in Sevilla | 編年史：塞維利亞黃金塔建成。 |
| `childrens_crusade` | `` | Children's Crusade | 編年史：兒童十字軍事件。 |
| `inquisition` | `` | The Papal Inquisition Begins | 編年史：教宗異端裁判所正式設立。 |
| `MOUNTED_CROSSBOWS` | `` | Mounted Crossbows developed | 軍事技術：騎馬弩手裝備研發完成。 |
| `Francis_of_Assisi` | `` | Francis of Assisi Dies | 編年史：亞西西的聖方濟各逝世。 |
| `inquisition` | `` | The Papal Inquisition Begins | 編年史：教宗異端裁判所正式設立。 |
| `TRANSITIONAL_ARMOR` | `` | Coat of Plates | 軍事技術：鎖板混合甲（板甲衣）問世。 |
| `gunpowder_discovered` | `` | A Deadly New Weapon! | 軍事技術：火藥傳入並應用於軍事（致命新武器）。 |
| `CONCENTRIC_CASTLES` | `` | Concentric Castles | 軍事建築：同心圓城堡（雙重城牆）問世。 |
| `dante_born` | `` | Dante Alighieri is born | 編年史：義大利詩人但丁·阿利吉耶里誕生。 |
| `ENGLISH_ARCHERS` | `` | English Archers | 軍事技術：英格蘭長弓手體系成熟。 |
| `summa_theologica` | `` | Summa Theologiae Published | 編年史：托馬斯·阿奎那《神學大全》出版。 |
| `first_mechanical_clock` | `` | Time Machine Made | 編年史：首批機械鐘製成。 |
| `first_eyeglasses` | `` | Lucid Visions | 編年史：眼鏡發明（清晰視界）。 |
| `SWISS_LEAGUE` | `` | The Everlasting League | 編年史：瑞士永久同盟成立。 |
| `new_era_begins` | `` | A New Era Begins | 時代演進：新時代開啟（解鎖後期科技與事件）。 |
| `CANNONS` | `` | Cannons Developed | 軍事技術：火砲研發成功。 |
| `HALF_PLATE_ARMOR` | `` | Partial Plate Armor | 軍事技術：半身板甲問世。 |
| `football_banned` | `` | Football Denounced | 編年史：中世紀足球因擾亂治安遭當局譴責禁止。 |
| `yunus_emre` | `` | Yunus Emre dies | 編年史：安納托利亞蘇菲派詩人尤努斯·埃姆雷逝世。 |
| `PAVISE_SHIELDS` | `` | Pavise Shields | 軍事技術：大盾（Pavise 塔盾）研發完成。 |
| `first_sawmill` | `` | The Forest is Conquered! | 編年史：水力鋸木廠問世，林業開發加速。 |
| `first_public_clock` | `` | Time for Everyone | 編年史：歐洲出現首批公共報時鐘。 |
| `science_weather_forecast` | `` | Bold Predictions | 編年史：氣象預測學萌芽。 |
| `hundred_years_war` | `` | The Hundred Years' War begins | 編年史：英法百年戰爭爆發。 |
| `BATTLE_LAUPEN` | `` | Battle of Laupen | 編年史：勞彭戰役爆發。 |
| `BATTLE_CRECY` | `` | The Battle of Crecy | 編年史：克雷西戰役爆發。 |
| `first_blast_furnace` | `` | Man-made Inferno! | 編年史：高爐冶鐵技術出現。 |
| `GOLDEN_BULLET` | `` | The Golden Bull of 1356 | 編年史：《1356 年金璽詔書》頒布。 |
| `HANDGUN` | `` | Handgun Developed | 軍事技術：手銃（早期單兵火器）研發完成。 |
| `grote_mandenke` | `` | The Great Drowning of Men | 編年史：北海「大溺水」風暴潮（聖馬塞勒斯洪水）。 |
| `timurids_invasion_warn` | `` | An Even Greater Threat? | 預警事件：東方出現比蒙古更強大的新威脅（帖木兒預警）。 |
| `JAN_HUS` | `` | Jan Hus is born | 編年史：波希米亞宗教改革家揚·胡斯誕生。 |
| `SHATIR` | `` | Ibn al-Shatir Dies | 編年史：阿拉伯天文學家伊本·沙蒂爾逝世。 |
| `FULL_PLATE_ARMOR` | `` | Full Plate Armor | 軍事技術：全身板甲問世。 |
| `BATTLE_KULIKOVO` | `` | Battle of Kulikovo! | 編年史：庫利科沃戰役爆發（羅斯聯軍擊敗金帳汗國）。 |
| `first_piano` | `` | Portable Pipe Organ? | 編年史：早期鍵盤樂器問世。 |
| `IMPROVED_METALLURGY` | `` | Improved Metallurgy | 軍事技術：改良冶金術研發完成。 |
| `world_is_round` | `` | The World is Round | 編年史：地圓說在學界與航海界逐漸普及。 |
| `IBN_KHALDUN` | `` | Ibn Khaldun | 編年史：阿拉伯史學家與社會學先驅伊本·赫勒敦。 |
| `dragon_founded` | `` | Order of the Dragon | 編年史：匈牙利「龍騎士團」創立。 |
| `HUSSITE_WARS` | `` | The Hussite Wars | 編年史：胡斯戰爭爆發。 |
| `MATCHLOCK` | `` | Matchlock Developed | 軍事技術：火繩槍機構研發完成。 |
| `first_oil_painting` | `` | Pioneer of Paint | 編年史：油畫技法革新。 |
| `JAMSHID_KASHI` | `` | Jamshid al-kashi | 編年史：波斯數學家與天文學家賈姆希德·卡西。 |
| `JOANA_ARC` | `` | The Joan of Arc | 編年史：聖女貞德事蹟。 |
| `medici_family` | `` | Medici Banking Family | 編年史：佛羅倫斯美第奇銀行家族崛起。 |
| `science_de_docta_ignorantia` | `` | Of Learned Ignorance | 編年史：庫薩的尼古拉《論有學識的無知》問世。 |
| `ULUH_BEG` | `` | Uluh Beg | 編年史：帖木兒帝國天文學家兼君主兀魯伯。 |
| `GOTHIC_ARMOR` | `` | Gothic Plate Armor | 軍事技術：哥德式全身板甲問世。 |
| `first_printing_press` | `` | The Mechanical Scribe! | 編年史：活字印刷術問世（機械抄寫員）。 |
| `CONSTANTINOPLE_FALL` | `` | The Constantinople has fallen... | 編年史：君士坦丁堡陷落。 |
| `spain_unify` | `` | Spanish Empire | 編年史：西班牙王國統一（雙王聯姻）。 |
| `spanish_inquisition` | `` | The Spanish Inquisition begins | 編年史：西班牙異端裁判所成立。 |
| `malleus_maleficarum` | `` | The Hammer of Witches' | 編年史：《女巫之槌》（Malleus Maleficarum）出版。 |
| `science_da_vinci_ornithopter` | `` | Machines that Fly? | 編年史：達文西撲翼機（飛行器）設計構想。 |
| `musket_invented` | `` | Musket Developed | 軍事技術：滑膛火槍（Musket）研發完成。 |
| `first_watch` | `` | Portable Clock | 編年史：可攜式懷錶（便攜鐘錶）問世。 |
| `OTTOMAN_MAMLUKS_WARS` | `` | Ottoman-Mamluks in War! | 編年史：鄂圖曼－馬穆魯克戰爭爆發。 |
| `95_THESES` | `` | The Ninety-five Theses | 編年史：馬丁·路德發表《九十五條論綱》（宗教改革開端）。 |
| `pike_and_shot` | `` | Pike and Shot | 軍事技術：長槍與火槍協同戰術（Pike and Shot）成熟。 |
| `the_wheellock` | `` | Wheellock discovery | 軍事技術：簧輪槍（Wheellock）問世。 |
| `ADVANCED_METALLURGY` | `` | Advanced Metallurgy | 軍事技術：進階冶金術研發完成。 |
| `ADV_MATCHLOCK` | `` | The Rise of Shot | 軍事技術：改良型火繩槍興起。 |
| `BATTLE_NUREMBURG` | `` | Celestial sign over Nuremburg | 編年史：1561 年紐倫堡天象奇觀。 |
| `LEPANTO_BATTLE` | `` | Lepanto battle | 編年史：勒班陀海戰爆發。 |
| `the_flintlock` | `` | Advanced Matchlock | 軍事技術：燧發槍／進階火繩機構問世。 |

---

## 3. `campaign_script.txt` 全部 `historic_event` 清單（共 140 個不重複 ID）

| # | 事件 ID | 遊戲內標題 (`TITLE`) | 說明節錄 (`BODY`) | 中文說明 |
| ---: | :--- | :--- | :--- | :--- |
| 1 | `difficulty_easy` | Roar of Conquest Mechanics | Welcome to Roar of Conquest, overhaul mod for Medieval II Total War! This mod was made possible not only by our own team... | 開局歡迎與難度提示：簡單難度（Roar of Conquest 模組說明）。 |
| 2 | `difficulty_medium` | Roar of Conquest Mechanics | Welcome to Roar of Conquest, overhaul mod for Medieval II Total War! This mod was made possible not only by our own team... | 開局歡迎與難度提示：普通難度（Roar of Conquest 模組說明）。 |
| 3 | `difficulty_hard` | Roar of Conquest Mechanics | Welcome to Roar of Conquest, overhaul mod for Medieval II Total War! This mod was made possible not only by our own team... | 開局歡迎與難度提示：困難難度（Roar of Conquest 模組說明）。 |
| 4 | `difficulty_very_hard` | Roar of Conquest Mechanics | Welcome to Roar of Conquest, overhaul mod for Medieval II Total War! This mod was made possible not only by our own team... | 開局歡迎與難度提示：極難難度（Roar of Conquest 模組說明）。 |
| 5 | `sack_ai` | Enemy camp sacked! | Great tidings my Lord! Our soldiers sacked the enemy camp!  This additional income will ease the pain of loosing our men... | 戰後劫掠成功：我軍洗劫敵軍營地，獲得額外戰利品收入。 |
| 6 | `sack_player` | Camp sacked! | Grave tidings my Lord! Our camp got sacked!  There's no single golden plate left to feast on. We'll take revenge on our ... | 戰後營地遭劫：我軍營地遭敵軍洗劫，損失財物與金銀。 |
| 7 | `extra_cost` | Extra Army cost? | An army is costly, especially in enemy lands, in Medieval times it wasn´t that much the supply that caused the extra cos... | 是否啟用「額外軍隊維護費」腳本：軍隊在敵境作戰時因補給困難而增加維護費。 |
| 8 | `mongols_invasion_warn` | A New Threat! | News has spread from merchants of the far east, who speak in great fear of a fierce warlord from Mongolia named Genghis ... | 蒙古入侵預警：遠東商人傳來成吉思汗與蒙古大軍即將西征的恐怖消息。 |
| 9 | `mongols_invasion_warn_mongols` | Time to Take Vengeance! | The so-called Khwazermid Empire, which killed our envoys two years ago will now pay for their treachery. Our army is uns... | 蒙古視角復仇預警：花剌子模兩年前殺害我方使者，蒙古大軍準備出征復仇。 |
| 10 | `mongols_invasion_warn_kwarezm` | The Horde Attacks! | The Mongolian envoys which we killed not longer than 2 years ago did speak the truth! The Horde is now trying to take ve... | 花剌子模視角預警：兩年前處死的蒙古使者所言非虛，蒙古大軍正前來報復。 |
| 11 | `the_mongols_emerge` | The Mongols Invade! | It is easy to become comfortable with the enemy you know, our familiar foes. But to discount the menaces that lurk beyon... | 蒙古大軍正式入侵地圖。 |
| 12 | `FRANKFURT` | Frankfurt seat of Power | Frankfurt was a major city of the Holy Roman Empire, being the seat of imperial elections since 885 and the city for imp... | 法蘭克福成為神聖羅馬帝國皇室選舉與加冕的權力核心城市。 |
| 13 | `GUARD_RETURNS` | France sends Troops | After your Alliance with France the french King allows a part of his royal guard to return home and serve their homeland... | 與法蘭西結盟後，法王允許部分蘇格蘭皇家衛隊返鄉效力。 |
| 14 | `training_info` | Veterans appear at the Court | Noble Veterans of many battles have appeared at your Court and there might be the Opportunity to that they share their W... | 歷戰老兵現身宮廷，可指派其訓練首都附近的將領提升戰爭技藝。 |
| 15 | `trained` | General Trained | An General close to your Capital was trained by an Veteran in the Art of Warfare. | 首都附近的一名將領已由老兵完成戰爭技藝訓練。 |
| 16 | `agent_limit` | Agent Limit | Do you want to play with the Agentlimit that limits the amount of agents for all factions to 3 Spies/Assassins, 25 Pries... | 是否啟用「事務官數量上限」（如間諜 11 名等），以改善遊戲後期效能。 |
| 17 | `fire_and_water` | Volcanos and Floods | Until today natural disaster have a major impact on human live, even more in the middle ages. Would you like to play wit... | 是否啟用「火山與洪水」天災腳本，讓中世紀自然災害對領地造成額外衝擊。 |
| 18 | `black_death_hits1` | A Plague from the Far East | Do you want to activate the Black death that will spread after turn 15? It will affect the whole map and cost many lives... | 是否啟用 1345 年後席捲全圖的黑死病瘟疫浪潮事件。 |
| 19 | `gnostic_templars` | Order recruitment rules? | Do you want to feel the consequences of being excommunicated by being denied the recruitment of Knightly Orders? This af... | 聖殿騎士團在聖地接觸神秘異端知識後的墮落事件選擇（影響後續異端／流放劇情）。 |
| 20 | `capital_riot` | Capital Riot | Should Capitals riot when they are occupied? If you accept faction Capitals and some other Settlements will get turmoil ... | 是否啟用「首都暴動」腳本：外敵佔領勢力首都或重要城鎮時將引發額外動盪。 |
| 21 | `timurid_union` | The Timurid Threat | Do you want to Union the Timurid and Ilkhanate Empire, to make Timurids stronger and give them a better start in campaig... | 是否讓帖木兒帝國與花剌子模（伊兒汗國）合併，強化帖木兒前期實力。 |
| 22 | `jerusalem_christian` | Jerusalem Captured | By the Grace of God, those who went forth in the name our Lord have captured Jerusalem. Thus the Holy city has been triu... | 基督教軍隊蒙主恩典攻克聖城耶路撒冷。 |
| 23 | `jerusalem_muslim` | Jerusalem Captured | Today the followers of the Prophet Mohammed rejoice. For Muslim armies have captured the Holy city of Jerusalem. | 穆斯林軍隊攻克聖城耶路撒冷。 |
| 24 | `jerusalem_pagan` | Jerusalem Captured | This cannot be! The Holy city of Jerusalem has been disgraced by the pagan hordes, reminding the old history of Rome. It... | 異教徒大軍攻佔並褻瀆了聖城耶路撒冷。 |
| 25 | `constantinople_latin_captured` | Constantinople Captured | Constantinople has fallen into the Hands of the Latins.    Only time will tell, if it is for the better or for the worse... | 君士坦丁堡落入拉丁（天主教）軍隊手中。 |
| 26 | `constantinople_byzantium_captured` | Constantinople Retaken | Today the Byzantines have retaken the city of Constantinople.    Once again becoming the seat of the Emperor and reestab... | 拜占庭軍隊收復君士坦丁堡，重設皇帝寶座。 |
| 27 | `constantinople_islam_captured` | Constantinople Captured | Today the followers of the Prophet Mohammed rejoice. For Muslim armies have captured the Red Apple of Bosporus.    Now t... | 穆斯林軍隊攻克博斯普魯斯的「紅蘋果」君士坦丁堡。 |
| 28 | `vienna_islam_captured` | Vienna Captured | Today the followers of the Prophet Mohammed rejoice. For Muslim armies have captured Vienna and established another foot... | 穆斯林軍隊攻克維也納，在歐洲建立新據點。 |
| 29 | `rome_christendom_captured` | Rome Captured | Today the Eternal city of Rome was captured by a christian force.    Time will tell, if it is for the better or for the ... | 永恆之城羅馬被基督教軍隊攻佔。 |
| 30 | `rome_byzantium_captured` | Rome Captured | Today the Eternal city of Rome was captured by the Byzantines.    Maybe the Roman Empire will rise anew. | 永恆之城羅馬被拜占庭軍隊攻佔，羅馬帝國或將復興。 |
| 31 | `rome_islam_captured` | Rome Captured | Today the followers of the Prophet Mohammed rejoice. For Muslim armies have captured the Eternal city of Rome. | 永恆之城羅馬被穆斯林軍隊攻佔。 |
| 32 | `paris_christendom_captured` | Paris Captured | Today the sinfull city of Paris was captured by a christian force.    Time will tell, if it is for the better or for the... | 巴黎被基督教軍隊攻佔。 |
| 33 | `paris_orthodox_captured` | Paris Captured | Today the Capital of Gaul was captured by the Byzantines Something with the name is wrong , but the Roman schoolars are ... | 高盧首府巴黎被拜占庭（東正教）軍隊攻佔。 |
| 34 | `paris_islam_captured` | Paris Captured | Today the followers of the Prophet Mohammed rejoice. For Muslim armies have captured the old city of Paris. Executions f... | 巴黎古城被穆斯林軍隊攻佔。 |
| 35 | `london_christendom_captured` | London Captured | Today the city of London was captured by a christian force.    Time will tell, if it is for the better or for the worse. | 倫敦被基督教軍隊攻佔。 |
| 36 | `london_orthodox_captured` | London Captured | Today the old province Capital of Britannia was captured by the Byzantines.    The roman Emperor came here to collect 90... | 昔日不列顛行省首府倫敦被拜占庭軍隊攻佔。 |
| 37 | `london_islam_captured` | London Captured | Today the followers of the Prophet Mohammed rejoice. For Muslim armies have captured the rainy city of London. Although ... | 多雨的倫敦城被穆斯林軍隊攻佔。 |
| 38 | `kalmar_christendom_captured` | Kalmar Captured | Today the old city of Kalmar was captured by a christian force.    Time will tell, if it is for the better or for the wo... | 卡爾馬古城被基督教軍隊攻佔。 |
| 39 | `kalmar_orthodox_captured` | Kalmar Captured | Today the old city of Kalmar was captured by the Byzantines.    Maybe the Roman Empire will rise anew. | 卡爾馬古城被拜占庭軍隊攻佔。 |
| 40 | `kalmar_islam_captured` | Kalmar Captured | Today the followers of the Prophet Mohammed rejoice.     For Muslim armies have captured the old city of Kalmar. | 卡爾馬古城被穆斯林軍隊攻佔。 |
| 41 | `cairo_christendom_captured` | Cairo Captured | Today the jewel of Egypt, Cairo, was captured by a christian force.    Time will tell, if it is for the better or for th... | 埃及明珠開羅被基督教軍隊攻佔。 |
| 42 | `cairo_orthodox_captured` | Cairo Captured | Today the jewel of Egypt, Cairo, was captured by the Byzantines.    Maybe the Roman Empire will rise anew. | 埃及明珠開羅被拜占庭軍隊攻佔。 |
| 43 | `cairo_islam_captured` | Cairo Captured | Today the followers of the Prophet Mohammed rejoice. For Muslim armies have captured  the jewel of Egypt, Cairo. | 埃及明珠開羅被穆斯林軍隊攻佔。 |
| 44 | `mecca_christendom_captured` | Mecca Captured | Today the most holy of Cities, Mecca, was captured by a christian force.    Time will tell, if it is for the better or f... | 伊斯蘭聖城麥加被基督教軍隊攻佔。 |
| 45 | `mecca_islam_captured` | Mecca Captured | Today the followers of the Prophet Mohammed rejoice. For Muslim armies have liberated the most Holy of Cities, Mecca. | 穆斯林軍隊光復聖城麥加。 |
| 46 | `america_discovered` | New World Discovered | Testing the theory that one can head east by sailing west carried the risk of a remote, watery grave. Yet this act of co... | 向西航行探索成功，發現新大陸（美洲）。 |
| 47 | `player_first_huge_cathedral` | Worlds First Huge Cathedral | If there were any lingering doubts as to the power of the church, they were dispelled once the people gazed upon God’s g... | 建成世界首座宏偉大教堂，展現教會無上威權。 |
| 48 | `player_first_great_jama` | First Great Jama | The Muslims do not worship symbols, for the prophet, blessed be his name, had decreed that to represent the divine with ... | 建成首座宏偉大清真寺（Great Jama）。 |
| 49 | `capital_change` | New Seat of Power | Moving the seat of power to another settlement opens a new chapter in the history. Soon the new Capital will be the plac... | 遷都事件：將權力中心遷往新城鎮，開啟歷史新篇章。 |
| 50 | `moors_king_event` | The Almohad Caliph is dead! | With the death of the late Moorish ruler, his heir has succeeded to the throne. The Royal Houses know not whether to fin... | 阿爾摩哈德哈里發駕崩，繼承人登基。 |
| 51 | `moors_regent_event` | End of a Dynasty? | With the death of the late Moorish ruler, a regent has been selected to administer the realm. The Royal Houses know not ... | 阿爾摩哈德君主駕崩，推舉攝政王理政。 |
| 52 | `portugal_king_event` | The King of Portugal is dead! | With the death of the late Portuguese ruler, his heir has succeeded to the throne. The Royal Houses know not whether to ... | 葡萄牙國王駕崩，繼承人登基。 |
| 53 | `portugal_regent_event` | End of a Dynasty? | With the death of the late Portuguese ruler, a regent has been selected to administer the realm. The Royal Houses know n... | 葡萄牙國王駕崩，推舉攝政王理政。 |
| 54 | `spain_king_event` | The King of Castile and León is dead! | With the death of the late Castilian ruler, his heir has succeeded to the throne. The Royal Houses know not whether to f... | 卡斯提爾與雷昂國王駕崩，繼承人登基。 |
| 55 | `spain_regent_event` | End of a Dynasty? | With the death of the late Castilian ruler, a regent has been selected to administer the realm. The Royal Houses know no... | 卡斯提爾君主駕崩，推舉攝政王理政。 |
| 56 | `turks_king_event` | The Ottoman Sultan is dead! | With the death of the late Ottoman ruler, his heir has succeeded to the throne. The Royal Houses know not whether to fin... | 塞爾柱蘇丹駕崩，繼承人登基。 |
| 57 | `turks_regent_event` | End of a Dynasty? | With the death of the late Ottoman ruler, a regent has been selected to administer the realm. The Royal Houses know not ... | 塞爾柱蘇丹駕崩，推舉攝政王理政。 |
| 58 | `egypt_king_event` | The Mamluk Sultan is dead! | With the death of the late Mamluk ruler, his heir has succeeded to the throne. The Royal Houses know not whether to find... | 馬穆魯克蘇丹駕崩，繼承人登基。 |
| 59 | `egypt_regent_event` | End of a Dynasty? | With the death of the late Mamluk ruler, a regent has been selected to administer the realm. The Royal Houses know not w... | 馬穆魯克蘇丹駕崩，推舉攝政王理政。 |
| 60 | `byzantium_king_event` | The Byzantine Emperor is dead! | With the death of the late Byzantine ruler, his heir has succeeded to the throne. The Royal Houses know not whether to f... | 拜占庭皇帝駕崩，繼承人登基。 |
| 61 | `byzantium_regent_event` | End of a Dynasty? | With the death of the late Byzantine ruler, a regent has been selected to administer the realm. The Royal Houses know no... | 拜占庭皇帝駕崩，推舉攝政王理政。 |
| 62 | `russia_king_event` | The Novgorodian Knyaz is dead! | With the death of the late Novgorodian ruler, his heir has succeeded to the throne. The Royal Houses know not whether to... | 諾夫哥羅德王公（Knyaz）逝世，繼承人繼位。 |
| 63 | `russia_regent_event` | End of a Dynasty? | With the death of the late Novgorodian ruler, a regent has been selected to administer the realm. The Royal Houses know ... | 諾夫哥羅德統治者逝世，推舉攝政者理政。 |
| 64 | `poland_king_event` | The Polish Senior Duke is dead! | With the death of the late Polish ruler, his heir has succeeded to the throne. The Royal Houses know not whether to find... | 波蘭大公（Senior Duke）逝世，繼承人繼位。 |
| 65 | `poland_regent_event` | End of a Dynasty? | With the death of the late Polish ruler, a regent has been selected to administer the realm. The Royal Houses know not w... | 波蘭統治者逝世，推舉攝政者理政。 |
| 66 | `lithuania_king_event` | The Lithuanian Duke is dead! | With the death of the late Lithuanian ruler, his heir has succeeded to the throne. The Royal Houses know not whether to ... | 立陶宛大公逝世，繼承人繼位。 |
| 67 | `lithuania_regent_event` | End of a Dynasty? | With the death of the late Lithuanian ruler, a regent has been selected to administer the realm. The Royal Houses know n... | 立陶宛統治者逝世，推舉攝政者理政。 |
| 68 | `hungary_king_event` | The King of Hungary is dead! | With the death of the late Hungarian ruler, his heir has succeeded to the throne. The Royal Houses know not whether to f... | 匈牙利國王駕崩，繼承人登基。 |
| 69 | `hungary_regent_event` | End of a Dynasty? | With the death of the late Hungarian ruler, a regent has been selected to administer the realm. The Royal Houses know no... | 匈牙利國王駕崩，推舉攝政王理政。 |
| 70 | `hre_king_event` | The Holy Roman Emperor is dead! | With the death of the late German ruler, his heir has succeeded to the throne. The Royal Houses know not whether to find... | 神聖羅馬帝國皇帝駕崩，繼承人登基。 |
| 71 | `hre_regent_event` | End of a Dynasty? | With the death of the late German ruler, a regent has been selected to administer the realm. The Royal Houses know not w... | 德意志君主駕崩，推舉攝政王理政。 |
| 72 | `france_king_event` | The King of France is dead! | With the death of the late French ruler, his heir has succeeded to the throne. The Royal Houses know not whether to find... | 法蘭西國王駕崩，繼承人登基。 |
| 73 | `france_regent_event` | End of a Dynasty? | With the death of the late French ruler, a regent has been selected to administer the realm. The Royal Houses know not w... | 法蘭西國王駕崩，推舉攝政王理政。 |
| 74 | `england_king_event` | The King of England is dead! | With the death of the late English ruler, his heir has succeeded to the throne. The Royal Houses know not whether to fin... | 英格蘭國王駕崩，繼承人登基。 |
| 75 | `england_regent_event` | End of a Dynasty? | With the death of the late English ruler, a regent has been selected to administer the realm. The Royal Houses know not ... | 英格蘭國王駕崩，推舉攝政王理政。 |
| 76 | `scotland_king_event` | The King of Scotland is dead! | With the death of the late Scottish ruler, his heir has succeeded to the throne. The Royal Houses know not whether to fi... | 蘇格蘭國王駕崩，繼承人登基。 |
| 77 | `scotland_regent_event` | End of a Dynasty? | With the death of the late Scottish ruler, a regent has been selected to administer the realm. The Royal Houses know not... | 蘇格蘭國王駕崩，推舉攝政王理政。 |
| 78 | `venice_king_event` | The Venetian Doge is dead! | With the death of the late Venetian ruler, his heir has succeeded to the throne. The Royal Houses know not whether to fi... | 威尼斯總督（Doge）逝世，繼承人繼任。 |
| 79 | `venice_regent_event` | End of a Dynasty? | With the death of the late Venetian ruler, a regent has been selected to administer the realm. The Royal Houses know not... | 威尼斯統治者逝世，推舉攝政者理政。 |
| 80 | `milan_king_event` | The Doge of Genoa is dead! | With the death of the late Genoese ruler, his heir has succeeded to the throne. The Royal Houses know not whether to fin... | 熱那亞總督（Doge）逝世，繼承人繼任。 |
| 81 | `milan_regent_event` | End of a Dynasty? | With the death of the late Genoese ruler, a regent has been selected to administer the realm. The Royal Houses know not ... | 熱那亞統治者逝世，推舉攝政者理政。 |
| 82 | `sicily_king_event` | The King of Sicily is dead! | With the death of the late Sicilian ruler, his heir has succeeded to the throne. The Royal Houses know not whether to fi... | 西西里國王駕崩，繼承人登基。 |
| 83 | `sicily_regent_event` | End of a Dynasty? | With the death of the late Sicilian ruler, a regent has been selected to administer the realm. The Royal Houses know not... | 西西里國王駕崩，推舉攝政王理政。 |
| 84 | `jerusalem_king_event` | The King of Jerusalem is dead! | With the death of the late ruler of Jerusalem, his heir has succeeded to the throne. The Order Brothers know not whether... | 耶路撒冷國王駕崩，繼承人登基。 |
| 85 | `jerusalem_regent_event` | End of a Dynasty? | With the death of the late ruler of Jerusalem, a regent has been selected to administer the realm. The Order Brothers kn... | 耶路撒冷國王駕崩，推舉攝政王理政。 |
| 86 | `kievan_rus_king_event` | The Kievan Veliky Knyaz is dead! | With the death of the late Kievan Rus ruler, his heir has succeeded to the throne. The Royal Houses know not whether to ... | 基輔大公（Veliky Knyaz）逝世，繼承人繼位。 |
| 87 | `kievan_rus_regent_event` | End of a Dynasty? | With the death of the late Kievan Rus ruler, a regent has been selected to administer the realm. The Royal Houses know n... | 基輔羅斯統治者逝世，推舉攝政者理政。 |
| 88 | `aragon_king_event` | The King of Aragon is dead! | With the death of the late Aragonese ruler, his heir has succeeded to the throne. The Royal Houses know not whether to f... | 亞拉岡國王駕崩，繼承人登基。 |
| 89 | `aragon_regent_event` | End of a Dynasty? | With the death of the late Aragonese ruler, a regent has been selected to administer the realm. The Royal Houses know no... | 亞拉岡國王駕崩，推舉攝政王理政。 |
| 90 | `denmark_king_event` | The King of Denmark is dead! | With the death of the late Danish ruler, his heir has succeeded to the throne. The Royal Houses know not whether to find... | 丹麥國王駕崩，繼承人登基。 |
| 91 | `denmark_regent_event` | End of a Dynasty? | With the death of the late Danish ruler, a regent has been selected to administer the realm. The Royal Houses know not w... | 丹麥國王駕崩，推舉攝政王理政。 |
| 92 | `norway_king_event` | The King of Norway is dead! | With the death of the late Norwegian ruler, his heir has succeeded to the throne. The Royal Houses know not whether to f... | 挪威國王駕崩，繼承人登基。 |
| 93 | `norway_regent_event` | End of a Dynasty? | With the death of the late Norwegian ruler, a regent has been selected to administer the realm. The Royal Houses know no... | 挪威國王駕崩，推舉攝政王理政。 |
| 94 | `teutonic_order_king_event` | The Teutonic Grandmaster is dead! | With the death of the Teutonic Order's Hochmeister, a successor has been elected to carry the title. The Order Brothers ... | 條頓騎士團大團長逝世，選出新任大團長繼位。 |
| 95 | `kwarezm_king_event` | The Ilkhanate Khan is dead! | With the death of the late Ilkhanate Empire ruler, his heir has succeeded to the throne. The Royal Houses know not wheth... | 花剌子模沙阿（Shah）駕崩，繼承人登基。 |
| 96 | `kwarezm_regent_event` | End of a Dynasty? | With the death of the late Ilkhanate Empire ruler, a regent has been selected to administer the realm. The Royal Houses ... | 花剌子模統治者駕崩，推舉攝政者理政。 |
| 97 | `cumans_king_event` | The King of Georgia is dead! | With the death of the late Georgian ruler, his heir has succeeded to the throne. The Royal Houses know not whether to fi... | 喬治亞國王駕崩，繼承人登基。 |
| 98 | `cumans_regent_event` | End of a Dynasty? | With the death of the late Georgian ruler, a regent has been selected to administer the realm. The Royal Houses know not... | 喬治亞國王駕崩，推舉攝政王理政。 |
| 99 | `timurids_king_event` | The Emir of the Timurids is dead! | With the death of the late Timurid ruler, his heir has succeeded to the throne. The Royal Houses know not whether to fin... | 帖木兒埃米爾（Emir）逝世，繼承人繼位。 |
| 100 | `timurids_regent_event` | End of a Dynasty? | With the death of the late Timurid ruler, a regent has been selected to administer the realm. The Royal Houses know not ... | 帖木兒統治者逝世，推舉攝政者理政。 |
| 101 | `mongols_king_event` | The Mongolian Khan is dead! | With the death of the late Mongolian ruler, his heir has succeeded to the throne. The Royal Houses know not whether to f... | 蒙古大汗逝世，繼承人繼位。 |
| 102 | `mongols_regent_event` | End of a Dynasty? | With the death of the late Mongolian ruler, a regent has been selected to administer the realm. The Royal Houses know no... | 蒙古統治者逝世，推舉攝政者理政。 |
| 103 | `bulgaria_king_event` | The Bulgarian Tsar is dead! | With the death of the late Bulgarian ruler, his heir has succeeded to the throne. The Royal Houses know not whether to f... | 保加利亞沙皇駕崩，繼承人登基。 |
| 104 | `bulgaria_regent_event` | End of a Dynasty? | With the death of the late Bulgarian ruler, a regent has been selected to administer the realm. The Royal Houses know no... | 保加利亞統治者駕崩，推舉攝政者理政。 |
| 105 | `great_fair` | Great Trade Fair | Sire, a great trade fair could be held at your capital, do you wish to fund this?  It will cost 2500 Florins, but may gi... | 是否花費 2,500 弗羅林於首都舉辦「大型貿易集市」，可提升商人與總督能力。 |
| 106 | `great_tourney` | Great Tournament | Sire, A great tournament could be held at your capital, do you wish to fund this?  It will cost 3000 Florins, but may gi... | 是否花費 3,000 弗羅林於首都舉辦「盛大比武大會」，可提升騎士戰力。 |
| 107 | `troubadours_event` | Troubadours Arrive | A famous group of Troubadours wish to perform at your court, do you wish to fund their performance.  Doing so will cost ... | 知名吟遊詩人團請求於宮廷獻藝，是否花費 1,000 弗羅林資助以提升聲望。 |
| 108 | `great_council` | Great Council | Sire, a great council has been called. Local priests wish to attend. Do you wish to fund this?  It will cost 1500 Florin... | 是否花費 1,500 弗羅林資助「宗教大公會議」，有助本地神職人員提升能力。 |
| 109 | `pirates` | Trade Routes Attacked | Sire, pirates and brigands have been attacking our trade routes.  We could fund some privateers to hunt them down for 50... | 海盜與強盜襲擊貿易路線，是否花費 5,000 弗羅林僱用私掠船清剿。 |
| 110 | `lithuania_conversion` | A New Faith for a New Era | As the roots of the Roman Catholic Church spread throughout Europe, a number of our nobles are now suggesting that Lithu... | 隨著羅馬天主教在歐洲擴張，立陶宛貴族提議改宗天主教，是否接受。 |
| 111 | `lithuania_converts` | A Catholic Lithuania | Christendom rejoices! The mother Church has gained a new sheep to the fold. The people of Lithuania have agreed to put a... | 立陶宛正式改宗羅馬天主教。 |
| 112 | `REEMERGING_FACTIONS` | Reemerging Factions | Do you want to play with the Reemerging Factions script? It will respawn Factions that have died out under the condition... | 是否啟用「滅亡勢力復辟」腳本：特定城鎮叛亂時可讓已滅亡勢力重新崛起。 |
| 113 | `scotland_emerged` | Rebellion in Scotland! | Tired of having to pay taxes to foreign rulers, the Scots have revolted. They have taken up arms and have sized the sett... | 勢力復辟／起義：蘇格蘭人起義反抗外族統治並奪回城鎮。 |
| 114 | `venice_emerged` | Rebellion in Venice! | Tired of having to pay taxes to foreign rulers, the Venetians have revolted. They have taken up arms and have sized the ... | 勢力復辟／起義：威尼斯人起義反抗外族統治並奪回城鎮。 |
| 115 | `sicily_emerged` | Rebellion in Southern Italy! | Tired of having to pay taxes to foreign rulers, the Sicilian have revolted. They have taken up arms and have sized the s... | 勢力復辟／起義：南義大利西西里人起義反抗外族統治並奪回城鎮。 |
| 116 | `milan_emerged` | Rebellion in Genoa! | Tired of having to pay taxes to foreign rulers, the Genoese have revolted. They have taken up arms and have sized the se... | 勢力復辟／起義：熱那亞／米蘭人起義反抗外族統治並奪回城鎮。 |
| 117 | `denmark_emerged` | Rebellion in Denmark! | Tired of having to pay taxes to foreign rulers, the Danes have revolted. They have taken up arms and have sized the sett... | 勢力復辟／起義：丹麥人起義反抗外族統治並奪回城鎮。 |
| 118 | `cumans_emerged` | Rebellion in Georgia! | Tired of having to pay taxes to foreign rulers, the Georgians have revolted. They have taken up arms and have sized the ... | 勢力復辟／起義：喬治亞人起義反抗外族統治並奪回城鎮。 |
| 119 | `turks_emerged` | Rebellion in Anatolia! | Tired of having to pay taxes to foreign rulers, the Turks have revolted. They have taken up arms and have sized the sett... | 勢力復辟／起義：安納托利亞土耳其人起義反抗外族統治並奪回城鎮。 |
| 120 | `france_emerged` | Rebellion in France! | Tired of having to pay taxes to foreign rulers, the French have revolted. They have taken up arms and have sized the set... | 勢力復辟／起義：法蘭西人起義反抗外族統治並奪回城鎮。 |
| 121 | `hre_emerged` | Rebellion in Germany! | Tired of having to pay taxes to foreign rulers, the Germans have revolted. They have taken up arms and have sized the se... | 勢力復辟／起義：德意志人起義反抗外族統治並奪回城鎮。 |
| 122 | `england_emerged` | Rebellion in England! | Tired of having to pay taxes to foreign rulers, the English have revolted. They have taken up arms and have sized the se... | 勢力復辟／起義：英格蘭人起義反抗外族統治並奪回城鎮。 |
| 123 | `portugal_emerged` | Rebellion in Portugal! | Tired of having to pay taxes to foreign rulers, the Portuguese have revolted. They have taken up arms and have sized the... | 勢力復辟／起義：葡萄牙人起義反抗外族統治並奪回城鎮。 |
| 124 | `poland_emerged` | Rebellion in Poland! | Tired of having to pay taxes to foreign rulers, the Poles have revolted. They have taken up arms and have sized the sett... | 勢力復辟／起義：波蘭人起義反抗外族統治並奪回城鎮。 |
| 125 | `byzantium_emerged` | Restoration of an ancient empire? | After years of plotting and resisting foreign rule, the Greeks have revolted. They have taken up arms and have sized the... | 勢力復辟／起義：希臘人起義並圖謀復興拜占庭古帝國。 |
| 126 | `moors_emerged` | Rebellion in North Africa! | Tired of having to pay taxes to foreign rulers, the Moors have revolted. They have taken up arms and have sized the sett... | 勢力復辟／起義：北非摩爾人起義反抗外族統治並奪回城鎮。 |
| 127 | `russia_emerged` | Rebellion in Novgorod! | Tired of having to pay taxes to foreign rulers, the Novgorodians have revolted. They have taken up arms and have sized t... | 勢力復辟／起義：諾夫哥羅德羅斯人起義反抗外族統治並奪回城鎮。 |
| 128 | `spain_emerged` | Rebellion in Spain! | Tired of having to pay taxes to foreign rulers, the Spanish have revolted. They have taken up arms and have sized the se... | 勢力復辟／起義：西班牙人起義反抗外族統治並奪回城鎮。 |
| 129 | `hungary_emerged` | Rebellion in Hungary! | Tired of having to pay taxes to foreign rulers, the Hungarians have revolted. They have taken up arms and have sized the... | 勢力復辟／起義：匈牙利人起義反抗外族統治並奪回城鎮。 |
| 130 | `aragon_emerged` | Rebellion in Spain! | Tired of having to pay taxes to foreign rulers, the Aragonese have revolted. They have taken up arms and have sized the ... | 勢力復辟／起義：亞拉岡人起義反抗外族統治並奪回城鎮。 |
| 131 | `lithuania_emerged` | Rebellion in the Baltic! | Tired of the imposed culture of their opressors, the Lithuanians have revolted. They have taken up arms and have sized t... | 勢力復辟／起義：波羅的海立陶宛人起義反抗外族統治並奪回城鎮。 |
| 132 | `kievan_rus_emerged` | Rebellion in Kiev! | Tired of having to pay taxes to foreign rulers, the Kievans have revolted. They have taken up arms and have sized the se... | 勢力復辟／起義：基輔羅斯人起義反抗外族統治並奪回城鎮。 |
| 133 | `norway_emerged` | Rebellion in Norway! | Tired of having to pay taxes to foreign rulers, the Norwegians have revolted. They have taken up arms and have sized the... | 勢力復辟／起義：挪威人起義反抗外族統治並奪回城鎮。 |
| 134 | `kwarezm_emerged` | Rebellion in Northern Persia! | Tired of having to pay taxes to foreign rulers, the Persians have revolted. They have taken up arms and have sized the s... | 勢力復辟／起義：北波斯／花剌子模人起義反抗外族統治並奪回城鎮。 |
| 135 | `egypt_emerged` | Rebellion in Egypt! | Tired of having to pay taxes to foreign rulers, the Sarracens have revolted. They have taken up arms and have sized the ... | 勢力復辟／起義：埃及撒拉森人起義反抗外族統治並奪回城鎮。 |
| 136 | `jerusalem_emerged` | Crusader State Created! | Crusaders have sized a settlement with support of the local population, They have created a new state under the banner o... | 勢力復辟：十字軍在當地民眾支持下重建耶路撒冷十字軍國。 |
| 137 | `teutonic_order_emerged` | Crusaders in the Baltic! | Knights of the Teutonic Order have sized some land with support of the local population, They have created a new state u... | 勢力復辟：條頓騎士團在波羅的海奪取領地重建騎士團國。 |
| 138 | `bulgaria_emerged` | Rebellion in Bulgaria! | Tired of having to pay taxes to foreign rulers, the Bulgarians have revolted. They have taken up arms and have sized the... | 勢力復辟／起義：保加利亞人起義反抗外族統治並奪回城鎮。 |
| 139 | `mongols_emerged` | Reinforcements from Asia arrive! | After the defeat of the last Mongol forces in the known World, new reinforcements from Asia have arrived. Together with ... | 蒙古援軍抵達：殘存蒙古軍敗退後，來自亞洲的新援軍再度現身。 |
| 140 | `timurids_emerged` | Reinforcements from Asia arrive! | After the defeat of the last Timurid forces in the known World, new reinforcements from Asia have arrived. Together with... | 帖木兒援軍抵達：殘存帖木兒軍敗退後，來自亞洲的新援軍再度現身。 |
