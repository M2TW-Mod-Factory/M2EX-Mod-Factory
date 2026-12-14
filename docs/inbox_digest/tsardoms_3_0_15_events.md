# tsardoms@3.0.15 二擇一腳本與全部事件整理

- **主腳本**: `data/world/maps/campaign/imperial_campaign/campaign_script.txt`
- **編年史事件檔**: `data/world/maps/campaign/imperial_campaign/descr_events.txt`
- **Lua / Squirrel 腳本數**: 59

---

## 1. 二擇一選項腳本（`historic_event <id> true`，共 16 個）

| 事件 ID | 遊戲內標題 (`TITLE`) | 觸發條件與分支效果 | 遊戲內說明 (`BODY` 節錄) | 中文說明 |
| :--- | :--- | :--- | :--- | :--- |
| `HE_KING_ASSASSINATION` | A Conspiracy Rises! | `monitor_event FactionTurnStart FactionType naples` / `if I_LocalFaction naples`; `historic_event HE_KING_ASSASSINATION true factions { naples, } ; Deciding what the player will do` | My lord! A group of noble conspirators have asked for your help to murder the King! They say it is the best for our Kingdom! Will you listen to what they say an... | 那不勒斯玩家回合開始時觸發的二擇一事件，決定是否參與密謀刺殺國王。 |
| `NAPLES_REVENGE` | Naples Revenge | `monitor_event FactionTurnStart FactionType hungary` / `and I_TurnNumber = 6`; `and I_LocalFaction hungary` | My Lord, the unthinkable has happened. The king's brother and future king of Naples, Andras Anjou, has been assassinated by agents of his wife Joanna. We must a... | 匈牙利玩家於第 6 回合觸發的二擇一事件，決定是否為遭喬安娜刺殺的安德拉斯·安茹復仇。 |
| `bosnia_conversion` | Abandon Krstjani faith? | `monitor_event FactionTurnStart FactionType bosnia` / `if I_TurnNumber = 0`; `and I_LocalFaction bosnia` | Lord, should we abandon the Krstjani faith and submite to the Pope?  If you decline this event will reappear when the next faction leader comes to power. | 波士尼亞玩家於第 0 回合觸發的二擇一事件，決定是否放棄波士尼亞教會信仰並歸順教宗（拒絕則下任君主繼位時再觸發）。 |
| `black_death_hits` | A Plague from the Far East | `monitor_event FactionTurnStart FactionIsLocal` / `and I_TurnNumber = 1`; `historic_event black_death_hits true` | It appears that a terrible pestilence, that originated from as far away as China, has spread throughout the Mongol Empire. The disease has reached over the Casp... | 本地玩家於第 1 回合觸發的二擇一選項事件，決定是否啟用源自遠東的黑死病瘟疫機制。 |
| `extra_cost` | A Hardcore Gameplay? | `monitor_event FactionTurnStart FactionIsLocal` / `historic_event extra_cost true`; `while I_EventCounter extra_cost_accepted = 0` | My Lord, this is a summary of extra costs, estimated by your dutiful bureaucrats, for cost of changing the capital, and the maintenance of our armed forces in e... | 本地玩家觸發的硬核玩法二擇一選項事件，決定是否啟用遷都與軍隊維持費等額外開銷機制。 |
| `HE_CATALAN_MERCENARIES_OFFER` | An Interesting Offer! | `monitor_event FactionTurnStart FactionType byzantium` / `and I_SettlementOwner Constantinople = byzantium`; `and Treasury > 20000` | My Emperor!   A mercenary company made up of men from Catalonia has offered their services to us. Having left Catalonia in the past decades they have achieved g... | 拜占庭控制君士坦丁堡且國庫超過 20000 時觸發，決定是否僱傭加泰隆尼亞傭兵團。 |
| `HE_CONDOTTA_MERCENARIES_OFFER` | An Interesting Offer! | `monitor_event FactionTurnStart FactionType milan` / `and I_SettlementOwner Milan = milan`; `and Treasury > 20000` | My Lord!   We have found a mercenary company willing to offer their services to us! The military-service terms and conditions will be stipulated in a condotta (... | 米蘭控制米蘭且國庫超過 20000 時觸發，決定是否依僱傭契約僱傭孔多塔傭兵團。 |
| `HE_CONDOTTAC_MERCENARIES_OFFER` | An Interesting Offer! | `monitor_event FactionTurnStart FactionType milan` / `and I_SettlementOwner Milan = milan`; `and Treasury > 20000` | My Lord!   We have found a mercenary company willing to offer their services to us! The military-service terms and conditions will be stipulated in a condotta (... | 米蘭控制米蘭且國庫超過 20000 時觸發的另一項僱傭選項，決定是否僱傭孔多塔傭兵團。 |
| `HAWKWOOD_MERCENARIES_OFFER` | John Hawkwood arrives! | `monitor_event FactionTurnStart FactionType florence` / `and I_TurnNumber = 60`; `if I_LocalFaction florence` | My Lord, the famed English condottiere Sir John Hawkwood (known as Giovanni Acuto in Italian) and his mercenary White Company made up of mainly foreign Englishm... | 佛羅倫斯玩家於第 60 回合觸發，決定是否僱傭英國名將約翰·霍克伍德及其白衣傭兵團。 |
| `BARBIANO_MERCENARIES_OFFER` | Alberico da Barbiano arrives! | `monitor_event FactionTurnStart FactionType naples` / `and I_TurnNumber = 72`; `if I_LocalFaction naples` | My Lord, My Lord, the famed Italian condottiere Alberico da Barbiano and his mercenary Company of St George has arrived at the gates of our capital!  The mercen... | 那不勒斯玩家於第 72 回合觸發，決定是否僱傭義大利名將阿爾貝里科·達·巴比亞諾及其聖喬治傭兵團。 |
| `ottoman_expansion` | Rise of Ottomans | `monitor_event FactionTurnStart FactionIsLocal` / `and I_TurnNumber = 1`; `and not I_LocalFaction ottoman` | Historically, the Ottomans had a lightning fast expansion from Asian Minor to Europe. Going from a small beylik to an empire in the space of a few decades. Unfo... | 非鄂圖曼玩家於第 1 回合觸發，決定是否啟用鄂圖曼帝國快速擴張的歷史進程機制。 |
| `GJIN_ZENEBISHI_RISING` | Gjin Zenebishi Rising | `monitor_event FactionTurnStart FactionType albania` / `and I_LocalFaction albania`; `and I_TurnNumber = 44` | My Lord, Gjin Zenebishi a powerful warlord of the Zenebishi clan has emerged in Epirus and is staking a claim to control this region. We can either support him ... | 阿爾巴尼亞玩家於第 44 回合觸發，決定是否支持在伊庇魯斯崛起的軍閥吉恩·澤內比希。 |
| `ACCEPT_HUNGARIAN_SUZERAINTY` | Accept Hungarian Suzerainty? | `monitor_event FactionTurnStart FactionType croatia` / `if I_LocalFaction croatia`; `historic_event ACCEPT_HUNGARIAN_SUZERAINTY true factions { croatia, } ; Deciding what the player will do`<br>**Accept**: `[('IC_diplomacy', '1'), ('IC_diplomacy', '1')]` / **Decline**: `[('IC_diplomacy', '1'), ('IC_diplomacy', '1')]` | My Lord, it seems that the drive towards asserting our independence from the Kingdom of Hungary has raised the ire of the energetic young king Louis of Anjou. H... | 克羅埃西亞玩家觸發的二擇一事件，決定是否接受匈牙利國王拉約什一世的宗主權（包含外交計數調整）。 |
| `achaia_james_le_baux_join` | James le Baux for Prince! | `monitor_event FactionTurnStart FactionType achaia` / `and I_TurnNumber = 69`; `historic_event achaia_james_le_baux_join true factions { achaia, }` | James le Baux, who was proclaimed heir to the Principality by the late Prince Phillip II of Taranto, moves to take the throne from Joanna, the wife of Phillip, ... | 亞該亞於第 69 回合觸發的二擇一事件，決定是否支持詹姆斯·勒·博從喬安娜手中奪取親王之位。 |
| `MOLDOVA_CIVIL_WAR` | Civil War | `monitor_event FactionTurnStart FactionType moldova` / `and I_TurnNumber = 22`; `and I_LocalFaction moldova` | My Lord, a rebellious Vlach voivode from Maramures named Bogdan who has been in conflict for several years with the King of Hungary has now crossed the Carpathi... | 摩爾多瓦玩家於第 22 回合觸發，決定如何應對弗拉赫督軍博格丹跨越喀爾巴阡山脈引發的內戰。 |
| `bohemia_conversion` | Bohemian Civil War | `monitor_event FactionTurnStart FactionType bohemia` / `if I_TurnNumber = 148`; `and I_LocalFaction bohemia` | My Lord, the Hussite rebellion has begun! Should we choose to support the radical Hussite movement or crush the heretics?   If you choose to support the Hussite... | 波希米亞玩家於第 148 回合觸發的二擇一事件，決定在胡斯派起義時支持激進派或鎮壓異端。 |

---

## 2. `descr_events.txt` 編年史固定事件（共 83 條）

| 事件 ID | 參數（年份/圖片） | 遊戲內標題 (`TITLE`) | 中文說明 |
| :--- | :--- | :--- | :--- |
| `IMPERIAL_ELECTION` | `` | Imperial election (1346) | 1346 年歷史編年史事件：神聖羅馬帝國皇帝選舉。 |
| `OTTOMANS_CROSS_INTO_EUROPE` | `` | Ottomans Cross into Europe (1352) | 1352 年歷史編年史事件：鄂圖曼勢力跨海進入歐洲。 |
| `JANISSARY_REFORM` | `` | Janissary Reform (1365) | 1365 年歷史編年史事件：鄂圖曼耶尼切里軍團改革。 |
| `HANDGUN` | `` | Handgun Developed (1370) | 1370 年歷史編年史事件：手銃火器研發問世。 |
| `SWISS_PIKEMEN` | `` | Swiss Pikemen (1370) | 1370 年歷史編年史事件：瑞士長槍兵方陣登場。 |
| `SHATIR` | `` | Ibn al-Shatir Dies (1375) | 1375 年歷史編年史事件：阿拉伯天文學家伊本·沙蒂爾逝世。 |
| `FULL_PLATE_ARMOR` | `` | Churburg Plate Armor (1370s) | 1370 年代歷史編年史事件：丘爾堡全身板甲問世。 |
| `PAVISE` | `` | Pavise (1380s) | 1380 年代歷史編年史事件：帕維斯大型立盾普及。 |
| `DEATH_OF_DAN` | `` | Death of Dan I (1386) | 1386 年歷史編年史事件：瓦拉幾亞大公丹一世逝世。 |
| `SOLAK_ARCHERS` | `` | Solak Guard Archers introduced (1389) | 1389 年歷史編年史事件：鄂圖曼索拉克近衛弓箭手設立。 |
| `KUL_UNITS` | `` | Seljuk Restoration (1370) | 1370 年歷史編年史事件：塞爾柱復興與庫爾部隊登場。 |
| `ITALIAN_MERCENARIES` | `` | Braccio & Sforza Mercenaries (1390) | 1390 年歷史編年史事件：布拉喬與斯福爾扎義大利傭兵團興起。 |
| `DANESTI_DRACULESTI_FEUD` | `` | Danesti - Draculesti Feud (1390) | 1390 年歷史編年史事件：達內什蒂與德拉庫列什蒂家族世仇。 |
| `MILITIA_PORTALIS` | `` | Militia Portalis (1397) | 1397 年歷史編年史事件：匈牙利實施門戶民兵制。 |
| `SERBIAN_HUSSARS` | `` | Lazarevic Military Decre (1397) | 1397 年歷史編年史事件：拉扎雷維奇軍事法令頒布（塞爾維亞驃騎兵）。 |
| `PLATE_MAIL` | `` | Eastern Plated Mail (1400) | 1400 年歷史編年史事件：東方板鏈甲普及。 |
| `IMPROVED_METALLURGY` | `` | Improved Metallurgy (1400) | 1400 年歷史編年史事件：冶金技術改良。 |
| `ARMAS` | `` | Armas Guard | 歷史編年史事件：阿爾馬什近衛軍設立。 |
| `ORDER_OF_THE_DRAGON` | `` | Order of the Dragon (1408) | 1408 年歷史編年史事件：龍騎士團創立。 |
| `IMPROVED_METALLURGY2` | `` | Improved Metallurgy Spreads (Early 15th Century) | 15 世紀初歷史編年史事件：改良冶金技術向外傳播。 |
| `CUMAN_ASSIMILATION` | `` | Cuman assimilation (1420) | 1420 年歷史編年史事件：庫曼人逐漸融入當地社會。 |
| `ARQUEBUS` | `` | Arquebus (Early to mid 15th Century) | 15 世紀初至中葉歷史編年史事件：火繩鉤銃問世。 |
| `MILANESE_ARMOR` | `` | Milanese Plate Armor (1430) | 1430 年歷史編年史事件：米蘭式全身板甲問世。 |
| `PIETRO_QUERINI_RETURNS_TO_VENICE` | `` | Pietro Querini returns to Venice! (1432) | 1432 年歷史編年史事件：航海家彼得羅·奎里尼返回威尼斯。 |
| `HUSSITES` | `` | Hussite Mercenaries (1435) | 1435 年歷史編年史事件：胡斯派傭兵團登場。 |
| `GOTHIC_ARMOR` | `` | Gothic Plate Armor (1450) | 1450 年歷史編年史事件：哥德式板甲問世。 |
| `SWISS_MERCENARIES` | `` | Swiss Mercenaries (1450) | 1450 年歷史編年史事件：瑞士傭兵團聲名大噪。 |
| `EARTHQUAKE_IN_NAPLES` | `` | Napoli Endures Earthquake! (1454) | 1454 年歷史編年史事件：那不勒斯遭遇強烈地震。 |
| `STRADIOTS` | `` | Stradiots (1460) | 1460 年歷史編年史事件：巴爾幹斯特拉迪奧特輕騎兵登場。 |
| `ITALIAN_PIKEMEN` | `` | Pikemen (1460) | 1460 年歷史編年史事件：義大利長槍兵登場。 |
| `HAJDUKS` | `` | Hajduks (Mid to late 15th Century) | 15 世紀中後期歷史編年史事件：巴爾幹海杜克反抗軍興起。 |
| `HUNGARIAN_HUSSARS` | `` | Hussars (1470) | 1470 年歷史編年史事件：匈牙利驃騎兵登場。 |
| `TURKISH_GUNNERS` | `` | Guns Introduced into Jannissary Corps (1470) | 1470 年歷史編年史事件：耶尼切里軍團正式配備火槍。 |
| `LINGUA_VETERI_RAGUSEA` | `` | Lingua Veteri Ragusea (1472) | 1472 年歷史編年史事件：拉古薩古老方言與文獻記載。 |
| `MATCHLOCK` | `` | Matchlock Arquebus (1470s) | 1470 年代歷史編年史事件：火繩槍機關問世。 |
| `ROTULARI` | `` | Rotulari (1475) | 1475 年歷史編年史事件：羅圖拉里部隊設立。 |
| `MOUNTED_ARQUEBUSIERS` | `` | Mounted Arquebusiers (Late 15th Century) | 15 世紀末歷史編年史事件：騎乘火繩槍兵登場。 |
| `HUMBARAJI` | `` | Humbaraji Grenadiers (1480) | 1480 年歷史編年史事件：鄂圖曼洪巴拉吉擲彈兵設立。 |
| `CUIRASSIERS` | `` | Cuirassiers (1484) | 1484 年歷史編年史事件：胸甲騎兵登場。 |
| `DELI` | `` | Delis Introduced (1485) | 1485 年歷史編年史事件：鄂圖曼德里輕騎兵設立。 |
| `LANDSKNECHTS` | `` | Landsknecht Reform (1487) | 1487 年歷史編年史事件：德意志蘭茨克內希特傭兵改革。 |
| `COLUNELLA_REFORM` | `` | Colunella reform by el Gran Capitan (1495) | 1495 年歷史編年史事件：大隊長科爾多瓦推行縱隊軍事改革。 |
| `MUSKET_INVENTED` | `` | Musket Developed (Early 16th Century) | 16 世紀初歷史編年史事件：大型火槍問世。 |
| `MAXIMILIAN_ARMOR` | `` | Maximilian armour (1500) | 1500 年歷史編年史事件：馬克西米利安式板甲問世。 |
| `MACHIAVELLI_REFORM` | `` | Machiavelli Reform (1500) | 1500 年歷史編年史事件：馬基維利軍事改革。 |
| `SWISS_GUARD` | `` | Swiss Guard (1505) | 1505 年歷史編年史事件：教宗瑞士近衛隊成立。 |
| `EARTHQUAKE_IN_FRIULI` | `` | The Friuli Earthquake (1348) | 1348 年歷史編年史事件：弗留利大地震。 |
| `EARTHQUAKE_IN_APENNINE` | `` | The Apennine Earthquakes (1349) | 1349 年歷史編年史事件：亞平寧山脈連環地震。 |
| `SAINT_PARASKEVA_OF_THE_BALKANS` | `` | Saint Paraskeva (1385) | 1385 年歷史編年史事件：巴爾幹聖帕拉斯凱娃事蹟。 |
| `A_SAINTS_RELIC` | `` | A Saint's Relics (1402) | 1402 年歷史編年史事件：聖人聖髑現世。 |
| `geographia` | `` | Geographia published! (1406) | 1406 年歷史編年史事件：托勒密《地理學》譯本出版。 |
| `antillia` | `` | The Discovery of Antillia (1426) | 1426 年歷史編年史事件：大西洋神秘島嶼安提利亞的傳說與發現。 |
| `PAGAN_PHILOSOPHER` | `` | Pagan Philosopher (1438) | 1438 年歷史編年史事件：異教哲學家普萊索引發思想波瀾。 |
| `west_is_east` | `` | West is East (1476) | 1476 年歷史編年史事件：向西航行即抵東方之說興起。 |
| `columbus` | `` | Cristóbal Colón arrives in Asia (1492) | 1492 年歷史編年史事件：克里斯多福·哥倫布航抵「亞洲」新大陸。 |
| `a_new_world` | `` | A New World (1502) | 1502 年歷史編年史事件：確認發現新世界。 |
| `JAN_HUS_EXCOMMUNICATED` | `` | Jan Hus Excommunicated (1410) | 1410 年歷史編年史事件：揚·胡斯遭教宗絕罰。 |
| `JAN_HUS_BURNED_AT_THE_STAKE` | `` | Jan Hus is burnt at the stake (1415) | 1415 年歷史編年史事件：揚·胡斯被處以火刑。 |
| `HUSSITE_REBELLION_BEGINS` | `` | The Hussite Rebellion Begins (1419) | 1419 年歷史編年史事件：胡斯派起義全面爆發。 |
| `first_blast_furnace` | `` | Man-made Inferno! (1350) | 1350 年歷史編年史事件：第一座高爐問世。 |
| `grote_mandenke` | `` | The Great Drowning of Men (1362) | 1362 年歷史編年史事件：北海「大淹溺」特大風暴潮災難。 |
| `first_piano` | `` | Portable Pipe Organ? (1400) | 1400 年歷史編年史事件：便攜式管風琴（早期鍵盤樂器）問世。 |
| `first_oil_painting` | `` | Pioneer of Paint (1420) | 1420 年歷史編年史事件：油畫技法先驅誕生。 |
| `science_de_docta_ignorantia` | `` | Of Learned Ignorance (1444) | 1444 年歷史編年史事件：庫薩的尼古拉發表《論有學識的無知》。 |
| `first_printing_press` | `` | The Mechanical Scribe! (1454) | 1454 年歷史編年史事件：古騰堡活字印刷機問世。 |
| `malleus_maleficarum` | `` | The Hammer of Witches' (1486) | 1486 年歷史編年史事件：《女巫之槌》出版。 |
| `science_da_vinci_ornithopter` | `` | Machines that Fly? (1492) | 1492 年歷史編年史事件：達文西設計撲翼飛行器。 |
| `first_watch` | `` | Portable Clock (1510) | 1510 年歷史編年史事件：便攜式懷錶問世。 |
| `timurids_invasion_warn` | `` | A Great Threat from the East? | 歷史編年史事件：來自東方的帖木兒帝國威脅預警。 |
| `timur_news_01` | `` | Fall of Balkh (1370) | 1370 年帖木兒動向快報：巴爾赫陷落。 |
| `timur_news_02` | `` | Fall of Urgench (1379) | 1379 年帖木兒動向快報：烏爾根奇陷落。 |
| `timur_news_03` | `` | Fall of Herat (1381) | 1381 年帖木兒動向快報：赫拉特陷落。 |
| `timur_news_05` | `` | Sacking of Moscow (1382) | 1382 年帖木兒動向快報：莫斯科遭劫掠（脫脫迷失汗）。 |
| `timur_news_06` | `` | Fall of Soltaniyeh (1384) | 1384 年帖木兒動向快報：蘇丹尼耶陷落。 |
| `timur_news_07` | `` | Fall of Tbilisi (1386) | 1386 年帖木兒動向快報：提比里斯陷落。 |
| `timur_news_08` | `` | Fall of Isfahan and Shiraz (1387) | 1387 年帖木兒動向快報：伊斯法罕與設拉子陷落。 |
| `timur_news_09` | `` | Battle of Kondurcha River (1391) | 1391 年帖木兒動向快報：昆都爾恰河戰役。 |
| `timur_news_10` | `` | Fall of Baghdad (1393) | 1393 年帖木兒動向快報：巴格達陷落。 |
| `timur_news_11` | `` | Sack of Georgia (1394) | 1394 年帖木兒動向快報：喬治亞遭劫掠。 |
| `timur_news_12` | `` | Battle of the Terek River (1395) | 1395 年帖木兒動向快報：捷列克河戰役。 |
| `timur_news_13` | `` | Fall of Delhi (1398) | 1398 年帖木兒動向快報：德里陷落。 |
| `timur_news_14` | `` | Fall of Aleppo, Damascus (1400) | 1400 年帖木兒動向快報：阿勒頗與大馬士革陷落。 |
| `timur_news_15` | `` | Sack of Baghdad (1401) | 1401 年帖木兒動向快報：巴格達再遭屠城劫掠。 |

---

## 3. `campaign_script.txt` 全部 `historic_event` 清單（共 314 個不重複 ID）

| # | 事件 ID | 遊戲內標題 (`TITLE`) | 說明節錄 (`BODY`) | 中文說明 |
| ---: | :--- | :--- | :--- | :--- |
| 1 | `roman_coronation_video` | Roman Coronation | . | 羅馬皇帝加冕動畫觸發事件。 |
| 2 | `roman_coronation` | Roman Coronation | This day shall be written down with golden letters in the book of History, and this event will be remembered by all nati... | 羅馬皇帝加冕典禮歷史事件，宣告帝國正統加冕。 |
| 3 | `welcome_hungary` | Welcome to Tsardoms Total War! | The young king of Hungary Lajos I has proven to be an energetic ruler in the first years of his reign. He has campaigned... | 匈牙利開局歡迎事件，介紹年輕國王拉約什一世的統治與征戰背景。 |
| 4 | `welcome_croatia` | Welcome to Tsardoms Total War! | The House of Subic has been one of the most powerful noble houses in Croatia for centuries. Mladen II Subic achieved fam... | 克羅埃西亞開局歡迎事件，介紹舒比奇家族與當地歷史背景。 |
| 5 | `welcome_bosnia` | Welcome to Tsardoms Total War! | The Banate of Bosnia is currently in a very prosperous period. The state is greatly expanding and has a steady stream of... | 波士尼亞開局歡迎事件，介紹波士尼亞總督領的繁榮擴張時期。 |
| 6 | `welcome_ragusa` | Welcome to Tsardoms Total War! | While under the sovereignty of Venice, Ragusa adopted many of the Venetian state institutions but maintained much of its... | 拉古薩開局歡迎事件，介紹其在威尼斯宗主權下維持自治的體制。 |
| 7 | `welcome_serbia` | Welcome to Tsardoms Total War! | For the last two centuries Serbia has been ruled by the Nemanjic family. Under their stable and prosperous rule, Serbia ... | 塞爾維亞開局歡迎事件，介紹內馬尼亞王朝兩世紀以來的強盛統治。 |
| 8 | `welcome_bulgaria` | Welcome to Tsardoms Total War! | For more than a century, ever since the Mongols' arrival and raids, the once mighty Empire of Ivan Asen II has been in s... | 保加利亞開局歡迎事件，介紹伊凡·阿森二世之後帝國面臨的衰落處境。 |
| 9 | `welcome_wallachia` | Welcome to Tsardoms Total War! | On the throne of Wallachia the now old Basarab has been ruling the country as Voivode for over 30 years since the early ... | 瓦拉幾亞開局歡迎事件，介紹老督軍巴薩拉布長達三十餘年的統治。 |
| 10 | `historical_notes` | Historical Notes | Tsardoms aims to accurately represent the historical reality of the year 1345. We have undertaken over a decade of histo... | 模組歷史背景說明事件，闡述 1345 年開局的歷史考據與設計理念。 |
| 11 | `welcome_moldova` | Welcome to Tsardoms Total War! | Currently, the Principality of Moldova is still a tributary state of the powerful Kingdom of Hungary, located to the Wes... | 摩爾多瓦開局歡迎事件，介紹其作為匈牙利王國附庸國的開局局勢。 |
| 12 | `welcome_tatars` | Welcome to Tsardoms Total War! | It has been 3 years since Janibeg has ascended the throne of the Golden Horde and disposed of his brothers. The lands of... | 金帳汗國開局歡迎事件，介紹札尼別汗登基三年後的汗國局勢。 |
| 13 | `welcome_byzantium` | Welcome to Tsardoms Total War! | It has been 4 years since the Roman Emperor Andronikos Palaiologos died leaving behind him a minor heir that is too youn... | 拜占庭開局歡迎事件，介紹安德洛尼卡三世逝世後幼主與攝政危機。 |
| 14 | `welcome_achaia` | Welcome to Tsardoms Total War! | In the year 1345, the Principality of Achaia stood as a fading but resilient remnant of the Latin Empire, a relic of the... | 亞該亞開局歡迎事件，介紹 1345 年拉丁帝國殘餘親王國的存續狀況。 |
| 15 | `welcome_rhodes` | Welcome to Tsardoms Total War! | Currently the order is in possession of the island of Rhodes as well as several other islands in the Greek archipelago s... | 羅德島騎士團開局歡迎事件，介紹醫院騎士團控制羅德島與愛琴海群島的局勢。 |
| 16 | `welcome_ottoman` | Welcome to Tsardoms Total War! | It has been 19 years since Orhan has become the second Ottoman sultan. Since then the Ottoman beylik has gone from a sma... | 鄂圖曼開局歡迎事件，介紹奧爾汗成為第二任蘇丹以來的崛起歷程。 |
| 17 | `welcome_aydin` | Welcome to Tsardoms Total War! | The beylik of Aydin is under the rule of Umur beg, known as Umur the Lion. His fame has spread wide across Anatolia and ... | 艾登侯國開局歡迎事件，介紹「獅子」烏穆爾貝伊在安納托利亞的威名。 |
| 18 | `welcome_karaman` | Welcome to Tsardoms Total War! | It has been almost 40 years since the dissolution of the Sultanate of Rum. Ever since then the various break-away parts ... | 卡拉曼侯國開局歡迎事件，介紹羅姆蘇丹國解體約 40 年後的安納托利亞割據。 |
| 19 | `welcome_venice` | Welcome to Tsardoms Total War! | Originating as a small settlement in a swampy lagoon The Republic of Venice is now a large colonial empire spanning from... | 威尼斯開局歡迎事件，介紹其從潟湖聚落發展為龐大海上殖民帝國的歷程。 |
| 20 | `welcome_milan` | Welcome to Tsardoms Total War! | The lord (signore) of Milan is now Luchino Visconti who has been ruling for 7 years by himself. Prior to this he was co-... | 米蘭開局歡迎事件，介紹盧基諾·維斯孔蒂獨攬米蘭大權的統治背景。 |
| 21 | `welcome_genoa` | Welcome to Tsardoms Total War! | It has been one year since Simone Boccanegra has been ousted from power in Genoa. Under his rule the Superb Republic ext... | 熱那亞開局歡迎事件，介紹西蒙尼·博卡內格拉下台一年後的共和國局勢。 |
| 22 | `welcome_florence` | Welcome to Tsardoms Total War! | It has been over 4 years since the major banking families of Florence went bankrupt and the adventurer Walter of Brienne... | 佛羅倫斯開局歡迎事件，介紹銀行業破產與沃爾特·德·布里安被逐後的局勢。 |
| 23 | `welcome_naples` | Welcome to Tsardoms Total War! | The Kingdom of Naples is the informal name of the polity officially known as the Kingdom of Sicily which existed on the ... | 那不勒斯開局歡迎事件，介紹名義上仍稱西西里王國的半島政權背景。 |
| 24 | `welcome_trinacria` | Welcome to Tsardoms Total War! | It has been over 40 years since the war of the Sicilian Vespers ended and the Kingdom of Sicily was split in two between... | 特里納克里亞開局歡迎事件，介紹西西里晚禱戰爭後王國一分為二的歷史。 |
| 25 | `welcome_bohemia` | Welcome to Tsardoms Total War! | The first decade of the 14th century sees the demise of two long-established indigenous dynasties in eastern Europe. The... | 波希米亞開局歡迎事件，介紹 14 世紀初東歐本土王朝更迭的歷史背景。 |
| 26 | `welcome_austria` | Welcome to Tsardoms Total War! | It has been 37 years since Albert of Habsburg, King of Germany and future Holy Roman Emperor, was assassinated. In one s... | 奧地利開局歡迎事件，介紹哈布斯堡家族阿爾布雷希特遇刺 37 年後的局勢。 |
| 27 | `welcome_bavaria` | Welcome to Tsardoms Total War! | Among the major noble houses of the Holy Roman Empire, none have retained such a strong connection to their homelands as... | 巴伐利亞開局歡迎事件，介紹神聖羅馬帝國境內與故土聯繫緊密的維特爾斯巴赫家族。 |
| 28 | `welcome_switzerland` | Welcome to Tsardoms Total War! | The alliance between the cities that formed the Swiss Confederacy has been in place now for over 50 years. The Swiss can... | 瑞士開局歡迎事件，介紹瑞士邦聯成立五十餘年來的城市同盟。 |
| 29 | `welcome_kantakouzenos` | Welcome to Tsardoms Total War! | It has been 4 years since the Roman Emperor Andronikos Palaiologos died leaving behind him a minor heir that is too youn... | 坎塔庫澤諾斯派系開局歡迎事件，介紹安德洛尼卡三世逝世後的羅馬帝國內戰開端。 |
| 30 | `welcome_noble_house` | Noble Houses in Tsardoms | Tsardoms Total War features a noble house system with every faction having 4 noble houses: the ruling royal house and 3 ... | 貴族家族系統介紹事件，說明每個派系擁有王室與三個貴族家族的機制。 |
| 31 | `welcome_regional_titles` | Regional Titles Ancillary System | Tsardoms Total War features a title system which is linked to controlling certain territories.   Generally, the title an... | 地區頭銜隨從系統介紹事件，說明佔領特定領土可獲得對應頭銜隨從。 |
| 32 | `serbian_coronation_mission` | Serbian Coronation Mission | The Serbian ruler Stefan Dusan IV has been King of Serbs for the past 14 years and has expanding his lands further and f... | 塞爾維亞加冕任務事件，介紹斯特凡·杜尚擴張領土並謀求稱帝加冕的條件。 |
| 33 | `guelphs_and_ghibellines` | Guelphs and Ghibellines | Guelph (often spelled Guelf; in Italian Guelfo, plural Guelfi) is an Italian form of the name of the House of Welf, the ... | 歸爾甫派與吉伯林派背景事件，介紹義大利親教宗與親皇帝兩大陣營的歷史淵源。 |
| 34 | `siege_of_zadar` | The Siege of Zadar | My Lord, the independent city of Zadar is under attack by the forces of the Venetian Republic!  The siege resulted from ... | 扎達爾圍城戰事件，通報獨立城市扎達爾正遭受威尼斯共和國軍隊圍攻。 |
| 35 | `sack_of_constantinople` | Sack of Constantinople |        “Everyone in pain, lamentations and weeping in the alleys, wailings on the streets, crying inside the Churches, m... | 君士坦丁堡洗劫事件，引述歷史文獻哀嘆帝都陷落與劫掠的慘狀。 |
| 36 | `civil_war_byzantium` | Roman Civil War | In June of the 1341th year of our Lord our beloved Emperor Andronicus III Palaiologos passed away leaving the whole civi... | 拜占庭視角的羅馬內戰事件，敘述安德洛尼卡三世駕崩後內戰爆發的經過。 |
| 37 | `civil_war_kantakouzenos` | Roman Civil War | In 1341 the Emperor Andronicus III Palaiologos passed away leaving the whole civilized world in great sorrow. To protect... | 坎塔庫澤諾斯視角的羅馬內戰事件，敘述內戰爆發與護國立場。 |
| 38 | `roman_coronation_mission` | Roman Emperor Coronation | In order to crown your leader as the Roman Emperor the following conditions must be met:   - End the civil war by captur... | 羅馬皇帝加冕任務說明事件，列出結束內戰並正式加冕為羅馬皇帝的條件。 |
| 39 | `holy_roman_emperor` | Holy Roman Emperor | The requirements to obtain the Holy Roman Emperor title are the following:  KING OF THE ROMANS:  - Must be Catholic fact... | 神聖羅馬皇帝頭銜說明事件，列出成為羅馬人之王與加冕皇帝的各項條件。 |
| 40 | `ancillaries_in_greece` | Ancillaries in Greece | Greece has a host of minor ancillaries (obtained by spending one turn in a settlement) but also several major titles. Th... | 希臘地區隨從介紹事件，說明希臘各地駐留可獲得的次要隨從與主要頭銜。 |
| 41 | `byzantine_themes` | Byzantine Themes | The Doux of the themes titles (requires level 2 feudal estates):  - Doux of Hellas Theme - requires faction to control a... | 拜占庭軍區頭銜說明事件，列出各軍區總督（Doux）頭銜的領土與建築要求。 |
| 42 | `kaisar_of_rum_mission` | Kaysar-i Rûm | "the seat of the Roman Empire is Constantinople ... and he who is and remains Emperor of the Romans is also the Emperor ... | 羅姆凱撒（Kaysar-i Rûm）任務事件，說明鄂圖曼等勢力奪取君士坦丁堡稱帝的宣言。 |
| 43 | `ANTI_HUSSITE_CRUSADE_DECLARED` | Anti Hussite Crusade (1420) | The death of Wenceslaus has pushed Bohemia into further chaos. Amid disorder, the local Czechs have rallied together and... | 1420 年反胡斯派十字軍東征宣告事件，瓦茨拉夫逝世後波希米亞陷入動盪。 |
| 44 | `HUSSITE_RAID_OF_AUSTRIA` | Hussite Raid of Austria (1420) | My Lord, a hussite army has entered Austria intent on raiding and pillaging the lands. They have devastated those parts ... | 1420 年胡斯派劫掠奧地利事件，胡斯軍隊入侵並洗劫奧地利領土。 |
| 45 | `SECOND_ANTI_HUSSITE_CRUSADE` | Second Hussite Crusade (1421) | Despite the shocking victory of the Hussites over the Crusaders, internal troubles prevented them from fully capitalizin... | 1421 年第二次反胡斯派十字軍事件，胡斯派雖勝但因內部分歧未能擴大戰果。 |
| 46 | `BOHEMIAN_CIVIL_WAR` | Bohemian Civil War (1422) | After defeating two crusading armies, Bohemia is for a time free from foreign intervention. Despite Zizka's brilliant vi... | 1422 年波希米亞內戰事件，揚·傑式卡擊退外敵後波希米亞內部爆發衝突。 |
| 47 | `THIRD_ANTI_HUSSITE_CRUSADE` | Third Hussite Crusade (1423) | More news from Bohemia - the Pope has called for another Crusade against the Hussites! As the previous attempts, this on... | 1423 年第三次反胡斯派十字軍事件，教宗再度號召十字軍討伐胡斯派。 |
| 48 | `FOURTH_ANTI_HUSSITE_CRUSADE` | Fourth Hussite Crusade (1426) | The death of Jan Zizka lead the pope into believing that the Hussite armies could be easily defeated. As a result, the H... | 1426 年第四次反胡斯派十字軍事件，揚·傑式卡逝世後教宗再度發起進攻。 |
| 49 | `PROKOP_INVADES_AUSTRIA` | Prokop invades Austria (1427) | My Lord, a hussite army has entered Austria intent on raiding and pillaging the lands. They have devastated those parts ... | 1427 年普羅科普入侵奧地利事件，胡斯派軍隊再次南下劫掠奧地利。 |
| 50 | `BATTLE_OF_KRATZAU` | Battle of Kratzau (1428) | My lord, word from Bohemia. The Hussite army, undefeated in the field of battle, has suffered a reverse!  The Hussites h... | 1428 年克拉曹戰役事件，戰無不勝的胡斯派軍隊遭遇罕見挫折。 |
| 51 | `HUSSITES_INVADE_POSZONY` | Hussites invade Hungary (1430) | The Hussites grow emboldened with each passing day. In order to strike a blow at the heart of their enemy’s kingdom, the... | 1430 年胡斯派入侵匈牙利事件，胡斯派軍隊深入敵國心臟地帶波佐尼。 |
| 52 | `WARRIORS_OF_GOD` | Ye Who are Warriors of God! (1431) | After the defeat of the Hungarians, the Catholic princes began to give up all hope of subduing the Hussite movement by f... | 1431 年《上帝的戰士》事件，匈牙利戰敗後天主教諸侯逐漸放棄武力征服胡斯派。 |
| 53 | `HUSSITE_RAID_OF_AUSTRIA_AND_HUNGARY` | Hussite Raid (1431) | My Lord, a hussite army has entered Austria intent on raiding and pillaging the lands. Other hussite armies have also ap... | 1431 年胡斯派劫掠奧地利與匈牙利事件，多路胡斯派軍隊同步發動襲擊。 |
| 54 | `THE_BEAUTIFUL_RIDE_TO_THE_BALTIC_SEA` | The Beautiful Ride (1433) | In June 1433, Poland allied itself with the Hussites in order to prevent the Teutonic Order from sending secret support ... | 1433 年波羅的海遠征（「美麗的騎行」）事件，波蘭聯合胡斯派牽制條頓騎士團。 |
| 55 | `HUSSITE_RAID_OF_BAVARIA` | Hussite Raid (1433) | My Lord, as part of their 'beautiful rides' a hussite army has entered Bavaria intent on raiding and pillaging the lands... | 1433 年胡斯派劫掠巴伐利亞事件，胡斯派在遠征途中順道洗劫巴伐利亞。 |
| 56 | `BATTLE_OF_LIPANY` | Battle of Lipany (1434) | May 1434 saw the decisive battle of the Hussite Wars take place at Lipany. An army of moderate Hussite (or Calixtine) no... | 1434 年利帕尼戰役事件，溫和派胡斯貴族與天主教聯盟擊敗激進派的決定性戰役。 |
| 57 | `HUSSITE_MARAUDING_IN_UPPER_HUNGARY` | Hussites in Upper Hungary (1449) | Czech mercenaries of Jan Jiskra, who called themselves "the Brotherhood," are not obeying Jiskra's orders and have rebel... | 1449 年上匈牙利胡斯派劫掠事件，揚·伊斯克拉麾下捷克傭兵叛亂並四處掠奪。 |
| 58 | `shadow_serbia_emerge_generic` | Serbian Baronial Rebellion! | A new threat to the Serbian throne has risen from within. Some barons have formed a powerful League to oust the Sovereig... | 塞爾維亞貴族叛亂事件，部分男爵結成強大聯盟企圖推翻君主。 |
| 59 | `the_timurids_emerge` | The Timurids Invade! | From the depths of Transoxiana a new threat emerges. The great Amir Timur, Sword of Islam, Conqueror of the World marche... | 帖木兒帝國入侵事件，世界征服者帖木兒自河中地區率大軍來襲。 |
| 60 | `HE_CORRUPTION_LOSSA` | Corruption Loss | My Lord, our lands have grown wide and rich. We have taken over many lands and many people and have incorporated them in... | 腐敗損失事件，提示領土過度擴張導致行政效率下降與腐敗加劇。 |
| 61 | `Holy_Roman_Emperor_coronation` | Holy Roman Coronation | This day shall be written down with golden letters in the book of History, and this event will be remembered by all nati... | 神聖羅馬皇帝加冕典禮事件，宣告帝國最高冠冕正式加冕。 |
| 62 | `Romanian_Prince_coronation` | Prince of the all Vlachs and Vlach lands | This day shall be written down with golden letters in the book of History, and this event will be remembered by all nati... | 全瓦拉幾亞與弗拉赫諸地親王加冕事件。 |
| 63 | `Hungarian_King_coronation` | Hungarian Coronation | This day shall be written down with golden letters in the book of History, and this event will be remembered by all nati... | 匈牙利國王加冕典禮事件。 |
| 64 | `Bosnian_King_coronation` | Bosnian King Coronation | My lord it is a momentous occassion! A huge assembly has been convoked at Mile ( where Bosnian kings were traditionaly c... | 波士尼亞國王加冕典禮事件，於傳統加冕地米萊召開盛大集會。 |
| 65 | `Milanese_Duke_coronation` | Milanese Coronation | This day shall be written down with golden letters in the book of History, and this event will be remembered by all nati... | 米蘭公爵加冕典禮事件。 |
| 66 | `Austrian_Archduke_coronation` | Austrian Coronation | This day shall be written down with golden letters in the book of History, and this event will be remembered by all nati... | 奧地利大公加冕典禮事件。 |
| 67 | `Trinacria_King_coronation` | Sicilian Coronation | This day shall be written down with golden letters in the book of History, and this event will be remembered by all nati... | 特里納克里亞（西西里）國王加冕典禮事件。 |
| 68 | `Neapolitan_King_coronation` | Neapolitan Coronation | This day shall be written down with golden letters in the book of History, and this event will be remembered by all nati... | 那不勒斯國王加冕典禮事件。 |
| 69 | `Sicilian_King_coronation` | Sicilian Coronation | This day shall be written down with golden letters in the book of History, and this event will be remembered by all nati... | 西西里國王加冕典禮事件。 |
| 70 | `Wallachian_Voivode_coronation` | Wallachian Coronation | This day shall be written down with golden letters in the book of History, and this event will be remembered by all nati... | 瓦拉幾亞督軍加冕典禮事件。 |
| 71 | `Moldavian_Voivode_coronation` | Moldavian Coronation | This day shall be written down with golden letters in the book of History, and this event will be remembered by all nati... | 摩爾多瓦督軍加冕典禮事件。 |
| 72 | `Croatian_King_coronation` | Coronation of Croatia and Dalmatia | This day shall be written down with golden letters in the book of History, and this event will be remembered by all nati... | 克羅埃西亞與達爾馬提亞國王加冕典禮事件。 |
| 73 | `Bulgarian_Tsar_coronation` | Bulgarian Coronation | This day shall be written down with golden letters in the book of History, and this event will be remembered by all nati... | 保加利亞沙皇加冕典禮事件。 |
| 74 | `Bulgarian_King_coronation` | Bulgarian Coronation | This day shall be written down with golden letters in the book of History, and this event will be remembered by all nati... | 保加利亞國王加冕典禮事件。 |
| 75 | `Serbian_Tsar_coronation` | Serbian Coronation | My lord it is a momentous occassion! A huge assembly has been convoked at Skopje (the former great capital of the Bulgar... | 塞爾維亞沙皇加冕典禮事件，於史高比耶召開盛大集會舉行加冕。 |
| 76 | `BYZANTIUM_PATRIARCH` | A new Ecumenical Patriarch! | With the death of the last Ecumenical Patriarch, Greek Orthodox Christianity remained for some time without a Vicar of C... | 拜占庭新任普世牧首誕生事件。 |
| 77 | `BULGARIA_PATRIARCH` | A new Ecumenical Patriarch! | With the death of the last Ecumenical Patriarch, Bulgarian Orthodox Christianity remained for some time without a Vicar ... | 保加利亞正教會新任牧首誕生事件。 |
| 78 | `SERBIA_PATRIARCH` | A new Ecumenical Patriarch! | At the city of Skopje, a new spiritual leader of Serbian Orthodox Christianity has been elected. He will pray and speak ... | 塞爾維亞正教會新任牧首誕生事件，於史高比耶選出精神領袖。 |
| 79 | `HE_KING_ASSASSINATION` | A Conspiracy Rises! | My lord! A group of noble conspirators have asked for your help to murder the King! They say it is the best for our King... | 國王刺殺陰謀事件，貴族密謀者請求協助刺殺國王（腳本觸發對應說明）。 |
| 80 | `HE_KING_ASSASSINATED_ACCEPTED` | Andre Anjou Murdered! | Andre, the future King of Naples and Duke of Calabria has been murdered by treacherous rebels! Still, Kingdom of Hungary... | 安德烈·安茹遭刺殺（接受陰謀路線）事件，引發匈牙利王國的憤怒與動盪。 |
| 81 | `HE_KING_ASSASSINATED_DECLINED` | The Conspirators! | A conspiracy to kill the King has been discovered and now we must deal with them by the sword! | 刺殺陰謀遭拒絕事件，揭發企圖弒君的陰謀者並以武力討伐。 |
| 82 | `ANDRE_ANJOU_ASSASSINATED` | Andre Anjou Murdered! | Andrew was the second of three surviving sons of King Charles I of Hungary and brother of King Lajos. He was betrothed i... | 安德烈·安茹遭刺殺歷史事件，交代匈牙利王子與喬安娜聯姻遇刺的經過。 |
| 83 | `AQUILA_REBELLION` | Aquila Rebellion (1346) | My Lord, the death of Andre Anjou has revealed a host of traitors in our Kingdom. The city of Aquilla has risen in revol... | 1346 年阿奎拉叛亂事件，安德烈遇刺後王國內部叛徒趁機揭竿而起。 |
| 84 | `HUNGARIAN_INVASION_IMMINENT` | Hungary prepares to invade (1347) | In May 1346 Andrew's brother, King Louis of Hungary, sent envoys to Pope Clement to ask for the deposition of Queen Joan... | 1347 年匈牙利準備入侵那不勒斯事件，拉約什一世要求教宗廢黜喬安娜女王。 |
| 85 | `NAPLES_REVENGE` | Naples Revenge | My Lord, the unthinkable has happened. The king's brother and future king of Naples, Andras Anjou, has been assassinated... | 那不勒斯復仇事件，匈牙利國王得知弟弟安德拉斯遇刺後誓言復仇。 |
| 86 | `hungary_reemerge` | Hungary Reemerges! | From the ashes of their homelands, the people of Buda have risen against their despotic foreign rulers! In a swift strik... | 匈牙利復國崛起事件，布達民眾起義推翻外族統治。 |
| 87 | `croatia_reemerge` | Croatia Reemerges! | From the ashes of their homelands, the people of Knin have risen against their despotic foreign rulers! In a swift strik... | 克羅埃西亞復國崛起事件，克寧民眾起義推翻外族統治。 |
| 88 | `bosnia_reemerge` | Bosnia Reemerges! | From the ashes of their homelands, the people of Bosnia have risen against their despotic foreign rulers! In a swift str... | 波士尼亞復國崛起事件，波士尼亞民眾起義推翻外族統治。 |
| 89 | `ragusa_reemerge` | Ragusa Reemerges! | From the ashes of their homelands, the people of Dubrovnik have risen against their despotic foreign rulers! In a swift ... | 拉古薩復國崛起事件，杜布羅夫尼克民眾起義推翻外族統治。 |
| 90 | `serbia_reemerge` | Serbia Reemerges! | From the ashes of their homelands, the people of Skopje have risen against their despotic foreign rulers! In a swift str... | 塞爾維亞復國崛起事件，史高比耶民眾起義推翻外族統治。 |
| 91 | `albania_reemerge` | Albania Reemerges! | From the ashes of their homelands, the people of Albania have risen against their despotic foreign rulers! In a swift st... | 阿爾巴尼亞復國崛起事件，阿爾巴尼亞民眾起義推翻外族統治。 |
| 92 | `bulgaria_reemerge` | Bulgaria Reemerges! | From the ashes of their homelands, the people of Tarnovo have risen against their despotic foreign rulers! In a swift st... | 保加利亞復國崛起事件，特爾諾沃民眾起義推翻外族統治。 |
| 93 | `wallachia_reemerge` | Wallachia Reemerges! | From the ashes of their homelands, the people of Arges have risen against their despotic foreign rulers! In a swift stri... | 瓦拉幾亞復國崛起事件，阿爾傑什民眾起義推翻外族統治。 |
| 94 | `moldova_reemerge` | Moldova Reemerges! | From the ashes of their homelands, the people of Suceava have risen against their despotic foreign rulers! In a swift st... | 摩爾多瓦復國崛起事件，蘇恰瓦民眾起義推翻外族統治。 |
| 95 | `tatars_reemerge` | Tatars Reemerges! | From the ashes of their homelands, the people of Qirim have risen against their despotic foreign rulers! In a swift stri... | 金帳汗國（韃靼）復國崛起事件，克里米亞民眾起義推翻外族統治。 |
| 96 | `byzantium_reemerge` | Byzantium Reemerges! | From the ashes of their homelands, the people of Constantinople have risen against their despotic foreign rulers! In a s... | 拜占庭復國崛起事件，君士坦丁堡民眾起義推翻外族統治。 |
| 97 | `achaia_reemerge` | Athens Reemerges! | From the ashes of their homelands, the people of Athens have risen against their despotic foreign rulers! In a swift str... | 雅典（亞該亞）復國崛起事件，雅典民眾起義推翻外族統治。 |
| 98 | `rhodes_reemerge` | Hospitaller Reemerges! | From the ashes of their homelands, the people of Rhodes have risen against their despotic foreign rulers! In a swift str... | 羅德島醫院騎士團復國崛起事件，羅德島民眾起義推翻外族統治。 |
| 99 | `ottoman_reemerge` | Ottoman Reemerges! | From the ashes of their homelands, the people of Bursa have risen against their despotic foreign rulers! In a swift stri... | 鄂圖曼復國崛起事件，布爾薩民眾起義推翻外族統治。 |
| 100 | `aydin_reemerge` | Aydin Reemerges! | From the ashes of their homelands, the people of Guzelhisar have risen against their despotic foreign rulers! In a swift... | 艾登復國崛起事件，居澤爾希薩爾民眾起義推翻外族統治。 |
| 101 | `karaman_reemerge` | Karaman Reemerges! | From the ashes of their homelands, the people of Konya have risen against their despotic foreign rulers! In a swift stri... | 卡拉曼復國崛起事件，科尼亞民眾起義推翻外族統治。 |
| 102 | `venice_reemerge` | Venice Reemerges! | From the ashes of their homelands, the people of Venezia have risen against their despotic foreign rulers! In a swift st... | 威尼斯復國崛起事件，威尼斯民眾起義推翻外族統治。 |
| 103 | `milan_reemerge` | Milan Reemerges! | From the ashes of their homelands, the people of Milan have risen against their despotic foreign rulers! In a swift stri... | 米蘭復國崛起事件，米蘭民眾起義推翻外族統治。 |
| 104 | `genoa_reemerge` | Genoa Reemerges! | From the ashes of their homelands, the people of Genova have risen against their despotic foreign rulers! In a swift str... | 熱那亞復國崛起事件，熱那亞民眾起義推翻外族統治。 |
| 105 | `florence_reemerge` | Florence Reemerges! | From the ashes of their homelands, the people of Florence have risen against their despotic foreign rulers! In a swift s... | 佛羅倫斯復國崛起事件，佛羅倫斯民眾起義推翻外族統治。 |
| 106 | `naples_reemerge` | Sicily Reemerges! | From the ashes of their homelands, the people of Napoli have risen against their despotic foreign rulers! In a swift str... | 那不勒斯（西西里）復國崛起事件，那不勒斯民眾起義推翻外族統治。 |
| 107 | `trinacria_reemerge` | Trinacria Reemerges! | From the ashes of their homelands, the people of Palermo have risen against their despotic foreign rulers! In a swift st... | 特里納克里亞復國崛起事件，巴勒莫民眾起義推翻外族統治。 |
| 108 | `bohemia_reemerge` | Bohemia Reemerges! | From the ashes of their homelands, the people of Bohemia have risen against their despotic foreign rulers! In a swift st... | 波希米亞復國崛起事件，波希米亞民眾起義推翻外族統治。 |
| 109 | `austria_reemerge` | Austria Reemerges! | From the ashes of their homelands, the people of Wien have risen against their despotic foreign rulers! In a swift strik... | 奧地利復國崛起事件，維也納民眾起義推翻外族統治。 |
| 110 | `bavaria_reemerge` | Bavaria Reemerges! | From the ashes of their homelands, the people of Munich have risen against their despotic foreign rulers! In a swift str... | 巴伐利亞復國崛起事件，慕尼黑民眾起義推翻外族統治。 |
| 111 | `switzerland_reemerge` | Switzerland Reemerges! | From the ashes of their homelands, the people of Switzerland have risen against their despotic foreign rulers! In a swif... | 瑞士復國崛起事件，瑞士民眾起義推翻外族統治。 |
| 112 | `papal_states_reemerge` | Papal States Re-Emerge! | From the ashes of their homelands, the people of the Roman Church have risen against their despotic foreign rulers! In a... | 教宗國復國崛起事件，羅馬教廷領地民眾起義推翻外族統治。 |
| 113 | `janos_hunyadi_rising` | Janos Hunyadi Rising | Janos Hunyadi, a promising young knight of Vlach origins has risen in the ranks of the Hungarian king's retinue.  Hailin... | 歷史名將亞諾什·匈雅提登場事件，弗拉赫出身的年輕騎士在匈牙利宮廷崛起。 |
| 114 | `matyas_hunyadi_rising` | Matthias Corvinus Rising | Historically Matthias Corvinus (Hungarian: Hunyadi Mátyás, 23 February 1443 – 6 April 1490), was King of Hungary and Cro... | 匈牙利國王馬加什·科爾維努斯登場事件，介紹這位文治武功兼備的君主。 |
| 115 | `pipo_ozorai_rising` | Pipo Ozorai Rising | A young Italian adventurer by the name of Filippo Buondelmonti degli Scolari, known as Pipo Spano or Pipo Ozorai, has ri... | 義大利冒險家皮波·奧佐拉伊（斯帕諾）登場事件，效命於匈牙利王室。 |
| 116 | `pal_kiniszi_rising` | Pal Kniszi Rising | A local warlord known as Pavel the Knyaz or Pal Kiniszi has risen to command a Hungarian army.  According to tales, the ... | 匈牙利名將帕爾·基尼日登場事件，率領匈牙利軍隊作戰。 |
| 117 | `stiborici_stibor_rising` | Stiborici Stibor Rising | Stibor of Stiboricz of Ostoja (Hungarian: Stiborici Stibor, c. 1348 – February 1414), a promising young Polish aristocra... | 波蘭裔匈牙利大貴族斯蒂博里奇·斯蒂博爾登場事件。 |
| 118 | `sigismund_von_luxemburg_rising` | Sigismund of Luxembourg Rising | Sigismund, future heir, king and emperor has risen!  Born in Nuremberg, Sigismund was the son of the Holy Roman Emperor,... | 盧森堡的西吉斯蒙德登場事件，未來將成為匈牙利國王與神聖羅馬皇帝。 |
| 119 | `simon_szecsenyi_rising` | Simon Szecsenyi Rising | Simon Szécsényi (Hungarian: Szécsényi Simon; died c. 29 January 1412), was a Hungarian powerful baron and military leade... | 匈牙利權貴暨軍事領袖西蒙·塞切尼登場事件。 |
| 120 | `WENCESLAUS_RISING` | Wenceslaus IV Rising | Wenceslaus IV (also Wenceslas; Czech: Václav; German: Wenzel, nicknamed "the Idle"; 26 February 1361 – 16 August 1419) w... | 波希米亞國王瓦茨拉夫四世登場事件。 |
| 121 | `JOBST_OF_MORAVIA_RISING` | Jobst of Moravia Rising | Jobst of Moravia (Czech: Jošt Moravský or Jošt Lucemburský;  c. 1354 – 18 January 1411), a member of the House of Luxemb... | 摩拉維亞的約布斯特登場事件，盧森堡王朝重要成員。 |
| 122 | `JINDRICH_Z_ROZMBERKA_RISING` | Henry III of Rosenberg Rising | Henry III of Rosenberg (died 28 July 1412) was a Bohemian nobleman who served as Highest Burgrave of the Kingdom of Bohe... | 波希米亞最高城主羅日姆貝克的亨利三世登場事件。 |
| 123 | `MANOUEL_PALAIOLOGOS_RISING` | Manuel II Palaiologos Rising | Manuel II Palaiologos (Manouēl II Palaiologos; 27 June 1350 – 21 July 1425) was Byzantine Emperor from 1391 to 1425. Sho... | 拜占庭皇帝曼努埃爾二世·帕萊奧略格登場事件。 |
| 124 | `IOANNES_PALAIOLOGOS_RISING` | John VIII Palaiologos Rising | John VIII Palaiologos (Iōannēs Palaiologos; 18 December 1392 – 31 October 1448) was the penultimate Byzantine emperor, r... | 拜占庭皇帝約翰八世·帕萊奧略格登場事件。 |
| 125 | `LAST_EMPEROR_RISING` | The Last Emperor Rising | Constantine XI Dragases Palaiologos (Kōnstantinos Dragasēs Palaiologos; 8 February 1405 – 29 May 1453) was the last Byza... | 拜占庭末代皇帝君士坦丁十一世·德拉加塞斯登場事件。 |
| 126 | `IVAN_SHISHMAN_RISING` | Ivan Shishman Rising | Historically Ivan Shishman ruled as emperor (tsar) of Bulgaria in Tarnovo from 1371 to 3 June 1395. The authority of Iva... | 保加利亞特爾諾沃沙皇伊凡·希什曼登場事件。 |
| 127 | `KONSTANTIN_ASEN_RISING` | Konstantin Asen Rising | My Lord, Konstantin II Asen a son of one of the Bulgarian tsars, Ivan Stratsimir has now come of age.  Historically, Kon... | 保加利亞王子康斯坦丁二世·阿森成年登場事件。 |
| 128 | `FRUZHIN_SHISHMAN_RISING` | Fruzhin Shishman Rising | My Lord, Fruzhin a son of one of the Bulgarian tsars, Ivan Shishman of the Tarnovo Tsardom has now come of age.  Histori... | 保加利亞王子弗魯任·希什曼成年登場事件。 |
| 129 | `stefan_lazarevic_rising` | Stefan Lazarević Rising | A new hero has risen!  Stefan Lazarević, "the chosen messenger of the new age", destined to become one of the finest kni... | 塞爾維亞名君斯特凡·拉扎雷維奇登場事件。 |
| 130 | `KONSTANTIN_DEJANOVIC_RISING` | Konstantin Dragaš Rising | Konstantin Dragaš was a Serbian magnate that ruled a large province in eastern Macedonia under Ottoman suzerainty, durin... | 東馬其頓塞爾維亞權貴康斯坦丁·德拉加什登場事件。 |
| 131 | `IVAN_OD_PALIZNE_RISING` | John of Palisna Rising | John of Palisna (Croatian: Ivan od Paližne, Latin: Joannes de Palisna) was a Croatian knight and warrior, Hospitaller pr... | 克羅埃西亞騎士暨醫院騎士團大修道院長帕利茲納的約翰登場事件。 |
| 132 | `IVANIS_NELIPIC_RISING` | Ivanis Nelipic Rising | Ivaniš Nelipić or Ivan III Nelipić was a Croatian nobleman who was prince of Cetina and Omiš. He was also titular Ban of... | 克羅埃西亞貴族伊瓦尼什·內利皮奇登場事件。 |
| 133 | `IVAN_HORVAT_RISING` | John Horvat Rising | John Horvat (Croatian: Ivan Horvat; Hungarian: Horváti János) was a Croatian nobleman in the Kingdom of Hungary-Croatia ... | 克羅埃西亞貴族約翰·霍瓦特登場事件。 |
| 134 | `MIRKO_DERENCIN_RISING` | Emerik Derencin Rising | Emerik Derenčin (Hungarian: Imre Derencsényi, Croatian: Mirko Derenčin) was a Hungarian-Croatian nobleman remembered as ... | 匈牙利-克羅埃西亞貴族埃默里克·德倫欽登場事件。 |
| 135 | `PETAR_BERISLAVIC_RISING` | Petar Berislavic Rising | Petar Berislavić (or Péter Beriszló in Hungarian) (Trogir, 1475 – 20 May 1520), a member of the Berislavići Trogirski no... | 克羅埃西亞貴族佩塔爾·貝里斯拉維奇登場事件。 |
| 136 | `PETAR_KRUZIC_RISING` | Petar Kruzic Rising | Petar Kružić (died 1537) was a Croatian knez, captain, soldier and defender of Klis, and the captain of Senj.  In the ea... | 克里斯堡守護者佩塔爾·克魯日奇登場事件。 |
| 137 | `hrvoje_vukcic_rising` | Hrvoje Vukcic Rising | The son of a great Bosnian noble is now available to command Bosnian armies in Jajce!  Hrvoje Vukcic Hrvatinic is the el... | 波士尼亞大貴族赫爾沃耶·武克契奇於亞伊采成年登場事件。 |
| 138 | `SANDALJ_KOSACA_RISING` | Sandalj Hranic Kosaca Rising | A scion of the House of Kosaca, son of Hrana Kosaca, known as Sandalj Hranic Kosaca has come of age!  Historically, Sand... | 波士尼亞科薩查家族桑達利·赫拉尼奇成年登場事件。 |
| 139 | `STEPAN_KOSACA_RISING` | Stjepan Vukcic Kosaca Rising | Stjepan was the son of Vukac Hranic Kosaca and his wife Katarina who was a daughter of Hrvoje Vukcic Hrvatinic, as well ... | 波士尼亞貴族斯特耶潘·武克契奇·科薩查登場事件。 |
| 140 | `Gjergj_Arianiti_rising` | Gjergj Arianiti Rising | A new hero has risen!  Gjergj Arianiti, a formidable Albanian lord is now available to command the Albanian armies and i... | 阿爾巴尼亞名將傑爾吉·阿里亞尼蒂登場事件。 |
| 141 | `gjergj_kastrioti_rising` | Gjergj Kastrioti Rising | A great Albanian uprising has started! A young Albanian noble has managed the unthinkable, he has united all the warring... | 阿爾巴尼亞民族英雄傑爾吉·卡斯特里奧蒂（斯坎德培）領導大起義登場事件。 |
| 142 | `TEODOR_MUZAKA_III_RISING` | Teodor III Muzaka Rising | My lord, a scion of the Muzaka noble family has come of age and is ready to be commanded.  Historically, Theodhor Koronë... | 阿爾巴尼亞穆扎卡家族特奧多爾三世成年登場事件。 |
| 143 | `MOISI_GOLEMI_RISING` | Moisi Golemi Rising | My lord the noble Moisi Golemi or Moisi of Dibra, is available to be commanded in our capital.  Historically, he was a s... | 阿爾巴尼亞名將莫伊西·戈萊米登場事件。 |
| 144 | `VRANA_KONTI_RISING` | Vrana Konti Rising | My lord the noble Vrana Konti is available to be commanded in our capital.  Historically, he was the most loyal and trus... | 阿爾巴尼亞忠臣弗拉納·孔蒂登場事件。 |
| 145 | `LEKE_III_DUKAGJINI_RISING` | Leke III Dukagjini Rising | My lord a scion of the Dukagjini noble family has come of age and has joined our armies.  Leke III Dukagjini is the son ... | 阿爾巴尼亞杜卡吉尼家族萊克三世成年登場事件。 |
| 146 | `HAMZA_KASTRIOTI_RISING` | Hamza Kastrioti Rising | My lord a scion of the Kastrioti noble family has come of age and has joined our armies.  Hamza is the nephew of George ... | 阿爾巴尼亞卡斯特里奧蒂家族哈姆扎成年登場事件。 |
| 147 | `KOJA_ZAHARIA_RISING` | Koja Zaharia Rising | My lord, a scion of the Zaharia noble family has now come of age.  Historically, Koja Zaharia was the castellan of Sati ... | 阿爾巴尼亞扎哈里亞家族科亞成年登場事件。 |
| 148 | `TANUSH_TOPIA_RISING` | Tanush Topia Rising | My lord, a scion of the Topia noble family has now come of age.  Historically, Tanush Topia was an Albanian nobleman and... | 阿爾巴尼亞托皮亞家族塔努什成年登場事件。 |
| 149 | `bayezid_rising` | The Thunderbolt Rising | A young new heir for the Ottoman throne has risen! His name is Bayezid and they say that the night when he was born a th... | 鄂圖曼「雷霆」巴耶濟德一世登場事件。 |
| 150 | `MEHMED_I_RISING` | The Restorer Rising | A young new heir for the Ottoman throne has risen!  Mehmed I (1386 – 26 May 1421), also known as Mehmed Çelebi ("the nob... | 鄂圖曼「復興者」穆罕默德一世登場事件。 |
| 151 | `MURAD_II_RISING` | Murad II Rising | Murad II (16 June 1404 – 3 February 1451) was the sultan of the Ottoman Empire from 1421 to 1444 and again from 1446 to ... | 鄂圖曼蘇丹穆拉德二世登場事件。 |
| 152 | `mehmed_rising` | The Conqueror Rising | A young new heir for the Ottoman throne has risen! His name is Mehmed and he is destined for greatness!  When Mehmed was... | 鄂圖曼「征服者」穆罕默德二世登場事件。 |
| 153 | `IBRAHIM_CANDARLI_RISING` | Ibrahim Chandarli Rising | Ibrahim Pasha, of the powerful Çandarlı family, has risen in the administrative ranks and has entered the service of the... | 鄂圖曼昌達爾勒家族易卜拉欣帕夏入仕登場事件。 |
| 154 | `HALIL_CANDARLI_RISING` | Halil Chandarli Rising | Halil Pasha, of the powerful Çandarlı family, has risen in the administrative ranks and has entered the service of the O... | 鄂圖曼昌達爾勒家族哈利勒帕夏入仕登場事件。 |
| 155 | `HACI_GIRAY_RISING` | Haci Giray Rising | My Lord, Haci I Giray a scion of the House of Giray has now become of age. Historically, he was the founder of the Crime... | 克里米亞汗國建立者哈吉·格萊一世成年登場事件。 |
| 156 | `mircea_rising` | Mircea I Rising | A new heir for the Wallachian throne has risen!  Mircea, the most energetic son of the Wallachian Voivode has come of ag... | 瓦拉幾亞名君米爾恰一世（老米爾恰）登場事件。 |
| 157 | `VLASCAN_FLORESCU_RISING` | Vlascan Florescu Rising | A scion of the Florescu family has now come of age.  Vlascan, the son of Florea (or Florev) is the first well known and ... | 瓦拉幾亞弗洛雷斯庫家族弗拉什坎成年登場事件。 |
| 158 | `VINTILA_FLORESCU_RISING` | Vintila Florescu Rising | A scion of the Florescu family has now come of age.  Historically, Vintila was a well known great boyar who was part of ... | 瓦拉幾亞大波雅爾弗洛雷斯庫家族溫蒂拉成年登場事件。 |
| 159 | `NEAGOE_CRAIOVESCU_RISING` | - | - | 瓦拉幾亞克拉約韋斯庫家族內亞戈耶登場事件（原文標題與內文缺漏）。 |
| 160 | `PARVU_CRAIOVESCU_RISING` | Parvu Craiovescu Rising | A scion of the Craiovescu family has now come of age.  Parvu Craiovescu is the son of Neagoe Strehainaul and later becam... | 瓦拉幾亞克拉約韋斯庫家族帕爾武成年登場事件。 |
| 161 | `BARBU_CRAIOVESCU_RISING` | Barbu Craiovescu Rising | A scion of the Craiovescu family has now come of age. Barbu Craiovescu is the son of Neagoe Strehaianul.  Barbu Craioves... | 瓦拉幾亞克拉約韋斯庫家族巴爾布成年登場事件。 |
| 162 | `NEAGOE_BASARAB_RISING` | Neagoe Craiovescu Rising | A scion of the Craiovescu family has now come of age.  Neagoe Craiovescu is the son of Parvu Craiovescu and later adopte... | 瓦拉幾亞克拉約韋斯庫家族內亞戈耶（後稱內亞戈耶·巴薩拉布）成年登場事件。 |
| 163 | `GIAICU_BALACEANU_RISING` | Giaicu Balaceanu Rising | A scion of the Balaceanu family has now come of age. | 瓦拉幾亞巴拉恰努家族賈伊庫成年登場事件。 |
| 164 | `DAN_BASARAB_RISING` | Dan II of Wallachia Rising | My Lord, a scion of the House of Basarab has now come of age and is at your command. Dan II is the son of Dan I of Walla... | 瓦拉幾亞巴薩拉布家族丹二世成年登場事件。 |
| 165 | `vlad_dracul_rising` | The Dragon Rising | A new heir for the Wallachian throne has risen!  Vlad II, also known as Vlad Dracul or Vlad the Dragon, was Voivode of W... | 瓦拉幾亞「龍」弗拉德二世（德拉庫爾）登場事件。 |
| 166 | `vlad_draculea_rising` | The Impaler Rising | A new heir for the Wallachian throne has risen!  Vlad Draculea, meaning Vlad son of the Dragon, has been named heir to t... | 瓦拉幾亞「穿刺公」弗拉德三世（德拉庫拉）登場事件。 |
| 167 | `LAIOTA_BASARAB_RISING` | Laiota Basarab Rising | My lord, a scion of the House of Basarab has come of age. Laiota Basarab is the son of Danciu and grandson of Dan II. As... | 瓦拉幾亞巴薩拉布家族萊奧塔成年登場事件。 |
| 168 | `ALEXANDER_THE_GOOD_RISING` | Alexander the Good Rising | Alexander the Good (Alexandru cel Bun), son of Roman I Musat, was Voivode of Moldova, reigning between 1400 and 1432. He... | 摩爾多瓦督軍「好人」亞歷山大登場事件。 |
| 169 | `stefan_rising` | Stefan the Great Rising | Stephen III of Moldavia, known as Stephen the Great, was voivode of Moldavia from 1457 to 1504. He was the son of and co... | 摩爾多瓦名君「大帝」斯特凡三世登場事件。 |
| 170 | `BARTOLOMEO_COLLEONI_RISING` | Bartolomeo Colleoni Rising | The famed condottiero Bartolomeo Colleoni has entered the direct service of the Venetian Republic.  Historically, Colleo... | 威尼斯僱傭名將巴托洛梅奧·科萊奧尼正式效命共和國登場事件。 |
| 171 | `CRISTOFORO_MORO_RISING` | Cristoforo Moro Rising | A scion of the Moro noble family has come of age and has entered the administrative and military service of the Venetian... | 威尼斯莫羅家族克里斯托福羅成年效命登場事件。 |
| 172 | `FRANCESCO_FOSCARI_RISING` | Francesco Foscari Rising | A scion of the Foscari noble family has come of age and has entered the administrative and military service of the Venet... | 威尼斯福斯卡里家族弗朗切斯科成年效命登場事件。 |
| 173 | `PASQUALE_MALIPIERO_RISING` | Pasquale Malipiero Rising | A scion of the Malipiero noble family has come of age and has entered the administrative and military service of the Ven... | 威尼斯馬利皮耶羅家族帕斯誇萊成年效命登場事件。 |
| 174 | `TOMASSO_MOCENIGO_RISING` | Tommaso Mocenigo Rising | A scion of the Mocenigo noble family has come of age and has entered the administrative and military service of the Vene... | 威尼斯莫切尼戈家族托馬索成年效命登場事件。 |
| 175 | `MARCO_MOCENIGO_RISING` | Marco Mocenigo Rising | A scion of the Mocenigo noble family has come of age and has entered the administrative and military service of the Vene... | 威尼斯莫切尼戈家族馬爾科成年效命登場事件。 |
| 176 | `LEONARDO_MOCENIGO_RISING` | Leonardo Mocenigo Rising | A scion of the Mocenigo noble family has come of age and has entered the administrative and military service of the Vene... | 威尼斯莫切尼戈家族萊昂納多成年效命登場事件。 |
| 177 | `ANDREA_MOCENIGO_RISING` | Andrea Mocenigo Rising | A scion of the Mocenigo noble family has come of age and has entered the administrative and military service of the Vene... | 威尼斯莫切尼戈家族安德烈亞成年效命登場事件。 |
| 178 | `PIETRO_MOCENIGO_RISING` | Pietro Mocenigo Rising | A scion of the Mocenigo noble family has come of age and has entered the administrative and military service of the Vene... | 威尼斯莫切尼戈家族彼得羅成年效命登場事件。 |
| 179 | `GIOVANNI_MOCENIGO_RISING` | Giovanni Mocenigo Rising | A scion of the Mocenigo noble family has come of age and has entered the administrative and military service of the Vene... | 威尼斯莫切尼戈家族喬瓦尼成年效命登場事件。 |
| 180 | `FRANCESCO_MOCENIGO_RISING` | Francesco Mocenigo Rising | A scion of the Mocenigo noble family has come of age and has entered the administrative and military service of the Vene... | 威尼斯莫切尼戈家族弗朗切斯科成年效命登場事件。 |
| 181 | `ANDREA_MOCENIGO2_RISING` | Andrea Mocenigo Rising | A scion of the Mocenigo noble family has come of age and has entered the administrative and military service of the Vene... | 威尼斯莫切尼戈家族第二位安德烈亞成年效命登場事件。 |
| 182 | `ALVISE_MOCENIGO_RISING` | Alvise Mocenigo Rising | A scion of the Mocenigo noble family has come of age and has entered the administrative and military service of the Vene... | 威尼斯莫切尼戈家族阿爾維塞成年效命登場事件。 |
| 183 | `LEONARDO_DANDOLO_RISING` | Leonardo Dandolo Rising | A scion of the Dandolo noble family has come of age and has entered the administrative and military service of the Venet... | 威尼斯丹多洛家族萊昂納多成年效命登場事件。 |
| 184 | `ANTONIO_DANDOLO_RISING` | Antonio Dandolo Rising | A scion of the Dandolo noble family has come of age and has entered the administrative and military service of the Venet... | 威尼斯丹多洛家族安東尼奧成年效命登場事件。 |
| 185 | `FANTINO_DANDOLO_RISING` | Fantino Dandolo Rising | A scion of the Dandolo noble family has come of age and has entered the administrative and military service of the Venet... | 威尼斯丹多洛家族凡蒂諾成年效命登場事件。 |
| 186 | `GERARDO_DANDOLO_RISING` | Gerardo Dandolo Rising | A scion of the Dandolo noble family has come of age and has entered the administrative and military service of the Venet... | 威尼斯丹多洛家族傑拉爾多成年效命登場事件。 |
| 187 | `ANDREA_DANDOLO_RISING` | Andrea Dandolo Rising | A scion of the Dandolo noble family has come of age and has entered the administrative and military service of the Venet... | 威尼斯丹多洛家族安德烈亞成年效命登場事件。 |
| 188 | `ANTONIO_DANDOLO2_RISING` | Antonio Dandolo Rising | A scion of the Dandolo noble family has come of age and has entered the administrative and military service of the Venet... | 威尼斯丹多洛家族第二位安東尼奧成年效命登場事件。 |
| 189 | `MARCO_DANDOLO_RISING` | Marco Dandolo Rising | A scion of the Dandolo noble family has come of age and has entered the administrative and military service of the Venet... | 威尼斯丹多洛家族馬爾科成年效命登場事件。 |
| 190 | `PIETRO_VENIER_RISING` | Pietro Venier Rising | A scion of the Venier noble family has come of age and has entered the administrative and military service of the Veneti... | 威尼斯韋尼爾家族彼得羅成年效命登場事件。 |
| 191 | `ALVISE_VENIER_RISING` | Alvise Venier Rising | A scion of the Venier noble family has come of age and has entered the administrative and military service of the Veneti... | 威尼斯韋尼爾家族阿爾維塞成年效命登場事件。 |
| 192 | `FRANCESCO_VENIER_RISING` | Francesco Venier Rising | A scion of the Venier noble family has come of age and has entered the administrative and military service of the Veneti... | 威尼斯韋尼爾家族弗朗切斯科成年效命登場事件。 |
| 193 | `BIAGIO_VENIER_RISING` | Biagio Venier Rising | A scion of the Venier noble family has come of age and has entered the administrative and military service of the Veneti... | 威尼斯韋尼爾家族比亞焦成年效命登場事件。 |
| 194 | `MOISE_VENIER_RISING` | Moise Venier Rising | A scion of the Venier noble family has come of age and has entered the administrative and military service of the Veneti... | 威尼斯韋尼爾家族莫伊塞成年效命登場事件。 |
| 195 | `ZUAN_VENIER_RISING` | Zuan Venier Rising | A scion of the Venier noble family has come of age and has entered the administrative and military service of the Veneti... | 威尼斯韋尼爾家族祖安成年效命登場事件。 |
| 196 | `GIOVANNI_VENIER_RISING` | Giovanni Venier Rising | A scion of the Venier noble family has come of age and has entered the administrative and military service of the Veneti... | 威尼斯韋尼爾家族喬瓦尼成年效命登場事件。 |
| 197 | `FRANCESCO_VENIER_RISING2` | Francesco Venier Rising | A scion of the Venier noble family has come of age and has entered the administrative and military service of the Veneti... | 威尼斯韋尼爾家族第二位弗朗切斯科成年效命登場事件。 |
| 198 | `ANTONIO_MOROSINI_RISING` | Antonio Morosini Rising | A scion of the Morosini noble family has come of age and has entered the administrative and military service of the Vene... | 威尼斯莫羅西尼家族安東尼奧成年效命登場事件。 |
| 199 | `DOMENICO_MOROSINI_RISING` | Domenico Morosini Rising | A scion of the Morosini noble family has come of age and has entered the administrative and military service of the Vene... | 威尼斯莫羅西尼家族多梅尼科成年效命登場事件。 |
| 200 | `MERCANTONIO_MOROSINI_RISING` | Marcantonio Morosini Rising | A scion of the Morosini noble family has come of age and has entered the administrative and military service of the Vene... | 威尼斯莫羅西尼家族馬爾坎托尼奧成年效命登場事件。 |
| 201 | `DOMENICO_MOROSINI2_RISING` | Domenico Morosini Rising | A scion of the Morosini noble family has come of age and has entered the administrative and military service of the Vene... | 威尼斯莫羅西尼家族第二位多梅尼科成年效命登場事件。 |
| 202 | `ANTONIOTTO_ADORNO_RISING` | Antoniotto Adorno Rising | A scion of the Adorno noble family has come of age and has entered the administrative and military service of the Genoes... | 熱那亞阿多爾諾家族安東尼奧托成年效命登場事件。 |
| 203 | `GIORGIO_ADORNO_RISING` | Giorgio Adorno Rising | A scion of the Adorno noble family has come of age and has entered the administrative and military service of the Genoes... | 熱那亞阿多爾諾家族喬治成年效命登場事件。 |
| 204 | `RAFFAELE_ADORNO_RISING` | Raffaele Adorno Rising | A scion of the Adorno noble family has come of age and has entered the administrative and military service of the Genoes... | 熱那亞阿多爾諾家族拉法埃萊成年效命登場事件。 |
| 205 | `BARNABA_ADORNO_RISING` | Barnaba Adorno Rising | A scion of the Adorno noble family has come of age and has entered the administrative and military service of the Genoes... | 熱那亞阿多爾諾家族巴爾納巴成年效命登場事件。 |
| 206 | `PROSPERO_ADORNO_RISING` | Prospero Adorno Rising | A scion of the Adorno noble family has come of age and has entered the administrative and military service of the Genoes... | 熱那亞阿多爾諾家族普羅斯佩羅成年效命登場事件。 |
| 207 | `ANTONIOTTO_ADORNO2_RISING` | Antoniotto Adorno Rising | A scion of the Adorno noble family has come of age and has entered the administrative and military service of the Genoes... | 熱那亞阿多爾諾家族第二位安東尼奧托成年效命登場事件。 |
| 208 | `GIANO_COMPOFREGOSO_RISING` | Giano Campofregoso Rising | Prospero Adorno | 熱那亞坎波弗雷戈索家族賈諾登場事件。 |
| 209 | `OTTAVIO_COMPOFREGOSO_RISING` | Ottavio Campofregoso Rising | Giano Campofregoso | 熱那亞坎波弗雷戈索家族奧塔維奧登場事件。 |
| 210 | `PAOLO_COMPOFREGOSO_RISING` | Paolo Campofregoso Rising | The son of doge Battista Fregoso, he was convinced by Pope Nicholas V to study ecclesiastical matters at Pavia. In 1448,... | 熱那亞坎波弗雷戈索家族保羅（總督兼樞機主教）登場事件。 |
| 211 | `COSIMO_MEDICI_RISING` | Cosimo de Medici Rising | Cosimo de' Medici was born in Florence to Giovanni di Bicci de' Medici and his wife Piccarda Bueri on 10 April 1389. At ... | 佛羅倫斯「國父」科西莫·德·梅第奇登場事件。 |
| 212 | `PIERO_MEDICI_RISING` | Piero de Medici Rising | Piero is the son of Cosimo de' Medici the Elder and Contessina de' Bardi. During his father's life, he did not play an e... | 佛羅倫斯皮耶羅·德·梅第奇登場事件。 |
| 213 | `LORENZO_MEDICI_RISING` | Lorenzo di Piero de' Medici Rising | Lorenzo di Piero de' Medici (1 January 1449 – 8 April 1492) was an Italian statesman, banker, de facto ruler of the Flor... | 佛羅倫斯「華麗者」羅倫佐·德·梅第奇登場事件。 |
| 214 | `GIAN_GALEAZZO_VISCONTI_RISING` | Gian Galeazzo Visconti Rising | Gian Galeazzo Visconti (16 October 1351 – 3 September 1402), was the first duke of Milan (1395) and ruled the late-medie... | 米蘭首任公爵吉安·加萊亞佐·維斯孔蒂登場事件。 |
| 215 | `FILIPPO_MARIA_VISCONTI_RISING` | Filippo Maria Visconti Rising | Filippo Maria Visconti, who had become nominal ruler of Pavia in 1402, succeeded his assassinated brother Gian Maria Vis... | 米蘭公爵菲利波·瑪麗亞·維斯孔蒂登場事件。 |
| 216 | `PIER_MARIA_ROSSI_RISING` | Pier Maria Rossi Rising | Pier Maria Rossi or Pier Maria II de' Rossi (25 March 1413-1 September 1482) is an Italian condottiere and count of San ... | 義大利傭兵隊長皮爾·瑪麗亞·羅西登場事件。 |
| 217 | `FRANCESCO_SFORZA_RISING` | Francesco Sforza Rising | Francesco Sforza was born in San Miniato, Tuscany, one of the seven illegitimate sons of the condottiero Muzio Sforza an... | 米蘭公爵暨著名傭兵隊長弗朗切斯科·斯福爾扎登場事件。 |
| 218 | `ALBERT_HABSBURG_RISING` | Albert III Habsburg Rising | Albert III of Austria (9 September 1349 – 29 August 1395), known as Albert with the Braid (Pigtail) (German: Albrecht mi... | 奧地利公爵阿爾布雷希特三世（哈布斯堡）登場事件。 |
| 219 | `LEOPOLD_HABSBURG_RISING` | Leopold III Habsburg Rising | Leopold III (1 November 1351 – 9 July 1386), known as the Just, a member of the House of Habsburg, was Duke of Austria f... | 奧地利公爵「正義者」利奧波德三世（哈布斯堡）登場事件。 |
| 220 | `ALBRECHT_HABSBURG_RISING` | Albert V Habsburg Rising | Albert, the heir of the Habsburg family has now come of age.  He was born in Vienna as the son of Albert IV, Duke of Aus... | 哈布斯堡家族阿爾布雷希特五世成年登場事件。 |
| 221 | `FRIEDRICH_HABSBURG_RISING` | Friedrich III Habsburg Rising | Friedrich, the heir of the Habsburg family has now come of age.  Born at the Tyrolean residence of Innsbruck in 1415, Fr... | 哈布斯堡家族腓特烈三世成年登場事件。 |
| 222 | `MAXIMILIAN_HABSBURG_RISING` | Maximilian I Habsburg Rising | Maximilian I (22 March 1459 – 12 January 1519) was King of the Romans from 1486 and Holy Roman Emperor from 1508 until h... | 神聖羅馬皇帝馬克西米利安一世（哈布斯堡）登場事件。 |
| 223 | `NIKLAS_VON_SALM_RISING` | Nikolaus von Salm Rising | Nicholas, Count of Salm (Vielsalm, Belgium 1459 – Salmhof, Marchegg, Lower Austria, May 4, 1530) was a German soldier an... | 德意志名將薩爾姆的尼古拉斯伯爵登場事件。 |
| 224 | `GEORG_VON_FRUNDSBERG_RISING` | Georg von Frundsberg Rising | Georg von Frundsberg (24 September 1473 – 20 August 1528) was a German military and Landsknecht leader in the service of... | 蘭茨克內希特傭兵名將格奧爾格·馮·弗倫茨貝格登場事件。 |
| 225 | `FERDINAND_HABSBURG_RISING` | Ferdinand I Habsburg Rising | Ferdinand I (10 March 1503 – 25 July 1564) was Holy Roman Emperor from 1556, King of Bohemia, Hungary, and Croatia from ... | 神聖羅馬皇帝斐迪南一世（哈布斯堡）登場事件。 |
| 226 | `HERMANN_VON_CILLI_RISING` | Hermann II von Cilli Rising | Hermann II (Slovene: Herman; early 1360s – 13 October 1435) was the younger son of Count Hermann I of Celje and his wife... | 采列伯爵赫爾曼二世登場事件。 |
| 227 | `ULRICH_VON_CILLI_RISING` | Ulrich II von Cilli Rising | Ulrich II, or Ulrich of Celje (Slovene: Ulrik Celjski also Urh Celjski, Hungarian: Cillei Ulrik, German: Ulrich II von C... | 采列伯爵烏爾里希二世登場事件。 |
| 228 | `MIKLOS_UJLAKI_RISING` | Nicholas of Ilok Rising | My Lord, a scion of the powerful family of Ujlaki or Ilocki has joined the services of our ruler. His parents were Ladis... | 烏伊拉基家族尼古拉斯（伊洛克公爵）效命君主登場事件。 |
| 229 | `MATKO_TALOVAC_RISING` | Matko Talovac Rising | My Lord, a great lord has joined the service of our ruler.  Historically, Matko served at the court of Serbian Despot St... | 克羅埃西亞-斯拉沃尼亞大領主馬特科·塔洛瓦茨效命登場事件。 |
| 230 | `RUPRECHT_WITTELSBACH_RISING` | Rupert of the Palatinate Rising | Rupert of the Palatinate (German: Ruprecht von der Pfalz; 5 May 1352 – 18 May 1410), sometimes known as Robert of the Pa... | 普法爾茨選侯兼羅馬人之王魯普雷希特（維特爾斯巴赫）登場事件。 |
| 231 | `ALBERT_WITTELSBACH_RISING` | Albert IV of Bavaria Rising | Duke Albert IV of Bavaria-Munich (15 December 1447, Munich – 18 March 1508, Munich; German: Albrecht IV., der Weise, Her... | 巴伐利亞-慕尼黑公爵「智者」阿爾布雷希特四世登場事件。 |
| 232 | `LADISLAO_DI_NAPOLI_RISING` | Ladislaus of Naples Rising | Ladislaus the Magnanimous (Italian: Ladislao, Hungarian: László; 15 February 1377 – 6 August 1414) was the king of Naple... | 那不勒斯國王「寬宏者」拉迪斯勞登場事件。 |
| 233 | `RAIMONDO_DEL_BALZO_ORSINI_RISING` | Raimondo Del Balzo Orsini Rising | Raimondo Del Balzo Orsini (also known as Raimondello; c. 1350–55 – 17 January 1406) was a nobleman from the Kingdom of N... | 那不勒斯王國大貴族雷蒙多·德爾·巴爾佐·奧爾西尼登場事件。 |
| 234 | `GIOVANNI_DEL_BALZO_ORSINI_RISING` | Giannantonio Del Balzo Orsini | Giovanni Antonio (Giannantonio) Del Balzo Orsini (9 September 1401 – 15 November 1463) was a southern Italian nobleman a... | 南義大利大貴族吉安南托尼奧·德爾·巴爾佐·奧爾西尼登場事件。 |
| 235 | `RAYMOND_BERENGAR_RISING` | Raymond Berengar Rising | My lord commander, a great noble has dedicated his life to serving our Order and is now available in Rhodes.  Historical... | 醫院騎士團大團長雷蒙·貝朗熱於羅德島登場事件。 |
| 236 | `ROBERT_DE_JUILLIAC_RISING` | Robert de Juilliac Rising | My lord commander, a great noble has dedicated his life to serving our Order and is now available in Rhodes.  Historical... | 醫院騎士團大團長羅伯特·德·朱利亞克於羅德島登場事件。 |
| 237 | `JUAN_DE_HEREDIA_RISING` | Juan Fernandez de Heredia Rising | My lord commander, a great noble has dedicated his life to serving our Order and is now available in Rhodes.  Historical... | 醫院騎士團大團長胡安·費爾南德斯·德·埃雷迪亞於羅德島登場事件。 |
| 238 | `PHILIBERT_DE_NAILLAC_RISING` | Philibert de Naillac Rising | My lord commander, a great noble has dedicated his life to serving our Order and is now available in Rhodes.  Historical... | 醫院騎士團大團長菲利貝爾·德·納亞克於羅德島登場事件。 |
| 239 | `ANTONIO_FLUVIAN_RISING` | Antonio Fluvian de la Riviere Rising | My lord commander, a great noble has dedicated his life to serving our Order and is now available in Rhodes.  Historical... | 醫院騎士團大團長安東尼奧·弗盧維安·德·拉·里維耶爾於羅德島登場事件。 |
| 240 | `JEAN_DE_LASTIC_RISING` | Jean de Lastic Rising | My lord commander, a great noble has dedicated his life to serving our Order and is now available in Rhodes.  Historical... | 醫院騎士團大團長讓·德·拉斯蒂克於羅德島登場事件。 |
| 241 | `JACQUES_DE_MILLY_RISING` | Jacques de Milly Rising | My lord commander, a great noble has dedicated his life to serving our Order and is now available in Rhodes.  Historical... | 醫院騎士團大團長雅克·德·米利於羅德島登場事件。 |
| 242 | `PIERO_ZACOSTA_RISING` | Piero Raimondo Zacosta Rising | My lord commander, a great noble has dedicated his life to serving our Order and is now available in Rhodes.  Historical... | 醫院騎士團大團長皮耶羅·雷蒙多·扎科斯塔於羅德島登場事件。 |
| 243 | `GIOVANNI_ORSINI_RISING` | Giovanni Battista Orsini Rising | My lord commander, a great noble has dedicated his life to serving our Order and is now available in Rhodes.  Historical... | 醫院騎士團大團長喬瓦尼·巴蒂斯塔·奧爾西尼於羅德島登場事件。 |
| 244 | `PIERRE_DAUBUSSON_RISING` | Pierre d'Aubusson Rising | My lord commander, a great noble has dedicated his life to serving our Order and is now available in Rhodes.  Historical... | 醫院騎士團大團長皮埃爾·多比松於羅德島登場事件。 |
| 245 | `EMERY_DAMBOISE_RISING` | Emery d'Amboise Rising | My lord commander, a great noble has dedicated his life to serving our Order and is now available in Rhodes.  Historical... | 醫院騎士團大團長埃梅里·當布瓦茲於羅德島登場事件。 |
| 246 | `GUY_DE_BLANCHEFORT_RISING` | Guy de Blanchefort Rising | My lord commander, a great noble has dedicated his life to serving our Order and is now available in Rhodes.  Historical... | 醫院騎士團大團長居伊·德·布朗什福爾於羅德島登場事件。 |
| 247 | `FABRIZIO_CARRETTO_RISING` | Fabrizio del Carretto Rising | My lord commander, a great noble has dedicated his life to serving our Order and is now available in Rhodes.  Historical... | 醫院騎士團大團長法布里齊奧·德爾·卡雷托於羅德島登場事件。 |
| 248 | `PHILLIPE_DE_VILLIERS_RISING` | Philippe de Villiers Rising | My lord commander, a great noble has dedicated his life to serving our Order and is now available in Rhodes.  Historical... | 醫院騎士團大團長菲利普·德·維利耶於羅德島登場事件。 |
| 249 | `CARLO_MEDICI_RISING` | Carlo de Medici Rising | "My Lord, Carlo de Medici, a scion of the Medici family has matured and joined the ranks of the priesthood.  Born at Flo... | 梅第奇家族卡洛·德·梅第奇成年加入神職登場事件。 |
| 250 | `bosnia_conversion` | Abandon Krstjani faith? | Lord, should we abandon the Krstjani faith and submite to the Pope?  If you decline this event will reappear when the ne... | 波士尼亞改宗抉擇事件，詢問是否放棄波士尼亞教會信仰並歸順教宗。 |
| 251 | `bosnia_converts` | Bosnia submits to the Pope! | Bosnia has abandoned its previous Krstjani faith and submited to the Pope. | 波士尼亞歸順教宗事件，宣告波士尼亞正式改宗天主教。 |
| 252 | `MARITIME_RAID` | Maritime Raid | My Lord, the bastards killed many of our people and got away with much plunder. Meanwhile, the ports and towns affected ... | 海上劫掠事件，通報敵軍劫掠我方沿海城鎮與港口並造成傷亡。 |
| 253 | `LARGE_MARITIME_RAID` | Large Sea Raid | My Lord, I bring terrible news to you! Our enemies raided our coasts!   They killed all who opposed them and burned ever... | 大規模海上劫掠事件，通報敵軍艦隊大舉焚掠我方沿海地區。 |
| 254 | `PLAYER_RAID` | Raid | My Lord, we have raided the enemies coasts!  Appearing when and where they did not expect, we killed many and got away w... | 玩家劫掠事件，通報我方成功奇襲並劫掠敵軍海岸。 |
| 255 | `LARGE_PLAYER_RAID` | Large Raid | My Lord, I bring good news to report to you! Our great fleet has raided the enemies coasts!  Appearing exactly where the... | 玩家大規模劫掠事件，通報我方大艦隊成功重創並劫掠敵軍海岸。 |
| 256 | `PIRACY_A` | Pirate Raid | My Lord! Whether they were ships from poor local maritime communities or better organized pirate ships, they have raided... | 海盜劫掠事件，通報海盜船隻襲擊並洗劫我方沿海地區。 |
| 257 | `PIRACY_B` | Large Pirate Raid | My Lord! Whether they were ships from poor local maritime communities or better organized pirate ships, they have raided... | 大規模海盜劫掠事件，通報有組織的海盜艦隊大舉劫掠我方海岸。 |
| 258 | `black_death_hits` | A Plague from the Far East | It appears that a terrible pestilence, that originated from as far away as China, has spread throughout the Mongol Empir... | 黑死病爆發事件，通報源自遠東的大瘟疫已跨越裡海蔓延而來。 |
| 259 | `extra_cost` | A Hardcore Gameplay? | My Lord, this is a summary of extra costs, estimated by your dutiful bureaucrats, for cost of changing the capital, and ... | 硬核玩法額外開銷事件，說明遷都與遠征軍隊維持費等額外財政負擔。 |
| 260 | `HE_CATALAN_MERCENARIES_OFFER` | An Interesting Offer! | My Emperor!   A mercenary company made up of men from Catalonia has offered their services to us. Having left Catalonia ... | 加泰隆尼亞傭兵團自薦事件，向拜占庭皇帝提出效勞請求。 |
| 261 | `HE_NEW_CATALAN_COMPANY` | The Catalan Company | My Emperor!   The company has arrived near Constantinople in full strength, there were even more soldiers than we expect... | 加泰隆尼亞傭兵團抵達事件，大批兵力集結於君士坦丁堡附近。 |
| 262 | `HE_TRAITOR_CATALAN_COMPANY` | Traitors! | My Emperor!   The Catalan Company is composed of nothing else but traitors and bastards! They have betrayed us when we r... | 加泰隆尼亞傭兵團背叛事件，傭兵拒絕作戰並反戈一擊。 |
| 263 | `HE_CONDOTTA_MERCENARIES_OFFER` | An Interesting Offer! | My Lord!   We have found a mercenary company willing to offer their services to us! The military-service terms and condi... | 孔多塔傭兵團自薦事件，向領主提出依僱傭契約服役。 |
| 264 | `HE_NEW_CONDOTTA_COMPANY` | The Condottiere arrives! | My Lord!    The company has arrived near our capital in full strenght and is ready to fight for us! | 孔多塔傭兵團抵達事件，整裝待發抵達首都附近。 |
| 265 | `HE_TRAITOR_CONDOTTA_COMPANY` | Traitors! | My Lord!    The Condotta Company is composed of nothing else but traitors and bastards! They have betrayed us when we re... | 孔多塔傭兵團背叛事件，傭兵在關鍵時刻背棄雇主。 |
| 266 | `HE_CONDOTTAC_MERCENARIES_OFFER` | An Interesting Offer! | My Lord!   We have found a mercenary company willing to offer their services to us! The military-service terms and condi... | 孔多塔傭兵團（C）自薦事件，提供另一組僱傭契約選項。 |
| 267 | `HAWKWOOD_MERCENARIES_OFFER` | John Hawkwood arrives! | My Lord, the famed English condottiere Sir John Hawkwood (known as Giovanni Acuto in Italian) and his mercenary White Co... | 約翰·霍克伍德抵達事件，率領白衣傭兵團前來效勞。 |
| 268 | `BARBIANO_MERCENARIES_OFFER` | Alberico da Barbiano arrives! | My Lord, My Lord, the famed Italian condottiere Alberico da Barbiano and his mercenary Company of St George has arrived ... | 阿爾貝里科·達·巴比亞諾抵達事件，率領聖喬治傭兵團抵達首都城門。 |
| 269 | `ottoman_expansion` | Rise of Ottomans | Historically, the Ottomans had a lightning fast expansion from Asian Minor to Europe. Going from a small beylik to an em... | 鄂圖曼崛起事件，說明鄂圖曼從安納托利亞小侯國閃電擴張至歐洲的機制。 |
| 270 | `EARTHQUAKE_IN_GALLIPOLI` | Disaster at Gallipoli (1354) | On 2 March 1354, the Gallipoli peninsula was struck by an earthquake that destroyed hundreds of villages and towns in th... | 1354 年加里波利大地震（AI 觸發）事件，強震摧毀半島城鎮防禦。 |
| 271 | `EARTHQUAKE_IN_GALLIPOLI_PLAYER` | Disaster at Gallipoli (1354) | On 2 March 1354, the Gallipoli peninsula was struck by an earthquake that destroyed hundreds of villages and towns in th... | 1354 年加里波利大地震（玩家觸發）事件，強震摧毀半島城鎮防禦。 |
| 272 | `OTTOMANS_OCCUPY_GALLIPOLI` | Ottomans Occupy Gallipoli | The earthquake has left the city of Gallipoli completely defenseless and the marauding Ottomans have seized the opportun... | 鄂圖曼佔領加里波利事件，趁地震防務癱瘓之際奪取該城。 |
| 273 | `pope_in_avignon` | - | - | 亞維農教廷事件（原文標題與內文缺漏）。 |
| 274 | `DUSAN_TSAR_CORONATION` | Serbian Tsar Coronation | Word has come about the happenings in Serbia. The state has expanded greatly, capturing former Roman territories in ligh... | 塞爾維亞沙皇加冕通報事件，向各國宣告杜尚擴張領土並稱帝的消息。 |
| 275 | `MERCENARIES_DISBAND` | Our mercenary units disband! | Traitors!  My Lord, with no more coin with which to pay them, our hired mercenaries have abandoned us, taking their blad... | 傭兵解散事件，因國庫無力支付薪餉導致傭兵離隊叛逃。 |
| 276 | `mercenaries_complain` | Our mercenaries need payment! | My Lord, due to our treasury's dwindling reserves, our hired mercenaries have begun to complain that their wages are not... | 傭兵討薪抗議事件，因國庫資金短缺引發傭兵抱怨欠餉。 |
| 277 | `POLISH_ALLIANCE` | Poland-Hungary-Moldova Relations (1370) | Historically, the Kingdom of Poland has had a close relationship with both the Kingdom of Hungary and the Principality o... | 1370 年波蘭-匈牙利-摩爾多瓦關係事件，說明三國間緊密的歷史同盟。 |
| 278 | `HALYCZ_VOLHYNIA_WARS` | Halych-Volhynia Wars (1349) | The Galicia–Volhynia Wars started in 1340 over the succession in the Principality of Galicia–Volhynia. After Boleslaw-Yu... | 1349 年加利西亞-沃里尼亞戰爭事件，敘述繼承權引發的戰火。 |
| 279 | `BATTLE_OF_BLUE_WATERS` | Battle of Blue Waters (1362) | My lord, a great Lithuanian army under the Grand Duke Algirdas himself has appeared on the Northern borders of Podolia! ... | 1362 年藍水戰役事件，立陶宛大公阿爾吉爾達斯率大軍現身波多利亞北境。 |
| 280 | `SAVOYARD_CRUSADE` | Savoyard Crusade (1366) | A crusader army has landed on the shores of the Black Sea near the cities of Varna and Messembria!  The story of this Cr... | 1366 年薩伏依十字軍事件，十字軍在黑海沿岸瓦爾納與梅森布里亞登陸。 |
| 281 | `GUGLER_WAR` | Gugler War (1375) | The Gugler (also Gügler) were a body of mostly English and French knights who as mercenaries invaded Alsace and the Swis... | 1375 年古格勒戰爭事件，英法騎士傭兵入侵阿爾薩斯與瑞士地區。 |
| 282 | `VLAD_THE_USURPER_REBELLION` | Vlad the Usurper Rebellion (1394) | My Lord, a pretender under the name of Vlad is making a claim to the Wallachian throne! Vlad claims to be a scion of the... | 1394 年「篡位者」弗拉德叛亂事件，自稱巴薩拉布後裔的弗拉德企圖奪取瓦拉幾亞王位。 |
| 283 | `RADU_PRASNAGLAVA_REBELLION` | Radu II Prasnaglava Rebellion (1423) | My Lord, a pretender is making a claim to the Wallachian throne! Radu II Prasnaglava (the Bald) is a younger son of Mirc... | 1423 年拉杜二世·普拉斯納格拉瓦叛亂事件，老米爾恰幼子起兵爭奪瓦拉幾亞王位。 |
| 284 | `RADU_THE_HANDSOME_REBELLION` | Radu the Handsome Rebellion (1462) | My Lord, a pretender is making a claim to the Wallachian throne! Radu Basarab known as the Handsome, the son of Vlad Dra... | 1462 年「美男子」拉杜叛亂事件，弗拉德·德拉庫爾之子拉杜起兵爭奪瓦拉幾亞王位。 |
| 285 | `LITTLE_IMPALER_REBELLION` | The Little Impaler Rebellion (1474) | My Lord, another pretender is making a claim to the Wallachian throne! Basarab IV the Younger known as the Little Impale... | 1474 年「小穿刺公」巴薩拉布四世叛亂事件，王位覬覦者起兵爭奪瓦拉幾亞王位。 |
| 286 | `WALLACHIA_MISSION` | Land of Basarabs | Many decades have passed since the Basarabs descended from Fagaras and united the separate vlach states into one single ... | 巴薩拉布之地任務事件，敘述巴薩拉布家族統一弗拉赫諸邦的使命。 |
| 287 | `LACKFI_REBELLION` | Lackfi Rebellion | My Lord, the great noble Istvan II Lackfi has risen in rebellion against the rightful ruler of the land! He refuses to a... | 拉茨克菲叛亂事件，大貴族伊什特萬二世·拉茨克菲發動叛亂。 |
| 288 | `GJIN_ZENEBISHI_RISING` | Gjin Zenebishi Rising | My Lord, Gjin Zenebishi a powerful warlord of the Zenebishi clan has emerged in Epirus and is staking a claim to control... | 吉恩·澤內比希崛起事件，澤內比希家族軍閥在伊庇魯斯崛起並宣稱主權。 |
| 289 | `ACCEPT_HUNGARIAN_SUZERAINTY` | Accept Hungarian Suzerainty? | My Lord, it seems that the drive towards asserting our independence from the Kingdom of Hungary has raised the ire of th... | 接受匈牙利宗主權抉擇事件，面對匈牙利國王拉約什一世的壓力。 |
| 290 | `SUBMISSION_OF_CROATIA_PLAYER` | Submission of Croatia | My Lord, the armies of the Hungarian King and their loyal Croatian nobles have entered Croatia. The anti-Hungarian rebel... | 克羅埃西亞屈服（玩家視角）事件，匈牙利大軍與效忠派貴族進入克羅埃西亞平定反叛。 |
| 291 | `SUBMISSION_OF_CROATIA` | Submission of Croatia | My Lord, the armies of the Hungarian King and their loyal Croatian nobles have entered Croatia. The anti-Hungarian rebel... | 克羅埃西亞屈服事件，匈牙利大軍與效忠派貴族進入克羅埃西亞平定反叛。 |
| 292 | `achaia_james_le_baux_join` | James le Baux for Prince! | James le Baux, who was proclaimed heir to the Principality by the late Prince Phillip II of Taranto, moves to take the t... | 詹姆斯·勒·博繼位抉擇事件，決定是否支持其成為亞該亞親王。 |
| 293 | `NERIO_ACCIAIOLI_INVASION_ACHAIA` | Nerio Acciaioli Emerges | The Acciaioli are a Florentine banking family who regularly lent money to the Angevin monarchs of Naples in the 14th cen... | 內里奧·阿恰約利崛起事件，介紹佛羅倫斯銀行家族阿恰約利與那不勒斯的淵源。 |
| 294 | `NERIO_ACCIAIOLI_INVASION` | Nerio Acciaioli Invasion | My Lord, a Florentine-mercenary army under Nerio I Acciaioli has arrived in the Duchy of Athens. Nerio I is claiming the... | 內里奧·阿恰約利入侵事件，率佛羅倫斯傭兵軍團進入雅典公國並宣稱繼承權。 |
| 295 | `CIVIL_WAR_BYZANTIUM1` | Kantakouzeno's Capital Falls | As our people now control the vital settlement of Didymoteichon, only one man stands in the way of bringing the Roman pe... | 拜占庭內戰事件 1：季季莫蒂霍陷落，坎塔庫澤諾斯的首都失守。 |
| 296 | `CIVIL_WAR_BYZANTIUM2` | The Usurper is dead! | Now that Ioannes Kantakouzenos is no longer in our way, the rebellion is crumbling! Only one thing stands in the way of ... | 拜占庭內戰事件 2：篡位者已死，約翰·坎塔庫澤諾斯敗亡使叛亂瓦解。 |
| 297 | `CIVIL_WAR_KANTAKOUZENOS1` | The Final Blow | With the help of the Almighty God and of our great leader -Ioannes Kantakouzenos- we have liberated the city of Raidesto... | 坎塔庫澤諾斯內戰事件 1：最後一擊，宣稱解放萊代斯托。 |
| 298 | `CIVIL_WAR_KANTAKOUZENOS2` | The Final Blow | With the help of the Almighty God and of our great leader -Ioannes Kantakouzenos- we have liberated the vital fortress o... | 坎塔庫澤諾斯內戰事件 2：最後一擊，宣稱奪取關鍵要塞。 |
| 299 | `ROMAN_UNIFICATION_VIDEO` | The end of the civil war! | Rejoice!  The empire, once divided, is now whole again! | 羅馬帝國統一動畫事件，宣告分裂的帝國重歸一統。 |
| 300 | `CIVIL_WAR_BYZANTIUM3` | The Empire is Restored! | Rejoice, for the people of the Roman Empire are happy again. The deadfull Civil War between us has ended. And a new era,... | 拜占庭內戰結束事件 3：帝國重光，歷經慘烈內戰後迎來和平新紀元。 |
| 301 | `CIVIL_WAR_KANTAKOUZENOS3` | The Empire is Restored! | Now that the Imperial Palace of Blachernai in Constantinople’s Outer City is surrounded by our loyal armies, the Regency... | 坎塔庫澤諾斯內戰結束事件 3：大軍包圍布拉赫奈皇宮並終結攝政統治。 |
| 302 | `CIVIL_WAR_OVER` | The Roman Empire is Unified | The Romans may rejoice for the Civil War between them is over. But we, my lord, must be concerned because our enemies be... | 羅馬內戰結束事件，慶祝帝國統一同時警惕外敵環伺。 |
| 303 | `MOLDOVA_CIVIL_WAR` | Civil War | My Lord, a rebellious Vlach voivode from Maramures named Bogdan who has been in conflict for several years with the King... | 摩爾多瓦內戰事件，反抗匈牙利的弗拉赫督軍博格丹跨越喀爾巴阡山脈引發內戰。 |
| 304 | `BATTLE_OF_CRECY` | Battle of Crécy (1346) | The Battle of Crécy took place on 26 August 1346 in northern France between a French army commanded by King Philip VI an... | 1346 年克雷西會戰事件，英法兩軍於法國北部展開決定性戰役。 |
| 305 | `JOHN_THE_BLIND` | Death of King John | John the Blind was the count of Luxembourg from 1313, king of Bohemia from 1310 and titular king of Poland.  John lost h... | 盲眼國王約翰陣亡事件，波希米亞國王約翰在戰場上英勇戰死。 |
| 306 | `HRE_EMPEROR_DIES` | Death of Emperor Louis | With the death of the reigning Holy Roman Emperor Louis of Bavaria, Charles IV is now the undisputed King of the Romans.... | 神聖羅馬皇帝路易逝世事件，查理四世成為無可爭議的羅馬人之王。 |
| 307 | `bohemia_conversion` | Bohemian Civil War | My Lord, the Hussite rebellion has begun! Should we choose to support the radical Hussite movement or crush the heretics... | 波希米亞內戰（宗教轉向）事件，決定在胡斯派起義中支持激進派或鎮壓異端。 |
| 308 | `JAN_ZIZKA_RISING` | Jan Žižka Rising | Jan Žižka z Trocnova a Kalicha (English: John Zizka of Trocnov and the Chalice) was a Bohemian general – a contemporary ... | 胡斯派名將揚·傑式卡登場事件，介紹這位波希米亞軍事天才。 |
| 309 | `PROKOP_THE_GREAT_RISING` | Prokop the Great Rising | Prokop the Great (Czech: Prokop Veliký, Latin: Procopius Magnus) or Prokop the Bald or the Shaven (Czech: Prokop Holý, L... | 「偉大的」普羅科普登場事件，介紹這位胡斯派後期核心領袖。 |
| 310 | `OLDRICH_Z_ROZMBERKA_RISING` | Oldrich II of Rosenberg Rising | Oldřich II of Rosenberg (Czech: Oldřich II. z Rožmberka; 13 January 1403 – 28 April 1462) was an important Bohemian nobl... | 羅日姆貝克的奧爾德日赫二世登場事件，介紹這位波希米亞重要天主教貴族。 |
| 311 | `GEORGE_OF_PODEBRADY_RISING` | George of Podebrady Rising | George of Kunštát and Podebrady (23 April 1420 – 22 March 1471), also known as Poděbrad or Podiebrad (Czech: Jiří z Podě... | 波傑布拉德的伊日登場事件，介紹這位未來成為波希米亞國王的政治家。 |
| 312 | `ENEMYTREASURY1` | Captured the enemy’s treasure! | The treasure of the fallen enemy General is finally safe in your coffers, my Lord! 2,000 gold florins now replenish our ... | 繳獲敵軍財寶事件 1，擊敗敵方將領後奪得 2,000 金弗羅林充實國庫。 |
| 313 | `ENEMYTREASURY2` | Captured the enemy’s treasure! | The treasure of the fallen enemy General is finally safe in your coffers, my Lord! 4,000 gold florins now replenish our ... | 繳獲敵軍財寶事件 2，擊敗敵方將領後奪得 4,000 金弗羅林充實國庫。 |
| 314 | `ENEMYTREASURY3` | Captured the enemy’s treasure! | The treasure of the fallen enemy General is finally safe in your coffers, my Lord! 6,000 gold florins now replenish our ... | 繳獲敵軍財寶事件 3，擊敗敵方將領後奪得 6,000 金弗羅林充實國庫。 |
