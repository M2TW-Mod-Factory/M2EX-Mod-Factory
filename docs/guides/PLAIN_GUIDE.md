🌐 **Language**: **English** | [繁體中文](PLAIN_GUIDE.zh-TW.md) | [日本語](PLAIN_GUIDE.ja.md)

# M2EX-Mod-Factory Plain-Language Guide: What Are We Building?

> No heavy engineering jargon — just four questions to explain the whole system, what works today, and how Mods are built and shared.

---

## 1. What are we actually building? (In one sentence)

We are building an **Automated LEGO Factory for *Medieval II: Total War* Mods**:
- **Old way of modding**: Opening dozens of `.txt` files, copy-pasting unit blocks, counting string lengths by hand, hunting for textures/meshes, and crashing on launch over one missing quote.
- **This factory's way**:
  1. Scan your local game & mods into a **deduplicated warehouse** (`asset-vault` + `factory.db`), recording where every part came from.
  2. Mix and match units in a **3D WebGL Paperdoll Studio** (body, weapon, shield emblem UV, mount, animations) and auto-shoot transparent 3D unit cards.
  3. Edit provinces & AOR rules on a **No-Code Campaign Map** (112 vanilla provinces, or Kingdoms DLCs), add incremental events (`.nut`), and export either **composable blocks** or an **asset-free Recipe + Art Pack** so anyone with a legal copy of M2TW can grow the playable Mod on their own PC.

---

## 2. What already works today?

1. **Deduplicated Mod Warehouse & Sanitized Release DB**
   - Scans `.pack`, archives, and folders with SHA-256 deduplication; parses EDU, `modeldb`, `descr_mount`, `descr_skeleton`, EDB, `descr_regions`, `descr_strat`, and `strings.bin`.
   - `scripts/export_release_db.py` exports a clean base DB (`vanilla@m2tw` + 4 Kingdoms DLCs + M2EX) with pre-baked province coordinates and zero copyrighted art.
2. **Web 3D Paperdoll Studio (`composer.html`)**
   - Real-time 3D orbit/zoom, `ug0/1/2` armor switching, weapon kit swapping, dual Infantry + Cavalry viewports, interactive **Shield Emblem UV drag-box preview**, and headless 3D `.tga` unit cards.
3. **No-Code Campaign Editor & Composable Blocks (`campaign.html`)**
   - Clickable 112 vanilla provinces (works both with local `map_regions.tga` and in DB-only mode), 4-dimension editing -> automatic AOR/building/unit derivation, Scoped Delta `.nut` compilation, Block Export/Diff/Merge, and **Demo asset-free `.zip` download**.
4. **Recipe + Art Pack Self-Builder (`orchestrator/recipe_builder.py`)**
   - Supports distributing either a **Self-Building Pack** (`recipe.json` + incremental `art_pack/` + `build_mod.py`) or a **Recipe-Only Pack**.
5. **Standalone Linter & M2EX Verification**
   - `m2tw-linter` catches crashes before launch; native `Alt+3` tactical dismount and all 9 official M2EX modules have been verified live in `M2EX.exe`.

---

## 3. What is still left?

1. **Live `M2EX.exe` Campaign Benchmarks (`E1`–`E8`)**: stress-testing 449-province turn times, Teutonic->Prussia rebirth visuals, and Squirrel save persistence in-game.
2. **Team Approval & Rollback History**: persisting `campaign_block.json` merge history into `runtime.db` for `multi_user` mode.
3. **Historical Mod Curation**: organizing historical Mod packs in your own local vault.
