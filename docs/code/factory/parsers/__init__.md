# `factory/parsers/__init__.py` 說明文件

- **原始碼路徑**：`factory/parsers/__init__.py`
- **所屬層級**：Layer 1 M2TW 格式解析器子套件宣告
- **外部依賴**：無

## 職責與內容
宣告 `factory.parsers` 子套件，統一彙整 5 個零外部依賴的純 Python M2TW 專屬格式解析模組：
- `edu.py`（兵種設定 `export_descr_unit.txt`）
- `modeldb.py`（3D 模型清單 `battle_models.modeldb`）
- `mesh.py`（3D 幾何二進位 `.mesh`）
- `packfile.py`（官方封裝 `.pack` v3 + LZO1X）
- `quality.py`（貼圖尺寸與雙維度 `Mesh×Skin` 質檢）
