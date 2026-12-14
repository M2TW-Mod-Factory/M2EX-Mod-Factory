# crpfr@1.0 二擇一腳本與全部事件整理

- **主腳本**: `data/world/maps/campaign/imperial_campaign/campaign_script.txt`
- **編年史事件檔**: `data/world/maps/campaign/imperial_campaign/descr_events.txt`
- **Lua / Squirrel 腳本數**: 0

---

## 1. 二擇一選項腳本（`historic_event <id> true`，共 8 個）

| 事件 ID | 遊戲內標題 (`TITLE`) | 觸發條件與分支效果 | 遊戲內說明 (`BODY` 節錄) | 中文說明 |
| :--- | :--- | :--- | :--- | :--- |
| `delegation_to_rome` | Delegation to Rome | `monitor_event FactionTurnStart FactionType timurids` / `if I_EventCounter coronation_happened = 1`; `historic_event delegation_to_rome true factions { timurids, }` | When we accepted the crown from the Pope, we expected him to announce an anti-Mongol crusade and support us in our fight against the nomads from the east. Howev... | 【二擇一】遣使赴羅馬：接受教宗加冕後，派遣使團請求教宗發起反蒙古十字軍並給予支援 |
| `galicia_converts_to_cath` | Question of Convertion | `monitor_event FactionTurnStart FactionType timurids` / `and I_EventCounter delegation_to_rome_accepted = 1`; `historic_event galicia_converts_to_cath true factions { timurids, }` | Our delegation has arrived in Rome. The Holy Father is pleased with our commitment to fighting the infidels in the name of God. However, other urgent matters ar... | 【二擇一】加利西亞（羅斯）改宗問題：教廷對使團表達善意，要求決定是否推動改宗天主教 |
| `ask_second_time` | Another appeal to Pope? | `monitor_event FactionTurnStart FactionType prussia` / `if I_EventCounter question_of_second_delegation = 1`; `historic_event ask_second_time true factions { prussia, }` | Despite our many attempts, Rome's stance on our uprising remained hostile – numerous bulls calling for a fight against the pagans have significantly strengthene... | 【二擇一】再次向教宗請願？面對羅馬對普魯士起義的敵意態度，決定是否再度遣使交涉 |
| `pope_ask_prussians_to_convert` | Pope asks Prussians for conversion. | `monitor_event FactionTurnStart FactionType prussia` / `and I_EventCounter ask_second_time_accepted = 1`; `historic_event pope_ask_prussians_to_convert true factions { prussia, }` | Our delegation managed to reach Rome, and the initial information we're receiving is very promising. Through persuasion, charisma, and sometimes even bribery, o... | 【二擇一】教宗要求普魯士人改宗：使團在羅馬交涉取得進展，教宗正式要求普魯士改宗天主教 |
| `lithuania_conversion` | A New Faith for a New Era | `monitor_event FactionTurnStart FactionType lithuania` / `if I_NumberOfSettlements lithuania < 5`; `and I_EventCounter lithuania_conversion_timer >= 37`<br>**Accept**: `[('crusader1_active', '1'), ('crusader2_active', '1'), ('crusader3_active', '1')]` / **Decline**: `[]` | As the roots of the Roman Catholic Church spread throughout Europe, a number of our nobles are now suggesting that Lithuania should look to complete the actions... | 【二擇一】新時代的新信仰（立陶宛）：部分貴族提議立陶宛改宗天主教以順應歐洲局勢 |
| `prussian_conversion` | A New Faith for a New Era | `monitor_event FactionTurnStart FactionType prussia` / `if I_NumberOfSettlements prussia < 8`; `and I_EventCounter prussian_conversion_timer >= 50` | As the roots of the Roman Catholic Church spread throughout Europe, a number of our nobles are now suggesting that Prussians should look to complete the actions... | 【二擇一】新時代的新信仰（普魯士）：部分貴族提議普魯士改宗天主教以尋求教廷承認 |
| `teutonic_question` | Unification Question | `monitor_event FactionTurnStart FactionType teutonic_order` / `and I_NumberOfSettlements aztecs > 0`; `if I_SettlementOwner Marienburg teutonic_order` | Having suppressed the resistance of the pagan Prussians and gained dominance in Samogitia, we finally have a land connection with Terra Mariana. The Livonian br... | 【二擇一】騎士團合併問題（條頓視角）：打通與利沃尼亞的陸路聯繫後，決定是否合併兩大騎士團 |
| `livonian_question` | Unification Question | `monitor_event FactionTurnStart FactionType aztecs` / `and I_NumberOfSettlements teutonic_order > 0`; `if I_SettlementOwner Windau aztecs` | Having conquered the neighboring lands, we managed to strengthen our position in the Order to such an extent that we are now the dominant force. Seeing our powe... | 【二擇一】騎士團合併問題（利沃尼亞視角）：利沃尼亞騎士團實力壯大，決定是否主導與條頓騎士團合併 |

---

## 2. `descr_events.txt` 編年史固定事件（共 1 條）

| 事件 ID | 參數（年份/圖片） | 遊戲內標題 (`TITLE`) | 中文說明 |
| :--- | :--- | :--- | :--- |
| `gunpowder_discovered` | `` | A Deadly New Weapon! | 火藥問世：致命的新式火藥武器被發現並開始傳播 |

---

## 3. `campaign_script.txt` 全部 `historic_event` 清單（共 101 個不重複 ID）

| # | 事件 ID | 遊戲內標題 (`TITLE`) | 說明節錄 (`BODY`) | 中文說明 |
| ---: | :--- | :--- | :--- | :--- |
| 1 | `campaign_start` | Before you start | Dear player! After several years of work and one year of updating it's finally here – the mod about feudal fragmentation... | 開局導覽：介紹《CRPFR》封建割據時代 Mod 的背景與玩法說明 |
| 2 | `benedict_return` | Legation to Mongolia returns | On November 18, after more than two years of travel, Jan di Piano Carpini and Benedykt Polak returned to Lyon from their... | 赴蒙古使團返抵里昂：柏郎嘉賓（Carpini）與波蘭的本篤結束兩年多出使返回歐洲 |
| 3 | `seventh_crusade` | Seventh Crusade | After the loss of Jerusalem in 1244 and Ashkelon in 1247, the existence of the Kingdom of Jerusalem hung in the balance.... | 第七次十字軍東征：1244 年耶路撒冷失守後，西方發起第七次十字軍救援聖地 |
| 4 | `fall_of_seville` | Fall of Seville | Joyful news from the distant Iberian Peninsula! King Ferdinand III of Castile managed to recapture Seville from the Moor... | 塞維利亞收復：卡斯提亞國王斐迪南三世從摩爾人手中奪回塞維利亞 |
| 5 | `swedish_crusade` | 2nd Swedish Crusade | Driven by a desire to expand the influence of Christianity and to stop the numerous invasions of pagan Finns, Swedish ar... | 第二次瑞典十字軍：瑞典為擴大基督教勢力並遏止芬蘭異教徒劫掠而出兵芬蘭 |
| 6 | `siege_of_damietta` | Siege of Damietta | More great news from the Levant! After a short siege, on June 6, King Louis and the Crusaders managed to capture Damiett... | 達米埃塔圍城戰：法王路易九世率十字軍攻克埃及達米埃塔 |
| 7 | `roger_bacon_discovery` | Roger Bacon Discovery | Franciscan monk Roger Bacon has just published a great scientific work that could change the face of the world forever! ... | 羅吉爾·培根的發現：方濟會修士培根發表劃時代科學著作 |
| 8 | `ist_prussian_uprising_ends` | 1st Prussian Uprising Ends | The Prussian uprising, which had been going on since 1242, came to an end. Despite the support of Świętopełk, Duke of Gd... | 第一次普魯士起義結束：始於 1242 年的普魯士起義在波美拉尼亞公爵支援結束後平息 |
| 9 | `new_swedish_dynasty` | New Swedish Dynasty | With the death of King Eric IX Eriksson in Sweden, the Ericid dynasty came to an end. With its demise, the decades-long ... | 瑞典新王朝建立：埃里克十一世逝世後埃里克王朝絕嗣，比耶博（福爾孔）王朝繼起 |
| 10 | `king_louis_captured` | King Louis Captured | After the inconclusive battle of Al-Mansura, which left the Crusaders stuck there for eight weeks and cut off from suppl... | 法王路易九世被俘：曼蘇拉戰役失利後，十字軍斷糧並遭馬木留克俘虜 |
| 11 | `great_interregnum` | Great Interregnum | With the death of Emperor Frederick II of the Hohenstaufen dynasty, chaos reigned in the Holy Roman Empire. His son, Con... | 大空位時代開始：神聖羅馬皇帝腓特烈二世逝世後，帝國陷入長期無主混亂 |
| 12 | `mendog_baptise` | Mendog Baptise | In view of the growing threat from the Teutonic Knights and in order to strengthen his power, the ruler of Lithuania, Pr... | 明道加斯受洗：立陶宛大公明道加斯為對抗條頓騎士團並鞏固權力而受洗改宗基督教 |
| 13 | `vaclav_takes_austria` | Vaclav Takes Austria | After the male line of the Babenberg dynasty died out in Austria, a conflict broke out between Bohemia and Hungary over ... | 瓦茨拉夫奪取奧地利：巴本堡王朝男嗣絕後，波希米亞與匈牙利爭奪奧地利公國 |
| 14 | `mendog_crowned` | Mendog Crowned | After recently being baptized, the ruler of Lithuania, Mendog, was crowned king of Lithuania. This allowed him to streng... | 明道加斯加冕：受洗後的明道加斯加冕為立陶宛國王，強化王權地位 |
| 15 | `daniel_crowned` | Daniel Crowned | On October 7, in Drohiczyn, papal legate Opizon crowned Daniel, Prince of Halych-Volodymyr, as the first king of Rus. Fo... | 丹尼爾加冕為羅斯國王：教宗特使於德羅希欽為加利西亞-沃里尼亞的丹尼爾加冕 |
| 16 | `delegation_to_rome` | Delegation to Rome | When we accepted the crown from the Pope, we expected him to announce an anti-Mongol crusade and support us in our fight... | 【二擇一】遣使赴羅馬：接受教宗加冕後，派遣使團請求教宗發起反蒙古十字軍並給予支援 |
| 17 | `galicia_converts_to_cath` | Question of Convertion | Our delegation has arrived in Rome. The Holy Father is pleased with our commitment to fighting the infidels in the name ... | 【二擇一】加利西亞（羅斯）改宗問題：教廷對使團表達善意，要求決定是否推動改宗天主教 |
| 18 | `galician_convertion_done` | Galician Convertion | After receiving the crown from the papal legate, King Daniel goes one step further. Wanting to impress the Pope and show... | 加利西亞改宗完成：丹尼爾國王受冕後進一步推動與羅馬教廷的宗教合一 |
| 19 | `galician_crusade` | Galician Crusade | Impressed by the commitment of King Daniel I of Ruthenia to the fight for faith and his efforts to unite Christians, the... | 加利西亞十字軍：教宗讚許丹尼爾的抗蒙與合一承諾，號召十字軍協助羅斯 |
| 20 | `st_stanislaw_canonization` | St Stanislaw Canonization | The efforts of Bishops Iwo Odrowąż and Jan Prandota regarding the canonization of St. Stanislaus of Szczepanów achieved ... | 聖斯坦尼斯勞斯封聖：波蘭主教成功推動克拉科夫的斯坦尼斯勞斯獲教廷封聖 |
| 21 | `boleslaw_attacks_bishop` | Boleslaw Attacks Bishop | An unprecedented scandal was committed by Bolesław Rogatka, Prince of Legnica. Wanting to force Tomasz, the Bishop of Wr... | 波列斯瓦夫襲擊主教：萊格尼察公爵波列斯瓦夫為勒索弗羅茨瓦夫主教而將其囚禁，引發軒然大波 |
| 22 | `location_of_cracow` | Location of Cracow | After being destroyed by the Mongols in 1241, Krakow finally received its town charter. On June 5, 1257, following the e... | 克拉科夫獲得城市特許狀：1241 年遭蒙古摧毀後，克拉科夫於 1257 年依馬格德堡法重建授鎮 |
| 23 | `karelians_raid` | Karelians Raid | The pagan Karelians living between Swedish Finland and the Duchy of Novgorod began raiding Sweden. The pagans who are st... | 卡累利阿人劫掠：居住於芬蘭與諾夫哥羅德之間的異教卡累利阿人開始襲擊瑞典 |
| 24 | `cracow_earthquake` | Cracow Earthquake | An unusual event took place in Krakow on January 31. To the surprise of residents, early in the morning the earth shook,... | 克拉科夫地震：1 月 31 日克拉科夫發生罕見強震，被視為不祥之兆 |
| 25 | `2nd_mongol_invasion` | 2nd Mongol Invasion | Those who saw the January earthquake as a harbinger of disaster were not mistaken. Eighteen years after their devastatin... | 第二次蒙古入侵波蘭：地震過後十八年，蒙古大軍再度西征入侵波蘭 |
| 26 | `2nd_prussian_uprising` | 2nd Prussian Uprising | The failure to comply with the Treaty of Dzierzgoń and the inferior treatment of settlers from Germany and Bohemia pushe... | 第二次普魯士起義：條頓騎士團未履行條約且歧視當地人，引發普魯士大起義 |
| 27 | `battle_of_kressenbrunn` | Battle of Kressenbrunn | The Czech-Hungarian conflict flared up again, and the struggle for the Babenberg inheritance continued. The kings of bot... | 克雷森布倫戰役：波希米亞與匈牙利為爭奪巴本堡遺產再次爆發大戰 |
| 28 | `mendog_returns_to_paganism` | Mendog returns to paganism | Influenced by the great pagan uprising in Prussia, supported by the Samogitians and Lithuanians, and under pressure from... | 明道加斯重返異教：受普魯士大起義與國內壓力影響，立陶宛國王放棄基督教 |
| 29 | `rise_of_herkus_monte` | Herkus Monte joins rebellion! | The situation in Prussia escalated. One of the local magnates, Herkus Monte, joined the rebels and took over their leade... | 赫庫斯·蒙特加入起義：普魯士貴族赫庫斯·蒙特成為第二次普魯士起義最高領袖 |
| 30 | `delegation_to_pope` | Monte sends letter to Pope. | Herkus Monte, the current leader of the uprising in Prussia, wrote a letter to His Holiness. In it, he assured His Holin... | 蒙特致信教宗：普魯士起義領袖赫庫斯·蒙特致信教宗申訴起義正當性 |
| 31 | `pope_dont_support` | The Pope ignores the Prussians. | As expected, Rome turned a deaf ear to Prussian appeals and letters justifying the rebellion. The Holy Father condemned ... | 教宗無視普魯士請願：羅馬教廷譴責普魯士叛亂並拒絕支持其訴求 |
| 32 | `ask_second_time` | Another appeal to Pope? | Despite our many attempts, Rome's stance on our uprising remained hostile – numerous bulls calling for a fight against t... | 【二擇一】再次向教宗請願？面對羅馬對普魯士起義的敵意態度，決定是否再度遣使交涉 |
| 33 | `pope_ask_prussians_to_convert` | Pope asks Prussians for conversion. | Our delegation managed to reach Rome, and the initial information we're receiving is very promising. Through persuasion,... | 【二擇一】教宗要求普魯士人改宗：使團在羅馬交涉取得進展，教宗正式要求普魯士改宗天主教 |
| 34 | `prussian_uprising_convertion_done` | Prussians convert to Catholicism. | In accordance with an agreement reached with the Pope and the Bishop of Prussia, mass baptisms took place in areas inhab... | 普魯士起義軍改宗天主教：依與教宗及主教協議，普魯士地區舉行大規模受洗 |
| 35 | `teutonic_protests` | Teutonic Order Protest. | The Teutonic Order's authorities are clearly displeased that their enemies – the Prussians – have rejected paganism and ... | 條頓騎士團抗議：條頓騎士團不滿敵對的普魯士人藉改宗天主教獲得教廷庇護 |
| 36 | `pope_excommunicate_order` | Pope excommunicates Order. | The conflict between the Pope and the Teutonic Order is escalating. Despite the Pope's appeals to repent and obey, the T... | 教宗絕罰條頓騎士團：條頓騎士團拒不服從教宗勸諭，教宗對其處以破門絕罰 |
| 37 | `pope_call_crusade_against_order` | Pope call crusade against Order. | When the Order ignored the Pope's warnings, the Pope did not remain passive – he declared a crusade against the rebellio... | 教宗號召討伐騎士團的十字軍：面對騎士團抗命，教宗宣布發起針對條頓騎士團的十字軍 |
| 38 | `crusaders_arrives` | Crusaders arrive in Prussia. | The situation in Prussia has taken a rather unusual turn - not long ago, volunteers sailed to this land to fight pagans ... | 十字軍抵達普魯士：原本前來討伐異教徒的志願十字軍如今轉而面對普魯士新局勢 |
| 39 | `boleslaw_humbles_himself` | Boleslaw Humbles Himself | After Pope Urban IV lifted the curse from Bolesław Rogatka, the robber prince decided to humble himself before Bishop To... | 波列斯瓦夫屈服懺悔：教宗烏爾巴諾四世解除詛咒後，波列斯瓦夫公爵向主教屈膝致歉 |
| 40 | `iceland_union_with_norway` | Iceland Union With Norway | Although Norwegian influence in Iceland had been present since 1220, the King of Norway began to exert stronger pressure... | 冰島與挪威合併：挪威國王加強對冰島施壓，促成《舊約》（Gamli sáttmáli）歸附挪威 |
| 41 | `hungarian_civil_war` | Hungarian Civil War | Seeing the favoritism shown to his sister Anna and her son Bela, Prince Stefan accused his father, King Bela IV, of want... | 匈牙利內戰：王子伊什特萬不滿父王貝拉四世偏愛其妹與外孫，起兵爆發內戰 |
| 42 | `st_jadwiga_canonization` | St Jadwiga Canonization | Known for her great piety, Princess Jadwiga, wife of Silesian Prince Henry the Bearded, was canonized on March 26, 1267,... | 聖雅德維加封聖：西里西亞公爵亨利一世之妻雅德維加於 1267 年獲封為聖人 |
| 43 | `eight_crusade` | Eight Crusade | King Louis IX once again decided to take up the cross and lead a crusade. This time, he planned to begin the journey to ... | 第八次十字軍東征：法王路易九世再度發起十字軍，此次目標轉向突尼斯 |
| 44 | `death_of_louis_ix` | Death of Louis IX | Devastating news. King Louis IX of France is dead. The Tunisian heat, lack of sanitation, and fresh food led to an epide... | 法王路易九世駕崩：突尼斯軍營爆發瘟疫與痢疾，路易九世病逝於軍中 |
| 45 | `end_of_interregnum` | End of Interregnum | After more than 20 years of fighting for power and influence, the Great Interregnum came to an end. Gathered in Regensbu... | 大空位時代結束：諸侯於雷根斯堡集會，結束神聖羅馬帝國長達二十餘年的無主混亂 |
| 46 | `death_of_herkus_monte` | Death of Herkus Monte | The Great Uprising is slowly coming to an end. The Teutonic Knights, aided by reinforcements from the Reich, waged a war... | 赫庫斯·蒙特陣亡：條頓騎士團獲帝國援軍後鎮壓起義，領袖赫庫斯·蒙特被俘處死 |
| 47 | `bohemia_lost_austria` | Bohemia Lost Austria | The electors' predictions proved to be completely wrong. Rudolf Habsburg, crowned King of Germany, energetically set abo... | 波希米亞失去奧地利：新任德意志國王魯道夫·哈布斯堡追討奧地利等帝國領地 |
| 48 | `battle_on_the_marchfeld` | Battle on the Marchfeld | Unable to come to terms with the loss of Austria, King Přemysl Otakar II of Bohemia decided to risk everything and invad... | 杜恩克魯特（馬希菲爾德）戰役：波希米亞國王普熱米斯爾·奧托卡二世孤注一擲入侵奧地利並戰死 |
| 49 | `synod_in_leczyca` | Synod in Leczyca | On January 6, 1285, Archbishop Jakub Świnka of Gniezno convened a synod in Łęczyca, which was attended by bishops from K... | 文奇察宗教會議：1285 年格涅茲諾總主教雅各布·希溫卡召開會議維護波蘭教會與語言自主 |
| 50 | `3rd_mongol_invasion` | 3rd Mongol Invasion | After two invasions of Polish lands, the Mongols are returning once again. Eager for revenge for the destruction of thei... | 第三次蒙古入侵波蘭：蒙古軍為報復波蘭支持羅斯並劫掠財富，再度大舉入侵 |
| 51 | `fall_of_acre` | Fall of Acre | It's over. The last major Crusader stronghold in the Holy Land has fallen. After more than a month of siege, the Mamluk ... | 阿卡陷落：聖地最後一座大型十字軍堡壘遭馬木留克蘇丹國攻陷，十字軍國家徹底覆滅 |
| 52 | `3rd_swedish_crusade` | 3rd Swedish Crusade | Harassed by invasions of pagan Karelians, the Swedes decided to undertake another expedition to Finland in order to expa... | 第三次瑞典十字軍：瑞典為抵禦卡累利阿人入侵並擴張芬蘭領土而再度出征 |
| 53 | `st_louis_canonization` | St Louis Canonization | Considered a model knight and ideal ruler, Louis IX, King of France, was canonized by Pope Boniface VIII on August 4, 12... | 聖路易封聖：法王路易九世於 1297 年獲教宗博義八世封為聖人 |
| 54 | `end_of_arpad_dynasty` | End of Árpád Dynasty | With the death of Hungarian King Andrew III, the Árpád dynasty came to an end. The dynasty, descended from the legendary... | 阿爾帕德王朝絕嗣：匈牙利國王安德烈三世逝世，統治匈牙利數百年的阿爾帕德王朝告終 |
| 55 | `trail_against_templars` | Trial Against Templars | Suffering from financial problems and indebted to the Knights Templar, King Philip IV of France accused the knights of d... | 審判聖殿騎士團：法王腓力四世因財政困窘與欠債，羅織異端罪名指控聖殿騎士團 |
| 56 | `templar_trial_proceeds` | Templar Trial Proceeds | The trial of the Knights Templar continues. The King of France ordered the arrest of all Knights Templar, including thei... | 聖殿騎士團審判推進：法王下令全面逮捕境內所有聖殿騎士團成員與高層 |
| 57 | `teutonic_knights_moves_capital` | Teutonic Knights Move Capital | Influenced by the recent high-profile trial of the Knights Templar in Europe, the Teutonic Order decided to move its cap... | 條頓騎士團遷都：鑑於聖殿騎士團遭整肅，條頓騎士團將總部遷往馬爾堡（Marienburg） |
| 58 | `avignon_papacy` | Avignon Papacy | At the invitation of King Philip IV of France, Pope Clement V, who was French by birth and a personal friend of the king... | 亞維農教廷（阿維尼翁之囚）：法籍教宗克萊孟五世應法王邀請將教廷遷駐亞維農 |
| 59 | `dissolution_of_templars` | Dissolution of Templars | During the General Council of Vienne, Pope Clement V issued the bull Vox in excelso dissolving the Knights Templar. This... | 解散聖殿騎士團：維埃納大公會議期間，教宗克萊孟五世頒布《高處之聲》詔書正式解散騎士團 |
| 60 | `end_of_templars` | End of Templars | On March 18, two years after the dissolution of the Knights Templar, its leaders, headed by Jacques de Molay, were burne... | 聖殿騎士團覆滅：大團長雅克·德·莫萊於巴黎遭火刑處決 |
| 61 | `player_first_huge_cathedral` | Worlds First Huge Cathedral | If there were any lingering doubts as to the power of the church, they were dispelled once the people gazed upon God’s g... | 世界首座巨型大教堂落成：宏偉壯觀的大教堂彰顯教會威望 |
| 62 | `lithuania_conversion` | A New Faith for a New Era | As the roots of the Roman Catholic Church spread throughout Europe, a number of our nobles are now suggesting that Lithu... | 【二擇一】新時代的新信仰（立陶宛）：部分貴族提議立陶宛改宗天主教以順應歐洲局勢 |
| 63 | `lithuania_converts` | A Catholic Lithuania | Christendom rejoices! The mother Church has gained a new sheep to the fold. The people of Lithuania have agreed to put a... | 天主教立陶宛：立陶宛人民同意放棄異教信仰、皈依羅馬天主教 |
| 64 | `prussian_conversion` | A New Faith for a New Era | As the roots of the Roman Catholic Church spread throughout Europe, a number of our nobles are now suggesting that Pruss... | 【二擇一】新時代的新信仰（普魯士）：部分貴族提議普魯士改宗天主教以尋求教廷承認 |
| 65 | `prussians_convertion_done` | A Catholic Prussia | Christendom rejoices! The mother Church has gained a new sheep to the fold. The people of Prussia have agreed to put asi... | 天主教普魯士：普魯士人民同意放棄異教信仰、皈依羅馬天主教 |
| 66 | `teutonic_notification` | The Union of Orders | After a devastating defeat at the Battle of Saule in 1236 during the crusade against the Samogitians and Lithuanians, in... | 騎士團合併背景通知（條頓）：回顧 1236 年紹萊戰役慘敗後寶劍騎士團併入條頓的歷史 |
| 67 | `teutonic_question` | Unification Question | Having suppressed the resistance of the pagan Prussians and gained dominance in Samogitia, we finally have a land connec... | 【二擇一】騎士團合併問題（條頓視角）：打通與利沃尼亞的陸路聯繫後，決定是否合併兩大騎士團 |
| 68 | `teutonics_unites_orders` | Orders Unites | After many hard battles, the Teutonic Order managed to secure a land connection with the Livonian branch of the order. T... | 騎士團正式合併（條頓主導）：條頓騎士團打通陸路並完成與利沃尼亞分部的統一 |
| 69 | `livonian_notification` | The Union of Orders | After a devastating defeat at the Battle of Saule in 1236 during the crusade against the Samogitians and Lithuanians, in... | 騎士團合併背景通知（利沃尼亞）：回顧 1236 年紹萊戰役後兩大騎士團結盟與整合的緣由 |
| 70 | `livonian_question` | Unification Question | Having conquered the neighboring lands, we managed to strengthen our position in the Order to such an extent that we are... | 【二擇一】騎士團合併問題（利沃尼亞視角）：利沃尼亞騎士團實力壯大，決定是否主導與條頓騎士團合併 |
| 71 | `livonia_unites_orders` | Orders Unites. | After many hard battles, the monks of Terra Mariana managed to secure a land connection with the Teutonic Order. Thanks ... | 騎士團正式合併（利沃尼亞主導）：利沃尼亞騎士團打通陸路並完成與條頓騎士團的統一 |
| 72 | `hanseatic_formation` | Hanseatic League Grows | Reports have been received from our traders that the Merchants’ Guilds in the cities of Riga, Visby, Novgorod, Danzig an... | 漢薩同盟崛起：里加、維斯比、諾夫哥羅德、但澤等商會串聯擴張漢薩同盟影響力 |
| 73 | `hanseatic_built_poland` | Hanseatic League Headquarters | Our informants have reported rumours that the Hanseatic League has constructed their headquarters in one of Krakow's cit... | 漢薩同盟總部設立（波蘭/克拉科夫）：漢薩同盟於克拉科夫境內城市建立總部 |
| 74 | `hanseatic_built_poznan` | Hanseatic League Headquarters | Our informants have reported rumours that the Hanseatic League has constructed their headquarters in one of Poznan's cit... | 漢薩同盟總部設立（波茲南）：漢薩同盟於波茲南境內城市建立總部 |
| 75 | `hanseatic_built_masovia` | Hanseatic League Headquarters | Our informants have reported rumours that the Hanseatic League has constructed their headquarters in one of Masovia's ci... | 漢薩同盟總部設立（馬佐夫舍）：漢薩同盟於馬佐夫舍境內城市建立總部 |
| 76 | `hanseatic_built_czersk` | - | - | 漢薩同盟總部設立（切爾斯克）：漢薩同盟於切爾斯克地區建立總部（無標題預留事件） |
| 77 | `hanseatic_built_kujavia` | Hanseatic League Headquarters | Our informants have reported rumours that the Hanseatic League has constructed their headquarters in one of Kuyavia's ci... | 漢薩同盟總部設立（庫亞維）：漢薩同盟於庫亞維境內城市建立總部 |
| 78 | `hanseatic_built_opole` | Hanseatic League Headquarters | Our informants have reported rumours that the Hanseatic League has constructed their headquarters in one of Opole's citi... | 漢薩同盟總部設立（奧波萊）：漢薩同盟於奧波萊境內城市建立總部 |
| 79 | `hanseatic_built_silesia` | Hanseatic League Headquarters | Our informants have reported rumours that the Hanseatic League has constructed their headquarters in one of Silesia's ci... | 漢薩同盟總部設立（西里西亞）：漢薩同盟於西里西亞境內城市建立總部 |
| 80 | `hanseatic_built_kalisz` | Hanseatic League Headquarters | Our informants have reported rumours that the Hanseatic League has constructed their headquarters in one of Kalisz's cit... | 漢薩同盟總部設立（卡利什）：漢薩同盟於卡利什境內城市建立總部 |
| 81 | `hanseatic_built_pomerania` | Hanseatic League Headquarters | Our informants have reported rumours that the Hanseatic League has constructed their headquarters in one of Pomerania's ... | 漢薩同盟總部設立（波美拉尼亞）：漢薩同盟於波美拉尼亞境內城市建立總部 |
| 82 | `hanseatic_built_szczecin` | Hanseatic League Headquarters | Our informants have reported rumours that the Hanseatic League has constructed their headquarters in one of Szczecin's c... | 漢薩同盟總部設立（什切青）：漢薩同盟於什切青境內城市建立總部 |
| 83 | `hanseatic_built_bohemia` | Hanseatic League Headquarters | Our informants have reported rumours that the Hanseatic League has constructed their headquarters in one of Bohemia's ci... | 漢薩同盟總部設立（波希米亞）：漢薩同盟於波希米亞境內城市建立總部 |
| 84 | `hanseatic_built_denmark` | Hanseatic League Headquarters | Our informants have reported rumours that the Hanseatic League has constructed their headquarters in one of Denmark's ci... | 漢薩同盟總部設立（丹麥）：漢薩同盟於丹麥境內城市建立總部 |
| 85 | `hanseatic_built_norway` | Hanseatic League Headquarters | Our informants have reported rumours that the Hanseatic League has constructed their headquarters in one of Norway's cit... | 漢薩同盟總部設立（挪威）：漢薩同盟於挪威境內城市建立總部 |
| 86 | `hanseatic_built_sweden` | Hanseatic League Headquarters | Our informants have reported rumours that the Hanseatic League has constructed their headquarters in one of Sweden's cit... | 漢薩同盟總部設立（瑞典）：漢薩同盟於瑞典境內城市建立總部 |
| 87 | `hanseatic_built_hre` | Hanseatic League Headquarters | Our informants have reported rumours that the Hanseatic League has constructed their headquarters in one of the Holy Rom... | 漢薩同盟總部設立（神聖羅馬帝國）：漢薩同盟於神聖羅馬帝國境內城市建立總部 |
| 88 | `hanseatic_built_brandenburg` | Hanseatic League Headquarters | Our informants have reported rumours that the Hanseatic League has constructed their headquarters in one of Brandenburg'... | 漢薩同盟總部設立（布蘭登堡）：漢薩同盟於布蘭登堡境內城市建立總部 |
| 89 | `hanseatic_built_teutonic` | Hanseatic League Headquarters | Our informants have reported rumours that the Hanseatic League has constructed their headquarters in one of the Teutonic... | 漢薩同盟總部設立（條頓騎士團）：漢薩同盟於條頓騎士團境內城市建立總部 |
| 90 | `hanseatic_built_livonia` | Hanseatic League Headquarters | Our informants have reported rumours that the Hanseatic League has constructed their headquarters in one of Livonia's ci... | 漢薩同盟總部設立（利沃尼亞）：漢薩同盟於利沃尼亞境內城市建立總部 |
| 91 | `hanseatic_built_lithuania` | Hanseatic League Headquarters | Our informants have reported rumours that the Hanseatic League has constructed their headquarters in one of Lithuania's ... | 漢薩同盟總部設立（立陶宛）：漢薩同盟於立陶宛境內城市建立總部 |
| 92 | `hanseatic_built_galicia` | Hanseatic League Headquarters | Our informants have reported rumours that the Hanseatic League has constructed their headquarters in one of Galicia's ci... | 漢薩同盟總部設立（加利西亞）：漢薩同盟於加利西亞境內城市建立總部 |
| 93 | `hanseatic_built_polock` | Hanseatic League Headquarters | Our informants have reported rumours that the Hanseatic League has constructed their headquarters in one of Polock's cit... | 漢薩同盟總部設立（波洛茨克）：漢薩同盟於波洛茨克境內城市建立總部 |
| 94 | `hanseatic_built_novgorod` | Hanseatic League Headquarters | Our informants have reported rumours that the Hanseatic League has constructed their headquarters in one of Novgorod's c... | 漢薩同盟總部設立（諾夫哥羅德）：漢薩同盟於諾夫哥羅德境內城市建立總部 |
| 95 | `hanseatic_built_pereyaslav` | Hanseatic League Headquarters | Our informants have reported rumours that the Hanseatic League has constructed their headquarters in one of Pereyaslav's... | 漢薩同盟總部設立（佩列亞斯拉夫）：漢薩同盟於佩列亞斯拉夫境內城市建立總部 |
| 96 | `hanseatic_built_turov` | Hanseatic League Headquarters | Our informants have reported rumours that the Hanseatic League has constructed their headquarters in one of Turov's citi... | 漢薩同盟總部設立（圖羅夫）：漢薩同盟於圖羅夫境內城市建立總部 |
| 97 | `hanseatic_built_chernigov` | Hanseatic League Headquarters | Our informants have reported rumours that the Hanseatic League has constructed their headquarters in one of Chernigov's ... | 漢薩同盟總部設立（切爾尼戈夫）：漢薩同盟於切爾尼戈夫境內城市建立總部 |
| 98 | `hanseatic_built_smolensk` | Hanseatic League Headquarters | Our informants have reported rumours that the Hanseatic League has constructed their headquarters in one of Smolensk's c... | 漢薩同盟總部設立（斯摩棱斯克）：漢薩同盟於斯摩棱斯克境內城市建立總部 |
| 99 | `hanseatic_built_riazan` | Hanseatic League Headquarters | Our informants have reported rumours that the Hanseatic League has constructed their headquarters in one of Riazan's cit... | 漢薩同盟總部設立（梁贊）：漢薩同盟於梁贊境內城市建立總部 |
| 100 | `hanseatic_built_vladimir` | Hanseatic League Headquarters | Our informants have reported rumours that the Hanseatic League has constructed their headquarters in one of Vladimir's c... | 漢薩同盟總部設立（弗拉基米爾）：漢薩同盟於弗拉基米爾境內城市建立總部 |
| 101 | `hanseatic_destroyed` | Hanseatic League Sabotaged? | Whether by an act of fate or deliberate intent the Hanseatic League Headquarters no longer stands!  We must take the ini... | 漢薩同盟總部遭毀：漢薩同盟總部建築不復存在，商會勢力受挫 |
