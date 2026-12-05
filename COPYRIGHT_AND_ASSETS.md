🌐 **Language**: **English** | [繁體中文](COPYRIGHT_AND_ASSETS.zh-TW.md) | [日本語](COPYRIGHT_AND_ASSETS.ja.md)

# Copyright, Acknowledgments & Asset Policy

> **Clear Boundary Between Code, Structural DB Index, M2EX Extensions, and Binary Game Assets**

1. **Original Tooling Only (Apache License 2.0)**  
   All source code, JSON/CUE schemas, parsers, compilers, linters, WebGL 3D viewer, and documentation in this repository are original works licensed under the [Apache License 2.0](LICENSE).

2. **Publishable Base DB Index & M2EX Metadata**  
   Official releases may bundle a **sanitized base metadata database (`factory.db`)** containing structural reference records (faction keys, unit stats, pre-baked province selection coordinates `x/y/bbox`, and SHA-256 index hashes) strictly limited to:
   - **`vanilla@m2tw` & Official *Kingdoms* DLCs** (*Americas*, *British Isles*, *Crusades*, *Teutonic*) — *Creative Assembly / SEGA*
   - **M2EX Engine Extension (`m2ex@1.5.3.0`) & `.nut` Scripting Modules** — *The M2EX Engine Team & Contributors*  
   This metadata index **does not** contain raw game artwork, textures, 3D meshes, audio, or `.pack` archives.

3. **No Raw Game Files or Third-Party Mod Assets Distributed**  
   This repository and its releases **do not contain, bundle, or redistribute** any copyrighted binary assets (`.dds`, `.tga`, `.cas`, `.mesh`, `.anim`, `.pack`, `.bik`, `.mp3`, etc.) belonging to:
   - **Creative Assembly / SEGA** (*Medieval II: Total War* and *Kingdoms* DLC),
   - **The M2EX Engine Team** (except explicitly licensed/redistributable SDK headers or docs where credited), or
   - **Any community Mod authors** (e.g., *ROCSS*, *Stainless Steel*, *Tsardoms*, *1648*, *Divide and Conquer*, *DLV*, etc.).

4. **Local User Responsibility & Technical Isolation**  
   - Users must legally own *Medieval II: Total War* (and *Kingdoms*) and obtain third-party Mods from their respective official channels.
   - Binary assets live strictly in the user's local CAS vault (`asset-vault/`), never in this repository.
   - `scripts/export_release_db.py` strips third-party mods, personal projects, and local filesystem paths before producing a release `factory.db`.
   - `orchestrator/release_packager.py` enforces `scope` and `source_tier` filtering so third-party assets are excluded from generated release packs.
   - When deployed publicly as an online Showcase (`M2EX_APP_MODE=demo` / `M2EX_SHOWCASE_READONLY=1` + `:ro` vault mount), all write/build/export endpoints return `HTTP 403`.

5. **Acknowledgments & Takedown**  
   We gratefully acknowledge **Creative Assembly / SEGA** for *Medieval II: Total War*, **the M2EX Engine Team** for modernizing the engine and Squirrel scripting runtime, and the M2TW modding community. If any attribution or reference raises a concern, please open an issue and it will be addressed promptly.
