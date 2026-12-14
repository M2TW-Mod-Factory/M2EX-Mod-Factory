# dlv_ext@6.2 二擇一腳本與全部事件整理

- **主腳本**: `data/world/maps/campaign/imperial_campaign/campaign_script.txt`
- **編年史事件檔**: `data/world/maps/campaign/imperial_campaign/descr_events.txt`
- **Lua / Squirrel 腳本數**: 0

---

## 1. 二擇一選項腳本（`historic_event <id> true`，共 25 個）

| 事件 ID | 遊戲內標題 (`TITLE`) | 觸發條件與分支效果 | 遊戲內說明 (`BODY` 節錄) | 中文說明 |
| :--- | :--- | :--- | :--- | :--- |
| `garrison` | Foreign Garrison? | `monitor_event PreFactionTurnStart FactionIsLocal` / `console_command add_money -40000`; `historic_event introduction`<br>**Accept**: `[('aztecs_start', '1'), ('byzantium_start', '1'), ('denmark_start', '1')]` / **Decline**: `[]` |   Foreigners are bad in protecting their regional capitals with sufficient numbers. So this script will spawn additional men if you siege or assault a foreign r... | 是否啟用外國駐軍腳本（圍攻外國首府時自動增援守軍） |
| `aimoney` | Foreigner Money support activated? | `monitor_event PreFactionTurnStart FactionIsLocal` / `console_command add_money -40000`; `historic_event introduction` |   Foreigners are bad in economics. They will soon plunge into debt and higher development could stop. So this Deus lo Vult script gives additional money to smal... | 是否啟用 AI 外國勢力金錢補助（避免小型勢力破產停滯） |
| `field_costs` | Field Costs? | `monitor_event PreFactionTurnStart FactionIsLocal` / `console_command add_money -40000`; `historic_event introduction`<br>**Accept**: `[('field_cost', '500'), ('field_cost', '500'), ('field_cost', '1000')]` / **Decline**: `[]` |   Your underlings, armies, leaders, spies, assassins and priests cost additionaly support money in enemy lands. Sieging a region's capital (or castle, or fort) ... | 是否啟用野戰與境外人員額外維護費（隨規模收取軍費） |
| `settlement_costs` | Settlement and Region Costs | `monitor_event PreFactionTurnStart FactionIsLocal` / `console_command add_money -40000`; `historic_event introduction`<br>**Accept**: `[('settlement_cost', '100'), ('settlement_cost', '100'), ('settlement_cost', '200')]` / **Decline**: `[]` |   Maintenance and repairing your settlements, castles and fortifications in regions cost extra money. You need to pay the architects, the craftsmen and the used... | 是否啟用聚落與城堡維護／修繕額外費用 |
| `points` | Point System activated? | `monitor_event PreFactionTurnStart FactionIsLocal` / `console_command add_money -40000`; `historic_event introduction`<br>**Accept**: `[('civil_war', '3'), ('gov_points', '0'), ('mil_points', '0')]` / **Decline**: `[('civil_war', '3'), ('gov_points', '120'), ('mil_points', '100')]` |   Depending on your actions as a governor and a general you can collect governor and military points. Certain point levels are required to upgrade your regional... | 是否啟用政務點數與軍事點數系統（影響高階建築解鎖） |
| `recruitlimit` | Recruitement Limitation System activated? | `monitor_event PreFactionTurnStart FactionIsLocal` / `console_command add_money -40000`; `historic_event introduction`<br>**Accept**: `[('unitlimit', '-1'), ('unitlimit', '-1'), ('unitlimit', '-1')]` / **Decline**: `[]` |   Your realm's population can only support so many units. Once that limit has been reached you can't recruit anymore units until your sovereignty grows or expan... | 是否啟用徵兵上限系統（依勢力人口與領土限制總兵力） |
| `recruitlevel` | Character based Recruitement or Construction System activated? | `monitor_event PreFactionTurnStart FactionIsLocal` / `console_command add_money -40000`; `historic_event introduction`<br>**Accept**: `[('aztecs_start', '1'), ('byzantium_start', '1'), ('denmark_start', '1')]` / **Decline**: `[]` |   Any buildings can only be constructed if you have a character (general or governor) in your settlement. | 是否啟用將領／總督駐守限制（需有角色駐城方可建造建築） |
| `relations` | Faction Standings | `monitor_event PreFactionTurnStart FactionIsLocal` / `console_command add_money -40000`; `historic_event introduction`<br>**Accept**: `[('aztecs_start', '1'), ('byzantium_start', '1'), ('denmark_start', '1')]` / **Decline**: `[]` | Do you want the standard DLV Faction Standings ? | 是否套用 DLV 預設勢力初始外交關係 |
| `playstyle` | Foreign Behavior | `monitor_event PreFactionTurnStart FactionIsLocal` / `console_command add_money -40000`; `historic_event introduction`<br>**Accept**: `[('playstyle_decided', '1'), ('playstyle_decided', '1'), ('unitlimit', '10')]` / **Decline**: `[]` |   Some people like playing the turtle (Standard Deus lo Vult) style: building their empire slowly in a 'Civ' like manner. Others want Total War from the beginni... | 選擇 AI 外國行為模式（標準慢節奏發展或開局全面戰爭） |
| `ask_crown_duty` | Change Crown duty ? | `monitor_event FinancesPanelOpen` / `if I_CompareCounter finance_open < 1`; `if I_CompareCounter field_cost <= 500`<br>**Accept**: `[('crown_duty_decided', '0'), ('crown_duty_decided', '0'), ('loan_paid', '1')]` / **Decline**: `[('crown_duty_decided', '0'), ('crown_duty_decided', '0'), ('loan_paid', '1')]` |    Do you want continue the Crown duty, so you can collect money from your nobles ? | 是否繼續徵收王室稅（向貴族徵稅以增加國庫收入） |
| `investor` | Invest 10000 Florin? | `monitor_event FinancesPanelOpen` / `if I_CompareCounter finance_open < 1`; `if I_CompareCounter field_cost <= 500`<br>**Accept**: `[('investor_possible', '1'), ('investment', '1'), ('investor_possible', '0')]` / **Decline**: `[]` | You can invest 10000 Florin! | 是否投資 10,000 弗羅林至銀行／投資人帳戶 |
| `selling` | Want to sell your whole deposit? | `monitor_event FinancesPanelOpen` / `if I_CompareCounter finance_open < 1`; `if I_CompareCounter field_cost <= 500`<br>**Accept**: `[('investor_possible', '1'), ('investment', '1'), ('investor_possible', '0')]` / **Decline**: `[]` | You can sell your whole deposit! | 是否全數贖回／賣出目前銀行投資存款 |
| `ask_loan` | Want a loan of 10000 Florin? | `monitor_event FinancesPanelOpen` / `if I_CompareCounter finance_open < 1`; `if I_CompareCounter field_cost <= 500`<br>**Accept**: `[('loan_possible', '1'), ('loan', '1'), ('gov_points', '-1')]` / **Decline**: `[]` | You get a loan of 10000 Florin! | 是否向銀行借款 10,000 弗羅林（會扣減政務點數） |
| `paying` | Want to pay your whole credit? | `monitor_event FinancesPanelOpen` / `if I_CompareCounter finance_open < 1`; `if I_CompareCounter field_cost <= 500`<br>**Accept**: `[('loan_possible', '1'), ('loan', '1'), ('gov_points', '-1')]` / **Decline**: `[]` | You can pay your whole credit! | 是否一次償還全部銀行貸款 |
| `royal_hunt` | Royal Hunt | `monitor_event FactionTurnStart FactionIsLocal` / `and FactionBuildingExists >= knights_stables`; `and RandomPercent < 5`<br>**Accept**: `[('mil_points', '1'), ('hunt_decided', '0')]` / **Decline**: `[]` | Your Sovereign and the most important nobles of your lands would like to gather in the wild to enjoy hunting, exercise their combat skills and show off their co... | 是否舉辦皇家狩獵（消耗經費，可獲軍事點數與貴族好感） |
| `royal_tournament` | Royal Tournament | `monitor_event FactionTurnStart FactionIsLocal` / `and FactionBuildingExists >= barons_stables`; `and RandomPercent < 5`<br>**Accept**: `[('mil_points', '1'), ('tournament_decided', '0')]` / **Decline**: `[]` | Heralds of your faction can call nobles from all around the World to gather at the Great Tournament that can take place under your Faction Insignia. The effects... | 是否舉辦皇家比武大會（可獲軍事點數並展現國威） |
| `trade_fair` | The Great Trade Fair | `monitor_event FactionTurnStart FactionIsLocal` / `and FactionBuildingExists >= fairground`; `and RandomPercent < 5`<br>**Accept**: `[('gov_points', '1'), ('fair_decided', '0')]` / **Decline**: `[]` | Your Faction Leader would like to finance a great trade fair in one of the city that he rules. It will attract traders from all the known world helping to boost... | 是否資助舉辦大型貿易集市（可獲政務點數並促進商業） |
| `holy_council` | Holy Council | `monitor_event FactionTurnStart FactionIsLocal` / `and FactionReligion catholic`; `and FactionBuildingExists >= abbey`<br>**Accept**: `[('council_decided', '0')]` / **Decline**: `[]` | Your priests are asking you to organize a holy council in the capital to enforce faith and religion. The effects will be effective in a certain radius around yo... | 是否於首都召開宗教會議（強化天主教信仰與宗教影響力） |
| `royal_banquet` | The Great Banquet | `monitor_event FactionTurnStart FactionIsLocal` / `and FactionBuildingExists >= town_hall`; `and RandomPercent < 5`<br>**Accept**: `[('banquet_decided', '0')]` / **Decline**: `[]` | A great banquet can take place in your capital and all the nobles living nearby would gladly like to participate to it, praising their leader for his generosity... | 是否於首都舉辦皇家盛宴（凝聚貴族忠誠與聲望） |
| `royal_justice` | The Great Court of Justice | `monitor_event FactionTurnStart FactionIsLocal` / `and FactionBuildingExists >= council_chambers`; `and RandomPercent < 5`<br>**Accept**: `[('gov_points', '1'), ('justice_decided', '0')]` / **Decline**: `[]` | Your Faction Leader called the Great Court of Justice to settle down all the quarrels existing between the subjects of his lands. The effects will be effective ... | 是否召開皇家大審判庭（仲裁領地紛爭，可獲政務點數） |
| `gambler` | Let's gamble! | `monitor_event FactionTurnStart FactionIsLocal` / `and FactionBuildingExists >= tavern`; `and RandomPercent < 5`<br>**Accept**: `[('gov_points', '-2'), ('game_decided', '0')]` / **Decline**: `[]` | Sire, take a seat in this nice tavern and play a round quek with me. Just toss a some pieces onto a checkerboard and bet on whether they land on white or black.... | 是否在酒館參與賭博（押注 5,000 弗羅林，會扣減政務點數） |
| `dungeon` | Decide my Lord! | `monitor_event CharacterSelected CharacterIsLocal` / `and not IsFactionLeader`; `and Trait Disobedient >= 1`<br>**Accept**: `[('dungeon_decided', '1'), ('gov_points', '-1'), ('dungeon_decided', '0')]` / **Decline**: `[('dungeon_decided', '1'), ('gov_points', '-1'), ('dungeon_decided', '0')]` | Today an despicable subject has been brought before this Royal Justice! Decide what you want to do with this rebel: dungeon or pardon! | 處置不服從的叛逆臣民：選擇關入地牢或予以赦免 |
| `retire` | Retire this general? | `monitor_event CharacterSelected CharacterIsLocal` / `and not IsFactionLeader`; `and Trait Not_Retired < 1`<br>**Accept**: `[('retire_decided', '1'), ('retire_decided', '0'), ('retire_decided', '0')]` / **Decline**: `[('retire_decided', '1'), ('retire_decided', '0'), ('retire_decided', '0')]` | Today a loyal General in retirement age has arrived in our Town Hall! Decide what you want to do with this honorable general: allow his retirement or deny it! Y... | 處置屆齡（60 歲）的老將軍：選擇准予榮退或繼續留任 |
| `draft` | The War Draft! | `monitor_event FactionWarDeclared FactionIsLocal` / `and not TargetFactionType slave`; `and I_CompareCounter unitlimit >= 10`<br>**Accept**: `[('unitlimit', '-10'), ('mil_points', '1'), ('gov_points', '-1')]` / **Decline**: `[]` | You have decided to attack an enemy (except the slaves) or an enemy (except the slaves) has decided to attack yourself. Your Warminister asks you if you want to... | 開戰時是否啟動戰時徵召（消耗兵力上限換取軍事點數，扣政務點數） |
| `mercenary_trader` | Offer from a Mercenary Trader | `monitor_event FactionTurnStart FactionIsLocal` / `and FactionBuildingExists >= camp`; `and I_CompareCounter camp_turn = 0`<br>**Accept**: `[('camp_decided', '0'), ('camp_turn', '-2')]` / **Decline**: `[]` | Offer from a Mercenary Trader. | 是否接受傭兵商人的招募／交易提議 |

---

## 2. `descr_events.txt` 編年史固定事件（共 96 條）

| 事件 ID | 參數（年份/圖片） | 遊戲內標題 (`TITLE`) | 中文說明 |
| :--- | :--- | :--- | :--- |
| `tokus_hanseatic_league` | `` | Hanseatic League Founded | 歷史事件：漢薩同盟成立（促進北歐與波羅的海商業貿易） |
| `heretic_cathars` | `` | The Cathar Heresy Spreads! | 宗教事件：清潔派（卡特里派）異端思想在歐洲擴散 |
| `tokus_third_lateran_council` | `` | Third Lateran Council | 歷史事件：第三次拉特朗大公會議召開 |
| `first_magnetic_compass` | `` | Scientific Breakthrough | 科技突破：磁羅盤問世（提升航海與海軍能力） |
| `tokus_start_inquisition` | `` | The First Inquisitions | 歷史事件：異端裁判所（宗教裁判）正式設立 |
| `maimonides_perplexed` | `` | Guide to the Perplexed | 文化事件：邁蒙尼德著成《迷途指津》（Guide for the Perplexed） |
| `heretic_cathars` | `` | The Cathar Heresy Spreads! | 宗教事件：清潔派（卡特里派）異端思想在歐洲擴散 |
| `first_wheelbarrow` | `` | A Boon for Builders | 科技突破：單輪手推車普及（提升建築與工程效率） |
| `science_maths_zero_europe` | `` | The Hero of Zero | 科技突破：阿拉伯數字與「零」的概念傳入歐洲 |
| `heretic_cathars` | `` | The Cathar Heresy Spreads! | 宗教事件：清潔派（卡特里派）異端思想在歐洲擴散 |
| `tokus_albigensian_crusade` | `` | Albigensian Crusade | 歷史事件：阿爾比十字軍東征（討伐法國南部清潔派異端） |
| `mongols_invasion_warn` | `` | A New Threat! | 軍事預警：蒙古大軍西征逼近的威脅警告 |
| `tokus_children_crusade` | `` | Children's Crusade | 歷史事件：兒童十字軍運動 |
| `tokus_magna_carta` | `` | Magna Carta | 歷史事件：英格蘭簽署《大憲章》（Magna Carta） |
| `tokus_fourth_lateran_council` | `` | Fourth Lateran Council | 歷史事件：第四次拉特朗大公會議召開 |
| `tokus_dominican_order` | `` | Pope Recognizes Dominicans | 宗教事件：教宗正式承認道明會（多明我會） |
| `tokus_franciscan_order` | `` | The Franciscan Order | 宗教事件：方濟各會（聖方濟各修會）創立 |
| `scholar_of_the_classics` | `` | Scholar of the Classics | 文化事件：古典學術復興學者活躍 |
| `opus_maius` | `` | Opus Maius | 科學事件：羅吉爾·培根完成《大著作》（Opus Maius） |
| `america_invasion` | `` | Americas Colonization | 地理事件：美洲殖民與新大陸探險時代開啟 |
| `bonaventure_of_the_franciscans` | `` | Bonaventure of the Franciscans | 宗教／文化事件：方濟各會神學家文德（聖波拿文圖拉）事蹟 |
| `a_most_miraculous_skull` | `` | A Most Miraculous Skull | 宗教事件：發現奇蹟聖髑頭骨（引發朝聖熱潮） |
| `tokus_university_of_paris` | `` | University of Paris | 文化事件：巴黎大學成立／獲得特許地位 |
| `tokus_provisions_of_oxford` | `` | Provisions of Oxford | 歷史事件：英格蘭頒布《牛津條例》（Provisions of Oxford） |
| `a_most_learned_priest` | `` | A Most Learned Priest | 文化事件：博學教士聞名於世 |
| `tokus_dante_alighieri` | `` | Dante Alighieri is Born | 文化事件：義大利詩人但丁·阿利吉耶里誕生 |
| `tokus_florentine_giotto` | `` | Florentine Giotto | 藝術事件：佛羅倫斯畫家喬托（文藝復興先驅）崛起 |
| `tokus_start_habsburg` | `` | The Habsburg Dynasty | 歷史事件：哈布斯堡王朝興起 |
| `tokus_summa_theologiae` | `` | Summa Theologiae | 神學事件：托馬斯·阿奎那著成《神學大全》 |
| `marco_polo` | `` | Marco Polo's Tales | 地理事件：馬可·波羅東方遊記見聞傳播 |
| `gunpowder_discovered` | `` | A Deadly New Weapon! | 科技突破：火藥武器問世（改變攻城與野戰格局） |
| `first_mechanical_clock` | `` | Time Machine Made | 科技突破：機械鐘錶發明 |
| `tokus_banking_houses` | `` | Banking Houses | 經濟事件：歐洲大型銀行家族與金融商號興起 |
| `america_invasion` | `` | Americas Colonization | 地理事件：美洲殖民與新大陸探險時代開啟 |
| `first_eyeglasses` | `` | Lucid Visions | 科技突破：眼鏡發明（改善閱讀與學術研究） |
| `tokus_privilegio_de_la_union` | `` | Privilegio de la Union | 歷史事件：阿拉貢《聯合特權憲章》頒布 |
| `tokus_great_thinker` | `` | Great Thinker | 文化事件：偉大思想家出現，推動學術思潮 |
| `tokus_the_everlasting_league` | `` | The Everlasting League | 歷史事件：瑞士《永久同盟》（瑞士聯邦起源）成立 |
| `tokus_the_divine_comedy` | `` | The Divine Comedy | 文化事件：但丁完成史詩《神曲》 |
| `tokus_a_traveller_returned` | `` | A Traveller Returned! | 地理事件：遠行旅人自東方歸來（帶回異域見聞） |
| `tokus_estates_general` | `` | Estates General | 歷史事件：法國召開三級會議（Estates General） |
| `tokus_babylonian_captivity` | `` | Babylonian Captivity | 宗教事件：教廷「巴比倫之囚」（亞維農教廷時期開始） |
| `tokus_relic_of_christ_found` | `` | Relic of Christ Found | 宗教事件：據稱發現基督聖物 |
| `tokus_hound_of_god_accused` | `` | Hound of God Accused | 宗教事件：教士遭控異端／瀆職審判 |
| `tokus_end_knights_templar` | `` | Purge of the Templars | 歷史事件：聖殿騎士團遭法王腓力四世清洗解散 |
| `tokus_ockhams_razor` | `` | Ockham's Razor | 哲學事件：奧卡姆的威廉提出「奧卡姆剃刀」原則 |
| `football_banned` | `` | Football Denounced | 社會事件：中世紀粗暴足球運動遭當局明令禁止 |
| `tokus_great_famine` | `` | Great Famine | 災難事件：1315–1317 年歐洲大饑荒 |
| `tokus_master_eckart` | `` | Master Eckhart | 神學事件：德國神秘主義神學家艾克哈特大師傳道 |
| `tokus_end_capetian_dynasty` | `` | Capetian Dynasty dies | 歷史事件：法國卡佩王朝直系絕嗣 |
| `tokus_buridans_ass` | `` | Buridan's Ass | 哲學事件：讓·布里丹提出「布里丹之驢」悖論 |
| `first_sawmill` | `` | The Forest is Conquered! | 科技突破：水力鋸木廠發明（加速木材加工與造船） |
| `tokus_birth_john_wyclif` | `` | John Wyclif is born | 宗教事件：宗教改革先驅約翰·威克里夫誕生 |
| `first_public_clock` | `` | Time for Everyone | 科技突破：首座公共鐘樓問世（標準化城市時間） |
| `science_weather_forecast` | `` | Bold Predictions | 科學事件：早期氣象預測與天文曆法觀測發展 |
| `tokus_hundreds_year_war` | `` | Hundred Years' War | 歷史事件：英法百年戰爭爆發 |
| `tokus_pope_clement` | `` | Pope Clement VI | 宗教事件：教宗克萊孟六世即位 |
| `tokus_gods_judgement_on_the_world` | `` | God's Judgement on the World | 災難事件：天災頻仍被視為「上帝對世人的審判」 |
| `tokus_black_death` | `` | Black Death, Religious flagellation, William of Ockham | 災難事件：黑死病大瘟疫爆發（伴隨苦修派運動與社會劇變） |
| `tokus_decameron` | `` | Decameron | 文學事件：薄伽丘著成《十日談》 |
| `first_blast_furnace` | `` | Man-made Inferno! | 科技突破：高爐煉鐵技術問世（大幅提升金屬產量） |
| `tokus_rime_sparse` | `` | Rime Sparse | 文學事件：彼特拉克發表抒情詩集《歌集》（Rime Sparse） |
| `tokus_church_hierarchy_vilified` | `` | Church Hierarchy Vilified | 宗教事件：教會高層腐敗遭民間與學者公開抨擊 |
| `tokus_the_golden_bull` | `` | The Golden Bull | 歷史事件：神聖羅馬帝國頒布《金璽詔書》 |
| `tokus_battle_poitiers` | `` | Battle of Poitiers | 歷史事件：百年戰爭普瓦捷戰役（法王約翰二世被俘） |
| `tokus_jaquerie` | `` | Jacquerie Revolt | 社會事件：法國札克雷農民起義 |
| `tokus_the_garments_of_christ` | `` | The Garments of Christ | 宗教事件：聖衣聖髑相關宗教事件 |
| `tokus_naturalistic_painting` | `` | Naturalistic Painting | 藝術事件：寫實自然主義繪畫風格興起 |
| `grote_mandenke` | `` | The Great Drowning of Men | 災難事件：北海「大溺水」風暴潮（吞沒大片沿岸土地） |
| `tokus_welltravelled_judge` | `` | Well-travelled Judge | 地理／文化事件：伊本·白圖泰等遊歷四方的法學家見聞 |
| `tokus_the_diwan` | `` | The Diwan | 文學事件：波斯詩集《詩篇》（The Diwan）傳世 |
| `tokus_mystic_visions` | `` | Mystic Visions | 宗教事件：神秘主義宗教異象與啟示錄傳說 |
| `tokus_troublemaking_priest` | `` | Troublemaking Priest | 宗教事件：激進教士煽動社會不滿 |
| `tokus_great_schism` | `` | Great Papal Schism | 宗教事件：天主教會大分裂（羅馬與亞維農教宗並立） |
| `tokus_the_canterbury_tales` | `` | The Canterbury Tales | 文學事件：喬叟著成《坎特伯雷故事集》 |
| `tokus_english_peasants_revolt` | `` | English Peasants' Revolt | 歷史事件：1381 年英格蘭農民起義（瓦特·泰勒起義） |
| `tokus_heidelberg_university` | `` | Heidelberg, the first German university | 文化事件：海德堡大學（德國最古老大學）創立 |
| `tokus_lollards_gather_strength` | `` | Lollards Gather Strength | 宗教事件：羅拉德派（威克里夫追隨者）勢力壯大 |
| `tokus_froissarts_chronicles` | `` | Froissart's Chronicles | 史學事件：讓·傅華薩完成《傅華薩編年史》 |
| `tokus_jewish_pogroms` | `` | Anti-Jewish riots | 社會事件：歐洲多地爆發反猶太人暴動 |
| `tokus_muzza_rebellions` | `` | Muzzafaraid Rebellion | 歷史事件：波斯／中東地區穆札法爾王朝相關叛亂 |
| `tokus_plato_and_homer_translated` | `` | Plato and Homer Translated | 文化事件：柏拉圖與荷馬著作被譯為拉丁文（人文主義興起） |
| `tokus_death_penalty` | `` | Death Penalty | 法律事件：死刑制度與司法嚴刑化討論 |
| `first_piano` | `` | Portable Pipe Organ? | 文化／科技事件：早期鍵盤管風琴／古鋼琴樂器問世 |
| `tokus_wyclifism` | `` | Bohemian Wyclifism | 宗教事件：波希米亞威克里夫派思想（胡斯運動前驅）興起 |
| `tokus_medici` | `` | Rise of Italien City States | 歷史事件：義大利城邦與麥第奇家族崛起 |
| `world_is_round` | `` | The World is Round | 地理／科學事件：地圓說獲得更多學者支持與實證 |
| `tokus_the_true_cross_found` | `` | The True Cross Found | 宗教事件：真十字架聖物尋獲傳說 |
| `first_oil_painting` | `` | Pioneer of Paint | 藝術突破：油畫技法革新（色彩與耐久度大幅提升） |
| `tokus_a_long_voyage_south` | `` | A Long Voyage South | 地理事件：向南遠航探索非洲西岸（大航海時代前奏） |
| `tokus_the_princely_merchant` | `` | The Princely Merchant | 經濟／社會事件：富可敵國的商人貴族崛起 |
| `science_de_docta_ignorantia` | `` | Of Learned Ignorance | 哲學／科學事件：庫薩的尼古拉著成《論有學識的無知》 |
| `first_printing_press` | `` | The Mechanical Scribe! | 科技突破：古騰堡活字印刷術問世（知識傳播革命） |
| `malleus_maleficarum` | `` | The Hammer of Witches' | 社會／宗教事件：《女巫之槌》（Malleus Maleficarum）出版，獵巫加劇 |
| `science_da_vinci_ornithopter` | `` | Machines that Fly? | 科學事件：達文西設計撲翼機（飛行機械構想） |
| `first_watch` | `` | Portable Clock | 科技突破：懷錶（可攜式時鐘）發明 |

---

## 3. `campaign_script.txt` 全部 `historic_event` 清單（共 1148 個不重複 ID）

| # | 事件 ID | 遊戲內標題 (`TITLE`) | 說明節錄 (`BODY`) | 中文說明 |
| ---: | :--- | :--- | :--- | :--- |
| 1 | `introduction` | Welcome to Deus lo Vult | Deus lo vult welcomes you for an intriguing journey into the medieval world. Read the handbook carefully to get more inf... | DLV 6.2 模組開局歡迎與玩法說明 |
| 2 | `garrison` | Foreign Garrison? |   Foreigners are bad in protecting their regional capitals with sufficient numbers. So this script will spawn additional... | 是否啟用外國駐軍腳本（圍攻外國首府時自動增援守軍） |
| 3 | `aimoney` | Foreigner Money support activated? |   Foreigners are bad in economics. They will soon plunge into debt and higher development could stop. So this Deus lo Vu... | 是否啟用 AI 外國勢力金錢補助（避免小型勢力破產停滯） |
| 4 | `field_costs` | Field Costs? |   Your underlings, armies, leaders, spies, assassins and priests cost additionaly support money in enemy lands. Sieging ... | 是否啟用野戰與境外人員額外維護費（隨規模收取軍費） |
| 5 | `settlement_costs` | Settlement and Region Costs |   Maintenance and repairing your settlements, castles and fortifications in regions cost extra money. You need to pay th... | 是否啟用聚落與城堡維護／修繕額外費用 |
| 6 | `points` | Point System activated? |   Depending on your actions as a governor and a general you can collect governor and military points. Certain point leve... | 是否啟用政務點數與軍事點數系統（影響高階建築解鎖） |
| 7 | `recruitlimit` | Recruitement Limitation System activated? |   Your realm's population can only support so many units. Once that limit has been reached you can't recruit anymore uni... | 是否啟用徵兵上限系統（依勢力人口與領土限制總兵力） |
| 8 | `recruitlevel` | Character based Recruitement or Construction System activated? |   Any buildings can only be constructed if you have a character (general or governor) in your settlement. | 是否啟用將領／總督駐守限制（需有角色駐城方可建造建築） |
| 9 | `relations` | Faction Standings | Do you want the standard DLV Faction Standings ? | 是否套用 DLV 預設勢力初始外交關係 |
| 10 | `playstyle` | Foreign Behavior |   Some people like playing the turtle (Standard Deus lo Vult) style: building their empire slowly in a 'Civ' like manner... | 選擇 AI 外國行為模式（標準慢節奏發展或開局全面戰爭） |
| 11 | `field_cost_500` | Field Costs | The actual Field Costs are _500 | 野戰與境外人員維護費通知（目前為 500） |
| 12 | `field_cost_1000` | Field Costs | The actual Field Costs are _1000 | 野戰與境外人員維護費通知（目前為 1000） |
| 13 | `field_cost_1500` | Field Costs | The actual Field Costs are _1500 | 野戰與境外人員維護費通知（目前為 1500） |
| 14 | `field_cost_2000` | Field Costs | The actual Field Costs are _2000 | 野戰與境外人員維護費通知（目前為 2000） |
| 15 | `field_cost_2500` | Field Costs | The actual Field Costs are _2500 | 野戰與境外人員維護費通知（目前為 2500） |
| 16 | `field_cost_3000` | Field Costs | The actual Field Costs are _3000 | 野戰與境外人員維護費通知（目前為 3000） |
| 17 | `field_cost_3500` | Field Costs | The actual Field Costs are _3500 | 野戰與境外人員維護費通知（目前為 3500） |
| 18 | `field_cost_4000` | Field Costs | The actual Field Costs are _4000 | 野戰與境外人員維護費通知（目前為 4000） |
| 19 | `field_cost_4500` | Field Costs | The actual Field Costs are _4500 | 野戰與境外人員維護費通知（目前為 4500） |
| 20 | `field_cost_5000` | Field Costs | The actual Field Costs are _5000 | 野戰與境外人員維護費通知（目前為 5000） |
| 21 | `field_cost_5500` | Field Costs | The actual Field Costs are _5500 | 野戰與境外人員維護費通知（目前為 5500） |
| 22 | `field_cost_6000` | Field Costs | The actual Field Costs are _6000 | 野戰與境外人員維護費通知（目前為 6000） |
| 23 | `field_cost_6500` | Field Costs | The actual Field Costs are _6500 | 野戰與境外人員維護費通知（目前為 6500） |
| 24 | `field_cost_7000` | Field Costs | The actual Field Costs are _7000 | 野戰與境外人員維護費通知（目前為 7000） |
| 25 | `field_cost_7500` | Field Costs | The actual Field Costs are _7500 | 野戰與境外人員維護費通知（目前為 7500） |
| 26 | `field_cost_8000` | Field Costs | The actual Field Costs are _8000 | 野戰與境外人員維護費通知（目前為 8000） |
| 27 | `field_cost_8500` | Field Costs | The actual Field Costs are _8500 | 野戰與境外人員維護費通知（目前為 8500） |
| 28 | `field_cost_9000` | Field Costs | The actual Field Costs are _9000 | 野戰與境外人員維護費通知（目前為 9000） |
| 29 | `field_cost_9500` | Field Costs | The actual Field Costs are _9500 | 野戰與境外人員維護費通知（目前為 9500） |
| 30 | `field_cost_10000` | Field Costs | The actual Field Costs are _10000 | 野戰與境外人員維護費通知（目前為 10000） |
| 31 | `field_cost_10500` | Field Costs | The actual Field Costs are _10500 | 野戰與境外人員維護費通知（目前為 10500） |
| 32 | `field_cost_11000` | Field Costs | The actual Field Costs are _11000 | 野戰與境外人員維護費通知（目前為 11000） |
| 33 | `field_cost_11500` | Field Costs | The actual Field Costs are _11500 | 野戰與境外人員維護費通知（目前為 11500） |
| 34 | `field_cost_12000` | Field Costs | The actual Field Costs are _12000 | 野戰與境外人員維護費通知（目前為 12000） |
| 35 | `field_cost_12500` | Field Costs | The actual Field Costs are _12500 | 野戰與境外人員維護費通知（目前為 12500） |
| 36 | `field_cost_13000` | Field Costs | The actual Field Costs are _13000 | 野戰與境外人員維護費通知（目前為 13000） |
| 37 | `field_cost_13500` | Field Costs | The actual Field Costs are _13500 | 野戰與境外人員維護費通知（目前為 13500） |
| 38 | `field_cost_14000` | Field Costs | The actual Field Costs are _14000 | 野戰與境外人員維護費通知（目前為 14000） |
| 39 | `field_cost_14500` | Field Costs | The actual Field Costs are _14500 | 野戰與境外人員維護費通知（目前為 14500） |
| 40 | `field_cost_15000` | Field Costs | The actual Field Costs are _15000 | 野戰與境外人員維護費通知（目前為 15000） |
| 41 | `field_cost_15500` | Field Costs | The actual Field Costs are _15500 | 野戰與境外人員維護費通知（目前為 15500） |
| 42 | `field_cost_16000` | Field Costs | The actual Field Costs are _16000 | 野戰與境外人員維護費通知（目前為 16000） |
| 43 | `field_cost_16500` | Field Costs | The actual Field Costs are _16500 | 野戰與境外人員維護費通知（目前為 16500） |
| 44 | `field_cost_17000` | Field Costs | The actual Field Costs are _17000 | 野戰與境外人員維護費通知（目前為 17000） |
| 45 | `field_cost_17500` | Field Costs | The actual Field Costs are _17500 | 野戰與境外人員維護費通知（目前為 17500） |
| 46 | `field_cost_18000` | Field Costs | The actual Field Costs are _18000 | 野戰與境外人員維護費通知（目前為 18000） |
| 47 | `field_cost_18500` | Field Costs | The actual Field Costs are _18500 | 野戰與境外人員維護費通知（目前為 18500） |
| 48 | `field_cost_19000` | Field Costs | The actual Field Costs are _19000 | 野戰與境外人員維護費通知（目前為 19000） |
| 49 | `field_cost_19500` | Field Costs | The actual Field Costs are _19500 | 野戰與境外人員維護費通知（目前為 19500） |
| 50 | `field_cost_20000` | Field Costs | The actual Field Costs are _20000 | 野戰與境外人員維護費通知（目前為 20000） |
| 51 | `field_cost_20500` | Field Costs | The actual Field Costs are _20500 | 野戰與境外人員維護費通知（目前為 20500） |
| 52 | `field_cost_21000` | Field Costs | The actual Field Costs are _21000 | 野戰與境外人員維護費通知（目前為 21000） |
| 53 | `field_cost_21500` | Field Costs | The actual Field Costs are _21500 | 野戰與境外人員維護費通知（目前為 21500） |
| 54 | `field_cost_22000` | Field Costs | The actual Field Costs are _22000 | 野戰與境外人員維護費通知（目前為 22000） |
| 55 | `field_cost_22500` | Field Costs | The actual Field Costs are _22500 | 野戰與境外人員維護費通知（目前為 22500） |
| 56 | `field_cost_23000` | Field Costs | The actual Field Costs are _23000 | 野戰與境外人員維護費通知（目前為 23000） |
| 57 | `field_cost_23500` | Field Costs | The actual Field Costs are _23500 | 野戰與境外人員維護費通知（目前為 23500） |
| 58 | `field_cost_24000` | Field Costs | The actual Field Costs are _24000 | 野戰與境外人員維護費通知（目前為 24000） |
| 59 | `field_cost_24500` | Field Costs | The actual Field Costs are _24500 | 野戰與境外人員維護費通知（目前為 24500） |
| 60 | `field_cost_25000` | Field Costs | The actual Field Costs are _25000 | 野戰與境外人員維護費通知（目前為 25000） |
| 61 | `field_cost_25500` | Field Costs | The actual Field Costs are _25500 | 野戰與境外人員維護費通知（目前為 25500） |
| 62 | `field_cost_26000` | Field Costs | The actual Field Costs are _26000 | 野戰與境外人員維護費通知（目前為 26000） |
| 63 | `field_cost_26500` | Field Costs | The actual Field Costs are _26500 | 野戰與境外人員維護費通知（目前為 26500） |
| 64 | `field_cost_27000` | Field Costs | The actual Field Costs are _27000 | 野戰與境外人員維護費通知（目前為 27000） |
| 65 | `field_cost_27500` | Field Costs | The actual Field Costs are _27500 | 野戰與境外人員維護費通知（目前為 27500） |
| 66 | `field_cost_28000` | Field Costs | The actual Field Costs are _28000 | 野戰與境外人員維護費通知（目前為 28000） |
| 67 | `field_cost_28500` | Field Costs | The actual Field Costs are _28500 | 野戰與境外人員維護費通知（目前為 28500） |
| 68 | `field_cost_29000` | Field Costs | The actual Field Costs are _29000 | 野戰與境外人員維護費通知（目前為 29000） |
| 69 | `field_cost_29500` | Field Costs | The actual Field Costs are _29500 | 野戰與境外人員維護費通知（目前為 29500） |
| 70 | `field_cost_30000` | Field Costs | The actual Field Costs are _30000 | 野戰與境外人員維護費通知（目前為 30000） |
| 71 | `field_cost_30500` | Field Costs | The actual Field Costs are _30500 | 野戰與境外人員維護費通知（目前為 30500） |
| 72 | `field_cost_31000` | Field Costs | The actual Field Costs are _31000 | 野戰與境外人員維護費通知（目前為 31000） |
| 73 | `field_cost_31500` | Field Costs | The actual Field Costs are _31500 | 野戰與境外人員維護費通知（目前為 31500） |
| 74 | `field_cost_32000` | Field Costs | The actual Field Costs are _32000 | 野戰與境外人員維護費通知（目前為 32000） |
| 75 | `field_cost_32500` | Field Costs | The actual Field Costs are _32500 | 野戰與境外人員維護費通知（目前為 32500） |
| 76 | `field_cost_33000` | Field Costs | The actual Field Costs are _33000 | 野戰與境外人員維護費通知（目前為 33000） |
| 77 | `field_cost_33500` | Field Costs | The actual Field Costs are _33500 | 野戰與境外人員維護費通知（目前為 33500） |
| 78 | `field_cost_34000` | Field Costs | The actual Field Costs are _34000 | 野戰與境外人員維護費通知（目前為 34000） |
| 79 | `field_cost_34500` | Field Costs | The actual Field Costs are _34500 | 野戰與境外人員維護費通知（目前為 34500） |
| 80 | `field_cost_35000` | Field Costs | The actual Field Costs are _35000 | 野戰與境外人員維護費通知（目前為 35000） |
| 81 | `field_cost_35500` | Field Costs | The actual Field Costs are _35500 | 野戰與境外人員維護費通知（目前為 35500） |
| 82 | `field_cost_36000` | Field Costs | The actual Field Costs are _36000 | 野戰與境外人員維護費通知（目前為 36000） |
| 83 | `field_cost_36500` | Field Costs | The actual Field Costs are _36500 | 野戰與境外人員維護費通知（目前為 36500） |
| 84 | `field_cost_37000` | Field Costs | The actual Field Costs are _37000 | 野戰與境外人員維護費通知（目前為 37000） |
| 85 | `field_cost_37500` | Field Costs | The actual Field Costs are _37500 | 野戰與境外人員維護費通知（目前為 37500） |
| 86 | `field_cost_38000` | Field Costs | The actual Field Costs are _38000 | 野戰與境外人員維護費通知（目前為 38000） |
| 87 | `field_cost_38500` | Field Costs | The actual Field Costs are _38500 | 野戰與境外人員維護費通知（目前為 38500） |
| 88 | `field_cost_39000` | Field Costs | The actual Field Costs are _39000 | 野戰與境外人員維護費通知（目前為 39000） |
| 89 | `field_cost_39500` | Field Costs | The actual Field Costs are _39500 | 野戰與境外人員維護費通知（目前為 39500） |
| 90 | `field_cost_40000` | Field Costs | The actual Field Costs are _40000 | 野戰與境外人員維護費通知（目前為 40000） |
| 91 | `field_cost_40500` | Field Costs | The actual Field Costs are _40500 | 野戰與境外人員維護費通知（目前為 40500） |
| 92 | `field_cost_41000` | Field Costs | The actual Field Costs are _41000 | 野戰與境外人員維護費通知（目前為 41000） |
| 93 | `field_cost_41500` | Field Costs | The actual Field Costs are _41500 | 野戰與境外人員維護費通知（目前為 41500） |
| 94 | `field_cost_42000` | Field Costs | The actual Field Costs are _42000 | 野戰與境外人員維護費通知（目前為 42000） |
| 95 | `field_cost_42500` | Field Costs | The actual Field Costs are _42500 | 野戰與境外人員維護費通知（目前為 42500） |
| 96 | `field_cost_43000` | Field Costs | The actual Field Costs are _43000 | 野戰與境外人員維護費通知（目前為 43000） |
| 97 | `field_cost_43500` | Field Costs | The actual Field Costs are _43500 | 野戰與境外人員維護費通知（目前為 43500） |
| 98 | `field_cost_44000` | Field Costs | The actual Field Costs are _44000 | 野戰與境外人員維護費通知（目前為 44000） |
| 99 | `field_cost_44500` | Field Costs | The actual Field Costs are _44500 | 野戰與境外人員維護費通知（目前為 44500） |
| 100 | `field_cost_45000` | Field Costs | The actual Field Costs are _45000 | 野戰與境外人員維護費通知（目前為 45000） |
| 101 | `field_cost_45500` | Field Costs | The actual Field Costs are _45500 | 野戰與境外人員維護費通知（目前為 45500） |
| 102 | `field_cost_46000` | Field Costs | The actual Field Costs are _46000 | 野戰與境外人員維護費通知（目前為 46000） |
| 103 | `field_cost_46500` | Field Costs | The actual Field Costs are _46500 | 野戰與境外人員維護費通知（目前為 46500） |
| 104 | `field_cost_47000` | Field Costs | The actual Field Costs are _47000 | 野戰與境外人員維護費通知（目前為 47000） |
| 105 | `field_cost_47500` | Field Costs | The actual Field Costs are _47500 | 野戰與境外人員維護費通知（目前為 47500） |
| 106 | `field_cost_48000` | Field Costs | The actual Field Costs are _48000 | 野戰與境外人員維護費通知（目前為 48000） |
| 107 | `field_cost_48500` | Field Costs | The actual Field Costs are _48500 | 野戰與境外人員維護費通知（目前為 48500） |
| 108 | `field_cost_49000` | Field Costs | The actual Field Costs are _49000 | 野戰與境外人員維護費通知（目前為 49000） |
| 109 | `field_cost_49500` | Field Costs | The actual Field Costs are _49500 | 野戰與境外人員維護費通知（目前為 49500） |
| 110 | `field_cost_50000` | Field Costs | The actual Field Costs are _50000 | 野戰與境外人員維護費通知（目前為 50000） |
| 111 | `settlement_cost_500` | Settlement and Region Costs | The actual Settlement and Region Costs are _500 | 聚落與地區維護費通知（目前為 500） |
| 112 | `settlement_cost_1000` | Settlement and Region Costs | The actual Settlement and Region Costs are _1000 | 聚落與地區維護費通知（目前為 1000） |
| 113 | `settlement_cost_1500` | Settlement and Region Costs | The actual Settlement and Region Costs are _1500 | 聚落與地區維護費通知（目前為 1500） |
| 114 | `settlement_cost_2000` | Settlement and Region Costs | The actual Settlement and Region Costs are _2000 | 聚落與地區維護費通知（目前為 2000） |
| 115 | `settlement_cost_2500` | Settlement and Region Costs | The actual Settlement and Region Costs are _2500 | 聚落與地區維護費通知（目前為 2500） |
| 116 | `settlement_cost_3000` | Settlement and Region Costs | The actual Settlement and Region Costs are _3000 | 聚落與地區維護費通知（目前為 3000） |
| 117 | `settlement_cost_3500` | Settlement and Region Costs | The actual Settlement and Region Costs are _3500 | 聚落與地區維護費通知（目前為 3500） |
| 118 | `settlement_cost_4000` | Settlement and Region Costs | The actual Settlement and Region Costs are _4000 | 聚落與地區維護費通知（目前為 4000） |
| 119 | `settlement_cost_4500` | Settlement and Region Costs | The actual Settlement and Region Costs are _4500 | 聚落與地區維護費通知（目前為 4500） |
| 120 | `settlement_cost_5000` | Settlement and Region Costs | The actual Settlement and Region Costs are _5000 | 聚落與地區維護費通知（目前為 5000） |
| 121 | `settlement_cost_5500` | Settlement and Region Costs | The actual Settlement and Region Costs are _5500 | 聚落與地區維護費通知（目前為 5500） |
| 122 | `settlement_cost_6000` | Settlement and Region Costs | The actual Settlement and Region Costs are _6000 | 聚落與地區維護費通知（目前為 6000） |
| 123 | `settlement_cost_6500` | Settlement and Region Costs | The actual Settlement and Region Costs are _6500 | 聚落與地區維護費通知（目前為 6500） |
| 124 | `settlement_cost_7000` | Settlement and Region Costs | The actual Settlement and Region Costs are _7000 | 聚落與地區維護費通知（目前為 7000） |
| 125 | `settlement_cost_7500` | Settlement and Region Costs | The actual Settlement and Region Costs are _7500 | 聚落與地區維護費通知（目前為 7500） |
| 126 | `settlement_cost_8000` | Settlement and Region Costs | The actual Settlement and Region Costs are _8000 | 聚落與地區維護費通知（目前為 8000） |
| 127 | `settlement_cost_8500` | Settlement and Region Costs | The actual Settlement and Region Costs are _8500 | 聚落與地區維護費通知（目前為 8500） |
| 128 | `settlement_cost_9000` | Settlement and Region Costs | The actual Settlement and Region Costs are _9000 | 聚落與地區維護費通知（目前為 9000） |
| 129 | `settlement_cost_9500` | Settlement and Region Costs | The actual Settlement and Region Costs are _9500 | 聚落與地區維護費通知（目前為 9500） |
| 130 | `settlement_cost_10000` | Settlement and Region Costs | The actual Settlement and Region Costs are _10000 | 聚落與地區維護費通知（目前為 10000） |
| 131 | `settlement_cost_10500` | Settlement and Region Costs | The actual Settlement and Region Costs are _10500 | 聚落與地區維護費通知（目前為 10500） |
| 132 | `settlement_cost_11000` | Settlement and Region Costs | The actual Settlement and Region Costs are _11000 | 聚落與地區維護費通知（目前為 11000） |
| 133 | `settlement_cost_11500` | Settlement and Region Costs | The actual Settlement and Region Costs are _11500 | 聚落與地區維護費通知（目前為 11500） |
| 134 | `settlement_cost_12000` | Settlement and Region Costs | The actual Settlement and Region Costs are _12000 | 聚落與地區維護費通知（目前為 12000） |
| 135 | `settlement_cost_12500` | Settlement and Region Costs | The actual Settlement and Region Costs are _12500 | 聚落與地區維護費通知（目前為 12500） |
| 136 | `settlement_cost_13000` | Settlement and Region Costs | The actual Settlement and Region Costs are _13000 | 聚落與地區維護費通知（目前為 13000） |
| 137 | `settlement_cost_13500` | Settlement and Region Costs | The actual Settlement and Region Costs are _13500 | 聚落與地區維護費通知（目前為 13500） |
| 138 | `settlement_cost_14000` | Settlement and Region Costs | The actual Settlement and Region Costs are _14000 | 聚落與地區維護費通知（目前為 14000） |
| 139 | `settlement_cost_14500` | Settlement and Region Costs | The actual Settlement and Region Costs are _14500 | 聚落與地區維護費通知（目前為 14500） |
| 140 | `settlement_cost_15000` | Settlement and Region Costs | The actual Settlement and Region Costs are _15000 | 聚落與地區維護費通知（目前為 15000） |
| 141 | `settlement_cost_15500` | Settlement and Region Costs | The actual Settlement and Region Costs are _15500 | 聚落與地區維護費通知（目前為 15500） |
| 142 | `settlement_cost_16000` | Settlement and Region Costs | The actual Settlement and Region Costs are _16000 | 聚落與地區維護費通知（目前為 16000） |
| 143 | `settlement_cost_16500` | Settlement and Region Costs | The actual Settlement and Region Costs are _16500 | 聚落與地區維護費通知（目前為 16500） |
| 144 | `settlement_cost_17000` | Settlement and Region Costs | The actual Settlement and Region Costs are _17000 | 聚落與地區維護費通知（目前為 17000） |
| 145 | `settlement_cost_17500` | Settlement and Region Costs | The actual Settlement and Region Costs are _17500 | 聚落與地區維護費通知（目前為 17500） |
| 146 | `settlement_cost_18000` | Settlement and Region Costs | The actual Settlement and Region Costs are _18000 | 聚落與地區維護費通知（目前為 18000） |
| 147 | `settlement_cost_18500` | Settlement and Region Costs | The actual Settlement and Region Costs are _18500 | 聚落與地區維護費通知（目前為 18500） |
| 148 | `settlement_cost_19000` | Settlement and Region Costs | The actual Settlement and Region Costs are _19000 | 聚落與地區維護費通知（目前為 19000） |
| 149 | `settlement_cost_19500` | Settlement and Region Costs | The actual Settlement and Region Costs are _19500 | 聚落與地區維護費通知（目前為 19500） |
| 150 | `settlement_cost_20000` | Settlement and Region Costs | The actual Settlement and Region Costs are _20000 | 聚落與地區維護費通知（目前為 20000） |
| 151 | `settlement_cost_20500` | Settlement and Region Costs | The actual Settlement and Region Costs are _20500 | 聚落與地區維護費通知（目前為 20500） |
| 152 | `settlement_cost_21000` | Settlement and Region Costs | The actual Settlement and Region Costs are _21000 | 聚落與地區維護費通知（目前為 21000） |
| 153 | `settlement_cost_21500` | Settlement and Region Costs | The actual Settlement and Region Costs are _21500 | 聚落與地區維護費通知（目前為 21500） |
| 154 | `settlement_cost_22000` | Settlement and Region Costs | The actual Settlement and Region Costs are _22000 | 聚落與地區維護費通知（目前為 22000） |
| 155 | `settlement_cost_22500` | Settlement and Region Costs | The actual Settlement and Region Costs are _22500 | 聚落與地區維護費通知（目前為 22500） |
| 156 | `settlement_cost_23000` | Settlement and Region Costs | The actual Settlement and Region Costs are _23000 | 聚落與地區維護費通知（目前為 23000） |
| 157 | `settlement_cost_23500` | Settlement and Region Costs | The actual Settlement and Region Costs are _23500 | 聚落與地區維護費通知（目前為 23500） |
| 158 | `settlement_cost_24000` | Settlement and Region Costs | The actual Settlement and Region Costs are _24000 | 聚落與地區維護費通知（目前為 24000） |
| 159 | `settlement_cost_24500` | Settlement and Region Costs | The actual Settlement and Region Costs are _24500 | 聚落與地區維護費通知（目前為 24500） |
| 160 | `settlement_cost_25000` | Settlement and Region Costs | The actual Settlement and Region Costs are _25000 | 聚落與地區維護費通知（目前為 25000） |
| 161 | `settlement_cost_25500` | Settlement and Region Costs | The actual Settlement and Region Costs are _25500 | 聚落與地區維護費通知（目前為 25500） |
| 162 | `settlement_cost_26000` | Settlement and Region Costs | The actual Settlement and Region Costs are _26000 | 聚落與地區維護費通知（目前為 26000） |
| 163 | `settlement_cost_26500` | Settlement and Region Costs | The actual Settlement and Region Costs are _26500 | 聚落與地區維護費通知（目前為 26500） |
| 164 | `settlement_cost_27000` | Settlement and Region Costs | The actual Settlement and Region Costs are _27000 | 聚落與地區維護費通知（目前為 27000） |
| 165 | `settlement_cost_27500` | Settlement and Region Costs | The actual Settlement and Region Costs are _27500 | 聚落與地區維護費通知（目前為 27500） |
| 166 | `settlement_cost_28000` | Settlement and Region Costs | The actual Settlement and Region Costs are _28000 | 聚落與地區維護費通知（目前為 28000） |
| 167 | `settlement_cost_28500` | Settlement and Region Costs | The actual Settlement and Region Costs are _28500 | 聚落與地區維護費通知（目前為 28500） |
| 168 | `settlement_cost_29000` | Settlement and Region Costs | The actual Settlement and Region Costs are _29000 | 聚落與地區維護費通知（目前為 29000） |
| 169 | `settlement_cost_29500` | Settlement and Region Costs | The actual Settlement and Region Costs are _29500 | 聚落與地區維護費通知（目前為 29500） |
| 170 | `settlement_cost_30000` | Settlement and Region Costs | The actual Settlement and Region Costs are _30000 | 聚落與地區維護費通知（目前為 30000） |
| 171 | `settlement_cost_30500` | Settlement and Region Costs | The actual Settlement and Region Costs are _30500 | 聚落與地區維護費通知（目前為 30500） |
| 172 | `settlement_cost_31000` | Settlement and Region Costs | The actual Settlement and Region Costs are _31000 | 聚落與地區維護費通知（目前為 31000） |
| 173 | `settlement_cost_31500` | Settlement and Region Costs | The actual Settlement and Region Costs are _31500 | 聚落與地區維護費通知（目前為 31500） |
| 174 | `settlement_cost_32000` | Settlement and Region Costs | The actual Settlement and Region Costs are _32000 | 聚落與地區維護費通知（目前為 32000） |
| 175 | `settlement_cost_32500` | Settlement and Region Costs | The actual Settlement and Region Costs are _32500 | 聚落與地區維護費通知（目前為 32500） |
| 176 | `settlement_cost_33000` | Settlement and Region Costs | The actual Settlement and Region Costs are _33000 | 聚落與地區維護費通知（目前為 33000） |
| 177 | `settlement_cost_33500` | Settlement and Region Costs | The actual Settlement and Region Costs are _33500 | 聚落與地區維護費通知（目前為 33500） |
| 178 | `settlement_cost_34000` | Settlement and Region Costs | The actual Settlement and Region Costs are _34000 | 聚落與地區維護費通知（目前為 34000） |
| 179 | `settlement_cost_34500` | Settlement and Region Costs | The actual Settlement and Region Costs are _34500 | 聚落與地區維護費通知（目前為 34500） |
| 180 | `settlement_cost_35000` | Settlement and Region Costs | The actual Settlement and Region Costs are _35000 | 聚落與地區維護費通知（目前為 35000） |
| 181 | `settlement_cost_35500` | Settlement and Region Costs | The actual Settlement and Region Costs are _35500 | 聚落與地區維護費通知（目前為 35500） |
| 182 | `settlement_cost_36000` | Settlement and Region Costs | The actual Settlement and Region Costs are _36000 | 聚落與地區維護費通知（目前為 36000） |
| 183 | `settlement_cost_36500` | Settlement and Region Costs | The actual Settlement and Region Costs are _36500 | 聚落與地區維護費通知（目前為 36500） |
| 184 | `settlement_cost_37000` | Settlement and Region Costs | The actual Settlement and Region Costs are _37000 | 聚落與地區維護費通知（目前為 37000） |
| 185 | `settlement_cost_37500` | Settlement and Region Costs | The actual Settlement and Region Costs are _37500 | 聚落與地區維護費通知（目前為 37500） |
| 186 | `settlement_cost_38000` | Settlement and Region Costs | The actual Settlement and Region Costs are _38000 | 聚落與地區維護費通知（目前為 38000） |
| 187 | `settlement_cost_38500` | Settlement and Region Costs | The actual Settlement and Region Costs are _38500 | 聚落與地區維護費通知（目前為 38500） |
| 188 | `settlement_cost_39000` | Settlement and Region Costs | The actual Settlement and Region Costs are _39000 | 聚落與地區維護費通知（目前為 39000） |
| 189 | `settlement_cost_39500` | Settlement and Region Costs | The actual Settlement and Region Costs are _39500 | 聚落與地區維護費通知（目前為 39500） |
| 190 | `settlement_cost_40000` | Settlement and Region Costs | The actual Settlement and Region Costs are _40000 | 聚落與地區維護費通知（目前為 40000） |
| 191 | `settlement_cost_40500` | Settlement and Region Costs | The actual Settlement and Region Costs are _40500 | 聚落與地區維護費通知（目前為 40500） |
| 192 | `settlement_cost_41000` | Settlement and Region Costs | The actual Settlement and Region Costs are _41000 | 聚落與地區維護費通知（目前為 41000） |
| 193 | `settlement_cost_41500` | Settlement and Region Costs | The actual Settlement and Region Costs are _41500 | 聚落與地區維護費通知（目前為 41500） |
| 194 | `settlement_cost_42000` | Settlement and Region Costs | The actual Settlement and Region Costs are _42000 | 聚落與地區維護費通知（目前為 42000） |
| 195 | `settlement_cost_42500` | Settlement and Region Costs | The actual Settlement and Region Costs are _42500 | 聚落與地區維護費通知（目前為 42500） |
| 196 | `settlement_cost_43000` | Settlement and Region Costs | The actual Settlement and Region Costs are _43000 | 聚落與地區維護費通知（目前為 43000） |
| 197 | `settlement_cost_43500` | Settlement and Region Costs | The actual Settlement and Region Costs are _43500 | 聚落與地區維護費通知（目前為 43500） |
| 198 | `settlement_cost_44000` | Settlement and Region Costs | The actual Settlement and Region Costs are _44000 | 聚落與地區維護費通知（目前為 44000） |
| 199 | `settlement_cost_44500` | Settlement and Region Costs | The actual Settlement and Region Costs are _44500 | 聚落與地區維護費通知（目前為 44500） |
| 200 | `settlement_cost_45000` | Settlement and Region Costs | The actual Settlement and Region Costs are _45000 | 聚落與地區維護費通知（目前為 45000） |
| 201 | `settlement_cost_45500` | Settlement and Region Costs | The actual Settlement and Region Costs are _45500 | 聚落與地區維護費通知（目前為 45500） |
| 202 | `settlement_cost_46000` | Settlement and Region Costs | The actual Settlement and Region Costs are _46000 | 聚落與地區維護費通知（目前為 46000） |
| 203 | `settlement_cost_46500` | Settlement and Region Costs | The actual Settlement and Region Costs are _46500 | 聚落與地區維護費通知（目前為 46500） |
| 204 | `settlement_cost_47000` | Settlement and Region Costs | The actual Settlement and Region Costs are _47000 | 聚落與地區維護費通知（目前為 47000） |
| 205 | `settlement_cost_47500` | Settlement and Region Costs | The actual Settlement and Region Costs are _47500 | 聚落與地區維護費通知（目前為 47500） |
| 206 | `settlement_cost_48000` | Settlement and Region Costs | The actual Settlement and Region Costs are _48000 | 聚落與地區維護費通知（目前為 48000） |
| 207 | `settlement_cost_48500` | Settlement and Region Costs | The actual Settlement and Region Costs are _48500 | 聚落與地區維護費通知（目前為 48500） |
| 208 | `settlement_cost_49000` | Settlement and Region Costs | The actual Settlement and Region Costs are _49000 | 聚落與地區維護費通知（目前為 49000） |
| 209 | `settlement_cost_49500` | Settlement and Region Costs | The actual Settlement and Region Costs are _49500 | 聚落與地區維護費通知（目前為 49500） |
| 210 | `settlement_cost_50000` | Settlement and Region Costs | The actual Settlement and Region Costs are _50000 | 聚落與地區維護費通知（目前為 50000） |
| 211 | `crown_duty_500` | Crown Duty | The total Crown Duty is _500 | 王室稅調整／徵收額度（目前為 500） |
| 212 | `crown_duty_1000` | Crown Duty | The total Crown Duty is _1000 | 王室稅調整／徵收額度（目前為 1000） |
| 213 | `crown_duty_1500` | Crown Duty | The total Crown Duty is _1500 | 王室稅調整／徵收額度（目前為 1500） |
| 214 | `crown_duty_2000` | Crown Duty | The total Crown Duty is _2000 | 王室稅調整／徵收額度（目前為 2000） |
| 215 | `crown_duty_2500` | Crown Duty | The total Crown Duty is _2500 | 王室稅調整／徵收額度（目前為 2500） |
| 216 | `crown_duty_3000` | Crown Duty | The total Crown Duty is _3000 | 王室稅調整／徵收額度（目前為 3000） |
| 217 | `crown_duty_3500` | Crown Duty | The total Crown Duty is _3500 | 王室稅調整／徵收額度（目前為 3500） |
| 218 | `crown_duty_4000` | Crown Duty | The total Crown Duty is _4000 | 王室稅調整／徵收額度（目前為 4000） |
| 219 | `crown_duty_4500` | Crown Duty | The total Crown Duty is _4500 | 王室稅調整／徵收額度（目前為 4500） |
| 220 | `crown_duty_5000` | Crown Duty | The total Crown Duty is _5000 | 王室稅調整／徵收額度（目前為 5000） |
| 221 | `crown_duty_5500` | Crown Duty | The total Crown Duty is _5500 | 王室稅調整／徵收額度（目前為 5500） |
| 222 | `crown_duty_6000` | Crown Duty | The total Crown Duty is _6000 | 王室稅調整／徵收額度（目前為 6000） |
| 223 | `crown_duty_6500` | Crown Duty | The total Crown Duty is _6500 | 王室稅調整／徵收額度（目前為 6500） |
| 224 | `crown_duty_7000` | Crown Duty | The total Crown Duty is _7000 | 王室稅調整／徵收額度（目前為 7000） |
| 225 | `crown_duty_7500` | Crown Duty | The total Crown Duty is _7500 | 王室稅調整／徵收額度（目前為 7500） |
| 226 | `crown_duty_8000` | Crown Duty | The total Crown Duty is _8000 | 王室稅調整／徵收額度（目前為 8000） |
| 227 | `crown_duty_8500` | Crown Duty | The total Crown Duty is _8500 | 王室稅調整／徵收額度（目前為 8500） |
| 228 | `crown_duty_9000` | Crown Duty | The total Crown Duty is _9000 | 王室稅調整／徵收額度（目前為 9000） |
| 229 | `crown_duty_9500` | Crown Duty | The total Crown Duty is _9500 | 王室稅調整／徵收額度（目前為 9500） |
| 230 | `crown_duty_10000` | Crown Duty | The total Crown Duty is _10000 | 王室稅調整／徵收額度（目前為 10000） |
| 231 | `crown_duty_10500` | Crown Duty | The total Crown Duty is _10500 | 王室稅調整／徵收額度（目前為 10500） |
| 232 | `crown_duty_11000` | Crown Duty | The total Crown Duty is _11000 | 王室稅調整／徵收額度（目前為 11000） |
| 233 | `crown_duty_11500` | Crown Duty | The total Crown Duty is _11500 | 王室稅調整／徵收額度（目前為 11500） |
| 234 | `crown_duty_12000` | Crown Duty | The total Crown Duty is _12000 | 王室稅調整／徵收額度（目前為 12000） |
| 235 | `crown_duty_12500` | Crown Duty | The total Crown Duty is _12500 | 王室稅調整／徵收額度（目前為 12500） |
| 236 | `crown_duty_13000` | Crown Duty | The total Crown Duty is _13000 | 王室稅調整／徵收額度（目前為 13000） |
| 237 | `crown_duty_13500` | Crown Duty | The total Crown Duty is _13500 | 王室稅調整／徵收額度（目前為 13500） |
| 238 | `crown_duty_14000` | Crown Duty | The total Crown Duty is _14000 | 王室稅調整／徵收額度（目前為 14000） |
| 239 | `crown_duty_14500` | Crown Duty | The total Crown Duty is _14500 | 王室稅調整／徵收額度（目前為 14500） |
| 240 | `crown_duty_15000` | Crown Duty | The total Crown Duty is _15000 | 王室稅調整／徵收額度（目前為 15000） |
| 241 | `crown_duty_15500` | Crown Duty | The total Crown Duty is _15500 | 王室稅調整／徵收額度（目前為 15500） |
| 242 | `crown_duty_16000` | Crown Duty | The total Crown Duty is _16000 | 王室稅調整／徵收額度（目前為 16000） |
| 243 | `crown_duty_16500` | Crown Duty | The total Crown Duty is _16500 | 王室稅調整／徵收額度（目前為 16500） |
| 244 | `crown_duty_17000` | Crown Duty | The total Crown Duty is _17000 | 王室稅調整／徵收額度（目前為 17000） |
| 245 | `crown_duty_17500` | Crown Duty | The total Crown Duty is _17500 | 王室稅調整／徵收額度（目前為 17500） |
| 246 | `crown_duty_18000` | Crown Duty | The total Crown Duty is _18000 | 王室稅調整／徵收額度（目前為 18000） |
| 247 | `crown_duty_18500` | Crown Duty | The total Crown Duty is _18500 | 王室稅調整／徵收額度（目前為 18500） |
| 248 | `crown_duty_19000` | Crown Duty | The total Crown Duty is _19000 | 王室稅調整／徵收額度（目前為 19000） |
| 249 | `crown_duty_19500` | Crown Duty | The total Crown Duty is _19500 | 王室稅調整／徵收額度（目前為 19500） |
| 250 | `crown_duty_20000` | Crown Duty | The total Crown Duty is _20000 | 王室稅調整／徵收額度（目前為 20000） |
| 251 | `crown_duty_20500` | Crown Duty | The total Crown Duty is _20500 | 王室稅調整／徵收額度（目前為 20500） |
| 252 | `crown_duty_21000` | Crown Duty | The total Crown Duty is _21000 | 王室稅調整／徵收額度（目前為 21000） |
| 253 | `crown_duty_21500` | Crown Duty | The total Crown Duty is _21500 | 王室稅調整／徵收額度（目前為 21500） |
| 254 | `crown_duty_22000` | Crown Duty | The total Crown Duty is _22000 | 王室稅調整／徵收額度（目前為 22000） |
| 255 | `crown_duty_22500` | Crown Duty | The total Crown Duty is _22500 | 王室稅調整／徵收額度（目前為 22500） |
| 256 | `crown_duty_23000` | Crown Duty | The total Crown Duty is _23000 | 王室稅調整／徵收額度（目前為 23000） |
| 257 | `crown_duty_23500` | Crown Duty | The total Crown Duty is _23500 | 王室稅調整／徵收額度（目前為 23500） |
| 258 | `crown_duty_24000` | Crown Duty | The total Crown Duty is _24000 | 王室稅調整／徵收額度（目前為 24000） |
| 259 | `crown_duty_24500` | Crown Duty | The total Crown Duty is _24500 | 王室稅調整／徵收額度（目前為 24500） |
| 260 | `crown_duty_25000` | Crown Duty | The total Crown Duty is _25000 | 王室稅調整／徵收額度（目前為 25000） |
| 261 | `crown_duty_25500` | Crown Duty | The total Crown Duty is _25500 | 王室稅調整／徵收額度（目前為 25500） |
| 262 | `crown_duty_26000` | Crown Duty | The total Crown Duty is _26000 | 王室稅調整／徵收額度（目前為 26000） |
| 263 | `crown_duty_26500` | Crown Duty | The total Crown Duty is _26500 | 王室稅調整／徵收額度（目前為 26500） |
| 264 | `crown_duty_27000` | Crown Duty | The total Crown Duty is _27000 | 王室稅調整／徵收額度（目前為 27000） |
| 265 | `crown_duty_27500` | Crown Duty | The total Crown Duty is _27500 | 王室稅調整／徵收額度（目前為 27500） |
| 266 | `crown_duty_28000` | Crown Duty | The total Crown Duty is _28000 | 王室稅調整／徵收額度（目前為 28000） |
| 267 | `crown_duty_28500` | Crown Duty | The total Crown Duty is _28500 | 王室稅調整／徵收額度（目前為 28500） |
| 268 | `crown_duty_29000` | Crown Duty | The total Crown Duty is _29000 | 王室稅調整／徵收額度（目前為 29000） |
| 269 | `crown_duty_29500` | Crown Duty | The total Crown Duty is _29500 | 王室稅調整／徵收額度（目前為 29500） |
| 270 | `crown_duty_30000` | Crown Duty | The total Crown Duty is _30000 | 王室稅調整／徵收額度（目前為 30000） |
| 271 | `crown_duty_30500` | Crown Duty | The total Crown Duty is _30500 | 王室稅調整／徵收額度（目前為 30500） |
| 272 | `crown_duty_31000` | Crown Duty | The total Crown Duty is _31000 | 王室稅調整／徵收額度（目前為 31000） |
| 273 | `crown_duty_31500` | Crown Duty | The total Crown Duty is _31500 | 王室稅調整／徵收額度（目前為 31500） |
| 274 | `crown_duty_32000` | Crown Duty | The total Crown Duty is _32000 | 王室稅調整／徵收額度（目前為 32000） |
| 275 | `crown_duty_32500` | Crown Duty | The total Crown Duty is _32500 | 王室稅調整／徵收額度（目前為 32500） |
| 276 | `crown_duty_33000` | Crown Duty | The total Crown Duty is _33000 | 王室稅調整／徵收額度（目前為 33000） |
| 277 | `crown_duty_33500` | Crown Duty | The total Crown Duty is _33500 | 王室稅調整／徵收額度（目前為 33500） |
| 278 | `crown_duty_34000` | Crown Duty | The total Crown Duty is _34000 | 王室稅調整／徵收額度（目前為 34000） |
| 279 | `crown_duty_34500` | Crown Duty | The total Crown Duty is _34500 | 王室稅調整／徵收額度（目前為 34500） |
| 280 | `crown_duty_35000` | Crown Duty | The total Crown Duty is _35000 | 王室稅調整／徵收額度（目前為 35000） |
| 281 | `crown_duty_35500` | Crown Duty | The total Crown Duty is _35500 | 王室稅調整／徵收額度（目前為 35500） |
| 282 | `crown_duty_36000` | Crown Duty | The total Crown Duty is _36000 | 王室稅調整／徵收額度（目前為 36000） |
| 283 | `crown_duty_36500` | Crown Duty | The total Crown Duty is _36500 | 王室稅調整／徵收額度（目前為 36500） |
| 284 | `crown_duty_37000` | Crown Duty | The total Crown Duty is _37000 | 王室稅調整／徵收額度（目前為 37000） |
| 285 | `crown_duty_37500` | Crown Duty | The total Crown Duty is _37500 | 王室稅調整／徵收額度（目前為 37500） |
| 286 | `crown_duty_38000` | Crown Duty | The total Crown Duty is _38000 | 王室稅調整／徵收額度（目前為 38000） |
| 287 | `crown_duty_38500` | Crown Duty | The total Crown Duty is _38500 | 王室稅調整／徵收額度（目前為 38500） |
| 288 | `crown_duty_39000` | Crown Duty | The total Crown Duty is _39000 | 王室稅調整／徵收額度（目前為 39000） |
| 289 | `crown_duty_39500` | Crown Duty | The total Crown Duty is _39500 | 王室稅調整／徵收額度（目前為 39500） |
| 290 | `crown_duty_40000` | Crown Duty | The total Crown Duty is _40000 | 王室稅調整／徵收額度（目前為 40000） |
| 291 | `crown_duty_40500` | Crown Duty | The total Crown Duty is _40500 | 王室稅調整／徵收額度（目前為 40500） |
| 292 | `crown_duty_41000` | Crown Duty | The total Crown Duty is _41000 | 王室稅調整／徵收額度（目前為 41000） |
| 293 | `crown_duty_41500` | Crown Duty | The total Crown Duty is _41500 | 王室稅調整／徵收額度（目前為 41500） |
| 294 | `crown_duty_42000` | Crown Duty | The total Crown Duty is _42000 | 王室稅調整／徵收額度（目前為 42000） |
| 295 | `crown_duty_42500` | Crown Duty | The total Crown Duty is _42500 | 王室稅調整／徵收額度（目前為 42500） |
| 296 | `crown_duty_43000` | Crown Duty | The total Crown Duty is _43000 | 王室稅調整／徵收額度（目前為 43000） |
| 297 | `crown_duty_43500` | Crown Duty | The total Crown Duty is _43500 | 王室稅調整／徵收額度（目前為 43500） |
| 298 | `crown_duty_44000` | Crown Duty | The total Crown Duty is _44000 | 王室稅調整／徵收額度（目前為 44000） |
| 299 | `crown_duty_44500` | Crown Duty | The total Crown Duty is _44500 | 王室稅調整／徵收額度（目前為 44500） |
| 300 | `crown_duty_45000` | Crown Duty | The total Crown Duty is _45000 | 王室稅調整／徵收額度（目前為 45000） |
| 301 | `crown_duty_45500` | Crown Duty | The total Crown Duty is _45500 | 王室稅調整／徵收額度（目前為 45500） |
| 302 | `crown_duty_46000` | Crown Duty | The total Crown Duty is _46000 | 王室稅調整／徵收額度（目前為 46000） |
| 303 | `crown_duty_46500` | Crown Duty | The total Crown Duty is _46500 | 王室稅調整／徵收額度（目前為 46500） |
| 304 | `crown_duty_47000` | Crown Duty | The total Crown Duty is _47000 | 王室稅調整／徵收額度（目前為 47000） |
| 305 | `crown_duty_47500` | Crown Duty | The total Crown Duty is _47500 | 王室稅調整／徵收額度（目前為 47500） |
| 306 | `crown_duty_48000` | Crown Duty | The total Crown Duty is _48000 | 王室稅調整／徵收額度（目前為 48000） |
| 307 | `crown_duty_48500` | Crown Duty | The total Crown Duty is _48500 | 王室稅調整／徵收額度（目前為 48500） |
| 308 | `crown_duty_49000` | Crown Duty | The total Crown Duty is _49000 | 王室稅調整／徵收額度（目前為 49000） |
| 309 | `crown_duty_49500` | Crown Duty | The total Crown Duty is _49500 | 王室稅調整／徵收額度（目前為 49500） |
| 310 | `crown_duty_50000` | Crown Duty | The total Crown Duty is _50000 | 王室稅調整／徵收額度（目前為 50000） |
| 311 | `ask_crown_duty` | Change Crown duty ? |    Do you want continue the Crown duty, so you can collect money from your nobles ? | 是否繼續徵收王室稅（向貴族徵稅以增加國庫收入） |
| 312 | `economy_p5` | Overheating Boom! |    Sire, our economy shows signs of overheating! | 經濟狀態：經濟過熱繁榮，需留意通膨風險（+5） |
| 313 | `economy_p4` | Boom! |    Sire, our economy is accelerating its expansion! | 經濟狀態：經濟加速繁榮（+4） |
| 314 | `economy_p3` | Big Expansion! |    Sire, our economy is expanding steadily! | 經濟狀態：經濟穩步大擴張（+3） |
| 315 | `economy_p2` | Expansion! |    Sire, our economy starts to expand! | 經濟狀態：經濟開始擴張（+2） |
| 316 | `economy_p1` | Growth! |    Sire, our economy starts to show signs of growth! | 經濟狀態：出現成長跡象（+1） |
| 317 | `economy_p0` | Normal Economy! |    Sire, no special incidents regarding our economy! | 經濟狀態：正常平穩，無特殊波動 |
| 318 | `economy_n1` | Slowdown! |    Sire, our economy starts to show signs of a slowdown! | 經濟狀態：經濟開始放緩（-1） |
| 319 | `economy_n2` | Contraction! |    Sire, our economy is accelerating its slowdown! | 經濟狀態：經濟加速收縮（-2） |
| 320 | `economy_n3` | Recession! |    Sire, our economy has fallen into a recession. | 經濟狀態：經濟陷入衰退（-3） |
| 321 | `economy_n4` | Severe Recession! |    Sire, our economy is falling into a dark hole! | 經濟狀態：經濟嚴重衰退（-4） |
| 322 | `economy_n5` | Depression! |    Sire, our economy is falling rapidly into a deep recession! | 經濟狀態：經濟急劇惡化進入大蕭條（-5） |
| 323 | `inflation_normal` | No Inflation ! |    Sire, all prices are stable ! | 通膨狀態：物價穩定，無通貨膨脹 |
| 324 | `inflation_high` | High Inflation ! |    Sire, money is flooding our economy ! Inflation is on the rise ! | 通膨狀態：高通膨警報（國庫資金過多導致物價上漲） |
| 325 | `inflation_extreme` | Extreme Inflation ! |    Sire, even more money is flooding our economy ! Inflation is exploding ! | 通膨狀態：極端惡性通膨（物價飛漲，需控制開支或投資） |
| 326 | `depot1` | You have 10000 Fl. in your depot! | You have 10000 Fl. in your depot! | 銀行投資存款餘額通知（10,000 弗羅林） |
| 327 | `depot2` | You have 20000 Fl. in your depot! | You have 20000 Fl. in your depot! | 銀行投資存款餘額通知（20,000 弗羅林） |
| 328 | `depot3` | You have 30000 Fl. in your depot! | You have 30000 Fl. in your depot! | 銀行投資存款餘額通知（30,000 弗羅林） |
| 329 | `depot4` | You have 40000 Fl. in your depot! | You have 40000 Fl. in your depot! | 銀行投資存款餘額通知（40,000 弗羅林） |
| 330 | `depot5` | You have 50000 Fl. in your depot! | You have 50000 Fl. in your depot! | 銀行投資存款餘額通知（50,000 弗羅林） |
| 331 | `depot6` | You have 60000 Fl. in your depot! | You have 60000 Fl. in your depot! | 銀行投資存款餘額通知（60,000 弗羅林） |
| 332 | `depot7` | You have 70000 Fl. in your depot! | You have 70000 Fl. in your depot! | 銀行投資存款餘額通知（70,000 弗羅林） |
| 333 | `depot8` | You have 80000 Fl. in your depot! | You have 80000 Fl. in your depot! | 銀行投資存款餘額通知（80,000 弗羅林） |
| 334 | `depot9` | You have 90000 Fl. in your depot! | You have 90000 Fl. in your depot! | 銀行投資存款餘額通知（90,000 弗羅林） |
| 335 | `depot10` | You have 100000 Fl. in your depot! | You have 100000 Fl. in your depot! | 銀行投資存款餘額通知（100,000 弗羅林） |
| 336 | `investor` | Invest 10000 Florin? | You can invest 10000 Florin! | 是否投資 10,000 弗羅林至銀行／投資人帳戶 |
| 337 | `selling` | Want to sell your whole deposit? | You can sell your whole deposit! | 是否全數贖回／賣出目前銀行投資存款 |
| 338 | `credit1` | You have 10000 Fl. as credit! | You have 10000 Fl. as credit! | 銀行貸款負債餘額通知（10,000 弗羅林） |
| 339 | `credit2` | You have 20000 Fl. as credit! | You have 20000 Fl. as credit! | 銀行貸款負債餘額通知（20,000 弗羅林） |
| 340 | `credit3` | You have 30000 Fl. as credit! | You have 30000 Fl. as credit! | 銀行貸款負債餘額通知（30,000 弗羅林） |
| 341 | `credit4` | You have 40000 Fl. as credit! | You have 40000 Fl. as credit! | 銀行貸款負債餘額通知（40,000 弗羅林） |
| 342 | `credit5` | You have 50000 Fl. as credit! | You have 50000 Fl. as credit! | 銀行貸款負債餘額通知（50,000 弗羅林） |
| 343 | `credit6` | You have 60000 Fl. as credit! | You have 60000 Fl. as credit! | 銀行貸款負債餘額通知（60,000 弗羅林） |
| 344 | `credit7` | You have 70000 Fl. as credit! | You have 70000 Fl. as credit! | 銀行貸款負債餘額通知（70,000 弗羅林） |
| 345 | `credit8` | You have 80000 Fl. as credit! | You have 80000 Fl. as credit! | 銀行貸款負債餘額通知（80,000 弗羅林） |
| 346 | `credit9` | You have 90000 Fl. as credit! | You have 90000 Fl. as credit! | 銀行貸款負債餘額通知（90,000 弗羅林） |
| 347 | `credit10` | You have 100000 Fl. as credit! | You have 100000 Fl. as credit! | 銀行貸款負債餘額通知（100,000 弗羅林） |
| 348 | `ask_loan` | Want a loan of 10000 Florin? | You get a loan of 10000 Florin! | 是否向銀行借款 10,000 弗羅林（會扣減政務點數） |
| 349 | `paying` | Want to pay your whole credit? | You can pay your whole credit! | 是否一次償還全部銀行貸款 |
| 350 | `totalloss` | Total loss of your depot! | My Lord, your investor has betrayed you and has fled with all your money.... | 銀行事件：投資人捲款潛逃，存款全數損失 |
| 351 | `tokus_normal_event_agriculture` | Back to normal at your fields! | A normal summer without extreme weather events. | 農業事件：風調雨順的正常夏季，農產恢復正常 |
| 352 | `tokus_negative_event_agriculture` | Devastating Summer! | A hot summer without rain has ruined your fields. Expect a very low agriculture income. | 農業災害：酷暑乾旱毀壞農田，農業收入大幅下降 |
| 353 | `tokus_positive_event_agriculture` | Good Summer! | The summer has been excellent with periods of sunshine and light rain. Expect a high agriculture income. | 農業豐收：晴雨適中的理想夏季，農業收入增加 |
| 354 | `tokus_normal_event_market` | Back to normal at your markets! | Revenue is back to normal at your markets! | 市場事件：市場稅收恢復正常水準 |
| 355 | `tokus_negative_event_market` | Negative events at your markets! | Fire in the markets! Your tollcollectors are betraying you!   Effects: Your income from your markets will go down consid... | 市場災害：市場失火且稅吏舞弊，商業收入受損 |
| 356 | `tokus_positive_event_market` | Positive events at your markets! | More foreign merchants are coming to your marketplaces! More tolls are collected in the markets! | 市場繁榮：外國商人雲集，市場關稅收入增加 |
| 357 | `tokus_normal_event_harbour` | Back to normal at your harbours! | The fish catch at your harbours has returned to normal!   Effects: Your income from your harbours is restored back to st... | 港口事件：港口漁獲與貿易恢復正常水準 |
| 358 | `tokus_negative_event_harbour` | Negative events at your harbours! | Fire in the docks and fish stocks were poor! | 港口災害：碼頭失火且漁獲欠收，港口收入下降 |
| 359 | `tokus_positive_event_harbour` | Positive events at your harbours! | Large shoals of fish have been discovered! More tolls are collected in the harbours! | 港口繁榮：發現大魚群，港口漁業與關稅收入增加 |
| 360 | `tokus_normal_event_mines` | Back to normal at your mines! | Mine production returns to normal! | 礦業事件：礦場產量恢復正常水準 |
| 361 | `tokus_negative_event_mines` | Disaster at your mines! | Major mining tunnels have collapsed! | 礦業災害：主要礦坑坍塌，礦產收入受損 |
| 362 | `tokus_positive_event_mines` | Positive events at your mines! | New veins of ore discovered in your mine! You are getting rich! | 礦業繁榮：發現新礦脈，礦產收入大幅提升 |
| 363 | `tokus_normal_event_roads` | Back to normal on your roads! | Roads have been restored!   Effects: Your trading income from your roads is restored back to standard levels! | 道路事件：道路修復完成，陸路貿易收入恢復正常 |
| 364 | `tokus_negative_event_roads` | Disaster on your roads! | Terrible storms have made many of your city roads impassable!   Effects: Your trading income from your roads will go dow... | 道路災害：暴風雨沖毀道路，城市間貿易受阻 |
| 365 | `royal_hunt` | Royal Hunt | Your Sovereign and the most important nobles of your lands would like to gather in the wild to enjoy hunting, exercise t... | 是否舉辦皇家狩獵（消耗經費，可獲軍事點數與貴族好感） |
| 366 | `royal_tournament` | Royal Tournament | Heralds of your faction can call nobles from all around the World to gather at the Great Tournament that can take place ... | 是否舉辦皇家比武大會（可獲軍事點數並展現國威） |
| 367 | `trade_fair` | The Great Trade Fair | Your Faction Leader would like to finance a great trade fair in one of the city that he rules. It will attract traders f... | 是否資助舉辦大型貿易集市（可獲政務點數並促進商業） |
| 368 | `holy_council` | Holy Council | Your priests are asking you to organize a holy council in the capital to enforce faith and religion. The effects will be... | 是否於首都召開宗教會議（強化天主教信仰與宗教影響力） |
| 369 | `royal_banquet` | The Great Banquet | A great banquet can take place in your capital and all the nobles living nearby would gladly like to participate to it, ... | 是否於首都舉辦皇家盛宴（凝聚貴族忠誠與聲望） |
| 370 | `royal_justice` | The Great Court of Justice | Your Faction Leader called the Great Court of Justice to settle down all the quarrels existing between the subjects of h... | 是否召開皇家大審判庭（仲裁領地紛爭，可獲政務點數） |
| 371 | `gambler` | Let's gamble! | Sire, take a seat in this nice tavern and play a round quek with me. Just toss a some pieces onto a checkerboard and bet... | 是否在酒館參與賭博（押注 5,000 弗羅林，會扣減政務點數） |
| 372 | `play_lost` | You lost! | Sire, you have lost! Your 5000 Fl. are mine. Maybe you have more luck another day. | 賭博結果：輸掉賭局（損失 5,000 弗羅林） |
| 373 | `play_won` | You won! | Sire, you have won! So take my 5000 Fl.. Maybe i have more luck another day. | 賭博結果：贏得賭局（獲得 5,000 弗羅林） |
| 374 | `dungeon_prepare` | Bring the rebel before the Royal Justice! | Today an despicable subject has been brought into our capital! Decide what you want to do with this rebel: dungeon or pa... | 預備事件：叛逆臣民被押送至首都準備受審（觸發後續選擇） |
| 375 | `dungeon` | Decide my Lord! | Today an despicable subject has been brought before this Royal Justice! Decide what you want to do with this rebel: dung... | 處置不服從的叛逆臣民：選擇關入地牢或予以赦免 |
| 376 | `retire_prepare` | General reaching his Retiring Age! | Today a loyal General has reached his retiring age of 60 years. Decide what you want to do with this honorable general: ... | 預備事件：老將軍年滿 60 歲抵達市政廳（觸發後續退休選擇） |
| 377 | `retire` | Retire this general? | Today a loyal General in retirement age has arrived in our Town Hall! Decide what you want to do with this honorable gen... | 處置屆齡（60 歲）的老將軍：選擇准予榮退或繼續留任 |
| 378 | `draft` | The War Draft! | You have decided to attack an enemy (except the slaves) or an enemy (except the slaves) has decided to attack yourself. ... | 開戰時是否啟動戰時徵召（消耗兵力上限換取軍事點數，扣政務點數） |
| 379 | `tokus_civil_war_prepare` | Offensive to Nobles! | For whatever reason, this man has gravely offended the nobles.  Does he claim divine right though his religion denounces... | 內戰預警：角色嚴重冒犯貴族，引發政治危機 |
| 380 | `tokus_civil_war_start` | Treachery! Rebellion has broken out among the nobles. | What was once a political divide between the King and his noble subjects has widened into a chasm!  Some choose to rally... | 內戰爆發：貴族公開背叛起義，王國陷入動盪 |
| 381 | `tokus_civil_war_total` | Total Revolution!! | The whole Faction is uprising! | 全面內戰：全國各地爆發全面叛亂 |
| 382 | `mercenary_trader` | Offer from a Mercenary Trader | Offer from a Mercenary Trader. | 是否接受傭兵商人的招募／交易提議 |
| 383 | `turmoil_end` | The End of Days are over! | The time of tumult, terror and catastrophes seems to be over. Hopefully it would be the last time....but who knows... | 動盪結束：戰亂、恐慌與災難時期告一段落 |
| 384 | `tokus_moors_king_event` | The Muwahhidi Caliph is dead! | With the death of the late ruler of the Moorish Caliphate, a blood-heir has succeeded to the Throne and continued his fa... | 君主更替：摩爾哈里發國（穆瓦希德王朝）統治者逝世，繼承人即位 |
| 385 | `tokus_portugal_king_event` | The King of Portugal is dead! | With the death of the late ruler of the Kingdom of Portugal, a blood-heir has succeeded to the Throne of the Kingdom and... | 君主更替：葡萄牙王國統治者逝世，繼承人即位 |
| 386 | `tokus_turks_king_event` | The Seljuk Sultan is dead! | With the death of the late ruler of the Seljuk Sultanate, a blood-heir has succeeded to the Sultan's Throne and continue... | 君主更替：塞爾柱蘇丹國統治者逝世，繼承人即位 |
| 387 | `tokus_egypt_king_event` | The Sultan is dead! | With the death of the late ruler of the Sultanate of Egypt, a blood-heir has succeeded to the Throne of the Sultanate an... | 君主更替：埃及蘇丹國（法蒂瑪王朝）統治者逝世，繼承人即位 |
| 388 | `tokus_byzantium_king_event` | The Roman Basileus is dead! | With the death of the late Roman ruler, a blood-heir of his choosing has succeeded to the Throne. The 'election' of the ... | 君主更替：拜占庭帝國（羅馬巴西琉斯）統治者逝世，繼承人即位 |
| 389 | `tokus_russia_king_event` | The Knjaz of Novgorod is dead! | With the death of the late ruler of the Republic of Novgorod, a new Prince has been elected to over-see their Republic. ... | 君主更替：諾夫哥羅德公國（羅斯）統治者逝世，繼承人即位 |
| 390 | `tokus_poland_king_event` | The Polish King is dead! | With the death of the late ruler of the Kingdom and Duchy of Poland, a blood-heir has succeeded to the Throne of the Kin... | 君主更替：波蘭王國統治者逝世，繼承人即位 |
| 391 | `tokus_hungary_king_event` | The King of Hungary is dead! | With the death of the late ruler of the Hungarian Kingdom, a blood-heir has succeeded to the Throne and continued his fa... | 君主更替：匈牙利王國統治者逝世，繼承人即位 |
| 392 | `tokus_hre_king_event` | The Holy Roman Emperor is dead! | With the death of the late ruler of the Germanic 'Holy Roman' Empire, his successor, who was elected by the Electoral Co... | 君主更替：神聖羅馬帝國統治者逝世，繼承人即位 |
| 393 | `tokus_spain_king_event` | The King of Castille-Leon is dead! | With the death of the late ruler of the Kingdom of Castille, a blood-heir has succeeded to the Throne of the Kingdom and... | 君主更替：卡斯提爾-萊昂王國統治者逝世，繼承人即位 |
| 394 | `tokus_france_king_event` | The King of France is dead! | With the death of the late French King, a blood-heir has succeeded to the Kingdom's Throne and continued his family's Dy... | 君主更替：法蘭西王國統治者逝世，繼承人即位 |
| 395 | `tokus_england_king_event` | The King of England is dead! | With the death of the late King of England, a blood-heir has succeeded to the Kingdom's Throne and continued his family'... | 君主更替：英格蘭王國統治者逝世，繼承人即位 |
| 396 | `tokus_scotland_king_event` | The King of Scotland is dead! | With the death of the later ruler of the Kingdom of Scotland, a blood-heir has succeeded to the Throne of the Kingdom an... | 君主更替：蘇格蘭王國統治者逝世，繼承人即位 |
| 397 | `tokus_venice_king_event` | The Venetian Doge is dead! | With the death of the late ruler of the Most Serene Republic of Venice, a new Doge has been elected through  rigorous el... | 君主更替：威尼斯共和國統治者逝世，繼承人即位 |
| 398 | `tokus_milan_king_event` | The Signore di Lombardia is dead! | With the death of the late ruler of the Lombard League, a new 'Signore' has been raised from the members of the League t... | 君主更替：米蘭（倫巴第聯盟）統治者逝世，繼承人即位 |
| 399 | `tokus_sicily_king_event` | The King of Sicily is dead! | With the death of the later ruler of the Kingdom of Sicily, a blood-heir has succeeded to the Throne of the Kingdom and ... | 君主更替：西西里王國統治者逝世，繼承人即位 |
| 400 | `tokus_flanders_king_event` | The Count of Flanders is dead! | With the death of the late Count of Flanders, a blood-heir has succeeded to the Seat of the Countship and continued his ... | 君主更替：法蘭德斯伯國統治者逝世，繼承人即位 |
| 401 | `tokus_kiev_king_event` | The Grand Prince of Kiev is dead! | With the death of the late Grand Prince of Kiev, a blood-heir has succeeded to the Throne and continued his family's Dyn... | 君主更替：基輔羅斯大公國統治者逝世，繼承人即位 |
| 402 | `tokus_ireland_king_event` | The High King of Ireland is dead! | With the death of the late ruler of the Lordship of Ireland, the Irish nobility, Lords, Provincial and Tribal Kings have... | 君主更替：愛爾蘭至高王國統治者逝世，繼承人即位 |
| 403 | `tokus_lit_king_event` | The Grand Duke of Lithuania is dead! | With the death of the late Grand Duke of Lithuania, a blood-heir has succeeded to the Throne and continued his family's ... | 君主更替：立陶宛大公國統治者逝世，繼承人即位 |
| 404 | `tokus_teutons_king_event` | The Hochmeister of Teutonic Order is dead! | With the death of the Teutonic Order's Grandmaster, a successor has been elected to carry the title.  The individual cho... | 君主更替：條頓騎士團統治者逝世，繼承人即位 |
| 405 | `tokus_armenia_king_event` | The Armenian King is dead! | With the death of the late King of Armenia, a blood-heir has succeeded to the Throne and continued his family's Dynasty.... | 君主更替：亞美尼亞王國統治者逝世，繼承人即位 |
| 406 | `tokus_elo_king_event` | The Crusader King is dead! | With the death of the late ruler of the Kingdom of Jerusalem, a blood-heir has succeeded to the Throne and continued his... | 君主更替：耶路撒冷十字軍王國統治者逝世，繼承人即位 |
| 407 | `tokus_denmark_king_event` | The Danish King is dead! | With the death of the late ruler of the Kingdom of Denmark, a blood-heir has succeeded to the Throne and continued his f... | 君主更替：丹麥王國統治者逝世，繼承人即位 |
| 408 | `tokus_norway_king_event` | The Viking King is dead! | With the death of the late ruler of the Kingdom of Norway, a blood-heir has succeeded to the Throne of the Kingdom and c... | 君主更替：挪威（維京）王國統治者逝世，繼承人即位 |
| 409 | `tokus_mongols_king_event` | Mongolian Khan dies! | The Great Khan of the Mongols is dead, a blood-heir has succeeded to the Throne and continued his family's Dynasty.  The... | 君主更替：蒙古帝國（大汗）統治者逝世，繼承人即位 |
| 410 | `tokus_timurids_king_event` | The King of Georgia is dead! | With the death of the late Georgian King, a blood-heir has succeeded to the Throne and continued his family's Dynasty.  ... | 君主更替：喬治亞王國（帖木兒槽位）統治者逝世，繼承人即位 |
| 411 | `princess_local` | A Princess Comes of Age! | This lady of the court is now of age, and thus, a potential bride. Parade her about Europe to meet your political ends, ... | 宮廷事件：本國公主成年，可作為聯姻與外交籌碼 |
| 412 | `tokus_princess_england` | An English Princess Comes of Age! | M'lord, I would inform you that a princess of England has come of age. Unless her father intends to marry her off to the... | 外交訊息：英格蘭公主成年（可進行聯姻外交） |
| 413 | `tokus_princess_france` | A French Princess Comes of Age! | M'lord, I would inform you that a princess of France has come of age. Unless her father intends to marry her off to the ... | 外交訊息：法蘭西公主成年（可進行聯姻外交） |
| 414 | `tokus_princess_hre` | A German Princess Comes of Age! | M'lord, I would inform you that a princess of the Holy Roman Empire has come of age. Unless her father intends to marry ... | 外交訊息：神聖羅馬帝國公主成年（可進行聯姻外交） |
| 415 | `tokus_princess_spain` | A Spaniard Princess Comes of Age! | M'lord, I would inform you that a princess of Castille-Leon has come of age. Unless her father intends to marry her off ... | 外交訊息：卡斯提爾-萊昂公主成年（可進行聯姻外交） |
| 416 | `tokus_princess_portugal` | A Portuguese Princess Comes of Age! | M'lord, I would inform you that a princess of Portugal has come of age. Unless her father intends to marry her off to th... | 外交訊息：葡萄牙公主成年（可進行聯姻外交） |
| 417 | `tokus_princess_sicily` | A Sicilian Princess Comes of Age! | M'lord, I would inform you that a princess of Sicily has come of age. Unless her father intends to marry her off to the ... | 外交訊息：西西里公主成年（可進行聯姻外交） |
| 418 | `tokus_princess_byzantium` | A Roman Princess Comes of Age! | M'lord, I would inform you that a princess of the Romans has come of age. Unless her father intends to marry her off to ... | 外交訊息：拜占庭（羅馬）公主成年（可進行聯姻外交） |
| 419 | `tokus_princess_russia` | A Princess of Novgorod Comes of Age! | M'lord, I would inform you that a princess of Novgorod has come of age. Unless her father intends to marry her off to th... | 外交訊息：諾夫哥羅德公主成年（可進行聯姻外交） |
| 420 | `tokus_princess_denmark` | A Danish Princess Comes of Age! | M'lord, I would inform you that a princess of Denmark has come of age. Unless her father intends to marry her off to the... | 外交訊息：丹麥公主成年（可進行聯姻外交） |
| 421 | `tokus_princess_poland` | A Polish Princess Comes of Age! | M'lord, I would inform you that a princess of Poland has come of age. Unless her father intends to marry her off to the ... | 外交訊息：波蘭公主成年（可進行聯姻外交） |
| 422 | `tokus_princess_hungary` | A Hungarian Princess Comes of Age! | M'lord, I would inform you that a princess of Hungary has come of age. Unless her father intends to marry her off to the... | 外交訊息：匈牙利公主成年（可進行聯姻外交） |
| 423 | `tokus_princess_moors` | A Moorish Princess Comes of Age! | M'lord, I would inform you that a princess of the Moors has come of age. Unless her father intends to marry her off to t... | 外交訊息：摩爾公主成年（可進行聯姻外交） |
| 424 | `tokus_princess_turks` | A Turkish Princess Comes of Age! | M'lord, I would inform you that a princess of the Turks has come of age. Unless her father intends to marry her off to t... | 外交訊息：塞爾柱土耳其公主成年（可進行聯姻外交） |
| 425 | `tokus_princess_egypt` | A Fatimid Princess Comes of Age! | M'lord, I would inform you that a princess of the Fatimids has come of age. Unless her father intends to marry her off t... | 外交訊息：埃及（法蒂瑪）公主成年（可進行聯姻外交） |
| 426 | `tokus_princess_flanders` | A Flemish Princess Comes of Age! | M'lord, I would inform you that a princess of Flanders has come of age. Unless her father intends to marry her off to th... | 外交訊息：法蘭德斯公主成年（可進行聯姻外交） |
| 427 | `tokus_princess_kiev` | A Kievan Princess Comes of Age! | M'lord, I would inform you that a princess of Kievan Rus has come of age. Unless her father intends to marry her off to ... | 外交訊息：基輔羅斯公主成年（可進行聯姻外交） |
| 428 | `tokus_princess_ireland` | An Irish Princess Comes of Age! | M'lord, I would inform you that a princess of Ireland has come of age. Unless her father intends to marry her off to the... | 外交訊息：愛爾蘭公主成年（可進行聯姻外交） |
| 429 | `tokus_princess_lit` | A Lithuanian Princess Comes of Age! | M'lord, I would inform you that a princess of Lithuania has come of age. Unless her father intends to marry her off to t... | 外交訊息：立陶宛公主成年（可進行聯姻外交） |
| 430 | `tokus_princess_teutons` | A Teutonic Princess Comes of Age! | M'lord, I would inform you that a princess of the Teutonic Order has come of age. Unless her father intends to marry her... | 外交訊息：條頓騎士團公主成年（可進行聯姻外交） |
| 431 | `tokus_princess_armenia` | An Armenian Princess Comes of Age! | M'lord, I would inform you that a princess of Armenia has come of age. Unless her father intends to marry her off to the... | 外交訊息：亞美尼亞公主成年（可進行聯姻外交） |
| 432 | `tokus_princess_elo` | A Crusader Princess Comes of Age! | M'lord, I would inform you that a princess of the Kingdom of Jerusalem has come of age. Unless her father intends to mar... | 外交訊息：耶路撒冷王國公主成年（可進行聯姻外交） |
| 433 | `tokus_princess_scotland` | A Scottish Princess Comes of Age! | M'lord, I would inform you that a princess of the Kingdom of Scotland has come of age. Unless her father intends to marr... | 外交訊息：蘇格蘭公主成年（可進行聯姻外交） |
| 434 | `tokus_princess_norway` | A Viking Princess Comes of Age! | M'lord, I would inform you that a princess of Norway has come of age. Unless her father intends to marry her off to the ... | 外交訊息：挪威公主成年（可進行聯姻外交） |
| 435 | `tokus_princess_timurids` | A Georgian Princess Comes of Age! | M'lord, I would inform you that a princess of the Kingdom of Georgia has come of age. Unless her father intends to marry... | 外交訊息：喬治亞王國公主成年（可進行聯姻外交） |
| 436 | `show_unitlimit_0` | Used Military Size | The Used Military Size is _0 | 目前軍事規模／已徵召兵力顯示（0） |
| 437 | `show_unitlimit_5` | Used Military Size | The Used Military Size is _5 | 目前軍事規模／已徵召兵力顯示（5） |
| 438 | `show_factionsize_5` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _5 | 目前最大軍事規模上限顯示（5） |
| 439 | `show_factionsize_10` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _10 | 目前最大軍事規模上限顯示（10） |
| 440 | `show_unitlimit_10` | Used Military Size | The Used Military Size is _10 | 目前軍事規模／已徵召兵力顯示（10） |
| 441 | `show_factionsize_15` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _15 | 目前最大軍事規模上限顯示（15） |
| 442 | `show_unitlimit_15` | Used Military Size | The Used Military Size is _15 | 目前軍事規模／已徵召兵力顯示（15） |
| 443 | `show_factionsize_20` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _20 | 目前最大軍事規模上限顯示（20） |
| 444 | `show_unitlimit_20` | Used Military Size | The Used Military Size is _20 | 目前軍事規模／已徵召兵力顯示（20） |
| 445 | `show_factionsize_25` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _25 | 目前最大軍事規模上限顯示（25） |
| 446 | `show_unitlimit_25` | Used Military Size | The Used Military Size is _25 | 目前軍事規模／已徵召兵力顯示（25） |
| 447 | `show_factionsize_30` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _30 | 目前最大軍事規模上限顯示（30） |
| 448 | `show_unitlimit_30` | Used Military Size | The Used Military Size is _30 | 目前軍事規模／已徵召兵力顯示（30） |
| 449 | `show_factionsize_35` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _35 | 目前最大軍事規模上限顯示（35） |
| 450 | `show_unitlimit_35` | Used Military Size | The Used Military Size is _35 | 目前軍事規模／已徵召兵力顯示（35） |
| 451 | `show_factionsize_40` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _40 | 目前最大軍事規模上限顯示（40） |
| 452 | `show_unitlimit_40` | Used Military Size | The Used Military Size is _40 | 目前軍事規模／已徵召兵力顯示（40） |
| 453 | `show_factionsize_45` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _45 | 目前最大軍事規模上限顯示（45） |
| 454 | `show_unitlimit_45` | Used Military Size | The Used Military Size is _45 | 目前軍事規模／已徵召兵力顯示（45） |
| 455 | `show_factionsize_50` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _50 | 目前最大軍事規模上限顯示（50） |
| 456 | `show_unitlimit_50` | Used Military Size | The Used Military Size is _50 | 目前軍事規模／已徵召兵力顯示（50） |
| 457 | `show_factionsize_55` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _55 | 目前最大軍事規模上限顯示（55） |
| 458 | `show_unitlimit_55` | Used Military Size | The Used Military Size is _55 | 目前軍事規模／已徵召兵力顯示（55） |
| 459 | `show_factionsize_60` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _60 | 目前最大軍事規模上限顯示（60） |
| 460 | `show_unitlimit_60` | Used Military Size | The Used Military Size is _60 | 目前軍事規模／已徵召兵力顯示（60） |
| 461 | `show_factionsize_65` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _65 | 目前最大軍事規模上限顯示（65） |
| 462 | `show_unitlimit_65` | Used Military Size | The Used Military Size is _65 | 目前軍事規模／已徵召兵力顯示（65） |
| 463 | `show_factionsize_70` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _70 | 目前最大軍事規模上限顯示（70） |
| 464 | `show_unitlimit_70` | Used Military Size | The Used Military Size is _70 | 目前軍事規模／已徵召兵力顯示（70） |
| 465 | `show_factionsize_75` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _75 | 目前最大軍事規模上限顯示（75） |
| 466 | `show_unitlimit_75` | Used Military Size | The Used Military Size is _75 | 目前軍事規模／已徵召兵力顯示（75） |
| 467 | `show_factionsize_80` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _80 | 目前最大軍事規模上限顯示（80） |
| 468 | `show_unitlimit_80` | Used Military Size | The Used Military Size is _80 | 目前軍事規模／已徵召兵力顯示（80） |
| 469 | `show_factionsize_85` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _85 | 目前最大軍事規模上限顯示（85） |
| 470 | `show_unitlimit_85` | Used Military Size | The Used Military Size is _85 | 目前軍事規模／已徵召兵力顯示（85） |
| 471 | `show_factionsize_90` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _90 | 目前最大軍事規模上限顯示（90） |
| 472 | `show_unitlimit_90` | Used Military Size | The Used Military Size is _90 | 目前軍事規模／已徵召兵力顯示（90） |
| 473 | `show_factionsize_95` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _95 | 目前最大軍事規模上限顯示（95） |
| 474 | `show_unitlimit_95` | Used Military Size | The Used Military Size is _95 | 目前軍事規模／已徵召兵力顯示（95） |
| 475 | `show_factionsize_100` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _100 | 目前最大軍事規模上限顯示（100） |
| 476 | `show_unitlimit_100` | Used Military Size | The Used Military Size is _100 | 目前軍事規模／已徵召兵力顯示（100） |
| 477 | `show_factionsize_105` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _105 | 目前最大軍事規模上限顯示（105） |
| 478 | `show_unitlimit_105` | Used Military Size | The Used Military Size is _105 | 目前軍事規模／已徵召兵力顯示（105） |
| 479 | `show_factionsize_110` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _110 | 目前最大軍事規模上限顯示（110） |
| 480 | `show_unitlimit_110` | Used Military Size | The Used Military Size is _110 | 目前軍事規模／已徵召兵力顯示（110） |
| 481 | `show_factionsize_115` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _115 | 目前最大軍事規模上限顯示（115） |
| 482 | `show_unitlimit_115` | Used Military Size | The Used Military Size is _115 | 目前軍事規模／已徵召兵力顯示（115） |
| 483 | `show_factionsize_120` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _120 | 目前最大軍事規模上限顯示（120） |
| 484 | `show_unitlimit_120` | Used Military Size | The Used Military Size is _120 | 目前軍事規模／已徵召兵力顯示（120） |
| 485 | `show_factionsize_125` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _125 | 目前最大軍事規模上限顯示（125） |
| 486 | `show_unitlimit_125` | Used Military Size | The Used Military Size is _125 | 目前軍事規模／已徵召兵力顯示（125） |
| 487 | `show_factionsize_130` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _130 | 目前最大軍事規模上限顯示（130） |
| 488 | `show_unitlimit_130` | Used Military Size | The Used Military Size is _130 | 目前軍事規模／已徵召兵力顯示（130） |
| 489 | `show_factionsize_135` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _135 | 目前最大軍事規模上限顯示（135） |
| 490 | `show_unitlimit_135` | Used Military Size | The Used Military Size is _135 | 目前軍事規模／已徵召兵力顯示（135） |
| 491 | `show_factionsize_140` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _140 | 目前最大軍事規模上限顯示（140） |
| 492 | `show_unitlimit_140` | Used Military Size | The Used Military Size is _140 | 目前軍事規模／已徵召兵力顯示（140） |
| 493 | `show_factionsize_145` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _145 | 目前最大軍事規模上限顯示（145） |
| 494 | `show_unitlimit_145` | Used Military Size | The Used Military Size is _145 | 目前軍事規模／已徵召兵力顯示（145） |
| 495 | `show_factionsize_150` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _150 | 目前最大軍事規模上限顯示（150） |
| 496 | `show_unitlimit_150` | Used Military Size | The Used Military Size is _150 | 目前軍事規模／已徵召兵力顯示（150） |
| 497 | `show_factionsize_155` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _155 | 目前最大軍事規模上限顯示（155） |
| 498 | `show_unitlimit_155` | Used Military Size | The Used Military Size is _155 | 目前軍事規模／已徵召兵力顯示（155） |
| 499 | `show_factionsize_160` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _160 | 目前最大軍事規模上限顯示（160） |
| 500 | `show_unitlimit_160` | Used Military Size | The Used Military Size is _160 | 目前軍事規模／已徵召兵力顯示（160） |
| 501 | `show_factionsize_165` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _165 | 目前最大軍事規模上限顯示（165） |
| 502 | `show_unitlimit_165` | Used Military Size | The Used Military Size is _165 | 目前軍事規模／已徵召兵力顯示（165） |
| 503 | `show_factionsize_170` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _170 | 目前最大軍事規模上限顯示（170） |
| 504 | `show_unitlimit_170` | Used Military Size | The Used Military Size is _170 | 目前軍事規模／已徵召兵力顯示（170） |
| 505 | `show_factionsize_175` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _175 | 目前最大軍事規模上限顯示（175） |
| 506 | `show_unitlimit_175` | Used Military Size | The Used Military Size is _175 | 目前軍事規模／已徵召兵力顯示（175） |
| 507 | `show_factionsize_180` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _180 | 目前最大軍事規模上限顯示（180） |
| 508 | `show_unitlimit_180` | Used Military Size | The Used Military Size is _180 | 目前軍事規模／已徵召兵力顯示（180） |
| 509 | `show_factionsize_185` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _185 | 目前最大軍事規模上限顯示（185） |
| 510 | `show_unitlimit_185` | Used Military Size | The Used Military Size is _185 | 目前軍事規模／已徵召兵力顯示（185） |
| 511 | `show_factionsize_190` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _190 | 目前最大軍事規模上限顯示（190） |
| 512 | `show_unitlimit_190` | Used Military Size | The Used Military Size is _190 | 目前軍事規模／已徵召兵力顯示（190） |
| 513 | `show_factionsize_195` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _195 | 目前最大軍事規模上限顯示（195） |
| 514 | `show_unitlimit_195` | Used Military Size | The Used Military Size is _195 | 目前軍事規模／已徵召兵力顯示（195） |
| 515 | `show_factionsize_200` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _200 | 目前最大軍事規模上限顯示（200） |
| 516 | `show_unitlimit_200` | Used Military Size | The Used Military Size is _200 | 目前軍事規模／已徵召兵力顯示（200） |
| 517 | `show_factionsize_205` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _205 | 目前最大軍事規模上限顯示（205） |
| 518 | `show_unitlimit_205` | Used Military Size | The Used Military Size is _205 | 目前軍事規模／已徵召兵力顯示（205） |
| 519 | `show_factionsize_210` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _210 | 目前最大軍事規模上限顯示（210） |
| 520 | `show_unitlimit_210` | Used Military Size | The Used Military Size is _210 | 目前軍事規模／已徵召兵力顯示（210） |
| 521 | `show_factionsize_215` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _215 | 目前最大軍事規模上限顯示（215） |
| 522 | `show_unitlimit_215` | Used Military Size | The Used Military Size is _215 | 目前軍事規模／已徵召兵力顯示（215） |
| 523 | `show_factionsize_220` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _220 | 目前最大軍事規模上限顯示（220） |
| 524 | `show_unitlimit_220` | Used Military Size | The Used Military Size is _220 | 目前軍事規模／已徵召兵力顯示（220） |
| 525 | `show_factionsize_225` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _225 | 目前最大軍事規模上限顯示（225） |
| 526 | `show_unitlimit_225` | Used Military Size | The Used Military Size is _225 | 目前軍事規模／已徵召兵力顯示（225） |
| 527 | `show_factionsize_230` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _230 | 目前最大軍事規模上限顯示（230） |
| 528 | `show_unitlimit_230` | Used Military Size | The Used Military Size is _230 | 目前軍事規模／已徵召兵力顯示（230） |
| 529 | `show_factionsize_235` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _235 | 目前最大軍事規模上限顯示（235） |
| 530 | `show_unitlimit_235` | Used Military Size | The Used Military Size is _235 | 目前軍事規模／已徵召兵力顯示（235） |
| 531 | `show_factionsize_240` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _240 | 目前最大軍事規模上限顯示（240） |
| 532 | `show_unitlimit_240` | Used Military Size | The Used Military Size is _240 | 目前軍事規模／已徵召兵力顯示（240） |
| 533 | `show_factionsize_245` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _245 | 目前最大軍事規模上限顯示（245） |
| 534 | `show_unitlimit_245` | Used Military Size | The Used Military Size is _245 | 目前軍事規模／已徵召兵力顯示（245） |
| 535 | `show_factionsize_250` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _250 | 目前最大軍事規模上限顯示（250） |
| 536 | `show_unitlimit_250` | Used Military Size | The Used Military Size is _250 | 目前軍事規模／已徵召兵力顯示（250） |
| 537 | `show_factionsize_255` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _255 | 目前最大軍事規模上限顯示（255） |
| 538 | `show_unitlimit_255` | Used Military Size | The Used Military Size is _255 | 目前軍事規模／已徵召兵力顯示（255） |
| 539 | `show_factionsize_260` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _260 | 目前最大軍事規模上限顯示（260） |
| 540 | `show_unitlimit_260` | Used Military Size | The Used Military Size is _260 | 目前軍事規模／已徵召兵力顯示（260） |
| 541 | `show_factionsize_265` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _265 | 目前最大軍事規模上限顯示（265） |
| 542 | `show_unitlimit_265` | Used Military Size | The Used Military Size is _265 | 目前軍事規模／已徵召兵力顯示（265） |
| 543 | `show_factionsize_270` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _270 | 目前最大軍事規模上限顯示（270） |
| 544 | `show_unitlimit_270` | Used Military Size | The Used Military Size is _270 | 目前軍事規模／已徵召兵力顯示（270） |
| 545 | `show_factionsize_275` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _275 | 目前最大軍事規模上限顯示（275） |
| 546 | `show_unitlimit_275` | Used Military Size | The Used Military Size is _275 | 目前軍事規模／已徵召兵力顯示（275） |
| 547 | `show_factionsize_280` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _280 | 目前最大軍事規模上限顯示（280） |
| 548 | `show_unitlimit_280` | Used Military Size | The Used Military Size is _280 | 目前軍事規模／已徵召兵力顯示（280） |
| 549 | `show_factionsize_285` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _285 | 目前最大軍事規模上限顯示（285） |
| 550 | `show_unitlimit_285` | Used Military Size | The Used Military Size is _285 | 目前軍事規模／已徵召兵力顯示（285） |
| 551 | `show_factionsize_290` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _290 | 目前最大軍事規模上限顯示（290） |
| 552 | `show_unitlimit_290` | Used Military Size | The Used Military Size is _290 | 目前軍事規模／已徵召兵力顯示（290） |
| 553 | `show_factionsize_295` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _295 | 目前最大軍事規模上限顯示（295） |
| 554 | `show_unitlimit_295` | Used Military Size | The Used Military Size is _295 | 目前軍事規模／已徵召兵力顯示（295） |
| 555 | `show_factionsize_300` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _300 | 目前最大軍事規模上限顯示（300） |
| 556 | `show_unitlimit_300` | Used Military Size | The Used Military Size is _300 | 目前軍事規模／已徵召兵力顯示（300） |
| 557 | `show_factionsize_305` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _305 | 目前最大軍事規模上限顯示（305） |
| 558 | `show_unitlimit_305` | Used Military Size | The Used Military Size is _305 | 目前軍事規模／已徵召兵力顯示（305） |
| 559 | `show_factionsize_310` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _310 | 目前最大軍事規模上限顯示（310） |
| 560 | `show_unitlimit_310` | Used Military Size | The Used Military Size is _310 | 目前軍事規模／已徵召兵力顯示（310） |
| 561 | `show_factionsize_315` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _315 | 目前最大軍事規模上限顯示（315） |
| 562 | `show_unitlimit_315` | Used Military Size | The Used Military Size is _315 | 目前軍事規模／已徵召兵力顯示（315） |
| 563 | `show_factionsize_320` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _320 | 目前最大軍事規模上限顯示（320） |
| 564 | `show_unitlimit_320` | Used Military Size | The Used Military Size is _320 | 目前軍事規模／已徵召兵力顯示（320） |
| 565 | `show_factionsize_325` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _325 | 目前最大軍事規模上限顯示（325） |
| 566 | `show_unitlimit_325` | Used Military Size | The Used Military Size is _325 | 目前軍事規模／已徵召兵力顯示（325） |
| 567 | `show_factionsize_330` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _330 | 目前最大軍事規模上限顯示（330） |
| 568 | `show_unitlimit_330` | Used Military Size | The Used Military Size is _330 | 目前軍事規模／已徵召兵力顯示（330） |
| 569 | `show_factionsize_335` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _335 | 目前最大軍事規模上限顯示（335） |
| 570 | `show_unitlimit_335` | Used Military Size | The Used Military Size is _335 | 目前軍事規模／已徵召兵力顯示（335） |
| 571 | `show_factionsize_340` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _340 | 目前最大軍事規模上限顯示（340） |
| 572 | `show_unitlimit_340` | Used Military Size | The Used Military Size is _340 | 目前軍事規模／已徵召兵力顯示（340） |
| 573 | `show_factionsize_345` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _345 | 目前最大軍事規模上限顯示（345） |
| 574 | `show_unitlimit_345` | Used Military Size | The Used Military Size is _345 | 目前軍事規模／已徵召兵力顯示（345） |
| 575 | `show_factionsize_350` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _350 | 目前最大軍事規模上限顯示（350） |
| 576 | `show_unitlimit_350` | Used Military Size | The Used Military Size is _350 | 目前軍事規模／已徵召兵力顯示（350） |
| 577 | `show_factionsize_355` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _355 | 目前最大軍事規模上限顯示（355） |
| 578 | `show_unitlimit_355` | Used Military Size | The Used Military Size is _355 | 目前軍事規模／已徵召兵力顯示（355） |
| 579 | `show_factionsize_360` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _360 | 目前最大軍事規模上限顯示（360） |
| 580 | `show_unitlimit_360` | Used Military Size | The Used Military Size is _360 | 目前軍事規模／已徵召兵力顯示（360） |
| 581 | `show_factionsize_365` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _365 | 目前最大軍事規模上限顯示（365） |
| 582 | `show_unitlimit_365` | Used Military Size | The Used Military Size is _365 | 目前軍事規模／已徵召兵力顯示（365） |
| 583 | `show_factionsize_370` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _370 | 目前最大軍事規模上限顯示（370） |
| 584 | `show_unitlimit_370` | Used Military Size | The Used Military Size is _370 | 目前軍事規模／已徵召兵力顯示（370） |
| 585 | `show_factionsize_375` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _375 | 目前最大軍事規模上限顯示（375） |
| 586 | `show_unitlimit_375` | Used Military Size | The Used Military Size is _375 | 目前軍事規模／已徵召兵力顯示（375） |
| 587 | `show_factionsize_380` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _380 | 目前最大軍事規模上限顯示（380） |
| 588 | `show_unitlimit_380` | Used Military Size | The Used Military Size is _380 | 目前軍事規模／已徵召兵力顯示（380） |
| 589 | `show_factionsize_385` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _385 | 目前最大軍事規模上限顯示（385） |
| 590 | `show_unitlimit_385` | Used Military Size | The Used Military Size is _385 | 目前軍事規模／已徵召兵力顯示（385） |
| 591 | `show_factionsize_390` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _390 | 目前最大軍事規模上限顯示（390） |
| 592 | `show_unitlimit_390` | Used Military Size | The Used Military Size is _390 | 目前軍事規模／已徵召兵力顯示（390） |
| 593 | `show_factionsize_395` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _395 | 目前最大軍事規模上限顯示（395） |
| 594 | `show_unitlimit_395` | Used Military Size | The Used Military Size is _395 | 目前軍事規模／已徵召兵力顯示（395） |
| 595 | `show_factionsize_400` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _400 | 目前最大軍事規模上限顯示（400） |
| 596 | `show_unitlimit_400` | Used Military Size | The Used Military Size is _400 | 目前軍事規模／已徵召兵力顯示（400） |
| 597 | `show_factionsize_405` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _405 | 目前最大軍事規模上限顯示（405） |
| 598 | `show_unitlimit_405` | Used Military Size | The Used Military Size is _405 | 目前軍事規模／已徵召兵力顯示（405） |
| 599 | `show_factionsize_410` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _410 | 目前最大軍事規模上限顯示（410） |
| 600 | `show_unitlimit_410` | Used Military Size | The Used Military Size is _410 | 目前軍事規模／已徵召兵力顯示（410） |
| 601 | `show_factionsize_415` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _415 | 目前最大軍事規模上限顯示（415） |
| 602 | `show_unitlimit_415` | Used Military Size | The Used Military Size is _415 | 目前軍事規模／已徵召兵力顯示（415） |
| 603 | `show_factionsize_420` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _420 | 目前最大軍事規模上限顯示（420） |
| 604 | `show_unitlimit_420` | Used Military Size | The Used Military Size is _420 | 目前軍事規模／已徵召兵力顯示（420） |
| 605 | `show_factionsize_425` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _425 | 目前最大軍事規模上限顯示（425） |
| 606 | `show_unitlimit_425` | Used Military Size | The Used Military Size is _425 | 目前軍事規模／已徵召兵力顯示（425） |
| 607 | `show_factionsize_430` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _430 | 目前最大軍事規模上限顯示（430） |
| 608 | `show_unitlimit_430` | Used Military Size | The Used Military Size is _430 | 目前軍事規模／已徵召兵力顯示（430） |
| 609 | `show_factionsize_435` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _435 | 目前最大軍事規模上限顯示（435） |
| 610 | `show_unitlimit_435` | Used Military Size | The Used Military Size is _435 | 目前軍事規模／已徵召兵力顯示（435） |
| 611 | `show_factionsize_440` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _440 | 目前最大軍事規模上限顯示（440） |
| 612 | `show_unitlimit_440` | Used Military Size | The Used Military Size is _440 | 目前軍事規模／已徵召兵力顯示（440） |
| 613 | `show_factionsize_445` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _445 | 目前最大軍事規模上限顯示（445） |
| 614 | `show_unitlimit_445` | Used Military Size | The Used Military Size is _445 | 目前軍事規模／已徵召兵力顯示（445） |
| 615 | `show_factionsize_450` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _450 | 目前最大軍事規模上限顯示（450） |
| 616 | `show_unitlimit_450` | Used Military Size | The Used Military Size is _450 | 目前軍事規模／已徵召兵力顯示（450） |
| 617 | `show_factionsize_455` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _455 | 目前最大軍事規模上限顯示（455） |
| 618 | `show_unitlimit_455` | Used Military Size | The Used Military Size is _455 | 目前軍事規模／已徵召兵力顯示（455） |
| 619 | `show_factionsize_460` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _460 | 目前最大軍事規模上限顯示（460） |
| 620 | `show_unitlimit_460` | Used Military Size | The Used Military Size is _460 | 目前軍事規模／已徵召兵力顯示（460） |
| 621 | `show_factionsize_465` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _465 | 目前最大軍事規模上限顯示（465） |
| 622 | `show_unitlimit_465` | Used Military Size | The Used Military Size is _465 | 目前軍事規模／已徵召兵力顯示（465） |
| 623 | `show_factionsize_470` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _470 | 目前最大軍事規模上限顯示（470） |
| 624 | `show_unitlimit_470` | Used Military Size | The Used Military Size is _470 | 目前軍事規模／已徵召兵力顯示（470） |
| 625 | `show_factionsize_475` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _475 | 目前最大軍事規模上限顯示（475） |
| 626 | `show_unitlimit_475` | Used Military Size | The Used Military Size is _475 | 目前軍事規模／已徵召兵力顯示（475） |
| 627 | `show_factionsize_480` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _480 | 目前最大軍事規模上限顯示（480） |
| 628 | `show_unitlimit_480` | Used Military Size | The Used Military Size is _480 | 目前軍事規模／已徵召兵力顯示（480） |
| 629 | `show_factionsize_485` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _485 | 目前最大軍事規模上限顯示（485） |
| 630 | `show_unitlimit_485` | Used Military Size | The Used Military Size is _485 | 目前軍事規模／已徵召兵力顯示（485） |
| 631 | `show_factionsize_490` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _490 | 目前最大軍事規模上限顯示（490） |
| 632 | `show_unitlimit_490` | Used Military Size | The Used Military Size is _490 | 目前軍事規模／已徵召兵力顯示（490） |
| 633 | `show_factionsize_495` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _495 | 目前最大軍事規模上限顯示（495） |
| 634 | `show_unitlimit_495` | Used Military Size | The Used Military Size is _495 | 目前軍事規模／已徵召兵力顯示（495） |
| 635 | `show_factionsize_500` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _500 | 目前最大軍事規模上限顯示（500） |
| 636 | `show_unitlimit_500` | Used Military Size | The Used Military Size is _500 | 目前軍事規模／已徵召兵力顯示（500） |
| 637 | `show_factionsize_505` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _505 | 目前最大軍事規模上限顯示（505） |
| 638 | `show_unitlimit_505` | Used Military Size | The Used Military Size is _505 | 目前軍事規模／已徵召兵力顯示（505） |
| 639 | `show_factionsize_510` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _510 | 目前最大軍事規模上限顯示（510） |
| 640 | `show_unitlimit_510` | Used Military Size | The Used Military Size is _510 | 目前軍事規模／已徵召兵力顯示（510） |
| 641 | `show_factionsize_515` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _515 | 目前最大軍事規模上限顯示（515） |
| 642 | `show_unitlimit_515` | Used Military Size | The Used Military Size is _515 | 目前軍事規模／已徵召兵力顯示（515） |
| 643 | `show_factionsize_520` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _520 | 目前最大軍事規模上限顯示（520） |
| 644 | `show_unitlimit_520` | Used Military Size | The Used Military Size is _520 | 目前軍事規模／已徵召兵力顯示（520） |
| 645 | `show_factionsize_525` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _525 | 目前最大軍事規模上限顯示（525） |
| 646 | `show_unitlimit_525` | Used Military Size | The Used Military Size is _525 | 目前軍事規模／已徵召兵力顯示（525） |
| 647 | `show_factionsize_530` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _530 | 目前最大軍事規模上限顯示（530） |
| 648 | `show_unitlimit_530` | Used Military Size | The Used Military Size is _530 | 目前軍事規模／已徵召兵力顯示（530） |
| 649 | `show_factionsize_535` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _535 | 目前最大軍事規模上限顯示（535） |
| 650 | `show_unitlimit_535` | Used Military Size | The Used Military Size is _535 | 目前軍事規模／已徵召兵力顯示（535） |
| 651 | `show_factionsize_540` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _540 | 目前最大軍事規模上限顯示（540） |
| 652 | `show_unitlimit_540` | Used Military Size | The Used Military Size is _540 | 目前軍事規模／已徵召兵力顯示（540） |
| 653 | `show_factionsize_545` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _545 | 目前最大軍事規模上限顯示（545） |
| 654 | `show_unitlimit_545` | Used Military Size | The Used Military Size is _545 | 目前軍事規模／已徵召兵力顯示（545） |
| 655 | `show_factionsize_550` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _550 | 目前最大軍事規模上限顯示（550） |
| 656 | `show_unitlimit_550` | Used Military Size | The Used Military Size is _550 | 目前軍事規模／已徵召兵力顯示（550） |
| 657 | `show_factionsize_555` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _555 | 目前最大軍事規模上限顯示（555） |
| 658 | `show_unitlimit_555` | Used Military Size | The Used Military Size is _555 | 目前軍事規模／已徵召兵力顯示（555） |
| 659 | `show_factionsize_560` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _560 | 目前最大軍事規模上限顯示（560） |
| 660 | `show_unitlimit_560` | Used Military Size | The Used Military Size is _560 | 目前軍事規模／已徵召兵力顯示（560） |
| 661 | `show_factionsize_565` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _565 | 目前最大軍事規模上限顯示（565） |
| 662 | `show_unitlimit_565` | Used Military Size | The Used Military Size is _565 | 目前軍事規模／已徵召兵力顯示（565） |
| 663 | `show_factionsize_570` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _570 | 目前最大軍事規模上限顯示（570） |
| 664 | `show_unitlimit_570` | Used Military Size | The Used Military Size is _570 | 目前軍事規模／已徵召兵力顯示（570） |
| 665 | `show_factionsize_575` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _575 | 目前最大軍事規模上限顯示（575） |
| 666 | `show_unitlimit_575` | Used Military Size | The Used Military Size is _575 | 目前軍事規模／已徵召兵力顯示（575） |
| 667 | `show_factionsize_580` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _580 | 目前最大軍事規模上限顯示（580） |
| 668 | `show_unitlimit_580` | Used Military Size | The Used Military Size is _580 | 目前軍事規模／已徵召兵力顯示（580） |
| 669 | `show_factionsize_585` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _585 | 目前最大軍事規模上限顯示（585） |
| 670 | `show_unitlimit_585` | Used Military Size | The Used Military Size is _585 | 目前軍事規模／已徵召兵力顯示（585） |
| 671 | `show_factionsize_590` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _590 | 目前最大軍事規模上限顯示（590） |
| 672 | `show_unitlimit_590` | Used Military Size | The Used Military Size is _590 | 目前軍事規模／已徵召兵力顯示（590） |
| 673 | `show_factionsize_595` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _595 | 目前最大軍事規模上限顯示（595） |
| 674 | `show_unitlimit_595` | Used Military Size | The Used Military Size is _595 | 目前軍事規模／已徵召兵力顯示（595） |
| 675 | `show_factionsize_600` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _600 | 目前最大軍事規模上限顯示（600） |
| 676 | `show_unitlimit_600` | Used Military Size | The Used Military Size is _600 | 目前軍事規模／已徵召兵力顯示（600） |
| 677 | `show_factionsize_605` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _605 | 目前最大軍事規模上限顯示（605） |
| 678 | `show_unitlimit_605` | Used Military Size | The Used Military Size is _605 | 目前軍事規模／已徵召兵力顯示（605） |
| 679 | `show_factionsize_610` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _610 | 目前最大軍事規模上限顯示（610） |
| 680 | `show_unitlimit_610` | Used Military Size | The Used Military Size is _610 | 目前軍事規模／已徵召兵力顯示（610） |
| 681 | `show_factionsize_615` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _615 | 目前最大軍事規模上限顯示（615） |
| 682 | `show_unitlimit_615` | Used Military Size | The Used Military Size is _615 | 目前軍事規模／已徵召兵力顯示（615） |
| 683 | `show_factionsize_620` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _620 | 目前最大軍事規模上限顯示（620） |
| 684 | `show_unitlimit_620` | Used Military Size | The Used Military Size is _620 | 目前軍事規模／已徵召兵力顯示（620） |
| 685 | `show_factionsize_625` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _625 | 目前最大軍事規模上限顯示（625） |
| 686 | `show_unitlimit_625` | Used Military Size | The Used Military Size is _625 | 目前軍事規模／已徵召兵力顯示（625） |
| 687 | `show_factionsize_630` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _630 | 目前最大軍事規模上限顯示（630） |
| 688 | `show_unitlimit_630` | Used Military Size | The Used Military Size is _630 | 目前軍事規模／已徵召兵力顯示（630） |
| 689 | `show_factionsize_635` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _635 | 目前最大軍事規模上限顯示（635） |
| 690 | `show_unitlimit_635` | Used Military Size | The Used Military Size is _635 | 目前軍事規模／已徵召兵力顯示（635） |
| 691 | `show_factionsize_640` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _640 | 目前最大軍事規模上限顯示（640） |
| 692 | `show_unitlimit_640` | Used Military Size | The Used Military Size is _640 | 目前軍事規模／已徵召兵力顯示（640） |
| 693 | `show_factionsize_645` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _645 | 目前最大軍事規模上限顯示（645） |
| 694 | `show_unitlimit_645` | Used Military Size | The Used Military Size is _645 | 目前軍事規模／已徵召兵力顯示（645） |
| 695 | `show_factionsize_650` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _650 | 目前最大軍事規模上限顯示（650） |
| 696 | `show_unitlimit_650` | Used Military Size | The Used Military Size is _650 | 目前軍事規模／已徵召兵力顯示（650） |
| 697 | `show_factionsize_655` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _655 | 目前最大軍事規模上限顯示（655） |
| 698 | `show_unitlimit_655` | Used Military Size | The Used Military Size is _655 | 目前軍事規模／已徵召兵力顯示（655） |
| 699 | `show_factionsize_660` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _660 | 目前最大軍事規模上限顯示（660） |
| 700 | `show_unitlimit_660` | Used Military Size | The Used Military Size is _660 | 目前軍事規模／已徵召兵力顯示（660） |
| 701 | `show_factionsize_665` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _665 | 目前最大軍事規模上限顯示（665） |
| 702 | `show_unitlimit_665` | Used Military Size | The Used Military Size is _665 | 目前軍事規模／已徵召兵力顯示（665） |
| 703 | `show_factionsize_670` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _670 | 目前最大軍事規模上限顯示（670） |
| 704 | `show_unitlimit_670` | Used Military Size | The Used Military Size is _670 | 目前軍事規模／已徵召兵力顯示（670） |
| 705 | `show_factionsize_675` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _675 | 目前最大軍事規模上限顯示（675） |
| 706 | `show_unitlimit_675` | Used Military Size | The Used Military Size is _675 | 目前軍事規模／已徵召兵力顯示（675） |
| 707 | `show_factionsize_680` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _680 | 目前最大軍事規模上限顯示（680） |
| 708 | `show_unitlimit_680` | Used Military Size | The Used Military Size is _680 | 目前軍事規模／已徵召兵力顯示（680） |
| 709 | `show_factionsize_685` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _685 | 目前最大軍事規模上限顯示（685） |
| 710 | `show_unitlimit_685` | Used Military Size | The Used Military Size is _685 | 目前軍事規模／已徵召兵力顯示（685） |
| 711 | `show_factionsize_690` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _690 | 目前最大軍事規模上限顯示（690） |
| 712 | `show_unitlimit_690` | Used Military Size | The Used Military Size is _690 | 目前軍事規模／已徵召兵力顯示（690） |
| 713 | `show_factionsize_695` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _695 | 目前最大軍事規模上限顯示（695） |
| 714 | `show_unitlimit_695` | Used Military Size | The Used Military Size is _695 | 目前軍事規模／已徵召兵力顯示（695） |
| 715 | `show_factionsize_700` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _700 | 目前最大軍事規模上限顯示（700） |
| 716 | `show_unitlimit_700` | Used Military Size | The Used Military Size is _700 | 目前軍事規模／已徵召兵力顯示（700） |
| 717 | `show_factionsize_705` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _705 | 目前最大軍事規模上限顯示（705） |
| 718 | `show_unitlimit_705` | Used Military Size | The Used Military Size is _705 | 目前軍事規模／已徵召兵力顯示（705） |
| 719 | `show_factionsize_710` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _710 | 目前最大軍事規模上限顯示（710） |
| 720 | `show_unitlimit_710` | Used Military Size | The Used Military Size is _710 | 目前軍事規模／已徵召兵力顯示（710） |
| 721 | `show_factionsize_715` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _715 | 目前最大軍事規模上限顯示（715） |
| 722 | `show_unitlimit_715` | Used Military Size | The Used Military Size is _715 | 目前軍事規模／已徵召兵力顯示（715） |
| 723 | `show_factionsize_720` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _720 | 目前最大軍事規模上限顯示（720） |
| 724 | `show_unitlimit_720` | Used Military Size | The Used Military Size is _720 | 目前軍事規模／已徵召兵力顯示（720） |
| 725 | `show_factionsize_725` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _725 | 目前最大軍事規模上限顯示（725） |
| 726 | `show_unitlimit_725` | Used Military Size | The Used Military Size is _725 | 目前軍事規模／已徵召兵力顯示（725） |
| 727 | `show_factionsize_730` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _730 | 目前最大軍事規模上限顯示（730） |
| 728 | `show_unitlimit_730` | Used Military Size | The Used Military Size is _730 | 目前軍事規模／已徵召兵力顯示（730） |
| 729 | `show_factionsize_735` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _735 | 目前最大軍事規模上限顯示（735） |
| 730 | `show_unitlimit_735` | Used Military Size | The Used Military Size is _735 | 目前軍事規模／已徵召兵力顯示（735） |
| 731 | `show_factionsize_740` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _740 | 目前最大軍事規模上限顯示（740） |
| 732 | `show_unitlimit_740` | Used Military Size | The Used Military Size is _740 | 目前軍事規模／已徵召兵力顯示（740） |
| 733 | `show_factionsize_745` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _745 | 目前最大軍事規模上限顯示（745） |
| 734 | `show_unitlimit_745` | Used Military Size | The Used Military Size is _745 | 目前軍事規模／已徵召兵力顯示（745） |
| 735 | `show_factionsize_750` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _750 | 目前最大軍事規模上限顯示（750） |
| 736 | `show_unitlimit_750` | Used Military Size | The Used Military Size is _750 | 目前軍事規模／已徵召兵力顯示（750） |
| 737 | `show_factionsize_755` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _755 | 目前最大軍事規模上限顯示（755） |
| 738 | `show_unitlimit_755` | Used Military Size | The Used Military Size is _755 | 目前軍事規模／已徵召兵力顯示（755） |
| 739 | `show_factionsize_760` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _760 | 目前最大軍事規模上限顯示（760） |
| 740 | `show_unitlimit_760` | Used Military Size | The Used Military Size is _760 | 目前軍事規模／已徵召兵力顯示（760） |
| 741 | `show_factionsize_765` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _765 | 目前最大軍事規模上限顯示（765） |
| 742 | `show_unitlimit_765` | Used Military Size | The Used Military Size is _765 | 目前軍事規模／已徵召兵力顯示（765） |
| 743 | `show_factionsize_770` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _770 | 目前最大軍事規模上限顯示（770） |
| 744 | `show_unitlimit_770` | Used Military Size | The Used Military Size is _770 | 目前軍事規模／已徵召兵力顯示（770） |
| 745 | `show_factionsize_775` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _775 | 目前最大軍事規模上限顯示（775） |
| 746 | `show_unitlimit_775` | Used Military Size | The Used Military Size is _775 | 目前軍事規模／已徵召兵力顯示（775） |
| 747 | `show_factionsize_780` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _780 | 目前最大軍事規模上限顯示（780） |
| 748 | `show_unitlimit_780` | Used Military Size | The Used Military Size is _780 | 目前軍事規模／已徵召兵力顯示（780） |
| 749 | `show_factionsize_785` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _785 | 目前最大軍事規模上限顯示（785） |
| 750 | `show_unitlimit_785` | Used Military Size | The Used Military Size is _785 | 目前軍事規模／已徵召兵力顯示（785） |
| 751 | `show_factionsize_790` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _790 | 目前最大軍事規模上限顯示（790） |
| 752 | `show_unitlimit_790` | Used Military Size | The Used Military Size is _790 | 目前軍事規模／已徵召兵力顯示（790） |
| 753 | `show_factionsize_795` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _795 | 目前最大軍事規模上限顯示（795） |
| 754 | `show_unitlimit_795` | Used Military Size | The Used Military Size is _795 | 目前軍事規模／已徵召兵力顯示（795） |
| 755 | `show_factionsize_800` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _800 | 目前最大軍事規模上限顯示（800） |
| 756 | `show_unitlimit_800` | Used Military Size | The Used Military Size is _800 | 目前軍事規模／已徵召兵力顯示（800） |
| 757 | `show_factionsize_805` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _805 | 目前最大軍事規模上限顯示（805） |
| 758 | `show_unitlimit_805` | Used Military Size | The Used Military Size is _805 | 目前軍事規模／已徵召兵力顯示（805） |
| 759 | `show_factionsize_810` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _810 | 目前最大軍事規模上限顯示（810） |
| 760 | `show_unitlimit_810` | Used Military Size | The Used Military Size is _810 | 目前軍事規模／已徵召兵力顯示（810） |
| 761 | `show_factionsize_815` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _815 | 目前最大軍事規模上限顯示（815） |
| 762 | `show_unitlimit_815` | Used Military Size | The Used Military Size is _815 | 目前軍事規模／已徵召兵力顯示（815） |
| 763 | `show_factionsize_820` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _820 | 目前最大軍事規模上限顯示（820） |
| 764 | `show_unitlimit_820` | Used Military Size | The Used Military Size is _820 | 目前軍事規模／已徵召兵力顯示（820） |
| 765 | `show_factionsize_825` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _825 | 目前最大軍事規模上限顯示（825） |
| 766 | `show_unitlimit_825` | Used Military Size | The Used Military Size is _825 | 目前軍事規模／已徵召兵力顯示（825） |
| 767 | `show_factionsize_830` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _830 | 目前最大軍事規模上限顯示（830） |
| 768 | `show_unitlimit_830` | Used Military Size | The Used Military Size is _830 | 目前軍事規模／已徵召兵力顯示（830） |
| 769 | `show_factionsize_835` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _835 | 目前最大軍事規模上限顯示（835） |
| 770 | `show_unitlimit_835` | Used Military Size | The Used Military Size is _835 | 目前軍事規模／已徵召兵力顯示（835） |
| 771 | `show_factionsize_840` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _840 | 目前最大軍事規模上限顯示（840） |
| 772 | `show_unitlimit_840` | Used Military Size | The Used Military Size is _840 | 目前軍事規模／已徵召兵力顯示（840） |
| 773 | `show_factionsize_845` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _845 | 目前最大軍事規模上限顯示（845） |
| 774 | `show_unitlimit_845` | Used Military Size | The Used Military Size is _845 | 目前軍事規模／已徵召兵力顯示（845） |
| 775 | `show_factionsize_850` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _850 | 目前最大軍事規模上限顯示（850） |
| 776 | `show_unitlimit_850` | Used Military Size | The Used Military Size is _850 | 目前軍事規模／已徵召兵力顯示（850） |
| 777 | `show_factionsize_855` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _855 | 目前最大軍事規模上限顯示（855） |
| 778 | `show_unitlimit_855` | Used Military Size | The Used Military Size is _855 | 目前軍事規模／已徵召兵力顯示（855） |
| 779 | `show_factionsize_860` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _860 | 目前最大軍事規模上限顯示（860） |
| 780 | `show_unitlimit_860` | Used Military Size | The Used Military Size is _860 | 目前軍事規模／已徵召兵力顯示（860） |
| 781 | `show_factionsize_865` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _865 | 目前最大軍事規模上限顯示（865） |
| 782 | `show_unitlimit_865` | Used Military Size | The Used Military Size is _865 | 目前軍事規模／已徵召兵力顯示（865） |
| 783 | `show_factionsize_870` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _870 | 目前最大軍事規模上限顯示（870） |
| 784 | `show_unitlimit_870` | Used Military Size | The Used Military Size is _870 | 目前軍事規模／已徵召兵力顯示（870） |
| 785 | `show_factionsize_875` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _875 | 目前最大軍事規模上限顯示（875） |
| 786 | `show_unitlimit_875` | Used Military Size | The Used Military Size is _875 | 目前軍事規模／已徵召兵力顯示（875） |
| 787 | `show_factionsize_880` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _880 | 目前最大軍事規模上限顯示（880） |
| 788 | `show_unitlimit_880` | Used Military Size | The Used Military Size is _880 | 目前軍事規模／已徵召兵力顯示（880） |
| 789 | `show_factionsize_885` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _885 | 目前最大軍事規模上限顯示（885） |
| 790 | `show_unitlimit_885` | Used Military Size | The Used Military Size is _885 | 目前軍事規模／已徵召兵力顯示（885） |
| 791 | `show_factionsize_890` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _890 | 目前最大軍事規模上限顯示（890） |
| 792 | `show_unitlimit_890` | Used Military Size | The Used Military Size is _890 | 目前軍事規模／已徵召兵力顯示（890） |
| 793 | `show_factionsize_895` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _895 | 目前最大軍事規模上限顯示（895） |
| 794 | `show_unitlimit_895` | Used Military Size | The Used Military Size is _895 | 目前軍事規模／已徵召兵力顯示（895） |
| 795 | `show_factionsize_900` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _900 | 目前最大軍事規模上限顯示（900） |
| 796 | `show_unitlimit_900` | Used Military Size | The Used Military Size is _900 | 目前軍事規模／已徵召兵力顯示（900） |
| 797 | `show_factionsize_905` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _905 | 目前最大軍事規模上限顯示（905） |
| 798 | `show_unitlimit_905` | Used Military Size | The Used Military Size is _905 | 目前軍事規模／已徵召兵力顯示（905） |
| 799 | `show_factionsize_910` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _910 | 目前最大軍事規模上限顯示（910） |
| 800 | `show_unitlimit_910` | Used Military Size | The Used Military Size is _910 | 目前軍事規模／已徵召兵力顯示（910） |
| 801 | `show_factionsize_915` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _915 | 目前最大軍事規模上限顯示（915） |
| 802 | `show_unitlimit_915` | Used Military Size | The Used Military Size is _915 | 目前軍事規模／已徵召兵力顯示（915） |
| 803 | `show_factionsize_920` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _920 | 目前最大軍事規模上限顯示（920） |
| 804 | `show_unitlimit_920` | Used Military Size | The Used Military Size is _920 | 目前軍事規模／已徵召兵力顯示（920） |
| 805 | `show_factionsize_925` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _925 | 目前最大軍事規模上限顯示（925） |
| 806 | `show_unitlimit_925` | Used Military Size | The Used Military Size is _925 | 目前軍事規模／已徵召兵力顯示（925） |
| 807 | `show_factionsize_930` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _930 | 目前最大軍事規模上限顯示（930） |
| 808 | `show_unitlimit_930` | Used Military Size | The Used Military Size is _930 | 目前軍事規模／已徵召兵力顯示（930） |
| 809 | `show_factionsize_935` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _935 | 目前最大軍事規模上限顯示（935） |
| 810 | `show_unitlimit_935` | Used Military Size | The Used Military Size is _935 | 目前軍事規模／已徵召兵力顯示（935） |
| 811 | `show_factionsize_940` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _940 | 目前最大軍事規模上限顯示（940） |
| 812 | `show_unitlimit_940` | Used Military Size | The Used Military Size is _940 | 目前軍事規模／已徵召兵力顯示（940） |
| 813 | `show_factionsize_945` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _945 | 目前最大軍事規模上限顯示（945） |
| 814 | `show_unitlimit_945` | Used Military Size | The Used Military Size is _945 | 目前軍事規模／已徵召兵力顯示（945） |
| 815 | `show_factionsize_950` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _950 | 目前最大軍事規模上限顯示（950） |
| 816 | `show_unitlimit_950` | Used Military Size | The Used Military Size is _950 | 目前軍事規模／已徵召兵力顯示（950） |
| 817 | `show_factionsize_955` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _955 | 目前最大軍事規模上限顯示（955） |
| 818 | `show_unitlimit_955` | Used Military Size | The Used Military Size is _955 | 目前軍事規模／已徵召兵力顯示（955） |
| 819 | `show_factionsize_960` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _960 | 目前最大軍事規模上限顯示（960） |
| 820 | `show_unitlimit_960` | Used Military Size | The Used Military Size is _960 | 目前軍事規模／已徵召兵力顯示（960） |
| 821 | `show_factionsize_965` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _965 | 目前最大軍事規模上限顯示（965） |
| 822 | `show_unitlimit_965` | Used Military Size | The Used Military Size is _965 | 目前軍事規模／已徵召兵力顯示（965） |
| 823 | `show_factionsize_970` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _970 | 目前最大軍事規模上限顯示（970） |
| 824 | `show_unitlimit_970` | Used Military Size | The Used Military Size is _970 | 目前軍事規模／已徵召兵力顯示（970） |
| 825 | `show_factionsize_975` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _975 | 目前最大軍事規模上限顯示（975） |
| 826 | `show_unitlimit_975` | Used Military Size | The Used Military Size is _975 | 目前軍事規模／已徵召兵力顯示（975） |
| 827 | `show_factionsize_980` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _980 | 目前最大軍事規模上限顯示（980） |
| 828 | `show_unitlimit_980` | Used Military Size | The Used Military Size is _980 | 目前軍事規模／已徵召兵力顯示（980） |
| 829 | `show_factionsize_985` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _985 | 目前最大軍事規模上限顯示（985） |
| 830 | `show_unitlimit_985` | Used Military Size | The Used Military Size is _985 | 目前軍事規模／已徵召兵力顯示（985） |
| 831 | `show_factionsize_990` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _990 | 目前最大軍事規模上限顯示（990） |
| 832 | `show_unitlimit_990` | Used Military Size | The Used Military Size is _990 | 目前軍事規模／已徵召兵力顯示（990） |
| 833 | `show_factionsize_995` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _995 | 目前最大軍事規模上限顯示（995） |
| 834 | `show_unitlimit_995` | Used Military Size | The Used Military Size is _995 | 目前軍事規模／已徵召兵力顯示（995） |
| 835 | `show_factionsize_1000` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _1000 | 目前最大軍事規模上限顯示（1000） |
| 836 | `show_unitlimit_1000` | Used Military Size | The Used Military Size is _1000 | 目前軍事規模／已徵召兵力顯示（1000） |
| 837 | `show_factionsize_1005` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _1005 | 目前最大軍事規模上限顯示（1005） |
| 838 | `show_unitlimit_1005` | Used Military Size | The Used Military Size is _1005 | 目前軍事規模／已徵召兵力顯示（1005） |
| 839 | `show_factionsize_1010` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _1010 | 目前最大軍事規模上限顯示（1010） |
| 840 | `show_unitlimit_1010` | Used Military Size | The Used Military Size is _1010 | 目前軍事規模／已徵召兵力顯示（1010） |
| 841 | `show_factionsize_1015` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _1015 | 目前最大軍事規模上限顯示（1015） |
| 842 | `show_unitlimit_1015` | Used Military Size | The Used Military Size is _1015 | 目前軍事規模／已徵召兵力顯示（1015） |
| 843 | `show_factionsize_1020` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _1020 | 目前最大軍事規模上限顯示（1020） |
| 844 | `show_unitlimit_1020` | Used Military Size | The Used Military Size is _1020 | 目前軍事規模／已徵召兵力顯示（1020） |
| 845 | `show_factionsize_1025` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _1025 | 目前最大軍事規模上限顯示（1025） |
| 846 | `show_unitlimit_1025` | Used Military Size | The Used Military Size is _1025 | 目前軍事規模／已徵召兵力顯示（1025） |
| 847 | `show_factionsize_1030` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _1030 | 目前最大軍事規模上限顯示（1030） |
| 848 | `show_unitlimit_1030` | Used Military Size | The Used Military Size is _1030 | 目前軍事規模／已徵召兵力顯示（1030） |
| 849 | `show_factionsize_1035` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _1035 | 目前最大軍事規模上限顯示（1035） |
| 850 | `show_unitlimit_1035` | Used Military Size | The Used Military Size is _1035 | 目前軍事規模／已徵召兵力顯示（1035） |
| 851 | `show_factionsize_1040` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _1040 | 目前最大軍事規模上限顯示（1040） |
| 852 | `show_unitlimit_1040` | Used Military Size | The Used Military Size is _1040 | 目前軍事規模／已徵召兵力顯示（1040） |
| 853 | `show_factionsize_1045` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _1045 | 目前最大軍事規模上限顯示（1045） |
| 854 | `show_unitlimit_1045` | Used Military Size | The Used Military Size is _1045 | 目前軍事規模／已徵召兵力顯示（1045） |
| 855 | `show_factionsize_1050` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _1050 | 目前最大軍事規模上限顯示（1050） |
| 856 | `show_unitlimit_1050` | Used Military Size | The Used Military Size is _1050 | 目前軍事規模／已徵召兵力顯示（1050） |
| 857 | `show_factionsize_1055` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _1055 | 目前最大軍事規模上限顯示（1055） |
| 858 | `show_unitlimit_1055` | Used Military Size | The Used Military Size is _1055 | 目前軍事規模／已徵召兵力顯示（1055） |
| 859 | `show_factionsize_1060` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _1060 | 目前最大軍事規模上限顯示（1060） |
| 860 | `show_unitlimit_1060` | Used Military Size | The Used Military Size is _1060 | 目前軍事規模／已徵召兵力顯示（1060） |
| 861 | `show_factionsize_1065` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _1065 | 目前最大軍事規模上限顯示（1065） |
| 862 | `show_unitlimit_1065` | Used Military Size | The Used Military Size is _1065 | 目前軍事規模／已徵召兵力顯示（1065） |
| 863 | `show_factionsize_1070` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _1070 | 目前最大軍事規模上限顯示（1070） |
| 864 | `show_unitlimit_1070` | Used Military Size | The Used Military Size is _1070 | 目前軍事規模／已徵召兵力顯示（1070） |
| 865 | `show_factionsize_1075` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _1075 | 目前最大軍事規模上限顯示（1075） |
| 866 | `show_unitlimit_1075` | Used Military Size | The Used Military Size is _1075 | 目前軍事規模／已徵召兵力顯示（1075） |
| 867 | `show_factionsize_1080` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _1080 | 目前最大軍事規模上限顯示（1080） |
| 868 | `show_unitlimit_1080` | Used Military Size | The Used Military Size is _1080 | 目前軍事規模／已徵召兵力顯示（1080） |
| 869 | `show_factionsize_1085` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _1085 | 目前最大軍事規模上限顯示（1085） |
| 870 | `show_unitlimit_1085` | Used Military Size | The Used Military Size is _1085 | 目前軍事規模／已徵召兵力顯示（1085） |
| 871 | `show_factionsize_1090` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _1090 | 目前最大軍事規模上限顯示（1090） |
| 872 | `show_unitlimit_1090` | Used Military Size | The Used Military Size is _1090 | 目前軍事規模／已徵召兵力顯示（1090） |
| 873 | `show_factionsize_1095` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _1095 | 目前最大軍事規模上限顯示（1095） |
| 874 | `show_unitlimit_1095` | Used Military Size | The Used Military Size is _1095 | 目前軍事規模／已徵召兵力顯示（1095） |
| 875 | `show_factionsize_1100` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _1100 | 目前最大軍事規模上限顯示（1100） |
| 876 | `show_unitlimit_1100` | Used Military Size | The Used Military Size is _1100 | 目前軍事規模／已徵召兵力顯示（1100） |
| 877 | `show_factionsize_1105` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _1105 | 目前最大軍事規模上限顯示（1105） |
| 878 | `show_unitlimit_1105` | Used Military Size | The Used Military Size is _1105 | 目前軍事規模／已徵召兵力顯示（1105） |
| 879 | `show_factionsize_1110` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _1110 | 目前最大軍事規模上限顯示（1110） |
| 880 | `show_unitlimit_1110` | Used Military Size | The Used Military Size is _1110 | 目前軍事規模／已徵召兵力顯示（1110） |
| 881 | `show_factionsize_1115` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _1115 | 目前最大軍事規模上限顯示（1115） |
| 882 | `show_unitlimit_1115` | Used Military Size | The Used Military Size is _1115 | 目前軍事規模／已徵召兵力顯示（1115） |
| 883 | `show_factionsize_1120` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _1120 | 目前最大軍事規模上限顯示（1120） |
| 884 | `show_unitlimit_1120` | Used Military Size | The Used Military Size is _1120 | 目前軍事規模／已徵召兵力顯示（1120） |
| 885 | `show_factionsize_1125` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _1125 | 目前最大軍事規模上限顯示（1125） |
| 886 | `show_unitlimit_1125` | Used Military Size | The Used Military Size is _1125 | 目前軍事規模／已徵召兵力顯示（1125） |
| 887 | `show_factionsize_1130` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _1130 | 目前最大軍事規模上限顯示（1130） |
| 888 | `show_unitlimit_1130` | Used Military Size | The Used Military Size is _1130 | 目前軍事規模／已徵召兵力顯示（1130） |
| 889 | `show_factionsize_1135` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _1135 | 目前最大軍事規模上限顯示（1135） |
| 890 | `show_unitlimit_1135` | Used Military Size | The Used Military Size is _1135 | 目前軍事規模／已徵召兵力顯示（1135） |
| 891 | `show_factionsize_1140` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _1140 | 目前最大軍事規模上限顯示（1140） |
| 892 | `show_unitlimit_1140` | Used Military Size | The Used Military Size is _1140 | 目前軍事規模／已徵召兵力顯示（1140） |
| 893 | `show_factionsize_1145` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _1145 | 目前最大軍事規模上限顯示（1145） |
| 894 | `show_unitlimit_1145` | Used Military Size | The Used Military Size is _1145 | 目前軍事規模／已徵召兵力顯示（1145） |
| 895 | `show_factionsize_1150` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _1150 | 目前最大軍事規模上限顯示（1150） |
| 896 | `show_unitlimit_1150` | Used Military Size | The Used Military Size is _1150 | 目前軍事規模／已徵召兵力顯示（1150） |
| 897 | `show_factionsize_1155` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _1155 | 目前最大軍事規模上限顯示（1155） |
| 898 | `show_unitlimit_1155` | Used Military Size | The Used Military Size is _1155 | 目前軍事規模／已徵召兵力顯示（1155） |
| 899 | `show_factionsize_1160` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _1160 | 目前最大軍事規模上限顯示（1160） |
| 900 | `show_unitlimit_1160` | Used Military Size | The Used Military Size is _1160 | 目前軍事規模／已徵召兵力顯示（1160） |
| 901 | `show_factionsize_1165` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _1165 | 目前最大軍事規模上限顯示（1165） |
| 902 | `show_unitlimit_1165` | Used Military Size | The Used Military Size is _1165 | 目前軍事規模／已徵召兵力顯示（1165） |
| 903 | `show_factionsize_1170` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _1170 | 目前最大軍事規模上限顯示（1170） |
| 904 | `show_unitlimit_1170` | Used Military Size | The Used Military Size is _1170 | 目前軍事規模／已徵召兵力顯示（1170） |
| 905 | `show_factionsize_1175` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _1175 | 目前最大軍事規模上限顯示（1175） |
| 906 | `show_unitlimit_1175` | Used Military Size | The Used Military Size is _1175 | 目前軍事規模／已徵召兵力顯示（1175） |
| 907 | `show_factionsize_1180` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _1180 | 目前最大軍事規模上限顯示（1180） |
| 908 | `show_unitlimit_1180` | Used Military Size | The Used Military Size is _1180 | 目前軍事規模／已徵召兵力顯示（1180） |
| 909 | `show_factionsize_1185` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _1185 | 目前最大軍事規模上限顯示（1185） |
| 910 | `show_unitlimit_1185` | Used Military Size | The Used Military Size is _1185 | 目前軍事規模／已徵召兵力顯示（1185） |
| 911 | `show_factionsize_1190` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _1190 | 目前最大軍事規模上限顯示（1190） |
| 912 | `show_unitlimit_1190` | Used Military Size | The Used Military Size is _1190 | 目前軍事規模／已徵召兵力顯示（1190） |
| 913 | `show_factionsize_1195` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _1195 | 目前最大軍事規模上限顯示（1195） |
| 914 | `show_unitlimit_1195` | Used Military Size | The Used Military Size is _1195 | 目前軍事規模／已徵召兵力顯示（1195） |
| 915 | `show_factionsize_1200` | Maximum Possible Military Size | The actual Maximum Possible Military Size is _1200 | 目前最大軍事規模上限顯示（1200） |
| 916 | `show_unitlimit_1200` | Used Military Size | The Used Military Size is _1200 | 目前軍事規模／已徵召兵力顯示（1200） |
| 917 | `gov_points_0` | Actual Governmental Points 0 | The actual Governmental Points equate to 0 | 目前累積政務點數通知（0 點） |
| 918 | `gov_points_1` | Actual Governmental Points equals 1 | The actual Governmental Points equate to 1 | 目前累積政務點數通知（1 點） |
| 919 | `gov_points_2` | Actual Governmental Points 2 | The actual Governmental Points equate to 2 | 目前累積政務點數通知（2 點） |
| 920 | `gov_points_3` | Actual Governmental Points 3 | The actual Governmental Points equate to 3 | 目前累積政務點數通知（3 點） |
| 921 | `gov_points_4` | Actual Governmental Points 4 | The actual Governmental Points equate to 4 | 目前累積政務點數通知（4 點） |
| 922 | `gov_points_5` | Actual Governmental Points 5 | The actual Governmental Points equate to 5 | 目前累積政務點數通知（5 點） |
| 923 | `gov_points_6` | Governmental Points 6 | The actual Governmental Points equate to 6 | 目前累積政務點數通知（6 點） |
| 924 | `gov_points_7` | Governmental Points 7 | The actual Governmental Points equate to 7 | 目前累積政務點數通知（7 點） |
| 925 | `gov_points_8` | Governmental Points 8 | The actual Governmental Points equate to 8 | 目前累積政務點數通知（8 點） |
| 926 | `gov_points_9` | Governmental Points 9 | The actual Governmental Points equate to 9 | 目前累積政務點數通知（9 點） |
| 927 | `gov_points_10` | Governmental Points 10 | The actual Governmental Points equate to 10 | 目前累積政務點數通知（10 點） |
| 928 | `gov_points_11` | Actual Governmental Points 11 | The actual Governmental Points equate to 11 | 目前累積政務點數通知（11 點） |
| 929 | `gov_points_12` | Actual Governmental Points 12 | The actual Governmental Points equate to 12 | 目前累積政務點數通知（12 點） |
| 930 | `gov_points_13` | Actual Governmental Points 13 | The actual Governmental Points equate to 13 | 目前累積政務點數通知（13 點） |
| 931 | `gov_points_14` | Actual Governmental Points 14 | The actual Governmental Points equate to 14 | 目前累積政務點數通知（14 點） |
| 932 | `gov_points_15` | Actual Governmental Points 15 | The actual Governmental Points equate to 15 | 目前累積政務點數通知（15 點） |
| 933 | `gov_points_16` | Governmental Points 16 | The actual Governmental Points equate to 16 | 目前累積政務點數通知（16 點） |
| 934 | `gov_points_17` | Governmental Points 17 | The actual Governmental Points equate to 17 | 目前累積政務點數通知（17 點） |
| 935 | `gov_points_18` | Governmental Points 18 | The actual Governmental Points equate to 18 | 目前累積政務點數通知（18 點） |
| 936 | `gov_points_19` | Governmental Points 19 | The actual Governmental Points equate to 19 | 目前累積政務點數通知（19 點） |
| 937 | `gov_points_20` | Actual Governmental Points 20 | The actual Governmental Points equate to 20 | 目前累積政務點數通知（20 點） |
| 938 | `gov_points_21` | Actual Governmental Points 21 | The actual Governmental Points equate to 21 | 目前累積政務點數通知（21 點） |
| 939 | `gov_points_22` | Actual Governmental Points 22 | The actual Governmental Points equate to 22 | 目前累積政務點數通知（22 點） |
| 940 | `gov_points_23` | Actual Governmental Points 23 | The actual Governmental Points equate to 23 | 目前累積政務點數通知（23 點） |
| 941 | `gov_points_24` | Actual Governmental Points 24 | The actual Governmental Points equate to 24 | 目前累積政務點數通知（24 點） |
| 942 | `gov_points_25` | Actual Governmental Points 25 | The actual Governmental Points equate to 25 | 目前累積政務點數通知（25 點） |
| 943 | `gov_points_26` | Governmental Points 26 | The actual Governmental Points equate to 26 | 目前累積政務點數通知（26 點） |
| 944 | `gov_points_27` | Governmental Points 27 | The actual Governmental Points equate to 27 | 目前累積政務點數通知（27 點） |
| 945 | `gov_points_28` | Governmental Points 28 | The actual Governmental Points equate to 28 | 目前累積政務點數通知（28 點） |
| 946 | `gov_points_29` | Governmental Points 29 | The actual Governmental Points equate to 29 | 目前累積政務點數通知（29 點） |
| 947 | `gov_points_30` | Actual Governmental Points 30 | The actual Governmental Points equate to 30 | 目前累積政務點數通知（30 點） |
| 948 | `gov_points_31` | Actual Governmental Points 31 | The actual Governmental Points equate to 31 | 目前累積政務點數通知（31 點） |
| 949 | `gov_points_32` | Actual Governmental Points 32 | The actual Governmental Points equate to 32 | 目前累積政務點數通知（32 點） |
| 950 | `gov_points_33` | Actual Governmental Points 33 | The actual Governmental Points equate to 33 | 目前累積政務點數通知（33 點） |
| 951 | `gov_points_34` | Actual Governmental Points 34 | The actual Governmental Points equate to 34 | 目前累積政務點數通知（34 點） |
| 952 | `gov_points_35` | Actual Governmental Points 35 | The actual Governmental Points equate to 35 | 目前累積政務點數通知（35 點） |
| 953 | `gov_points_36` | Governmental Points 36 | The actual Governmental Points equate to 36 | 目前累積政務點數通知（36 點） |
| 954 | `gov_points_37` | Governmental Points 37 | The actual Governmental Points equate to 37 | 目前累積政務點數通知（37 點） |
| 955 | `gov_points_38` | Governmental Points 38 | The actual Governmental Points equate to 38 | 目前累積政務點數通知（38 點） |
| 956 | `gov_points_39` | Governmental Points 39 | The actual Governmental Points equate to 39 | 目前累積政務點數通知（39 點） |
| 957 | `gov_points_40` | Actual Governmental Points 40 | The actual Governmental Points equate to 40 | 目前累積政務點數通知（40 點） |
| 958 | `gov_points_41` | Actual Governmental Points 41 | The actual Governmental Points equate to 41 | 目前累積政務點數通知（41 點） |
| 959 | `gov_points_42` | Actual Governmental Points 42 | The actual Governmental Points equate to 42 | 目前累積政務點數通知（42 點） |
| 960 | `gov_points_43` | Actual Governmental Points 43 | The actual Governmental Points equate to 43 | 目前累積政務點數通知（43 點） |
| 961 | `gov_points_44` | Actual Governmental Points 44 | The actual Governmental Points equate to 44 | 目前累積政務點數通知（44 點） |
| 962 | `gov_points_45` | Actual Governmental Points 45 | The actual Governmental Points equate to 45 | 目前累積政務點數通知（45 點） |
| 963 | `gov_points_46` | Governmental Points 46 | The actual Governmental Points equate to 46 | 目前累積政務點數通知（46 點） |
| 964 | `gov_points_47` | Governmental Points 47 | The actual Governmental Points equate to 47 | 目前累積政務點數通知（47 點） |
| 965 | `gov_points_48` | Governmental Points 48 | The actual Governmental Points equate to 48 | 目前累積政務點數通知（48 點） |
| 966 | `gov_points_49` | Governmental Points 49 | The actual Governmental Points equate to 49 | 目前累積政務點數通知（49 點） |
| 967 | `gov_points_50` | Actual Governmental Points 50 | The actual Governmental Points equate to 50 | 目前累積政務點數通知（50 點） |
| 968 | `gov_points_51` | Actual Governmental Points 51 | The actual Governmental Points equate to 51 | 目前累積政務點數通知（51 點） |
| 969 | `gov_points_52` | Actual Governmental Points 52 | The actual Governmental Points equate to 52 | 目前累積政務點數通知（52 點） |
| 970 | `gov_points_53` | Actual Governmental Points 53 | The actual Governmental Points equate to 53 | 目前累積政務點數通知（53 點） |
| 971 | `gov_points_54` | Actual Governmental Points 54 | The actual Governmental Points equate to 54 | 目前累積政務點數通知（54 點） |
| 972 | `gov_points_55` | Actual Governmental Points 55 | The actual Governmental Points equate to 55 | 目前累積政務點數通知（55 點） |
| 973 | `gov_points_56` | Governmental Points 56 | The actual Governmental Points equate to 56 | 目前累積政務點數通知（56 點） |
| 974 | `gov_points_57` | Governmental Points 57 | The actual Governmental Points equate to 57 | 目前累積政務點數通知（57 點） |
| 975 | `gov_points_58` | Governmental Points 58 | The actual Governmental Points equate to 58 | 目前累積政務點數通知（58 點） |
| 976 | `gov_points_59` | Governmental Points 59 | The actual Governmental Points equate to 59 | 目前累積政務點數通知（59 點） |
| 977 | `gov_points_60` | Actual Governmental Points 60 | The actual Governmental Points equate to 60 | 目前累積政務點數通知（60 點） |
| 978 | `gov_points_61` | Actual Governmental Points 61 | The actual Governmental Points equate to 61 | 目前累積政務點數通知（61 點） |
| 979 | `gov_points_62` | Actual Governmental Points 62 | The actual Governmental Points equate to 62 | 目前累積政務點數通知（62 點） |
| 980 | `gov_points_63` | Actual Governmental Points 63 | The actual Governmental Points equate to 63 | 目前累積政務點數通知（63 點） |
| 981 | `gov_points_64` | Actual Governmental Points 64 | The actual Governmental Points equate to 64 | 目前累積政務點數通知（64 點） |
| 982 | `gov_points_65` | Actual Governmental Points 65 | The actual Governmental Points equate to 65 | 目前累積政務點數通知（65 點） |
| 983 | `gov_points_66` | Governmental Points 66 | The actual Governmental Points equate to 66 | 目前累積政務點數通知（66 點） |
| 984 | `gov_points_67` | Governmental Points 67 | The actual Governmental Points equate to 67 | 目前累積政務點數通知（67 點） |
| 985 | `gov_points_68` | Governmental Points 68 | The actual Governmental Points equate to 68 | 目前累積政務點數通知（68 點） |
| 986 | `gov_points_69` | Governmental Points 69 | The actual Governmental Points equate to 69 | 目前累積政務點數通知（69 點） |
| 987 | `gov_points_70` | Actual Governmental Points 70 | The actual Governmental Points equate to 70 | 目前累積政務點數通知（70 點） |
| 988 | `gov_points_71` | Actual Governmental Points 71 | The actual Governmental Points equate to 71 | 目前累積政務點數通知（71 點） |
| 989 | `gov_points_72` | Actual Governmental Points 72 | The actual Governmental Points equate to 72 | 目前累積政務點數通知（72 點） |
| 990 | `gov_points_73` | Actual Governmental Points 73 | The actual Governmental Points equate to 73 | 目前累積政務點數通知（73 點） |
| 991 | `gov_points_74` | Actual Governmental Points 74 | The actual Governmental Points equate to 74 | 目前累積政務點數通知（74 點） |
| 992 | `gov_points_75` | Actual Governmental Points 75 | The actual Governmental Points equate to 75 | 目前累積政務點數通知（75 點） |
| 993 | `gov_points_76` | Governmental Points 76 | The actual Governmental Points equate to 76 | 目前累積政務點數通知（76 點） |
| 994 | `gov_points_77` | Governmental Points 77 | The actual Governmental Points equate to 77 | 目前累積政務點數通知（77 點） |
| 995 | `gov_points_78` | Governmental Points 78 | The actual Governmental Points equate to 78 | 目前累積政務點數通知（78 點） |
| 996 | `gov_points_79` | Governmental Points 79 | The actual Governmental Points equate to 79 | 目前累積政務點數通知（79 點） |
| 997 | `gov_points_80` | Actual Governmental Points 80 | The actual Governmental Points equate to 80 | 目前累積政務點數通知（80 點） |
| 998 | `gov_points_81` | Actual Governmental Points 81 | The actual Governmental Points equate to 81 | 目前累積政務點數通知（81 點） |
| 999 | `gov_points_82` | Actual Governmental Points 82 | The actual Governmental Points equate to 82 | 目前累積政務點數通知（82 點） |
| 1000 | `gov_points_83` | Actual Governmental Points 83 | The actual Governmental Points equate to 83 | 目前累積政務點數通知（83 點） |
| 1001 | `gov_points_84` | Actual Governmental Points 84 | The actual Governmental Points equate to 84 | 目前累積政務點數通知（84 點） |
| 1002 | `gov_points_85` | Actual Governmental Points 85 | The actual Governmental Points equate to 85 | 目前累積政務點數通知（85 點） |
| 1003 | `gov_points_86` | Governmental Points 86 | The actual Governmental Points equate to 86 | 目前累積政務點數通知（86 點） |
| 1004 | `gov_points_87` | Governmental Points 87 | The actual Governmental Points equate to 87 | 目前累積政務點數通知（87 點） |
| 1005 | `gov_points_88` | Governmental Points 88 | The actual Governmental Points equate to 88 | 目前累積政務點數通知（88 點） |
| 1006 | `gov_points_89` | Governmental Points 89 | The actual Governmental Points equate to 89 | 目前累積政務點數通知（89 點） |
| 1007 | `gov_points_90` | Actual Governmental Points 90 | The actual Governmental Points equate to 90 | 目前累積政務點數通知（90 點） |
| 1008 | `gov_points_91` | Actual Governmental Points 91 | The actual Governmental Points equate to 91 | 目前累積政務點數通知（91 點） |
| 1009 | `gov_points_92` | Actual Governmental Points 92 | The actual Governmental Points equate to 92 | 目前累積政務點數通知（92 點） |
| 1010 | `gov_points_93` | Actual Governmental Points 93 | The actual Governmental Points equate to 93 | 目前累積政務點數通知（93 點） |
| 1011 | `gov_points_94` | Actual Governmental Points 94 | The actual Governmental Points equate to 94 | 目前累積政務點數通知（94 點） |
| 1012 | `gov_points_95` | Actual Governmental Points 95 | The actual Governmental Points equate to 95 | 目前累積政務點數通知（95 點） |
| 1013 | `gov_points_96` | Governmental Points 96 | The actual Governmental Points equate to 96 | 目前累積政務點數通知（96 點） |
| 1014 | `gov_points_97` | Governmental Points 97 | The actual Governmental Points equate to 97 | 目前累積政務點數通知（97 點） |
| 1015 | `gov_points_98` | Governmental Points 98 | The actual Governmental Points equate to 98 | 目前累積政務點數通知（98 點） |
| 1016 | `gov_points_99` | Governmental Points 99 | The actual Governmental Points equate to 99 | 目前累積政務點數通知（99 點） |
| 1017 | `gov_points_100` | Governmental Points 100 | The actual Governmental Points equate to 100 | 目前累積政務點數通知（100 點） |
| 1018 | `gov_points_101` | Actual Governmental Points 101 | The actual Governmental Points equate to 101 | 目前累積政務點數通知（101 點） |
| 1019 | `gov_points_102` | Actual Governmental Points 102 | The actual Governmental Points equate to 102 | 目前累積政務點數通知（102 點） |
| 1020 | `gov_points_103` | Actual Governmental Points 103 | The actual Governmental Points equate to 103 | 目前累積政務點數通知（103 點） |
| 1021 | `gov_points_104` | Actual Governmental Points 104 | The actual Governmental Points equate to 104 | 目前累積政務點數通知（104 點） |
| 1022 | `gov_points_105` | Actual Governmental Points 105 | The actual Governmental Points equate to 105 | 目前累積政務點數通知（105 點） |
| 1023 | `gov_points_106` | Governmental Points 106 | The actual Governmental Points equate to 106 | 目前累積政務點數通知（106 點） |
| 1024 | `gov_points_107` | Governmental Points 107 | The actual Governmental Points equate to 107 | 目前累積政務點數通知（107 點） |
| 1025 | `gov_points_108` | Governmental Points 108 | The actual Governmental Points equate to 108 | 目前累積政務點數通知（108 點） |
| 1026 | `gov_points_109` | Governmental Points 109 | The actual Governmental Points equate to 109 | 目前累積政務點數通知（109 點） |
| 1027 | `gov_points_110` | Actual Governmental Points 110 | The actual Governmental Points equate to 110 | 目前累積政務點數通知（110 點） |
| 1028 | `gov_points_111` | Actual Governmental Points 111 | The actual Governmental Points equate to 111 | 目前累積政務點數通知（111 點） |
| 1029 | `gov_points_112` | Actual Governmental Points 112 | The actual Governmental Points equate to 112 | 目前累積政務點數通知（112 點） |
| 1030 | `gov_points_113` | Actual Governmental Points 113 | The actual Governmental Points equate to 113 | 目前累積政務點數通知（113 點） |
| 1031 | `gov_points_114` | Actual Governmental Points 114 | The actual Governmental Points equate to 114 | 目前累積政務點數通知（114 點） |
| 1032 | `gov_points_115` | Actual Governmental Points 115 | The actual Governmental Points equate to 115 | 目前累積政務點數通知（115 點） |
| 1033 | `gov_points_116` | Governmental Points 116 | The actual Governmental Points equate to 116 | 目前累積政務點數通知（116 點） |
| 1034 | `gov_points_117` | Governmental Points 117 | The actual Governmental Points equate to 117 | 目前累積政務點數通知（117 點） |
| 1035 | `gov_points_118` | Governmental Points 118 | The actual Governmental Points equate to 118 | 目前累積政務點數通知（118 點） |
| 1036 | `gov_points_119` | Governmental Points 119 | The actual Governmental Points equate to 119 | 目前累積政務點數通知（119 點） |
| 1037 | `gov_points_120` | Maximum of Governmental Points 120 | You have reached the maximum possible number of 120 Government Points!!! | 目前累積政務點數通知（120 點） |
| 1038 | `mil_points_0` | Military Points 0 | The actual Military Points are 0 | 目前累積軍事點數通知（0 點） |
| 1039 | `mil_points_1` | Military Points 1 | The actual Military Points are 1 | 目前累積軍事點數通知（1 點） |
| 1040 | `mil_points_2` | Military Points 2 | The actual Military Points are 2 | 目前累積軍事點數通知（2 點） |
| 1041 | `mil_points_3` | Military Points 3 | The actual Military Points are 3 | 目前累積軍事點數通知（3 點） |
| 1042 | `mil_points_4` | Military Points 4 | The actual Military Points are 4 | 目前累積軍事點數通知（4 點） |
| 1043 | `mil_points_5` | Military Points 5 | The actual Military Points are 5 | 目前累積軍事點數通知（5 點） |
| 1044 | `mil_points_6` | Military Points 6 | The actual Military Points are 6 | 目前累積軍事點數通知（6 點） |
| 1045 | `mil_points_7` | Military Points 7 | The actual Military Points are 7 | 目前累積軍事點數通知（7 點） |
| 1046 | `mil_points_8` | Military Points 8 | The actual Military Points are 8 | 目前累積軍事點數通知（8 點） |
| 1047 | `mil_points_9` | Military Points 9 | The actual Military Points are 9 | 目前累積軍事點數通知（9 點） |
| 1048 | `mil_points_10` | Military Points 10 | The actual Military Points are 10 | 目前累積軍事點數通知（10 點） |
| 1049 | `mil_points_11` | Military Points 11 | The actual Military Points are 11 | 目前累積軍事點數通知（11 點） |
| 1050 | `mil_points_12` | Military Points 12 | The actual Military Points are 12 | 目前累積軍事點數通知（12 點） |
| 1051 | `mil_points_13` | Military Points 13 | The actual Military Points are 13 | 目前累積軍事點數通知（13 點） |
| 1052 | `mil_points_14` | Military Points 14 | The actual Military Points are 14 | 目前累積軍事點數通知（14 點） |
| 1053 | `mil_points_15` | Military Points 15 | The actual Military Points are 15 | 目前累積軍事點數通知（15 點） |
| 1054 | `mil_points_16` | Military Points 16 | The actual Military Points are 16 | 目前累積軍事點數通知（16 點） |
| 1055 | `mil_points_17` | Military Points 17 | The actual Military Points are 17 | 目前累積軍事點數通知（17 點） |
| 1056 | `mil_points_18` | Military Points 18 | The actual Military Points are 18 | 目前累積軍事點數通知（18 點） |
| 1057 | `mil_points_19` | Military Points 19 | The actual Military Points are 19 | 目前累積軍事點數通知（19 點） |
| 1058 | `mil_points_20` | Military Points 20 | The actual Military Points are 20 | 目前累積軍事點數通知（20 點） |
| 1059 | `mil_points_21` | Military Points 21 | The actual Military Points are 21 | 目前累積軍事點數通知（21 點） |
| 1060 | `mil_points_22` | Military Points 22 | The actual Military Points are 22 | 目前累積軍事點數通知（22 點） |
| 1061 | `mil_points_23` | Military Points 23 | The actual Military Points are 23 | 目前累積軍事點數通知（23 點） |
| 1062 | `mil_points_24` | Military Points 24 | The actual Military Points are 24 | 目前累積軍事點數通知（24 點） |
| 1063 | `mil_points_25` | Military Points 25 | The actual Military Points are 25 | 目前累積軍事點數通知（25 點） |
| 1064 | `mil_points_26` | Military Points 26 | The actual Military Points are 26 | 目前累積軍事點數通知（26 點） |
| 1065 | `mil_points_27` | Military Points 27 | The actual Military Points are 27 | 目前累積軍事點數通知（27 點） |
| 1066 | `mil_points_28` | Military Points 28 | The actual Military Points are 28 | 目前累積軍事點數通知（28 點） |
| 1067 | `mil_points_29` | Military Points 29 | The actual Military Points are 29 | 目前累積軍事點數通知（29 點） |
| 1068 | `mil_points_30` | Military Points 30 | The actual Military Points are 30 | 目前累積軍事點數通知（30 點） |
| 1069 | `mil_points_31` | Military Points 31 | The actual Military Points are 31 | 目前累積軍事點數通知（31 點） |
| 1070 | `mil_points_32` | Military Points 32 | The actual Military Points are 32 | 目前累積軍事點數通知（32 點） |
| 1071 | `mil_points_33` | Military Points 33 | The actual Military Points are 33 | 目前累積軍事點數通知（33 點） |
| 1072 | `mil_points_34` | Military Points 34 | The actual Military Points are 34 | 目前累積軍事點數通知（34 點） |
| 1073 | `mil_points_35` | Military Points 35 | The actual Military Points are 35 | 目前累積軍事點數通知（35 點） |
| 1074 | `mil_points_36` | Military Points 36 | The actual Military Points are 36 | 目前累積軍事點數通知（36 點） |
| 1075 | `mil_points_37` | Military Points 37 | The actual Military Points are 37 | 目前累積軍事點數通知（37 點） |
| 1076 | `mil_points_38` | Military Points 38 | The actual Military Points are 38 | 目前累積軍事點數通知（38 點） |
| 1077 | `mil_points_39` | Military Points 39 | The actual Military Points are 39 | 目前累積軍事點數通知（39 點） |
| 1078 | `mil_points_40` | Military Points 40 | The actual Military Points are 40 | 目前累積軍事點數通知（40 點） |
| 1079 | `mil_points_41` | Military Points 41 | The actual Military Points are 41 | 目前累積軍事點數通知（41 點） |
| 1080 | `mil_points_42` | Military Points 42 | The actual Military Points are 42 | 目前累積軍事點數通知（42 點） |
| 1081 | `mil_points_43` | Military Points 43 | The actual Military Points are 43 | 目前累積軍事點數通知（43 點） |
| 1082 | `mil_points_44` | Military Points 44 | The actual Military Points are 44 | 目前累積軍事點數通知（44 點） |
| 1083 | `mil_points_45` | Military Points 45 | The actual Military Points are 45 | 目前累積軍事點數通知（45 點） |
| 1084 | `mil_points_46` | Military Points 46 | The actual Military Points are 46 | 目前累積軍事點數通知（46 點） |
| 1085 | `mil_points_47` | Military Points 47 | The actual Military Points are 47 | 目前累積軍事點數通知（47 點） |
| 1086 | `mil_points_48` | Military Points 48 | The actual Military Points are 48 | 目前累積軍事點數通知（48 點） |
| 1087 | `mil_points_49` | Military Points 49 | The actual Military Points are 49 | 目前累積軍事點數通知（49 點） |
| 1088 | `mil_points_50` | Military Points 50 | The actual Military Points are 50 | 目前累積軍事點數通知（50 點） |
| 1089 | `mil_points_51` | Military Points 51 | The actual Military Points are 51 | 目前累積軍事點數通知（51 點） |
| 1090 | `mil_points_52` | Military Points 52 | The actual Military Points are 52 | 目前累積軍事點數通知（52 點） |
| 1091 | `mil_points_53` | Military Points 53 | The actual Military Points are 53 | 目前累積軍事點數通知（53 點） |
| 1092 | `mil_points_54` | Military Points 54 | The actual Military Points are 54 | 目前累積軍事點數通知（54 點） |
| 1093 | `mil_points_55` | Military Points 55 | The actual Military Points are 55 | 目前累積軍事點數通知（55 點） |
| 1094 | `mil_points_56` | Military Points 56 | The actual Military Points are 56 | 目前累積軍事點數通知（56 點） |
| 1095 | `mil_points_57` | Military Points 57 | The actual Military Points are 57 | 目前累積軍事點數通知（57 點） |
| 1096 | `mil_points_58` | Military Points 58 | The actual Military Points are 58 | 目前累積軍事點數通知（58 點） |
| 1097 | `mil_points_59` | Military Points 59 | The actual Military Points are 59 | 目前累積軍事點數通知（59 點） |
| 1098 | `mil_points_60` | Military Points 60 | The actual Military Points are 60 | 目前累積軍事點數通知（60 點） |
| 1099 | `mil_points_61` | Military Points 61 | The actual Military Points are 61 | 目前累積軍事點數通知（61 點） |
| 1100 | `mil_points_62` | Military Points 62 | The actual Military Points are 62 | 目前累積軍事點數通知（62 點） |
| 1101 | `mil_points_63` | Military Points 63 | The actual Military Points are 63 | 目前累積軍事點數通知（63 點） |
| 1102 | `mil_points_64` | Military Points 64 | The actual Military Points are 64 | 目前累積軍事點數通知（64 點） |
| 1103 | `mil_points_65` | Military Points 65 | The actual Military Points are 65 | 目前累積軍事點數通知（65 點） |
| 1104 | `mil_points_66` | Military Points 66 | The actual Military Points are 66 | 目前累積軍事點數通知（66 點） |
| 1105 | `mil_points_67` | Military Points 67 | The actual Military Points are 67 | 目前累積軍事點數通知（67 點） |
| 1106 | `mil_points_68` | Military Points 68 | The actual Military Points are 68 | 目前累積軍事點數通知（68 點） |
| 1107 | `mil_points_69` | Military Points 69 | The actual Military Points are 69 | 目前累積軍事點數通知（69 點） |
| 1108 | `mil_points_70` | Military Points 70 | The actual Military Points are 70 | 目前累積軍事點數通知（70 點） |
| 1109 | `mil_points_71` | Military Points 71 | The actual Military Points are 71 | 目前累積軍事點數通知（71 點） |
| 1110 | `mil_points_72` | Military Points 72 | The actual Military Points are 72 | 目前累積軍事點數通知（72 點） |
| 1111 | `mil_points_73` | Military Points 73 | The actual Military Points are 73 | 目前累積軍事點數通知（73 點） |
| 1112 | `mil_points_74` | Military Points 74 | The actual Military Points are 74 | 目前累積軍事點數通知（74 點） |
| 1113 | `mil_points_75` | Military Points 75 | The actual Military Points are 75 | 目前累積軍事點數通知（75 點） |
| 1114 | `mil_points_76` | Military Points 76 | The actual Military Points are 76 | 目前累積軍事點數通知（76 點） |
| 1115 | `mil_points_77` | Military Points 77 | The actual Military Points are 77 | 目前累積軍事點數通知（77 點） |
| 1116 | `mil_points_78` | Military Points 78 | The actual Military Points are 78 | 目前累積軍事點數通知（78 點） |
| 1117 | `mil_points_79` | Military Points 79 | The actual Military Points are 79 | 目前累積軍事點數通知（79 點） |
| 1118 | `mil_points_80` | Military Points 80 | The actual Military Points are 80 | 目前累積軍事點數通知（80 點） |
| 1119 | `mil_points_81` | Military Points 81 | The actual Military Points are 81 | 目前累積軍事點數通知（81 點） |
| 1120 | `mil_points_82` | Military Points 82 | The actual Military Points are 82 | 目前累積軍事點數通知（82 點） |
| 1121 | `mil_points_83` | Military Points 83 | The actual Military Points are 83 | 目前累積軍事點數通知（83 點） |
| 1122 | `mil_points_84` | Military Points 84 | The actual Military Points are 84 | 目前累積軍事點數通知（84 點） |
| 1123 | `mil_points_85` | Military Points 85 | The actual Military Points are 85 | 目前累積軍事點數通知（85 點） |
| 1124 | `mil_points_86` | Military Points 86 | The actual Military Points are 86 | 目前累積軍事點數通知（86 點） |
| 1125 | `mil_points_87` | Military Points 87 | The actual Military Points are 87 | 目前累積軍事點數通知（87 點） |
| 1126 | `mil_points_88` | Military Points 88 | The actual Military Points are 88 | 目前累積軍事點數通知（88 點） |
| 1127 | `mil_points_89` | Military Points 89 | The actual Military Points are 89 | 目前累積軍事點數通知（89 點） |
| 1128 | `mil_points_90` | Military Points 90 | The actual Military Points are 90 | 目前累積軍事點數通知（90 點） |
| 1129 | `mil_points_91` | Military Points 91 | The actual Military Points are 91 | 目前累積軍事點數通知（91 點） |
| 1130 | `mil_points_92` | Military Points 92 | The actual Military Points are 92 | 目前累積軍事點數通知（92 點） |
| 1131 | `mil_points_93` | Military Points 93 | The actual Military Points are 93 | 目前累積軍事點數通知（93 點） |
| 1132 | `mil_points_94` | Military Points 94 | The actual Military Points are 94 | 目前累積軍事點數通知（94 點） |
| 1133 | `mil_points_95` | Military Points 95 | The actual Military Points are 95 | 目前累積軍事點數通知（95 點） |
| 1134 | `mil_points_96` | Military Points 96 | The actual Military Points are 96 | 目前累積軍事點數通知（96 點） |
| 1135 | `mil_points_97` | Military Points 97 | The actual Military Points are 97 | 目前累積軍事點數通知（97 點） |
| 1136 | `mil_points_98` | Military Points 98 | The actual Military Points are 98 | 目前累積軍事點數通知（98 點） |
| 1137 | `mil_points_99` | Military Points 99 | The actual Military Points are 99 | 目前累積軍事點數通知（99 點） |
| 1138 | `mil_points_100` | Maximum of Military Points 100 | You have reached the maximum possible number of 100 Government Points!!! | 目前累積軍事點數通知（100 點） |
| 1139 | `gov_level_1` | City Corn Exchange is available |    Sire, thanks to your wise economical and political decisions as a governor, you have now sufficient governmental Poin... | 政務里程碑：解鎖城市「穀物交易所」（City Corn Exchange） |
| 1140 | `gov_level_2` | City Market is available |    Sire, thanks to your wise economical and political decisions as a governor, you have now sufficient governmental Poin... | 政務里程碑：解鎖城市「市集」（City Market） |
| 1141 | `gov_level_3` | City Fairground is available |    Sire, thanks to your wise economical and political decisions as a governor, you have now sufficient governmental Poin... | 政務里程碑：解鎖城市「集市廣場」（City Fairground） |
| 1142 | `gov_level_4` | City Great Market is available |    Sire, thanks to your wise economical and political decisions as a governor, you have now sufficient governmental Poin... | 政務里程碑：解鎖城市「大市集」（City Great Market） |
| 1143 | `wonder` | Wonder buildings are buildable! |    Sire, thanks to your wise economical and political decisions as a governor, you have now sufficient governmental Poin... | 政務里程碑：解鎖奇觀（Wonder）建築建造權限 |
| 1144 | `mil_level_1` | Castle Garrison Quarters is available |    Sire, thanks to your wise military decisions as a general, you have now sufficient military Points (> 10 Pts.) to bui... | 軍事里程碑：解鎖城堡「駐軍營房」（Castle Garrison Quarters） |
| 1145 | `mil_level_2` | Castle Drill Square is available |    Sire, thanks to your wise military decisions as a general, you have now sufficient military Points (> 30 Pts.) to bui... | 軍事里程碑：解鎖城堡「練兵場」（Castle Drill Square） |
| 1146 | `mil_level_3` | Castle Baracks is available |    Sire, thanks to your wise military decisions as a general, you have now sufficient military Points (> 60 Pts.) to bui... | 軍事里程碑：解鎖城堡「兵營」（Castle Barracks） |
| 1147 | `mil_level_4` | Castle Armoury is is available |    Sire, thanks to your wise military decisions as a general, you have now sufficient military Points (> 100 Pts.) to bu... | 軍事里程碑：解鎖城堡「軍械庫」（Castle Armoury） |
| 1148 | `player_first_huge_cathedral` | Worlds First Huge Cathedral | If there were any lingering doubts as to the power of the church, they were dispelled once the people gazed upon God’s g... | 玩家成就：建成世界上第一座宏偉大教堂 |
