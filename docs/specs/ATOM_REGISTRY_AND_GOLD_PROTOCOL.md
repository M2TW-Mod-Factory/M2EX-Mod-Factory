# Atom Registry & `GOLD` Freeze Protocol

> 建立日期：2026-12-20｜基準 commit：`M2EX-Mod-Factory` `293cc1d`｜測試基準：`118 passed, 1 warning`

本文件定義 **M2EX-Mod-Factory** 的「**拆分原子化 → 分級調用 → 單一原子 `GOLD` 凍結**」標準，避免功能高速推進時改壞已經驗證穩定的底層能力。

---

## 1. 三層單向分級調用（嚴格遵守）

```
L0  packages/       純演算法、二進位格式讀寫、靜態規則檢查（零專案狀態／零 UI 依賴）
        ↑
L1  orchestrator/   流程編排、跨套件調用、Vault / 磁碟 I/O、Recipe JSON 編譯
        ↑
L2  shells/         CLI / Web API / 靜態工作台 UI（只呼叫 L1，不直接重寫 L0 邏輯）
```

**規則**：
- 下層不可反向 import 上層。
- `L2` 發現缺少共用邏輯時，一律下沉至 `L0` 或 `L1`，不在 CLI/UI 或獨立腳本裡複製第二份。

---

## 2. 單一原子狀態分級與 `GOLD` 凍結協議

| 狀態 | 定義 | 修改規則 |
|---|---|---|
| `DRAFT` | 實驗原型或剛接線，尚無完整測試或實測證據 | 可自由重構 |
| `BETA` | 已有單元測試並通過，但**尚未完成 `M2EX.exe` 實機或大規模全庫驗收** | 修改須同步更新測試並通過全套 `pytest tests/unit/` |
| **`GOLD` (Frozen)** | 同時滿足下方 4 條件，**暫時凍結** | **預設只調用、不順手改內部實作**；若必須修改，先於本表改回 `UNFROZEN`、補回歸測試、驗證完再重新升回 `GOLD` |

### 升級為 `GOLD` 的 4 個必備條件
1. **單一契約（Contract）**：輸入／輸出型別與邊界錯誤明確（嚴格模式會拒絕壞資料）。
2. **專屬單元測試（Unit Tests）**：`tests/unit/test_<atom>.py` 覆蓋正常路徑與所有邊界防呆，全綠。
3. **真實資料／實機驗證（Evidence）**：具備可重現的實測數據或 `M2EX.exe` 實測結論。
4. **凍結紀錄（Freeze Record）**：在本表登記 commit SHA、測試檔與驗證範圍。

---

## 3. 核心原子登錄表（2026-12-20 盤點）

### L0 — `packages/`

| 原子名稱 | 檔案 | 單一職責 | 測試檔 | 實測證據 | 狀態 |
|---|---|---|---|---|---|
| `uv_island_packer` | `packages/m2tw-atlas/m2tw_atlas/uv_island_packer.py` | 連通 UV island 切圖、`O(verts)` bbox、雙層 Diff/Norm 打包、DirectX UV 重算、`dissect_attachment_patch`、`composite_attachment_atlas` | `tests/unit/test_uv_island_packer.py`（7 passed） | `dlv_ext@6.2` + `FoC@2.0.13` 1,651/1,695 武器（97.4%，10s，平均省 **94.2%**） | **`GOLD`**（`57773e2`） |
| `mesh_pairing` | `packages/m2tw-linter/m2tw_linter/mesh_pairing.py` | 配套規則檢查（劍↔劍鞘、騎兵↔馬具）與原子貼圖組檢查 `check_texture_bundle` | `tests/unit/test_mesh_pairing.py`（7 passed） | 純規則防呆，單元測試全綠 | **`GOLD`**（`1eeefce`） |
| `mesh_core_merge` | `packages/m2tw-mesh/m2tw_mesh/mesh.py` | `.mesh` 解析、骨架家族分類、`find_true_vcount_in_mesh`、`merge_mesh_bytes`（含 `strip_groups_a`、`attach_names` 與 SoA UV override） | `tests/unit/test_mesh_modeldb_and_atlas.py` | 已下沉 `find_true_vcount_in_mesh` 進 L0；待 `b23` `M2EX.exe` 實測 | `BETA` |
| `unit_card` | `packages/m2tw-atlas/m2tw_atlas/unit_card.py` | 補齊缺漏的 `#{dict}.tga`（48×64）與 `{dict}_info.tga`（160×210） | `tests/unit/test_mesh_modeldb_and_atlas.py`（5 passed） | `b24` auto-fill（`filled_cards=4, filled_info=4`） | `BETA` |
| `unit_text` | `packages/m2tw-core/m2tw_core/unit_text.py` | 補齊缺漏的 `{dict}` / `_descr` / `_descr_short`（UTF-16LE BOM + CRLF） | `tests/unit/test_mesh_modeldb_and_atlas.py`（5 passed） | `b24` auto-fill（`filled_keys=6, lint_utf16le_crlf=0`） | `BETA` |
| `unit_assets` | `packages/m2tw-linter/m2tw_linter/unit_assets.py` | 純唯讀阻擋 Gate（同步掃描 `export_descr_unit.txt` 與 `data/custom_units/*.txt`） | `tests/unit/test_mesh_modeldb_and_atlas.py`（5 passed） | `b24` 攔截 10 缺漏 → 補齊後 `0`；`b26` `0` 缺漏 | **`GOLD`** |
| `reskin` | `packages/m2tw-atlas/m2tw_atlas/reskin.py` | `.texture` ↔ `.png`、`ug0/1/2`、TGA unit card | `tests/unit/test_mesh_modeldb_and_atlas.py` | 多輪打包驗證 | `BETA` |
| `rocss_toolkit` | `packages/m2tw-linter/m2tw_linter/rocss_toolkit/` | 73 活躍依賴 + 54 獨立未接入工具（詳見 `INDEX.md`） | 透過 `rocss_api` 間接覆蓋 | AST 閉包已盤點 | `LEGACY-INDEXED`（保留不刪） |

### L1 — `orchestrator/`

| 原子名稱 | 檔案 | 單一職責 | 測試檔 | 實測證據 | 狀態 |
|---|---|---|---|---|---|
| `project_atlas` | `orchestrator/project_atlas.py` | 專案級 `AttachmentSets`（1～2 張共用大圖）去重打包 + Pillow 原生 `DXT1/DXT5/RGBA8` DDS 編碼 + JSON Recipe 編譯 | `tests/unit/test_project_atlas.py`（3 passed） | CLI `pack-attachments` 已接線；待 `b23` `M2EX.exe` 實測混合尺寸/武器貼圖 | `BETA` |
| `exporter.vault_io` | `orchestrator/exporter/vault_io.py`（95 行） | Vault CAS 讀取與路徑解析 | `tests/unit/test_export_gates.py` | Facade re-export 驗證通過 | `BETA` |
| `exporter.serializers` | `orchestrator/exporter/serializers.py`（340 行） | EDU / modeldb / descr_* 純文字與二進位序列化 | `tests/unit/test_export_gates.py` | Facade re-export 驗證通過 | `BETA` |
| `exporter.copyright` | `orchestrator/exporter/copyright.py`（139 行） | 來源分級與 `Copyright Manifest` | `tests/unit/test_export_gates.py` | Facade re-export 驗證通過 | `BETA` |
| `exporter.gates` | `orchestrator/exporter/gates.py`（280 行） | Squirrel 語法／相位、EDU/modeldb 引用、tag-switch 靜態閘門 | `tests/unit/test_export_gates.py`（8 passed） | 已通過 `sq_check` 與全套單測 | `BETA` |
| `mod_exporter` | `orchestrator/mod_exporter.py`（1,989 行，自 2,775 行瘦身） | Facade re-export + `compile_mod_from_spec_json` 主調度 | `tests/unit/test_export_gates.py`（8 passed）等 | `b19–b23` 皆經靜態閘門驗證 | `BETA` |
| `squirrel_campaigns` | `orchestrator/squirrel_campaigns.py`（1,361 行） | 科技樹、Re-arm 轉型與 `openTreeForUnit` 圖形化彈窗 | `tests/unit/test_tech_and_rearm.py` | `b20` 實機通過；`b21` 圖形樹狀彈窗待實測 | `BETA` |

### L2 — `shells/`

| 入口 | 檔案 | 職責 | 狀態 |
|---|---|---|---|
| `factory pack-attachments` | `shells/cli/main.py` | 從 JSON 配方一鍵產出 `.texture` 大圖與 manifest | `BETA`（`38afd4c`） |
| `tree_blueprint.html` | `shells/web/static/tree_blueprint.html` | 專案/勢力快照藍圖 + 單一 item 細設 + Vault 3D Mesh 搜尋綁定 | `BETA`（`node --check` 通過，待瀏覽器實測） |

---

## 4. 下一步拆解優先序

1. **先把 `mesh.py` 的 `find_true_vcount_in_mesh()` 下沉進 L0**，讓已合併過的高模 `.mesh` 也能原生支援 `merge_mesh_bytes`。
2. **拆分 `orchestrator/mod_exporter.py`** 為 `orchestrator/exporter/{serializers,gates,copyright,vault_io}.py`（原檔保留 Facade re-export），每個子模組各自補齊獨立單測後即可個別升 `GOLD` 凍結。
3. **等 `b23` 通過 `M2EX.exe` 實機驗證後**，將 `mesh_core_merge` 與 `project_atlas` 升為 **`GOLD`**，並將 `head_swap` + `pack-attachments` 正式接進主匯出管線。
