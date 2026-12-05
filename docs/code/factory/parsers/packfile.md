# `factory/parsers/packfile.py` 說明文件

- **原始碼路徑**：`factory/parsers/packfile.py`
- **所屬層級**：Layer 1 純 Python M2TW `.pack` v3 讀取與 LZO1X-1 解壓引擎
- **外部依賴**：無（零 C 擴充、零外部 unpacker，僅用標準庫 `struct`, `dataclasses`, `pathlib`）

## 1. 設計原理
讓 `M2EX-Mod-Factory` 無須執行舊版第三方 `unpacker.exe`、也無須先解壓十幾 GB 暫存檔，就能直接讀取 Steam 原版與四大 *Kingdoms* 資料片的 `packs/*.pack`：
- **20-byte Header 解析**：驗證 `b"PACK"` 魔數與版本 `3`，讀取 `entry_offsets`、`block_sizes`（每塊 64 KB 未壓縮）與 `entry_table`。
- **純 Python LZO1X-1 狀態機（`decompress_lzo1x`）**：完整實作所有 LZO1X literal / short-match / medium-match / long-match 與 EOF (`m_off == 0`) 指令，經 `localized.pack`（48/48 檔）與 `data_0.pack`（20/20 檔）逐位元驗證通過。

## 2. 資料結構與公開函式
- `PackEntry`（不可變 `@dataclass(frozen=True)`）：`rel_path`, `data_offset`, `start_block`, `end_block`, `uncompressed_size`, `compressed_size`, `block_sizes`。
- `decompress_lzo1x(src: bytes, expected_len: int) -> bytes`：解壓單一 64 KB LZO1X 壓縮塊。
- `list_pack_entries(pack_path: Path) -> list[PackEntry]`：僅讀標頭與目錄表（零解壓，速度極快）。
- `read_pack_entry_bytes(fp, entry: PackEntry) -> bytes`：從已開啟之檔案控制代碼串流解壓單一檔案。
- `iter_pack_files(pack_path: Path) -> Iterator[tuple[str, bytes]]`：逐檔串流產出 `(rel_posix_path, raw_bytes)`。
