# `factory/compose_cache.py` 說明文件

- **原始碼路徑**：`factory/compose_cache.py`
- **所屬層級**：Layer 1 核心（UI 合成快取）
- **外部依賴**：無（合成函式由呼叫端提供，Pillow 不在此模組匯入）
- **相依模組**：`canonical`, `config`

## 1. 設計原理
兵種卡、盾徽等 UI 合成很耗時。快取鍵採**聯名雜湊**：`sha256(canonical({base, fg, params}))`，即「底板 Hash ＋ 前景主體 Hash ＋ 合成參數」。輸入未變更就不會再呼叫合成函式，因此不會重複觸發 Pillow。

- 快取位置：`asset-vault/cache/compose/<key前2碼>/<key>.png`（屬可重建衍生物，不進備份）。
- 原子寫入（暫存檔＋`os.replace`），避免半成品。

## 2. 公開 API
- `compose_key(base_sha256, fg_sha256, params=None) -> str`
- `composite_cached(config, base_sha256, fg_sha256, compose_fn, params=None, ext=".png") -> (Path, was_hit)`：僅在未命中時呼叫 `compose_fn() -> bytes`。
