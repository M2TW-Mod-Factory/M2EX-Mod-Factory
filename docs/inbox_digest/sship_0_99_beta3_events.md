# sship@0.99b3 二擇一腳本與全部事件整理

- **主腳本**: `data/world/maps/campaign/imperial_campaign/campaign_script.txt`
- **編年史事件檔**: `data/world/maps/campaign/imperial_campaign/descr_events.txt`
- **Lua / Squirrel 腳本數**: 64

---

## 1. 二擇一選項腳本（`historic_event <id> true`，共 0 個）

- 本 Mod 主 `campaign_script.txt` 無 `historic_event ... true` 二擇一腳本。


---

## 2. `descr_events.txt` 編年史固定事件（共 128 條）

| 事件 ID | 參數（年份/圖片） | 遊戲內標題 (`TITLE`) | 中文說明 |
| :--- | :--- | :--- | :--- |
| `early_era` | `` | Early Era | 早期時代開局（Early Era 時代標記） |
| `info_diplomacy` | `; Diplomacy manual` | Diplomacy Guide | 外交指南（遊戲內外交手冊說明） |
| `diplomacy_hint1` | `; How to end unwanted war explanation` | How to end an unwanted war? | 外交提示：如何結束不想要的戰爭 |
| `lateran_council2` | `; more Canons of St Sepulchre available to KoJ; crossbow militia available in the cities in the Christian world` | The Second Lateran Council | 第二次拉特朗公會議（增加耶路撒冷王國聖墓騎士與基督教城市弩兵民兵） |
| `SCIENCE_BOOK_ALCHEMY` | `` | Liber de Compositione Alchemiae | 《煉金術合成論》問世（科學書籍） |
| `SCIENCE_BOOK_OF_SENTENCES` | `; benefits from the universities for NE and SE increased; there's a nice pic` | Libri Quatuor Sententiarum | 《四部箴言錄》問世（提升北歐與南歐大學收益） |
| `TECHNOLOGY_HEAVY_PLOUGH` | `; increases farm fertility in certain cultures` | The Carruca | 重犁／雙輪犁普及（提升特定文化圈農田肥沃度） |
| `BOOKS_EUROPEAN_PAPER` | `; catholics can build paper mills` | European Paper | 歐洲造紙術傳入（天主教勢力可建造造紙廠） |
| `SEA1_USE_OF_MAPS` | `; increased range for the Catholic mediterranean factions` | Use of maritime maps | 航海圖的應用（增加地中海天主教勢力艦隊航程） |
| `SCIENCE_TRANSLATION_MOVEMENT` | `` | Latin Translations | 拉丁語翻譯運動（將阿拉伯與希臘典籍譯為拉丁文） |
| `SCIENCE_TRANSLATION_GERARD` | `` | Gerardus Cremonensis | 克雷莫納的傑拉德（著名拉丁文翻譯家） |
| `BOOK_WINCHESTER_BIBLE` | `` | The Winchester Bible | 《溫徹斯特聖經》完成 |
| `FIRST_WINDMILL` | `` | Making the Wind Work | 第一座風車問世（風力應用於研磨與排水） |
| `BOOK_PRESTER_JOHN_LETTER` | `; no effect yet - maybe increase of piety? maybe additional book? maybe more pay off from crusade / gift to crusaders?` | Letter of Prester John | 《祭司王約翰的信》（歷史傳說事件，暫無實際腳本效果） |
| `lateran_council3` | `` | The Third Lateran Council | 第三次拉特朗公會議 |
| `first_rudder` | `` | Seafaring Innovation | 船尾舵問世（航海技術革新） |
| `TECHNOLOGY_SAWMILL` | `` | The Sawmill | 水力鋸木廠出現（技術革新） |
| `HISTORIC_HAMBURG_CITY_RIGHTS` | `; no specific pic yet, it should also be resetricted in visibility only to the northern factions` | Hamburg gets city rights | 漢堡獲得城市特許權 |
| `NAVAL_COMPASS_MUSLIM` | `; to be moved from here to script.txt` | Compass Used by Muslims | 穆斯林使用羅盤（待移至 script.txt 的航海事件） |
| `first_magnetic_compass` | `; increases movement range of the admirals (throug a trait in EDCT)` | The Compass | 磁羅盤問世（透過特質增加海軍將領移動力） |
| `BOOKS_CLAY_MOVABLE_TYPE` | `; no pic yet` | Rumors on a New Invention! | 泥活字印刷術傳聞（新發明傳聞） |
| `ad_abolendam` | `; inquisitors are going to be stronger (for difficulties)` | The Episcopal Inquisition | 發布《廢除異端》詔書：主教裁判所成立（強化審判官能力） |
| `maimonides` | `` | Maimonides | 猶太哲學家邁蒙尼德 |
| `SCIENCE_TRANSLATION_LIBER_SECRETORUM` | `; Alchemist Lab available for` | Liber Secretorum translated | 《秘密之書》譯本問世（解鎖煉金術士實驗室） |
| `HEAVY_MAIL_ARMOR` | `; _____ ESSENTIAL reform for many units _____` | Heavy Mail | 重型鎖子甲普及（多數兵種的重要軍事改革） |
| `ROLES_D_OLERON` | `; upper levels of ports of the NE factions provide now more trade income` | Rôles d'Oléron | 《奧萊龍海法》頒布（提升北歐勢力高階港口貿易收入） |
| `suhrawardi` | `` | Heretical philosopher executed | 異端哲學家蘇赫拉瓦迪遭處決 |
| `CHARITY_BEGUINES_BEGINNING` | `; no pic yet, no coding` | Beguines | 貝居安女修會興起（宗教慈善運動） |
| `rushd` | `` | Ibn Rushd | 哲學家伊本·魯世德（阿威羅伊） |
| `science_maths_zero_europe` | `; (Liber Abaci): more benefits from universities; also South Italian buildings provide more benefits` | Liber Abaci | 《算盤書》問世：歐洲引入零與阿拉伯數字（提升大學與南義大利建築收益） |
| `BOOK_CHRETIEN_DE_TROYES` | `; no effects` | Chrétien de Troyes | 法國詩人克雷蒂安·德·特魯瓦 |
| `ECONOMY_SCYTHE_INTRODUCED` | `; increased population growth in upper levels of farms` | The Scythe | 長柄大鐮引入（提升高階農田人口成長） |
| `TECHNOLOGY_WHEELBARROW` | `; increases discounts from Quarries and Stonemasons` | A Boon for Builders | 獨輪手推車問世（增加採石場與石匠行會折扣） |
| `childrens_crusade` | `` | Children's Crusade | 兒童十字軍事件 |
| `jazari` | `; Muslim Universities provide more benefits.` | Al-Jazari | 穆斯林工程師賈札里（提升穆斯林大學收益） |
| `franciscan_order_founded` | `; huge cathedrals increase the limit of priests` | Franciscan Order Founded | 方濟各會創立（大型主教堂增加牧師上限） |
| `mongols_invasion_warn` | `; MONGOLS ARE COMING (triggers scripts in script.txt)` | A New Threat! | 新的威脅：蒙古入侵預警（觸發主腳本蒙古相關事件） |
| `dominican_order_founded` | `; abbeys increase the limit of priests` | Dominican Order Founded | 道明會創立（修道院增加牧師上限） |
| `lateran_council4` | `; a lot of benefits increase for the Latin factions` | The Fourth Lateran Council | 第四次拉特朗公會議（為拉丁勢力帶來多項加成） |
| `ECONOMY_NEW_USES_OF_WATER_POWER` | `; to be modified!` | New Uses of Water Power | 水力新用途（水力機械經濟革新） |
| `BOOK_WOLFRAM_VON_ESCHENBACH` | `; no effects` | Wolfram von Eschenbach | 德國詩人沃爾夫拉姆·馮·埃申巴赫 |
| `torre_del_oro` | `` | A Grand Tower in Sevilla | 塞維利亞黃金塔建成 |
| `ARCHITECTURE_CHATEAU_GAILLARD` | `; no pic yet, no coding` | Château Gaillard | 加亞爾城堡建成（軍事建築里程碑） |
| `MOUNTED_CROSSBOWS` | `; _____ ESSENTIAL reform for many units _____` | New Crossbow Mechanics Developed | 騎馬弩兵與新式弩機發展（多數兵種的重要軍事改革） |
| `gunpowder_discovered` | `` | A Deadly New Weapon! | 火藥發現（致命的新武器問世） |
| `inquisition` | `; inquisitors are going to be stronger (for difficulties)` | The Papal Inquisition Begins | 教廷宗教裁判所正式設立（強化審判官能力） |
| `Francis_of_Assisi` | `` | Francis of Assisi Dies | 亞西西的聖方濟各逝世 |
| `athir` | `; Muslim Libraries provide more benefits.` | The Complete History | 歷史學家伊本·艾西爾《全史》（提升穆斯林圖書館收益） |
| `LLYWELYN_FAWR` | `; no pic` | Llywelyn Fawr | 威爾斯親王盧埃林大帝（Llywelyn Fawr） |
| `BYZANTIUM21_ADELPHOPOIESIS` | `; bonus for Mints/Banks` | Adelphopoiesis | 拜占庭「結義禮」（Adelphopoiesis，提供鑄幣廠／銀行加成） |
| `baitar` | `; Muslim Universities provide more benefits. Farms lvl 3 also provide more.` | Ibn al-Baitar | 植物學家伊本·貝塔爾（提升穆斯林大學與三級農田收益） |
| `tusi` | `` | The Ilkhan Stars | 天文學家納西爾丁·圖西（伊兒汗國天文曆法成就） |
| `TECHNOLOGY_HARBOUR_CRANE` | `; Great Crane possible to be built in Gdansk; in the future: more income from ports` | Harbour cranes | 港口起重機問世（格但斯克可建大起重機，提升港口收入） |
| `nafis` | `` | Ibn Nafis | 醫學家伊本·納菲斯（發現肺循環） |
| `MONEY_FIRST_FLORIN` | `; increases income from mints for Pisa and allows it avoiding some corruption` | Fiorino d'oro | 首批佛羅林金幣鑄造（提升比薩鑄幣廠收入並減少貪腐） |
| `MONEY_FIRST_DUCATO` | `; increases income from mints for Venice and allows it avoiding some corruption` | Ducato | 首批杜卡特金幣鑄造（提升威尼斯鑄幣廠收入並減少貪腐） |
| `BOOK_SPECULUM_MAIUS` | `; no effects yet` | Speculum Maius | 《大鏡》百科全書（Speculum Maius） |
| `ISLAM_BARID` | `` | The barid | 伊斯蘭驛站制度（Barid） |
| `CONCENTRIC_CASTLES` | `; _____ ESSENTIAL reform for many units _____` | Concentric Castles | 同心圓城堡出現（多數兵種的重要軍事改革） |
| `rumi` | `; Muslim theologian guilds provide more benefits` | Rumi | 蘇菲詩人魯米（提升穆斯林神學行會收益） |
| `1258_BAGHDAD_SACKED` | `` | Sack of Baghdad | 1258 年巴格達陷落與洗劫 |
| `POLAND4A_STATUTE_OF_KALISZ` | `` | Statute of Kalisz | 波蘭《卡利什法令》（保障猶太人權益） |
| `dante_born` | `; upper levels of Palazzo possible to be built; in the future may be turned into a mechanism` | Dante Alighieri is born | 詩人但丁·阿利吉耶里誕生（解鎖高階市政宮建築） |
| `MONEY_BARDI_BANK` | `; Enables building bank for Catholics. Raises the limit of mints. Raised the limit of money hording without loss due to thieves.` | Bardi and Peruzzi Operations Expand | 巴爾迪與佩魯齊銀行擴張（天主教可建銀行、提高鑄幣廠與免竊資金上限） |
| `CARTA_PISANA` | `; bonus for SE ports; increases movement range of the SE admirals (through a trait in EDCT)` | Portolana Charts | 《比薩海圖》問世（南歐港口加成並增加南歐海軍將領移動力） |
| `SCIENCE_BOOK_SUMMA_THEOLOGICA` | `; more benefits for the Latins from universities` | Summa Theologiae | 聖托馬斯·阿奎那《神學大全》（提升拉丁勢力大學收益） |
| `marco` | `; more units from Merchant guild for IT factions` | A distant visitor | 遠方來客：馬可波羅（義大利勢力商人行會解鎖更多兵種） |
| `NEW_TRADE_ROUTES` | `; more units from Merchant guild for ES catholic factions` | New trade routes in Europe | 歐洲新貿易路線開闢（伊比利天主教勢力商人行會解鎖更多兵種） |
| `first_mechanical_clock` | `` | Time Machine Made | 第一座機械鐘製成 |
| `SCIENCE_BOOK_ALBERTUS_MAGNUS` | `; no pic, maybe should be made in relation to the ancillary` | Albertus Magnus | 神學與自然哲學家大阿爾伯圖斯 |
| `CANNONS` | `; _____ ESSENTIAL reform for many units _____` | Cannons Developed | 火砲研發問世（多數兵種的重要軍事改革） |
| `NAVIGATION_IN_WINTER` | `; no bonuses coded yet` | Navigation in Winter | 冬季航海技術出現 |
| `first_eyeglasses` | `` | Lucid Visions | 第一副眼鏡問世 |
| `JEWS_FIRST_EXPULSIONS` | `` | First expulsion of the Jews | 首次大規模驅逐猶太人事件 |
| `SWISS_LEAGUE` | `; HRE turmoil points no longer reset` | The Everlasting League | 瑞士永久同盟成立（神聖羅馬帝國動盪點數不再重置） |
| `TRANSITIONAL_ARMOR` | `; _____ ESSENTIAL reform for many units _____` | Coat of Plates | 板甲衣／過渡鎧甲出現（多數兵種的重要軍事改革） |
| `new_era_begins` | `; used in many places but should be remade into a few events: new trade routs, practical application of gundpowder etc` | A New Era Begins | 新時代開啟（涵蓋新貿易路線與火藥實戰等時代標記） |
| `shirazi` | `` | The Pearly Crown | 天文學家庫特布丁·設拉子《珍珠王冠》 |
| `PAVISE_SHIELDS` | `; _____ ESSENTIAL reform for many units _____` | Pavise Shields | 大盾牌（Pavise）普及（多數兵種的重要軍事改革） |
| `MONEY_KREMNICA_MINT` | `; enables building of Banks by Poland and Hungary` | Kremnica Mint | 克雷姆尼察鑄幣廠（允許波蘭與匈牙利建造銀行） |
| `HRE20_SACHSENSPIEGEL` | `; not used yet` | Sachsenspiegel | 《薩克森明鏡》法典編纂 |
| `yunus_emre` | `; Muslim racing tracks give benefits` | Yunus Emre dies | 土耳其詩人尤努斯·埃姆雷逝世（穆斯林賽馬場獲得加成） |
| `FRANCE20_HOPITAL_TONNERRE` | `` | Hôtel-Dieu at Tonnerre | 法國托內爾主宮醫院建成 |
| `SCOTLAND_WARS_OF_INDEPENDENCE` | `; new units in Scotland` | The Wars of Scottish Independence | 蘇格蘭獨立戰爭爆發（蘇格蘭解鎖新兵種） |
| `KANKAN_MUSA` | `; _____ reform for many Muslim units _____` | Kankan Musa | 馬利帝國曼薩·穆薩（多數穆斯林兵種軍事改革） |
| `kathir` | `; Muslim Libraries provide more benefits.` | From The Beginning | 伊本·凱西爾《開端與終結》（提升穆斯林圖書館收益） |
| `BOOK_DEFENSOR_PACIS` | `` | Defensor pacis | 帕多瓦的馬西利烏斯《和平的保衛者》 |
| `first_blast_furnace` | `` | Man-Made Inferno! | 第一座高爐問世（人造煉獄般的冶鐵技術） |
| `first_public_clock` | `` | Time for Everyone | 第一座公共時鐘啟用 |
| `science_weather_forecast` | `` | Bold Predictions | 氣象預測學興起 |
| `hundred_years_war` | `` | The beginning of the Hundred Years' War | 英法百年戰爭爆發 |
| `HALF_PLATE_ARMOR` | `; _____ ESSENTIAL reform for many units _____` | Partial Plate Armor | 半身板甲問世（多數兵種的重要軍事改革） |
| `MONEY_BARDI_BANK_BANKRUPT` | `; no consequences yet, just a follow-up of a historical story` | Bardi and Peruzzi Go Bankrupt | 巴爾迪與佩魯齊銀行破產（歷史金融危機事件） |
| `ORDER_GARTER` | `` | Honi soit qui mal y pense | 嘉德勳章設立（「心懷邪念者可恥」） |
| `HANDGUN` | `; _____ ESSENTIAL reform for many units _____` | Handgun Developed | 手銃研發問世（多數兵種的重要軍事改革） |
| `battuta` | `; increases movement range of the Muslim admirals (throug a trait in EDCT)` | The Rihla | 旅行家伊本·白圖泰《遊記》（增加穆斯林海軍將領移動力） |
| `TIMURIDS_INVASION_WARN` | `; only event here` | An Even Greater Threat? | 更大的威脅？帖木兒入侵預警 |
| `CATALAN_ATLAS` | `` | Catalan Atlas | 《加泰隆尼亞地圖集》繪製完成 |
| `SHATIR` | `; Muslim Libraries provide more benefits.` | Ibn al-Shatir Dies | 天文學家伊本·沙蒂爾逝世（提升穆斯林圖書館收益） |
| `khaldun` | `; Muslim Universities provide more benefits.` | Muqaddimah | 伊本·赫勒敦《歷史緒論》（提升穆斯林大學收益） |
| `FULL_PLATE_ARMOR` | `; _____ ESSENTIAL reform for many units _____` | Full Plate Armor | 全身板甲問世（多數兵種的重要軍事改革） |
| `THE_TIMURIDS_EMERGE` | `; only event here, EDB: changes` | The Timurids Invade! | 帖木兒帝國大軍入侵（對應建築資料庫變更） |
| `MONEY_MEDICI_FAMILY` | `; SE factions can build the highest level of bank` | Banco dei Medici | 美第奇銀行家族崛起（南歐勢力可建最高階銀行） |
| `first_piano` | `` | Portable Pipe Organ? | 便攜式管風琴／早期鍵盤樂器問世 |
| `IMPROVED_METALLURGY` | `; _____ ESSENTIAL reform for many units _____` | Improved Metallurgy | 冶金術改良（多數兵種的重要軍事改革） |
| `world_is_round` | `` | A New Route to the East? | 地圓說與東方新航路探索 |
| `BOOKS_XYLOGRAPHICA` | `; no pic yet` | Xylographica | 木版畫印刷書（Xylographica）出現 |
| `BOOK_CITY_OF_LADIES` | `` | Le Livre de la Cité des Dames | 克里斯蒂娜·德·皮桑《淑女之城》 |
| `ORDER_DRAGON` | `` | Societas Draconistarum | 龍騎士團（Societas Draconistarum）創立 |
| `MONEY_FUGGER_FAMILY` | `; NE and EE factions can build the highest level of bank` | Fugger Banking Family | 富格爾銀行家族崛起（北歐與東歐勢力可建最高階銀行） |
| `MATCHLOCK` | `` | Matchlock Developed | 火繩槍研發問世 |
| `first_oil_painting` | `` | Pioneer of Paint | 油畫技法先驅出現 |
| `ORDER_GOLDEN_FLEECE` | `` | Toison d'Or | 金羊毛騎士團創立 |
| `GOTHIC_ARMOR` | `; _____ ESSENTIAL reform for many units _____` | Gothic Plate Armor | 哥德式板甲問世（多數兵種的重要軍事改革） |
| `science_de_docta_ignorantia` | `` | Of Learned Ignorance | 庫薩的尼古拉《論有學識的無知》 |
| `spain_unify` | `` | Spanish Empire | 西班牙統一（西班牙帝國形成） |
| `spanish_inquisition` | `` | The Spanish Inquisition begins | 西班牙宗教裁判所成立 |
| `malleus_maleficarum` | `` | The Hammer of Witches | 《女巫之槌》（Malleus Maleficarum）出版 |
| `science_da_vinci_ornithopter` | `` | Machines that Fly? | 達文西撲翼機（飛行器構想） |
| `BOOK_LIBER_CHRONICARUM` | `` | Liber Chronicarum | 《紐倫堡編年史》（Liber Chronicarum）出版 |
| `musket_invented` | `; used in descr_mercenaries` | Musket Developed | 大型火繩槍／滑膛銃問世（用於傭兵招募設定） |
| `first_watch` | `` | Portable Clock | 懷錶／便攜式時鐘問世 |
| `pike_and_shot` | `; _____ ESSENTIAL reform for many units _____` | Pike and Shot | 長槍與火槍方陣戰術（多數兵種的重要軍事改革） |
| `the_wheellock` | `` | Wheel-lock Developed | 輪燧槍研發問世 |
| `ADVANCED_METALLURGY` | `` | Advanced Metallurgy | 進階冶金術發展 |
| `ADV_MATCHLOCK` | `` | The Rise of Shot | 改良型火繩槍普及（射擊武器崛起） |
| `the_flintlock` | `` | Advanced Matchlock | 燧發槍研發問世 |
| `end_of_game` | `; technical event used in EDB in order for certain buildings not to be shown in the buildable roster` | End of game! | 遊戲結束標記（EDB 技術性事件，用於隱藏不可建造建築） |

---

## 3. `campaign_script.txt` 全部 `historic_event` 清單（共 0 個不重複 ID）

- 無 `campaign_script.txt` `historic_event`。

