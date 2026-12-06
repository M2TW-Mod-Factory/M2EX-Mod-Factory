/* Lightweight client-side i18n switcher (zh-TW / en / ja) for M2EX-Mod-Factory Web & Showcase UI */
(function () {
  const STORAGE_KEY = "m2ex_ui_lang";
  const SUPPORTED = ["zh-TW", "en", "ja"];

  // Canonical zh-TW -> { en, ja } dictionary for UI chrome, tabs, buttons, and studio controls
  const DICT = {
    "總覽與專案精靈": { en: "Dashboard & Project Wizard", ja: "ダッシュボード＆プロジェクト" },
    "🏠 總覽與專案精靈": { en: "🏠 Dashboard & Wizard", ja: "🏠 ダッシュボード" },
    "🛡 兵種工坊 (Unit Studio)": { en: "🛡 Unit Studio", ja: "🛡 ユニット工房" },
    "📑 圖層與語系 (Layers)": { en: "📑 Layers & Locale", ja: "📑 レイヤー＆言語" },
    "🧩 紙娃娃 3D 合成與換皮": { en: "🧩 3D Paperdoll Composer", ja: "🧩 3D ペーパードール合成" },
    "🏛 建築工坊 (Buildings)": { en: "🏛 Building Studio", ja: "🏛 建築工房" },
    "🗺 戰役地圖 (Campaign)": { en: "🗺 Campaign Map", ja: "🗺 キャンペーンマップ" },
    "🔊 語音工坊 (Voice TTS)": { en: "🔊 Voice & TTS Studio", ja: "🔊 音声＆TTS工房" },
    "📦 Inbox 消化與轉 M2EX": { en: "📦 Inbox & M2EX Convert", ja: "📦 Inbox 取り込み＆変換" },
    "⚙ 路徑、字型與雲端備份": { en: "⚙ Paths, Fonts & Backup", ja: "⚙ パス・フォント・バックアップ" },
    "目前編輯專案 (Active Project)": { en: "Active Project", ja: "現在のプロジェクト" },
    "尚未選擇專案": { en: "No project selected", ja: "プロジェクト未選択" },
    "🔄 重新整理": { en: "🔄 Refresh", ja: "🔄 更新" },
    "🔨 建置並防呆校驗": { en: "🔨 Build & Lint Check", ja: "🔨 ビルド＆検証" },
    "🚀 啟動 M2EX": { en: "🚀 Launch M2EX", ja: "🚀 M2EX 起動" },
    "Unlit (純 Diffuse 無光影)": { en: "Unlit (Flat Diffuse)", ja: "Unlit（陰影なし）" },
    "原版遊戲畫面 (Vanilla)": { en: "Vanilla (2006 Engine)", ja: "バニラ画面 (2006)" },
    "棚拍強化 Normal (Enhanced)": { en: "Enhanced Studio (Linear ACES)", ja: "スタジオ強化 (Linear ACES)" },
    "顯示坐騎": { en: "Show Mount", ja: "騎乗を表示" },
    "保留自帶武器": { en: "Keep Base Weapons", ja: "元の武器を保持" },
    "步兵骨架連動武器庫（單品去重）": { en: "Infantry Weapon Parts (Deduplicated)", ja: "歩兵武器パーツ（重複排除済）" },
    "騎兵骨架連動武器庫（單品去重）": { en: "Cavalry Weapon Parts (Deduplicated)", ja: "騎兵武器パーツ（重複排除済）" },
    "全部插槽": { en: "All Slots", ja: "全スロット" },
    "⚔ 主武器 Primary": { en: "⚔ Primary Weapon", ja: "⚔ 主武器 Primary" },
    "🗡 副武器 Secondary": { en: "🗡 Secondary Weapon", ja: "🗡 副武器 Secondary" },
    "🛡 盾牌 Shield": { en: "🛡 Shield", ja: "🛡 盾 Shield" },
    "🎒 裝備/箭袋": { en: "🎒 Equipment / Quiver", ja: "🎒 装備・矢筒" },
    "▶ 預覽步兵動作": { en: "▶ Play Infantry Anim", ja: "▶ 歩兵モーション再生" },
    "▶ 預覽騎兵動作": { en: "▶ Play Cavalry Anim", ja: "▶ 騎兵モーション再生" },
    "🔄 清空步兵武器": { en: "🔄 Clear Infantry Weapons", ja: "🔄 歩兵武器をクリア" },
    "🔄 清空騎兵武器": { en: "🔄 Clear Cavalry Weapons", ja: "🔄 騎兵武器をクリア" },
    "🎨 同步 3D 預覽": { en: "🎨 Sync 3D Preview", ja: "🎨 3Dプレビュー同期" },
    "🚶 卸下坐騎": { en: "🚶 Dismount", ja: "🚶 下馬" },
    "◀ 上一頁": { en: "◀ Prev", ja: "◀ 前へ" },
    "下一頁 ▶": { en: "Next ▶", ja: "次へ ▶" },
    "🏛 建築工坊 & City Checker / NavMesh 預覽": { en: "🏛 Building Studio · City Checker & NavMesh", ja: "🏛 建築工房・配置＆NavMesh検証" },
    "🗺 戰役地圖編輯器 (Campaign Map Studio)": { en: "🗺 Campaign Map Studio", ja: "🗺 キャンペーンマップ編集" },
    "🔊 語音工坊 (Voice & TTS Studio)": { en: "🔊 Offline AI Voice & TTS Studio", ja: "🔊 オフラインAI音声・TTS工房" },
    "↗ 新分頁開啟": { en: "↗ Open in New Tab", ja: "↗ 新しいタブで開く" },
    "🧩 紙娃娃 3D 合成與換皮工坊（已整合至主 GUI）": { en: "🧩 3D Paperdoll & Reskin Studio", ja: "🧩 3D ペーパードール合成＆リスキン" },
    "載入兵種": { en: "Load Unit", ja: "兵種を読込" },
    "💾 輸出 ug0/ug1/ug2 .texture 到專案": { en: "💾 Export ug0/ug1/ug2 .texture to Project", ja: "💾 ug0/ug1/ug2 テクスチャを書き出す" },
    "👁 Demo 模式僅供 Showcase 展示，要實際測試請 git clone 到本機進行": {
      en: "👁 Demo mode is Showcase-only; please git clone locally to build or test mods",
      ja: "👁 デモモードは Showcase 専用です。ビルドやテストはローカルへ git clone して実行してください",
    },
    "📖 使用手冊": { en: "📖 Manual", ja: "📖 マニュアル" },
    "⚖ 版權立場": { en: "⚖ Copyright", ja: "⚖ 著作権方針" },
    "✕ 關閉": { en: "✕ Close", ja: "✕ 閉じる" },
    "🏴󠁧󠁢󠁥󠁮󠁧󠁿 英國大亂鬥展示預設 & 任意混搭超輕量 Mod 下載": {
      en: "🏴󠁧󠁢󠁥󠁮󠁧󠁿 England Chaos Showcase & Custom Ultra-Light Mod Pack",
      ja: "🏴󠁧󠁢󠁥󠁮󠁧󠁿 イングランド大乱闘デモ＆超軽量カスタムMod作成",
    },
    "🎲 載入英國亂鬥預設": { en: "🎲 Load England Chaos Preset", ja: "🎲 イングランド乱闘プリセット" },
    "🔀 隨機混搭跨 DLC 兵種": { en: "🔀 Random Cross-DLC Mix", ja: "🔀 クロスDLCランダム編成" },
    "⚡ 下載超輕量 Mod 包 (.zip + install_mod.bat)": {
      en: "⚡ Download Ultra-Light Mod (.zip + install_mod.bat)",
      ja: "⚡ 超軽量ModパックをDL (.zip + install_mod.bat)",
    },
    "Mod 名稱": { en: "Mod Name", ja: "Mod名" },
    "掛載派系": { en: "Target Faction", ja: "所属勢力" },
    "從全庫加入任意兵種": { en: "Add Any Unit from Catalog", ja: "カタログから兵種を追加" },
    "＋ 加入混搭清單": { en: "+ Add to Mix", ja: "＋ リストに追加" },
    "0. 總覽與底座": { en: "0. Overview & Base", ja: "0. 概要＆ベース" },
    "1. 戰略層（骨架）": { en: "1. Campaign Layer", ja: "1. 戦略マップ層" },
    "2. 戰術層（血肉）": { en: "2. Tactical Layer", ja: "2. 戦術ユニット層" },
    "3. 表現層（包裝）": { en: "3. Presentation Layer", ja: "3. 表現・UI層" },
    "4. 打包與匯出（Export）": { en: "4. Build & Export", ja: "4. 出力＆エクスポート" },
    "📦 Mod 下載與美術包匯出": { en: "📦 Mod Download & Art Export", ja: "📦 Mod DL＆アセット出力" },
    "🪣 貼圖油漆桶換色": { en: "🪣 Texture Paint Bucket", ja: "🪣 テクスチャ塗り替え" },
    "🎨 UI 美術與 Loading Screen": { en: "🎨 UI Art & Loading Screens", ja: "🎨 UIアート＆ロード画面" },
    "📦 次要資產域 (城市/攻城/地形)": { en: "📦 Secondary Asset Domains", ja: "📦 都市・攻城兵器・地形" },
    "📦 最終 Mod 下載與美術包匯出已獨立成專屬頁面": {
      en: "📦 Mod Download & Art Pack Export now has a dedicated tab",
      ja: "📦 Modダウンロード＆アセット出力は専用タブに移動しました",
    },
    "📦 前往匯出頁面 →": { en: "📦 Go to Export Page →", ja: "📦 エクスポートページへ →" },
    "📦 最終 Mod 建置、防呆校驗與美術包匯出": {
      en: "📦 Final Mod Build, Validation & Art Pack Export",
      ja: "📦 最終Modビルド・検証＆アセット出力",
    },
    "🔨 建置並防呆校驗（輸出 Mod 目錄）": { en: "🔨 Build & Validate (Output Mod Dir)", ja: "🔨 ビルド＆検証（Mod出力）" },
    "🚀 啟動 M2EX 實機測試": { en: "🚀 Launch M2EX Test", ja: "🚀 M2EX 実機テスト" },
    "🎨 匯出 UI 美術 / Loading Screen": { en: "🎨 Export UI Art / Loading Screen", ja: "🎨 UIアート出力" },
    "🏛 匯出次要美術資產域": { en: "🏛 Export Secondary Asset Domains", ja: "🏛 補助アセット出力" },
    "🪣 匯出換色貼圖": { en: "🪣 Export Recolored Textures", ja: "🪣 リスキンテクスチャ出力" },
    "⚔ 全部": { en: "⚔ All", ja: "⚔ 全て" },
    "⚔ 主武器": { en: "⚔ Primary", ja: "⚔ 主武器" },
    "🗡 副武器": { en: "🗡 Secondary", ja: "🗡 副武器" },
    "🚫 隱藏": { en: "🚫 Hide", ja: "🚫 非表示" },
    "🐎 坐騎：顯示": { en: "🐎 Mount: Shown", ja: "🐎 騎乗：表示" },
    "🐎 坐騎：隱藏": { en: "🐎 Mount: Hidden", ja: "🐎 騎乗：非表示" },
    "1. 本體 Mesh＋共同外皮": { en: "1. Body Mesh + Shared Skin", ja: "1. 本体Mesh＋共通スキン" },
    "2. 步兵狀態＋武器": { en: "2. Infantry Stance + Weapons", ja: "2. 歩兵姿勢＋武器" },
    "3. 騎兵狀態＋坐騎": { en: "3. Cavalry Stance + Mount", ja: "3. 騎兵姿勢＋騎乗" },
    "⚔ 主動作": { en: "⚔ Primary", ja: "⚔ 主動作" },
    "🗡 副動作": { en: "🗡 Secondary", ja: "🗡 副動作" },
    "純貼圖 (Unlit)": { en: "Unlit (Diffuse)", ja: "Unlit（陰影なし）" },
    "原版材質 (Vanilla)": { en: "Vanilla (2006)", ja: "バニラ (2006)" },
    "法線強化 (Enhanced)": { en: "Enhanced (ACES)", ja: "強化 (ACES)" },
    "📸 3D 拍兵牌 (48×64 & 160×210 TGA)": {
      en: "📸 Capture Unit Cards (48×64 & 160×210 TGA)",
      ja: "📸 ユニットカード撮影 (48×64 & 160×210 TGA)",
    },
    "✕ 收合配裝面板（放大 3D）": { en: "✕ Collapse Drawer (Expand 3D)", ja: "✕ パネルを閉じる（3D拡大）" },
    "☰ 開啟配裝面板": { en: "☰ Open Drawer", ja: "☰ パネルを開く" },
    "🧱 展開挑選素體 Mesh ▾": { en: "🧱 Pick Body Mesh ▾", ja: "🧱 本体Meshを選ぶ ▾" },
    "⚔ 展開挑選步兵武器 ▾": { en: "⚔ Pick Infantry Weapons ▾", ja: "⚔ 歩兵武器を選ぶ ▾" },
    "🐎 展開挑選坐騎 ▾": { en: "🐎 Pick Mount ▾", ja: "🐎 騎乗を選ぶ ▾" },
    "🔱 展開挑選騎兵武器 ▾": { en: "🔱 Pick Cavalry Weapons ▾", ja: "🔱 騎兵武器を選ぶ ▾" },
    "🔄 清空武器": { en: "🔄 Clear Weapons", ja: "🔄 武器をクリア" },
    "🪣 改色/貼國徽": { en: "🪣 Recolor / Emblem", ja: "🪣 塗り替え・紋章" },
    "🪣 油漆桶模式": { en: "🪣 Paint Bucket Mode", ja: "🪣 バケツモード" },
    "🛡 國徽定位模式": { en: "🛡 Emblem Placement Mode", ja: "🛡 紋章配置モード" },
    "載入": { en: "Load", ja: "読込" },
    "↩ 上一步": { en: "↩ Undo", ja: "↩ 元に戻す" },
    "📋 複製 SHA-256": { en: "📋 Copy SHA-256", ja: "📋 SHA-256コピー" },
    "🔗 回填給勢力": { en: "🔗 Send Back to Faction", ja: "🔗 勢力へ反映" },
    "🛡 套用國徽到此貼圖": { en: "🛡 Stamp Emblem", ja: "🛡 紋章を適用" },
  };

  function detectBrowserLang() {
    try {
      const langs = Array.isArray(navigator.languages) && navigator.languages.length
        ? navigator.languages
        : [navigator.language || navigator.userLanguage || ""];
      for (const raw of langs) {
        const tag = String(raw || "").trim().toLowerCase();
        if (!tag) continue;
        if (tag.startsWith("ja")) return "ja";
        if (tag.startsWith("zh")) return "zh-TW";
        if (tag.startsWith("en")) return "en";
      }
      return "en";
    } catch {}
    return "zh-TW";
  }

  function getSavedLang() {
    try {
      const qs = new URLSearchParams(window.location.search).get("lang");
      if (qs && SUPPORTED.includes(qs)) {
        localStorage.setItem(STORAGE_KEY, qs);
        return qs;
      }
      const saved = localStorage.getItem(STORAGE_KEY);
      if (saved && SUPPORTED.includes(saved)) return saved;
    } catch {}
    return detectBrowserLang();
  }

  function ensureSwitcherStyles() {
    if (document.getElementById("m2ex-i18n-style")) return;
    const st = document.createElement("style");
    st.id = "m2ex-i18n-style";
    st.textContent = `
      .m2ex-lang-pill {
        display: inline-flex;
        align-items: center;
        gap: 2px;
        padding: 3px;
        border-radius: 999px;
        background: rgba(15, 20, 28, 0.92);
        border: 1.5px solid rgba(212, 164, 74, 0.65);
        box-shadow: 0 2px 10px rgba(0, 0, 0, 0.35);
        flex-shrink: 0;
      }
      .m2ex-lang-pill.m2ex-lang-floating {
        position: fixed;
        top: 10px;
        right: 14px;
        z-index: 9999;
        backdrop-filter: blur(8px);
      }
      .m2ex-lang-btn {
        appearance: none;
        border: 0;
        background: transparent;
        color: #c9d1d9;
        font-size: 12px;
        font-weight: 600;
        line-height: 1;
        padding: 6px 10px;
        border-radius: 999px;
        cursor: pointer;
        transition: background 0.15s ease, color 0.15s ease, transform 0.1s ease;
        white-space: nowrap;
      }
      .m2ex-lang-btn:hover {
        color: #ffffff;
        background: rgba(255, 255, 255, 0.08);
      }
      .m2ex-lang-btn.active {
        background: linear-gradient(135deg, #e5b85c, #c8922d);
        color: #11161d;
        font-weight: 700;
        box-shadow: 0 1px 6px rgba(212, 164, 74, 0.45);
      }
    `;
    (document.head || document.documentElement).appendChild(st);
  }

  function mountLangSwitcher() {
    ensureSwitcherStyles();
    if (document.getElementById("m2exLangPill")) return;

    const pill = document.createElement("div");
    pill.id = "m2exLangPill";
    pill.className = "m2ex-lang-pill";
    pill.setAttribute("role", "group");
    pill.setAttribute("aria-label", "UI Language");

    const labels = [
      { code: "zh-TW", text: "🌐 繁中", title: "繁體中文" },
      { code: "en", text: "EN", title: "English" },
      { code: "ja", text: "日本語", title: "日本語" },
    ];
    for (const item of labels) {
      const btn = document.createElement("button");
      btn.type = "button";
      btn.className = "m2ex-lang-btn";
      btn.dataset.m2exLang = item.code;
      btn.title = item.title;
      btn.textContent = item.text;
      btn.addEventListener("click", () => setUiLang(item.code, true));
      pill.appendChild(btn);
    }

    const sel = document.getElementById("uiLangSel");
    if (sel && sel.parentElement) {
      sel.style.display = "none";
      sel.parentElement.insertBefore(pill, sel);
    } else if (window.self === window.top && document.body) {
      pill.classList.add("m2ex-lang-floating");
      document.body.appendChild(pill);
    }
  }

  function translateText(orig, lang) {
    const trimmed = (orig || "").trim();
    if (!trimmed) return orig;
    if (lang === "zh-TW") return orig;
    const entry = DICT[trimmed];
    if (!entry || !entry[lang]) return orig;
    return orig.replace(trimmed, entry[lang]);
  }

  let _applying = false;
  let _currentLang = "zh-TW";

  function applyI18nToDom(lang) {
    const targetLang = SUPPORTED.includes(lang) ? lang : "zh-TW";
    _currentLang = targetLang;
    _applying = true;
    try {
      document.documentElement.lang = targetLang;
      mountLangSwitcher();
      const sel = document.getElementById("uiLangSel");
      if (sel && sel.value !== targetLang) sel.value = targetLang;
      document.querySelectorAll(".m2ex-lang-btn").forEach((btn) => {
        btn.classList.toggle("active", btn.dataset.m2exLang === targetLang);
      });

      const walker = document.createTreeWalker(document.body || document.documentElement, NodeFilter.SHOW_TEXT);
      let node;
      while ((node = walker.nextNode())) {
        const p = node.parentElement;
        if (!p || p.tagName === "SCRIPT" || p.tagName === "STYLE" || p.closest("#m2exLangPill")) continue;
        if (node._i18nOrig === undefined) node._i18nOrig = node.nodeValue;
        const nextVal = translateText(node._i18nOrig, targetLang);
        if (node.nodeValue !== nextVal) node.nodeValue = nextVal;
      }

      document.querySelectorAll("[placeholder]").forEach((el) => {
        if (el.dataset.i18nPh === undefined) el.dataset.i18nPh = el.getAttribute("placeholder") || "";
        el.setAttribute("placeholder", translateText(el.dataset.i18nPh, targetLang));
      });
    } finally {
      _applying = false;
    }
  }

  function setUiLang(lang, broadcast = true) {
    const next = SUPPORTED.includes(lang) ? lang : "zh-TW";
    try {
      localStorage.setItem(STORAGE_KEY, next);
    } catch {}
    applyI18nToDom(next);
    if (broadcast) {
      document.querySelectorAll("iframe").forEach((fr) => {
        try {
          fr.contentWindow?.postMessage({ type: "m2ex_lang", lang: next }, "*");
        } catch {}
      });
    }
  }

  window.M2EX_I18N = { SUPPORTED, DICT, detectBrowserLang, getSavedLang, setUiLang, applyI18nToDom };
  window.setUiLang = setUiLang;

  window.addEventListener("message", (ev) => {
    if (ev.data && ev.data.type === "m2ex_lang" && SUPPORTED.includes(ev.data.lang)) {
      setUiLang(ev.data.lang, false);
    }
  });

  let _rafScheduled = false;
  function startObserver() {
    if (typeof MutationObserver === "undefined" || !document.body) return;
    const obs = new MutationObserver(() => {
      if (_applying || _currentLang === "zh-TW" || _rafScheduled) return;
      _rafScheduled = true;
      requestAnimationFrame(() => {
        _rafScheduled = false;
        applyI18nToDom(_currentLang);
      });
    });
    obs.observe(document.body, { childList: true, subtree: true });
  }

  function initI18n() {
    applyI18nToDom(getSavedLang());
    startObserver();
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", initI18n);
  } else {
    initI18n();
  }
})();
