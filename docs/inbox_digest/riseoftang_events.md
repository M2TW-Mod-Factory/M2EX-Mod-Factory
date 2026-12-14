# rise_of_tang@1.0 二擇一腳本與全部事件整理

- **主腳本**: `data/world/maps/campaign/imperial_campaign/▒╕╖▌/campaign_script.txt`
- **編年史事件檔**: `(none)`
- **Lua / Squirrel 腳本數**: 0

---

## 1. 二擇一選項腳本（`historic_event <id> true`，共 2 個）

| 事件 ID | 遊戲內標題 (`TITLE`) | 觸發條件與分支效果 | 遊戲內說明 (`BODY` 節錄) | 中文說明 |
| :--- | :--- | :--- | :--- | :--- |
| `assassins` | Disable assassin recruitment? | `monitor_event FactionTurnStart FactionIsLocal` / `and I_TurnNumber = 0`; `historic_event	assassins true` | Are you still worrying about the heads of your ministers? Are you still worried about  | 是否停用刺客招募（第 0 回合玩家回合開始觸發的二擇一選項） |
| `script_test` | "Eurasian Winds Total War" 2.0 Grand Map Edition   \n | `monitor_event FactionTurnStart FactionIsLocal ;` / `historic_event script_test true`; `terminate_monitor` | -----------THE GAME START --------------  | 《歐亞風雲 2.0 大地圖版》開局提示與劇本說明（第 0 回合觸發並終止監聽） |

---

## 2. `descr_events.txt` 編年史固定事件（共 0 條）

- 無 `descr_events.txt` 編年史事件。


---

## 3. `campaign_script.txt` 全部 `historic_event` 清單（共 19 個不重複 ID）

| # | 事件 ID | 遊戲內標題 (`TITLE`) | 說明節錄 (`BODY`) | 中文說明 |
| ---: | :--- | :--- | :--- | :--- |
| 1 | `Song_intro` | Welcome to the Tang Dynasty | Welcome to play as the Tang Dynasty and conquer all directions.   | 大唐開局歡迎事件（選擇大唐勢力、征戰四方） |
| 2 | `ASEMWAR` | Eurasian Winds 2.0 Grand Map Edition Opening Situation | Opening in 619 AD, the Tang Dynasty rises in East Asia; in West Asia and Europe, the Byzantine Empire and the Sassanid D... | 《歐亞風雲 2.0 大地圖版》公元 619 年開局局勢介紹（東亞大唐崛起、西亞歐洲拜占庭與薩珊並立） |
| 3 | `AMERICA_DISCOVERED` | Eurasian Winds Total War | ： | 《歐亞風雲》通用標題事件（佔位／美洲發現事件 ID 複用） |
| 4 | `LYWA` | Major Events in 619 AD | China:  1. The Tang Dynasty implemented preferential treatment for the imperial clan, initially established the Zuyongdi... | 公元 619 年大事記（大唐優待宗室、初定租庸調法等） |
| 5 | `LYWB` | Major Events in 620 AD | China:   | 公元 620 年大事記（中國歷史紀事） |
| 6 | `LYWC` | Major Events in 621 AD | China:   | 公元 621 年大事記（中國歷史紀事） |
| 7 | `LYWD` | Major Events in 622 AD | China:   | 公元 622 年大事記（中國歷史紀事） |
| 8 | `LYWE` | Major Events in 623 AD | China:   | 公元 623 年大事記（中國歷史紀事） |
| 9 | `LYWF` | Major Events in 624 AD | China:   | 公元 624 年大事記（中國歷史紀事） |
| 10 | `LYWG` | Major Events in 625 AD | China:   | 公元 625 年大事記（中國歷史紀事） |
| 11 | `LYWH` | Major Events in 626 AD | China:   | 公元 626 年大事記（中國歷史紀事） |
| 12 | `LYWI` | Major Events in 627 AD | China: | 公元 627 年大事記（中國歷史紀事） |
| 13 | `LYWJ` | Major Events in 628 AD | China:   | 公元 628 年大事記（中國歷史紀事） |
| 14 | `LYWK` | Major Events in 629 AD | China:   | 公元 629 年大事記（中國歷史紀事） |
| 15 | `LYWL` | Major Events in 630 AD | China:   | 公元 630 年大事記（中國歷史紀事） |
| 16 | `LYWM` | Major Events in 631 AD | China:   | 公元 631 年大事記（中國歷史紀事） |
| 17 | `LYWN` | Major Events in 632 AD | China:   | 公元 632 年大事記（中國歷史紀事） |
| 18 | `assassins` | Disable assassin recruitment? | Are you still worrying about the heads of your ministers? Are you still worried about  | 是否停用刺客招募（對應二擇一選項事件） |
| 19 | `script_test` | "Eurasian Winds Total War" 2.0 Grand Map Edition   \n | -----------THE GAME START --------------  | 《歐亞風雲 2.0 大地圖版》開局測試／啟動事件 |
