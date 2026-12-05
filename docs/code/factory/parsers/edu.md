# `factory/parsers/edu.py` 說明文件

- **原始碼路徑**：`factory/parsers/edu.py`
- **所屬層級**：Layer 1 `export_descr_unit.txt` (EDU) 完整解析器
- **外部依賴**：無（標準庫 `re`, `pathlib`）

## 1. 設計原理
M2TW 的 `data/export_descr_unit.txt` 以空行與 `type <Unit Name>` 分隔每個兵種區塊，行尾常帶 `;` 註解，欄位以逗號分隔。
本解析器以 `re.split(r"(?=^type\s+)", text, flags=re.M)` 切分區塊，保留完整原始區塊文字 `raw_block`（供 `unit_compiler.py` 原位精準修補而不遺失自訂旗標），並將所有戰鬥數值轉為結構化型別供 GUI Unit Studio 直接帶入編輯器。

## 2. 輸出欄位結構
每筆兵種字典包含：
- **識別欄位**：`type`, `dictionary`, `category`（`infantry`/`cavalry`/`siege`/`handler`）, `class`, `soldier_model`, `armour_models`（自動將 `soldier_model` 併入首位避免遺漏）, `mount`, `ownership`, `raw_block`。
- **完整 `stats` 子字典**：
  - `soldier_count`, `hp`, `mount_hp`
  - **主武器**：`pri_attack`, `pri_charge`, `pri_missile`, `pri_range`, `pri_ammo`, `pri_weapon_type`, `pri_tech_type`, `pri_attr`
  - **副武器**：`sec_attack`, `sec_charge`, `sec_missile`, `sec_range`, `sec_ammo`, `sec_weapon_type`, `sec_attr`
  - **護甲與士氣**：`armour`, `defence_skill`, `shield`, `morale`, `discipline`, `training`
  - **經濟與坐騎**：`recruit_turns`, `recruit_cost`, `upkeep`, `mount`, `mount_effect`, `attributes`

## 3. 公開函式 API
- `parse_edu_text(text: str) -> list[dict[str, Any]]`
- `parse_edu_file(path: Path) -> list[dict[str, Any]]`（以 `latin-1` 寬容解碼，相容所有歐洲 Mod 檔）
