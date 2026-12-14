# broken_crescent_kingdoms@2.4 二擇一腳本與全部事件整理

- **主腳本**: `data/world/maps/campaign/imperial_campaign/campaign_script.txt`
- **編年史事件檔**: `data/world/maps/campaign/imperial_campaign/descr_events.txt`
- **Lua / Squirrel 腳本數**: 0

---

## 1. 二擇一選項腳本（`historic_event <id> true`，共 3 個）

| 事件 ID | 遊戲內標題 (`TITLE`) | 觸發條件與分支效果 | 遊戲內說明 (`BODY` 節錄) | 中文說明 |
| :--- | :--- | :--- | :--- | :--- |
| `beja_migration` | The Banu Kanz! | `monitor_event FactionTurnStart FactionType scotland` / `and FactionIsLocal`; `and I_EventCounter beja_destroyed 1`<br>**Accept**: `[]` / **Decline**: `[('AndronikosCoup1', '0'), ('AndronikosCoup2', '0')]` | The Banu Kanz are a fontier tribe, a mixed people of Shia Arabs and Beja Nubians. They have  recently been defeated by the Ayyubids. They are requesting to sett... | 【二擇一】班努·坎茲部落請求定居努比亞：接受或拒絕其遷入（拒絕會重置特定計數器） |
| `sindh_conversion` | Conversion to Sunni Islam? | `monitor_event  BecomesFactionLeader FactionType hungary` / `and FactionIsLocal`; `and I_NumberOfSettlements moors > 0` | Great Malik, The Great Caliph has sended us Sunni emissaries, they are begging Your Majesty to renounce his Ismaili Faith and convert to Sunni Islam. Should we ... | 【二擇一】信德改宗遜尼派？哈里發遣使勸說放棄伊斯瑪儀派並改宗遜尼派伊斯蘭教 |
| `khitan_conversion` | The Naiman alliance | `monitor_event CharacterTurnEnd CharacterIsLocal` / `and IsFactionLeader`; `and I_TurnNumber > 5`<br>**Accept**: `[('conquestJerusalem', '0'), ('conquestJerusalem', '1'), ('conquestJerusalem', '1')]` / **Decline**: `[]` | Naiman emissaries come at your court, the Naiman Khan Marghuz want strengthen the links with us by marrying his daughter to the Gürkhan and by sending his son a... | 【二擇一】乃蠻聯姻同盟：乃蠻汗亦兒忽思提議聯姻並深化與西遼（喀喇契丹）的同盟 |

---

## 2. `descr_events.txt` 編年史固定事件（共 27 條）

| 事件 ID | 參數（年份/圖片） | 遊戲內標題 (`TITLE`) | 中文說明 |
| :--- | :--- | :--- | :--- |
| `saladin_fatimids` | `` | Revolution in Egypt | 埃及革命：薩拉丁推翻法蒂瑪王朝並建立阿尤布王朝 |
| `maimonides` | `` | Maimonides | 猶太哲學家與醫學家邁蒙尼德（Maimonides）逝世/事蹟事件 |
| `richard_cor` | `` | Richard I of England Coronated | 英格蘭國王理查一世（獅心王）加冕登基 |
| `suhrawardi` | `` | Heretical philosopher exectued | 波斯照明學派哲學家蘇赫拉瓦迪（Suhrawardi）遭處決 |
| `rushd` | `` | Ibn Rushd | 安達盧斯哲學家伊本·魯世德（阿維羅伊）歷史事件 |
| `fourth_crusade_1` | `` | New Crusade Announced | 第四次十字軍東征宣告發起 |
| `fibonacci` | `` | Liber Abaci | 義大利數學家費波那契發表《算盤書》（Liber Abaci） |
| `fourth_crusade_2` | `` | Crusaders Detoured? | 第四次十字軍偏離目標、轉向攻打君士坦丁堡 |
| `jazari` | `` | Al-Jazari | 伊斯蘭工程師與發明家賈札里（Al-Jazari）完成機械著作 |
| `khandeclared` | `` | Kurultai | 蒙古庫里台大會召開，成吉思汗登基稱汗 |
| `mongol_ch` | `` | News from the East | 來自東方的消息：蒙古軍隊開始西征與擴張 |
| `mongol_kk` | `` | Lord of the Felt Tents | 氈帳之主：蒙古西征軍逼近中亞與花剌子模 |
| `mongol_em` | `` | Defiance of the Khan | 大汗的挑戰：蒙古帝國正式對西方諸國發出最後通牒/全面入侵 |
| `athir` | `` | The Complete History | 阿拉伯史學家伊本·艾西爾完成《全史》（Al-Kamil fi al-Tarikh） |
| `corodoba` | `` | Corodoba Captured | 哥多華（Córdoba）遭卡斯提亞收復（西班牙收復失地運動） |
| `nafis` | `` | Ibn Nafis | 阿拉伯醫學家伊本·納菲斯（Ibn al-Nafis）發現肺循環 |
| `baitar` | `` | Ibn al-Baitar | 安達盧斯植物學與藥學家伊本·拜塔爾（Ibn al-Baitar）事蹟 |
| `tusi` | `` | The Ilkhan Stars | 波斯天文學家納西爾丁·圖西於伊兒汗國編撰《伊兒汗天文表》 |
| `rumi` | `` | Rumi | 波斯蘇菲派詩人魯米（Rumi）歷史文化事件 |
| `marco` | `` | A distant visitor | 遠方的訪客：威尼斯旅人馬可·波羅東遊事蹟 |
| `shirazi` | `` | The Pearly Crown | 波斯學者庫特卜丁·設拉子撰寫《珍珠之冠》（Durrat al-Taj） |
| `templar` | `` | Templars Executed | 聖殿騎士團遭法王腓力四世下令逮捕與處決 |
| `mundi` | `` | Mappa Mundi | 中世紀世界地圖《赫里福德世界地圖》（Mappa Mundi）繪製完成 |
| `kathir` | `` | From The Beginning | 伊斯蘭史學家伊本·凱西爾撰寫《創始與終結》（Al-Bidaya wa'l-Nihaya） |
| `plague_is_coming` | `` | Pestilence Ravages China | 瘟疫肆虐中國：黑死病即將沿商路西傳的預警 |
| `battuta` | `` | The Rihla | 摩洛哥旅人伊本·白圖泰完成《伊本·白圖泰遊記》（The Rihla） |
| `khaldun` | `` | Muqaddimah | 北非史學家伊本·赫勒敦完成《歷史緒論》（Muqaddimah） |

---

## 3. `campaign_script.txt` 全部 `historic_event` 清單（共 10 個不重複 ID）

| # | 事件 ID | 遊戲內標題 (`TITLE`) | 說明節錄 (`BODY`) | 中文說明 |
| ---: | :--- | :--- | :--- | :--- |
| 1 | `beja_migration` | The Banu Kanz! | The Banu Kanz are a fontier tribe, a mixed people of Shia Arabs and Beja Nubians. They have  recently been defeated by t... | 【二擇一】班努·坎茲部落請求定居努比亞：接受或拒絕其遷入（拒絕會重置特定計數器） |
| 2 | `beja_migration_accept_clicked` | Let them settle! | You generoulsy grant to the Banu Kanz, the right to settle in Nobatia. We should fight together against our sunni foes. | 允許定居：馬庫里亞王國接納班努·坎茲部落於諾巴提亞定居以共同對抗遜尼派敵人 |
| 3 | `beja_migration_decline_clicked` | Send them back! | The Kingdom of Makuria has chosen to prevent the too many Banu Kanz to settle. Our land is not large enough for two nati... | 遣返部落：馬庫里亞王國拒絕過多班努·坎茲人遷入，下令將其驅離 |
| 4 | `sindh_conversion` | Conversion to Sunni Islam? | Great Malik, The Great Caliph has sended us Sunni emissaries, they are begging Your Majesty to renounce his Ismaili Fait... | 【二擇一】信德改宗遜尼派？哈里發遣使勸說放棄伊斯瑪儀派並改宗遜尼派伊斯蘭教 |
| 5 | `sindh_conversion_accept_clicked` | Sindh convert to Sunni Islam! | The New Sindhi Ruler renied publicly his former Ismaili faith and began his reign by proclaiming the Sunni Shahadah. The... | 信德改宗遜尼派：信德新君主公開放棄伊斯瑪儀派並宣讀遜尼派清真言 |
| 6 | `sindh_converts` | Sindh convert to Sunni Islam! | The new Sindh Ruler has chosen to convert from Shia Islam to Sunni Islam. | 信德改宗遜尼派：信德統治者選擇從什葉派改宗為遜尼派伊斯蘭教 |
| 7 | `sindh_conversion_decline_clicked` | Sindh remains Shia! | The New Sindhi Ruler took his great power and began his reign by proclaiming his Shia Ismaili faith publicly. The Caliph... | 信德維持什葉派：信德新君主公開捍衛什葉派伊斯瑪儀信仰，拒絕哈里發要求 |
| 8 | `khitan_conversion` | The Naiman alliance | Naiman emissaries come at your court, the Naiman Khan Marghuz want strengthen the links with us by marrying his daughter... | 【二擇一】乃蠻聯姻同盟：乃蠻汗亦兒忽思提議聯姻並深化與西遼（喀喇契丹）的同盟 |
| 9 | `khitan_conversion_accept_clicked` | Christ on the Silk Road! | You accepted the request of the Naiman Khan and he recognised your fair rule. Naiman nobles, warriors, princes and princ... | 絲路上的基督：接受乃蠻汗聯姻請求，乃蠻貴族與戰士歸附西遼 |
| 10 | `khitan_conversion_decline_clicked` | Keep the old ways! | Reinforce our links with the Naimans was taking the risk of destabilizing our Khanate. We should seek alliance with othe... | 維持傳統：拒絕乃蠻聯姻以避免動搖汗國穩定，改尋其他盟友 |
