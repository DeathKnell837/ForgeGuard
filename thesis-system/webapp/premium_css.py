PREMIUM_CSS = """<style>
@import url('https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@500;600;700&family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');
/* ForgeGuard Design System -- Plain-Language Consumer Fintech Craft */

:root {
    --fg-bg: #F4F6FB;
    --fg-surface: #FFFFFF;
    --fg-surface-soft: #F7F9FC;
    --fg-surface-subtle: #EDF1F7;
    --fg-hairline: rgba(15, 23, 42, 0.08);
    --fg-border: #E2E8F0;
    --fg-border-strong: #CBD5E1;

    --fg-navy: #0B162C;
    --fg-navy-2: #132A52;

    --fg-ink: #0F172A;
    --fg-ink-2: #334155;
    --fg-muted: #526071;
    --fg-subtle: #64748B;

    --fg-accent: #1D4ED8;
    --fg-accent-hover: #1E40AF;
    --fg-accent-soft: #EFF5FF;
    --fg-accent-border: #C7DCFF;

    --fg-authentic: #047857;
    --fg-authentic-bg: #ECFDF5;
    --fg-authentic-border: #A7F3D0;

    --fg-forged: #BE123C;
    --fg-forged-bg: #FFF1F2;
    --fg-forged-border: #FECDD3;

    --fg-warning: #B45309;
    --fg-warning-bg: #FFFBEB;
    --fg-warning-border: #FDE68A;

    --fg-info: #0E7490;
    --fg-info-bg: #ECFEFF;
    --fg-info-border: #A5F3FC;

    --fg-indigo: #4338CA;
    --fg-indigo-bg: #EEF2FF;
    --fg-indigo-border: #C7D2FE;

    --fg-sans: "Plus Jakarta Sans", -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
    --fg-mono: "JetBrains Mono", ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;

    --fg-shadow-xs: 0 1px 2px rgba(15, 23, 42, 0.04);
    --fg-shadow-sm: 0 1px 3px rgba(15, 23, 42, 0.04), 0 6px 18px rgba(15, 23, 42, 0.04);
    --fg-shadow-md: 0 2px 6px rgba(15, 23, 42, 0.04), 0 14px 36px rgba(15, 23, 42, 0.06);
    --fg-shadow-lg: 0 22px 48px rgba(11, 22, 44, 0.14);

    --fg-r-xs: 8px;
    --fg-r-sm: 10px;
    --fg-r-md: 14px;
    --fg-r-lg: 18px;
    --fg-r-xl: 22px;
    --fg-r-pill: 999px;

    --fg-ease: cubic-bezier(0.22, 1, 0.36, 1);
}

/* Base & Overflow Safety */
*, *::before, *::after {
    box-sizing: border-box;
}

html, body, [class*="css"] {
    font-family: var(--fg-sans);
    color: var(--fg-ink);
    -webkit-font-smoothing: antialiased;
    -moz-osx-font-smoothing: grayscale;
    text-rendering: optimizeLegibility;
}

html, body, .stApp, [data-testid="stAppViewContainer"] {
    background-color: var(--fg-bg) !important;
    color: var(--fg-ink) !important;
    overflow-x: clip !important;
    max-width: 100vw !important;
}

[data-testid="stMain"] {
    background-color: var(--fg-bg) !important;
    color: var(--fg-ink) !important;
    width: 100% !important;
    max-width: 100vw !important;
    overflow-x: clip !important;
    overflow-y: auto !important;
}

.stApp {
    background-color: var(--fg-bg) !important;
    background-image:
        radial-gradient(ellipse 68% 36% at 10% 0%, rgba(29, 78, 216, 0.055), transparent 68%),
        radial-gradient(ellipse 56% 36% at 92% 100%, rgba(4, 120, 87, 0.04), transparent 70%) !important;
}

/* Hide Streamlit Default Chrome */
header[data-testid="stHeader"] {
    height: 0 !important;
    min-height: 0 !important;
    padding: 0 !important;
    background: transparent !important;
    pointer-events: none !important;
}
header[data-testid="stHeader"] > * { pointer-events: auto !important; }

.stAppDeployButton,
div[data-testid="stAppDeployButton"],
[data-testid="stToolbarActions"],
[data-testid="stMainMenu"],
[data-testid="stDecoration"],
#MainMenu,
footer,
section[data-testid="stSidebar"],
[data-testid="stSidebarCollapsedControl"],
button[data-testid="stExpandSidebarButton"],
button[data-testid="stSidebarCollapsedControl"],
[data-testid="collapsedControl"] {
    display: none !important;
    visibility: hidden !important;
}

/* Execution Status Widget */
div[data-testid="stStatusWidget"] {
    display: inline-flex !important;
    visibility: visible !important;
    position: fixed !important;
    top: 12px !important;
    right: 16px !important;
    z-index: 999999 !important;
    background: rgba(255, 255, 255, 0.96) !important;
    border: 1px solid var(--fg-hairline) !important;
    border-radius: var(--fg-r-pill) !important;
    padding: 5px 14px !important;
    box-shadow: var(--fg-shadow-sm) !important;
    backdrop-filter: blur(10px) !important;
}
div[data-testid="stStatusWidget"] svg {
    fill: var(--fg-accent) !important;
    color: var(--fg-accent) !important;
}
div[data-testid="stStatusWidget"] * {
    color: var(--fg-ink-2) !important;
    font-family: var(--fg-mono) !important;
    font-size: 11px !important;
}

/* Main Content Container */
.block-container,
[data-testid="stMainBlockContainer"] {
    max-width: 1140px !important;
    padding: 1.25rem 1.75rem 2.5rem !important;
    margin: 0 auto !important;
    overflow: visible !important;
}
.block-container img,
.block-container canvas,
.block-container svg {
    max-width: 100%;
}
div[data-testid="stElementContainer"],
div[data-testid="stMarkdownContainer"],
div[data-testid="stColumn"] {
    min-width: 0 !important;
    max-width: 100% !important;
}
div[data-testid="stMarkdownContainer"] p {
    color: var(--fg-ink-2);
}
button [data-testid="stMarkdownContainer"] p,
button [data-testid="stMarkdownContainer"] span,
button p,
button span {
    color: inherit !important;
}

/* Top Compact Brand Header */
.fg-topbar {
    position: relative;
    overflow: hidden;
    background:
        radial-gradient(ellipse 52% 140% at 6% 50%, rgba(56, 189, 248, 0.14), transparent 65%),
        linear-gradient(135deg, #0B162C 0%, #11264A 60%, #17366B 100%);
    border: 1px solid rgba(148, 163, 184, 0.22);
    border-radius: var(--fg-r-xl);
    padding: 14px 22px;
    margin-bottom: 14px;
    box-shadow: 0 8px 24px rgba(11, 22, 44, 0.12);
}
.fg-topbar-row {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 16px;
    flex-wrap: wrap;
}
.fg-brand-wrap {
    display: flex;
    align-items: center;
    gap: 14px;
    min-width: 0;
    flex: 1 1 320px;
}
.fg-brand-mark {
    width: 50px;
    height: 50px;
    border-radius: 13px;
    background: #0C172B;
    border: 1px solid rgba(96, 165, 250, 0.45);
    display: inline-flex;
    align-items: center;
    justify-content: center;
    flex: 0 0 50px;
    padding: 0;
    overflow: hidden;
    box-shadow: 0 6px 18px rgba(2, 6, 23, 0.38);
}
.fg-brand-logo-img {
    width: 100%;
    height: 100%;
    object-fit: cover;
    display: block;
    border-radius: inherit;
}
.fg-brand-text {
    min-width: 0;
    flex: 1;
}
.fg-brand-title {
    font-family: var(--fg-sans);
    font-size: 22px;
    font-weight: 800;
    color: #FFFFFF;
    letter-spacing: -0.025em;
    line-height: 1.1;
}
.fg-topbar-subtitle {
    margin-top: 2px;
    font-size: 13px;
    font-weight: 500;
    color: #CBD5E1;
    line-height: 1.35;
}
.fg-topbar-meta {
    display: flex;
    align-items: center;
    gap: 8px;
    flex-shrink: 0;
}
.fg-topbar-chip {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    font-family: var(--fg-sans);
    font-size: 12px;
    font-weight: 600;
    color: #E2E8F0;
    background: rgba(255, 255, 255, 0.09);
    border: 1px solid rgba(255, 255, 255, 0.16);
    border-radius: var(--fg-r-pill);
    padding: 6px 13px;
    white-space: nowrap;
}
.fg-live-dot {
    width: 7px;
    height: 7px;
    border-radius: 50%;
    background: #34D399;
    box-shadow: 0 0 0 3px rgba(52, 211, 153, 0.2);
}

/* Segmented Top Navigation */
div[data-testid="stRadio"] {
    margin: 0 0 18px 0 !important;
}
div[data-testid="stRadio"] > div[data-testid="stRadioGroup"],
div[data-testid="stRadio"] div[role="radiogroup"] {
    display: inline-flex !important;
    flex-direction: row !important;
    flex-wrap: wrap !important;
    align-items: center !important;
    gap: 4px !important;
    padding: 4px !important;
    background: var(--fg-surface) !important;
    border: 1px solid var(--fg-hairline) !important;
    border-radius: 13px !important;
    box-shadow: var(--fg-shadow-xs) !important;
    max-width: 100% !important;
}
div[data-testid="stRadio"] input[type="radio"] {
    position: absolute !important;
    opacity: 0 !important;
    width: 1px !important;
    height: 1px !important;
    pointer-events: none !important;
}
div[data-testid="stRadio"] [data-testid="stRadioDot"],
div[data-testid="stRadio"] label > div:first-child:not([data-testid="stMarkdownContainer"]),
div[data-testid="stRadio"] label div:has(> [data-testid="stMarkdownContainer"]) > div:first-child {
    display: none !important;
    width: 0 !important;
    height: 0 !important;
    min-width: 0 !important;
    margin: 0 !important;
    padding: 0 !important;
}
div[data-testid="stRadio"] label[data-testid="stRadioOption"],
div[data-testid="stRadio"] label[data-baseweb="radio"] {
    min-height: 40px !important;
    margin: 0 !important;
    padding: 8px 17px !important;
    display: inline-flex !important;
    align-items: center !important;
    justify-content: center !important;
    gap: 8px !important;
    border: 1px solid transparent !important;
    border-radius: 9px !important;
    background: transparent !important;
    color: var(--fg-muted) !important;
    cursor: pointer !important;
    transition: background 180ms var(--fg-ease), color 180ms var(--fg-ease), box-shadow 180ms var(--fg-ease) !important;
}
div[data-testid="stRadio"] label[data-testid="stRadioOption"]:hover,
div[data-testid="stRadio"] label[data-baseweb="radio"]:hover {
    background: var(--fg-surface-soft) !important;
    color: var(--fg-ink) !important;
}
div[data-testid="stRadio"] label[data-testid="stRadioOption"][aria-checked="true"],
div[data-testid="stRadio"] label[data-testid="stRadioOption"][data-selected="true"],
div[data-testid="stRadio"] label[data-testid="stRadioOption"]:has(input:checked),
div[data-testid="stRadio"] label[data-baseweb="radio"][aria-checked="true"],
div[data-testid="stRadio"] label[data-baseweb="radio"][data-selected="true"],
div[data-testid="stRadio"] label[data-baseweb="radio"]:has(input:checked) {
    background: var(--fg-navy) !important;
    border-color: var(--fg-navy) !important;
    color: #FFFFFF !important;
    box-shadow: 0 3px 10px rgba(11, 22, 44, 0.2) !important;
}
div[data-testid="stRadio"] label[data-testid="stRadioOption"] [data-testid="stMarkdownContainer"] p,
div[data-testid="stRadio"] label[data-baseweb="radio"] p,
div[data-testid="stRadio"] label span,
div[data-testid="stRadio"] label div {
    margin: 0 !important;
    font-family: var(--fg-sans) !important;
    font-size: 13.5px !important;
    font-weight: 600 !important;
    color: #334155 !important;
    white-space: nowrap !important;
    line-height: 1.25 !important;
}
div[data-testid="stRadio"] label:hover p,
div[data-testid="stRadio"] label:hover span,
div[data-testid="stRadio"] label:hover div {
    color: #0F172A !important;
}
div[data-testid="stRadio"] label[data-testid="stRadioOption"][aria-checked="true"] *,
div[data-testid="stRadio"] label[data-testid="stRadioOption"][data-selected="true"] *,
div[data-testid="stRadio"] label[data-testid="stRadioOption"][data-checked="true"] *,
div[data-testid="stRadio"] label[data-testid="stRadioOption"]:has(input:checked) *,
div[data-testid="stRadio"] label[data-baseweb="radio"][aria-checked="true"] *,
div[data-testid="stRadio"] label[data-baseweb="radio"][data-selected="true"] *,
div[data-testid="stRadio"] label[data-baseweb="radio"][data-checked="true"] *,
div[data-testid="stRadio"] label[data-baseweb="radio"]:has(input:checked) *,
div[data-testid="stRadio"] label[aria-checked="true"] [data-testid="stMarkdownContainer"] p,
div[data-testid="stRadio"] label[data-selected="true"] [data-testid="stMarkdownContainer"] p,
div[data-testid="stRadio"] label[data-checked="true"] [data-testid="stMarkdownContainer"] p,
div[data-testid="stRadio"] label:has(input:checked) [data-testid="stMarkdownContainer"] p,
div[data-testid="stRadio"] label[aria-checked="true"] p,
div[data-testid="stRadio"] label[data-selected="true"] p,
div[data-testid="stRadio"] label[data-checked="true"] p,
div[data-testid="stRadio"] label:has(input:checked) p,
div[data-testid="stRadio"] label[aria-checked="true"]:hover p,
div[data-testid="stRadio"] label[data-selected="true"]:hover p,
div[data-testid="stRadio"] label[data-checked="true"]:hover p,
div[data-testid="stRadio"] label:has(input:checked):hover p {
    color: #FFFFFF !important;
    font-weight: 700 !important;
}

/* Distinct Lucide-style SVG Mask Icons per Nav Tab */
div[data-testid="stRadio"] label::before {
    content: "";
    width: 15px;
    height: 15px;
    flex: 0 0 15px;
    display: inline-block;
    background-color: var(--fg-subtle);
    -webkit-mask-repeat: no-repeat;
    -webkit-mask-position: center;
    -webkit-mask-size: contain;
    mask-repeat: no-repeat;
    mask-position: center;
    mask-size: contain;
    -webkit-mask-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%23000' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M4 3h16v18l-3-2-2.5 2L12 19l-2.5 2L7 19l-3 2V3z'/%3E%3Cpath d='M8 8h8'/%3E%3Cpath d='M8 12h8'/%3E%3Cpath d='M8 16h5'/%3E%3C/svg%3E");
    mask-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%23000' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M4 3h16v18l-3-2-2.5 2L12 19l-2.5 2L7 19l-3 2V3z'/%3E%3Cpath d='M8 8h8'/%3E%3Cpath d='M8 12h8'/%3E%3Cpath d='M8 16h5'/%3E%3C/svg%3E");
    transition: background-color 180ms var(--fg-ease);
}
div[data-testid="stRadio"] label:nth-of-type(2)::before,
div[data-testid="stRadio"] label:nth-child(2)::before,
div[data-testid="stRadio"] [data-testid="stRadioGroup"] > :nth-child(2) label::before,
div[data-testid="stRadio"] div[role="radiogroup"] > :nth-child(2) label::before {
    -webkit-mask-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%23000' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M3 3v18h18'/%3E%3Crect x='7' y='10' width='3' height='7' rx='1'/%3E%3Crect x='12' y='6' width='3' height='11' rx='1'/%3E%3Crect x='17' y='13' width='3' height='4' rx='1'/%3E%3C/svg%3E");
    mask-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%23000' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M3 3v18h18'/%3E%3Crect x='7' y='10' width='3' height='7' rx='1'/%3E%3Crect x='12' y='6' width='3' height='11' rx='1'/%3E%3Crect x='17' y='13' width='3' height='4' rx='1'/%3E%3C/svg%3E");
}
div[data-testid="stRadio"] label:nth-of-type(3)::before,
div[data-testid="stRadio"] label:nth-child(3)::before,
div[data-testid="stRadio"] [data-testid="stRadioGroup"] > :nth-child(3) label::before,
div[data-testid="stRadio"] div[role="radiogroup"] > :nth-child(3) label::before {
    -webkit-mask-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%23000' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'%3E%3Ccircle cx='12' cy='12' r='10'/%3E%3Cpath d='M9.09 9a3 3 0 0 1 5.83 1c0 2-3 3-3 3'/%3E%3Cline x1='12' y1='17' x2='12.01' y2='17'/%3E%3C/svg%3E");
    mask-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%23000' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'%3E%3Ccircle cx='12' cy='12' r='10'/%3E%3Cpath d='M9.09 9a3 3 0 0 1 5.83 1c0 2-3 3-3 3'/%3E%3Cline x1='12' y1='17' x2='12.01' y2='17'/%3E%3C/svg%3E");
}
div[data-testid="stRadio"] label[aria-checked="true"]::before,
div[data-testid="stRadio"] label[data-selected="true"]::before,
div[data-testid="stRadio"] label:has(input:checked)::before {
    background-color: #FFFFFF !important;
}

/* =====================================================================
   COHESIVE SPLIT HERO WORKSPACE (Single Elevated Surface, Zero Clutter)
   ===================================================================== */
.st-key-fg-split-hero {
    background: var(--fg-surface);
    border: 1px solid var(--fg-hairline);
    border-radius: var(--fg-r-xl);
    padding: 28px 30px;
    margin-bottom: 18px;
    box-shadow: var(--fg-shadow-md);
}
.fg-hero-headline {
    font-family: var(--fg-sans);
    font-size: clamp(24px, 2.8vw, 33px);
    font-weight: 800;
    color: var(--fg-navy);
    letter-spacing: -0.032em;
    line-height: 1.12;
    margin: 0 0 10px 0;
}
.fg-hero-lead {
    font-size: 14.5px;
    color: var(--fg-muted);
    line-height: 1.55;
    margin: 0 0 16px 0;
    max-width: 54ch;
}
.fg-step-pills {
    display: flex;
    align-items: center;
    gap: 8px;
    flex-wrap: wrap;
    margin-bottom: 16px;
}
.fg-step-pill {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    padding: 5px 11px;
    background: var(--fg-surface-soft);
    border: 1px solid var(--fg-hairline);
    border-radius: var(--fg-r-pill);
    font-size: 12px;
    font-weight: 600;
    color: var(--fg-ink-2);
}
.fg-step-pill-num {
    width: 18px;
    height: 18px;
    border-radius: 50%;
    background: var(--fg-accent-soft);
    color: var(--fg-accent);
    font-family: var(--fg-mono);
    font-size: 10px;
    font-weight: 700;
    display: inline-flex;
    align-items: center;
    justify-content: center;
}
.fg-step-arrow {
    color: var(--fg-border-strong);
    font-size: 12px;
    font-weight: 700;
}

/* Seamless File Uploader Inside Split Hero (no card-inside-a-card!) */
div[data-testid="stFileUploader"] {
    background: transparent !important;
    border: none !important;
    box-shadow: none !important;
    padding: 0 !important;
    margin: 0 !important;
    width: 100% !important;
    max-width: 100% !important;
}
div[data-testid="stFileUploader"] label[data-testid="stWidgetLabel"] p {
    color: var(--fg-ink) !important;
    font-family: var(--fg-sans) !important;
    font-size: 13px !important;
    font-weight: 700 !important;
    line-height: 1.35 !important;
}
div[data-testid="stFileUploader"] section[data-testid="stFileUploaderDropzone"] {
    min-height: 112px !important;
    background: linear-gradient(180deg, #F6F9FF 0%, #F9FBFF 100%) !important;
    border: 1.5px dashed #B6CEF8 !important;
    border-radius: 16px !important;
    padding: 18px 16px !important;
    display: flex !important;
    flex-direction: column !important;
    align-items: center !important;
    justify-content: center !important;
    gap: 10px !important;
    text-align: center !important;
    transition: border-color 180ms var(--fg-ease), background 180ms var(--fg-ease), box-shadow 180ms var(--fg-ease) !important;
}
div[data-testid="stFileUploader"] section[data-testid="stFileUploaderDropzone"]:hover {
    border-color: var(--fg-accent) !important;
    background: #EFF5FF !important;
    box-shadow: 0 0 0 4px rgba(29, 78, 216, 0.08) !important;
}
div[data-testid="stFileUploader"] div[data-testid="stFileUploaderDropzoneInstructions"] span,
div[data-testid="stFileUploader"] div[data-testid="stFileUploaderDropzoneInstructions"] small {
    color: var(--fg-muted) !important;
    font-family: var(--fg-sans) !important;
    font-size: 12.5px !important;
    line-height: 1.4 !important;
}
div[data-testid="stFileUploader"] section[data-testid="stFileUploaderDropzone"] button,
div[data-testid="stFileUploader"] section[data-testid="stFileUploaderDropzone"] button[data-testid="stBaseButton-secondary"] {
    background: var(--fg-accent) !important;
    color: #FFFFFF !important;
    border: 1px solid var(--fg-accent) !important;
    border-radius: 10px !important;
    min-height: 42px !important;
    padding: 0 22px !important;
    font-family: var(--fg-sans) !important;
    font-size: 13.5px !important;
    font-weight: 700 !important;
    box-shadow: 0 4px 12px rgba(29, 78, 216, 0.22) !important;
    transition: background 180ms var(--fg-ease), transform 180ms var(--fg-ease) !important;
}
div[data-testid="stFileUploader"] section[data-testid="stFileUploaderDropzone"] button *,
div[data-testid="stFileUploader"] section[data-testid="stFileUploaderDropzone"] button[data-testid="stBaseButton-secondary"] * {
    color: #FFFFFF !important;
    fill: #FFFFFF !important;
}
div[data-testid="stFileUploader"] section[data-testid="stFileUploaderDropzone"] button:hover {
    background: var(--fg-accent-hover) !important;
    border-color: var(--fg-accent-hover) !important;
    transform: translateY(-1px) !important;
}
/* Keep ? help tooltip button clean and transparent */
div[data-testid="stFileUploader"] label button,
div[data-testid="stFileUploader"] [data-testid="stTooltipIcon"] button,
div[data-testid="stTooltipIcon"] button,
div[data-testid="stTooltipHoverTarget"] button {
    background: transparent !important;
    border: none !important;
    box-shadow: none !important;
    min-height: 0 !important;
    min-width: 0 !important;
    padding: 2px !important;
    color: var(--fg-subtle) !important;
    transform: none !important;
}
div[data-testid="stFileUploader"] label button svg,
div[data-testid="stFileUploader"] [data-testid="stTooltipIcon"] button svg,
div[data-testid="stTooltipIcon"] button svg,
div[data-testid="stTooltipHoverTarget"] button svg {
    color: var(--fg-subtle) !important;
    stroke: var(--fg-subtle) !important;
    fill: none !important;
}
div[data-testid="stFileUploader"] ul {
    max-height: 170px;
    overflow-y: auto;
    padding-right: 4px;
    margin-top: 8px;
}
div[data-testid="stFileChip"],
div[data-testid="stFileUploaderFile"] {
    background: var(--fg-surface-soft) !important;
    border: 1px solid var(--fg-hairline) !important;
    border-radius: 10px !important;
    padding: 6px 10px !important;
}
div[data-testid="stFileChipName"],
div[data-testid="stFileUploaderFileName"] {
    color: var(--fg-ink) !important;
    font-size: 12.5px !important;
    font-weight: 600 !important;
    line-height: 1.35 !important;
}
div[data-testid="stFileChip"] small,
div[data-testid="stFileChip"] span,
div[data-testid="stFileChip"] > div:nth-child(2) > div:last-child,
div[data-testid="stFileUploaderFile"] small {
    color: var(--fg-muted) !important;
    font-family: var(--fg-mono) !important;
    font-size: 11px !important;
    line-height: 1.35 !important;
    opacity: 1 !important;
}
div[data-testid="stFileChip"] button,
div[data-testid="stFileChipDeleteBtn"] button,
div[data-testid="stFileUploaderDeleteBtn"] button {
    background: transparent !important;
    border: none !important;
    box-shadow: none !important;
    color: var(--fg-subtle) !important;
    min-height: 28px !important;
    padding: 2px 4px !important;
}
div[data-testid="stFileChip"] button:hover svg,
div[data-testid="stFileChipDeleteBtn"] button:hover svg,
div[data-testid="stFileUploaderDeleteBtn"] button:hover svg {
    fill: var(--fg-forged) !important;
    color: var(--fg-forged) !important;
}

.fg-upload-meta-hint {
    font-size: 12px;
    color: var(--fg-subtle);
    margin: 8px 0 14px;
    line-height: 1.4;
}
.fg-sample-inline-label {
    font-size: 12px;
    font-weight: 700;
    color: var(--fg-muted);
    margin: 2px 0 7px;
    letter-spacing: 0.01em;
}

/* Right Side Visual "What to Upload" Guide */
.fg-guide-card {
    background: var(--fg-surface-soft);
    border: 1px solid var(--fg-hairline);
    border-radius: var(--fg-r-lg);
    padding: 20px 20px 18px;
    height: 100%;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    gap: 14px;
}
.fg-guide-card-title {
    font-size: 14.5px;
    font-weight: 800;
    color: var(--fg-navy);
    letter-spacing: -0.015em;
    margin-bottom: 2px;
}
.fg-guide-card-sub {
    font-size: 12.25px;
    color: var(--fg-muted);
    line-height: 1.45;
}
.fg-guide-svg-wrap {
    width: 100%;
    display: flex;
    justify-content: center;
    padding: 4px 0;
}
.fg-guide-tip {
    background: #FFFFFF;
    border: 1px solid var(--fg-hairline);
    border-radius: 12px;
    padding: 11px 13px;
    font-size: 12.25px;
    color: var(--fg-ink-2);
    line-height: 1.5;
}
.fg-guide-tip strong {
    color: var(--fg-navy);
}

/* General Buttons */
div[data-testid="stButton"] button,
div[data-testid="stDownloadButton"] button {
    width: 100% !important;
    min-height: 42px !important;
    height: auto !important;
    background: var(--fg-surface) !important;
    border: 1px solid var(--fg-border) !important;
    border-radius: 10px !important;
    color: var(--fg-ink) !important;
    font-family: var(--fg-sans) !important;
    font-size: 13px !important;
    font-weight: 600 !important;
    letter-spacing: -0.01em !important;
    padding: 8px 14px !important;
    box-shadow: var(--fg-shadow-xs) !important;
    transition: background 180ms var(--fg-ease), border-color 180ms var(--fg-ease), color 180ms var(--fg-ease), transform 180ms var(--fg-ease), box-shadow 180ms var(--fg-ease) !important;
}
div[data-testid="stButton"] button:hover,
div[data-testid="stDownloadButton"] button:hover {
    background: var(--fg-accent-soft) !important;
    border-color: var(--fg-accent-border) !important;
    color: var(--fg-accent) !important;
    transform: translateY(-1px) !important;
}
div[data-testid="stDownloadButton"] button[kind="primary"],
div[data-testid="stDownloadButton"] button[data-testid="stBaseButton-primary"],
div[data-testid="stButton"] button[kind="primary"],
div[data-testid="stButton"] button[data-testid="stBaseButton-primary"] {
    background: var(--fg-accent) !important;
    border-color: var(--fg-accent) !important;
    color: #FFFFFF !important;
    box-shadow: 0 4px 12px rgba(29, 78, 216, 0.22) !important;
}
div[data-testid="stDownloadButton"] button[kind="primary"] *,
div[data-testid="stDownloadButton"] button[data-testid="stBaseButton-primary"] *,
div[data-testid="stButton"] button[kind="primary"] *,
div[data-testid="stButton"] button[data-testid="stBaseButton-primary"] * {
    color: #FFFFFF !important;
    fill: #FFFFFF !important;
}
div[data-testid="stDownloadButton"] button[kind="primary"]:hover,
div[data-testid="stDownloadButton"] button[data-testid="stBaseButton-primary"]:hover,
div[data-testid="stButton"] button[kind="primary"]:hover,
div[data-testid="stButton"] button[data-testid="stBaseButton-primary"]:hover {
    background: var(--fg-accent-hover) !important;
    border-color: var(--fg-accent-hover) !important;
}

/* Compact Inline Sample Chip Buttons inside Hero */
.st-key-fg-sample-authentic button,
.st-key-fg-sample-edited button,
.st-key-fg-sample-generated button {
    min-height: 36px !important;
    border-radius: var(--fg-r-pill) !important;
    font-size: 12.5px !important;
    font-weight: 600 !important;
    padding: 6px 12px !important;
    display: inline-flex !important;
    align-items: center !important;
    justify-content: center !important;
    gap: 6px !important;
    box-shadow: none !important;
}
.st-key-fg-sample-authentic button::before,
.st-key-fg-sample-edited button::before,
.st-key-fg-sample-generated button::before {
    content: "";
    width: 8px;
    height: 8px;
    border-radius: 50%;
    flex: 0 0 8px;
}
.st-key-fg-sample-authentic button {
    background: var(--fg-authentic-bg) !important;
    border-color: var(--fg-authentic-border) !important;
    color: var(--fg-authentic) !important;
}
.st-key-fg-sample-authentic button::before { background: var(--fg-authentic); }
.st-key-fg-sample-authentic button:hover { background: #D1FAE5 !important; border-color: var(--fg-authentic) !important; color: #065F46 !important; }
.st-key-fg-sample-edited button {
    background: var(--fg-forged-bg) !important;
    border-color: var(--fg-forged-border) !important;
    color: var(--fg-forged) !important;
}
.st-key-fg-sample-edited button::before { background: var(--fg-forged); }
.st-key-fg-sample-edited button:hover { background: #FFE4E6 !important; border-color: var(--fg-forged) !important; color: #9F1239 !important; }
.st-key-fg-sample-generated button {
    background: var(--fg-indigo-bg) !important;
    border-color: var(--fg-indigo-border) !important;
    color: var(--fg-indigo) !important;
}
.st-key-fg-sample-generated button::before { background: var(--fg-indigo); }
.st-key-fg-sample-generated button:hover { background: #E0E7FF !important; border-color: var(--fg-indigo) !important; color: #312E81 !important; }

/* Active File Bar */
.fg-active-bar {
    display: flex;
    align-items: center;
    min-height: 42px;
    padding: 9px 15px;
    background: var(--fg-surface);
    border: 1px solid var(--fg-hairline);
    border-radius: 12px;
    font-size: 13px;
    color: var(--fg-ink-2);
    box-shadow: var(--fg-shadow-xs);
    word-break: break-word;
}
.fg-active-bar strong { color: var(--fg-navy); }

/* Batch Cap Warning */
.fg-cap-warning {
    padding: 12px 16px;
    margin: 8px 0 14px;
    background: var(--fg-warning-bg);
    border: 1px solid var(--fg-warning-border);
    border-radius: 12px;
    font-size: 13px;
    color: #78350F;
    line-height: 1.5;
}
.fg-cap-warning strong { color: var(--fg-warning); }

/* =====================================================================
   HERO VERDICT BANNER (Authentic / Forged -- Unmistakable Plain English)
   ===================================================================== */
.fg-verdict-hero {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 18px;
    flex-wrap: wrap;
    border-radius: var(--fg-r-xl);
    padding: 22px 26px;
    margin: 12px 0 18px;
    box-shadow: var(--fg-shadow-sm);
    animation: fg-card-in 280ms var(--fg-ease) both;
}
.fg-verdict-hero-authentic {
    background: linear-gradient(135deg, #ECFDF5 0%, #FFFFFF 70%);
    border: 1px solid var(--fg-authentic-border);
}
.fg-verdict-hero-forged {
    background: linear-gradient(135deg, #FFF1F2 0%, #FFFFFF 70%);
    border: 1px solid var(--fg-forged-border);
}
.fg-verdict-hero-left {
    display: flex;
    align-items: flex-start;
    gap: 16px;
    flex: 1 1 380px;
    min-width: 0;
}
.fg-verdict-circle {
    width: 48px;
    height: 48px;
    flex: 0 0 48px;
    border-radius: 50%;
    display: inline-flex;
    align-items: center;
    justify-content: center;
}
.fg-verdict-circle-authentic { background: #D1FAE5; color: var(--fg-authentic); }
.fg-verdict-circle-forged { background: #FFE4E6; color: var(--fg-forged); }
.fg-verdict-kicker {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    font-size: 11.5px;
    font-weight: 700;
    letter-spacing: 0.02em;
    color: var(--fg-muted);
    margin-bottom: 3px;
}
.fg-verdict-headline {
    font-size: clamp(20px, 2.2vw, 25px);
    font-weight: 800;
    letter-spacing: -0.025em;
    line-height: 1.18;
    margin-bottom: 4px;
}
.fg-verdict-headline-authentic { color: #065F46; }
.fg-verdict-headline-forged { color: #9F1239; }
.fg-verdict-advice {
    font-size: 13.5px;
    color: var(--fg-ink-2);
    line-height: 1.5;
    max-width: 60ch;
}
.fg-verdict-hero-stat {
    background: #FFFFFF;
    border: 1px solid var(--fg-hairline);
    border-radius: 14px;
    padding: 12px 18px;
    text-align: center;
    min-width: 142px;
    box-shadow: var(--fg-shadow-xs);
}
.fg-verdict-stat-num {
    font-family: var(--fg-mono);
    font-size: 26px;
    font-weight: 800;
    line-height: 1.1;
    letter-spacing: -0.02em;
}
.fg-verdict-stat-label {
    font-size: 11.5px;
    font-weight: 600;
    color: var(--fg-subtle);
    margin-top: 3px;
}

/* =====================================================================
   PLAIN-LANGUAGE REJECTION CARD (Amber, Zero Jargon Surface)
   ===================================================================== */
.fg-rejection-card {
    background: linear-gradient(135deg, #FFFBEB 0%, #FFFFFF 60%);
    border: 1px solid var(--fg-warning-border);
    border-radius: var(--fg-r-xl);
    padding: 24px 26px;
    margin: 12px 0 12px;
    box-shadow: var(--fg-shadow-sm);
}
.fg-rejection-head {
    display: flex;
    align-items: flex-start;
    gap: 15px;
    margin-bottom: 14px;
}
.fg-rejection-icon {
    width: 46px;
    height: 46px;
    flex: 0 0 46px;
    border-radius: 50%;
    background: #FEF3C7;
    color: var(--fg-warning);
    display: inline-flex;
    align-items: center;
    justify-content: center;
}
.fg-rejection-title {
    font-size: 20px;
    font-weight: 800;
    color: #78350F;
    letter-spacing: -0.02em;
    line-height: 1.25;
}
.fg-rejection-file {
    font-family: var(--fg-mono);
    font-size: 11.5px;
    color: var(--fg-muted);
    margin-top: 2px;
    word-break: break-word;
}
.fg-rejection-reason {
    font-size: 14px;
    color: var(--fg-ink-2);
    line-height: 1.55;
    margin-bottom: 16px;
    padding: 13px 15px;
    background: #FFFFFF;
    border: 1px solid var(--fg-warning-border);
    border-radius: 12px;
}
.fg-rejection-grid {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 12px;
}
.fg-rejection-box {
    background: #FFFFFF;
    border: 1px solid var(--fg-hairline);
    border-radius: 12px;
    padding: 13px 15px;
}
.fg-rejection-box-title {
    font-size: 12.5px;
    font-weight: 700;
    margin-bottom: 7px;
}
.fg-title-ok { color: var(--fg-authentic); }
.fg-title-no { color: var(--fg-forged); }
.fg-rejection-list {
    margin: 0;
    padding-left: 16px;
    font-size: 12.75px;
    color: var(--fg-ink-2);
    line-height: 1.65;
}
.fg-rejection-suppressed {
    margin-top: 12px;
    font-size: 12px;
    color: var(--fg-subtle);
}

/* Live Viewfinder Scanner (Stripe Identity / Onfido style, GPU-only motion) */
.fg-live-scan {
    display: grid;
    grid-template-columns: 118px 1fr;
    gap: 20px;
    align-items: center;
    background: var(--fg-surface);
    border: 1px solid var(--fg-hairline);
    border-radius: var(--fg-r-xl);
    padding: 18px 22px;
    margin: 12px 0 16px;
    box-shadow: var(--fg-shadow-md);
}
.fg-vf-frame {
    position: relative;
    width: 112px;
    height: 158px;
    border-radius: 12px;
    overflow: hidden;
    background: #0B162C;
    border: 1px solid rgba(56, 189, 248, 0.35);
    box-shadow: 0 8px 20px rgba(11, 22, 44, 0.2);
}
.fg-vf-img {
    width: 100%;
    height: 100%;
    object-fit: cover;
    display: block;
    opacity: 0.92;
}
.fg-vf-tint {
    position: absolute;
    inset: 0;
    background: linear-gradient(180deg, rgba(11, 22, 44, 0.22) 0%, rgba(11, 22, 44, 0.08) 50%, rgba(11, 22, 44, 0.28) 100%);
    pointer-events: none;
}
.fg-vf-corner {
    position: absolute;
    width: 14px;
    height: 14px;
    border: 2.5px solid #38BDF8;
    pointer-events: none;
    z-index: 3;
}
.fg-vf-tl { top: 6px; left: 6px; border-right: 0; border-bottom: 0; border-top-left-radius: 4px; }
.fg-vf-tr { top: 6px; right: 6px; border-left: 0; border-bottom: 0; border-top-right-radius: 4px; }
.fg-vf-bl { bottom: 6px; left: 6px; border-right: 0; border-top: 0; border-bottom-left-radius: 4px; }
.fg-vf-br { bottom: 6px; right: 6px; border-left: 0; border-top: 0; border-bottom-right-radius: 4px; }
.fg-vf-beam {
    position: absolute;
    left: 0;
    right: 0;
    top: 0;
    height: 3px;
    background: linear-gradient(90deg, transparent 0%, #38BDF8 20%, #E0F2FE 50%, #38BDF8 80%, transparent 100%);
    box-shadow: 0 0 12px 2px rgba(56, 189, 248, 0.85), 0 8px 22px 4px rgba(29, 78, 216, 0.35);
    z-index: 2;
    will-change: transform;
    animation: fg-vf-sweep 1.6s cubic-bezier(0.45, 0, 0.55, 1) infinite alternate;
}
@keyframes fg-vf-sweep {
    0% { transform: translateY(6px); }
    100% { transform: translateY(148px); }
}
.fg-scan-kicker {
    font-family: var(--fg-mono);
    font-size: 10.5px;
    font-weight: 700;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    color: var(--fg-accent);
    margin-bottom: 2px;
}
.fg-scan-heading {
    font-size: 16px;
    font-weight: 800;
    color: var(--fg-navy);
    letter-spacing: -0.02em;
    margin-bottom: 10px;
    word-break: break-word;
}
.fg-stage-list {
    display: flex;
    flex-direction: column;
    gap: 7px;
}
.fg-stage-row {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 10px;
    padding: 7px 11px;
    border-radius: 10px;
    border: 1px solid var(--fg-hairline);
    background: var(--fg-surface-soft);
    font-size: 12.75px;
    color: var(--fg-muted);
    transition: background 180ms var(--fg-ease), border-color 180ms var(--fg-ease), color 180ms var(--fg-ease);
}
.fg-stage-left { display: flex; align-items: center; gap: 9px; min-width: 0; }
.fg-stage-dot {
    width: 18px;
    height: 18px;
    flex: 0 0 18px;
    border-radius: 50%;
    display: inline-flex;
    align-items: center;
    justify-content: center;
    font-size: 10px;
    font-weight: 700;
    border: 1.5px solid var(--fg-border-strong);
    background: #FFFFFF;
}
.fg-stage-active {
    background: var(--fg-accent-soft);
    border-color: var(--fg-accent-border);
    color: var(--fg-navy);
    font-weight: 700;
}
.fg-stage-active .fg-stage-dot {
    border-color: var(--fg-accent);
    background: var(--fg-accent);
    box-shadow: 0 0 0 4px rgba(29, 78, 216, 0.16);
    animation: fg-dot-pulse 1.1s ease-in-out infinite;
}
@keyframes fg-dot-pulse {
    0%, 100% { transform: scale(1); opacity: 1; }
    50% { transform: scale(1.12); opacity: 0.78; }
}
.fg-stage-done {
    background: var(--fg-authentic-bg);
    border-color: var(--fg-authentic-border);
    color: #065F46;
    font-weight: 600;
}
.fg-stage-done .fg-stage-dot {
    border-color: var(--fg-authentic);
    background: var(--fg-authentic);
    color: #FFFFFF;
}
.fg-stage-time {
    font-family: var(--fg-mono);
    font-size: 11px;
    font-weight: 600;
    color: var(--fg-subtle);
    white-space: nowrap;
}
.fg-stage-done .fg-stage-time { color: var(--fg-authentic); }

/* Animated Confidence Bar Growth + Focus Rings */
.fg-conf-fill {
    height: 100%;
    border-radius: var(--fg-r-pill);
    transform-origin: left center;
    animation: fg-bar-grow 540ms var(--fg-ease) both;
}
@keyframes fg-bar-grow {
    from { transform: scaleX(0); }
    to { transform: scaleX(1); }
}
div[data-testid="stButton"] button:focus-visible,
div[data-testid="stDownloadButton"] button:focus-visible {
    outline: 2px solid var(--fg-accent) !important;
    outline-offset: 2px !important;
}

/* Exhibit Stage & Model Comparison Cards */
.st-key-fg-exhibit-stage {
    background: var(--fg-surface);
    border: 1px solid var(--fg-hairline);
    border-radius: var(--fg-r-lg);
    padding: 14px 16px 16px;
    box-shadow: var(--fg-shadow-sm);
}
div[data-testid="stTabs"] button[role="tab"] {
    font-family: var(--fg-sans) !important;
    font-size: 12.5px !important;
    font-weight: 600 !important;
    color: var(--fg-muted) !important;
    padding: 8px 10px !important;
    min-height: 38px !important;
}
div[data-testid="stTabs"] button[role="tab"][aria-selected="true"] {
    color: var(--fg-accent) !important;
    font-weight: 700 !important;
    border-bottom-color: var(--fg-accent) !important;
}
.fg-img-caption {
    text-align: center;
    font-size: 12px;
    color: var(--fg-muted);
    margin-top: 8px;
    line-height: 1.4;
}

.fg-result-card {
    background: var(--fg-surface);
    border: 1px solid var(--fg-hairline);
    border-radius: var(--fg-r-lg);
    padding: 18px 20px;
    margin-bottom: 12px;
    box-shadow: var(--fg-shadow-sm);
    transition: transform 180ms var(--fg-ease), box-shadow 180ms var(--fg-ease);
    animation: fg-card-in 280ms var(--fg-ease) both;
}
.fg-result-card:hover {
    transform: translateY(-1px);
    box-shadow: var(--fg-shadow-md);
}
.fg-card-stagger-1 { animation-delay: 30ms; }
.fg-card-stagger-2 { animation-delay: 80ms; }
.fg-card-stagger-3 { animation-delay: 130ms; }
@keyframes fg-card-in {
    from { opacity: 0; transform: translateY(6px); }
    to { opacity: 1; transform: translateY(0); }
}
.fg-result-head {
    display: flex;
    align-items: flex-start;
    justify-content: space-between;
    gap: 12px;
    flex-wrap: wrap;
}
.fg-model-name {
    font-size: 16px;
    font-weight: 800;
    color: var(--fg-ink);
    letter-spacing: -0.015em;
    display: flex;
    align-items: center;
    gap: 8px;
    flex-wrap: wrap;
}
.fg-rec-tag {
    font-size: 10.5px;
    font-weight: 700;
    color: var(--fg-accent);
    background: var(--fg-accent-soft);
    border: 1px solid var(--fg-accent-border);
    border-radius: var(--fg-r-pill);
    padding: 2px 9px;
}
.fg-model-badge {
    font-size: 12px;
    color: var(--fg-subtle);
    margin-top: 2px;
}
.fg-result-score-col { text-align: right; }
.fg-verdict-pill {
    display: inline-block;
    font-size: 11px;
    font-weight: 700;
    border-radius: var(--fg-r-pill);
    padding: 3px 11px;
    white-space: nowrap;
}
.fg-verdict-pill-authentic { background: var(--fg-authentic-bg); color: var(--fg-authentic); border: 1px solid var(--fg-authentic-border); }
.fg-verdict-pill-forged { background: var(--fg-forged-bg); color: var(--fg-forged); border: 1px solid var(--fg-forged-border); }
.fg-verdict-pill-invalid { background: var(--fg-warning-bg); color: var(--fg-warning); border: 1px solid var(--fg-warning-border); }
.fg-confidence {
    font-family: var(--fg-mono);
    font-size: 18px;
    font-weight: 700;
    margin-top: 4px;
    letter-spacing: -0.015em;
}
.fg-conf-authentic { color: var(--fg-authentic); }
.fg-conf-forged { color: var(--fg-forged); }
.fg-conf-sub {
    font-family: var(--fg-sans);
    font-size: 11.5px;
    font-weight: 500;
    color: var(--fg-subtle);
}
.fg-conf-track {
    width: 100%;
    height: 7px;
    background: var(--fg-surface-subtle);
    border-radius: var(--fg-r-pill);
    overflow: hidden;
    margin: 11px 0 9px;
}
.fg-conf-fill {
    height: 100%;
    border-radius: var(--fg-r-pill);
}
.fg-conf-fill-authentic { background: var(--fg-authentic); }
.fg-conf-fill-forged { background: var(--fg-forged); }
.fg-result-meta-row {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 10px;
    flex-wrap: wrap;
    font-family: var(--fg-mono);
    font-size: 11px;
    color: var(--fg-subtle);
}

/* Section Labels & Visual Comparison Gallery */
.fg-section-label {
    font-size: 15px;
    font-weight: 800;
    color: var(--fg-navy);
    letter-spacing: -0.015em;
    margin: 22px 0 10px;
}
.st-key-fg-visual-gallery {
    background: var(--fg-surface);
    border: 1px solid var(--fg-hairline);
    border-radius: var(--fg-r-lg);
    padding: 18px;
    box-shadow: var(--fg-shadow-sm);
    margin-bottom: 16px;
}
.fg-tri-header { margin-bottom: 8px; }
.fg-tri-title { font-size: 13.5px; font-weight: 700; color: var(--fg-ink); }
.fg-tri-sub { font-size: 12px; color: var(--fg-muted); line-height: 1.4; }

/* Panels & Plain 3-Step Strip */
.fg-panel {
    background: var(--fg-surface);
    border: 1px solid var(--fg-hairline);
    border-radius: var(--fg-r-lg);
    padding: 22px 24px;
    margin-bottom: 16px;
    box-shadow: var(--fg-shadow-sm);
}
.fg-panel-header {
    display: flex;
    align-items: flex-start;
    justify-content: space-between;
    gap: 14px;
    flex-wrap: wrap;
    margin-bottom: 14px;
}
.fg-panel-title {
    font-size: 16.5px;
    font-weight: 800;
    color: var(--fg-navy);
    letter-spacing: -0.02em;
    line-height: 1.25;
}
.fg-panel-subtitle {
    font-size: 13px;
    color: var(--fg-muted);
    margin-top: 2px;
    line-height: 1.45;
}
.fg-how-grid {
    display: grid;
    grid-template-columns: repeat(3, minmax(0, 1fr));
    gap: 12px;
}
.fg-how-step {
    background: var(--fg-surface-soft);
    border: 1px solid var(--fg-hairline);
    border-radius: 14px;
    padding: 15px 16px;
    font-size: 13px;
    color: var(--fg-ink-2);
    line-height: 1.55;
}
.fg-how-step-num {
    font-family: var(--fg-mono);
    font-size: 10.5px;
    font-weight: 700;
    color: var(--fg-accent);
    margin-bottom: 4px;
}
.fg-how-step-title {
    font-size: 14px;
    font-weight: 700;
    color: var(--fg-navy);
    margin-bottom: 5px;
}

/* Batch KPI Strip */
.fg-batch-kpis {
    display: grid;
    grid-template-columns: repeat(4, minmax(0, 1fr));
    gap: 12px;
    margin: 12px 0 16px;
}
.fg-kpi-card {
    background: var(--fg-surface);
    border: 1px solid var(--fg-hairline);
    border-radius: 16px;
    padding: 16px 18px;
    box-shadow: var(--fg-shadow-xs);
}
.fg-kpi-label {
    font-size: 12px;
    font-weight: 600;
    color: var(--fg-muted);
    margin-bottom: 4px;
}
.fg-kpi-val {
    font-family: var(--fg-mono);
    font-size: 26px;
    font-weight: 800;
    color: var(--fg-navy);
    line-height: 1.1;
}
.fg-kpi-sub { font-size: 11.5px; color: var(--fg-subtle); margin-top: 3px; }
.fg-kpi-authentic .fg-kpi-val { color: var(--fg-authentic); }
.fg-kpi-forged .fg-kpi-val { color: var(--fg-forged); }
.fg-kpi-invalid .fg-kpi-val { color: var(--fg-warning); }

/* Tables */
.fg-table-card {
    background: var(--fg-surface);
    border: 1px solid var(--fg-hairline);
    border-radius: var(--fg-r-lg);
    overflow: hidden;
    box-shadow: var(--fg-shadow-sm);
    margin-bottom: 16px;
}
.fg-table-card-head {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 12px;
    flex-wrap: wrap;
    padding: 16px 20px;
    border-bottom: 1px solid var(--fg-hairline);
    background: var(--fg-surface-soft);
}
.fg-records-count {
    font-family: var(--fg-mono);
    font-size: 11px;
    font-weight: 700;
    color: var(--fg-accent);
    background: var(--fg-accent-soft);
    border: 1px solid var(--fg-accent-border);
    border-radius: var(--fg-r-pill);
    padding: 4px 11px;
    white-space: nowrap;
}
.fg-table-scroll {
    width: 100%;
    overflow-x: auto;
    -webkit-overflow-scrolling: touch;
}
.fg-metrics-table,
.fg-log-table {
    width: 100%;
    border-collapse: collapse;
    font-size: 12.75px;
}
.fg-metrics-table thead th,
.fg-log-table thead th {
    background: #F1F5F9;
    color: var(--fg-navy);
    font-size: 11.5px;
    font-weight: 700;
    padding: 11px 13px;
    text-align: left;
    border-bottom: 1px solid var(--fg-border);
    white-space: nowrap;
}
.fg-metrics-table tbody td,
.fg-log-table tbody td {
    padding: 11px 13px;
    border-bottom: 1px solid rgba(15, 23, 42, 0.055);
    color: var(--fg-ink-2);
    vertical-align: middle;
}
.fg-metrics-table tbody tr:last-child td,
.fg-log-table tbody tr:last-child td { border-bottom: none; }
.fg-metrics-table tbody tr:hover td,
.fg-log-table tbody tr:hover td { background: #F8FAFF; }
.fg-standard-row { background: #FFFFFF; }
.fg-compressed-row { background: #FAFBFD; }
.fg-model-start td { border-top: 1px solid var(--fg-border); }
.arch-cell { font-weight: 700; color: var(--fg-ink) !important; white-space: nowrap; }
.fg-cond-cell { color: var(--fg-muted) !important; font-weight: 500; }
.fg-sub-note { display: block; font-size: 11px; color: var(--fg-subtle); font-weight: 400; }
.fg-std { display: block; font-family: var(--fg-mono); font-size: 10px; color: var(--fg-subtle); }
.fg-mono-num { font-family: var(--fg-mono); font-weight: 600; white-space: nowrap; }
.fg-metric-top { color: var(--fg-authentic); font-weight: 800; }
.fg-comp-score { font-family: var(--fg-mono); font-weight: 800; color: var(--fg-navy) !important; }
.fg-delta-pos { font-family: var(--fg-mono); font-weight: 700; color: var(--fg-authentic); background: var(--fg-authentic-bg); border: 1px solid var(--fg-authentic-border); border-radius: var(--fg-r-pill); padding: 2px 8px; font-size: 11px; white-space: nowrap; }
.fg-delta-zero { font-family: var(--fg-mono); font-weight: 600; color: var(--fg-subtle); font-size: 11px; white-space: nowrap; }
.fg-delta-neg { font-family: var(--fg-mono); font-weight: 700; color: var(--fg-forged); background: var(--fg-forged-bg); border: 1px solid var(--fg-forged-border); border-radius: var(--fg-r-pill); padding: 2px 8px; font-size: 11px; white-space: nowrap; }
.fg-verdict-text-authentic { color: var(--fg-authentic) !important; font-weight: 700; }
.fg-verdict-text-forged { color: var(--fg-forged) !important; font-weight: 700; }
.fg-verdict-text-invalid { color: var(--fg-warning) !important; font-weight: 700; }
.fg-log-arch { font-weight: 700; color: var(--fg-ink) !important; white-space: nowrap; }
.fg-log-lat { font-family: var(--fg-mono); color: var(--fg-accent) !important; font-weight: 600; white-space: nowrap; }
.fg-log-mem { font-family: var(--fg-mono); color: var(--fg-info) !important; font-weight: 600; white-space: nowrap; }
.fg-subtotal-row td { background: #F1F5FF !important; font-weight: 700; color: var(--fg-navy) !important; }
.fg-holdout-row td { background: var(--fg-warning-bg) !important; color: #78350F !important; }
.fg-total-row td { background: #EDF1F7 !important; font-weight: 700; }

/* Model Comparison Export Bar, SOP Jump Header & Plain Explainers */
.st-key-fg-export-bar {
    background: var(--fg-surface);
    border: 1px solid var(--fg-hairline);
    border-radius: var(--fg-r-lg);
    padding: 18px 20px;
    margin-bottom: 14px;
    box-shadow: var(--fg-shadow-sm);
}
.fg-export-title { font-size: 16.5px; font-weight: 800; color: var(--fg-navy); letter-spacing: -0.02em; }
.fg-export-sub { font-size: 12.75px; color: var(--fg-muted); margin-top: 2px; line-height: 1.45; }

.fg-sop-nav {
    display: grid;
    grid-template-columns: repeat(5, minmax(0, 1fr));
    gap: 8px;
    margin-bottom: 18px;
}
.fg-sop-pill {
    display: flex;
    flex-direction: column;
    gap: 2px;
    padding: 11px 13px;
    background: var(--fg-surface);
    border: 1px solid var(--fg-hairline);
    border-radius: 13px;
    text-decoration: none !important;
    box-shadow: var(--fg-shadow-xs);
    transition: border-color 160ms var(--fg-ease), background 160ms var(--fg-ease), transform 160ms var(--fg-ease);
}
.fg-sop-pill:hover { border-color: var(--fg-accent-border); background: var(--fg-accent-soft); transform: translateY(-1px); }
.fg-sop-pill-num { font-family: var(--fg-mono); font-size: 10px; font-weight: 700; letter-spacing: 0.06em; color: var(--fg-accent); }
.fg-sop-pill-label { font-size: 12px; font-weight: 700; color: var(--fg-ink); line-height: 1.25; }

.fg-sop-header {
    display: flex;
    align-items: flex-start;
    gap: 12px;
    margin: 26px 0 10px;
    scroll-margin-top: 20px;
}
.fg-sop-badge {
    font-family: var(--fg-mono);
    font-size: 11px;
    font-weight: 700;
    color: #FFFFFF;
    background: var(--fg-navy);
    border-radius: 8px;
    padding: 5px 10px;
    white-space: nowrap;
    margin-top: 2px;
}
.fg-sop-title { font-size: 18px; font-weight: 800; color: var(--fg-navy); letter-spacing: -0.02em; line-height: 1.2; }
.fg-sop-desc { font-size: 12.75px; color: var(--fg-muted); margin-top: 2px; }

.fg-plain-explainer {
    background: var(--fg-accent-soft);
    border: 1px solid var(--fg-accent-border);
    border-radius: 12px;
    padding: 10px 14px;
    margin: 0 0 12px;
    font-size: 13px;
    color: var(--fg-ink-2);
    line-height: 1.5;
}
.fg-plain-explainer strong { color: var(--fg-accent); }

/* Charts & Grouped Bars */
.fg-chart-card {
    background: var(--fg-surface);
    border: 1px solid var(--fg-hairline);
    border-radius: var(--fg-r-lg);
    padding: 20px 22px;
    margin-bottom: 16px;
    box-shadow: var(--fg-shadow-sm);
}
.fg-chart-grid { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 18px; }
.fg-chart-subpanel {
    background: var(--fg-surface-soft);
    border: 1px solid var(--fg-hairline);
    border-radius: 14px;
    padding: 16px 18px;
}
.fg-chart-title { display: flex; align-items: center; justify-content: space-between; gap: 8px; flex-wrap: wrap; font-size: 13.75px; font-weight: 700; color: var(--fg-ink); margin-bottom: 14px; }
.fg-chart-hint { font-size: 11px; font-weight: 600; color: var(--fg-subtle); background: #FFFFFF; border: 1px solid var(--fg-hairline); border-radius: var(--fg-r-pill); padding: 2px 9px; }
.fg-bar-row { margin-bottom: 13px; }
.fg-bar-header { display: flex; align-items: baseline; justify-content: space-between; gap: 8px; margin-bottom: 5px; }
.fg-bar-label { font-size: 12.5px; font-weight: 700; color: var(--fg-ink-2); }
.fg-bar-val { font-family: var(--fg-mono); font-size: 12px; font-weight: 700; color: var(--fg-navy); white-space: nowrap; }
.fg-bar-sd { font-size: 10.5px; font-weight: 500; color: var(--fg-subtle); }
.fg-bar-track { width: 100%; height: 10px; background: var(--fg-surface-subtle); border-radius: var(--fg-r-pill); overflow: hidden; }
.fg-bar-fill { height: 100%; border-radius: var(--fg-r-pill); }
.fg-fill-cobalt { background: #1D4ED8; }
.fg-fill-emerald { background: #047857; }
.fg-fill-indigo { background: #4338CA; }
.fg-fill-teal { background: #0E7490; }
.fg-fill-amber { background: #B45309; }
.fg-fill-crimson { background: #BE123C; }
.fg-fill-slate { background: #64748B; }
.fg-grouped-pair { display: flex; flex-direction: column; gap: 5px; margin-bottom: 14px; }
.fg-grouped-label { font-size: 12.75px; font-weight: 700; color: var(--fg-ink); margin-bottom: 2px; }
.fg-grouped-line { display: grid; grid-template-columns: 88px 1fr 78px; align-items: center; gap: 8px; font-family: var(--fg-mono); font-size: 11px; }
.fg-grouped-sub { color: var(--fg-muted); font-weight: 600; font-family: var(--fg-sans); }
.fg-grouped-val { text-align: right; font-weight: 700; color: var(--fg-navy); white-space: nowrap; }
.fg-chart-legend { display: flex; align-items: center; gap: 12px; flex-wrap: wrap; }
.fg-legend-item { display: inline-flex; align-items: center; gap: 6px; font-size: 11.5px; font-weight: 600; color: var(--fg-muted); }
.fg-legend-swatch { width: 9px; height: 9px; border-radius: 3px; display: inline-block; }
.fg-chart-insight { margin-top: 10px; padding-top: 10px; border-top: 1px solid var(--fg-hairline); font-size: 12.25px; color: var(--fg-muted); line-height: 1.5; }

/* Confusion Matrix */
.fg-threshold-pill { font-family: var(--fg-mono); font-size: 11px; font-weight: 600; color: var(--fg-muted); background: var(--fg-surface-soft); border: 1px solid var(--fg-hairline); border-radius: var(--fg-r-pill); padding: 4px 11px; white-space: nowrap; }
.fg-cm-table { width: 100%; border-collapse: separate; border-spacing: 8px; margin: 6px 0 12px; }
.fg-cm-th { font-size: 11.5px; font-weight: 700; color: var(--fg-navy); text-align: center; padding: 6px 8px; }
.fg-cm-row-label { font-size: 11.5px; font-weight: 700; color: var(--fg-navy); text-align: right; padding-right: 8px; width: 140px; }
.fg-cm-cell-good, .fg-cm-cell-bad, .fg-cm-cell-zero { border-radius: 14px; padding: 16px 12px; text-align: center; width: 38%; }
.fg-cm-cell-good { background: var(--fg-authentic-bg); border: 1px solid var(--fg-authentic-border); }
.fg-cm-cell-bad { background: var(--fg-forged-bg); border: 1px solid var(--fg-forged-border); }
.fg-cm-cell-zero { background: var(--fg-surface-soft); border: 1px dashed var(--fg-border-strong); }
.fg-cm-num-good { font-family: var(--fg-mono); font-size: 28px; font-weight: 800; color: var(--fg-authentic); line-height: 1.1; }
.fg-cm-num-bad { font-family: var(--fg-mono); font-size: 28px; font-weight: 800; color: var(--fg-forged); line-height: 1.1; }
.fg-cm-num-zero { font-family: var(--fg-mono); font-size: 28px; font-weight: 800; color: var(--fg-subtle); line-height: 1.1; }
.fg-cm-tag-good { font-size: 11.5px; font-weight: 700; color: var(--fg-authentic); margin-top: 4px; }
.fg-cm-tag-bad { font-size: 11.5px; font-weight: 700; color: var(--fg-forged); margin-top: 4px; }
.fg-cm-tag-zero { font-size: 11.5px; font-weight: 700; color: var(--fg-muted); margin-top: 4px; }
.fg-cm-desc { font-size: 11.5px; color: var(--fg-muted); margin-top: 2px; }
.fg-cm-note { background: var(--fg-surface-soft); border: 1px solid var(--fg-hairline); border-radius: 12px; padding: 12px 14px; font-size: 13px; color: var(--fg-ink-2); line-height: 1.55; }

/* Winner Banner (SOP 5) */
.fg-winner-banner {
    background: linear-gradient(135deg, #0B162C 0%, #132B56 62%, #1D4ED8 100%);
    border-radius: var(--fg-r-xl);
    padding: 24px 26px;
    margin-bottom: 16px;
    color: #FFFFFF;
    box-shadow: var(--fg-shadow-md);
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 20px;
    flex-wrap: wrap;
}
.fg-winner-kicker { font-size: 11.5px; font-weight: 700; letter-spacing: 0.04em; color: #BAE6FD; margin-bottom: 4px; text-transform: uppercase; }
.fg-winner-title { font-size: 22px; font-weight: 800; color: #FFFFFF; letter-spacing: -0.025em; margin-bottom: 6px; }
.fg-winner-desc { font-size: 13.25px; color: #E2E8F0; line-height: 1.55; max-width: 64ch; }
.fg-winner-score-box { background: rgba(255, 255, 255, 0.12); border: 1px solid rgba(255, 255, 255, 0.22); border-radius: 14px; padding: 14px 20px; text-align: center; min-width: 152px; }
.fg-winner-score-num { font-family: var(--fg-mono); font-size: 32px; font-weight: 800; color: #FFFFFF; line-height: 1.05; }
.fg-winner-score-label { font-size: 11px; font-weight: 600; color: #BAE6FD; margin-top: 4px; }

.fg-hypo-grid { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 12px; margin-top: 12px; }
.fg-hypo-card { background: var(--fg-surface-soft); border: 1px solid var(--fg-hairline); border-radius: 13px; padding: 14px 15px; font-size: 12.75px; color: var(--fg-ink-2); line-height: 1.5; }
.fg-hypo-tag { font-family: var(--fg-mono); font-size: 10.5px; font-weight: 700; color: var(--fg-accent); margin-bottom: 4px; }

/* Help & FAQ Page */
.fg-guide-brand-head { display: flex; align-items: center; gap: 12px; min-width: 0; }
.fg-guide-brand-mark { width: 44px; height: 44px; flex: 0 0 44px; border-radius: 11px; background: #0C172B; border: 1px solid rgba(29, 78, 216, 0.22); overflow: hidden; box-shadow: 0 4px 12px rgba(11, 22, 44, 0.12); }
.fg-meaning-grid { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 12px; }
.fg-meaning-card { background: var(--fg-surface-soft); border: 1px solid var(--fg-hairline); border-radius: 14px; padding: 14px 16px; font-size: 13px; color: var(--fg-ink-2); line-height: 1.55; }
.fg-meaning-title { font-size: 14px; font-weight: 700; color: var(--fg-navy); margin-bottom: 4px; }

/* Expanders & Selectboxes */
div[data-testid="stExpander"] details {
    background: var(--fg-surface) !important;
    border: 1px solid var(--fg-hairline) !important;
    border-radius: 13px !important;
    box-shadow: var(--fg-shadow-xs) !important;
    margin-bottom: 8px !important;
}
div[data-testid="stExpander"] summary {
    font-family: var(--fg-sans) !important;
    font-size: 13.5px !important;
    font-weight: 600 !important;
    color: var(--fg-ink) !important;
    padding: 10px 14px !important;
}
div[data-testid="stSelectbox"] label p { font-size: 12.5px !important; font-weight: 700 !important; color: var(--fg-ink-2) !important; }

/* Minimal Footer */
.fg-footer {
    margin-top: 26px;
    padding: 16px 20px;
    background: var(--fg-surface);
    border: 1px solid var(--fg-hairline);
    border-radius: var(--fg-r-lg);
    box-shadow: var(--fg-shadow-xs);
}
.fg-scope-disclaimer { font-size: 12.25px; color: var(--fg-muted); line-height: 1.55; text-align: center; max-width: 82ch; margin: 0 auto; }
.fg-footer-meta { margin-top: 6px; text-align: center; font-size: 11.5px; color: var(--fg-subtle); }
[class*="st-key-fg-footer-links-"] { margin-top: 6px; }
[class*="st-key-fg-footer-links-"] div[data-testid="stButton"] button {
    background: transparent !important;
    border: 1px solid transparent !important;
    box-shadow: none !important;
    color: var(--fg-accent) !important;
    font-size: 12.5px !important;
    font-weight: 600 !important;
    min-height: 34px !important;
    padding: 4px 10px !important;
    text-decoration: underline !important;
    text-underline-offset: 3px !important;
}
[class*="st-key-fg-footer-links-"] div[data-testid="stButton"] button:hover {
    background: var(--fg-accent-soft) !important;
    border-color: var(--fg-accent-border) !important;
    transform: none !important;
}

/* Tooltips */
div[data-baseweb="tooltip"],
div[data-baseweb="tooltip"] > div,
div[role="tooltip"],
[data-testid="stTooltipContent"] {
    background: var(--fg-navy) !important;
    color: #FFFFFF !important;
    border: 1px solid rgba(148, 163, 184, 0.25) !important;
    border-radius: 10px !important;
    box-shadow: var(--fg-shadow-md) !important;
    font-family: var(--fg-sans) !important;
    font-size: 12px !important;
    line-height: 1.45 !important;
}
div[data-baseweb="tooltip"] *,
div[role="tooltip"] *,
[data-testid="stTooltipContent"] * { color: #FFFFFF !important; fill: #FFFFFF !important; }

/* Dialog Modals */
div[data-testid="stDialog"] [role="dialog"] {
    background: var(--fg-surface) !important;
    border: 1px solid var(--fg-hairline) !important;
    border-radius: var(--fg-r-xl) !important;
    overflow: hidden !important;
    box-shadow: var(--fg-shadow-lg) !important;
}
div[data-testid="stDialog"] button[aria-label="Close"] {
    color: #475569 !important;
    background: #F1F5F9 !important;
    border: 1px solid var(--fg-border) !important;
    border-radius: 9px !important;
    min-width: 32px !important;
    min-height: 32px !important;
}
div[data-testid="stDialog"] button[aria-label="Close"]:hover { color: #0F172A !important; background: #E2E8F0 !important; }
div[data-testid="stDialog"] button[aria-label="Close"] svg { fill: currentColor !important; stroke: currentColor !important; }
.fg-legal-section { background: var(--fg-surface-soft); border: 1px solid var(--fg-hairline); border-radius: 12px; padding: 12px 15px; margin-bottom: 10px; font-size: 13px; color: var(--fg-ink-2); line-height: 1.55; }
.fg-legal-section h4 { font-size: 13.5px; font-weight: 700; color: var(--fg-navy); margin: 0 0 4px 0; }
.fg-legal-highlight { background: var(--fg-accent-soft); border: 1px solid var(--fg-accent-border); border-radius: 12px; padding: 12px 14px; margin-bottom: 12px; font-size: 12.75px; color: var(--fg-ink-2); line-height: 1.5; }

/* Responsive */
@media (max-width: 1024px) {
    .fg-sop-nav { grid-template-columns: repeat(3, minmax(0, 1fr)); }
    .fg-batch-kpis { grid-template-columns: repeat(2, minmax(0, 1fr)); }
}

@media (max-width: 768px) {
    .block-container, [data-testid="stMainBlockContainer"] { padding: 0.75rem 0.9rem 1.75rem !important; overflow-x: clip !important; }
    .st-key-fg-split-hero { padding: 20px 18px !important; border-radius: 18px !important; }
    div[data-testid="stHorizontalBlock"] { flex-direction: column !important; flex-wrap: nowrap !important; gap: 14px !important; width: 100% !important; max-width: 100% !important; }
    div[data-testid="stHorizontalBlock"] > div[data-testid="stColumn"] { width: 100% !important; flex: 1 1 100% !important; min-width: 0 !important; max-width: 100% !important; height: auto !important; }
    [class*="st-key-fg-footer-links-"] div[data-testid="stHorizontalBlock"] > div[data-testid="stColumn"]:first-child,
    [class*="st-key-fg-footer-links-"] div[data-testid="stHorizontalBlock"] > div[data-testid="stColumn"]:last-child { display: none !important; }
    /* Keep compact 3 sample chips in a tidy row on tablet/mobile */
    .st-key-fg-sample-row div[data-testid="stHorizontalBlock"] { flex-direction: row !important; gap: 8px !important; }
    .st-key-fg-sample-row div[data-testid="stHorizontalBlock"] > div[data-testid="stColumn"] { flex: 1 1 0% !important; width: auto !important; }
    .fg-export-sub { margin-bottom: 10px !important; }
    .fg-guide-card { height: auto !important; }
    .fg-brand-mark { width: 44px; height: 44px; flex: 0 0 44px; border-radius: 11px; }
    .fg-brand-title { font-size: 20px; }
    .fg-topbar-meta { display: none; }
    .fg-how-grid, .fg-chart-grid, .fg-hypo-grid, .fg-rejection-grid, .fg-meaning-grid { grid-template-columns: 1fr !important; }
    .fg-sop-nav { grid-template-columns: repeat(2, minmax(0, 1fr)); }
    .fg-cm-row-label { width: auto; font-size: 10.5px; }
    .fg-cm-num-good, .fg-cm-num-bad, .fg-cm-num-zero { font-size: 22px; }
    .fg-grouped-line { grid-template-columns: 76px 1fr 68px; font-size: 10.5px; }
}

@media (max-width: 480px) {
    .fg-live-scan { grid-template-columns: 1fr; justify-items: center; padding: 16px 14px; gap: 14px; }
    .fg-live-scan > div:last-child { width: 100%; }
    .block-container, [data-testid="stMainBlockContainer"] { padding: 0.6rem 0.65rem 1.5rem !important; max-width: 100vw !important; }
    .fg-topbar { padding: 12px 14px; border-radius: 16px; }
    .st-key-fg-split-hero { padding: 18px 14px !important; }
    .fg-hero-headline { font-size: 22px; }
    .fg-hero-lead { font-size: 13.5px; }
    .fg-step-arrow { display: none; }
    div[data-testid="stRadio"] > div[data-testid="stRadioGroup"],
    div[data-testid="stRadio"] div[role="radiogroup"] { display: grid !important; grid-template-columns: 0.94fr 1.22fr 0.84fr !important; gap: 4px !important; padding: 4px !important; width: 100% !important; max-width: 100% !important; }
    div[data-testid="stRadio"] label[data-testid="stRadioOption"],
    div[data-testid="stRadio"] label[data-baseweb="radio"] { flex-direction: column !important; justify-content: center !important; gap: 4px !important; padding: 8px 4px !important; min-width: 0 !important; min-height: 48px !important; width: 100% !important; overflow: visible !important; }
    div[data-testid="stRadio"] label p,
    div[data-testid="stRadio"] label span,
    div[data-testid="stRadio"] label div { font-size: 10.5px !important; white-space: normal !important; text-align: center !important; text-wrap: balance !important; line-height: 1.15 !important; word-break: normal !important; overflow-wrap: normal !important; max-width: 100% !important; }
    .fg-batch-kpis, .fg-sop-nav { grid-template-columns: 1fr !important; }
    .fg-verdict-hero { padding: 18px 16px; }
    .fg-verdict-hero-stat { width: 100%; }
    .fg-winner-banner { padding: 18px 16px; }
    .fg-winner-score-box { width: 100%; }
    .fg-rejection-card { padding: 18px 16px; }
    .fg-cm-table { border-spacing: 5px; font-size: 11px; }
    .fg-cm-cell-good, .fg-cm-cell-bad, .fg-cm-cell-zero { padding: 12px 6px; }
}

@media print {
    html, body, .stApp, [data-testid="stAppViewContainer"], [data-testid="stMain"] { background: #FFFFFF !important; overflow: visible !important; }
    .block-container, [data-testid="stMainBlockContainer"] { max-width: 100% !important; padding: 0 !important; }
    div[data-testid="stRadio"], .st-key-fg-export-bar, .fg-sop-nav, [class*="st-key-fg-footer-links-"], div[data-testid="stStatusWidget"], div[data-testid="stFileUploader"] { display: none !important; }
    .fg-topbar, .fg-sop-badge, .fg-winner-banner, .fg-bar-fill, .fg-cm-cell-good, .fg-cm-cell-bad { -webkit-print-color-adjust: exact !important; print-color-adjust: exact !important; }
    .fg-panel, .fg-chart-card, .fg-table-card, .fg-winner-banner, .fg-sop-header { break-inside: avoid !important; page-break-inside: avoid !important; box-shadow: none !important; }
}

@media (prefers-reduced-motion: reduce) {
    .fg-vf-beam, .fg-stage-active .fg-stage-dot, .fg-result-card, .fg-conf-fill, .fg-verdict-hero { animation: none !important; transition: none !important; }
}
</style>
"""
