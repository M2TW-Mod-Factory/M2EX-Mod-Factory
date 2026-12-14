# bellum_crucis@7.0 二擇一腳本與全部事件整理

- **主腳本**: `data/world/maps/campaign/imperial_campaign/campaign_script.txt`
- **編年史事件檔**: `data/world/maps/campaign/imperial_campaign/descr_events.txt`
- **Lua / Squirrel 腳本數**: 0

---

## 1. 二擇一選項腳本（`historic_event <id> true`，共 9 個）

| 事件 ID | 遊戲內標題 (`TITLE`) | 觸發條件與分支效果 | 遊戲內說明 (`BODY` 節錄) | 中文說明 |
| :--- | :--- | :--- | :--- | :--- |
| `presentazione` | Welcome to Bellum Crucis 6.2! | `monitor_event FactionTurnStart FactionIsLocal` / `and I_TurnNumber = 0`; `add_events` | Greetings my lord.  Before you begin your campaign, allow me to offer you advice that you may find valuable while making your first few moves. You will be given... | 第0回合玩家派系回合開始時觸發的《Bellum Crucis 6.2》開場歡迎與新手攻略建議。 |
| `egypt_conversion` | A New Faith for a New Age | `monitor_event FactionTurnStart FactionType egypt` / `if I_NumberOfSettlements egypt < 15`; `and I_EventCounter egypt_conversion_timer = 43` | While the roots of Islam spread throughout the East, a group of nobles has come forward to suggest that the Egyptian population should finally complete the reli... | 當埃及派系領土少於15座且計時器達43時觸發，提示放棄什葉派改信遜尼派伊斯蘭教。 |
| `cumans_conversion` | A New Faith for a New Age | `monitor_event FactionTurnStart FactionType cumans` / `if I_NumberOfSettlements cumans < 15`; `and I_EventCounter cumans_conversion_timer = 135`<br>**Accept**: `[('holy_roman_emperor', '0')]` / **Decline**: `[]` | While the roots of the Roman Catholic Church spread throughout Europe, a group of nobles has come forward to suggest that the Cuman population should finally co... | 當庫曼派系領土少於15座且計時器達135時觸發，詢問是否改信羅馬天主教（接受後與神聖羅馬帝國關係設為0）。 |
| `mongols_conversion` | A New Faith for a New Age | `monitor_event FactionTurnStart FactionType mongols` / `if I_NumberOfSettlements mongols < 15`; `and I_EventCounter mongols_conversion_timer >= 150` | While the roots of Islam spread throughout the East, a group of nobles has come forward to suggest that the Mongol population should finally complete the religi... | 當蒙古派系領土少於15座且計時器達150以上時觸發，提示放棄異教改信伊斯蘭教。 |
| `saxons_heretic_conversion` | War on Paganism | `monitor_event FactionTurnStart FactionType saxons` / `and FactionExcommunicated`; `and RandomPercent > 97` | While the roots of Catholicism spread throughout Europe, a group of nobles opposed to the Roman Curia has come forward to suggest that our great people should r... | 當挪威（saxons）遭教宗絕罰且隨機機率大於97%時觸發，詢問是否脫離羅馬教廷改信異教。 |
| `saxons_reconversion` | The Pope’s forgiveness | `monitor_event FactionTurnStart FactionType saxons` / `and FactionReligion pagan`; `and DiplomaticStanceFromFaction papal_states = Allied` | In his immeasurable mercy, the Supreme Pontiff has offered the possibility to return to the Holy Roman Church, abandoning the barbarity and the depth of heresy ... | 當挪威（saxons）信仰異教且與教皇國結盟時觸發，教宗寬恕並邀請其重返羅馬天主教會。 |
| `barons_heretic_conversion` | A Christian conversion? | `monitor_event FactionTurnStart FactionType barons` / `and I_EventCounter ad1224 = 1`; `and RandomPercent > 97`<br>**Accept**: `[('holy_roman_emperor', '0'), ('Jerusalem_Christians', '1'), ('Jerusalem_Muslims', '0')]` / **Decline**: `[]` | In his immeasurable mercy, His Holiness has offered you the chance to convert to Catholicism becoming part of the Holy Roman Church and abandon barbarism and th... | 當立陶宛（barons）於1224年後且隨機機率大於97%時觸發，教宗邀請其改信天主教（接受後調整神羅與聖城計數器）。 |
| `barons_reconversion` | The return of paganism? | `monitor_event FactionTurnStart FactionType barons` / `and I_EventCounter unione_polacco_lituana = 0`; `and FactionReligion catholic`<br>**Accept**: `[('Jerusalem_Christians', '1'), ('Jerusalem_Muslims', '0'), ('Jerusalem_Christians', '1')]` / **Decline**: `[]` | Although the roots of Catholicism are spreading throughout Europe, a group of nobles impatient towards the Roman Curia and the new religion comes forward to sug... | 當立陶宛（barons）信仰天主教且未成立波蘭-立陶宛聯盟時觸發，貴族提議放棄天主教重返異教信仰。 |
| `fine_templari` | End of the Templars? | `monitor_event FactionTurnStart FactionIsLocal` / `and I_TurnNumber = 0`; `and I_SettlementOwner Gerusalemme = normans`<br>**Accept**: `[('holy_roman_emperor', '0')]` / **Decline**: `[]` | The order of the Templaris, after the repeated defeats in Earth Santa, it sets out to the sunset: the fundamental reason for which you/he/she had been born, is ... | 開局第0回合且耶路撒冷由諾曼人控制時觸發，詢問聖殿騎士團在聖地失利後是否解散存續。 |

---

## 2. `descr_events.txt` 編年史固定事件（共 310 條）

| 事件 ID | 參數（年份/圖片） | 遊戲內標題 (`TITLE`) | 中文說明 |
| :--- | :--- | :--- | :--- |
| `ad1156` | `` | Year of Our Lord 1156 | 紀年事件：標示「主曆 1156 年」的年度推進通知。 |
| `ad1157` | `` | Year of Our Lord 1157 | 紀年事件：標示「主曆 1157 年」的年度推進通知。 |
| `ad1158` | `` | Year of Our Lord 1158 | 紀年事件：標示「主曆 1158 年」的年度推進通知。 |
| `ad1159` | `` | Year of Our Lord 1159 | 紀年事件：標示「主曆 1159 年」的年度推進通知。 |
| `ad1160` | `` | Year of Our Lord 1160 | 紀年事件：標示「主曆 1160 年」的年度推進通知。 |
| `ad1161` | `` | Year of Our Lord 1161 | 紀年事件：標示「主曆 1161 年」的年度推進通知。 |
| `ad1162` | `` | Year of Our Lord 1162 | 紀年事件：標示「主曆 1162 年」的年度推進通知。 |
| `ad1163` | `` | Year of Our Lord 1163 | 紀年事件：標示「主曆 1163 年」的年度推進通知。 |
| `ad1164` | `` | Year of Our Lord 1164 | 紀年事件：標示「主曆 1164 年」的年度推進通知。 |
| `ordine_calatrava` | `` | Order of Calatrava established | 歷史事件通知：卡拉特拉瓦騎士團（Order of Calatrava）於1164年正式創立。 |
| `ad1165` | `` | Year of Our Lord 1165 | 紀年事件：標示「主曆 1165 年」的年度推進通知。 |
| `ad1166` | `` | Year of Our Lord 1166 | 紀年事件：標示「主曆 1166 年」的年度推進通知。 |
| `ordine_aviz` | `` | Order of Aviz established | 歷史事件通知：阿維斯騎士團（Order of Aviz）於1166年正式創立。 |
| `ad1167` | `` | Year of Our Lord 1167 | 紀年事件：標示「主曆 1167 年」的年度推進通知。 |
| `ad1168` | `` | Year of Our Lord 1168 | 紀年事件：標示「主曆 1168 年」的年度推進通知。 |
| `ad1169` | `` | Year of Our Lord 1169 | 紀年事件：標示「主曆 1169 年」的年度推進通知。 |
| `ad1170` | `` | Year of Our Lord 1170 | 紀年事件：標示「主曆 1170 年」的年度推進通知。 |
| `ordine_santiago` | `` | Order of Santiago established | 歷史事件通知：聖地牙哥騎士團（Order of Santiago）於1170年正式創立。 |
| `ad1171` | `` | Year of Our Lord 1171 | 紀年事件：標示「主曆 1171 年」的年度推進通知。 |
| `ad1172` | `` | Year of Our Lord 1172 | 紀年事件：標示「主曆 1172 年」的年度推進通知。 |
| `ad1173` | `` | Year of Our Lord 1173 | 紀年事件：標示「主曆 1173 年」的年度推進通知。 |
| `ad1174` | `` | Year of Our Lord 1174 | 紀年事件：標示「主曆 1174 年」的年度推進通知。 |
| `ad1175` | `` | Year of Our Lord 1175 | 紀年事件：標示「主曆 1175 年」的年度推進通知。 |
| `ad1176` | `` | Year of Our Lord 1176 | 紀年事件：標示「主曆 1176 年」的年度推進通知。 |
| `ad1177` | `` | Year of Our Lord 1177 | 紀年事件：標示「主曆 1177 年」的年度推進通知。 |
| `ordine_alcantara` | `` | Order of Alcantara established | 歷史事件通知：阿爾坎塔拉騎士團（Order of Alcántara）於1177年正式創立。 |
| `ad1178` | `` | Year of Our Lord 1178 | 紀年事件：標示「主曆 1178 年」的年度推進通知。 |
| `ad1179` | `` | Year of Our Lord 1179 | 紀年事件：標示「主曆 1179 年」的年度推進通知。 |
| `ad1180` | `` | Year of Our Lord 1180 | 紀年事件：標示「主曆 1180 年」的年度推進通知。 |
| `ad1181` | `` | Year of Our Lord 1181 | 紀年事件：標示「主曆 1181 年」的年度推進通知。 |
| `ad1182` | `` | Year of Our Lord 1182 | 紀年事件：標示「主曆 1182 年」的年度推進通知。 |
| `ad1183` | `` | Year of Our Lord 1183 | 紀年事件：標示「主曆 1183 年」的年度推進通知。 |
| `ad1184` | `` | Year of Our Lord 1184 | 紀年事件：標示「主曆 1184 年」的年度推進通知。 |
| `ad1185` | `` | Year of Our Lord 1185 | 紀年事件：標示「主曆 1185 年」的年度推進通知。 |
| `ad1186` | `` | Year of Our Lord 1186 | 紀年事件：標示「主曆 1186 年」的年度推進通知。 |
| `ad1187` | `` | Year of Our Lord 1187 | 紀年事件：標示「主曆 1187 年」的年度推進通知。 |
| `ad1188` | `` | Year of Our Lord 1188 | 紀年事件：標示「主曆 1188 年」的年度推進通知。 |
| `ad1189` | `` | Year of Our Lord 1189 | 紀年事件：標示「主曆 1189 年」的年度推進通知。 |
| `ad1190` | `` | Year of Our Lord 1190 | 紀年事件：標示「主曆 1190 年」的年度推進通知。 |
| `ad1191` | `` | Year of Our Lord 1191 | 紀年事件：標示「主曆 1191 年」的年度推進通知。 |
| `ordine_teutonico_terrasanta` | `` | Teutonic Order established | 歷史事件通知：條頓騎士團（Teutonic Order）於1191年在聖地創立。 |
| `ad1192` | `` | Year of Our Lord 1192 | 紀年事件：標示「主曆 1192 年」的年度推進通知。 |
| `ad1193` | `` | Year of Our Lord 1193 | 紀年事件：標示「主曆 1193 年」的年度推進通知。 |
| `ad1194` | `` | Year of Our Lord 1194 | 紀年事件：標示「主曆 1194 年」的年度推進通知。 |
| `ad1195` | `` | Year of Our Lord 1195 | 紀年事件：標示「主曆 1195 年」的年度推進通知。 |
| `ad1196` | `` | Year of Our Lord 1196 | 紀年事件：標示「主曆 1196 年」的年度推進通知。 |
| `ad1197` | `` | Year of Our Lord 1197 | 紀年事件：標示「主曆 1197 年」的年度推進通知。 |
| `ad1198` | `` | Year of Our Lord 1198 | 紀年事件：標示「主曆 1198 年」的年度推進通知。 |
| `ad1199` | `` | Year of Our Lord 1199 | 紀年事件：標示「主曆 1199 年」的年度推進通知。 |
| `ad1200` | `` | Year of Our Lord 1200 | 紀年事件：標示「主曆 1200 年」的年度推進通知。 |
| `ad1201` | `` | Year of Our Lord 1201 | 紀年事件：標示「主曆 1201 年」的年度推進通知。 |
| `ad1202` | `` | Year of Our Lord 1202 | 紀年事件：標示「主曆 1202 年」的年度推進通知。 |
| `ordine_portaspada` | `` | Order of Sword Bretheren established | 歷史事件通知：寶劍騎士團（Order of Sword Brethren）於1202年正式創立。 |
| `ad1203` | `` | Year of Our Lord 1203 | 紀年事件：標示「主曆 1203 年」的年度推進通知。 |
| `ad1204` | `` | Year of Our Lord 1204 | 紀年事件：標示「主曆 1204 年」的年度推進通知。 |
| `ad1205` | `` | Year of Our Lord 1205 | 紀年事件：標示「主曆 1205 年」的年度推進通知。 |
| `ad1206` | `` | Year of Our Lord 1206 | 紀年事件：標示「主曆 1206 年」的年度推進通知。 |
| `ad1207` | `` | Year of Our Lord 1207 | 紀年事件：標示「主曆 1207 年」的年度推進通知。 |
| `ad1208` | `` | Year of Our Lord 1208 | 紀年事件：標示「主曆 1208 年」的年度推進通知。 |
| `ad1209` | `` | Year of Our Lord 1209 | 紀年事件：標示「主曆 1209 年」的年度推進通知。 |
| `ad1210` | `` | Year of Our Lord 1210 | 紀年事件：標示「主曆 1210 年」的年度推進通知。 |
| `ad1211` | `` | Year of Our Lord 1211 | 紀年事件：標示「主曆 1211 年」的年度推進通知。 |
| `ad1212` | `` | Year of Our Lord 1212 | 紀年事件：標示「主曆 1212 年」的年度推進通知。 |
| `ad1213` | `` | Year of Our Lord 1213 | 紀年事件：標示「主曆 1213 年」的年度推進通知。 |
| `ad1214` | `` | Year of Our Lord 1214 | 紀年事件：標示「主曆 1214 年」的年度推進通知。 |
| `ad1215` | `` | Year of Our Lord 1215 | 紀年事件：標示「主曆 1215 年」的年度推進通知。 |
| `ad1216` | `` | Year of Our Lord 1216 | 紀年事件：標示「主曆 1216 年」的年度推進通知。 |
| `ad1217` | `` | Year of Our Lord 1217 | 紀年事件：標示「主曆 1217 年」的年度推進通知。 |
| `ad1218` | `` | Year of Our Lord 1218 | 紀年事件：標示「主曆 1218 年」的年度推進通知。 |
| `ad1219` | `` | Year of Our Lord 1219 | 紀年事件：標示「主曆 1219 年」的年度推進通知。 |
| `ad1220` | `` | Year of Our Lord 1220 | 紀年事件：標示「主曆 1220 年」的年度推進通知。 |
| `ad1221` | `` | Year of Our Lord 1221 | 紀年事件：標示「主曆 1221 年」的年度推進通知。 |
| `ad1222` | `` | Year of Our Lord 1222 | 紀年事件：標示「主曆 1222 年」的年度推進通知。 |
| `ad1223` | `` | Year of Our Lord 1223 | 紀年事件：標示「主曆 1223 年」的年度推進通知。 |
| `ad1224` | `` | Year of Our Lord 1224 | 紀年事件：標示「主曆 1224 年」的年度推進通知。 |
| `ad1225` | `` | Year of Our Lord 1225 | 紀年事件：標示「主曆 1225 年」的年度推進通知。 |
| `ad1226` | `` | Year of Our Lord 1226 | 紀年事件：標示「主曆 1226 年」的年度推進通知。 |
| `ad1227` | `` | Year of Our Lord 1227 | 紀年事件：標示「主曆 1227 年」的年度推進通知。 |
| `ad1228` | `` | Year of Our Lord 1228 | 紀年事件：標示「主曆 1228 年」的年度推進通知。 |
| `ad1229` | `` | Year of Our Lord 1229 | 紀年事件：標示「主曆 1229 年」的年度推進通知。 |
| `ad1230` | `` | Year of Our Lord 1230 | 紀年事件：標示「主曆 1230 年」的年度推進通知。 |
| `ordine_teutonico_baltico` | `` | Teutonic Order in the Baltic | 歷史事件通知：條頓騎士團於1230年進駐波羅的海地區展開十字軍行動。 |
| `ad1231` | `` | Year of Our Lord 1231 | 紀年事件：標示「主曆 1231 年」的年度推進通知。 |
| `ad1232` | `` | Year of Our Lord 1232 | 紀年事件：標示「主曆 1232 年」的年度推進通知。 |
| `ad1233` | `` | Year of Our Lord 1233 | 紀年事件：標示「主曆 1233 年」的年度推進通知。 |
| `ad1234` | `` | Year of Our Lord 1234 | 紀年事件：標示「主曆 1234 年」的年度推進通知。 |
| `ad1235` | `` | Year of Our Lord 1235 | 紀年事件：標示「主曆 1235 年」的年度推進通知。 |
| `ad1236` | `` | Year of Our Lord 1236 | 紀年事件：標示「主曆 1236 年」的年度推進通知。 |
| `ad1237` | `` | Year of Our Lord 1237 | 紀年事件：標示「主曆 1237 年」的年度推進通知。 |
| `ad1238` | `` | Year of Our Lord 1238 | 紀年事件：標示「主曆 1238 年」的年度推進通知。 |
| `ad1239` | `` | Year of Our Lord 1239 | 紀年事件：標示「主曆 1239 年」的年度推進通知。 |
| `ad1240` | `` | Year of Our Lord 1240 | 紀年事件：標示「主曆 1240 年」的年度推進通知。 |
| `ad1241` | `` | Year of Our Lord 1241 | 紀年事件：標示「主曆 1241 年」的年度推進通知。 |
| `ad1242` | `` | Year of Our Lord 1242 | 紀年事件：標示「主曆 1242 年」的年度推進通知。 |
| `ad1243` | `` | Year of Our Lord 1243 | 紀年事件：標示「主曆 1243 年」的年度推進通知。 |
| `ad1244` | `` | Year of Our Lord 1244 | 紀年事件：標示「主曆 1244 年」的年度推進通知。 |
| `ad1245` | `` | Year of Our Lord 1245 | 紀年事件：標示「主曆 1245 年」的年度推進通知。 |
| `ad1246` | `` | Year of Our Lord 1246 | 紀年事件：標示「主曆 1246 年」的年度推進通知。 |
| `ad1247` | `` | Year of Our Lord 1247 | 紀年事件：標示「主曆 1247 年」的年度推進通知。 |
| `ad1248` | `` | Year of Our Lord 1248 | 紀年事件：標示「主曆 1248 年」的年度推進通知。 |
| `ad1249` | `` | Year of Our Lord 1249 | 紀年事件：標示「主曆 1249 年」的年度推進通知。 |
| `ad1250` | `` | Year of Our Lord 1250 | 紀年事件：標示「主曆 1250 年」的年度推進通知。 |
| `ad1251` | `` | Year of Our Lord 1251 | 紀年事件：標示「主曆 1251 年」的年度推進通知。 |
| `ad1252` | `` | Year of Our Lord 1252 | 紀年事件：標示「主曆 1252 年」的年度推進通知。 |
| `ad1253` | `` | Year of Our Lord 1253 | 紀年事件：標示「主曆 1253 年」的年度推進通知。 |
| `ad1254` | `` | Year of Our Lord 1254 | 紀年事件：標示「主曆 1254 年」的年度推進通知。 |
| `ad1255` | `` | Year of Our Lord 1255 | 紀年事件：標示「主曆 1255 年」的年度推進通知。 |
| `ad1256` | `` | Year of Our Lord 1256 | 紀年事件：標示「主曆 1256 年」的年度推進通知。 |
| `ad1257` | `` | Year of Our Lord 1257 | 紀年事件：標示「主曆 1257 年」的年度推進通知。 |
| `ad1258` | `` | Year of Our Lord 1258 | 紀年事件：標示「主曆 1258 年」的年度推進通知。 |
| `ad1259` | `` | Year of Our Lord 1259 | 紀年事件：標示「主曆 1259 年」的年度推進通知。 |
| `ad1260` | `` | Year of Our Lord 1260 | 紀年事件：標示「主曆 1260 年」的年度推進通知。 |
| `ad1261` | `` | Year of Our Lord 1261 | 紀年事件：標示「主曆 1261 年」的年度推進通知。 |
| `ad1262` | `` | Year of Our Lord 1262 | 紀年事件：標示「主曆 1262 年」的年度推進通知。 |
| `ad1263` | `` | Year of Our Lord 1263 | 紀年事件：標示「主曆 1263 年」的年度推進通知。 |
| `ad1264` | `` | Year of Our Lord 1264 | 紀年事件：標示「主曆 1264 年」的年度推進通知。 |
| `ad1265` | `` | Year of Our Lord 1265 | 紀年事件：標示「主曆 1265 年」的年度推進通知。 |
| `ad1266` | `` | Year of Our Lord 1266 | 紀年事件：標示「主曆 1266 年」的年度推進通知。 |
| `ad1267` | `` | Year of Our Lord 1267 | 紀年事件：標示「主曆 1267 年」的年度推進通知。 |
| `ad1268` | `` | Year of Our Lord 1268 | 紀年事件：標示「主曆 1268 年」的年度推進通知。 |
| `ad1269` | `` | Year of Our Lord 1269 | 紀年事件：標示「主曆 1269 年」的年度推進通知。 |
| `ad1270` | `` | Year of Our Lord 1270 | 紀年事件：標示「主曆 1270 年」的年度推進通知。 |
| `ad1271` | `` | Year of Our Lord 1271 | 紀年事件：標示「主曆 1271 年」的年度推進通知。 |
| `ad1272` | `` | Year of Our Lord 1272 | 紀年事件：標示「主曆 1272 年」的年度推進通知。 |
| `ad1273` | `` | Year of Our Lord 1273 | 紀年事件：標示「主曆 1273 年」的年度推進通知。 |
| `ad1274` | `` | Year of Our Lord 1274 | 紀年事件：標示「主曆 1274 年」的年度推進通知。 |
| `ad1275` | `` | Year of Our Lord 1275 | 紀年事件：標示「主曆 1275 年」的年度推進通知。 |
| `ad1276` | `` | Year of Our Lord 1276 | 紀年事件：標示「主曆 1276 年」的年度推進通知。 |
| `ad1277` | `` | Year of Our Lord 1277 | 紀年事件：標示「主曆 1277 年」的年度推進通知。 |
| `ad1278` | `` | Year of Our Lord 1278 | 紀年事件：標示「主曆 1278 年」的年度推進通知。 |
| `ad1279` | `` | Year of Our Lord 1279 | 紀年事件：標示「主曆 1279 年」的年度推進通知。 |
| `ad1280` | `` | Year of Our Lord 1280 | 紀年事件：標示「主曆 1280 年」的年度推進通知。 |
| `ad1281` | `` | Year of Our Lord 1281 | 紀年事件：標示「主曆 1281 年」的年度推進通知。 |
| `ad1282` | `` | Year of Our Lord 1282 | 紀年事件：標示「主曆 1282 年」的年度推進通知。 |
| `ad1283` | `` | Year of Our Lord 1283 | 紀年事件：標示「主曆 1283 年」的年度推進通知。 |
| `ad1284` | `` | Year of Our Lord 1284 | 紀年事件：標示「主曆 1284 年」的年度推進通知。 |
| `ad1285` | `` | Year of Our Lord 1285 | 紀年事件：標示「主曆 1285 年」的年度推進通知。 |
| `ad1286` | `` | Year of Our Lord 1286 | 紀年事件：標示「主曆 1286 年」的年度推進通知。 |
| `ad1287` | `` | Year of Our Lord 1287 | 紀年事件：標示「主曆 1287 年」的年度推進通知。 |
| `ad1288` | `` | Year of Our Lord 1288 | 紀年事件：標示「主曆 1288 年」的年度推進通知。 |
| `ad1289` | `` | Year of Our Lord 1289 | 紀年事件：標示「主曆 1289 年」的年度推進通知。 |
| `ad1290` | `` | Year of Our Lord 1290 | 紀年事件：標示「主曆 1290 年」的年度推進通知。 |
| `ad1291` | `` | Year of Our Lord 1291 | 紀年事件：標示「主曆 1291 年」的年度推進通知。 |
| `ad1292` | `` | Year of Our Lord 1292 | 紀年事件：標示「主曆 1292 年」的年度推進通知。 |
| `ad1293` | `` | Year of Our Lord 1293 | 紀年事件：標示「主曆 1293 年」的年度推進通知。 |
| `ad1294` | `` | Year of Our Lord 1294 | 紀年事件：標示「主曆 1294 年」的年度推進通知。 |
| `ad1295` | `` | Year of Our Lord 1295 | 紀年事件：標示「主曆 1295 年」的年度推進通知。 |
| `ad1296` | `` | Year of Our Lord 1296 | 紀年事件：標示「主曆 1296 年」的年度推進通知。 |
| `ad1297` | `` | Year of Our Lord 1297 | 紀年事件：標示「主曆 1297 年」的年度推進通知。 |
| `ad1298` | `` | Year of Our Lord 1298 | 紀年事件：標示「主曆 1298 年」的年度推進通知。 |
| `ad1299` | `` | Year of Our Lord 1299 | 紀年事件：標示「主曆 1299 年」的年度推進通知。 |
| `ad1300` | `` | Year of Our Lord 1300 | 紀年事件：標示「主曆 1300 年」的年度推進通知。 |
| `ad1301` | `` | Year of Our Lord 1301 | 紀年事件：標示「主曆 1301 年」的年度推進通知。 |
| `ad1302` | `` | Year of Our Lord 1302 | 紀年事件：標示「主曆 1302 年」的年度推進通知。 |
| `ad1303` | `` | Year of Our Lord 1303 | 紀年事件：標示「主曆 1303 年」的年度推進通知。 |
| `ad1304` | `` | Year of Our Lord 1304 | 紀年事件：標示「主曆 1304 年」的年度推進通知。 |
| `ad1305` | `` | Year of Our Lord 1305 | 紀年事件：標示「主曆 1305 年」的年度推進通知。 |
| `ad1306` | `` | Year of Our Lord 1306 | 紀年事件：標示「主曆 1306 年」的年度推進通知。 |
| `ad1307` | `` | Year of Our Lord 1307 | 紀年事件：標示「主曆 1307 年」的年度推進通知。 |
| `ad1308` | `` | Year of Our Lord 1308 | 紀年事件：標示「主曆 1308 年」的年度推進通知。 |
| `ad1309` | `` | Year of Our Lord 1309 | 紀年事件：標示「主曆 1309 年」的年度推進通知。 |
| `ad1310` | `` | Year of Our Lord 1310 | 紀年事件：標示「主曆 1310 年」的年度推進通知。 |
| `ad1311` | `` | Year of Our Lord 1311 | 紀年事件：標示「主曆 1311 年」的年度推進通知。 |
| `ad1312` | `` | Year of Our Lord 1312 | 紀年事件：標示「主曆 1312 年」的年度推進通知。 |
| `ordine_montesa` | `` | Order of Montesa established | 歷史事件通知：蒙特薩騎士團（Order of Montesa）於1312年正式創立。 |
| `ad1313` | `` | Year of Our Lord 1313 | 紀年事件：標示「主曆 1313 年」的年度推進通知。 |
| `ad1314` | `` | Year of Our Lord 1314 | 紀年事件：標示「主曆 1314 年」的年度推進通知。 |
| `ad1315` | `` | Year of Our Lord 1315 | 紀年事件：標示「主曆 1315 年」的年度推進通知。 |
| `fine_templari` | `` | End of the Templars? | 開局第0回合且耶路撒冷由諾曼人控制時觸發，詢問聖殿騎士團在聖地失利後是否解散存續。 |
| `ad1316` | `` | Year of Our Lord 1316 | 紀年事件：標示「主曆 1316 年」的年度推進通知。 |
| `ad1317` | `` | Year of Our Lord 1317 | 紀年事件：標示「主曆 1317 年」的年度推進通知。 |
| `ad1318` | `` | Year of Our Lord 1318 | 紀年事件：標示「主曆 1318 年」的年度推進通知。 |
| `ad1319` | `` | Year of Our Lord 1319 | 紀年事件：標示「主曆 1319 年」的年度推進通知。 |
| `ad1320` | `` | Year of Our Lord 1320 | 紀年事件：標示「主曆 1320 年」的年度推進通知。 |
| `ad1321` | `` | Year of Our Lord 1321 | 紀年事件：標示「主曆 1321 年」的年度推進通知。 |
| `ad1322` | `` | Year of Our Lord 1322 | 紀年事件：標示「主曆 1322 年」的年度推進通知。 |
| `ad1323` | `` | Year of Our Lord 1323 | 紀年事件：標示「主曆 1323 年」的年度推進通知。 |
| `ad1324` | `` | Year of Our Lord 1324 | 紀年事件：標示「主曆 1324 年」的年度推進通知。 |
| `ad1325` | `` | Year of Our Lord 1325 | 紀年事件：標示「主曆 1325 年」的年度推進通知。 |
| `ad1326` | `` | Year of Our Lord 1326 | 紀年事件：標示「主曆 1326 年」的年度推進通知。 |
| `ad1327` | `` | Year of Our Lord 1327 | 紀年事件：標示「主曆 1327 年」的年度推進通知。 |
| `ad1328` | `` | Year of Our Lord 1328 | 紀年事件：標示「主曆 1328 年」的年度推進通知。 |
| `ad1329` | `` | Year of Our Lord 1329 | 紀年事件：標示「主曆 1329 年」的年度推進通知。 |
| `ad1330` | `` | Year of Our Lord 1330 | 紀年事件：標示「主曆 1330 年」的年度推進通知。 |
| `ad1331` | `` | Year of Our Lord 1331 | 紀年事件：標示「主曆 1331 年」的年度推進通知。 |
| `ad1332` | `` | Year of Our Lord 1332 | 紀年事件：標示「主曆 1332 年」的年度推進通知。 |
| `ad1333` | `` | Year of Our Lord 1333 | 紀年事件：標示「主曆 1333 年」的年度推進通知。 |
| `ad1334` | `` | Year of Our Lord 1334 | 紀年事件：標示「主曆 1334 年」的年度推進通知。 |
| `ad1335` | `` | Year of Our Lord 1335 | 紀年事件：標示「主曆 1335 年」的年度推進通知。 |
| `ad1336` | `` | Year of Our Lord 1336 | 紀年事件：標示「主曆 1336 年」的年度推進通知。 |
| `ad1337` | `` | Year of Our Lord 1337 | 紀年事件：標示「主曆 1337 年」的年度推進通知。 |
| `ad1338` | `` | Year of Our Lord 1338 | 紀年事件：標示「主曆 1338 年」的年度推進通知。 |
| `ad1339` | `` | Year of Our Lord 1339 | 紀年事件：標示「主曆 1339 年」的年度推進通知。 |
| `ad1340` | `` | Year of Our Lord 1340 | 紀年事件：標示「主曆 1340 年」的年度推進通知。 |
| `ad1341` | `` | Year of Our Lord 1341 | 紀年事件：標示「主曆 1341 年」的年度推進通知。 |
| `ad1342` | `` | Year of Our Lord 1342 | 紀年事件：標示「主曆 1342 年」的年度推進通知。 |
| `ad1343` | `` | Year of Our Lord 1343 | 紀年事件：標示「主曆 1343 年」的年度推進通知。 |
| `ad1344` | `` | Year of Our Lord 1344 | 紀年事件：標示「主曆 1344 年」的年度推進通知。 |
| `ad1345` | `` | Year of Our Lord 1345 | 紀年事件：標示「主曆 1345 年」的年度推進通知。 |
| `ad1346` | `` | Year of Our Lord 1346 | 紀年事件：標示「主曆 1346 年」的年度推進通知。 |
| `ad1347` | `` | Year of Our Lord 1347 | 紀年事件：標示「主曆 1347 年」的年度推進通知。 |
| `ad1348` | `` | Year of Our Lord 1348 | 紀年事件：標示「主曆 1348 年」的年度推進通知。 |
| `ad1349` | `` | Year of Our Lord 1349 | 紀年事件：標示「主曆 1349 年」的年度推進通知。 |
| `ad1350` | `` | Year of Our Lord 1350 | 紀年事件：標示「主曆 1350 年」的年度推進通知。 |
| `ad1351` | `` | Year of Our Lord 1351 | 紀年事件：標示「主曆 1351 年」的年度推進通知。 |
| `ad1352` | `` | Year of Our Lord 1352 | 紀年事件：標示「主曆 1352 年」的年度推進通知。 |
| `ad1353` | `` | Year of Our Lord 1353 | 紀年事件：標示「主曆 1353 年」的年度推進通知。 |
| `ad1354` | `` | Year of Our Lord 1354 | 紀年事件：標示「主曆 1354 年」的年度推進通知。 |
| `ad1355` | `` | Year of Our Lord 1355 | 紀年事件：標示「主曆 1355 年」的年度推進通知。 |
| `ad1356` | `` | Year of Our Lord 1356 | 紀年事件：標示「主曆 1356 年」的年度推進通知。 |
| `ad1357` | `` | Year of Our Lord 1357 | 紀年事件：標示「主曆 1357 年」的年度推進通知。 |
| `ad1358` | `` | Year of Our Lord 1358 | 紀年事件：標示「主曆 1358 年」的年度推進通知。 |
| `ad1359` | `` | Year of Our Lord 1359 | 紀年事件：標示「主曆 1359 年」的年度推進通知。 |
| `ad1360` | `` | Year of Our Lord 1360 | 紀年事件：標示「主曆 1360 年」的年度推進通知。 |
| `ad1361` | `` | Year of Our Lord 1361 | 紀年事件：標示「主曆 1361 年」的年度推進通知。 |
| `ad1362` | `` | Year of Our Lord 1362 | 紀年事件：標示「主曆 1362 年」的年度推進通知。 |
| `ad1363` | `` | Year of Our Lord 1363 | 紀年事件：標示「主曆 1363 年」的年度推進通知。 |
| `ad1364` | `` | Year of Our Lord 1364 | 紀年事件：標示「主曆 1364 年」的年度推進通知。 |
| `ad1365` | `` | Year of Our Lord 1365 | 紀年事件：標示「主曆 1365 年」的年度推進通知。 |
| `ad1366` | `` | Year of Our Lord 1366 | 紀年事件：標示「主曆 1366 年」的年度推進通知。 |
| `ad1367` | `` | Year of Our Lord 1367 | 紀年事件：標示「主曆 1367 年」的年度推進通知。 |
| `ad1368` | `` | Year of Our Lord 1368 | 紀年事件：標示「主曆 1368 年」的年度推進通知。 |
| `ad1369` | `` | Year of Our Lord 1369 | 紀年事件：標示「主曆 1369 年」的年度推進通知。 |
| `ad1370` | `` | Year of Our Lord 1370 | 紀年事件：標示「主曆 1370 年」的年度推進通知。 |
| `ad1371` | `` | Year of Our Lord 1371 | 紀年事件：標示「主曆 1371 年」的年度推進通知。 |
| `ad1372` | `` | Year of Our Lord 1372 | 紀年事件：標示「主曆 1372 年」的年度推進通知。 |
| `ad1373` | `` | Year of Our Lord 1373 | 紀年事件：標示「主曆 1373 年」的年度推進通知。 |
| `ad1374` | `` | Year of Our Lord 1374 | 紀年事件：標示「主曆 1374 年」的年度推進通知。 |
| `ad1375` | `` | Year of Our Lord 1375 | 紀年事件：標示「主曆 1375 年」的年度推進通知。 |
| `ad1376` | `` | Year of Our Lord 1376 | 紀年事件：標示「主曆 1376 年」的年度推進通知。 |
| `ad1377` | `` | Year of Our Lord 1377 | 紀年事件：標示「主曆 1377 年」的年度推進通知。 |
| `ad1378` | `` | Year of Our Lord 1378 | 紀年事件：標示「主曆 1378 年」的年度推進通知。 |
| `ad1379` | `` | Year of Our Lord 1379 | 紀年事件：標示「主曆 1379 年」的年度推進通知。 |
| `ad1380` | `` | Year of Our Lord 1380 | 紀年事件：標示「主曆 1380 年」的年度推進通知。 |
| `ad1381` | `` | Year of Our Lord 1381 | 紀年事件：標示「主曆 1381 年」的年度推進通知。 |
| `ad1382` | `` | Year of Our Lord 1382 | 紀年事件：標示「主曆 1382 年」的年度推進通知。 |
| `ad1383` | `` | Year of Our Lord 1383 | 紀年事件：標示「主曆 1383 年」的年度推進通知。 |
| `ad1384` | `` | Year of Our Lord 1384 | 紀年事件：標示「主曆 1384 年」的年度推進通知。 |
| `ad1385` | `` | Year of Our Lord 1385 | 紀年事件：標示「主曆 1385 年」的年度推進通知。 |
| `ad1386` | `` | Year of Our Lord 1386 | 紀年事件：標示「主曆 1386 年」的年度推進通知。 |
| `ad1387` | `` | Year of Our Lord 1387 | 紀年事件：標示「主曆 1387 年」的年度推進通知。 |
| `ad1388` | `` | Year of Our Lord 1388 | 紀年事件：標示「主曆 1388 年」的年度推進通知。 |
| `ad1389` | `` | Year of Our Lord 1389 | 紀年事件：標示「主曆 1389 年」的年度推進通知。 |
| `ad1390` | `` | Year of Our Lord 1390 | 紀年事件：標示「主曆 1390 年」的年度推進通知。 |
| `ad1391` | `` | Year of Our Lord 1391 | 紀年事件：標示「主曆 1391 年」的年度推進通知。 |
| `ad1392` | `` | Year of Our Lord 1392 | 紀年事件：標示「主曆 1392 年」的年度推進通知。 |
| `ad1393` | `` | Year of Our Lord 1393 | 紀年事件：標示「主曆 1393 年」的年度推進通知。 |
| `ad1394` | `` | Year of Our Lord 1394 | 紀年事件：標示「主曆 1394 年」的年度推進通知。 |
| `ad1395` | `` | Year of Our Lord 1395 | 紀年事件：標示「主曆 1395 年」的年度推進通知。 |
| `ad1396` | `` | Year of Our Lord 1396 | 紀年事件：標示「主曆 1396 年」的年度推進通知。 |
| `ad1397` | `` | Year of Our Lord 1397 | 紀年事件：標示「主曆 1397 年」的年度推進通知。 |
| `ad1398` | `` | Year of Our Lord 1398 | 紀年事件：標示「主曆 1398 年」的年度推進通知。 |
| `ad1399` | `` | Year of Our Lord 1399 | 紀年事件：標示「主曆 1399 年」的年度推進通知。 |
| `ad1400` | `` | Year of Our Lord 1400 | 紀年事件：標示「主曆 1400 年」的年度推進通知。 |
| `ad1401` | `` | Year of Our Lord 1401 | 紀年事件：標示「主曆 1401 年」的年度推進通知。 |
| `ad1402` | `` | Year of Our Lord 1402 | 紀年事件：標示「主曆 1402 年」的年度推進通知。 |
| `ad1403` | `` | Year of Our Lord 1403 | 紀年事件：標示「主曆 1403 年」的年度推進通知。 |
| `ad1404` | `` | Year of Our Lord 1404 | 紀年事件：標示「主曆 1404 年」的年度推進通知。 |
| `ad1405` | `` | Year of Our Lord 1405 | 紀年事件：標示「主曆 1405 年」的年度推進通知。 |
| `ad1406` | `` | Year of Our Lord 1406 | 紀年事件：標示「主曆 1406 年」的年度推進通知。 |
| `ad1407` | `` | Year of Our Lord 1407 | 紀年事件：標示「主曆 1407 年」的年度推進通知。 |
| `ad1408` | `` | Year of Our Lord 1408 | 紀年事件：標示「主曆 1408 年」的年度推進通知。 |
| `ad1409` | `` | Year of Our Lord 1409 | 紀年事件：標示「主曆 1409 年」的年度推進通知。 |
| `ad1410` | `` | Year of Our Lord 1410 | 紀年事件：標示「主曆 1410 年」的年度推進通知。 |
| `ad1411` | `` | Year of Our Lord 1411 | 紀年事件：標示「主曆 1411 年」的年度推進通知。 |
| `ad1412` | `` | Year of Our Lord 1412 | 紀年事件：標示「主曆 1412 年」的年度推進通知。 |
| `ad1413` | `` | Year of Our Lord 1413 | 紀年事件：標示「主曆 1413 年」的年度推進通知。 |
| `ad1414` | `` | Year of Our Lord 1414 | 紀年事件：標示「主曆 1414 年」的年度推進通知。 |
| `ad1415` | `` | Year of Our Lord 1415 | 紀年事件：標示「主曆 1415 年」的年度推進通知。 |
| `ad1416` | `` | Year of Our Lord 1416 | 紀年事件：標示「主曆 1416 年」的年度推進通知。 |
| `ad1417` | `` | Year of Our Lord 1417 | 紀年事件：標示「主曆 1417 年」的年度推進通知。 |
| `ad1418` | `` | Year of Our Lord 1418 | 紀年事件：標示「主曆 1418 年」的年度推進通知。 |
| `ad1419` | `` | Year of Our Lord 1419 | 紀年事件：標示「主曆 1419 年」的年度推進通知。 |
| `ad1420` | `` | Year of Our Lord 1420 | 紀年事件：標示「主曆 1420 年」的年度推進通知。 |
| `ad1421` | `` | Year of Our Lord 1421 | 紀年事件：標示「主曆 1421 年」的年度推進通知。 |
| `ad1422` | `` | Year of Our Lord 1422 | 紀年事件：標示「主曆 1422 年」的年度推進通知。 |
| `ad1423` | `` | Year of Our Lord 1423 | 紀年事件：標示「主曆 1423 年」的年度推進通知。 |
| `ad1424` | `` | Year of Our Lord 1424 | 紀年事件：標示「主曆 1424 年」的年度推進通知。 |
| `ad1425` | `` | Year of Our Lord 1425 | 紀年事件：標示「主曆 1425 年」的年度推進通知。 |
| `ad1426` | `` | Year of Our Lord 1426 | 紀年事件：標示「主曆 1426 年」的年度推進通知。 |
| `ad1427` | `` | Year of Our Lord 1427 | 紀年事件：標示「主曆 1427 年」的年度推進通知。 |
| `ad1428` | `` | Year of Our Lord 1428 | 紀年事件：標示「主曆 1428 年」的年度推進通知。 |
| `ad1429` | `` | Year of Our Lord 1429 | 紀年事件：標示「主曆 1429 年」的年度推進通知。 |
| `ad1430` | `` | Year of Our Lord 1430 | 紀年事件：標示「主曆 1430 年」的年度推進通知。 |
| `ad1431` | `` | Year of Our Lord 1431 | 紀年事件：標示「主曆 1431 年」的年度推進通知。 |
| `ad1432` | `` | Year of Our Lord 1432 | 紀年事件：標示「主曆 1432 年」的年度推進通知。 |
| `ad1433` | `` | Year of Our Lord 1433 | 紀年事件：標示「主曆 1433 年」的年度推進通知。 |
| `ad1434` | `` | Year of Our Lord 1434 | 紀年事件：標示「主曆 1434 年」的年度推進通知。 |
| `ad1435` | `` | Year of Our Lord 1435 | 紀年事件：標示「主曆 1435 年」的年度推進通知。 |
| `ad1436` | `` | Year of Our Lord 1436 | 紀年事件：標示「主曆 1436 年」的年度推進通知。 |
| `ad1437` | `` | Year of Our Lord 1437 | 紀年事件：標示「主曆 1437 年」的年度推進通知。 |
| `ad1438` | `` | Year of Our Lord 1438 | 紀年事件：標示「主曆 1438 年」的年度推進通知。 |
| `ad1439` | `` | Year of Our Lord 1439 | 紀年事件：標示「主曆 1439 年」的年度推進通知。 |
| `ad1440` | `` | Year of Our Lord 1440 | 紀年事件：標示「主曆 1440 年」的年度推進通知。 |
| `ad1441` | `` | Year of Our Lord 1441 | 紀年事件：標示「主曆 1441 年」的年度推進通知。 |
| `ad1442` | `` | Year of Our Lord 1442 | 紀年事件：標示「主曆 1442 年」的年度推進通知。 |
| `ad1443` | `` | Year of Our Lord 1443 | 紀年事件：標示「主曆 1443 年」的年度推進通知。 |
| `ad1444` | `` | Year of Our Lord 1444 | 紀年事件：標示「主曆 1444 年」的年度推進通知。 |
| `ad1445` | `` | Year of Our Lord 1445 | 紀年事件：標示「主曆 1445 年」的年度推進通知。 |
| `ad1446` | `` | Year of Our Lord 1446 | 紀年事件：標示「主曆 1446 年」的年度推進通知。 |
| `ad1447` | `` | Year of Our Lord 1447 | 紀年事件：標示「主曆 1447 年」的年度推進通知。 |
| `ad1448` | `` | Year of Our Lord 1448 | 紀年事件：標示「主曆 1448 年」的年度推進通知。 |
| `ad1449` | `` | Year of Our Lord 1449 | 紀年事件：標示「主曆 1449 年」的年度推進通知。 |
| `ad1450` | `` | Year of Our Lord 1450 | 紀年事件：標示「主曆 1450 年」的年度推進通知。 |
| `ad1451` | `` | Year of Our Lord 1451 | 紀年事件：標示「主曆 1451 年」的年度推進通知。 |
| `ad1452` | `` | Year of Our Lord 1452 | 紀年事件：標示「主曆 1452 年」的年度推進通知。 |
| `ad1453` | `` | Year of Our Lord 1453 | 紀年事件：標示「主曆 1453 年」的年度推進通知。 |
| `ad1454` | `` | Year of Our Lord 1454 | 紀年事件：標示「主曆 1454 年」的年度推進通知。 |
| `mongols_invasion_warn` | `` | To New Menace! | 蒙古西征預警事件，提示東方新威脅即將來臨。 |
| `gunpowder_discovered` | `` | A Deadly New Weapon! | 歷史事件通知：火藥技術問世，宣告致命新武器即將改變戰場。 |

---

## 3. `campaign_script.txt` 全部 `historic_event` 清單（共 86 個不重複 ID）

| # | 事件 ID | 遊戲內標題 (`TITLE`) | 說明節錄 (`BODY`) | 中文說明 |
| ---: | :--- | :--- | :--- | :--- |
| 1 | `presentazione` | Welcome to Bellum Crucis 6.2! | Greetings my lord.  Before you begin your campaign, allow me to offer you advice that you may find valuable while making... | 第0回合玩家派系回合開始時觸發的《Bellum Crucis 6.2》開場歡迎與新手攻略建議。 |
| 2 | `egypt_conversion` | A New Faith for a New Age | While the roots of Islam spread throughout the East, a group of nobles has come forward to suggest that the Egyptian pop... | 當埃及派系領土少於15座且計時器達43時觸發，提示放棄什葉派改信遜尼派伊斯蘭教。 |
| 3 | `egypt_converts` | Egypt has converted to Sunni Islam | Islam rejoices! The Muslim Faith has added a new sheep to the fold. The Egyptians have agreed to abandon the Shiite fait... | 改信通知：埃及已放棄什葉派並改信遜尼派伊斯蘭教。 |
| 4 | `cumans_conversion` | A New Faith for a New Age | While the roots of the Roman Catholic Church spread throughout Europe, a group of nobles has come forward to suggest tha... | 當庫曼派系領土少於15座且計時器達135時觸發，詢問是否改信羅馬天主教（接受後與神聖羅馬帝國關係設為0）。 |
| 5 | `cumans_converts` | The Cumans have converted to Roman Catholicism! | Christianity rejoices! The Mother Church has added a new sheep to her fold. The Cumans have agreed to abandon their paga... | 改信通知：庫曼已放棄異教信仰並改信羅馬天主教。 |
| 6 | `mongols_conversion` | A New Faith for a New Age | While the roots of Islam spread throughout the East, a group of nobles has come forward to suggest that the Mongol popul... | 當蒙古派系領土少於15座且計時器達150以上時觸發，提示放棄異教改信伊斯蘭教。 |
| 7 | `mongols_converts` | The Mongols have converted to Islam! | Islam rejoices! The Muslim Faith has added a new sheep to the fold. The Mongols have agreed to abandon their pagan ways ... | 改信通知：蒙古已放棄傳統異教信仰並改信伊斯蘭教。 |
| 8 | `saxons_heretic_conversion` | War on Paganism | While the roots of Catholicism spread throughout Europe, a group of nobles opposed to the Roman Curia has come forward t... | 當挪威（saxons）遭教宗絕罰且隨機機率大於97%時觸發，詢問是否脫離羅馬教廷改信異教。 |
| 9 | `saxons_converts` | Norway returns to Paganism! | Great celebrations were held in all the ancient pagan temples in the realm for the ceremony that marked the farewell to ... | 改信通知：挪威放棄基督教並重返古代異教信仰。 |
| 10 | `saxons_antipope` | --- | --- | 挪威相關對立教宗（Antipope）佔位事件（無標題與內文）。 |
| 11 | `saxons_reconversion` | The Pope’s forgiveness | In his immeasurable mercy, the Supreme Pontiff has offered the possibility to return to the Holy Roman Church, abandonin... | 當挪威（saxons）信仰異教且與教皇國結盟時觸發，教宗寬恕並邀請其重返羅馬天主教會。 |
| 12 | `saxons_reconverts` | The Norwegians return to Catholicism! | Christianity rejoices! The Mother Church has brought back a sheep to her fold. The Norwegians have agreed to abandon the... | 改信通知：挪威人重返羅馬天主教會的懷抱。 |
| 13 | `saxons_antipope_death` | --- | --- | 挪威相關對立教宗逝世佔位事件（無標題與內文）。 |
| 14 | `barons_heretic_conversion` | A Christian conversion? | In his immeasurable mercy, His Holiness has offered you the chance to convert to Catholicism becoming part of the Holy R... | 當立陶宛（barons）於1224年後且隨機機率大於97%時觸發，教宗邀請其改信天主教（接受後調整神羅與聖城計數器）。 |
| 15 | `barons_converts` | Lithuania is Catholic! | Christendom rejoices! The Mother Church has conducted a new sheep in its fold. The Lithuanian people have agreed to aban... | 改信通知：立陶宛人民已放棄異教並改信羅馬天主教。 |
| 16 | `barons_antipope` | --- | --- | 立陶宛相關對立教宗（Antipope）佔位事件（無標題與內文）。 |
| 17 | `barons_reconversion` | The return of paganism? | Although the roots of Catholicism are spreading throughout Europe, a group of nobles impatient towards the Roman Curia a... | 當立陶宛（barons）信仰天主教且未成立波蘭-立陶宛聯盟時觸發，貴族提議放棄天主教重返異教信仰。 |
| 18 | `barons_reconverts` | The pagan Lithuania back! | Great celebrations were held in all the ancient pagan temples of the kingdom for the ceremony that marked the farewell t... | 改信通知：立陶宛放棄天主教並重返古代異教信仰。 |
| 19 | `barons_antipope_death` | --- | --- | 立陶宛相關對立教宗逝世佔位事件（無標題與內文）。 |
| 20 | `fine_templari` | End of the Templars? | The order of the Templaris, after the repeated defeats in Earth Santa, it sets out to the sunset: the fundamental reason... | 開局第0回合且耶路撒冷由諾曼人控制時觸發，詢問聖殿騎士團在聖地失利後是否解散存續。 |
| 21 | `templari_condannati` | Templars declared Heretics! | From this moment, all the centers of the order of the Templaris, declared heretical from the Pope, you/they will be dism... | 聖殿騎士團遭教宗宣告為異端並解散各地駐地。 |
| 22 | `hre_antipapal_election_emperor_event` | A New Holy Roman Emperor! | From the sacred hands of the Imperial Antipope, a new Emperor has received the sacred crown which symbolizes his suprema... | 神聖羅馬帝國新任皇帝由帝國對立教宗加冕登基的通知。 |
| 23 | `hre_papal_election_emperor_event` | A New Holy Roman Emperor! | From the sacred hands of the Roman Pontiff, a new Emperor has received the sacred crown which symbolizes his supremacy o... | 神聖羅馬帝國新任皇帝由羅馬教宗親自加冕登基的通知。 |
| 24 | `france_antipapal_election_emperor_event` | A New King of France! | From the sacred hands of the French Antipope, a new King has received the sacred crown which symbolizes his supremacy ov... | 法蘭西新任國王由法蘭西對立教宗加冕登基的通知。 |
| 25 | `france_papal_election_emperor_event` | A New King of France! | From the sacred hands of the Archbishop of Rheims, a new King has received the sacred crown which symbolizes his suprema... | 法蘭西新任國王由蘭斯大主教加冕登基的通知。 |
| 26 | `england_antipapal_election_emperor_event` | A New King of England! | From the sacred hands of the English Antipope, a new King has received the sacred crown which symbolizes his supremacy o... | 英格蘭新任國王由英格蘭對立教宗加冕登基的通知。 |
| 27 | `england_papal_election_emperor_event` | A New King of England! | From the sacred hands of the Archbishop of Canterbury, a new King has received the sacred crown which symbolizes his sup... | 英格蘭新任國王由坎特伯里大主教加冕登基的通知。 |
| 28 | `spain_antipapal_election_emperor_event` | A New King of Spain! | From the sacred hands of the Spanish Antipope, a new King has received the sacred crown which symbolizes his supremacy o... | 西班牙新任國王由西班牙對立教宗加冕登基的通知。 |
| 29 | `spain_papal_election_emperor_event` | A New King of Spain! | From the sacred hands of the Archbishop of Toledo, a new King has received the sacred crown which symbolizes his suprema... | 西班牙新任國王由托萊多大主教加冕登基的通知。 |
| 30 | `venice_antipapal_election_emperor_event` | A New King of Italy! | From the sacred hands of the Antipope, a new King has received the sacred Iron Crown which symbolizes his supremacy over... | 義大利新任國王由對立教宗授予鐵王冠加冕登基的通知。 |
| 31 | `venice_papal_election_emperor_event` | A New King of Italy! | From the sacred hands of the Archbishop of Milan, a new King has received the sacred Iron Crown which symbolizes his sup... | 義大利新任國王由米蘭大主教授予鐵王冠加冕登基的通知。 |
| 32 | `arnaldo_da_brescia` | A new heresy! | Arnold of Brescia was a religious reformer, characterized by considerable eloquence and strong dislike for the tradition... | 宗教異端事件：介紹反對教廷傳統的義大利宗教改革者布雷西亞的阿諾德（Arnold of Brescia）。 |
| 33 | `henri_di_losanna` | A new heresy! | Henry of Lausanne is a heretical itinerant preacher, also known as the monk Henri de Lausanne, named after the city wher... | 宗教異端事件：介紹十二世紀遊方異端傳教士洛桑的亨利（Henry of Lausanne）。 |
| 34 | `niklot` | A new heresy! | Nyklot was a pagan leader, Prince of the Obotrite Slavs and progenitor of the House of Mecklenburg. In 1130 he became he... | 宗教異端事件：介紹奧博特里特斯拉夫異教領袖、梅克倫堡家族始祖尼克洛特（Niklot）。 |
| 35 | `david_alroy` | A new heresy! | David Alroy (birth name: Menahem ben Solomon) was a self-proclaimed Jewish Messiah, born in Amedi, Iraq. He studied the ... | 宗教異端事件：介紹出生於伊拉克的自稱猶太彌賽亞大衛·阿爾羅伊（David Alroy）。 |
| 36 | `bogomili` | A new heresy! | The creation of the doctrine of Bogomilism is attributed to Bogomil, whose name is the Bulgarian-language counterpart of... | 宗教異端事件：介紹源於保加利亞的基督教異端波格米爾派（Bogomilism）。 |
| 37 | `valdesius` | A new heresy! | Peter Waldo of Lyons inspired the development of the Waldensian Evangelical Church. Founder of the Waldensians, in his p... | 宗教異端事件：介紹創立瓦勒度派（Waldensians）的里昂商人彼得·瓦勒度（Peter Waldo）。 |
| 38 | `esclarmonde_de_foix` | A new heresy! | Esclarmonde de Foix, called Esclarmonde the Great, was an important figure of the Cathar heresy. She was the daughter of... | 宗教異端事件：介紹純潔派（Cathar）重要女性領袖埃斯克拉蒙德·德·富瓦（Esclarmonde de Foix）。 |
| 39 | `guglielma_la_boema` | A new heresy! | Wilhelmina of Bohemia was the alleged daughter of the Bohemian King Ottokar I. Wilhelmina arrived at Milan in 1260, acco... | 宗教異端事件：介紹1260年抵米蘭的神秘主義者波希米亞的威廉明娜（Wilhelmina of Bohemia）。 |
| 40 | `gherardo_segarelli` | A new heresy! | Gerard Segarelli was a millenarian Italian preacher. In 1260, the year in which, according to the forecasts of Gioacchin... | 宗教異端事件：介紹義大利千禧年主義傳教士傑拉爾多·塞加雷利（Gerard Segarelli）。 |
| 41 | `dolcino_da_novara` | A new heresy! | Dolcino of Novara was a millenarian Italian preacher. His real name was probably Davide Tornielli. His actual birthplace... | 宗教異端事件：介紹義大利千禧年主義傳教士諾瓦拉的多爾奇諾（Dolcino of Novara）。 |
| 42 | `marsilio_da_padova` | A new heresy! | Marsilius of Padua was an Italian philosopher and author. Born into a family of judges and notaries who lived near the D... | 宗教異端事件：介紹義大利哲學家與作家帕多瓦的馬西略（Marsilius of Padua）。 |
| 43 | `cecco_d_ascoli` | A new heresy! | Francesco Stable, better known as Cecco d'Ascoli, was a poet, physician, teacher, astrologer/astronomer, and philosopher... | 宗教異端事件：介紹義大利詩人、醫師與占星家阿斯科利的切科（Cecco d'Ascoli）。 |
| 44 | `strigolniki` | A new heresy! | "Strigolniki" was the epitaph used for the followers of the first Russian heretical sect which developed between the mid... | 宗教異端事件：介紹十四世紀中葉興起於俄羅斯的第一支異端派別斯特里戈爾尼基派（Strigolniki）。 |
| 45 | `menahmen` | Un influente rabbino | Menahem ben Solomon ben Isaac è un rabbino e autore dei celebri manoscritti "Sekel Tob" e "Eben Bohan", vissuto in Itali... | 猶太拉比人物事件：介紹義大利猶太拉比與經注手稿作者梅納赫姆·本·所羅門（Menahem ben Solomon）。 |
| 46 | `nahmanides` | An influential Rabbi | Nahmanides, soprannome di Rabbi Moses ben Nahman Girondi oppure Bonastruc ça Porta (oltre all'acronimo Ramban), nacque a... | 猶太拉比人物事件：介紹著名猶太拉比與學者納赫馬尼德（Nahmanides / Ramban）。 |
| 47 | `haabel` | An influential Rabbi | Judah ben Elijah (in ebraico, Yehuda ben Eliyahu) Hadassi (ossia di Edessa), detto ha-Abel, è un rabbino e studioso ebra... | 猶太拉比人物事件：介紹卡拉派猶太學者與拉比猶大·哈達西（Judah ben Elijah Hadassi）。 |
| 48 | `abenezra` | An influential Rabbi | Abenezra, acronimo di Abraham ben Meir Ibn Ezra, nacque a Tudela, in Navarra, nel 1089 (anno in cui la città era sotto l... | 猶太拉比人物事件：介紹出生於納瓦拉圖德拉的猶太學者亞伯拉罕·伊本·埃茲拉（Abraham Ibn Ezra）。 |
| 49 | `tam` | An influential Rabbi | Rabbeinu Tam, soprannome di Jacob ben Meir, è uno dei più rinomati tosafisti francesi del XII secolo, un'eminente autori... | 猶太拉比人物事件：介紹十二世紀法國最負盛名的《塔木德》托薩福特學派權威拉貝努·塔姆（Rabbeinu Tam）。 |
| 50 | `abulafia` | An influential Rabbi | Abramo Abulafia (Abraham ben Samuel Abulafia) nacque a Saragozza, nel 1240; è un filosofo e mistico spagnolo di origini ... | 猶太拉比人物事件：介紹出生於薩拉戈薩的西班牙猶太神秘主義哲學家亞伯拉罕·阿布拉菲亞（Abraham Abulafia）。 |
| 51 | `hillel` | An influential Rabbi | Hillel ben Samuel da Verona, nato nel 1220, è un rabbino, filosofo e medico italiano. Hillel probabilmente non è nato a ... | 猶太拉比人物事件：介紹義大利猶太拉比、哲學家與醫師維羅納的希勒爾（Hillel ben Samuel）。 |
| 52 | `paganus` | An influential Rabbi | L'afflusso di nuovi ebrei a Genova, e quindi l'ingrandimento della comunità, inizia a diventare considerevole soltanto n... | 猶太拉比人物事件：記述熱那亞猶太社群隨新移民湧入而逐漸壯大的歷史背景。 |
| 53 | `eliezer` | An influential Rabbi | Eliezer ben Samuel (noto anche come Eliezer di Verdun, ovvero Verona) è un ebreo italico, tosafista e autorità rabbinica... | 猶太拉比人物事件：介紹義大利猶太托薩福特學者與宗教權威凡爾登的以利以謝（Eliezer ben Samuel）。 |
| 54 | `shlomo` | An influential Rabbi | Rashba, acronimo di Shlomo ben Aderet, è un rabbino, halakista e talmudista, del XIII secolo. Nato nel 1235, a Barcellon... | 猶太拉比人物事件：介紹十三世紀巴塞隆納著名拉比與《塔木德》律法學者拉什巴（Shlomo ben Aderet）。 |
| 55 | `ritva` | An influential Rabbi | Ritva, acronimo di Yom Tov ben Avraham Asevilli, è un famoso rabbino e halakista, noto per i suoi commenti sul Talmud. I... | 猶太拉比人物事件：介紹以《塔木德》注釋聞名的拉比與律法學者里特瓦（Yom Tov ben Avraham Asevilli）。 |
| 56 | `yahia` | An influential Rabbi | Yahia Ben Yahi III, noto anche come Jahia Negro Ibn Ya'isch, è il rabbino capo del Portogallo. Nacque a Cordoba da Yahia... | 猶太拉比人物事件：介紹出身科爾多瓦的葡萄牙首席拉比亞希亞·本·亞希三世（Yahia Ben Yahi III）。 |
| 57 | `phineas` | An influential Rabbi | R. Phineas ben Meshullam è il rabbino capo di Alessandria nella seconda metà del XII secolo. Di origini francesi, si tra... | 猶太拉比人物事件：介紹十二世紀下半葉源自法國的亞歷山大港首席拉比菲尼哈斯·本·梅舒拉姆（Phineas ben Meshullam）。 |
| 58 | `rid` | An influential Rabbi | Isaiah di Trani ben Mali (detto il Vecchio), noto con l'acronimo Rid, è un eminente talmudista italico. Nato a Trani, un... | 猶太拉比人物事件：介紹出生於特拉尼的義大利傑出《塔木德》學者以賽亞·迪·特拉尼（Isaiah di Trani / Rid）。 |
| 59 | `abu` | An influential Rabbi | Abu al-Bayyan al-Mudawwar è uno scienziato, dottore karaita, e opera come fisico prima presso la corte del califfo fatim... | 猶太拉比人物事件：介紹曾任職於法蒂瑪哈里發宮廷的卡拉派猶太科學家與醫師阿布·阿爾-巴揚（Abu al-Bayyan al-Mudawwar）。 |
| 60 | `rosh` | An influential Rabbi | Rosh, acronimo di Asher ben Jehiel (in ebraico Asher ben Yechiel, a volte semplicemente Rabbenu Asher o Rabbi Asher o As... | 猶太拉比人物事件：介紹著名猶太律法權威拉比阿舍爾·本·耶希爾（Asher ben Jehiel / Rosh）。 |
| 61 | `rash` | An influential Rabbi | Samson ben Abraham, noto come Rash (acronimo del suo nome) di Sens o "Principe di Sens", nacque nel 1150 in Francia sett... | 猶太拉比人物事件：介紹十二世紀法國北部的《塔木德》學者「桑斯親王」拉什（Samson ben Abraham）。 |
| 62 | `petachiah` | An influential Rabbi | Petachiah di Ratisbona, noto anche come Petachiah ben Yakov e Moses Petachiah, è un rabbino di origini tedesche del XII-... | 猶太拉比人物事件：介紹十二至十三世紀德國猶太拉比雷根斯堡的佩塔希亞（Petachiah of Regensburg）。 |
| 63 | `plat` | An influential Rabbi | Joseph ibn Plat è una grande autorità religiosa rabbinica tra la fine del XII e l'inizio del XIII secolo. Nato probabilm... | 猶太拉比人物事件：介紹十二世紀末至十三世紀初著名猶太宗教權威約瑟夫·伊本·普拉特（Joseph ibn Plat）。 |
| 64 | `ri` | An influential Rabbi | Isaac ben Samuel detto il Vecchio ("ha-Zaken"), noto con l'acronimo Ri, è un rabbino tosafista e commentatore biblico de... | 猶太拉比人物事件：介紹托薩福特學派拉比與聖經注釋家「長者」以撒·本·撒母耳（Isaac ben Samuel / Ri）。 |
| 65 | `raaven` | An influential Rabbi | Ra'aven, acronimo di Eliezer ben Nathan di Magonza, è un rabbino, halakista e poeta liturgico. Nato nel 1090 a Magonza, ... | 猶太拉比人物事件：介紹美因茨的拉比、律法家與禮拜詩人以利以謝·本·拿單（Eliezer ben Nathan / Ra'aven）。 |
| 66 | `hakohen` | An influential Rabbi | HaKohen, acronimo di Mordechai ben Hillel, noto anche come il Mordechai, è un autorevole rabbino e posek (legale ebreo) ... | 猶太拉比人物事件：介紹猶太律法判例權威拉比莫迪凱·本·希勒爾（Mordechai ben Hillel HaKohen）。 |
| 67 | `moses` | An influential Rabbi | Moses di Kiev, o Moses delle Russie, è un rabbino talmusista nato e vissuto a Kiev fino al 1124, anno in cui gli ebrei v... | 猶太拉比人物事件：介紹曾居於基輔至1124年的《塔木德》拉比基輔的摩西（Moses of Kiev）。 |
| 68 | `isaac` | An influential Rabbi | Isaac di Chernigov, probabilmente corrispondente a quell'Isaac di Russia citato in un documento inglese del 1181, è un r... | 猶太拉比人物事件：介紹1181年英國文獻提及的俄羅斯猶太拉比切爾尼戈夫的以撒（Isaac of Chernigov）。 |
| 69 | `dorbolo` | An influential Rabbi | Isaac ben Dorbolo è un famoso rabbino della seconda metà del XII secolo. Secondo alcuni studiosi egli fu figlio di un co... | 猶太拉比人物事件：介紹十二世紀下半葉著名猶太拉比以撒·本·多爾博洛（Isaac ben Dorbolo）。 |
| 70 | `halavan` | An influential Rabbi | Ha-Lavan detto il Bianco (nome completo: Isaac ben Jacob or Yitzhak ben Yaakov) è un rabbino, tosafista e poeta liturgic... | 猶太拉比人物事件：介紹托薩福特學派拉比與禮拜詩人「白者」哈-拉萬（Isaac ben Jacob Ha-Lavan）。 |
| 71 | `jacob` | An influential Rabbi | Jacob ben Asher, noto anche come Ba'al ha-Turim (ossia "Maestro delle Righe" per il suo capolavoro della legge ebraica h... | 猶太拉比人物事件：介紹猶太律法巨著作者「行數大師」雅各·本·阿舍爾（Jacob ben Asher）。 |
| 72 | `nathanael` | An influential Rabbi | Jacob ben Nathanael ibn al-Fayyumi è la massima autorità rabbinica in Arabia Meridionale nella seconda metà del XII seco... | 猶太拉比人物事件：介紹十二世紀下半葉南阿拉伯最高猶太拉比權威雅各·本·拿單業（Jacob ben Nathanael）。 |
| 73 | `player_first_huge_cathedral` | The first cathedral in the world | whole Christianity has turned the look marveled in front of the towering magnificence of the cathedral that your people ... | 建築成就事件：玩家率先建成世界第一座宏偉大教堂（Huge Cathedral）的榮耀通知。 |
| 74 | `player_first_great_jama` | The First Great Jama | For Muslims the worship of symbols is a sin, given that the Prophet, praised be his name, has decreed that the represent... | 建築成就事件：玩家率先建成第一座大清真寺（Great Jama）的榮耀通知。 |
| 75 | `player_first_cathedral` | The First Cathedral | All of Christendom has turned its gaze at the towering grandeur of the Cathedral you have raised. A structure unrivalled... | 建築成就事件：玩家率先建成第一座大教堂（Cathedral）的榮耀通知。 |
| 76 | `player_first_abbey` | The First Abbey | All of Christendom has turned its gaze at the towering grandeur of the Abbey you have raised. A structure unrivalled thr... | 建築成就事件：玩家率先建成第一座修道院（Abbey）的榮耀通知。 |
| 77 | `jerusalem_christians` | Jerusalem Recaptured! | By the grace of God, the brave and chivalrous men who took up the cross in the name of the Lord were able to recapture J... | 宗教聖城事件：基督教十字軍成功光復聖城耶路撒冷。 |
| 78 | `jerusalem_muslims` | Jerusalem Conquered! | Today, the followers of the Prophet Muhammad rejoice. Muslim armies have conquered the Holy City of Jerusalem! | 宗教聖城事件：穆斯林軍隊成功攻克聖城耶路撒冷。 |
| 79 | `medina_muslims` | Medina Conquered! | Today, the followers of the Prophet Muhammad rejoice. Muslim armies have conquered the Holy City of Medina! | 宗教聖城事件：穆斯林軍隊成功攻克聖城麥地那。 |
| 80 | `kalmar_notification_denmark` | Kalmar Union | With good reason the Nordic writers believed that if Denmark had used its considerable military power to conquer key set... | 歷史聯盟事件：丹麥達成條件觸發卡爾馬聯盟（Kalmar Union）通知。 |
| 81 | `kalmar_notification_saxons` | Kalmar Union | With good reason the Nordic writers believed that if Norway had used its considerable military power to conquer key sett... | 歷史聯盟事件：挪威達成條件觸發卡爾馬聯盟（Kalmar Union）通知。 |
| 82 | `polonialituania_notification_poland` | Polish-Lithuana | Action often follows a reaction equally vehement: the ruthless attacks of the neighboring municipalities, covetous of th... | 歷史聯盟事件：波蘭達成條件觸發波蘭-立陶宛聯盟通知。 |
| 83 | `polonialituania_notification_barons` | Polish-Lithuana | Action often follows a reaction equally vehement: the ruthless attacks of the neighboring municipalities, covetous of th... | 歷史聯盟事件：立陶宛達成條件觸發波蘭-立陶宛聯盟通知。 |
| 84 | `terrasanta_discovered` | The Holy Land in Sight! | My Lord, on our trip goes well and thanks to the benevolence of God we are going to set foot in the Holy Land, in search... | 地理探索事件：船隊即將登陸聖地（The Holy Land）海岸的發現通知。 |
| 85 | `britannia_discovered` | Britannia in Sight! | My Sovereign, we are about to disembark on the British coast, in search of fortune and glory! Britain is an island dispu... | 地理探索事件：船隊即將登陸不列顛（Britannia）海岸的發現通知。 |
| 86 | `lithuania_discovered` | Lithuania in Sight! | My Sire, we're about to enter into the dark forests of the eastern Baltic, lands populated by Lithuanians, fierce and sa... | 地理探索事件：軍隊即將深入東波羅的海立陶宛森林的發現通知。 |
