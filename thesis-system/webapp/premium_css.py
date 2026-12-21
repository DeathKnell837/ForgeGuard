PREMIUM_CSS = """<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@500;600&display=swap');
/* ForgeGuard visual system — Hybrid Executive Forensics Workspace. Presentation only. */

:root {
    --fg-bg: #E9EFF8;
    --fg-surface: #FFFFFF;
    --fg-surface-muted: #F8FAFC;
    --fg-surface-subtle: #E2E9F5;
    --fg-border: #DCE4F0;
    --fg-border-strong: #C5D1E3;

    --fg-navy: #0B162C;
    --fg-navy-2: #12264A;
    --fg-navy-3: #1B3B73;

    --fg-ink: #0F172A;
    --fg-ink-2: #334155;
    --fg-muted: #475569;
    --fg-subtle: #64748B;

    --fg-accent: #1D4ED8;
    --fg-accent-hover: #1E40AF;
    --fg-accent-soft: #EFF6FF;
    --fg-accent-border: #BFDBFE;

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

    --fg-sans: "Plus Jakarta Sans", -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
    --fg-mono: "JetBrains Mono", ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;

    --fg-shadow-xs: 0 1px 2px rgba(15, 23, 42, 0.05);
    --fg-shadow-sm: 0 3px 10px rgba(15, 23, 42, 0.06), 0 1px 3px rgba(15, 23, 42, 0.04);
    --fg-shadow-md: 0 10px 26px rgba(15, 23, 42, 0.09), 0 3px 8px rgba(15, 23, 42, 0.04);

    --fg-r-sm: 8px;
    --fg-r-md: 12px;
    --fg-r-lg: 16px;
    --fg-r-pill: 999px;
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
        radial-gradient(ellipse 72% 45% at 14% 0%, rgba(29, 78, 216, 0.095), transparent),
        radial-gradient(ellipse 65% 45% at 88% 100%, rgba(14, 116, 144, 0.085), transparent) !important;
}

/* Hide Streamlit top chrome & unused sidebar */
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
div[data-testid="stSidebarCollapsedControl"] button,
[data-testid="collapsedControl"] {
    display: none !important;
    visibility: hidden !important;
}

/* Execution status indicator */
div[data-testid="stStatusWidget"] {
    display: inline-flex !important;
    visibility: visible !important;
    position: fixed !important;
    top: 14px !important;
    right: 18px !important;
    z-index: 999999 !important;
    background: rgba(255, 255, 255, 0.96) !important;
    border: 1px solid var(--fg-border) !important;
    border-radius: var(--fg-r-pill) !important;
    padding: 5px 14px !important;
    box-shadow: var(--fg-shadow-sm) !important;
    backdrop-filter: blur(8px) !important;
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

/* Main Layout Container */
.block-container,
[data-testid="stMainBlockContainer"] {
    max-width: 1160px !important;
    padding: 1.05rem 2rem 1.5rem !important;
    margin: 0 auto !important;
    overflow: visible !important;
    overflow-x: visible !important;
    overflow-y: visible !important;
}
.block-container img,
.block-container canvas,
.block-container svg {
    max-width: 100%;
}
div[data-testid="stElementContainer"],
div[data-testid="stMarkdownContainer"] {
    max-width: 100% !important;
}

/* Top Brand Hero Masthead (Deep Midnight-Sapphire Executive Banner) */
.fg-topbar {
    position: relative;
    background: linear-gradient(135deg, #091326 0%, #0F2347 52%, #173A75 100%);
    background-image:
        radial-gradient(ellipse 52% 95% at 8% 50%, rgba(56, 189, 248, 0.16), transparent),
        linear-gradient(135deg, #091326 0%, #0F2347 52%, #173A75 100%);
    border: 1px solid rgba(56, 189, 248, 0.25);
    border-radius: var(--fg-r-lg);
    padding: 16px 22px;
    margin-bottom: 14px;
    box-shadow: 0 12px 28px rgba(9, 19, 38, 0.16), 0 2px 6px rgba(9, 19, 38, 0.08);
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
    gap: 16px;
    min-width: 0;
    flex: 1 1 560px;
}
.fg-brand-mark {
    width: 68px;
    height: 68px;
    border-radius: 15px;
    background: #0A0E20;
    border: 1.5px solid rgba(56, 189, 248, 0.45);
    color: #7DD3FC;
    display: inline-flex;
    align-items: center;
    justify-content: center;
    flex: 0 0 68px;
    overflow: hidden;
    box-shadow: 0 8px 22px rgba(0, 125, 254, 0.28), inset 0 1px 0 rgba(255, 255, 255, 0.16);
}
.fg-brand-logo-img {
    width: 100%;
    height: 100%;
    object-fit: cover;
    display: block;
}
.fg-brand-mark svg {
    width: 34px;
    height: 34px;
}
.fg-brand-text {
    min-width: 0;
    flex: 1;
}
.fg-brand-title {
    font-family: var(--fg-sans);
    font-size: 29px;
    font-weight: 800;
    color: #FFFFFF;
    letter-spacing: -0.03em;
    line-height: 1.08;
}
.fg-topbar-badge {
    font-family: var(--fg-mono);
    font-size: 11px;
    font-weight: 700;
    color: #7DD3FC;
    background: rgba(56, 189, 248, 0.14);
    border: 1px solid rgba(125, 211, 252, 0.35);
    border-radius: var(--fg-r-pill);
    padding: 6px 14px;
    letter-spacing: 0.05em;
    text-transform: uppercase;
    white-space: nowrap;
    flex-shrink: 0;
}
.fg-topbar-subtitle {
    margin-top: 5px;
    font-size: 13px;
    font-weight: 500;
    color: #CBD5E1;
    line-height: 1.42;
    max-width: 74ch;
}

/* Segmented Top Navigation Switcher (st.radio horizontal) */
div[data-testid="stRadio"] {
    margin: 0 0 14px 0 !important;
}
div[data-testid="stRadio"] > div[data-testid="stRadioGroup"],
div[data-testid="stRadio"] div[role="radiogroup"] {
    display: inline-flex !important;
    flex-direction: row !important;
    flex-wrap: nowrap !important;
    align-items: center !important;
    gap: 5px !important;
    padding: 5px !important;
    background: var(--fg-surface) !important;
    border: 1px solid var(--fg-border-strong) !important;
    border-radius: 12px !important;
    box-shadow: var(--fg-shadow-sm) !important;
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
    box-sizing: border-box !important;
    margin: 0 !important;
    padding: 8px 18px !important;
    display: inline-flex !important;
    align-items: center !important;
    justify-content: center !important;
    gap: 8px !important;
    border: 1px solid transparent !important;
    border-radius: 8px !important;
    background: transparent !important;
    color: var(--fg-ink-2) !important;
    cursor: pointer !important;
    transition: background 180ms ease, color 180ms ease, border-color 180ms ease, box-shadow 180ms ease !important;
}
div[data-testid="stRadio"] label[data-testid="stRadioOption"]:hover,
div[data-testid="stRadio"] label[data-baseweb="radio"]:hover {
    background: var(--fg-accent-soft) !important;
    color: var(--fg-accent) !important;
}
div[data-testid="stRadio"] label[data-testid="stRadioOption"][aria-checked="true"],
div[data-testid="stRadio"] label[data-testid="stRadioOption"][data-selected="true"],
div[data-testid="stRadio"] label[data-testid="stRadioOption"]:has(input:checked),
div[data-testid="stRadio"] label[data-baseweb="radio"][aria-checked="true"],
div[data-testid="stRadio"] label[data-baseweb="radio"][data-selected="true"],
div[data-testid="stRadio"] label[data-baseweb="radio"]:has(input:checked) {
    background: linear-gradient(135deg, #1D4ED8 0%, #2563EB 100%) !important;
    border-color: #1D4ED8 !important;
    color: #FFFFFF !important;
    box-shadow: 0 4px 12px rgba(29, 78, 216, 0.28) !important;
}
div[data-testid="stRadio"] label[data-testid="stRadioOption"] [data-testid="stMarkdownContainer"] p,
div[data-testid="stRadio"] label[data-baseweb="radio"] p {
    margin: 0 !important;
    font-family: var(--fg-sans) !important;
    font-size: 13.5px !important;
    font-weight: 600 !important;
    color: var(--fg-ink-2) !important;
    white-space: nowrap !important;
    line-height: 1.25 !important;
}
div[data-testid="stRadio"] label[data-testid="stRadioOption"][aria-checked="true"] p,
div[data-testid="stRadio"] label[data-testid="stRadioOption"][data-selected="true"] p,
div[data-testid="stRadio"] label[data-testid="stRadioOption"]:has(input:checked) p,
div[data-testid="stRadio"] label[data-baseweb="radio"][aria-checked="true"] p,
div[data-testid="stRadio"] label[data-baseweb="radio"][data-selected="true"] p,
div[data-testid="stRadio"] label[data-baseweb="radio"]:has(input:checked) p {
    color: #FFFFFF !important;
    font-weight: 700 !important;
}
div[data-testid="stRadio"] label[data-testid="stRadioOption"]::before,
div[data-testid="stRadio"] label[data-baseweb="radio"]::before {
    content: "";
    width: 15px;
    height: 15px;
    flex: 0 0 15px;
    display: inline-block;
    background-color: var(--fg-muted);
    -webkit-mask-repeat: no-repeat;
    -webkit-mask-position: center;
    -webkit-mask-size: contain;
    mask-repeat: no-repeat;
    mask-position: center;
    mask-size: contain;
    -webkit-mask-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%23000' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M4 3h16v18l-3-2-2.5 2L12 19l-2.5 2L7 19l-3 2V3z'/%3E%3Cpath d='M8 8h8'/%3E%3Cpath d='M8 12h8'/%3E%3Cpath d='M8 16h5'/%3E%3C/svg%3E");
    mask-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%23000' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M4 3h16v18l-3-2-2.5 2L12 19l-2.5 2L7 19l-3 2V3z'/%3E%3Cpath d='M8 8h8'/%3E%3Cpath d='M8 12h8'/%3E%3Cpath d='M8 16h5'/%3E%3C/svg%3E");
    transition: background-color 180ms ease;
}
div[data-testid="stRadio"] label[data-testid="stRadioOption"]:nth-of-type(2)::before,
div[data-testid="stRadio"] label[data-baseweb="radio"]:nth-of-type(2)::before,
div[data-testid="stRadio"] [data-testid="stRadioGroup"] > :nth-child(2) label::before,
div[data-testid="stRadio"] div[role="radiogroup"] > :nth-child(2) label::before {
    -webkit-mask-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%23000' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M3 3v18h18'/%3E%3Crect x='7' y='10' width='3' height='7' rx='1'/%3E%3Crect x='12' y='6' width='3' height='11' rx='1'/%3E%3Crect x='17' y='13' width='3' height='4' rx='1'/%3E%3C/svg%3E");
    mask-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%23000' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M3 3v18h18'/%3E%3Crect x='7' y='10' width='3' height='7' rx='1'/%3E%3Crect x='12' y='6' width='3' height='11' rx='1'/%3E%3Crect x='17' y='13' width='3' height='4' rx='1'/%3E%3C/svg%3E");
}
div[data-testid="stRadio"] label[data-testid="stRadioOption"][aria-checked="true"]::before,
div[data-testid="stRadio"] label[data-testid="stRadioOption"][data-selected="true"]::before,
div[data-testid="stRadio"] label[data-testid="stRadioOption"]:has(input:checked)::before,
div[data-testid="stRadio"] label[data-baseweb="radio"][aria-checked="true"]::before,
div[data-testid="stRadio"] label[data-baseweb="radio"][data-selected="true"]::before,
div[data-testid="stRadio"] label[data-baseweb="radio"]:has(input:checked)::before {
    background-color: #FFFFFF !important;
}

/* File Uploader Card (Elevated sapphire-accent intake card) */
div[data-testid="stFileUploader"] {
    background: var(--fg-surface) !important;
    border: 1px solid var(--fg-border-strong) !important;
    border-top: 3px solid var(--fg-accent) !important;
    border-radius: var(--fg-r-lg) !important;
    padding: 16px 20px !important;
    box-shadow: var(--fg-shadow-md) !important;
}
div[data-testid="stFileUploader"] label[data-testid="stWidgetLabel"] p {
    color: var(--fg-ink) !important;
    font-family: var(--fg-sans) !important;
    font-size: 14.5px !important;
    font-weight: 700 !important;
    letter-spacing: -0.01em !important;
}
div[data-testid="stFileUploader"] section[data-testid="stFileUploaderDropzone"] {
    min-height: 92px !important;
    background: linear-gradient(180deg, #F0F6FF 0%, #F8FAFC 100%) !important;
    border: 1.5px dashed #93C5FD !important;
    border-radius: var(--fg-r-md) !important;
    padding: 13px 18px !important;
    box-sizing: border-box !important;
    display: flex !important;
    flex-direction: column !important;
    align-items: center !important;
    justify-content: center !important;
    gap: 8px !important;
    text-align: center !important;
    transition: border-color 180ms ease, background 180ms ease, box-shadow 180ms ease !important;
}
div[data-testid="stFileUploader"] section[data-testid="stFileUploaderDropzone"]:hover {
    border-color: var(--fg-accent) !important;
    background: linear-gradient(180deg, #E6F0FF 0%, #EFF6FF 100%) !important;
    box-shadow: 0 0 0 3px rgba(29, 78, 216, 0.10) !important;
}
div[data-testid="stFileUploader"] div[data-testid="stFileUploaderDropzoneInstructions"] span,
div[data-testid="stFileUploader"] div[data-testid="stFileUploaderDropzoneInstructions"] small {
    color: var(--fg-muted) !important;
    font-family: var(--fg-sans) !important;
}
div[data-testid="stFileUploader"] button[data-testid="stBaseButton-secondary"] {
    background: linear-gradient(135deg, #1D4ED8 0%, #2563EB 100%) !important;
    color: #FFFFFF !important;
    border: 1px solid #1D4ED8 !important;
    border-radius: var(--fg-r-sm) !important;
    min-height: 40px !important;
    padding: 0 20px !important;
    font-family: var(--fg-sans) !important;
    font-size: 13.5px !important;
    font-weight: 700 !important;
    box-shadow: 0 4px 12px rgba(29, 78, 216, 0.25) !important;
    transition: background 180ms ease, transform 180ms ease, box-shadow 180ms ease !important;
}
div[data-testid="stFileUploader"] button[data-testid="stBaseButton-secondary"]:hover {
    background: linear-gradient(135deg, #1E40AF 0%, #1D4ED8 100%) !important;
    border-color: #1E40AF !important;
    transform: translateY(-1px) !important;
}

/* Uploaded File Chip */
div[data-testid="stFileChip"] {
    background: var(--fg-surface) !important;
    border: 1px solid var(--fg-border) !important;
    border-radius: var(--fg-r-sm) !important;
    box-shadow: var(--fg-shadow-xs) !important;
    padding: 6px 12px !important;
    display: inline-flex !important;
    align-items: center !important;
    gap: 10px !important;
}
div[data-testid="stFileChip"] > div:first-child {
    background: var(--fg-accent-soft) !important;
    border: 1px solid var(--fg-accent-border) !important;
    border-radius: 6px !important;
    color: var(--fg-accent) !important;
    display: flex !important;
    align-items: center !important;
    justify-content: center !important;
    width: 32px !important;
    height: 32px !important;
}
div[data-testid="stFileChip"] > div:first-child svg {
    fill: var(--fg-accent) !important;
    color: var(--fg-accent) !important;
    width: 18px !important;
    height: 18px !important;
}
div[data-testid="stFileChipName"] {
    color: var(--fg-ink) !important;
    font-size: 13px !important;
    font-weight: 600 !important;
}
div[data-testid="stFileChip"] .stFileChipName + div,
div[data-testid="stFileChip"] > div:nth-child(2) > div:last-child {
    color: var(--fg-subtle) !important;
    font-family: var(--fg-mono) !important;
    font-size: 11px !important;
}
div[data-testid="stFileChip"] small button,
div[data-testid="stFileChipDeleteBtn"] button {
    background: transparent !important;
    border: none !important;
    color: var(--fg-subtle) !important;
}
div[data-testid="stFileChip"] small button svg,
div[data-testid="stFileChipDeleteBtn"] button svg {
    fill: var(--fg-subtle) !important;
}
div[data-testid="stFileChip"] small button:hover svg,
div[data-testid="stFileChipDeleteBtn"] button:hover svg {
    fill: var(--fg-forged) !important;
}

/* Scope Caption & Section Divider */
.fg-scope-note {
    text-align: center;
    font-size: 12px;
    color: var(--fg-subtle);
    margin: 6px 0 12px 0;
    line-height: 1.5;
}
.fg-divider-label {
    display: flex;
    align-items: center;
    gap: 14px;
    margin: 2px 0 10px 0;
}
.fg-divider-line {
    height: 1px;
    flex: 1;
    background: var(--fg-border);
}
.fg-divider-text {
    font-family: var(--fg-mono);
    font-size: 10.5px;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.12em;
    color: var(--fg-subtle);
    white-space: nowrap;
}

/* Unified Action & Sample Buttons */
div[data-testid="stButton"] button,
div[data-testid="stButton"] button[data-testid="stBaseButton-secondary"] {
    width: 100% !important;
    min-height: 44px !important;
    height: auto !important;
    background: var(--fg-surface) !important;
    border: 1px solid var(--fg-border-strong) !important;
    border-radius: 10px !important;
    color: var(--fg-ink) !important;
    font-family: var(--fg-sans) !important;
    font-size: 13.5px !important;
    font-weight: 600 !important;
    letter-spacing: -0.01em !important;
    padding: 10px 14px !important;
    box-shadow: var(--fg-shadow-xs) !important;
    transition: background 180ms ease, border-color 180ms ease, color 180ms ease, transform 180ms ease, box-shadow 180ms ease !important;
}
div[data-testid="stButton"] button:hover,
div[data-testid="stButton"] button[data-testid="stBaseButton-secondary"]:hover {
    background: var(--fg-accent-soft) !important;
    border-color: var(--fg-accent) !important;
    color: var(--fg-accent) !important;
    transform: translateY(-1px) !important;
    box-shadow: var(--fg-shadow-sm) !important;
}
div[data-testid="stButton"] button:focus-visible,
div[data-testid="stButton"] button[data-testid="stBaseButton-secondary"]:focus-visible {
    outline: none !important;
    border-color: var(--fg-accent) !important;
    box-shadow: 0 0 0 3px rgba(29, 78, 216, 0.16) !important;
}
div[data-testid="stButton"] button:active,
div[data-testid="stButton"] button[data-testid="stBaseButton-secondary"]:active {
    transform: translateY(0) !important;
}

/* Color-Coded 3-Column Benchmark Sample Buttons */
div[data-testid="stHorizontalBlock"]:has(> div[data-testid="stColumn"]:nth-child(3)) button,
div[data-testid="stHorizontalBlock"]:has(> div[data-testid="column"]:nth-child(3)) button {
    display: inline-flex !important;
    align-items: center !important;
    justify-content: center !important;
    gap: 8px !important;
}
div[data-testid="stHorizontalBlock"]:has(> div[data-testid="stColumn"]:nth-child(3)) button::before,
div[data-testid="stHorizontalBlock"]:has(> div[data-testid="column"]:nth-child(3)) button::before {
    content: "";
    width: 15px;
    height: 15px;
    flex: 0 0 15px;
    display: inline-block;
    -webkit-mask-repeat: no-repeat;
    -webkit-mask-position: center;
    -webkit-mask-size: contain;
    mask-repeat: no-repeat;
    mask-position: center;
    mask-size: contain;
}
div[data-testid="stHorizontalBlock"]:has(> div[data-testid="stColumn"]:nth-child(3)) > div[data-testid="stColumn"]:nth-child(1) button,
div[data-testid="stHorizontalBlock"]:has(> div[data-testid="column"]:nth-child(3)) > div[data-testid="column"]:nth-child(1) button {
    border-left: 4px solid #059669 !important;
    background: linear-gradient(135deg, #FFFFFF 0%, #F0FDF7 100%) !important;
}
div[data-testid="stHorizontalBlock"]:has(> div[data-testid="stColumn"]:nth-child(3)) > div[data-testid="stColumn"]:nth-child(1) button::before,
div[data-testid="stHorizontalBlock"]:has(> div[data-testid="column"]:nth-child(3)) > div[data-testid="column"]:nth-child(1) button::before {
    background-color: #059669;
    -webkit-mask-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%23000' stroke-width='2.2' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z'/%3E%3Cpath d='M9 12l2 2 4-4'/%3E%3C/svg%3E");
    mask-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%23000' stroke-width='2.2' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z'/%3E%3Cpath d='M9 12l2 2 4-4'/%3E%3C/svg%3E");
}
div[data-testid="stHorizontalBlock"]:has(> div[data-testid="stColumn"]:nth-child(3)) > div[data-testid="stColumn"]:nth-child(1) button:hover,
div[data-testid="stHorizontalBlock"]:has(> div[data-testid="column"]:nth-child(3)) > div[data-testid="column"]:nth-child(1) button:hover {
    background: #DCFCE7 !important;
    border-color: #059669 !important;
    color: #065F46 !important;
}
div[data-testid="stHorizontalBlock"]:has(> div[data-testid="stColumn"]:nth-child(3)) > div[data-testid="stColumn"]:nth-child(2) button,
div[data-testid="stHorizontalBlock"]:has(> div[data-testid="column"]:nth-child(3)) > div[data-testid="column"]:nth-child(2) button {
    border-left: 4px solid #DC2626 !important;
    background: linear-gradient(135deg, #FFFFFF 0%, #FFF5F6 100%) !important;
}
div[data-testid="stHorizontalBlock"]:has(> div[data-testid="stColumn"]:nth-child(3)) > div[data-testid="stColumn"]:nth-child(2) button::before,
div[data-testid="stHorizontalBlock"]:has(> div[data-testid="column"]:nth-child(3)) > div[data-testid="column"]:nth-child(2) button::before {
    background-color: #DC2626;
    -webkit-mask-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%23000' stroke-width='2.2' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M10.29 3.86L1.82 18a2 2 0 0 0 1.71 3h16.94a2 2 0 0 0 1.71-3L13.71 3.86a2 2 0 0 0-3.42 0z'/%3E%3Cline x1='12' y1='9' x2='12' y2='13'/%3E%3Cline x1='12' y1='17' x2='12.01' y2='17'/%3E%3C/svg%3E");
    mask-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%23000' stroke-width='2.2' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M10.29 3.86L1.82 18a2 2 0 0 0 1.71 3h16.94a2 2 0 0 0 1.71-3L13.71 3.86a2 2 0 0 0-3.42 0z'/%3E%3Cline x1='12' y1='9' x2='12' y2='13'/%3E%3Cline x1='12' y1='17' x2='12.01' y2='17'/%3E%3C/svg%3E");
}
div[data-testid="stHorizontalBlock"]:has(> div[data-testid="stColumn"]:nth-child(3)) > div[data-testid="stColumn"]:nth-child(2) button:hover,
div[data-testid="stHorizontalBlock"]:has(> div[data-testid="column"]:nth-child(3)) > div[data-testid="column"]:nth-child(2) button:hover {
    background: #FFE4E6 !important;
    border-color: #DC2626 !important;
    color: #9F1239 !important;
}
div[data-testid="stHorizontalBlock"]:has(> div[data-testid="stColumn"]:nth-child(3)) > div[data-testid="stColumn"]:nth-child(3) button,
div[data-testid="stHorizontalBlock"]:has(> div[data-testid="column"]:nth-child(3)) > div[data-testid="column"]:nth-child(3) button {
    border-left: 4px solid #4F46E5 !important;
    background: linear-gradient(135deg, #FFFFFF 0%, #F4F5FF 100%) !important;
}
div[data-testid="stHorizontalBlock"]:has(> div[data-testid="stColumn"]:nth-child(3)) > div[data-testid="stColumn"]:nth-child(3) button::before,
div[data-testid="stHorizontalBlock"]:has(> div[data-testid="column"]:nth-child(3)) > div[data-testid="column"]:nth-child(3) button::before {
    background-color: #4F46E5;
    -webkit-mask-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%23000' stroke-width='2.2' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpolygon points='12 2 2 7 12 12 22 7 12 2'/%3E%3Cpolyline points='2 17 12 22 22 17'/%3E%3Cpolyline points='2 12 12 17 22 12'/%3E%3C/svg%3E");
    mask-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%23000' stroke-width='2.2' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpolygon points='12 2 2 7 12 12 22 7 12 2'/%3E%3Cpolyline points='2 17 12 22 22 17'/%3E%3Cpolyline points='2 12 12 17 22 12'/%3E%3C/svg%3E");
}
div[data-testid="stHorizontalBlock"]:has(> div[data-testid="stColumn"]:nth-child(3)) > div[data-testid="stColumn"]:nth-child(3) button:hover,
div[data-testid="stHorizontalBlock"]:has(> div[data-testid="column"]:nth-child(3)) > div[data-testid="column"]:nth-child(3) button:hover {
    background: #E0E7FF !important;
    border-color: #4F46E5 !important;
    color: #3730A3 !important;
}

/* Active Sample / Upload Banner */
.fg-sample-banner {
    display: flex;
    align-items: center;
    min-height: 44px;
    box-sizing: border-box;
    padding: 10px 16px;
    background: var(--fg-accent-soft);
    border: 1px solid var(--fg-accent-border);
    border-left: 4px solid var(--fg-accent);
    border-radius: var(--fg-r-sm);
    margin: 0 0 12px 0;
    font-size: 13px;
    color: var(--fg-ink);
    box-shadow: var(--fg-shadow-xs);
    word-break: break-word;
}
.fg-sample-banner-upload {
    border-left-color: var(--fg-info);
    background: var(--fg-info-bg);
    border-color: var(--fg-info-border);
}

/* Advisory Notice */
.fg-advisory {
    background: var(--fg-warning-bg);
    border: 1px solid var(--fg-warning-border);
    border-left: 4px solid var(--fg-warning);
    border-radius: var(--fg-r-sm);
    padding: 12px 16px;
    margin: 12px 0 18px 0;
    box-shadow: var(--fg-shadow-xs);
}
.fg-advisory-inner {
    display: flex;
    align-items: center;
    gap: 12px;
    flex-wrap: wrap;
}
.fg-advisory-tag {
    display: inline-block;
    padding: 3px 8px;
    background: #FEF3C7;
    border: 1px solid #FCD34D;
    border-radius: 5px;
    font-family: var(--fg-mono);
    font-size: 10.5px;
    font-weight: 700;
    letter-spacing: 0.06em;
    color: var(--fg-warning);
    text-transform: uppercase;
    white-space: nowrap;
}
.fg-advisory-text {
    color: #78350F;
    font-size: 12.5px;
    line-height: 1.5;
    font-weight: 500;
}

/* Splash Loader (Light Fintech) */
.fg-splash-overlay {
    position: fixed;
    inset: 0;
    width: 100vw;
    height: 100vh;
    background: rgba(245, 247, 251, 0.96);
    backdrop-filter: blur(8px);
    display: flex;
    align-items: center;
    justify-content: center;
    z-index: 9999999;
}
.fg-splash-card {
    background: var(--fg-surface);
    border: 1px solid var(--fg-border);
    border-radius: var(--fg-r-lg);
    padding: 36px 40px;
    width: min(460px, 90vw);
    text-align: center;
    box-shadow: var(--fg-shadow-md);
}
.fg-splash-icon-wrapper {
    position: relative;
    width: 52px;
    height: 52px;
    margin: 0 auto 18px;
    display: flex;
    align-items: center;
    justify-content: center;
}
.fg-splash-spinner {
    position: absolute;
    inset: 0;
    border-radius: 50%;
    border: 3px solid var(--fg-accent-soft);
    border-top-color: var(--fg-accent);
    border-right-color: var(--fg-accent);
    animation: fg-splash-spin 0.9s linear infinite;
}
.fg-splash-core-dot {
    width: 10px;
    height: 10px;
    background: var(--fg-accent);
    border-radius: 50%;
}
@keyframes fg-splash-spin {
    from { transform: rotate(0deg); }
    to { transform: rotate(360deg); }
}
.fg-splash-brand {
    font-family: var(--fg-mono);
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 0.16em;
    color: var(--fg-accent);
    text-transform: uppercase;
    margin-bottom: 6px;
}
.fg-splash-title {
    font-family: var(--fg-sans);
    font-size: 19px;
    font-weight: 700;
    color: var(--fg-ink);
    margin-bottom: 20px;
    letter-spacing: -0.02em;
}
.fg-splash-track {
    width: 100%;
    height: 4px;
    background: var(--fg-surface-subtle);
    border-radius: var(--fg-r-pill);
    overflow: hidden;
    position: relative;
    margin-bottom: 16px;
}
.fg-splash-bar {
    position: absolute;
    top: 0;
    bottom: 0;
    width: 45%;
    background: linear-gradient(90deg, var(--fg-accent), #3B82F6);
    border-radius: var(--fg-r-pill);
    animation: fg-splash-sweep 1.2s ease-in-out infinite;
}
@keyframes fg-splash-sweep {
    0% { left: -45%; }
    50% { left: 45%; }
    100% { left: 100%; }
}
.fg-splash-status {
    font-family: var(--fg-mono);
    font-size: 12px;
    font-weight: 600;
    color: var(--fg-ink-2);
    margin-bottom: 6px;
}
.fg-splash-status span { color: var(--fg-accent); }
.fg-splash-sub {
    font-family: var(--fg-sans);
    font-size: 12.5px;
    color: var(--fg-subtle);
    line-height: 1.5;
}

/* Inline Analysis Spinner */
div[data-testid="stSpinner"] {
    background: var(--fg-surface) !important;
    border: 1px solid var(--fg-border) !important;
    border-left: 4px solid var(--fg-accent) !important;
    border-radius: var(--fg-r-md) !important;
    padding: 14px 18px !important;
    margin: 12px 0 18px 0 !important;
    box-shadow: var(--fg-shadow-sm) !important;
    position: relative !important;
    overflow: hidden !important;
}
div[data-testid="stSpinner"] > div {
    display: flex !important;
    align-items: center !important;
    gap: 12px !important;
}
div[data-testid="stSpinner"] > div > i {
    border-color: var(--fg-accent-soft) !important;
    border-top-color: var(--fg-accent) !important;
    width: 20px !important;
    height: 20px !important;
    min-width: 20px !important;
}
div[data-testid="stSpinner"] > div > span {
    color: var(--fg-ink) !important;
    font-family: var(--fg-sans) !important;
    font-size: 13.5px !important;
    font-weight: 600 !important;
}

/* Receipt Inspector Tabs (VirusTotal / Sightengine crisp underline tabs) */
div[data-testid="stTabs"] button[data-baseweb="tab"] {
    background: transparent !important;
    color: var(--fg-muted) !important;
    font-family: var(--fg-sans) !important;
    font-size: 13px !important;
    font-weight: 600 !important;
    min-height: 42px !important;
    padding: 8px 12px !important;
    border-radius: 6px 6px 0 0 !important;
    transition: color 180ms ease, background 180ms ease !important;
}
div[data-testid="stTabs"] button[data-baseweb="tab"]:hover {
    color: var(--fg-ink) !important;
    background: rgba(29, 78, 216, 0.04) !important;
}
div[data-testid="stTabs"] button[data-baseweb="tab"][aria-selected="true"] {
    color: var(--fg-accent) !important;
    font-weight: 700 !important;
}
div[data-testid="stTabs"] div[data-baseweb="tab-border"] {
    background-color: var(--fg-border) !important;
}
div[data-testid="stTabs"] div[data-baseweb="tab-highlight"] {
    background-color: var(--fg-accent) !important;
    height: 2px !important;
}

/* Receipt Exhibit Image Mat */
div[data-testid="stImage"] {
    padding: 12px !important;
    margin-bottom: 10px !important;
    border: 1px solid var(--fg-border) !important;
    border-radius: var(--fg-r-md) !important;
    background: var(--fg-surface) !important;
    box-shadow: var(--fg-shadow-sm) !important;
}
div[data-testid="stImage"] img {
    border-radius: 7px !important;
    width: 100% !important;
}
div[data-testid="stImage"] button,
div[data-testid="stImageToolbar"],
div[data-testid="stElementToolbar"] {
    display: none !important;
}

.fg-img-caption {
    font-size: 12px;
    color: var(--fg-subtle);
    margin-top: 2px;
    margin-bottom: 8px;
    text-align: center;
}
.fg-exhibit-meta {
    font-family: var(--fg-mono);
    font-size: 11px;
    color: var(--fg-muted);
    margin-top: 10px;
    line-height: 1.6;
    background: var(--fg-surface);
    padding: 10px 14px;
    border-radius: var(--fg-r-sm);
    border: 1px solid var(--fg-border);
    box-shadow: var(--fg-shadow-xs);
}

/* CNN Result Verdict Cards (Tinted semantic cards + gradient confidence bar) */
.fg-result-card {
    background: var(--fg-surface);
    border: 1px solid var(--fg-border-strong);
    border-left-width: 5px;
    border-radius: var(--fg-r-md);
    padding: 18px 20px;
    margin-bottom: 14px;
    box-shadow: var(--fg-shadow-sm);
    transition: transform 180ms ease, box-shadow 180ms ease, border-color 180ms ease;
    animation: fg-enter 320ms cubic-bezier(0.2, 0.8, 0.2, 1) both;
}
.fg-result-card:hover {
    transform: translateY(-1px);
    box-shadow: var(--fg-shadow-md);
}
.fg-verdict-authentic {
    border-left-color: var(--fg-authentic);
    background: linear-gradient(135deg, #FFFFFF 0%, #F0FDF7 100%);
}
.fg-verdict-forged {
    border-left-color: var(--fg-forged);
    background: linear-gradient(135deg, #FFFFFF 0%, #FFF3F5 100%);
}
.fg-result-head {
    display: flex;
    justify-content: space-between;
    align-items: flex-start;
    gap: 14px;
}
.fg-model-name {
    color: var(--fg-ink);
    font-size: 17px;
    font-weight: 700;
    letter-spacing: -0.02em;
    line-height: 1.25;
}
.fg-model-badge {
    display: inline-block;
    margin-top: 5px;
    padding: 3px 8px;
    font-size: 11.5px;
    font-weight: 500;
    color: var(--fg-muted);
    background: var(--fg-surface-muted);
    border: 1px solid var(--fg-border);
    border-radius: 6px;
}
.fg-result-score-col {
    text-align: right;
    flex-shrink: 0;
}
.fg-verdict-pill {
    display: inline-block;
    padding: 4px 10px;
    border: 1px solid;
    border-radius: var(--fg-r-pill);
    font-family: var(--fg-mono);
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 0.06em;
    text-transform: uppercase;
}
.fg-verdict-pill-authentic {
    color: var(--fg-authentic);
    background: var(--fg-authentic-bg);
    border-color: var(--fg-authentic-border);
}
.fg-verdict-pill-forged {
    color: var(--fg-forged);
    background: var(--fg-forged-bg);
    border-color: var(--fg-forged-border);
}
.fg-confidence {
    font-family: var(--fg-mono);
    font-size: 26px;
    font-weight: 700;
    letter-spacing: -0.03em;
    line-height: 1.15;
    margin-top: 6px;
    font-variant-numeric: tabular-nums;
}
.fg-conf-authentic { color: var(--fg-authentic); }
.fg-conf-forged { color: var(--fg-forged); }

.fg-conf-track {
    width: 100%;
    height: 8px;
    background: var(--fg-surface-subtle);
    border-radius: var(--fg-r-pill);
    overflow: hidden;
    margin: 12px 0 11px 0;
}
.fg-conf-fill {
    height: 100%;
    border-radius: var(--fg-r-pill);
    transform-origin: left;
    animation: fg-bar-grow 500ms cubic-bezier(0.2, 0.8, 0.2, 1) both;
}
.fg-conf-fill-authentic { background: linear-gradient(90deg, #059669, #10B981); }
.fg-conf-fill-forged { background: linear-gradient(90deg, #BE123C, #F43F5E); }

.fg-result-meta-row {
    display: flex;
    justify-content: space-between;
    align-items: center;
    flex-wrap: wrap;
    gap: 8px;
    padding-top: 9px;
    border-top: 1px solid var(--fg-border);
    font-family: var(--fg-mono);
    font-size: 11px;
    color: var(--fg-subtle);
}
.fg-meta-accent-lat { color: var(--fg-info); font-weight: 600; }
.fg-meta-accent-mem { color: var(--fg-accent); font-weight: 600; }

/* Section Headers & Panels */
.fg-section-gap {
    margin-top: 32px;
    margin-bottom: 14px;
}
.fg-section-title {
    color: var(--fg-ink);
    font-size: 15px;
    font-weight: 700;
    letter-spacing: -0.015em;
    display: flex;
    align-items: center;
    gap: 8px;
}
.fg-section-title::before {
    content: "";
    display: inline-block;
    width: 7px;
    height: 7px;
    border-radius: 50%;
    background: var(--fg-accent);
    flex-shrink: 0;
}
.fg-subhead-kicker {
    margin-top: 28px;
    margin-bottom: 12px;
    font-size: 12px;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    color: var(--fg-muted);
}

/* Tri-Spectral Gallery Headers */
.fg-tri-header {
    background: var(--fg-surface);
    border: 1px solid var(--fg-border);
    border-top-width: 3px;
    border-radius: var(--fg-r-sm);
    padding: 10px 14px;
    margin-bottom: 8px;
    min-height: 54px;
    box-shadow: var(--fg-shadow-xs);
}
.fg-tri-orig { border-top-color: var(--fg-subtle); }
.fg-tri-ela { border-top-color: var(--fg-accent); }
.fg-tri-heat { border-top-color: var(--fg-info); }
.fg-tri-title {
    font-size: 13px;
    font-weight: 700;
    color: var(--fg-ink);
}
.fg-tri-sub {
    font-size: 11px;
    color: var(--fg-subtle);
    margin-top: 2px;
}

/* Generic Elevated Card Panels */
.fg-panel {
    margin-top: 24px;
    background: var(--fg-surface);
    border: 1px solid var(--fg-border);
    border-radius: var(--fg-r-md);
    padding: 20px 22px;
    box-shadow: var(--fg-shadow-sm);
}
.fg-panel-header {
    display: flex;
    justify-content: space-between;
    align-items: flex-start;
    flex-wrap: wrap;
    gap: 10px;
    margin-bottom: 16px;
}
.fg-panel-title {
    font-size: 15px;
    font-weight: 700;
    color: var(--fg-ink);
    letter-spacing: -0.015em;
}
.fg-panel-subtitle {
    font-size: 12.5px;
    color: var(--fg-muted);
    margin-top: 2px;
    line-height: 1.45;
}

/* How the AI Analyzes Grid */
.fg-how-grid {
    display: grid;
    grid-template-columns: repeat(3, minmax(0, 1fr));
    gap: 14px;
    font-size: 12.5px;
    line-height: 1.6;
    color: var(--fg-ink-2);
}
.fg-how-step {
    background: var(--fg-surface-muted);
    border: 1px solid var(--fg-border);
    border-radius: var(--fg-r-sm);
    padding: 14px 16px;
}
.fg-how-step-title {
    font-weight: 700;
    font-size: 13px;
    margin-bottom: 6px;
}
.fg-how-ela { color: var(--fg-accent); }
.fg-how-heat { color: var(--fg-info); }
.fg-how-cnn { color: var(--fg-warning); }

/* Empty State Readiness Card (Sapphire-accent executive card) */
.fg-ready-card {
    margin-top: 12px;
    padding: 18px 22px;
    background: linear-gradient(135deg, #FFFFFF 0%, #F1F6FF 100%);
    border: 1px solid var(--fg-border-strong);
    border-left: 4px solid var(--fg-accent);
    border-radius: var(--fg-r-md);
    text-align: center;
    box-shadow: var(--fg-shadow-sm);
}
.fg-ready-title {
    font-size: 15px;
    font-weight: 700;
    color: var(--fg-ink);
    letter-spacing: -0.015em;
    margin-bottom: 5px;
}
.fg-ready-desc {
    font-size: 13px;
    color: var(--fg-muted);
    max-width: 520px;
    margin: 0 auto 14px auto;
    line-height: 1.5;
}
.fg-spec-row {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    gap: 8px;
    flex-wrap: wrap;
}
.fg-spec-chip {
    padding: 5px 12px;
    background: var(--fg-surface-muted);
    border: 1px solid var(--fg-border);
    border-radius: 7px;
    font-family: var(--fg-mono);
    font-size: 11px;
    font-weight: 600;
    color: var(--fg-ink-2);
}
.fg-spec-chip-blue {
    background: var(--fg-accent-soft);
    border-color: var(--fg-accent-border);
    color: var(--fg-accent);
}
.fg-spec-chip-teal {
    background: var(--fg-info-bg);
    border-color: var(--fg-info-border);
    color: var(--fg-info);
}
.fg-spec-chip-navy {
    background: #0F172A;
    border-color: #1E293B;
    color: #F8FAFC;
}

/* Charts & Analytics (Model Comparison) */
.fg-chart-card {
    background: var(--fg-surface);
    border: 1px solid var(--fg-border);
    border-radius: var(--fg-r-md);
    padding: 22px 24px;
    box-shadow: var(--fg-shadow-sm);
    animation: fg-enter 350ms cubic-bezier(0.2, 0.8, 0.2, 1) both;
}
.fg-chart-legend {
    display: flex;
    align-items: center;
    flex-wrap: wrap;
    gap: 14px;
    font-family: var(--fg-mono);
    font-size: 11px;
    color: var(--fg-muted);
}
.fg-signal-key {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    color: var(--fg-muted);
    white-space: nowrap;
}
.fg-signal-key > span {
    width: 9px;
    height: 9px;
    border-radius: 2px;
    display: inline-block;
}
.fg-signal-key-accuracy > span { background: var(--fg-accent); }
.fg-signal-key-fast > span { background: var(--fg-authentic); }
.fg-signal-key-mid > span { background: var(--fg-info); }
.fg-signal-key-slow > span { background: #D97706; }

.fg-chart-grid {
    display: grid;
    grid-template-columns: repeat(2, minmax(0, 1fr));
    gap: 18px;
    align-items: stretch;
}
.fg-chart-subpanel {
    background: var(--fg-surface-muted);
    border: 1px solid var(--fg-border);
    border-top: 3px solid var(--fg-accent);
    border-radius: var(--fg-r-sm);
    padding: 18px;
    display: flex;
    flex-direction: column;
}
.fg-chart-subpanel:nth-child(2) {
    border-top-color: var(--fg-authentic);
}
.fg-chart-title {
    color: var(--fg-ink);
    font-size: 13.5px;
    font-weight: 700;
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 10px;
    margin-bottom: 14px;
}
.fg-chart-hint-acc {
    font-family: var(--fg-mono);
    font-size: 11px;
    font-weight: 600;
    color: var(--fg-accent);
}
.fg-chart-hint-lat {
    font-family: var(--fg-mono);
    font-size: 11px;
    font-weight: 600;
    color: var(--fg-authentic);
}
.fg-bar-row { margin-bottom: 13px; }
.fg-bar-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 12px;
    margin-bottom: 6px;
    font-size: 12.5px;
}
.fg-bar-label {
    color: var(--fg-ink);
    font-weight: 600;
}
.fg-bar-val {
    font-family: var(--fg-mono);
    font-weight: 700;
    white-space: nowrap;
    font-variant-numeric: tabular-nums;
}
.fg-bar-sd {
    font-size: 10.5px;
    font-weight: 500;
    color: var(--fg-subtle);
}
.fg-bar-track {
    height: 8px;
    background: var(--fg-border);
    border-radius: var(--fg-r-pill);
    overflow: hidden;
}
.fg-bar-fill {
    display: block;
    height: 100%;
    border-radius: var(--fg-r-pill);
    transform-origin: left;
    animation: fg-bar-grow 600ms cubic-bezier(0.2, 0.8, 0.2, 1) both;
}
.fg-fill-acc { background: linear-gradient(90deg, #1D4ED8, #3B82F6); }
.fg-fill-acc-mid { background: linear-gradient(90deg, #2563EB, #60A5FA); }
.fg-fill-acc-low { background: #94A3B8; }
.fg-fill-fast { background: linear-gradient(90deg, #059669, #10B981); }
.fg-fill-mid { background: linear-gradient(90deg, #0E7490, #06B6D4); }
.fg-fill-slow { background: linear-gradient(90deg, #D97706, #F59E0B); }

.fg-val-acc { color: var(--fg-accent); }
.fg-val-fast { color: var(--fg-authentic); }
.fg-val-mid { color: var(--fg-info); }
.fg-val-slow { color: var(--fg-warning); }

.fg-chart-insight {
    margin-top: auto;
    padding-top: 12px;
    border-top: 1px solid var(--fg-border);
    font-size: 12px;
    line-height: 1.5;
    color: var(--fg-muted);
}

/* Publication-Grade Horizontal-Rule Tables */
.fg-table-card {
    width: 100%;
    max-width: 100%;
    border-radius: var(--fg-r-md);
    border: 1px solid var(--fg-border);
    background: var(--fg-surface);
    box-shadow: var(--fg-shadow-sm);
    margin-bottom: 22px;
    overflow: hidden;
}
.fg-table-card-head {
    padding: 16px 20px 14px 20px;
    border-bottom: 1px solid var(--fg-border);
    display: flex;
    justify-content: space-between;
    align-items: center;
    flex-wrap: wrap;
    gap: 10px;
}
.fg-records-count {
    font-family: var(--fg-mono);
    font-size: 11px;
    font-weight: 600;
    color: var(--fg-muted);
    background: var(--fg-surface-muted);
    padding: 4px 10px;
    border-radius: var(--fg-r-pill);
    border: 1px solid var(--fg-border);
}
.fg-table-scroll {
    width: 100%;
    max-width: 100%;
    overflow-x: auto;
    -webkit-overflow-scrolling: touch;
}
.fg-metrics-table {
    width: 100%;
    border-collapse: collapse;
    border-spacing: 0;
    background: transparent;
    margin: 0;
}
.fg-metrics-table thead tr {
    background: linear-gradient(135deg, #0F172A 0%, #1E293B 100%) !important;
}
.fg-metrics-table th {
    padding: 12px 10px;
    color: #F1F5F9 !important;
    font-family: var(--fg-sans);
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 0.02em;
    border-top: none !important;
    border-left: none !important;
    border-right: none !important;
    border-bottom: 1px solid #334155 !important;
    white-space: normal;
    line-height: 1.25;
    vertical-align: middle;
    text-align: center;
}
.fg-metrics-table td {
    padding: 11px 10px;
    color: var(--fg-ink-2);
    border-top: none !important;
    border-left: none !important;
    border-right: none !important;
    border-bottom: 1px solid var(--fg-border) !important;
    font-family: var(--fg-mono);
    font-size: 12px;
    white-space: nowrap;
    vertical-align: middle;
    text-align: center;
    font-variant-numeric: tabular-nums;
    transition: background-color 140ms ease;
}
.fg-metrics-table td.arch-cell {
    color: var(--fg-ink);
    font-family: var(--fg-sans);
    font-weight: 700;
    font-size: 13px;
    white-space: normal;
}
.fg-metrics-table td.fg-cond-cell {
    font-family: var(--fg-sans);
    font-size: 12px;
    font-weight: 600;
    color: var(--fg-muted);
}
.fg-metrics-table tbody tr.fg-model-start td {
    border-top: 2px solid var(--fg-border-strong);
}
.fg-metrics-table tbody tr.fg-model-start:first-child td {
    border-top: 0;
}
.fg-metrics-table tbody tr:nth-child(even) td {
    background: #F8FAFC;
}
.fg-metrics-table tbody tr:hover td {
    background: var(--fg-accent-soft) !important;
}
.fg-metrics-table tbody tr:last-child td {
    border-bottom: none;
}
.fg-std {
    display: block;
    font-size: 10px;
    color: var(--fg-subtle);
    font-weight: 500;
    margin-top: 2px;
    line-height: 1.1;
}
.fg-metric-top {
    color: var(--fg-accent);
    background: var(--fg-accent-soft);
    border: 1px solid var(--fg-accent-border);
    border-radius: 5px;
    padding: 2px 7px;
    font-weight: 700;
    display: inline-block;
}
.fg-metric-fast {
    color: var(--fg-authentic);
    background: var(--fg-authentic-bg);
    border: 1px solid var(--fg-authentic-border);
    border-radius: 5px;
    padding: 2px 7px;
    font-weight: 700;
    display: inline-block;
}
.fg-metric-slow {
    color: var(--fg-warning);
    background: var(--fg-warning-bg);
    border: 1px solid var(--fg-warning-border);
    border-radius: 5px;
    padding: 2px 7px;
    font-weight: 700;
    display: inline-block;
}
.fg-delta-pos {
    color: var(--fg-authentic);
    font-weight: 700;
}
.fg-delta-zero {
    color: var(--fg-subtle);
}
.fg-comp-score {
    font-weight: 700;
    color: var(--fg-accent);
}

/* Logs & Records Table */
.fg-log-table {
    width: 100%;
    border-collapse: collapse;
    text-align: left;
}
.fg-log-table thead tr {
    background: linear-gradient(135deg, #0F172A 0%, #1E293B 100%) !important;
    border-bottom: 1px solid #334155 !important;
}
.fg-log-table th {
    padding: 11px 14px;
    font-family: var(--fg-mono);
    font-size: 10.5px;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    color: #F1F5F9 !important;
    white-space: nowrap;
    border-top: none !important;
    border-left: none !important;
    border-right: none !important;
    border-bottom: 1px solid #334155 !important;
}
.fg-log-table td {
    padding: 10px 14px;
    border-top: none !important;
    border-left: none !important;
    border-right: none !important;
    border-bottom: 1px solid var(--fg-border) !important;
    font-family: var(--fg-mono);
    font-size: 12px;
    color: var(--fg-ink-2);
    white-space: nowrap;
}
.fg-log-table tbody tr:nth-child(even) td {
    background: #F8FAFC;
}
.fg-log-table tbody tr:hover td {
    background: var(--fg-accent-soft) !important;
}
.fg-log-table tbody tr:last-child td {
    border-bottom: none;
}
.fg-log-arch { font-family: var(--fg-sans) !important; font-weight: 700; color: var(--fg-ink) !important; }
.fg-verdict-text-authentic { color: var(--fg-authentic) !important; font-weight: 700; }
.fg-verdict-text-forged { color: var(--fg-forged) !important; font-weight: 700; }
.fg-log-lat { color: var(--fg-info) !important; font-weight: 600; }
.fg-log-mem { color: var(--fg-accent) !important; font-weight: 600; }

/* Dataset Composition Summary Rows */
.fg-sub-note {
    display: block;
    font-family: var(--fg-sans);
    font-size: 10.5px;
    font-weight: 500;
    color: var(--fg-subtle);
    margin-top: 2px;
}
.fg-subtotal-row td {
    background: var(--fg-surface-muted);
    border-top: 1px solid var(--fg-border-strong);
    font-weight: 700;
    color: var(--fg-ink);
}
.fg-holdout-row td {
    background: var(--fg-surface);
    color: var(--fg-muted);
}
.fg-total-row td {
    background: var(--fg-accent-soft);
    border-top: 2px solid var(--fg-accent-border);
    font-weight: 700;
    color: var(--fg-accent);
}

/* Metric Interpretation Guide Expander */
div[data-testid="stExpander"] {
    background-color: var(--fg-surface) !important;
    border: 1px solid var(--fg-border) !important;
    border-radius: var(--fg-r-md) !important;
    box-shadow: var(--fg-shadow-xs) !important;
    margin: 8px 0 24px 0 !important;
    overflow: hidden !important;
}
div[data-testid="stExpander"] details {
    border: none !important;
    background: transparent !important;
}
div[data-testid="stExpander"] summary {
    background: var(--fg-surface-muted) !important;
    padding: 12px 16px !important;
    color: var(--fg-ink) !important;
    font-family: var(--fg-sans) !important;
    font-size: 13px !important;
    font-weight: 700 !important;
    border-bottom: 1px solid var(--fg-border) !important;
    transition: background 180ms ease, color 180ms ease !important;
}
div[data-testid="stExpander"] details:not([open]) summary {
    border-bottom: none !important;
}
div[data-testid="stExpander"] summary p {
    font-size: 13px !important;
    font-weight: 700 !important;
    color: var(--fg-ink) !important;
    margin: 0 !important;
}
div[data-testid="stExpander"] summary:hover,
div[data-testid="stExpander"] summary:hover p {
    color: var(--fg-accent) !important;
    background: var(--fg-accent-soft) !important;
}
div[data-testid="stExpander"] summary svg {
    color: var(--fg-accent) !important;
    fill: var(--fg-accent) !important;
}
div[data-testid="stExpander"] [data-testid="stExpanderDetails"] {
    padding: 16px 18px !important;
    background-color: var(--fg-surface) !important;
}

.fg-guide-metrics-grid {
    display: grid;
    grid-template-columns: repeat(3, minmax(0, 1fr));
    gap: 12px;
    font-size: 12.5px;
    line-height: 1.55;
    color: var(--fg-ink-2);
}
.fg-guide-item {
    background: var(--fg-surface-muted);
    border: 1px solid var(--fg-border);
    border-radius: var(--fg-r-sm);
    padding: 12px 14px;
    box-sizing: border-box;
}
.fg-guide-foot {
    margin-top: 12px;
    font-size: 12px;
    color: var(--fg-muted);
    border-top: 1px solid var(--fg-border);
    padding-top: 10px;
}

/* Selectbox Controls */
div[data-testid="stSelectbox"] {
    max-width: 100% !important;
}
div[data-testid="stSelectbox"] label p {
    color: var(--fg-ink) !important;
    font-family: var(--fg-sans) !important;
    font-size: 13px !important;
    font-weight: 600 !important;
}
div[data-testid="stSelectbox"] > div > div {
    min-height: 44px !important;
    background: var(--fg-surface) !important;
    border-color: var(--fg-border-strong) !important;
    border-radius: var(--fg-r-sm) !important;
    color: var(--fg-ink) !important;
    font-family: var(--fg-sans) !important;
    box-shadow: var(--fg-shadow-xs) !important;
}
div[data-testid="stSelectbox"] > div > div:hover,
div[data-testid="stSelectbox"] > div > div:focus-within {
    border-color: var(--fg-accent) !important;
    box-shadow: 0 0 0 3px rgba(29, 78, 216, 0.12) !important;
}
div[data-testid="stSelectbox"] svg {
    fill: var(--fg-accent) !important;
}
ul[data-testid="stSelectboxOptionsList"],
div[data-baseweb="popover"] > div,
div[data-baseweb="menu"] {
    background: var(--fg-surface) !important;
    border: 1px solid var(--fg-border) !important;
    box-shadow: var(--fg-shadow-md) !important;
}
li[role="option"] {
    color: var(--fg-ink) !important;
    font-family: var(--fg-sans) !important;
}
li[role="option"]:hover,
li[role="option"][aria-selected="true"] {
    background: var(--fg-accent-soft) !important;
    color: var(--fg-accent) !important;
}

/* Confusion Matrix */
.fg-threshold-pill {
    font-family: var(--fg-mono);
    font-size: 11.5px;
    font-weight: 600;
    color: var(--fg-accent);
    background: var(--fg-accent-soft);
    border: 1px solid var(--fg-accent-border);
    border-radius: var(--fg-r-pill);
    padding: 5px 12px;
    white-space: nowrap;
}
.fg-cm-table {
    width: 100%;
    border-collapse: separate;
    border-spacing: 8px;
    text-align: center;
    table-layout: fixed;
}
.fg-cm-th {
    padding: 8px 6px;
    font-size: 11px;
    font-weight: 700;
    color: var(--fg-muted);
    text-transform: uppercase;
    letter-spacing: 0.05em;
}
.fg-cm-row-label {
    padding: 10px 10px;
    font-size: 11.5px;
    font-weight: 700;
    color: var(--fg-muted);
    text-align: right;
    text-transform: uppercase;
    letter-spacing: 0.04em;
    width: 24%;
}
.fg-cm-table th,
.fg-cm-table td {
    border-top: none !important;
    border-left: none !important;
    border-right: none !important;
    border-bottom: none !important;
}
.fg-cm-cell-good {
    background: var(--fg-authentic-bg);
    border: 1px solid var(--fg-authentic-border) !important;
    border-radius: 10px;
    padding: 16px 10px;
}
.fg-cm-cell-bad {
    background: var(--fg-forged-bg);
    border: 1px solid var(--fg-forged-border) !important;
    border-radius: 10px;
    padding: 16px 10px;
}
.fg-cm-num-good {
    font-family: var(--fg-mono);
    font-size: 26px;
    font-weight: 700;
    color: var(--fg-authentic);
    line-height: 1.1;
}
.fg-cm-num-bad {
    font-family: var(--fg-mono);
    font-size: 26px;
    font-weight: 700;
    color: var(--fg-forged);
    line-height: 1.1;
}
.fg-cm-tag-good {
    font-size: 11.5px;
    font-weight: 700;
    color: var(--fg-authentic);
    margin-top: 4px;
}
.fg-cm-tag-bad {
    font-size: 11.5px;
    font-weight: 700;
    color: var(--fg-forged);
    margin-top: 4px;
}
.fg-cm-desc {
    font-size: 11px;
    color: var(--fg-muted);
    margin-top: 2px;
}
.fg-cm-note {
    margin-top: 14px;
    padding: 12px 14px;
    background: var(--fg-surface-muted);
    border: 1px solid var(--fg-border);
    border-radius: var(--fg-r-sm);
    font-size: 12.5px;
    color: var(--fg-ink-2);
    line-height: 1.55;
}

/* Footer & Forensic Delimitation */
.fg-footer {
    margin-top: 16px;
    padding-top: 12px;
    border-top: 1px solid var(--fg-border);
    text-align: center;
}
.fg-scope-disclaimer {
    padding: 11px 16px;
    background: var(--fg-surface);
    border: 1px solid var(--fg-border);
    border-radius: var(--fg-r-sm);
    font-size: 12px;
    color: var(--fg-muted);
    line-height: 1.5;
    text-align: center;
}
.fg-credit-line {
    margin-top: 10px;
    font-family: var(--fg-mono);
    font-size: 11px;
    color: var(--fg-subtle);
}

/* Animations */
@keyframes fg-enter {
    from { opacity: 0; transform: translateY(6px); }
    to { opacity: 1; transform: translateY(0); }
}
@keyframes fg-bar-grow {
    from { transform: scaleX(0); }
    to { transform: scaleX(1); }
}
@media (prefers-reduced-motion: reduce) {
    *, *::before, *::after {
        animation-duration: 0.01ms !important;
        animation-iteration-count: 1 !important;
        transition-duration: 0.01ms !important;
    }
}

/* Scrollbar */
::-webkit-scrollbar { width: 8px; height: 8px; }
::-webkit-scrollbar-track { background: transparent; }
::-webkit-scrollbar-thumb { background: var(--fg-border-strong); border-radius: 999px; border: 2px solid transparent; background-clip: content-box; }
::-webkit-scrollbar-thumb:hover { background: var(--fg-subtle); border: 2px solid transparent; background-clip: content-box; }

/* Laptop Breakpoint (<= 1366px) */
@media (max-width: 1366px) {
    .block-container {
        padding: 0.9rem 1.5rem 1.25rem !important;
    }
}

/* Tablet Breakpoint (<= 900px) */
@media (max-width: 900px) {
    .fg-how-grid { grid-template-columns: 1fr; }
    .fg-chart-grid { grid-template-columns: 1fr; }
    .fg-guide-metrics-grid { grid-template-columns: repeat(2, minmax(0, 1fr)); }
}

/* Mobile Breakpoint (<= 640px) */
@media (max-width: 640px) {
    .block-container {
        padding: 0.9rem 0.95rem 2.5rem !important;
    }
    .fg-topbar {
        padding: 14px 16px;
        border-radius: var(--fg-r-md);
    }
    .fg-brand-wrap {
        gap: 12px;
        flex: 1 1 100%;
    }
    .fg-brand-mark {
        width: 52px;
        height: 52px;
        flex: 0 0 52px;
        border-radius: 12px;
    }
    .fg-brand-title { font-size: 22px; }
    .fg-topbar-subtitle { font-size: 12px; }

    /* Full-width 2-column top navigation on mobile */
    div[data-testid="stRadio"] > div[data-testid="stRadioGroup"],
    div[data-testid="stRadio"] div[role="radiogroup"] {
        display: grid !important;
        grid-template-columns: 1fr 1fr !important;
        width: 100% !important;
    }
    div[data-testid="stRadio"] label[data-testid="stRadioOption"],
    div[data-testid="stRadio"] label[data-baseweb="radio"] {
        min-height: 44px !important;
        padding: 8px 10px !important;
        width: 100% !important;
    }
    div[data-testid="stRadio"] label[data-testid="stRadioOption"] p,
    div[data-testid="stRadio"] label[data-baseweb="radio"] p {
        font-size: 12.5px !important;
    }

    .fg-guide-metrics-grid { grid-template-columns: 1fr; }
    .fg-result-card { padding: 15px 16px; }
    .fg-confidence { font-size: 22px; }
    .fg-panel { padding: 16px 14px; }
    .fg-chart-card { padding: 16px 14px; }

    /* Mobile-safe Confusion Matrix */
    .fg-cm-table { border-spacing: 5px; }
    .fg-cm-th { font-size: 9.5px; padding: 6px 3px; }
    .fg-cm-row-label {
        font-size: 9.5px;
        padding: 6px 4px;
        text-align: center;
        width: 22%;
    }
    .fg-cm-cell-good, .fg-cm-cell-bad { padding: 11px 6px; }
    .fg-cm-num-good, .fg-cm-num-bad { font-size: 20px; }
    .fg-cm-tag-good, .fg-cm-tag-bad { font-size: 10px; }
    .fg-cm-desc { font-size: 9.5px; }
}

/* ForgeGuard dark forensic workspace: midnight navy, sapphire, and cyan */
:root {
    --fg-bg: #080F1C;
    --fg-surface: #101A2A;
    --fg-surface-muted: #142238;
    --fg-surface-subtle: #1B2B42;
    --fg-border: #25364F;
    --fg-border-strong: #344B69;
    --fg-ink: #ECF3FC;
    --fg-ink-2: #C8D5E6;
    --fg-muted: #A0B0C4;
    --fg-subtle: #7E91A9;
    --fg-accent: #5B91FF;
    --fg-accent-hover: #7AA7FF;
    --fg-accent-soft: #152D4D;
    --fg-accent-border: #2B5484;
    --fg-authentic: #48D6AA;
    --fg-authentic-bg: #102B2A;
    --fg-authentic-border: #246357;
    --fg-forged: #FF788A;
    --fg-forged-bg: #311A27;
    --fg-forged-border: #713747;
    --fg-warning: #F6BF63;
    --fg-warning-bg: #302719;
    --fg-warning-border: #70552C;
    --fg-info: #5CCCE5;
    --fg-info-bg: #112A36;
    --fg-info-border: #245668;
    --fg-shadow-xs: 0 1px 2px rgba(0, 0, 0, 0.22);
    --fg-shadow-sm: 0 5px 18px rgba(0, 0, 0, 0.24);
    --fg-shadow-md: 0 14px 36px rgba(0, 0, 0, 0.3);
}

html, body, [class*="css"], .stApp, [data-testid="stAppViewContainer"],
[data-testid="stMain"] {
    color: var(--fg-ink) !important;
    background-color: var(--fg-bg) !important;
}
.stApp {
    background-image:
        radial-gradient(ellipse 62% 42% at 10% 0%, rgba(48, 105, 194, 0.16), transparent 72%),
        radial-gradient(ellipse 52% 38% at 94% 68%, rgba(32, 145, 166, 0.09), transparent 75%),
        linear-gradient(180deg, #0A1423 0%, #080F1C 62%, #0A1220 100%) !important;
}
[data-testid="stMainBlockContainer"] { color: var(--fg-ink) !important; }

/* Brand banner */
.fg-topbar {
    background:
        radial-gradient(ellipse 45% 140% at 8% 50%, rgba(52, 211, 233, 0.17), transparent 75%),
        linear-gradient(120deg, #0C192B 0%, #102443 62%, #173B68 100%) !important;
    border: 1px solid rgba(92, 204, 229, 0.24) !important;
    box-shadow: 0 14px 32px rgba(0, 0, 0, 0.28), inset 0 1px 0 rgba(255,255,255,0.04) !important;
}
.fg-brand-mark {
    background: linear-gradient(145deg, #142942, #0C1728) !important;
    border: 1px solid rgba(92, 204, 229, 0.36) !important;
    box-shadow: 0 0 22px rgba(59, 130, 246, 0.2), inset 0 1px 0 rgba(255,255,255,0.08) !important;
}
.fg-topbar-badge {
    background: rgba(37, 99, 150, 0.28) !important;
    border-color: rgba(92, 204, 229, 0.34) !important;
    color: #A9ECF5 !important;
}

/* Segmented page navigation */
div[data-testid="stRadio"] > div[data-testid="stRadioGroup"],
div[data-testid="stRadio"] div[role="radiogroup"] {
    background: rgba(16, 26, 42, 0.92) !important;
    border: 1px solid var(--fg-border) !important;
    box-shadow: var(--fg-shadow-sm) !important;
}
div[data-testid="stRadio"] label[data-testid="stRadioOption"],
div[data-testid="stRadio"] label[data-baseweb="radio"] {
    color: var(--fg-muted) !important;
}
div[data-testid="stRadio"] label[data-testid="stRadioOption"] p,
div[data-testid="stRadio"] label[data-baseweb="radio"] p {
    color: inherit !important;
}
div[data-testid="stRadio"] label[data-testid="stRadioOption"][aria-checked="true"],
div[data-testid="stRadio"] label[data-testid="stRadioOption"][data-selected="true"],
div[data-testid="stRadio"] label[data-baseweb="radio"][aria-checked="true"],
div[data-testid="stRadio"] label[data-baseweb="radio"][data-selected="true"] {
    background: linear-gradient(135deg, #2563D9, #347FEA) !important;
    color: #F8FBFF !important;
    box-shadow: 0 5px 16px rgba(37, 99, 217, 0.28) !important;
}

/* Upload panel and controls */
div[data-testid="stFileUploader"] {
    background: linear-gradient(145deg, #111D2E, #0E1929) !important;
    border: 1px solid var(--fg-border) !important;
    border-top: 2px solid #397BCE !important;
    border-radius: 15px !important;
    box-shadow: var(--fg-shadow-md) !important;
}
div[data-testid="stFileUploader"] label[data-testid="stWidgetLabel"] p {
    color: var(--fg-ink) !important;
}
div[data-testid="stFileUploader"] section[data-testid="stFileUploaderDropzone"] {
    background: linear-gradient(145deg, #111F32, #101B2A) !important;
    border: 1px dashed #3C6590 !important;
    border-radius: 12px !important;
}
div[data-testid="stFileUploader"] section[data-testid="stFileUploaderDropzone"]:hover {
    background: #142742 !important;
    border-color: #5CCCE5 !important;
}
div[data-testid="stFileUploader"] div[data-testid="stFileUploaderDropzoneInstructions"] span,
div[data-testid="stFileUploader"] div[data-testid="stFileUploaderDropzoneInstructions"] small {
    color: var(--fg-muted) !important;
}

/* Sample actions */
div[data-testid="stButton"] button {
    background: linear-gradient(145deg, #142238, #101B2B) !important;
    border-color: var(--fg-border-strong) !important;
    color: var(--fg-ink-2) !important;
    box-shadow: var(--fg-shadow-xs) !important;
}
div[data-testid="stButton"] button:hover {
    background: #1A2B43 !important;
    border-color: #5482B5 !important;
    color: #FFFFFF !important;
    box-shadow: 0 0 0 3px rgba(91, 145, 255, 0.12), var(--fg-shadow-sm) !important;
}
div[data-testid="stHorizontalBlock"]:has(> div[data-testid="stColumn"]:nth-child(3)) > div[data-testid="stColumn"]:nth-child(1) button,
div[data-testid="stHorizontalBlock"]:has(> div[data-testid="column"]:nth-child(3)) > div[data-testid="column"]:nth-child(1) button {
    background: linear-gradient(145deg, #102A2A, #101D2B) !important;
    border-left-color: #35B88F !important;
}
div[data-testid="stHorizontalBlock"]:has(> div[data-testid="stColumn"]:nth-child(3)) > div[data-testid="stColumn"]:nth-child(2) button,
div[data-testid="stHorizontalBlock"]:has(> div[data-testid="column"]:nth-child(3)) > div[data-testid="column"]:nth-child(2) button {
    background: linear-gradient(145deg, #2C1B29, #171A2A) !important;
    border-left-color: #E15D73 !important;
}
div[data-testid="stHorizontalBlock"]:has(> div[data-testid="stColumn"]:nth-child(3)) > div[data-testid="stColumn"]:nth-child(3) button,
div[data-testid="stHorizontalBlock"]:has(> div[data-testid="column"]:nth-child(3)) > div[data-testid="column"]:nth-child(3) button {
    background: linear-gradient(145deg, #1C2141, #141C31) !important;
    border-left-color: #6877F5 !important;
}
div[data-testid="stHorizontalBlock"]:has(> div[data-testid="stColumn"]:nth-child(3)) > div[data-testid="stColumn"]:nth-child(1) button:hover,
div[data-testid="stHorizontalBlock"]:has(> div[data-testid="column"]:nth-child(3)) > div[data-testid="column"]:nth-child(1) button:hover {
    background: #163633 !important;
    color: #B7F5E1 !important;
}
div[data-testid="stHorizontalBlock"]:has(> div[data-testid="stColumn"]:nth-child(3)) > div[data-testid="stColumn"]:nth-child(2) button:hover,
div[data-testid="stHorizontalBlock"]:has(> div[data-testid="column"]:nth-child(3)) > div[data-testid="column"]:nth-child(2) button:hover {
    background: #3A202C !important;
    color: #FFD3DB !important;
}
div[data-testid="stHorizontalBlock"]:has(> div[data-testid="stColumn"]:nth-child(3)) > div[data-testid="stColumn"]:nth-child(3) button:hover,
div[data-testid="stHorizontalBlock"]:has(> div[data-testid="column"]:nth-child(3)) > div[data-testid="column"]:nth-child(3) button:hover {
    background: #272B52 !important;
    color: #D6DBFF !important;
}

/* Analysis surfaces */
.fg-ready-card, .fg-panel, .fg-chart-card, .fg-result-card {
    background: linear-gradient(145deg, #111E30, #0F1928) !important;
    border-color: var(--fg-border) !important;
    box-shadow: var(--fg-shadow-sm) !important;
}
.fg-ready-card {
    border-left: 3px solid #4B91E8 !important;
}
.fg-ready-title, .fg-panel-title, .fg-chart-title, .fg-section-title {
    color: var(--fg-ink) !important;
}
.fg-ready-desc, .fg-panel-subtitle, .fg-chart-hint, .fg-chart-insight {
    color: var(--fg-muted) !important;
}
.fg-spec-chip, .fg-guide-item, .fg-cm-note {
    background: #142238 !important;
    border-color: var(--fg-border) !important;
    color: var(--fg-ink-2) !important;
}
.fg-spec-chip-blue { background: #152C4A !important; color: #9CC1FF !important; }
.fg-spec-chip-teal { background: #102B35 !important; color: #8FE1ED !important; }
.fg-spec-chip-navy { background: #17253A !important; color: #D8E4F3 !important; }
.fg-scope-note, .fg-scope-disclaimer {
    background: #101B2B !important;
    border-color: var(--fg-border) !important;
    color: var(--fg-muted) !important;
}
.fg-credit-line { color: var(--fg-subtle) !important; }
.fg-advisory-tag {
    background: #382D1A !important;
    border-color: #6A552A !important;
    color: #F6CF85 !important;
}
.fg-advisory-text { color: #E7D1A5 !important; }

/* Comparison tables, expanders, and selectors */
.fg-metrics-table, .fg-log-table, .fg-cm-table {
    background: #101A2A !important;
    color: var(--fg-ink-2) !important;
}
.fg-metrics-table td, .fg-log-table td {
    background: #101A2A !important;
    border-color: var(--fg-border) !important;
    color: var(--fg-ink-2) !important;
}
.fg-metrics-table tbody tr:nth-child(even) td,
.fg-log-table tbody tr:nth-child(even) td { background: #142136 !important; }
.fg-metrics-table tbody tr:hover td,
.fg-log-table tbody tr:hover td { background: #1A2D48 !important; }
div[data-testid="stExpander"] {
    background: #101A2A !important;
    border-color: var(--fg-border) !important;
}
div[data-testid="stExpander"] summary,
div[data-testid="stExpander"] [data-testid="stExpanderDetails"] {
    background: #111E30 !important;
    color: var(--fg-ink-2) !important;
    border-color: var(--fg-border) !important;
}
div[data-testid="stSelectbox"] > div > div {
    background: #111E30 !important;
    border-color: var(--fg-border-strong) !important;
    color: var(--fg-ink) !important;
}
div[data-testid="stSelectbox"] label p { color: var(--fg-ink-2) !important; }
div[data-testid="stStatusWidget"] {
    background: rgba(16, 26, 42, 0.94) !important;
    border-color: var(--fg-border) !important;
}
div[data-testid="stStatusWidget"] * { color: var(--fg-ink-2) !important; }

/* Keep the branded theme readable on narrow screens */
@media (max-width: 640px) {
    .fg-topbar { border-radius: 13px !important; }
    div[data-testid="stFileUploader"] { border-radius: 13px !important; }
}

/* ForgeGuard refined dark theme: graphite surfaces, one restrained blue */
:root {
    --fg-bg: #0B0F14;
    --fg-surface: #111821;
    --fg-surface-muted: #151E28;
    --fg-surface-subtle: #1A2530;
    --fg-border: #27323E;
    --fg-border-strong: #344252;
    --fg-navy: #101720;
    --fg-navy-2: #17212C;
    --fg-navy-3: #243446;
    --fg-ink: #E8EDF2;
    --fg-ink-2: #D0D8E1;
    --fg-muted: #A2AEBB;
    --fg-subtle: #7E8B98;
    --fg-accent: #7894B3;
    --fg-accent-hover: #91A9C4;
    --fg-accent-soft: #182431;
    --fg-accent-border: #35485C;
    --fg-authentic: #83B89B;
    --fg-authentic-bg: #17251F;
    --fg-authentic-border: #344B3D;
    --fg-forged: #D59198;
    --fg-forged-bg: #2A1B20;
    --fg-forged-border: #59383D;
    --fg-warning: #C8AC78;
    --fg-warning-bg: #282318;
    --fg-warning-border: #554A31;
    --fg-info: #9AABBC;
    --fg-info-bg: #18212A;
    --fg-info-border: #35414D;
    --fg-sans: Inter, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
    --fg-mono: "JetBrains Mono", ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
    --fg-shadow-xs: 0 1px 2px rgba(0, 0, 0, 0.2);
    --fg-shadow-sm: 0 5px 16px rgba(0, 0, 0, 0.2);
    --fg-shadow-md: 0 12px 28px rgba(0, 0, 0, 0.24);
    --fg-r-sm: 7px;
    --fg-r-md: 10px;
    --fg-r-lg: 12px;
}

html, body, [class*="css"], .stApp, [data-testid="stAppViewContainer"],
[data-testid="stMain"] {
    color: var(--fg-ink) !important;
    background-color: var(--fg-bg) !important;
}
.stApp {
    background-image: linear-gradient(180deg, #0D1218 0%, #0B0F14 45%, #0A0E13 100%) !important;
}

/* Quiet brand header: retain the shield and remove the neon glow */
.fg-topbar {
    background: #121A23 !important;
    border: 1px solid #283542 !important;
    border-left: 2px solid #6F89A6 !important;
    box-shadow: 0 8px 22px rgba(0, 0, 0, 0.2) !important;
}
.fg-brand-mark {
    background: #0F151C !important;
    border: 1px solid #344252 !important;
    box-shadow: none !important;
}
.fg-topbar-badge {
    background: #1A242E !important;
    border: 1px solid #354250 !important;
    color: #B8C3CE !important;
}
.fg-brand-title { color: #EDF1F5 !important; }
.fg-topbar-subtitle { color: #B0BBC7 !important; }

/* Low contrast segmented navigation with a single blue-gray active state */
div[data-testid="stRadio"] > div[data-testid="stRadioGroup"],
div[data-testid="stRadio"] div[role="radiogroup"] {
    background: #111821 !important;
    border: 1px solid #283441 !important;
    box-shadow: none !important;
}
div[data-testid="stRadio"] label[data-testid="stRadioOption"],
div[data-testid="stRadio"] label[data-baseweb="radio"] {
    color: #A9B4C0 !important;
}
div[data-testid="stRadio"] label[data-testid="stRadioOption"] p,
div[data-testid="stRadio"] label[data-baseweb="radio"] p { color: inherit !important; }
div[data-testid="stRadio"] label[data-testid="stRadioOption"][aria-checked="true"],
div[data-testid="stRadio"] label[data-testid="stRadioOption"][data-selected="true"],
div[data-testid="stRadio"] label[data-baseweb="radio"][aria-checked="true"],
div[data-testid="stRadio"] label[data-baseweb="radio"][data-selected="true"] {
    background: #29394B !important;
    color: #F0F4F8 !important;
    box-shadow: inset 0 0 0 1px #40566E !important;
}

/* Matte upload panel and restrained primary control */
div[data-testid="stFileUploader"] {
    background: #111821 !important;
    border: 1px solid #27333F !important;
    border-top: 1px solid #526B87 !important;
    border-radius: 11px !important;
    box-shadow: var(--fg-shadow-sm) !important;
}
div[data-testid="stFileUploader"] label[data-testid="stWidgetLabel"] p { color: #E2E8EE !important; }
div[data-testid="stFileUploader"] section[data-testid="stFileUploaderDropzone"] {
    background: #0E151D !important;
    border: 1px dashed #344352 !important;
    border-radius: 8px !important;
}
div[data-testid="stFileUploader"] section[data-testid="stFileUploaderDropzone"]:hover {
    background: #141D27 !important;
    border-color: #617A96 !important;
    box-shadow: none !important;
}
div[data-testid="stFileUploader"] div[data-testid="stFileUploaderDropzoneInstructions"] span,
div[data-testid="stFileUploader"] div[data-testid="stFileUploaderDropzoneInstructions"] small { color: #A5B0BC !important; }
div[data-testid="stFileUploader"] button[data-testid="stBaseButton-secondary"] {
    background: #3A5878 !important;
    border-color: #4D6B8B !important;
    box-shadow: none !important;
    color: #F3F6F9 !important;
}
div[data-testid="stFileUploader"] button[data-testid="stBaseButton-secondary"]:hover {
    background: #496989 !important;
    border-color: #6683A1 !important;
}

/* Uniform sample buttons; color only indicates an actual classification result */
div[data-testid="stButton"] button {
    background: #121A23 !important;
    border: 1px solid #2B3743 !important;
    color: #D7DEE6 !important;
    box-shadow: none !important;
}
div[data-testid="stButton"] button:hover {
    background: #18222C !important;
    border-color: #4A5A6B !important;
    color: #F1F4F7 !important;
    box-shadow: none !important;
    transform: translateY(-1px) !important;
}
div[data-testid="stHorizontalBlock"]:has(> div[data-testid="stColumn"]:nth-child(3)) > div[data-testid="stColumn"]:nth-child(1) button,
div[data-testid="stHorizontalBlock"]:has(> div[data-testid="column"]:nth-child(3)) > div[data-testid="column"]:nth-child(1) button,
div[data-testid="stHorizontalBlock"]:has(> div[data-testid="stColumn"]:nth-child(3)) > div[data-testid="stColumn"]:nth-child(2) button,
div[data-testid="stHorizontalBlock"]:has(> div[data-testid="column"]:nth-child(3)) > div[data-testid="column"]:nth-child(2) button,
div[data-testid="stHorizontalBlock"]:has(> div[data-testid="stColumn"]:nth-child(3)) > div[data-testid="stColumn"]:nth-child(3) button,
div[data-testid="stHorizontalBlock"]:has(> div[data-testid="column"]:nth-child(3)) > div[data-testid="column"]:nth-child(3) button {
    background: #121A23 !important;
    border-left: 2px solid #344252 !important;
}
div[data-testid="stHorizontalBlock"]:has(> div[data-testid="stColumn"]:nth-child(3)) > div[data-testid="stColumn"] button::before,
div[data-testid="stHorizontalBlock"]:has(> div[data-testid="column"]:nth-child(3)) > div[data-testid="column"] button::before {
    background-color: #A6B4C2 !important;
}
div[data-testid="stHorizontalBlock"]:has(> div[data-testid="stColumn"]:nth-child(3)) > div[data-testid="stColumn"] button:hover,
div[data-testid="stHorizontalBlock"]:has(> div[data-testid="column"]:nth-child(3)) > div[data-testid="column"] button:hover {
    background: #18222C !important;
    border-color: #4A5A6B !important;
    color: #F1F4F7 !important;
}
div[data-testid="stHorizontalBlock"]:has(> div[data-testid="stColumn"]:nth-child(3)) > div[data-testid="stColumn"]:nth-child(1) button:hover,
div[data-testid="stHorizontalBlock"]:has(> div[data-testid="column"]:nth-child(3)) > div[data-testid="column"]:nth-child(1) button:hover,
div[data-testid="stHorizontalBlock"]:has(> div[data-testid="stColumn"]:nth-child(3)) > div[data-testid="stColumn"]:nth-child(2) button:hover,
div[data-testid="stHorizontalBlock"]:has(> div[data-testid="column"]:nth-child(3)) > div[data-testid="column"]:nth-child(2) button:hover,
div[data-testid="stHorizontalBlock"]:has(> div[data-testid="stColumn"]:nth-child(3)) > div[data-testid="stColumn"]:nth-child(3) button:hover,
div[data-testid="stHorizontalBlock"]:has(> div[data-testid="column"]:nth-child(3)) > div[data-testid="column"]:nth-child(3) button:hover {
    background: #18222C !important;
    border-color: #4A5A6B !important;
    color: #F1F4F7 !important;
}

/* Consistent cards, notes, and compact metric labels */
.fg-ready-card, .fg-panel, .fg-chart-card, .fg-result-card {
    background: #111821 !important;
    border: 1px solid #27333F !important;
    box-shadow: var(--fg-shadow-xs) !important;
}
.fg-ready-card { border-left: 2px solid #6F89A6 !important; }
.fg-ready-title, .fg-panel-title, .fg-chart-title, .fg-section-title { color: #E8EDF2 !important; }
.fg-ready-desc, .fg-panel-subtitle, .fg-chart-hint, .fg-chart-insight { color: #A2AEBB !important; }
.fg-spec-chip, .fg-spec-chip-blue, .fg-spec-chip-teal, .fg-spec-chip-navy,
.fg-guide-item, .fg-cm-note {
    background: #151E28 !important;
    border: 1px solid #2A3642 !important;
    color: #BCC6D0 !important;
}
.fg-scope-note, .fg-scope-disclaimer {
    background: transparent !important;
    border-color: #27323E !important;
    color: #9AA6B3 !important;
}
.fg-divider-label { color: #8895A3 !important; }
.fg-divider-line { background: #293541 !important; }
.fg-credit-line { color: #778391 !important; }
.fg-advisory-tag { background: #2A251B !important; border-color: #4D4430 !important; color: #D5BD8E !important; }
.fg-advisory-text { color: #C8B995 !important; }

/* Neutral comparison tables and controls */
.fg-metrics-table, .fg-log-table, .fg-cm-table { background: #111821 !important; color: #D0D8E1 !important; }
.fg-metrics-table td, .fg-log-table td {
    background: #111821 !important;
    border-color: #27323E !important;
    color: #D0D8E1 !important;
}
.fg-metrics-table tbody tr:nth-child(even) td,
.fg-log-table tbody tr:nth-child(even) td { background: #141D27 !important; }
.fg-metrics-table tbody tr:hover td,
.fg-log-table tbody tr:hover td { background: #1A2530 !important; }
div[data-testid="stExpander"] { background: #111821 !important; border-color: #27323E !important; }
div[data-testid="stExpander"] summary,
div[data-testid="stExpander"] [data-testid="stExpanderDetails"] {
    background: #141D27 !important;
    color: #D0D8E1 !important;
    border-color: #27323E !important;
}
div[data-testid="stSelectbox"] > div > div {
    background: #111821 !important;
    border-color: #344252 !important;
    color: #E8EDF2 !important;
}
div[data-testid="stSelectbox"] label p { color: #C6D0DB !important; }
div[data-testid="stStatusWidget"] { background: #111821 !important; border-color: #27323E !important; }
div[data-testid="stStatusWidget"] * { color: #B8C3CE !important; }

/* ForgeGuard graphite workspace: layered ink surfaces with muted steel-blue focus. */
:root {
    --fg-bg: #0A1016;
    --fg-surface: #111A23;
    --fg-surface-muted: #16222D;
    --fg-surface-subtle: #1B2A37;
    --fg-border: #2B3A47;
    --fg-border-strong: #43566A;
    --fg-ink: #E9EEF3;
    --fg-ink-2: #CDD7E0;
    --fg-muted: #A4B0BC;
    --fg-subtle: #8695A3;
    --fg-accent: #7594AD;
    --fg-accent-hover: #89A9C3;
    --fg-accent-soft: #192A37;
    --fg-accent-border: #3E566C;
    --fg-authentic: #80BE96;
    --fg-authentic-bg: #172B20;
    --fg-authentic-border: #3B6246;
    --fg-forged: #D78B92;
    --fg-forged-bg: #2A1E22;
    --fg-forged-border: #5B363D;
    --fg-warning: #D2B27C;
    --fg-warning-bg: #29251B;
    --fg-warning-border: #51452E;
    --fg-info: #89B7C7;
    --fg-info-bg: #17262E;
    --fg-info-border: #385565;
    --fg-shadow-xs: 0 2px 8px rgba(0, 0, 0, 0.18);
    --fg-shadow-sm: 0 8px 22px rgba(0, 0, 0, 0.2);
    --fg-shadow-md: 0 12px 30px rgba(0, 0, 0, 0.24);
}

html, body, [class*="css"], .stApp, [data-testid="stAppViewContainer"],
[data-testid="stMain"] {
    color: var(--fg-ink) !important;
    background-color: var(--fg-bg) !important;
}
.stApp {
    background-image:
        radial-gradient(ellipse 58% 36% at 7% 0%, rgba(55, 101, 139, 0.15), transparent 72%),
        radial-gradient(ellipse 48% 40% at 96% 64%, rgba(39, 77, 108, 0.08), transparent 76%),
        linear-gradient(180deg, #0D151D 0%, #0A1016 52%, #090F15 100%) !important;
}

.fg-topbar {
    background:
        radial-gradient(ellipse 42% 130% at 8% 50%, rgba(68, 124, 165, 0.16), transparent 72%),
        linear-gradient(118deg, #14212D 0%, #111A23 58%, #142330 100%) !important;
    border: 1px solid #2E4253 !important;
    border-left: 2px solid #7594AD !important;
    box-shadow: 0 12px 28px rgba(0, 0, 0, 0.23), inset 0 1px 0 rgba(223, 237, 247, 0.035) !important;
}
.fg-topbar-row { justify-content: flex-start !important; }
.fg-brand-mark {
    border-color: #405B70 !important;
    box-shadow: 0 5px 16px rgba(0, 0, 0, 0.28) !important;
}
.fg-brand-title { color: #F0F4F1 !important; }
.fg-topbar-subtitle { color: #B8C4CE !important; }

div[data-testid="stRadio"] > div[data-testid="stRadioGroup"],
div[data-testid="stRadio"] div[role="radiogroup"] {
    background: #111A23 !important;
    border: 1px solid #2D3E4D !important;
    box-shadow: 0 5px 16px rgba(0, 0, 0, 0.16) !important;
}
div[data-testid="stRadio"] label[data-testid="stRadioOption"][aria-checked="true"],
div[data-testid="stRadio"] label[data-testid="stRadioOption"][data-selected="true"],
div[data-testid="stRadio"] label[data-testid="stRadioOption"]:has(input:checked),
div[data-testid="stRadio"] label[data-baseweb="radio"][aria-checked="true"],
div[data-testid="stRadio"] label[data-baseweb="radio"][data-selected="true"],
div[data-testid="stRadio"] label[data-baseweb="radio"]:has(input:checked) {
    background: #233747 !important;
    background-image: none !important;
    border-color: #49657C !important;
    color: #EDF3F7 !important;
    box-shadow: inset 0 0 0 1px rgba(142, 174, 198, 0.14) !important;
}
div[data-testid="stRadio"] label[data-testid="stRadioOption"][aria-checked="true"] p,
div[data-testid="stRadio"] label[data-testid="stRadioOption"][data-selected="true"] p,
div[data-testid="stRadio"] label[data-testid="stRadioOption"]:has(input:checked) p,
div[data-testid="stRadio"] label[data-baseweb="radio"][aria-checked="true"] p,
div[data-testid="stRadio"] label[data-baseweb="radio"][data-selected="true"] p,
div[data-testid="stRadio"] label[data-baseweb="radio"]:has(input:checked) p {
    color: #EDF3F7 !important;
}
div[data-testid="stRadio"] label[data-testid="stRadioOption"][aria-checked="true"]::before,
div[data-testid="stRadio"] label[data-testid="stRadioOption"][data-selected="true"]::before,
div[data-testid="stRadio"] label[data-testid="stRadioOption"]:has(input:checked)::before,
div[data-testid="stRadio"] label[data-baseweb="radio"][aria-checked="true"]::before,
div[data-testid="stRadio"] label[data-baseweb="radio"][data-selected="true"]::before,
div[data-testid="stRadio"] label[data-baseweb="radio"]:has(input:checked)::before {
    background-color: #A9C2D4 !important;
}

div[data-testid="stFileUploader"] {
    background: linear-gradient(145deg, #14202A, #111A23) !important;
    border-color: #2D3E4D !important;
    border-top: 2px solid #54718A !important;
    box-shadow: 0 10px 26px rgba(0, 0, 0, 0.18) !important;
}
div[data-testid="stFileUploader"] label[data-testid="stWidgetLabel"] p { color: #E7EFEA !important; }
div[data-testid="stFileUploader"] section[data-testid="stFileUploaderDropzone"] {
    background: #0F1720 !important;
    border-color: #3A5063 !important;
}
div[data-testid="stFileUploader"] section[data-testid="stFileUploaderDropzone"]:hover {
    background: #15212C !important;
    border-color: #607B92 !important;
}
div[data-testid="stFileUploader"] div[data-testid="stFileUploaderDropzoneInstructions"] span,
div[data-testid="stFileUploader"] div[data-testid="stFileUploaderDropzoneInstructions"] small { color: #A9B7AE !important; }
div[data-testid="stFileUploader"] button[data-testid="stBaseButton-secondary"] {
    background: #385D7A !important;
    border-color: #4D6E87 !important;
    color: #F0F5F1 !important;
    box-shadow: none !important;
}
div[data-testid="stFileUploader"] button[data-testid="stBaseButton-secondary"]:hover {
    background: #466D8B !important;
    border-color: #6686A0 !important;
}

div[data-testid="stButton"] button {
    background: #141D26 !important;
    border-color: #2E404F !important;
    color: #D7E0E7 !important;
    box-shadow: none !important;
}
div[data-testid="stButton"] button:hover {
    background: #1B2A36 !important;
    border-color: #4A6479 !important;
    color: #F0F4F7 !important;
    box-shadow: 0 4px 14px rgba(29, 55, 75, 0.22) !important;
    transform: translateY(-1px) !important;
}
div[data-testid="stHorizontalBlock"]:has(> div[data-testid="stColumn"]:nth-child(3)) > div[data-testid="stColumn"] button,
div[data-testid="stHorizontalBlock"]:has(> div[data-testid="column"]:nth-child(3)) > div[data-testid="column"] button {
    background: #141D26 !important;
    border-left: 2px solid #3B5061 !important;
}

.fg-ready-card, .fg-panel, .fg-chart-card, .fg-result-card {
    background: linear-gradient(145deg, #14202A 0%, #111A23 100%) !important;
    border-color: #2D3E4D !important;
    box-shadow: 0 8px 22px rgba(0, 0, 0, 0.17) !important;
}
.fg-ready-card { border-left: 2px solid #718FA7 !important; }
.fg-ready-title, .fg-panel-title, .fg-chart-title, .fg-section-title { color: #E9EEF3 !important; }
.fg-ready-desc, .fg-panel-subtitle, .fg-chart-hint, .fg-chart-insight { color: #A7B4BF !important; }
.fg-spec-chip, .fg-spec-chip-blue, .fg-spec-chip-teal, .fg-spec-chip-navy,
.fg-guide-item, .fg-cm-note {
    background: #18242E !important;
    border-color: #334553 !important;
    color: #C7D2DB !important;
}
.fg-scope-note, .fg-scope-disclaimer {
    background: #101820 !important;
    border-color: #2D3E4B !important;
    color: #A8B5C0 !important;
}
.fg-divider-label { color: #98A9B7 !important; }
.fg-divider-line { background: #314553 !important; }
.fg-advisory-tag { background: #29251B !important; border-color: #51452E !important; color: #D6BE8F !important; }
.fg-advisory-text { color: #C6B894 !important; }

.fg-chart-legend { color: #A9B6C1 !important; }
.fg-signal-key { color: #A9B6C1 !important; }
.fg-signal-key-accuracy > span { background: #829BAF !important; }
.fg-signal-key-fast > span { background: #88A7BC !important; }
.fg-signal-key-mid > span { background: #6E899C !important; }
.fg-signal-key-slow > span { background: #536D80 !important; }
.fg-chart-subpanel { border-top-color: #405565 !important; }
.fg-fill-acc { background: #829BAF !important; background-image: none !important; }
.fg-fill-acc-mid { background: #6E8799 !important; background-image: none !important; }
.fg-fill-acc-low { background: #566E7E !important; background-image: none !important; }
.fg-fill-fast { background: #88A7BC !important; background-image: none !important; }
.fg-fill-mid { background: #6E899C !important; background-image: none !important; }
.fg-fill-slow { background: #536D80 !important; background-image: none !important; }
.fg-val-acc { color: #B0C3D0 !important; }
.fg-val-fast { color: #B5CBD8 !important; }
.fg-val-mid { color: #9FB6C6 !important; }
.fg-val-slow { color: #9EAFBB !important; }
.fg-chart-hint-acc, .fg-chart-hint-lat { color: #9BAEBC !important; }

.fg-metrics-table, .fg-log-table, .fg-cm-table { background: #111A23 !important; color: #CDD7E0 !important; }
.fg-metrics-table th, .fg-log-table th {
    background: #192632 !important;
    border-color: #334755 !important;
}
.fg-metrics-table td, .fg-log-table td {
    background: #111A23 !important;
    border-color: #2D3D4A !important;
    color: #CDD7E0 !important;
}
.fg-metrics-table tbody tr:nth-child(even) td,
.fg-log-table tbody tr:nth-child(even) td { background: #16212B !important; }
.fg-metrics-table tbody tr:hover td,
.fg-log-table tbody tr:hover td { background: #1A2833 !important; }
.fg-metric-top {
    color: #C5D7E2 !important;
    background: #1A2A36 !important;
    border-color: #3D586B !important;
}
.fg-metric-fast, .fg-delta-pos { color: #A7C2D4 !important; }
.fg-metric-slow, .fg-delta-zero { color: #C2CDD6 !important; }
div[data-testid="stExpander"] { background: #111A23 !important; border-color: #2D3D4A !important; }
div[data-testid="stExpander"] summary,
div[data-testid="stExpander"] [data-testid="stExpanderDetails"] {
    background: #16212B !important;
    color: #D2DCE4 !important;
    border-color: #2D3D4A !important;
}
div[data-testid="stSelectbox"] > div > div {
    background: #111A23 !important;
    border-color: #40586C !important;
    color: #E9EEF3 !important;
}
div[data-testid="stSelectbox"] label p { color: #C1CCD6 !important; }
div[data-testid="stStatusWidget"] { background: #111A23 !important; border-color: #2D3D4A !important; }
div[data-testid="stStatusWidget"] * { color: #B9C5CE !important; }

/* Editorial forensic workspace: establish hierarchy with fewer panels. */
.fg-topbar {
    background: transparent !important; border: 0 !important; border-radius: 0 !important;
    box-shadow: none !important; padding: 8px 0 4px !important; margin-bottom: 8px !important;
}
.fg-topbar-row { min-height: 58px !important; }
.fg-brand-wrap { gap: 14px !important; }
.fg-brand-mark, .fg-brand-logo-img {
    width: 54px !important; height: 54px !important;
    border: 0 !important; border-radius: 0 !important; background: transparent !important; box-shadow: none !important;
}
.fg-brand-title { color: #F0F3F6 !important; font-size: 30px !important; font-weight: 750 !important; letter-spacing: -0.045em !important; line-height: 1.08 !important; }
.fg-topbar-subtitle { margin-top: 5px !important; color: #9DAAB6 !important; font-size: 13px !important; line-height: 1.4 !important; }

/* Tabs are text-led with one active underline. */
div[data-testid="stRadio"] > div[data-testid="stRadioGroup"],
div[data-testid="stRadio"] div[role="radiogroup"] {
    background: transparent !important; border: 0 !important; border-bottom: 1px solid #27343F !important;
    border-radius: 0 !important; box-shadow: none !important; gap: 24px !important; padding: 0 !important;
}
div[data-testid="stRadio"] label[data-testid="stRadioOption"],
div[data-testid="stRadio"] label[data-baseweb="radio"] {
    background: transparent !important; border: 0 !important; border-bottom: 2px solid transparent !important;
    border-radius: 0 !important; box-shadow: none !important; color: #9BA8B5 !important;
    padding: 12px 2px 11px !important; transition: color 140ms ease, border-color 140ms ease !important;
}
div[data-testid="stRadio"] label[data-testid="stRadioOption"] p,
div[data-testid="stRadio"] label[data-baseweb="radio"] p { color: inherit !important; }
div[data-testid="stRadio"] label[data-testid="stRadioOption"][aria-checked="true"],
div[data-testid="stRadio"] label[data-testid="stRadioOption"][data-selected="true"],
div[data-testid="stRadio"] label[data-testid="stRadioOption"]:has(input:checked),
div[data-testid="stRadio"] label[data-baseweb="radio"][aria-checked="true"],
div[data-testid="stRadio"] label[data-baseweb="radio"][data-selected="true"],
div[data-testid="stRadio"] label[data-baseweb="radio"]:has(input:checked) {
    background: transparent !important; border-bottom-color: #91AFC5 !important;
    color: #E9EEF3 !important; box-shadow: none !important;
}

/* One clear upload zone, without a frame around the entire widget. */
div[data-testid="stFileUploader"] {
    background: transparent !important; border: 0 !important; border-radius: 0 !important;
    box-shadow: none !important; margin: 10px 0 0 !important; padding: 0 !important;
}
div[data-testid="stFileUploader"] label[data-testid="stWidgetLabel"] p {
    color: #E3E9EE !important; font-size: 15px !important; font-weight: 650 !important;
}
div[data-testid="stFileUploader"] section[data-testid="stFileUploaderDropzone"] {
    min-height: 116px !important;
    background: linear-gradient(115deg, rgba(20,31,42,.78), rgba(15,23,31,.62)) !important;
    border: 1px dashed #405363 !important; border-radius: 10px !important;
    transition: background 160ms ease, border-color 160ms ease !important;
}
div[data-testid="stFileUploader"] section[data-testid="stFileUploaderDropzone"]:hover { background: #15212B !important; border-color: #7896AC !important; }
div[data-testid="stFileUploader"] div[data-testid="stFileUploaderDropzoneInstructions"] span,
div[data-testid="stFileUploader"] div[data-testid="stFileUploaderDropzoneInstructions"] small { color: #AAB6C1 !important; }

/* Scope note and benchmark actions sit directly on the page canvas. */
.fg-scope-note {
    background: transparent !important; border: 0 !important; border-radius: 0 !important;
    color: #8795A2 !important; font-size: 12px !important; margin: 10px 0 18px !important;
    padding: 0 !important; text-align: left !important;
}
.fg-divider-label { margin: 16px 0 10px !important; }
.fg-divider-line { background: #27333E !important; }
.fg-divider-text { color: #8F9CA8 !important; font-size: 10px !important; letter-spacing: .14em !important; }
div[data-testid="stHorizontalBlock"]:has(> div[data-testid="stColumn"]:nth-child(3)) > div[data-testid="stColumn"] button,
div[data-testid="stHorizontalBlock"]:has(> div[data-testid="column"]:nth-child(3)) > div[data-testid="column"] button {
    position: relative !important; min-height: 46px !important; background: transparent !important;
    border: 0 !important; border-bottom: 1px solid #2B3844 !important; border-radius: 0 !important;
    box-shadow: none !important; color: #D5DDE4 !important; justify-content: flex-start !important;
    padding: 10px 10px 10px 27px !important; text-align: left !important; transform: none !important;
}
div[data-testid="stHorizontalBlock"]:has(> div[data-testid="stColumn"]:nth-child(3)) > div[data-testid="stColumn"] button::before,
div[data-testid="stHorizontalBlock"]:has(> div[data-testid="column"]:nth-child(3)) > div[data-testid="column"] button::before {
    position: absolute; left: 10px; top: 50%; width: 7px; height: 7px; background: #8EA9BD;
    border-radius: 50%; content: ""; transform: translateY(-50%);
}
div[data-testid="stHorizontalBlock"]:has(> div[data-testid="stColumn"]:nth-child(3)) > div[data-testid="stColumn"]:first-child button::before,
div[data-testid="stHorizontalBlock"]:has(> div[data-testid="column"]:nth-child(3)) > div[data-testid="column"]:first-child button::before { background: #7FB28C; }
div[data-testid="stHorizontalBlock"]:has(> div[data-testid="stColumn"]:nth-child(3)) > div[data-testid="stColumn"]:nth-child(2) button::before,
div[data-testid="stHorizontalBlock"]:has(> div[data-testid="column"]:nth-child(3)) > div[data-testid="column"]:nth-child(2) button::before { background: #C47A82; }
div[data-testid="stHorizontalBlock"]:has(> div[data-testid="stColumn"]:nth-child(3)) > div[data-testid="stColumn"] button:hover,
div[data-testid="stHorizontalBlock"]:has(> div[data-testid="column"]:nth-child(3)) > div[data-testid="column"] button:hover {
    background: rgba(27,41,53,.52) !important; border-bottom-color: #718A9E !important;
    box-shadow: none !important; transform: none !important;
}

/* An understated idle prompt replaces the large ready-state card. */
.fg-ready-card {
    background: transparent !important; border: 0 !important; border-top: 1px solid #293641 !important;
    border-left: 0 !important; border-radius: 0 !important; box-shadow: none !important;
    margin-top: 24px !important; padding: 22px 2px 16px !important; text-align: left !important;
}
.fg-ready-title { font-size: 18px !important; font-weight: 700 !important; }
.fg-ready-desc { margin: 7px 0 12px !important; max-width: 620px; }
.fg-spec-row { justify-content: flex-start !important; gap: 18px !important; }
.fg-spec-chip, .fg-spec-chip-blue, .fg-spec-chip-teal, .fg-spec-chip-navy {
    background: transparent !important; border: 0 !important; border-radius: 0 !important;
    color: #9EACB8 !important; font-size: 11px !important; padding: 0 !important;
}
.fg-footer { margin-top: 10px !important; }
.fg-scope-disclaimer {
    background: transparent !important; border: 0 !important; border-top: 1px solid #202B35 !important;
    border-radius: 0 !important; color: #7F8C98 !important; font-size: 11px !important;
    padding: 12px 0 !important; text-align: left !important;
}

/* Charts, result rows, and tables use separators instead of nested cards. */
.fg-chart-card, .fg-panel {
    background: transparent !important; border: 0 !important; border-radius: 0 !important;
    box-shadow: none !important; padding: 18px 0 !important;
}
.fg-chart-card { margin-top: 14px !important; }
.fg-chart-subpanel {
    background: transparent !important; border: 0 !important; border-radius: 0 !important;
    padding: 16px 8px 14px 0 !important;
}
.fg-chart-subpanel + .fg-chart-subpanel {
    border-left: 1px solid #293641 !important; border-top: 0 !important; padding-left: 24px !important;
}
.fg-chart-title { margin-bottom: 20px !important; }
.fg-section-gap { margin: 28px 0 12px !important; }
.fg-section-title {
    border: 0 !important; color: #E2E8ED !important; font-size: 18px !important;
    font-weight: 700 !important; letter-spacing: -.02em !important; padding: 0 !important;
}
.fg-table-card { background: transparent !important; border: 0 !important; border-radius: 0 !important; box-shadow: none !important; padding: 0 !important; }
.fg-metrics-table { border-collapse: collapse !important; }
.fg-metrics-table th, .fg-metrics-table td {
    border-left: 0 !important; border-right: 0 !important; border-top: 0 !important;
    border-bottom: 1px solid #27343F !important;
}
.fg-metrics-table th {
    background: #151E27 !important; color: #AEBBC6 !important; font-size: 10px !important;
    letter-spacing: .04em !important; padding-top: 13px !important; padding-bottom: 13px !important;
}
.fg-metrics-table td { background: transparent !important; }
.fg-metrics-table tbody tr:nth-child(even) td { background: rgba(20,30,40,.42) !important; }
.fg-metrics-table tbody tr:hover td { background: rgba(35,51,65,.55) !important; }
.fg-result-card {
    background: transparent !important; border: 0 !important; border-top: 1px solid #293641 !important;
    border-radius: 0 !important; box-shadow: none !important; margin: 0 !important;
    padding: 16px 4px !important; transform: none !important;
}
.fg-result-card:hover { box-shadow: none !important; transform: none !important; }
.fg-sample-banner {
    background: transparent !important; border: 0 !important; border-left: 2px solid #829DB2 !important;
    border-radius: 0 !important; box-shadow: none !important;
}
.st-key-fg-benchmark-samples div[data-testid="stButton"] button {
    background: transparent !important; border: 0 !important; border-bottom: 1px solid #2B3844 !important;
    border-radius: 0 !important; box-shadow: none !important; color: #D5DDE4 !important;
    justify-content: flex-start !important; text-align: left !important; transform: none !important;
}
.st-key-fg-benchmark-samples div[data-testid="stButton"] button::before {
    width: 7px !important; height: 7px !important; background: #8EA9BD !important;
    border-radius: 50% !important; content: "" !important;
}
.st-key-fg-benchmark-samples [data-testid="stColumn"]:first-child button::before { background: #7FB28C !important; }
.st-key-fg-benchmark-samples [data-testid="stColumn"]:nth-child(2) button::before { background: #C47A82 !important; }
.st-key-fg-benchmark-samples div[data-testid="stButton"] button:hover {
    background: rgba(27,41,53,.52) !important; border-bottom-color: #718A9E !important;
    box-shadow: none !important; transform: none !important;
}
.st-key-fg-benchmark-samples {
    height: 100%; border-left: 1px solid #293641; margin: 0 !important; padding: 2px 0 0 24px !important;
}
.fg-sample-heading { display: flex; align-items: baseline; justify-content: space-between; gap: 12px; margin: 0 0 10px; }
.fg-sample-heading > span:first-child { color: #E3E9EE; font-size: 16px; font-weight: 650; letter-spacing: -.02em; }
.fg-sample-count { color: #7F8C98; font-family: 'JetBrains Mono', monospace; font-size: 10px; white-space: nowrap; }
.st-key-fg-benchmark-samples div[data-testid="stButton"] button {
    position: relative !important; display: flex !important; align-items: center !important;
    min-height: 43px !important; width: 100% !important; background: transparent !important;
    border: 0 !important; border-bottom: 1px solid #25313B !important; border-radius: 0 !important;
    box-shadow: none !important; color: #C8D2DB !important; padding: 9px 28px 9px 24px !important;
    text-align: left !important; transform: none !important;
}
.st-key-fg-benchmark-samples div[data-testid="stButton"] button::before {
    position: absolute !important; left: 4px !important; top: 50% !important;
    width: 7px !important; height: 7px !important; background: #8EA9BD !important;
    border: 0 !important; border-radius: 50% !important; content: "" !important;
    transform: translateY(-50%) !important;
}
.st-key-fg-benchmark-samples div[data-testid="stButton"] button > div {
    width: 100% !important; justify-content: flex-start !important;
}
.st-key-fg-benchmark-samples div[data-testid="stButton"] [data-testid="stMarkdownContainer"] {
    width: 100% !important; text-align: left !important;
}
.st-key-fg-benchmark-samples div[data-testid="stButton"] p { text-align: left !important; }
.st-key-fg-benchmark-samples .st-key-fg-sample-authentic div[data-testid="stButton"] button::before { background: #7FB28C !important; }
.st-key-fg-benchmark-samples .st-key-fg-sample-edited div[data-testid="stButton"] button::before { background: #C47A82 !important; }
.st-key-fg-benchmark-samples .st-key-fg-sample-generated div[data-testid="stButton"] button::before { background: #8EA9BD !important; }
.st-key-fg-benchmark-samples div[data-testid="stButton"] button::after {
    position: absolute !important; right: 5px !important; top: 50% !important; color: #738393 !important;
    content: "→" !important; font-size: 15px !important; transform: translateY(-50%) !important;
}
.st-key-fg-benchmark-samples div[data-testid="stButton"] button:hover {
    background: rgba(27,41,53,.48) !important; border-bottom-color: #718A9E !important;
    color: #F0F3F6 !important; box-shadow: none !important; transform: none !important;
}

@media (max-width: 1120px) and (min-width: 761px) {
    .fg-exhibit-meta {
        font-size: 9.5px !important;
        padding: 10px 11px !important;
        letter-spacing: -0.02em !important;
    }
    .st-key-fg-exhibit-stage div[role="tablist"],
    .st-key-fg-exhibit-stage div[data-baseweb="tab-list"] {
        gap: 6px !important;
    }
    .st-key-fg-exhibit-stage button[role="tab"],
    .st-key-fg-exhibit-stage button[data-baseweb="tab"],
    .st-key-fg-exhibit-stage button[role="tab"] p,
    .st-key-fg-exhibit-stage button[data-baseweb="tab"] p {
        font-size: 10.6px !important;
        margin: 0 !important;
    }
    .st-key-fg-exhibit-stage button[role="tab"],
    .st-key-fg-exhibit-stage button[data-baseweb="tab"] {
        padding-left: 0 !important;
        padding-right: 0 !important;
    }
}

@media (max-width: 760px) {
    .fg-topbar { padding-top: 2px !important; }
    .fg-brand-mark, .fg-brand-logo-img { width: 46px !important; height: 46px !important; }
    .fg-brand-title { font-size: 25px !important; }
    .fg-topbar-subtitle { max-width: 72vw; font-size: 12px !important; }
    div[data-testid="stRadio"] > div[data-testid="stRadioGroup"],
    div[data-testid="stRadio"] div[role="radiogroup"] { gap: 16px !important; }
    .fg-spec-row { flex-wrap: wrap !important; gap: 8px 14px !important; }
    .st-key-fg-benchmark-samples {
        border-left: 0; border-top: 1px solid #293641; margin-top: 18px !important;
        padding: 16px 0 0 !important;
    }
    .fg-chart-subpanel + .fg-chart-subpanel {
        border-left: 0 !important; border-top: 1px solid #293641 !important; padding-left: 0 !important;
    }
}
/* Give the ink canvas a little of ForgeGuard's cool blue depth. */
html, body { background-color: #0D141D !important; }
.stApp {
    background-color: #0D141D !important;
    background-image:
        radial-gradient(ellipse 62% 58% at 9% 1%, rgba(42, 91, 128, .20), transparent 72%),
        radial-gradient(ellipse 46% 50% at 96% 52%, rgba(61, 68, 110, .10), transparent 76%),
        linear-gradient(145deg, #101923 0%, #0D141D 54%, #0B1219 100%) !important;
    background-attachment: fixed !important;
}
[data-testid="stAppViewContainer"], [data-testid="stMain"], [data-testid="stMainBlockContainer"] {
    background: transparent !important;
}
.fg-chart-legend { gap: 16px !important; }
.fg-signal-key { color: #BECBD5 !important; font-size: 11px !important; gap: 7px !important; }
.fg-signal-key > span { width: 9px !important; height: 9px !important; border-radius: 2px !important; opacity: 1 !important; }
.fg-signal-key-accuracy > span { background: #68B7CA !important; }
.fg-signal-key-fast > span { background: #B9D5E2 !important; }
.fg-signal-key-mid > span { background: #89ABC0 !important; }
.fg-signal-key-slow > span { background: #5E8097 !important; }
.fg-fill-acc, .fg-fill-acc-mid, .fg-fill-acc-low { background: #68B7CA !important; background-image: none !important; }
.fg-fill-fast { background: #B9D5E2 !important; background-image: none !important; }
.fg-fill-mid { background: #89ABC0 !important; background-image: none !important; }
.fg-fill-slow { background: #5E8097 !important; background-image: none !important; }
/* A deep indigo canvas with layered light and a subtle forensic scan motif. */
[data-testid="stMainBlockContainer"] { max-width: 1320px !important; }
.stApp {
    background-color: #0A1020 !important;
    background-image:
        radial-gradient(ellipse 62% 56% at 10% 1%, rgba(24,145,205,.38), transparent 72%),
        radial-gradient(ellipse 54% 53% at 94% 8%, rgba(118,76,207,.32), transparent 76%),
        radial-gradient(ellipse 58% 58% at 50% 100%, rgba(36,81,155,.21), transparent 78%),
        radial-gradient(circle at 78% 20%, transparent 0 142px, rgba(78,196,235,.115) 143px 144px, transparent 145px 207px, rgba(136,112,232,.12) 208px 209px, transparent 210px 278px, rgba(89,171,230,.085) 279px 280px, transparent 281px),
        linear-gradient(rgba(130,174,226,.045) 1px, transparent 1px),
        linear-gradient(90deg, rgba(130,174,226,.045) 1px, transparent 1px),
        linear-gradient(145deg, #101A2B 0%, #0D1524 52%, #0A1020 100%) !important;
    background-size: auto, auto, auto, auto, 48px 48px, 48px 48px, cover !important;
    background-repeat: no-repeat, no-repeat, no-repeat, no-repeat, repeat, repeat, no-repeat !important;
    background-attachment: fixed !important;
}

/* One atmospheric hero unites upload and benchmark actions. */
.st-key-fg-analysis-hero {
    position: relative !important; isolation: isolate !important; overflow: hidden !important;
    margin: 18px 0 22px !important; padding: 25px 28px 22px !important;
    border: 1px solid rgba(111,164,211,.34) !important; border-radius: 20px !important;
    background: linear-gradient(128deg, rgba(20,39,63,.96), rgba(16,27,47,.94) 56%, rgba(30,25,58,.92)) !important;
    box-shadow: 0 24px 68px rgba(0,0,0,.3), inset 0 1px 0 rgba(191,222,247,.08) !important;
}
.st-key-fg-analysis-hero::before {
    position: absolute; z-index: -1; top: -55%; right: -8%; width: 68%; height: 180%;
    background: radial-gradient(ellipse at 28% 44%, rgba(29,171,216,.30), transparent 42%),
                radial-gradient(ellipse at 72% 38%, rgba(117,91,226,.28), transparent 50%);
    content: ""; filter: blur(16px); pointer-events: none;
}
.st-key-fg-analysis-hero::after {
    position: absolute; z-index: -1; top: 0; right: 0; width: 45%; height: 100%;
    background-image: radial-gradient(circle, rgba(151,198,238,.52) 1px, transparent 1.5px);
    background-size: 24px 24px; content: "";
    mask-image: linear-gradient(90deg, transparent, rgba(0,0,0,.8)); opacity: .24; pointer-events: none;
}
.st-key-fg-analysis-hero > div[data-testid="stHorizontalBlock"],
.st-key-fg-analysis-hero [data-testid="stColumn"] { position: relative; z-index: 1; background: transparent !important; }
.fg-hero-heading { margin: 0 0 17px; }
.fg-hero-kicker { display: block; margin-bottom: 7px; color: #76CDE4; font: 600 10px/1.3 'JetBrains Mono', monospace; letter-spacing: .17em; }
.fg-hero-title { color: #F4F7FB; font-size: 26px; font-weight: 750; letter-spacing: -.04em; line-height: 1.1; }
.fg-hero-copy { margin-top: 6px; color: #A8BBD0; font-size: 13px; }
.st-key-fg-benchmark-samples { border-left-color: rgba(130,157,220,.42) !important; }
.fg-sample-heading > span:first-child { color: #E7EAF6 !important; }
.fg-sample-count { color: #A6A3D1 !important; }
.st-key-fg-benchmark-samples div[data-testid="stButton"] button { border-bottom-color: rgba(133,153,194,.2) !important; color: #D5DEEC !important; }
.st-key-fg-benchmark-samples div[data-testid="stButton"] button::after { color: #86B9DB !important; }
.st-key-fg-benchmark-samples .st-key-fg-sample-generated div[data-testid="stButton"] button::before { background: #8E9AE9 !important; }

/* Stronger cool color on the primary upload action. */
div[data-testid="stFileUploader"] section[data-testid="stFileUploaderDropzone"] {
    background: linear-gradient(135deg, rgba(25,54,84,.82), rgba(17,32,54,.62)) !important;
    border: 1px dashed rgba(103,181,224,.62) !important; border-radius: 13px !important;
    box-shadow: inset 0 1px 0 rgba(187,224,248,.06) !important;
}
div[data-testid="stFileUploader"] button[data-testid="stBaseButton-secondary"] {
    background: linear-gradient(125deg, #288DC5, #4B68D0) !important;
    border: 1px solid rgba(124,190,236,.45) !important; border-radius: 9px !important;
    box-shadow: 0 7px 20px rgba(45,117,197,.26) !important; color: #F7FBFF !important;
}
div[data-testid="stFileUploader"] button[data-testid="stBaseButton-secondary"]:hover {
    background: linear-gradient(125deg, #39A7DA, #627BE0) !important;
    box-shadow: 0 9px 26px rgba(52,137,218,.34) !important;
}
.fg-topbar { position: relative !important; padding-bottom: 17px !important; }
.fg-topbar::after {
    position: absolute; right: 0; bottom: 0; left: 0; height: 1px;
    background: linear-gradient(90deg, rgba(70,185,220,.55), rgba(112,97,205,.28) 58%, transparent 96%);
    content: "";
}
.fg-brand-mark {
    border: 1px solid rgba(102,176,225,.55) !important; border-radius: 14px !important;
    background: linear-gradient(145deg, rgba(26,49,80,.88), rgba(34,31,67,.76)) !important;
    box-shadow: 0 0 34px rgba(42,160,207,.2), 0 10px 28px rgba(0,0,0,.28) !important;
}

/* One polished analytics surface; its chart columns remain open inside. */
.fg-chart-card {
    position: relative !important; overflow: hidden !important;
    background: radial-gradient(ellipse 55% 70% at 97% 0%, rgba(88,91,192,.16), transparent 74%),
                linear-gradient(132deg, rgba(19,34,55,.95), rgba(17,25,43,.94)) !important;
    border: 1px solid rgba(93,149,197,.32) !important; border-radius: 18px !important;
    box-shadow: 0 22px 56px rgba(0,0,0,.26), inset 0 1px 0 rgba(172,210,239,.06) !important;
    padding: 24px 27px !important;
}
.fg-chart-subpanel + .fg-chart-subpanel { border-left-color: rgba(111,148,202,.34) !important; }
.fg-chart-legend { gap: 17px !important; }
.fg-signal-key { color: #C8D6E5 !important; }
.fg-signal-key-accuracy > span { background: #55BED8 !important; }
.fg-signal-key-fast > span { background: #B9E6F2 !important; }
.fg-signal-key-mid > span { background: #738FE1 !important; }
.fg-signal-key-slow > span { background: #7974D1 !important; }
.fg-fill-acc, .fg-fill-acc-mid, .fg-fill-acc-low { background: #55BED8 !important; background-image: none !important; }
.fg-fill-fast { background: #B9E6F2 !important; background-image: none !important; }
.fg-fill-mid { background: #738FE1 !important; background-image: none !important; }
.fg-fill-slow { background: #7974D1 !important; background-image: none !important; }
.fg-val-acc { color: #A6E0EC !important; }
.fg-val-fast { color: #D5F1F7 !important; }
.fg-val-mid { color: #AFC1F3 !important; }
.fg-val-slow { color: #B5B2EF !important; }
@media (max-width: 1120px) and (min-width: 761px) {
    .fg-exhibit-meta {
        font-size: 9.5px !important;
        padding: 10px 11px !important;
        letter-spacing: -0.02em !important;
    }
    .st-key-fg-exhibit-stage div[role="tablist"],
    .st-key-fg-exhibit-stage div[data-baseweb="tab-list"] {
        gap: 6px !important;
    }
    .st-key-fg-exhibit-stage button[role="tab"],
    .st-key-fg-exhibit-stage button[data-baseweb="tab"],
    .st-key-fg-exhibit-stage button[role="tab"] p,
    .st-key-fg-exhibit-stage button[data-baseweb="tab"] p {
        font-size: 10.6px !important;
        margin: 0 !important;
    }
    .st-key-fg-exhibit-stage button[role="tab"],
    .st-key-fg-exhibit-stage button[data-baseweb="tab"] {
        padding-left: 0 !important;
        padding-right: 0 !important;
    }
}

@media (max-width: 760px) {
    [data-testid="stMainBlockContainer"] { max-width: 100% !important; padding-left: 14px !important; padding-right: 14px !important; }
    .st-key-fg-analysis-hero { padding: 18px 16px !important; border-radius: 16px !important; }
    .fg-hero-title { font-size: 23px; }
    .fg-chart-card { padding: 18px 15px !important; border-radius: 15px !important; }
    .st-key-fg-analysis-hero::after { width: 75%; opacity: .15; }
}



/* Fluid Aurora Forensics Workspace — Unified Token & Polish Layer */
:root {
    --fg-bg: #080D1A;
    --fg-surface: rgba(14, 25, 45, 0.56);
    --fg-surface-muted: rgba(18, 32, 56, 0.56);
    --fg-surface-subtle: rgba(130, 165, 215, 0.14);
    --fg-border: rgba(124, 163, 212, 0.18);
    --fg-border-strong: rgba(132, 174, 226, 0.30);

    --fg-ink: #F1F6FE;
    --fg-ink-2: #D1DFEE;
    --fg-muted: #9CB2CC;
    --fg-subtle: #7B92AE;

    --fg-accent: #62B9FF;
    --fg-accent-hover: #8FD0FF;
    --fg-accent-soft: rgba(56, 139, 224, 0.16);
    --fg-accent-border: rgba(105, 190, 248, 0.36);

    --fg-authentic: #45D8B4;
    --fg-authentic-bg: rgba(18, 66, 62, 0.42);
    --fg-authentic-border: rgba(69, 216, 180, 0.36);

    --fg-forged: #FF718C;
    --fg-forged-bg: rgba(78, 24, 42, 0.42);
    --fg-forged-border: rgba(255, 113, 140, 0.36);

    --fg-warning: #F5BF62;
    --fg-warning-bg: rgba(64, 46, 18, 0.46);
    --fg-warning-border: rgba(245, 191, 98, 0.34);

    --fg-info: #69C8F2;
    --fg-info-bg: rgba(16, 56, 78, 0.42);
    --fg-info-border: rgba(105, 200, 242, 0.34);

    --fg-sans: "Plus Jakarta Sans", -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
    --fg-mono: "JetBrains Mono", ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;

    --fg-shadow-xs: 0 2px 8px rgba(3, 8, 18, 0.22);
    --fg-shadow-sm: 0 8px 24px rgba(3, 8, 18, 0.26);
    --fg-shadow-md: 0 16px 40px rgba(3, 8, 18, 0.32);
}

html, body, [class*="css"] {
    font-family: var(--fg-sans) !important;
    color: var(--fg-ink) !important;
}

html, body {
    background-color: #080D1A !important;
}

.stApp {
    background-color: #091022 !important;
    background-image:
        url("data:image/jpeg;base64,__FG_SILK_BOTTOM__"),
        url("data:image/jpeg;base64,__FG_SILK_PRISM_AMBIENT__"),
        url("data:image/svg+xml;base64,__FG_BACKGROUND_ART__"),
        radial-gradient(ellipse 58% 52% at 10% 12%, rgba(22, 168, 228, 0.34), transparent 72%),
        radial-gradient(ellipse 56% 52% at 90% 10%, rgba(128, 86, 236, 0.32), transparent 72%),
        radial-gradient(ellipse 46% 44% at 82% 56%, rgba(42, 118, 240, 0.22), transparent 74%),
        radial-gradient(ellipse 74% 48% at 46% 100%, rgba(28, 102, 198, 0.28), transparent 74%),
        linear-gradient(155deg, #0D182E 0%, #0A1224 46%, #091022 76%, #0D162C 100%) !important;
    background-size:
        min(740px, 58vw) auto,
        min(520px, 38vw) auto,
        cover,
        100% 100%,
        100% 100%,
        100% 100%,
        100% 100%,
        cover !important;
    background-repeat: no-repeat, no-repeat, no-repeat, no-repeat, no-repeat, no-repeat, no-repeat, no-repeat !important;
    background-position: -3% 105%, 104% 84%, center, 0% 0%, 0% 0%, 0% 0%, 0% 0%, center !important;
    background-blend-mode: screen, screen, normal, normal, normal, normal, normal, normal !important;
    background-attachment: fixed !important;
    animation: none !important;
}

[data-testid="stAppViewContainer"],
[data-testid="stMain"] {
    background: transparent !important;
    color: var(--fg-ink) !important;
}

.block-container,
[data-testid="stMainBlockContainer"] {
    background: transparent !important;
    color: var(--fg-ink) !important;
    max-width: 1320px !important;
    padding: 0.95rem 2.25rem 2rem !important;
}

/* Masthead & Square Brand Emblem */
.fg-topbar {
    position: relative !important;
    background: transparent !important;
    border: 0 !important;
    border-radius: 0 !important;
    box-shadow: none !important;
    padding: 4px 0 14px !important;
    margin-bottom: 6px !important;
}
.fg-topbar::after {
    position: absolute;
    right: 0;
    bottom: 0;
    left: 0;
    height: 1px;
    background: linear-gradient(90deg, rgba(72, 188, 228, 0.45) 0%, rgba(122, 102, 214, 0.24) 55%, transparent 96%) !important;
    content: "";
}
.fg-topbar-row {
    min-height: 56px !important;
    justify-content: flex-start !important;
}
.fg-brand-wrap {
    gap: 16px !important;
    align-items: center !important;
    min-width: 0 !important;
}
.fg-brand-mark {
    position: relative !important;
    width: 56px !important;
    height: 56px !important;
    flex: 0 0 56px !important;
    padding: 0 !important;
    border-radius: 15px !important;
    overflow: hidden !important;
    display: inline-flex !important;
    align-items: center !important;
    justify-content: center !important;
    border: 1px solid rgba(114, 204, 248, 0.36) !important;
    background:
        radial-gradient(circle at 28% 22%, rgba(86, 214, 255, 0.22), transparent 62%),
        linear-gradient(145deg, rgba(16, 36, 68, 0.72), rgba(32, 26, 74, 0.64)) !important;
    box-shadow:
        0 0 28px rgba(46, 174, 232, 0.20),
        0 10px 24px rgba(3, 8, 18, 0.34),
        inset 0 1px 0 rgba(255, 255, 255, 0.14) !important;
    backdrop-filter: blur(10px) !important;
    transition: border-color 220ms ease, box-shadow 220ms ease, transform 220ms ease !important;
}
.fg-brand-mark::after {
    content: "";
    position: absolute;
    inset: 0;
    background: linear-gradient(115deg, transparent 25%, rgba(165, 232, 255, 0.20) 50%, transparent 75%);
    transform: translateX(-130%);
    transition: transform 520ms ease;
    pointer-events: none;
}
.fg-topbar:hover .fg-brand-mark {
    border-color: rgba(125, 224, 255, 0.56) !important;
    box-shadow:
        0 0 34px rgba(64, 198, 252, 0.30),
        0 12px 26px rgba(3, 8, 18, 0.38),
        inset 0 1px 0 rgba(255, 255, 255, 0.20) !important;
}
.fg-topbar:hover .fg-brand-mark::after {
    transform: translateX(130%);
}
.fg-brand-svg {
    width: 46px !important;
    height: 46px !important;
    display: block !important;
    filter: drop-shadow(0 0 12px rgba(104, 222, 255, 0.34));
}
.fg-brand-logo-img {
    width: 100% !important;
    height: 100% !important;
    object-fit: cover !important;
    border-radius: 0 !important;
    display: block !important;
}
.fg-brand-text {
    min-width: 0 !important;
    flex: 1 !important;
}
.fg-brand-title {
    color: #F4F8FF !important;
    font-size: 28px !important;
    font-weight: 800 !important;
    letter-spacing: -0.035em !important;
    line-height: 1.08 !important;
}
.fg-topbar-subtitle {
    margin-top: 4px !important;
    max-width: 960px !important;
    color: #B9CBE0 !important;
    font-size: 13px !important;
    font-weight: 500 !important;
    line-height: 1.42 !important;
    letter-spacing: 0.005em !important;
}

/* Segmented Top Navigation (Full-Width Baseline, Clean Hover) */
div[data-testid="stElementContainer"]:has(> div[data-testid="stRadio"]),
div[data-testid="stRadio"],
div[data-testid="stRadio"] > div,
div[data-testid="stRadio"] > div[data-testid="stRadioGroup"],
div[data-testid="stRadio"] div[role="radiogroup"] {
    width: 100% !important;
    max-width: 100% !important;
}
div[data-testid="stRadio"] {
    margin: 0 0 14px 0 !important;
}
div[data-testid="stRadio"] > div[data-testid="stRadioGroup"],
div[data-testid="stRadio"] div[role="radiogroup"] {
    display: flex !important;
    width: 100% !important;
    background: transparent !important;
    border: 0 !important;
    border-bottom: 1px solid rgba(132, 163, 211, 0.16) !important;
    border-radius: 0 !important;
    box-shadow: none !important;
    gap: 28px !important;
    padding: 0 !important;
}
div[data-testid="stRadio"] label[data-testid="stRadioOption"],
div[data-testid="stRadio"] label[data-baseweb="radio"] {
    background: transparent !important;
    border: 0 !important;
    border-bottom: 2px solid transparent !important;
    border-radius: 0 !important;
    box-shadow: none !important;
    color: #9EB4CE !important;
    padding: 10px 2px 11px !important;
    margin-bottom: -1px !important;
    min-height: 40px !important;
    transition: color 150ms ease, border-color 150ms ease !important;
}
div[data-testid="stRadio"] label[data-testid="stRadioOption"] p,
div[data-testid="stRadio"] label[data-baseweb="radio"] p {
    color: inherit !important;
    font-size: 13.5px !important;
}
div[data-testid="stRadio"] label[data-testid="stRadioOption"]::before,
div[data-testid="stRadio"] label[data-baseweb="radio"]::before {
    background-color: #90A8C4 !important;
    transition: background-color 150ms ease !important;
}
div[data-testid="stRadio"] label[data-testid="stRadioOption"]:hover,
div[data-testid="stRadio"] label[data-baseweb="radio"]:hover {
    background: transparent !important;
    color: #E2EEFA !important;
    border-bottom-color: rgba(105, 200, 242, 0.35) !important;
}
div[data-testid="stRadio"] label[data-testid="stRadioOption"]:hover::before,
div[data-testid="stRadio"] label[data-baseweb="radio"]:hover::before {
    background-color: #B4D7F4 !important;
}
div[data-testid="stRadio"] label[data-testid="stRadioOption"][aria-checked="true"],
div[data-testid="stRadio"] label[data-testid="stRadioOption"][data-selected="true"],
div[data-testid="stRadio"] label[data-testid="stRadioOption"]:has(input:checked),
div[data-testid="stRadio"] label[data-baseweb="radio"][aria-checked="true"],
div[data-testid="stRadio"] label[data-baseweb="radio"][data-selected="true"],
div[data-testid="stRadio"] label[data-baseweb="radio"]:has(input:checked) {
    background: transparent !important;
    background-image: none !important;
    border-bottom-color: #69C8F2 !important;
    color: #F4F8FF !important;
    box-shadow: none !important;
}
div[data-testid="stRadio"] label[data-testid="stRadioOption"][aria-checked="true"] p,
div[data-testid="stRadio"] label[data-testid="stRadioOption"][data-selected="true"] p,
div[data-testid="stRadio"] label[data-testid="stRadioOption"]:has(input:checked) p,
div[data-testid="stRadio"] label[data-baseweb="radio"][aria-checked="true"] p,
div[data-testid="stRadio"] label[data-baseweb="radio"][data-selected="true"] p,
div[data-testid="stRadio"] label[data-baseweb="radio"]:has(input:checked) p {
    color: #F4F8FF !important;
    font-weight: 700 !important;
}
div[data-testid="stRadio"] label[data-testid="stRadioOption"][aria-checked="true"]::before,
div[data-testid="stRadio"] label[data-testid="stRadioOption"][data-selected="true"]::before,
div[data-testid="stRadio"] label[data-testid="stRadioOption"]:has(input:checked)::before,
div[data-testid="stRadio"] label[data-baseweb="radio"][aria-checked="true"]::before,
div[data-testid="stRadio"] label[data-baseweb="radio"][data-selected="true"]::before,
div[data-testid="stRadio"] label[data-baseweb="radio"]:has(input:checked)::before {
    background-color: #69C8F2 !important;
}

/* Hero Split & Seamless 3D Wave Feathering */
.st-key-fg-analysis-hero {
    position: relative !important;
    isolation: auto !important;
    z-index: auto !important;
    overflow: visible !important;
    margin: 6px 0 6px !important;
    padding: 2px 0 !important;
    border: 0 !important;
    border-radius: 0 !important;
    background: transparent !important;
    box-shadow: none !important;
}
.st-key-fg-analysis-hero::before,
.st-key-fg-analysis-hero::after {
    content: none !important;
}
.st-key-fg-analysis-hero > div[data-testid="stHorizontalBlock"] {
    position: static !important;
    isolation: auto !important;
    z-index: auto !important;
    align-items: center !important;
    gap: 36px !important;
}
.st-key-fg-analysis-hero [data-testid="stColumn"],
.st-key-fg-analysis-hero [data-testid="stElementContainer"],
.st-key-fg-analysis-hero [data-testid="stMarkdownContainer"] {
    position: static !important;
    isolation: auto !important;
    z-index: auto !important;
    overflow: visible !important;
    background: transparent !important;
}

.fg-forensic-art {
    min-height: 258px;
    height: 258px;
    width: 100%;
    margin: 0;
    background-color: transparent;
    background-image: url("data:image/jpeg;base64,__FG_HERO_IMAGE__");
    background-size: cover;
    background-position: 50% 54%;
    background-repeat: no-repeat;
    mix-blend-mode: screen;
    filter: brightness(0.84) contrast(1.18) saturate(1.12);
    opacity: 0.96;
    -webkit-mask-image: radial-gradient(
        ellipse 49% 47% at 50% 50%,
        rgba(0, 0, 0, 1) 0%,
        rgba(0, 0, 0, 0.92) 30%,
        rgba(0, 0, 0, 0.62) 55%,
        rgba(0, 0, 0, 0.24) 76%,
        rgba(0, 0, 0, 0.05) 89%,
        transparent 98%
    );
    mask-image: radial-gradient(
        ellipse 49% 47% at 50% 50%,
        rgba(0, 0, 0, 1) 0%,
        rgba(0, 0, 0, 0.92) 30%,
        rgba(0, 0, 0, 0.62) 55%,
        rgba(0, 0, 0, 0.24) 76%,
        rgba(0, 0, 0, 0.05) 89%,
        transparent 98%
    );
    animation: fg-art-float 9.5s ease-in-out infinite;
}
@keyframes fg-art-float {
    0%, 100% {
        transform: perspective(900px) translate3d(0, 0, 0) rotateX(0deg) rotateY(0deg) scale(1);
        filter: brightness(0.84) contrast(1.18) saturate(1.12);
    }
    50% {
        transform: perspective(900px) translate3d(0, -8px, 0) rotateX(1.6deg) rotateY(-2.2deg) scale(1.04);
        filter: brightness(0.95) contrast(1.20) saturate(1.18);
    }
}

/* Concept C: Deep-Space Bioluminescent Bokeh Field (Zero Circles/Strokes) */
.fg-bokeh-field {
    position: fixed;
    inset: 0;
    pointer-events: none;
    overflow: hidden;
}
.fg-bokeh-orb {
    position: absolute;
    border-radius: 50%;
    border: 0;
    filter: blur(26px);
    mix-blend-mode: screen;
    will-change: transform, opacity;
    animation: fg-bokeh-rise 22s ease-in-out infinite;
}
.fg-bokeh-1 { left: 6%;  top: 72%; width: 170px; height: 170px; background: radial-gradient(circle, rgba(86, 204, 248, 0.16) 0%, transparent 70%); animation-duration: 21s; animation-delay: -4s; }
.fg-bokeh-2 { left: 24%; top: 34%; width: 130px; height: 130px; background: radial-gradient(circle, rgba(148, 108, 250, 0.14) 0%, transparent 70%); animation-duration: 25s; animation-delay: -11s; }
.fg-bokeh-3 { left: 46%; top: 82%; width: 210px; height: 210px; background: radial-gradient(circle, rgba(56, 168, 255, 0.14) 0%, transparent 70%); animation-duration: 28s; animation-delay: -7s; }
.fg-bokeh-4 { left: 74%; top: 64%; width: 185px; height: 185px; background: radial-gradient(circle, rgba(168, 123, 255, 0.15) 0%, transparent 70%); animation-duration: 23s; animation-delay: -15s; }
.fg-bokeh-5 { left: 88%; top: 24%; width: 145px; height: 145px; background: radial-gradient(circle, rgba(72, 224, 248, 0.14) 0%, transparent 70%); animation-duration: 26s; animation-delay: -2s; }
.fg-bokeh-6 { left: 14%; top: 18%; width: 115px; height: 115px; background: radial-gradient(circle, rgba(98, 185, 255, 0.12) 0%, transparent 70%); animation-duration: 19s; animation-delay: -9s; }
.fg-bokeh-7 { left: 60%; top: 16%; width: 155px; height: 155px; background: radial-gradient(circle, rgba(130, 88, 245, 0.13) 0%, transparent 70%); animation-duration: 29s; animation-delay: -18s; }
.fg-bokeh-8 { left: 34%; top: 56%; width: 125px; height: 125px; background: radial-gradient(circle, rgba(94, 234, 212, 0.11) 0%, transparent 70%); animation-duration: 24s; animation-delay: -6s; }
@keyframes fg-bokeh-rise {
    0%, 100% { transform: translate3d(0, 0, 0) scale(1); opacity: 0.72; }
    50% { transform: translate3d(16px, -42px, 0) scale(1.09); opacity: 1; }
}

/* Upload Dropzone & File Chip */
div[data-testid="stFileUploader"] {
    background: transparent !important;
    border: 0 !important;
    border-radius: 0 !important;
    box-shadow: none !important;
    margin: 0 !important;
    padding: 0 !important;
}
div[data-testid="stFileUploader"] label[data-testid="stWidgetLabel"] {
    margin-bottom: 10px !important;
}
div[data-testid="stFileUploader"] label[data-testid="stWidgetLabel"] p {
    color: #ECF3FC !important;
    font-size: 15px !important;
    font-weight: 700 !important;
    letter-spacing: -0.015em !important;
}
div[data-testid="stFileUploader"] [data-testid="stTooltipIcon"] svg,
div[data-testid="stFileUploader"] [data-testid="stTooltipHoverTarget"] svg,
div[data-testid="stFileUploader"] label[data-testid="stWidgetLabel"] svg {
    color: rgba(154, 180, 212, 0.68) !important;
    fill: rgba(154, 180, 212, 0.68) !important;
    transition: color 150ms ease, fill 150ms ease !important;
}
div[data-testid="stFileUploader"] [data-testid="stTooltipIcon"]:hover svg,
div[data-testid="stFileUploader"] [data-testid="stTooltipHoverTarget"]:hover svg {
    color: #93D5FF !important;
    fill: #93D5FF !important;
}
div[data-testid="stFileUploader"] section[data-testid="stFileUploaderDropzone"] {
    position: relative !important;
    overflow: hidden !important;
    min-height: 126px !important;
    padding: 20px 24px !important;
    background: linear-gradient(140deg, rgba(13, 25, 48, 0.88) 0%, rgba(10, 18, 36, 0.92) 100%) !important;
    border: 1px solid rgba(116, 174, 236, 0.24) !important;
    border-radius: 16px !important;
    box-shadow: inset 0 1px 0 rgba(190, 226, 255, 0.08), 0 14px 34px rgba(3, 8, 18, 0.34) !important;
    transition: border-color 180ms ease, background 180ms ease, box-shadow 180ms ease !important;
    animation: none !important;
}
div[data-testid="stFileUploader"] section[data-testid="stFileUploaderDropzone"]::before {
    content: "";
    position: absolute;
    top: 0;
    left: 0;
    right: 0;
    height: 1.5px;
    pointer-events: none;
    background: linear-gradient(90deg, transparent 18%, rgba(94, 234, 212, 0.85) 42%, rgba(98, 185, 255, 0.92) 52%, rgba(168, 123, 255, 0.85) 62%, transparent 82%);
    animation: none !important;
}
div[data-testid="stFileUploader"] section[data-testid="stFileUploaderDropzone"]:hover {
    background: linear-gradient(140deg, rgba(16, 30, 56, 0.92) 0%, rgba(12, 22, 42, 0.95) 100%) !important;
    border-color: rgba(124, 198, 248, 0.46) !important;
    box-shadow: inset 0 1px 0 rgba(210, 238, 255, 0.12), 0 16px 38px rgba(3, 8, 18, 0.38) !important;
}
div[data-testid="stFileUploader"] div[data-testid="stFileUploaderDropzoneInstructions"] span,
div[data-testid="stFileUploader"] div[data-testid="stFileUploaderDropzoneInstructions"] small {
    color: #AFC1D6 !important;
    font-size: 12.5px !important;
}
div[data-testid="stFileUploader"] button[data-testid="stBaseButton-secondary"] {
    background: linear-gradient(95deg, #1EA7EC 0%, #5874F6 100%) !important;
    border: 1px solid rgba(154, 216, 255, 0.40) !important;
    border-radius: 10px !important;
    box-shadow: 0 8px 22px rgba(42, 132, 230, 0.32), inset 0 1px 0 rgba(255, 255, 255, 0.22) !important;
    color: #F7FBFF !important;
    font-weight: 700 !important;
    min-height: 42px !important;
    padding: 0 26px !important;
    transition: filter 160ms ease, transform 160ms ease, box-shadow 160ms ease !important;
}
div[data-testid="stFileUploader"] button[data-testid="stBaseButton-secondary"]:hover {
    background: linear-gradient(95deg, #1EA7EC 0%, #5874F6 100%) !important;
    filter: brightness(1.08) !important;
    transform: translateY(-1px) !important;
    border-color: rgba(168, 224, 255, 0.62) !important;
    box-shadow: 0 10px 28px rgba(46, 152, 238, 0.42), inset 0 1px 0 rgba(255, 255, 255, 0.28) !important;
}
div[data-testid="stFileChip"] {
    background: rgba(15, 29, 52, 0.72) !important;
    border: 1px solid rgba(124, 163, 212, 0.24) !important;
    border-radius: 9px !important;
    box-shadow: var(--fg-shadow-xs) !important;
}
div[data-testid="stFileChip"] > div:first-child {
    background: rgba(56, 139, 224, 0.18) !important;
    border-color: rgba(105, 190, 248, 0.34) !important;
    color: #8FD0FF !important;
}
div[data-testid="stFileChip"] > div:first-child svg {
    fill: #8FD0FF !important;
    color: #8FD0FF !important;
}
div[data-testid="stFileChipName"] {
    color: #F1F6FE !important;
}
div[data-testid="stFileChip"] .stFileChipName + div,
div[data-testid="stFileChip"] > div:nth-child(2) > div:last-child {
    color: #8FA5BF !important;
}
div[data-testid="stFileChip"] small button svg,
div[data-testid="stFileChipDeleteBtn"] button svg {
    fill: #8FA5BF !important;
}
div[data-testid="stFileChip"] small button:hover svg,
div[data-testid="stFileChipDeleteBtn"] button:hover svg {
    fill: #FF718C !important;
}
.fg-scope-note {
    background: transparent !important;
    border: 0 !important;
    border-radius: 0 !important;
    padding: 0 !important;
    margin: 10px 0 0 !important;
    text-align: left !important;
    color: #8CA3BE !important;
    font-size: 12px !important;
    letter-spacing: 0.01em !important;
}

/* Benchmark Sample Strip (Crisp Column Dividers, Zero Arrow Collision) */
.st-key-fg-benchmark-samples {
    height: auto !important;
    margin: 12px 0 12px !important;
    padding: 11px 0 9px !important;
    border-top: 1px solid rgba(132, 163, 211, 0.20) !important;
    border-bottom: 1px solid rgba(132, 163, 211, 0.14) !important;
    border-left: 0 !important;
    border-right: 0 !important;
    border-radius: 0 !important;
    background: transparent !important;
    box-shadow: none !important;
}
.fg-sample-heading {
    display: flex;
    align-items: center;
    gap: 12px;
    margin: 0 0 10px 0 !important;
}
.fg-sample-heading > span:first-child {
    color: #A7BBD4 !important;
    font-family: var(--fg-mono) !important;
    font-size: 10.5px !important;
    font-weight: 700 !important;
    letter-spacing: 0.14em !important;
    text-transform: uppercase !important;
}
.fg-sample-count {
    display: none !important;
}
.st-key-fg-benchmark-samples div[data-testid="stHorizontalBlock"] {
    gap: 0 !important;
    align-items: stretch !important;
}
.st-key-fg-benchmark-samples div[data-testid="stHorizontalBlock"] > div[data-testid="stColumn"] {
    padding: 0 12px !important;
}
.st-key-fg-benchmark-samples div[data-testid="stHorizontalBlock"] > div[data-testid="stColumn"]:first-child {
    padding-left: 0 !important;
}
.st-key-fg-benchmark-samples div[data-testid="stHorizontalBlock"] > div[data-testid="stColumn"]:last-child {
    padding-right: 0 !important;
}
.st-key-fg-benchmark-samples div[data-testid="stHorizontalBlock"] > div[data-testid="stColumn"] + div[data-testid="stColumn"] {
    border-left: 1px solid rgba(132, 163, 211, 0.16) !important;
}
.st-key-fg-benchmark-samples div[data-testid="stButton"] button > div {
    width: auto !important;
    flex: 0 1 auto !important;
    justify-content: flex-start !important;
}
.st-key-fg-benchmark-samples div[data-testid="stButton"] [data-testid="stMarkdownContainer"] {
    width: auto !important;
    text-align: left !important;
}
#root .stApp .st-key-fg-sample-authentic button,
#root .stApp .st-key-fg-sample-edited button,
#root .stApp .st-key-fg-sample-generated button {
    min-height: 44px !important;
    padding: 10px 14px !important;
    justify-content: space-between !important;
    color: #DCE7F5 !important;
    text-align: left !important;
    font-size: 13.5px !important;
    font-weight: 600 !important;
    background: transparent !important;
    background-color: transparent !important;
    background-image: none !important;
    border: 1px solid transparent !important;
    border-radius: 9px !important;
    box-shadow: none !important;
    transition: background 160ms ease, border-color 160ms ease, color 160ms ease !important;
}
#root .stApp .st-key-fg-sample-authentic button::before,
#root .stApp .st-key-fg-sample-edited button::before,
#root .stApp .st-key-fg-sample-generated button::before {
    content: none !important;
    display: none !important;
}
#root .stApp .st-key-fg-sample-authentic button::after,
#root .stApp .st-key-fg-sample-edited button::after,
#root .stApp .st-key-fg-sample-generated button::after {
    position: static !important;
    right: auto !important;
    top: auto !important;
    margin-left: 12px !important;
    content: "\2197" !important;
    color: #7FA7D6 !important;
    font-size: 14px !important;
    line-height: 1 !important;
    transform: translate(0, 0) !important;
    transition: transform 160ms ease, color 160ms ease !important;
}
#root .stApp .st-key-fg-sample-authentic button:hover,
#root .stApp .st-key-fg-sample-edited button:hover,
#root .stApp .st-key-fg-sample-generated button:hover {
    color: #FFFFFF !important;
    background: rgba(88, 152, 224, 0.10) !important;
    border-color: rgba(116, 178, 236, 0.22) !important;
    box-shadow: none !important;
    transform: none !important;
}
#root .stApp .st-key-fg-sample-authentic button:hover::after,
#root .stApp .st-key-fg-sample-edited button:hover::after,
#root .stApp .st-key-fg-sample-generated button:hover::after {
    transform: translate(2px, -2px) !important;
    color: #93D5FF !important;
}

/* Forensic Analysis Engine Ready Glass Band (Smooth Upload Glass Style) */
.fg-ready-card {
    position: relative !important;
    overflow: hidden !important;
    display: grid !important;
    grid-template-columns: minmax(0, 1.35fr) auto !important;
    align-items: center !important;
    gap: 28px !important;
    width: 100% !important;
    margin: 12px 0 6px !important;
    padding: 18px 26px !important;
    border: 1px solid rgba(116, 174, 236, 0.22) !important;
    border-radius: 16px !important;
    background: linear-gradient(140deg, rgba(13, 25, 48, 0.86) 0%, rgba(10, 18, 36, 0.90) 100%) !important;
    box-shadow: inset 0 1px 0 rgba(190, 226, 255, 0.08), 0 14px 34px rgba(3, 8, 18, 0.30) !important;
    backdrop-filter: blur(10px) !important;
    text-align: left !important;
    transition: transform 240ms cubic-bezier(0.2, 0.8, 0.2, 1), border-color 220ms ease, box-shadow 220ms ease !important;
}
.fg-ready-card::before {
    content: "";
    position: absolute;
    top: 0;
    left: 0;
    right: 0;
    height: 1.5px;
    pointer-events: none;
    background: linear-gradient(90deg, transparent 18%, rgba(94, 234, 212, 0.78) 42%, rgba(98, 185, 255, 0.86) 52%, rgba(168, 123, 255, 0.78) 62%, transparent 82%);
    z-index: 2;
}
.fg-ready-card:hover {
    transform: perspective(900px) translateY(-3px) rotateX(1.2deg) !important;
    border-color: rgba(120, 216, 255, 0.44) !important;
    box-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.12), 0 18px 40px rgba(8, 36, 86, 0.36) !important;
}
.fg-ready-card::after {
    content: none !important;
    display: none !important;
}
.fg-ready-card > * {
    position: relative;
    z-index: 1;
}
.fg-ready-copyblock {
    min-width: 0;
}
.fg-ready-title {
    color: #F3F7FE !important;
    font-size: 16.5px !important;
    font-weight: 700 !important;
    letter-spacing: -0.015em !important;
    margin-bottom: 0 !important;
}
.fg-ready-desc {
    color: #B4C6DC !important;
    font-size: 12.5px !important;
    line-height: 1.48 !important;
    margin: 5px 0 0 !important;
    max-width: 58ch !important;
}
.fg-spec-row {
    display: grid !important;
    grid-template-columns: repeat(3, minmax(112px, auto)) !important;
    align-items: stretch !important;
    justify-content: end !important;
    gap: 0 !important;
    width: auto !important;
}
.fg-spec-row > span,
.fg-spec-row > div {
    display: flex !important;
    flex-direction: column !important;
    justify-content: center !important;
    gap: 5px !important;
    min-width: 112px !important;
    padding: 4px 24px !important;
    border: 0 !important;
    border-left: 1px solid rgba(132, 163, 211, 0.18) !important;
    border-radius: 0 !important;
    background: transparent !important;
    box-shadow: none !important;
    color: #E7F0FC !important;
}
.fg-spec-row > span:last-child,
.fg-spec-row > div:last-child {
    padding-right: 4px !important;
}
.fg-spec-row b {
    font: 700 17px/1 var(--fg-mono) !important;
}
.fg-spec-row small {
    color: #8DA6C4 !important;
    font: 600 9.5px/1.2 var(--fg-mono) !important;
    letter-spacing: 0.11em !important;
}
.fg-spec-chip-blue b { color: #8FD0FF !important; }
.fg-spec-chip-teal b { color: #72E6D6 !important; }
.fg-spec-chip-navy b { color: #C1B0FF !important; }

/* Single Clean Footer Hairline */
.fg-footer {
    margin-top: 12px !important;
    padding-top: 0 !important;
    border-top: 0 !important;
    text-align: left !important;
}
.fg-scope-disclaimer {
    background: transparent !important;
    border: 0 !important;
    border-top: 1px solid rgba(132, 163, 211, 0.14) !important;
    border-radius: 0 !important;
    color: #7E93AD !important;
    font-size: 11.5px !important;
    line-height: 1.5 !important;
    padding: 14px 2px 4px !important;
    text-align: left !important;
}

/* Generic Secondary Action Buttons (Clear Sample / Clear Upload) */
div[data-testid="stButton"] button {
    background: rgba(18, 34, 58, 0.68) !important;
    border: 1px solid rgba(124, 168, 220, 0.28) !important;
    border-radius: 10px !important;
    color: #E4EEFA !important;
    box-shadow: var(--fg-shadow-xs) !important;
    min-height: 44px !important;
    transition: background 160ms ease, border-color 160ms ease, color 160ms ease, transform 160ms ease !important;
}
div[data-testid="stButton"] button:hover {
    background: rgba(34, 62, 100, 0.85) !important;
    border-color: rgba(114, 196, 246, 0.50) !important;
    color: #FFFFFF !important;
    box-shadow: 0 0 0 3px rgba(98, 185, 255, 0.12) !important;
    transform: translateY(-1px) !important;
}

/* Active Sample / Upload Banner & Out-of-Domain Advisory (Uniform 1px Glass) */
.fg-sample-banner {
    position: relative !important;
    overflow: hidden !important;
    display: flex !important;
    align-items: center !important;
    gap: 11px !important;
    background: linear-gradient(140deg, rgba(13, 25, 48, 0.86) 0%, rgba(10, 18, 36, 0.90) 100%) !important;
    border: 1px solid rgba(116, 174, 236, 0.24) !important;
    border-left: 1px solid rgba(116, 174, 236, 0.24) !important;
    border-radius: 14px !important;
    padding: 11px 18px !important;
    color: var(--fg-ink) !important;
    box-shadow: inset 0 1px 0 rgba(190, 226, 255, 0.08), 0 10px 26px rgba(3, 8, 18, 0.26) !important;
}
.fg-sample-banner::before {
    content: "";
    position: absolute;
    top: 0;
    left: 0;
    right: 0;
    height: 1.5px;
    pointer-events: none;
    background: linear-gradient(90deg, transparent 18%, rgba(94, 234, 212, 0.78) 42%, rgba(98, 185, 255, 0.86) 52%, rgba(168, 123, 255, 0.78) 62%, transparent 82%);
}
.fg-sample-banner-upload {
    background: linear-gradient(140deg, rgba(13, 25, 48, 0.86) 0%, rgba(10, 18, 36, 0.90) 100%) !important;
    border: 1px solid rgba(105, 200, 242, 0.26) !important;
    border-left: 1px solid rgba(105, 200, 242, 0.26) !important;
}
.fg-advisory {
    position: relative !important;
    overflow: hidden !important;
    background: linear-gradient(140deg, rgba(44, 34, 16, 0.82) 0%, rgba(28, 22, 12, 0.88) 100%) !important;
    border: 1px solid rgba(245, 191, 98, 0.28) !important;
    border-left: 1px solid rgba(245, 191, 98, 0.28) !important;
    border-radius: 14px !important;
    box-shadow: inset 0 1px 0 rgba(255, 228, 168, 0.08), 0 10px 26px rgba(3, 8, 18, 0.24) !important;
}
.fg-advisory::before {
    content: "";
    position: absolute;
    top: 0;
    left: 0;
    right: 0;
    height: 1.5px;
    pointer-events: none;
    background: linear-gradient(90deg, transparent 18%, rgba(245, 191, 98, 0.85) 50%, transparent 82%);
}
.fg-advisory-tag {
    background: rgba(245, 191, 98, 0.14) !important;
    border-color: rgba(245, 191, 98, 0.36) !important;
    color: #F7CB7C !important;
}
.fg-advisory-text {
    color: #EAD4A6 !important;
}

/* Live Forensic Spectral HUD (Concept B 24-Band ELA Equalizer) */
.fg-scan-hud {
    position: relative !important;
    overflow: hidden !important;
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 20px;
    padding: 18px 22px;
    margin: 12px 0 20px;
    border-radius: 16px;
    border: 1px solid rgba(116, 174, 236, 0.24);
    background: linear-gradient(140deg, rgba(13, 25, 48, 0.88) 0%, rgba(10, 18, 36, 0.92) 100%);
    box-shadow: 0 14px 34px rgba(3, 8, 18, 0.34), inset 0 1px 0 rgba(190, 230, 255, 0.08);
    backdrop-filter: blur(10px);
    animation: fg-card-reveal 260ms cubic-bezier(0.2, 0.8, 0.2, 1) both;
}
.fg-scan-hud::before {
    content: "";
    position: absolute;
    top: 0;
    left: 0;
    right: 0;
    height: 1.5px;
    pointer-events: none;
    background: linear-gradient(90deg, transparent 18%, rgba(94, 234, 212, 0.82) 42%, rgba(98, 185, 255, 0.88) 52%, rgba(168, 123, 255, 0.82) 62%, transparent 82%);
}
.fg-eq-wave {
    display: flex;
    align-items: flex-end;
    gap: 4px;
    height: 44px;
    padding: 4px 6px;
    flex-shrink: 0;
}
.fg-eq-bar {
    width: 3.5px;
    border-radius: 999px;
    transform-origin: bottom;
    animation: fg-eq-wave var(--eq-dur, 1.05s) ease-in-out var(--eq-delay, 0s) infinite;
}
.fg-eq-cyan { background: #69C8F2; box-shadow: 0 0 8px rgba(105, 200, 242, 0.45); }
.fg-eq-blue { background: #62B9FF; }
.fg-eq-violet { background: #A87BFF; box-shadow: 0 0 8px rgba(168, 123, 255, 0.40); }
@keyframes fg-eq-wave {
    0%, 100% { transform: scaleY(0.22); opacity: 0.48; }
    50% { transform: scaleY(1); opacity: 1; }
}
.fg-scan-copy {
    min-width: 0;
    flex: 1;
}
.fg-scan-kicker {
    display: flex;
    align-items: center;
    gap: 8px;
    font-family: var(--fg-mono);
    font-size: 10.5px;
    font-weight: 700;
    letter-spacing: 0.14em;
    color: #78EAFF;
    margin-bottom: 5px;
}
.fg-live-dot {
    width: 7px;
    height: 7px;
    border-radius: 50%;
    background: #69C8F2;
    box-shadow: 0 0 10px rgba(105, 200, 242, 0.85);
    animation: fg-live-pulse 1.3s ease-in-out infinite;
}
.fg-scan-title {
    font-size: 14.5px;
    font-weight: 700;
    color: #F2F7FF;
    margin-bottom: 10px;
}
.fg-scan-stages {
    display: flex;
    flex-wrap: wrap;
    gap: 8px;
}
.fg-stage-pill {
    font-family: var(--fg-mono);
    font-size: 10.5px;
    font-weight: 600;
    padding: 4px 10px;
    border-radius: 999px;
    border: 1px solid rgba(124, 178, 232, 0.26);
    background: rgba(18, 36, 66, 0.64);
    color: #B9D4EE;
    animation: fg-stage-pulse 1.8s ease-in-out infinite;
}
.fg-stage-2 { animation-delay: 0.25s; }
.fg-stage-3 { animation-delay: 0.50s; }
.fg-stage-4 { animation-delay: 0.75s; }

/* Exhibit Tabs, Targeting Frame, Animated Results & Tri-Spectral Gallery */
div[data-testid="stTabs"] button[data-baseweb="tab"] {
    color: var(--fg-muted) !important;
}
div[data-testid="stTabs"] button[data-baseweb="tab"]:hover {
    color: var(--fg-ink) !important;
    background: rgba(98, 185, 255, 0.06) !important;
}
div[data-testid="stTabs"] button[data-baseweb="tab"][aria-selected="true"] {
    color: #69C8F2 !important;
}
div[data-testid="stTabs"] div[data-baseweb="tab-border"] {
    background-color: rgba(132, 163, 211, 0.18) !important;
}
div[data-testid="stTabs"] div[data-baseweb="tab-highlight"] {
    background-color: #69C8F2 !important;
}

div[data-testid="stImage"] {
    background: rgba(13, 24, 44, 0.54) !important;
    border: 1px solid var(--fg-border) !important;
    border-radius: 12px !important;
    box-shadow: var(--fg-shadow-sm) !important;
}
.st-key-fg-exhibit-stage div[data-testid="stFullScreenFrame"],
.st-key-fg-exhibit-stage div[data-testid="stFullScreenFrame"] > div {
    width: 100% !important;
    max-width: 100% !important;
}

.st-key-fg-exhibit-stage div[data-testid="stTabPanel"] > div[data-testid="stVerticalBlock"] {
    gap: 0.45rem !important;
}

.st-key-fg-exhibit-stage div[role="tablist"],
.st-key-fg-exhibit-stage div[data-baseweb="tab-list"] {
    gap: 10px !important;
}

.st-key-fg-exhibit-stage button[role="tab"],
.st-key-fg-exhibit-stage button[data-baseweb="tab"] {
    font-size: 12px !important;
    padding-left: 0 !important;
    padding-right: 0 !important;
    white-space: nowrap !important;
}

.st-key-fg-exhibit-stage button[role="tab"] p,
.st-key-fg-exhibit-stage button[data-baseweb="tab"] p {
    font-size: 12px !important;
    white-space: nowrap !important;
}

.st-key-fg-exhibit-stage div[data-testid="stImage"] {
    position: relative !important;
    overflow: hidden !important;
    display: flex !important;
    flex-direction: column !important;
    align-items: center !important;
    justify-content: center !important;
    width: 100% !important;
    min-width: 0 !important;
    max-width: 100% !important;
    margin: 0 0 2px 0 !important;
    padding: 10px !important;
    border-radius: 14px !important;
    border: 1px solid rgba(116, 174, 236, 0.24) !important;
    background: linear-gradient(140deg, rgba(13, 25, 48, 0.86) 0%, rgba(10, 18, 36, 0.90) 100%) !important;
    box-shadow: 0 14px 34px rgba(3, 8, 18, 0.30), inset 0 1px 0 rgba(190, 226, 255, 0.08) !important;
    animation: fg-card-reveal 360ms cubic-bezier(0.2, 0.8, 0.2, 1) both;
}
.st-key-fg-exhibit-stage [data-testid="stImageContainer"] {
    display: flex !important;
    justify-content: center !important;
    align-items: center !important;
    width: 100% !important;
    max-width: 100% !important;
}
.st-key-fg-exhibit-stage div[data-testid="stImage"] img {
    max-height: 530px !important;
    width: auto !important;
    max-width: 100% !important;
    height: auto !important;
    object-fit: contain !important;
    margin: 0 auto !important;
    display: block !important;
    border-radius: 8px !important;
}

.st-key-fg-exhibit-stage .fg-img-caption {
    margin-top: 2px !important;
    margin-bottom: 2px !important;
}

.st-key-fg-results-stack {
    padding-top: 56px !important;
}
.st-key-fg-trispectral-gallery [data-testid="stImageContainer"] {
    display: flex !important;
    justify-content: center !important;
    align-items: center !important;
    width: 100% !important;
}
.st-key-fg-trispectral-gallery div[data-testid="stImage"] {
    position: relative !important;
    overflow: hidden !important;
    padding: 10px !important;
    border-radius: 14px !important;
    border: 1px solid rgba(116, 174, 236, 0.22) !important;
    background: linear-gradient(140deg, rgba(13, 25, 48, 0.86) 0%, rgba(10, 18, 36, 0.90) 100%) !important;
    box-shadow: inset 0 1px 0 rgba(190, 226, 255, 0.07), 0 12px 28px rgba(3, 8, 18, 0.26) !important;
}
.st-key-fg-trispectral-gallery div[data-testid="stImage"] img {
    max-height: 480px !important;
    width: auto !important;
    max-width: 100% !important;
    height: auto !important;
    object-fit: contain !important;
    margin: 0 auto !important;
    display: block !important;
    border-radius: 8px !important;
}
.st-key-fg-exhibit-stage div[data-testid="stImage"]::before {
    content: "";
    position: absolute;
    top: 0;
    left: 0;
    right: 0;
    height: 1.5px;
    background: linear-gradient(90deg, transparent 18%, rgba(94, 234, 212, 0.80) 42%, rgba(98, 185, 255, 0.88) 52%, rgba(168, 123, 255, 0.80) 62%, transparent 82%);
    opacity: 1;
    pointer-events: none;
    z-index: 2;
}
.fg-img-caption {
    color: var(--fg-subtle) !important;
}
.fg-exhibit-meta {
    position: relative !important;
    overflow: hidden !important;
    display: flex !important;
    flex-direction: column !important;
    gap: 4px !important;
    margin-top: 2px !important;
    padding: 12px 16px !important;
    font-family: var(--fg-mono) !important;
    font-size: 11px !important;
    color: #AFC4DD !important;
    background: linear-gradient(140deg, rgba(13, 25, 48, 0.86) 0%, rgba(10, 18, 36, 0.90) 100%) !important;
    border: 1px solid rgba(116, 174, 236, 0.22) !important;
    border-radius: 14px !important;
    box-shadow: inset 0 1px 0 rgba(190, 226, 255, 0.08), 0 10px 26px rgba(3, 8, 18, 0.26) !important;
}
.fg-exhibit-meta::before {
    content: "";
    position: absolute;
    top: 0;
    left: 0;
    right: 0;
    height: 1.5px;
    pointer-events: none;
    background: linear-gradient(90deg, transparent 18%, rgba(94, 234, 212, 0.72) 42%, rgba(98, 185, 255, 0.82) 52%, rgba(168, 123, 255, 0.72) 62%, transparent 82%);
}
.fg-exhibit-stat {
    display: flex;
    flex-direction: column;
    gap: 3px;
    padding-right: 12px;
}
.fg-exhibit-stat + .fg-exhibit-stat {
    padding-right: 0;
    padding-left: 16px;
    border-left: 1px solid rgba(132, 163, 211, 0.18);
}
.fg-exhibit-stat-val {
    font-family: var(--fg-mono);
    font-size: 13.5px;
    font-weight: 700;
    line-height: 1.2;
}
.fg-stat-cyan { color: #8FD0FF; }
.fg-stat-teal { color: #72E6D6; }
.fg-exhibit-stat-lbl {
    font-family: var(--fg-mono);
    font-size: 9.5px;
    font-weight: 600;
    letter-spacing: 0.08em;
    color: #8DA6C4;
}

/* Forensic Consensus Bar */
.fg-consensus-bar {
    display: flex;
    align-items: center;
    justify-content: space-between;
    flex-wrap: wrap;
    gap: 10px;
    padding: 11px 16px;
    margin-bottom: 14px;
    border-radius: 12px;
    border: 1px solid rgba(124, 168, 224, 0.22);
    background: linear-gradient(105deg, rgba(16, 36, 66, 0.62) 0%, rgba(14, 24, 46, 0.56) 60%, rgba(40, 28, 76, 0.44) 100%);
    backdrop-filter: blur(8px);
    box-shadow: var(--fg-shadow-xs);
    animation: fg-card-reveal 320ms cubic-bezier(0.2, 0.8, 0.2, 1) both;
}
.fg-consensus-authentic { border-color: rgba(69, 216, 180, 0.28); }
.fg-consensus-forged { border-color: rgba(255, 113, 140, 0.28); }
.fg-consensus-left {
    display: flex;
    align-items: center;
    flex-wrap: wrap;
    gap: 10px;
}
.fg-consensus-votes {
    font-size: 12.5px;
    font-weight: 600;
    color: #CBD9EB;
}
.fg-consensus-lat {
    font-family: var(--fg-mono);
    font-size: 11.5px;
    font-weight: 700;
    color: #8FD0FF;
}
.fg-consensus-pill {
    display: inline-flex !important;
    align-items: center !important;
    gap: 6px !important;
    padding: 4px 11px !important;
    border-radius: 999px !important;
    border: 1px solid !important;
    font-family: var(--fg-mono) !important;
    font-size: 11px !important;
    font-weight: 700 !important;
    letter-spacing: 0.06em !important;
    text-transform: uppercase !important;
    line-height: 1.2 !important;
    white-space: nowrap !important;
}
.fg-verdict-pill-neutral {
    color: #93D5FF;
    background: rgba(56, 139, 224, 0.16);
    border-color: rgba(105, 190, 248, 0.34);
}

/* Redesigned Multi-CNN Result Cards (Uniform Smooth Glass + Feathered Top Hairline) */
.fg-result-card {
    position: relative !important;
    overflow: hidden !important;
    background: linear-gradient(140deg, rgba(13, 25, 48, 0.86) 0%, rgba(10, 18, 36, 0.90) 100%) !important;
    border: 1px solid rgba(116, 174, 236, 0.22) !important;
    border-left: 1px solid rgba(116, 174, 236, 0.22) !important;
    border-radius: 16px !important;
    padding: 29px 26px 26px !important;
    margin-bottom: 24px !important;
    backdrop-filter: blur(10px) !important;
    box-shadow: 0 14px 34px rgba(3, 8, 18, 0.30), inset 0 1px 0 rgba(190, 226, 255, 0.08) !important;
    transition: transform 240ms cubic-bezier(0.2, 0.8, 0.2, 1), border-color 220ms ease, box-shadow 220ms ease !important;
}
.fg-result-card::before {
    content: "";
    position: absolute;
    top: 0;
    left: 0;
    right: 0;
    height: 1.5px;
    width: auto;
    pointer-events: none;
    opacity: 1;
}
.fg-result-card:hover {
    transform: perspective(900px) translateY(-3px) rotateX(1.2deg) !important;
    box-shadow: 0 18px 40px rgba(8, 36, 86, 0.38), inset 0 1px 0 rgba(210, 236, 255, 0.12) !important;
}
.fg-verdict-authentic {
    border: 1px solid rgba(69, 216, 180, 0.24) !important;
    border-left: 1px solid rgba(69, 216, 180, 0.24) !important;
    background: linear-gradient(140deg, rgba(13, 25, 48, 0.86) 0%, rgba(10, 18, 36, 0.90) 100%) !important;
}
.fg-verdict-authentic::before {
    background: linear-gradient(90deg, transparent 15%, rgba(69, 216, 180, 0.88) 45%, rgba(94, 234, 212, 0.82) 58%, transparent 85%);
}
.fg-verdict-authentic:hover {
    border-color: rgba(69, 216, 180, 0.48) !important;
}
.fg-verdict-forged {
    border: 1px solid rgba(255, 113, 140, 0.26) !important;
    border-left: 1px solid rgba(255, 113, 140, 0.26) !important;
    background: linear-gradient(140deg, rgba(13, 25, 48, 0.86) 0%, rgba(10, 18, 36, 0.90) 100%) !important;
}
.fg-verdict-forged::before {
    background: linear-gradient(90deg, transparent 15%, rgba(255, 113, 140, 0.88) 45%, rgba(251, 113, 133, 0.82) 58%, transparent 85%);
}
.fg-verdict-forged:hover {
    border-color: rgba(255, 113, 140, 0.50) !important;
}
.fg-card-stagger-1 { animation: fg-card-reveal 360ms cubic-bezier(0.2, 0.8, 0.2, 1) 0.05s both; }
.fg-card-stagger-2 { animation: fg-card-reveal 360ms cubic-bezier(0.2, 0.8, 0.2, 1) 0.16s both; }
.fg-card-stagger-3 { animation: fg-card-reveal 360ms cubic-bezier(0.2, 0.8, 0.2, 1) 0.27s both; }

.fg-result-identity {
    min-width: 0;
}
.fg-model-title-row {
    display: flex;
    align-items: center;
    gap: 9px;
}
.fg-model-index {
    font-family: var(--fg-mono);
    font-size: 10.5px;
    font-weight: 700;
    color: #8FD0FF;
    background: rgba(56, 139, 224, 0.18);
    border: 1px solid rgba(105, 190, 248, 0.30);
    border-radius: 6px;
    padding: 2px 6px;
    line-height: 1.2;
}
.fg-model-name {
    color: #F4F8FF !important;
    font-size: 17.5px !important;
}
.fg-model-badge {
    margin-top: 7px !important;
    background: rgba(16, 32, 58, 0.68) !important;
    border-color: rgba(124, 168, 224, 0.22) !important;
    color: #A7BED8 !important;
}
.fg-verdict-pill {
    display: inline-flex !important;
    align-items: center !important;
    gap: 6px !important;
}
.fg-verdict-dot {
    width: 6px;
    height: 6px;
    border-radius: 50%;
    background: currentColor;
    box-shadow: 0 0 8px currentColor;
}
.fg-confidence {
    display: inline-block !important;
    font-size: 28px !important;
    text-shadow: 0 0 20px rgba(255, 255, 255, 0.06);
    animation: fg-focus-snap 720ms cubic-bezier(0.16, 1, 0.3, 1) 0.16s both;
}
.fg-card-stagger-2 .fg-confidence { animation-delay: 0.30s; }
.fg-card-stagger-3 .fg-confidence { animation-delay: 0.44s; }
.fg-conf-track {
    position: relative !important;
    height: 9px !important;
    background: rgba(130, 165, 215, 0.15) !important;
    background-image: repeating-linear-gradient(90deg, transparent 0, transparent calc(25% - 1px), rgba(255, 255, 255, 0.08) calc(25% - 1px), rgba(255, 255, 255, 0.08) 25%) !important;
    margin: 20px 0 18px !important;
}
.fg-conf-fill {
    position: relative !important;
    overflow: hidden !important;
    transform-origin: left !important;
    animation: fg-bar-reveal 720ms cubic-bezier(0.22, 1, 0.36, 1) both !important;
}
.fg-card-stagger-2 .fg-conf-fill { animation-delay: 0.14s !important; }
.fg-card-stagger-3 .fg-conf-fill { animation-delay: 0.24s !important; }
.fg-conf-fill::after {
    content: "";
    position: absolute;
    inset: 0;
    background: linear-gradient(90deg, transparent 0%, rgba(255, 255, 255, 0.36) 50%, transparent 100%);
    transform: translateX(-100%);
    animation: fg-bar-sheen 2.4s ease-in-out 0.6s 1 forwards;
}
.fg-conf-fill-authentic {
    background: linear-gradient(90deg, #0D9488 0%, #10B981 55%, #5EEAD4 100%) !important;
    box-shadow: 0 0 14px rgba(69, 216, 180, 0.35);
}
.fg-conf-fill-forged {
    background: linear-gradient(90deg, #BE123C 0%, #E11D48 55%, #FF859D 100%) !important;
    box-shadow: 0 0 14px rgba(255, 113, 140, 0.35);
}
.fg-result-meta-row {
    padding-top: 10px !important;
    border-top-color: rgba(132, 163, 211, 0.18) !important;
    color: var(--fg-subtle) !important;
}
.fg-telemetry-group {
    display: flex;
    align-items: center;
    flex-wrap: wrap;
    gap: 16px;
}
.fg-telemetry-item {
    display: inline-flex;
    align-items: baseline;
    gap: 6px;
}
.fg-telemetry-item small {
    font-size: 9.5px;
    letter-spacing: 0.08em;
    color: #7F97B4;
}
.fg-telemetry-item strong {
    font-size: 11.5px;
}
.fg-meta-accent-lat { color: #69C8F2 !important; }
.fg-meta-accent-mem { color: #B8A4FF !important; }
.fg-telemetry-ts {
    font-size: 10.5px;
    color: #7E94B0;
}

/* ELA Residual Signal Telemetry Card (Balances Right Column Height) */
.fg-ela-telemetry-card {
    position: relative !important;
    overflow: hidden !important;
    margin-top: 2px !important;
    padding: 16px 20px 15px !important;
    border-radius: 14px !important;
    border: 1px solid rgba(124, 168, 224, 0.22) !important;
    background: linear-gradient(112deg, rgba(16, 40, 74, 0.56) 0%, rgba(12, 22, 44, 0.62) 55%, rgba(46, 30, 88, 0.44) 100%) !important;
    box-shadow: 0 10px 28px rgba(3, 8, 18, 0.26), inset 0 1px 0 rgba(195, 226, 255, 0.06) !important;
    backdrop-filter: blur(10px) !important;
    transition: transform 240ms cubic-bezier(0.2, 0.8, 0.2, 1), border-color 220ms ease, box-shadow 220ms ease !important;
    animation: fg-card-reveal 360ms cubic-bezier(0.2, 0.8, 0.2, 1) 0.36s both !important;
}
.fg-ela-telemetry-card:hover {
    transform: perspective(900px) translateY(-4px) rotateX(1.6deg) !important;
    border-color: rgba(120, 216, 255, 0.46) !important;
    box-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.12), 0 20px 44px rgba(8, 36, 86, 0.40) !important;
}
.fg-ela-telemetry-card::after {
    content: "";
    position: absolute;
    top: -36%;
    right: -6%;
    width: 280px;
    height: 180%;
    background-image: url("data:image/jpeg;base64,__FG_SILK_PRISM__");
    background-size: cover;
    background-position: center;
    background-repeat: no-repeat;
    mix-blend-mode: screen;
    opacity: 0.30;
    pointer-events: none;
    z-index: 0;
    -webkit-mask-image: radial-gradient(ellipse 52% 52% at 62% 50%, rgba(0, 0, 0, 1) 0%, rgba(0, 0, 0, 0.42) 58%, transparent 94%);
    mask-image: radial-gradient(ellipse 52% 52% at 62% 50%, rgba(0, 0, 0, 1) 0%, rgba(0, 0, 0, 0.42) 58%, transparent 94%);
}
.fg-ela-telemetry-card > * {
    position: relative;
    z-index: 1;
}
.fg-ela-telemetry-head {
    display: flex;
    align-items: center;
    justify-content: space-between;
    flex-wrap: wrap;
    gap: 8px;
    padding-bottom: 11px;
    margin-bottom: 12px;
    border-bottom: 1px solid rgba(132, 163, 211, 0.16);
}
.fg-ela-telemetry-kicker {
    font-family: var(--fg-mono);
    font-size: 10.5px;
    font-weight: 700;
    letter-spacing: 0.12em;
    color: #8FD0FF;
}
.fg-ela-telemetry-tag {
    font-family: var(--fg-mono);
    font-size: 10px;
    font-weight: 600;
    letter-spacing: 0.06em;
    color: #B4CBE4;
    background: rgba(24, 52, 92, 0.56);
    border: 1px solid rgba(124, 168, 224, 0.24);
    border-radius: 999px;
    padding: 3px 9px;
}
.fg-ela-telemetry-grid {
    display: grid;
    grid-template-columns: repeat(4, minmax(0, 1fr));
    gap: 0;
}
.fg-ela-metric {
    display: flex;
    flex-direction: column;
    gap: 4px;
    padding: 2px 12px;
}
.fg-ela-metric:first-child {
    padding-left: 0;
}
.fg-ela-metric + .fg-ela-metric {
    border-left: 1px solid rgba(132, 163, 211, 0.16);
}
.fg-ela-metric-val {
    font-family: var(--fg-mono);
    font-size: 17px;
    font-weight: 700;
    line-height: 1.15;
    font-variant-numeric: tabular-nums;
}
.fg-ela-metric-lbl {
    font-family: var(--fg-mono);
    font-size: 9.5px;
    font-weight: 600;
    letter-spacing: 0.08em;
    color: #8DA6C4;
}
.fg-stat-violet { color: #C1B0FF !important; }
.fg-stat-blue { color: #69C8F2 !important; }

.fg-subhead-kicker {
    color: var(--fg-muted) !important;
}
.fg-tri-header {
    position: relative !important;
    overflow: hidden !important;
    background: linear-gradient(140deg, rgba(13, 25, 48, 0.86) 0%, rgba(10, 18, 36, 0.90) 100%) !important;
    border: 1px solid rgba(116, 174, 236, 0.22) !important;
    border-top: 1px solid rgba(116, 174, 236, 0.22) !important;
    border-radius: 12px !important;
    box-shadow: inset 0 1px 0 rgba(190, 226, 255, 0.08), 0 10px 24px rgba(3, 8, 18, 0.24) !important;
    transition: border-color 180ms ease, transform 180ms ease !important;
}
.fg-tri-header::before {
    content: "";
    position: absolute;
    top: 0;
    left: 0;
    right: 0;
    height: 1.5px;
    pointer-events: none;
    background: linear-gradient(90deg, transparent 18%, rgba(94, 234, 212, 0.72) 42%, rgba(98, 185, 255, 0.82) 52%, rgba(168, 123, 255, 0.72) 62%, transparent 82%);
}
.fg-tri-header:hover {
    border-color: rgba(132, 184, 238, 0.42) !important;
    transform: translateY(-1px);
}
.fg-tri-orig, .fg-tri-ela, .fg-tri-heat {
    border-top: 1px solid rgba(116, 174, 236, 0.22) !important;
}
.fg-tri-title { color: var(--fg-ink) !important; }
.fg-tri-sub { color: var(--fg-subtle) !important; margin-top: 4px !important; }

.fg-panel {
    position: relative !important;
    overflow: hidden !important;
    background: linear-gradient(140deg, rgba(13, 25, 48, 0.86) 0%, rgba(10, 18, 36, 0.90) 100%) !important;
    border: 1px solid rgba(116, 174, 236, 0.22) !important;
    border-radius: 16px !important;
    padding: 20px 22px !important;
    box-shadow: inset 0 1px 0 rgba(190, 226, 255, 0.08), 0 14px 34px rgba(3, 8, 18, 0.28) !important;
    backdrop-filter: blur(10px) !important;
}
.fg-panel::before {
    content: "";
    position: absolute;
    top: 0;
    left: 0;
    right: 0;
    height: 1.5px;
    pointer-events: none;
    background: linear-gradient(90deg, transparent 18%, rgba(94, 234, 212, 0.78) 42%, rgba(98, 185, 255, 0.86) 52%, rgba(168, 123, 255, 0.78) 62%, transparent 82%);
    z-index: 2;
}
.fg-panel::after {
    content: none !important;
    display: none !important;
}
.fg-panel > * {
    position: relative;
    z-index: 1;
}
.fg-panel-header {
    padding: 0 0 15px !important;
    border-bottom: 1px solid rgba(132, 163, 211, 0.22) !important;
}
.fg-panel-title,
.fg-chart-title,
.fg-section-title {
    color: #EEF3FC !important;
}
.fg-section-title::before {
    background: var(--fg-accent) !important;
}
.fg-panel-subtitle {
    color: var(--fg-muted) !important;
}
.fg-how-step {
    background: rgba(18, 32, 56, 0.54) !important;
    border: 1px solid var(--fg-border) !important;
    border-radius: 10px !important;
    color: var(--fg-ink-2) !important;
    transition: transform 240ms cubic-bezier(0.2, 0.8, 0.2, 1), border-color 220ms ease, background 220ms ease, box-shadow 220ms ease !important;
}
.fg-how-step:hover {
    transform: perspective(900px) translateY(-4px) rotateX(1.6deg) !important;
    border-color: rgba(120, 216, 255, 0.46) !important;
    background: rgba(22, 40, 68, 0.66) !important;
    box-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.10), 0 18px 40px rgba(8, 36, 86, 0.36) !important;
}
.fg-how-ela { color: #62B9FF !important; }
.fg-how-heat { color: #69C8F2 !important; }
.fg-how-cnn { color: #F5BF62 !important; }

@keyframes fg-focus-snap {
    0% { opacity: 0; filter: blur(7px); letter-spacing: 0.12em; transform: scale(1.05); }
    70% { opacity: 1; filter: blur(0px); letter-spacing: -0.03em; }
    100% { opacity: 1; filter: blur(0px); letter-spacing: -0.03em; transform: scale(1); }
}
@keyframes fg-card-reveal {
    from { opacity: 0; transform: translateY(10px); }
    to { opacity: 1; transform: translateY(0); }
}
@keyframes fg-bar-reveal {
    from { transform: scaleX(0); }
    to { transform: scaleX(1); }
}
@keyframes fg-bar-sheen {
    from { transform: translateX(-100%); }
    to { transform: translateX(140%); }
}
@keyframes fg-hud-beam {
    0% { top: -4px; }
    100% { top: calc(100% - 12px); }
}
@keyframes fg-live-pulse {
    0%, 100% { opacity: 1; transform: scale(1); }
    50% { opacity: 0.45; transform: scale(0.84); }
}
@keyframes fg-stage-pulse {
    0%, 100% { border-color: rgba(124, 178, 232, 0.24); color: #A6C0DC; }
    50% { border-color: rgba(114, 214, 255, 0.62); color: #F0F7FF; background: rgba(34, 72, 118, 0.72); }
}

/* Inline Spinner & Status Widget */
div[data-testid="stSpinner"] {
    background: linear-gradient(140deg, rgba(13, 25, 48, 0.88) 0%, rgba(10, 18, 36, 0.92) 100%) !important;
    border: 1px solid rgba(116, 174, 236, 0.24) !important;
    border-left: 1px solid rgba(116, 174, 236, 0.24) !important;
    border-radius: 14px !important;
}
div[data-testid="stSpinner"] > div > i {
    border-color: rgba(98, 185, 255, 0.22) !important;
    border-top-color: #62B9FF !important;
}
div[data-testid="stSpinner"] > div > span {
    color: var(--fg-ink) !important;
}
div[data-testid="stStatusWidget"] {
    background: rgba(13, 24, 44, 0.88) !important;
    border: 1px solid rgba(124, 163, 212, 0.24) !important;
}
div[data-testid="stStatusWidget"] svg {
    fill: var(--fg-accent) !important;
    color: var(--fg-accent) !important;
}
div[data-testid="stStatusWidget"] * {
    color: var(--fg-ink-2) !important;
}

/* Model Comparison Charts (Open Aurora Canvas, Vivid Category Bars) */
.fg-chart-card {
    position: relative !important;
    isolation: auto !important;
    z-index: auto !important;
    overflow: visible !important;
    margin: 14px 0 26px !important;
    padding: 12px 0 20px !important;
    border: 0 !important;
    border-radius: 0 !important;
    background: transparent !important;
    box-shadow: none !important;
}
.fg-chart-card > :not(.fg-comp-silk) {
    position: relative;
}
.fg-comp-silk {
    position: absolute;
    top: -46px;
    right: -8px;
    width: 310px;
    height: 175px;
    pointer-events: none;
    background-image: url("data:image/jpeg;base64,__FG_SILK_PRISM__");
    background-size: cover;
    background-position: center;
    background-repeat: no-repeat;
    mix-blend-mode: screen;
    opacity: 0.25;
    -webkit-mask-image: radial-gradient(ellipse 48% 48% at 54% 48%, rgba(0, 0, 0, 1) 0%, rgba(0, 0, 0, 0.50) 54%, transparent 92%);
    mask-image: radial-gradient(ellipse 48% 48% at 54% 48%, rgba(0, 0, 0, 1) 0%, rgba(0, 0, 0, 0.50) 54%, transparent 92%);
}
.fg-chart-grid {
    gap: 34px !important;
}
.fg-chart-subpanel {
    background: transparent !important;
    border: 0 !important;
    border-radius: 0 !important;
    box-shadow: none !important;
    padding: 17px 0 10px !important;
}
.fg-chart-subpanel + .fg-chart-subpanel {
    border-left: 1px solid rgba(132, 163, 211, 0.22) !important;
    padding-left: 30px !important;
}
.fg-chart-legend {
    gap: 17px !important;
    color: #CFD9E7 !important;
}
.fg-signal-key { color: #CFD9E7 !important; }
.fg-signal-key-accuracy > span { background: #62B9FF !important; }
.fg-signal-key-fast > span { background: #45D8C8 !important; }
.fg-signal-key-mid > span { background: #A87BFF !important; }
.fg-signal-key-slow > span { background: #FF718C !important; }
.fg-bar-track {
    background: rgba(130, 165, 215, 0.16) !important;
}
.fg-fill-acc, .fg-fill-acc-mid, .fg-fill-acc-low { background: #62B9FF !important; background-image: none !important; }
.fg-fill-fast { background: #45D8C8 !important; background-image: none !important; }
.fg-fill-mid { background: #A87BFF !important; background-image: none !important; }
.fg-fill-slow { background: #FF718C !important; background-image: none !important; }
.fg-val-acc { color: #A8D9FF !important; }
.fg-val-fast { color: #8AF0E4 !important; }
.fg-val-mid { color: #CDB6FF !important; }
.fg-val-slow { color: #FFACBA !important; }
.fg-chart-hint-acc { color: #8FD0FF !important; }
.fg-chart-hint-lat { color: #72E6D6 !important; }
.fg-bar-label { color: var(--fg-ink) !important; }
.fg-bar-sd { color: var(--fg-subtle) !important; }
.fg-bar-val {
    display: inline-flex !important;
    align-items: center !important;
    gap: 9px !important;
}
.fg-speed-score {
    color: #EAF2FC !important;
    font-size: 10px !important;
    opacity: 0.85 !important;
}
.fg-chart-insight {
    color: #AABBD0 !important;
    border-top-color: rgba(132, 163, 211, 0.16) !important;
}

/* Publication-Grade Tables (Metrics & Logs — Clean Translucent Aurora Header) */
.fg-table-card {
    margin: 22px 0 14px !important;
    padding: 0 !important;
    border: 0 !important;
    border-radius: 0 !important;
    background: transparent !important;
    box-shadow: none !important;
}
.fg-table-card-head {
    padding: 0 0 14px 0 !important;
    border-bottom: 1px solid rgba(128, 161, 207, 0.20) !important;
}
.fg-table-scroll {
    background: rgba(9, 16, 34, 0.44) !important;
    border-radius: 10px !important;
}
.fg-records-count {
    background: rgba(18, 34, 58, 0.65) !important;
    border-color: var(--fg-border) !important;
    color: var(--fg-muted) !important;
}
.fg-metrics-table,
.fg-log-table {
    border-collapse: collapse !important;
    background: transparent !important;
    color: var(--fg-ink-2) !important;
}
.fg-metrics-table thead tr,
.fg-log-table thead tr {
    background: transparent !important;
    background-image: none !important;
    border-bottom: none !important;
}
.fg-metrics-table th,
.fg-log-table th {
    background: rgba(38, 66, 108, 0.40) !important;
    color: #D8E6F7 !important;
    border-top: 0 !important;
    border-left: 0 !important;
    border-right: 0 !important;
    border-bottom: 1px solid rgba(128, 161, 207, 0.28) !important;
}
.fg-metrics-table th:first-child,
.fg-log-table th:first-child {
    border-top-left-radius: 8px;
}
.fg-metrics-table th:last-child,
.fg-log-table th:last-child {
    border-top-right-radius: 8px;
}
.fg-metrics-table td,
.fg-log-table td {
    background: transparent !important;
    border-top: 0 !important;
    border-left: 0 !important;
    border-right: 0 !important;
    border-bottom: 1px solid rgba(128, 161, 207, 0.16) !important;
    color: var(--fg-ink-2) !important;
}
.fg-metrics-table tbody tr:nth-child(even) td,
.fg-log-table tbody tr:nth-child(even) td {
    background: rgba(88, 118, 168, 0.055) !important;
}
.fg-metrics-table tr.fg-compressed-row td {
    background: rgba(88, 118, 168, 0.07) !important;
}
.fg-metrics-table tbody tr.fg-model-start td {
    border-top: 1px solid rgba(132, 174, 226, 0.28) !important;
}
.fg-metrics-table tbody tr.fg-model-start:first-child td {
    border-top: 0 !important;
}
.fg-metrics-table tbody tr:hover td,
.fg-log-table tbody tr:hover td {
    background: rgba(87, 150, 204, 0.11) !important;
}
.fg-metrics-table td.arch-cell,
.fg-log-table td.fg-log-arch {
    color: #EFF5FE !important;
    font-weight: 700 !important;
}
.fg-metrics-table td.fg-cond-cell {
    color: var(--fg-muted) !important;
}
.fg-metrics-table td.fg-comp-score {
    color: #8FD0FF !important;
    font-weight: 700 !important;
}
.fg-metrics-table td.fg-verdict-text-authentic,
.fg-log-table td.fg-verdict-text-authentic,
.fg-verdict-text-authentic {
    color: #45D8B4 !important;
    font-weight: 700 !important;
}
.fg-metrics-table td.fg-verdict-text-forged,
.fg-log-table td.fg-verdict-text-forged,
.fg-verdict-text-forged {
    color: #FF718C !important;
    font-weight: 700 !important;
}
.fg-log-table td.fg-log-lat { color: #69C8F2 !important; font-weight: 600 !important; }
.fg-log-table td.fg-log-mem { color: #B59CFF !important; font-weight: 600 !important; }
.fg-std { color: var(--fg-subtle) !important; }
.fg-sub-note { color: var(--fg-subtle) !important; }
.fg-metric-top {
    color: #93D5FF !important;
    background: rgba(56, 139, 224, 0.16) !important;
    border-color: rgba(105, 190, 248, 0.34) !important;
}
.fg-metric-fast,
.fg-delta-pos {
    color: #45D8B4 !important;
    background: transparent !important;
    border-color: rgba(69, 216, 180, 0.34) !important;
}
.fg-metric-fast {
    background: rgba(18, 66, 62, 0.42) !important;
}
.fg-metric-slow {
    color: #F5BF62 !important;
    background: rgba(64, 46, 18, 0.46) !important;
    border-color: rgba(245, 191, 98, 0.34) !important;
}
.fg-delta-zero {
    color: var(--fg-muted) !important;
}
.fg-metrics-table tbody tr.fg-subtotal-row td {
    background: rgba(72, 118, 178, 0.10) !important;
    border-top: 1px solid rgba(132, 174, 226, 0.24) !important;
    color: var(--fg-ink) !important;
    font-weight: 700 !important;
}
.fg-metrics-table tbody tr.fg-holdout-row td {
    background: rgba(124, 163, 212, 0.04) !important;
    color: var(--fg-ink-2) !important;
}
.fg-metrics-table tbody tr.fg-holdout-row td:nth-child(2) {
    color: #F5BF62 !important;
    font-weight: 700 !important;
}
.fg-metrics-table tbody tr.fg-total-row td {
    background: rgba(56, 130, 210, 0.14) !important;
    border-top: 1px solid rgba(105, 190, 248, 0.32) !important;
    color: #93D5FF !important;
    font-weight: 700 !important;
}

/* Metric Interpretation Expander */
div[data-testid="stExpander"] {
    background: rgba(14, 25, 45, 0.48) !important;
    border: 1px solid rgba(124, 163, 212, 0.20) !important;
    border-radius: 12px !important;
}
div[data-testid="stExpander"] summary,
div[data-testid="stExpander"] [data-testid="stExpanderDetails"] {
    background: transparent !important;
    color: var(--fg-ink-2) !important;
    border-color: rgba(124, 163, 212, 0.16) !important;
}
div[data-testid="stExpander"] summary:hover,
div[data-testid="stExpander"] summary:hover p {
    background: rgba(44, 82, 132, 0.26) !important;
    color: #93D5FF !important;
}
div[data-testid="stExpander"] summary p {
    color: var(--fg-ink) !important;
}
div[data-testid="stExpander"] summary svg {
    color: var(--fg-accent) !important;
    fill: var(--fg-accent) !important;
}
.fg-guide-item {
    background: rgba(18, 32, 56, 0.52) !important;
    border: 1px solid var(--fg-border) !important;
    color: var(--fg-ink-2) !important;
}
.fg-guide-foot {
    border-top-color: var(--fg-border) !important;
    color: var(--fg-muted) !important;
}

/* Selectbox Controls & Popover Menu */
div[data-testid="stSelectbox"] label p {
    color: var(--fg-ink-2) !important;
}
div[data-testid="stSelectbox"] > div > div {
    background: rgba(14, 26, 46, 0.72) !important;
    border-color: rgba(124, 163, 212, 0.26) !important;
    border-radius: 10px !important;
    color: var(--fg-ink) !important;
}
div[data-testid="stSelectbox"] > div > div:hover,
div[data-testid="stSelectbox"] > div > div:focus-within {
    border-color: var(--fg-accent) !important;
    box-shadow: 0 0 0 3px rgba(98, 185, 255, 0.14) !important;
}
div[data-testid="stSelectbox"] svg {
    fill: var(--fg-accent) !important;
}
ul[data-testid="stSelectboxOptionsList"],
div[data-baseweb="popover"] > div,
div[data-baseweb="menu"] {
    background: #0E1A30 !important;
    border: 1px solid rgba(124, 163, 212, 0.26) !important;
    box-shadow: var(--fg-shadow-md) !important;
}
li[role="option"] {
    color: var(--fg-ink-2) !important;
}
li[role="option"]:hover,
li[role="option"][aria-selected="true"] {
    background: rgba(56, 139, 224, 0.22) !important;
    color: #FFFFFF !important;
}

/* Confusion Matrix */
.fg-threshold-pill {
    color: #93D5FF !important;
    background: rgba(56, 139, 224, 0.16) !important;
    border-color: rgba(105, 190, 248, 0.34) !important;
}
.fg-cm-table {
    background: transparent !important;
    color: var(--fg-ink-2) !important;
}
.fg-cm-th,
.fg-cm-row-label {
    color: var(--fg-muted) !important;
}
.fg-cm-cell-good {
    background: rgba(18, 68, 64, 0.36) !important;
    border-color: rgba(69, 216, 180, 0.34) !important;
}
.fg-cm-cell-bad {
    background: rgba(84, 26, 44, 0.36) !important;
    border-color: rgba(255, 113, 140, 0.34) !important;
}
.fg-cm-num-good, .fg-cm-tag-good { color: #45D8B4 !important; }
.fg-cm-num-bad, .fg-cm-tag-bad { color: #FF718C !important; }
.fg-cm-desc { color: var(--fg-muted) !important; }
.fg-cm-note {
    background: rgba(14, 25, 45, 0.50) !important;
    border: 1px solid var(--fg-border) !important;
    color: var(--fg-ink-2) !important;
}

/* Responsive Breakpoints */
@media (max-width: 960px) {
    .block-container,
    [data-testid="stMainBlockContainer"] {
        max-width: 100% !important;
        padding: 1rem 1.25rem 2rem !important;
    }
    .st-key-fg-analysis-hero > div[data-testid="stHorizontalBlock"] {
        gap: 22px !important;
    }
    .fg-forensic-art {
        min-height: 200px;
        height: 200px;
    }
    .fg-ready-card {
        grid-template-columns: 1fr !important;
        padding: 18px 20px !important;
        gap: 16px !important;
    }
    .fg-spec-row {
        width: 100% !important;
        grid-template-columns: repeat(3, minmax(0, 1fr)) !important;
        justify-content: stretch !important;
    }
    .fg-spec-row > span:first-child,
    .fg-spec-row > div:first-child {
        border-left: 0 !important;
        padding-left: 0 !important;
    }
    .fg-chart-grid {
        grid-template-columns: 1fr !important;
        gap: 18px !important;
    }
    .fg-chart-subpanel + .fg-chart-subpanel {
        border-left: 0 !important;
        border-top: 1px solid rgba(132, 163, 211, 0.22) !important;
        padding-left: 0 !important;
        padding-top: 22px !important;
    }
}

@media (max-width: 1120px) and (min-width: 761px) {
    .fg-exhibit-meta {
        font-size: 9.5px !important;
        padding: 10px 11px !important;
        letter-spacing: -0.02em !important;
    }
    .st-key-fg-exhibit-stage div[role="tablist"],
    .st-key-fg-exhibit-stage div[data-baseweb="tab-list"] {
        gap: 6px !important;
    }
    .st-key-fg-exhibit-stage button[role="tab"],
    .st-key-fg-exhibit-stage button[data-baseweb="tab"],
    .st-key-fg-exhibit-stage button[role="tab"] p,
    .st-key-fg-exhibit-stage button[data-baseweb="tab"] p {
        font-size: 10.6px !important;
        margin: 0 !important;
    }
    .st-key-fg-exhibit-stage button[role="tab"],
    .st-key-fg-exhibit-stage button[data-baseweb="tab"] {
        padding-left: 0 !important;
        padding-right: 0 !important;
    }
}

@media (max-width: 760px) {
    .st-key-fg-results-stack {
        padding-top: 0 !important;
    }
    .block-container,
    [data-testid="stMainBlockContainer"] {
        padding: 0.9rem 1rem 2.25rem !important;
    }
    .fg-topbar {
        padding: 2px 0 14px !important;
    }
    .fg-brand-mark {
        width: 46px !important;
        height: 46px !important;
        flex: 0 0 46px !important;
        border-radius: 12px !important;
    }
    .fg-brand-svg {
        width: 34px !important;
        height: 34px !important;
    }
    .fg-scan-hud {
        flex-direction: column !important;
        align-items: flex-start !important;
        padding: 14px 16px !important;
    }
    .fg-exhibit-meta {
        grid-template-columns: 1fr !important;
        gap: 10px !important;
    }
    .fg-exhibit-stat + .fg-exhibit-stat {
        padding-left: 0 !important;
        padding-top: 10px !important;
        border-left: 0 !important;
        border-top: 1px solid rgba(132, 163, 211, 0.16) !important;
    }
    .fg-consensus-bar {
        padding: 10px 14px !important;
    }
    .fg-ela-telemetry-grid {
        grid-template-columns: repeat(2, minmax(0, 1fr)) !important;
        gap: 12px 0 !important;
    }
    .fg-ela-metric {
        padding: 2px 10px !important;
    }
    .fg-ela-metric:nth-child(odd) {
        padding-left: 0 !important;
        border-left: 0 !important;
    }
    .fg-ela-metric:nth-child(even) {
        border-left: 1px solid rgba(132, 163, 211, 0.16) !important;
    }
    .fg-comp-silk,
    .fg-ready-card::after,
    .fg-panel::after,
    .fg-ela-telemetry-card::after,
    .fg-bokeh-5,
    .fg-bokeh-6,
    .fg-bokeh-7,
    .fg-bokeh-8 {
        display: none !important;
    }
    .stApp {
        background-size:
            105vw auto,
            72vw auto,
            cover,
            100% 100%,
            100% 100%,
            100% 100%,
            100% 100%,
            cover !important;
        background-position: 50% 104%, 135% 96%, center, 0% 0%, 0% 0%, 0% 0%, 0% 0%, center !important;
    }
    .fg-brand-title { font-size: 24px !important; }
    .fg-topbar-subtitle { font-size: 11.5px !important; line-height: 1.38 !important; }
    div[data-testid="stRadio"] > div[data-testid="stRadioGroup"],
    div[data-testid="stRadio"] div[role="radiogroup"] {
        display: flex !important;
        width: 100% !important;
        gap: 18px !important;
    }
    div[data-testid="stRadio"] label[data-testid="stRadioOption"],
    div[data-testid="stRadio"] label[data-baseweb="radio"] {
        width: auto !important;
        padding: 10px 2px 11px !important;
    }
    .st-key-fg-analysis-hero {
        margin: 6px 0 4px !important;
        padding: 2px 0 !important;
    }
    .fg-forensic-art {
        display: none !important;
    }
    .st-key-fg-benchmark-samples {
        margin: 14px 0 !important;
        padding: 12px 0 6px !important;
    }
    .st-key-fg-benchmark-samples div[data-testid="stHorizontalBlock"] {
        flex-direction: column !important;
        flex-wrap: nowrap !important;
        gap: 0 !important;
    }
    .st-key-fg-benchmark-samples div[data-testid="stHorizontalBlock"] > div[data-testid="stColumn"] {
        flex: 1 1 100% !important;
        width: 100% !important;
        max-width: 100% !important;
        min-width: 0 !important;
        padding: 0 !important;
        border-left: 0 !important;
    }
    .st-key-fg-benchmark-samples div[data-testid="stHorizontalBlock"] > div[data-testid="stColumn"] + div[data-testid="stColumn"] {
        border-left: 0 !important;
        border-top: 1px solid rgba(132, 163, 211, 0.14) !important;
    }
    #root .stApp .st-key-fg-sample-authentic button,
    #root .stApp .st-key-fg-sample-edited button,
    #root .stApp .st-key-fg-sample-generated button {
        padding: 11px 6px !important;
        font-size: 13.5px !important;
        text-align: left !important;
        justify-content: space-between !important;
    }
    #root .stApp .st-key-fg-sample-authentic button::after,
    #root .stApp .st-key-fg-sample-edited button::after,
    #root .stApp .st-key-fg-sample-generated button::after {
        display: inline-block !important;
        content: "\2197" !important;
    }
    .fg-ready-card {
        padding: 16px 16px !important;
        gap: 14px !important;
    }
    .fg-spec-row > span,
    .fg-spec-row > div {
        min-width: 0 !important;
        padding: 4px 10px !important;
    }
    .fg-spec-row > span:first-child,
    .fg-spec-row > div:first-child {
        padding-left: 0 !important;
    }
    .fg-chart-card {
        padding: 8px 0 16px !important;
    }
    .fg-chart-grid {
        grid-template-columns: 1fr !important;
        gap: 18px !important;
    }
    .fg-chart-subpanel + .fg-chart-subpanel {
        border-left: 0 !important;
        border-top: 1px solid rgba(132, 163, 211, 0.22) !important;
        padding-left: 0 !important;
    }
    .fg-chart-legend {
        flex-wrap: wrap !important;
        justify-content: flex-start !important;
    }
}

@media (prefers-reduced-motion: reduce) {
    .stApp, .fg-forensic-art, .fg-bokeh-orb, .fg-eq-bar, .fg-confidence,
    .fg-verified-pulse, .fg-ready-state span,
    .fg-banner-dot, .fg-live-dot, .fg-stage-pill, .fg-scan-beam,
    .fg-scan-hud, .fg-result-card, .fg-conf-fill, .fg-conf-fill::after,
    .fg-consensus-bar, .fg-ela-telemetry-card, .st-key-fg-exhibit-stage div[data-testid="stImage"] {
        animation: none !important;
    }
    .fg-brand-mark::after {
        transition: none !important;
    }
}

/* =====================================================================
   DARK SILK GLASS EXTENSIONS (Consultation Upgrades + Nano Banana Logo)
   Preserves 100% of original obsidian-blue silk prism rules above.
   ===================================================================== */

/* New Nano Banana Emblem inside original .fg-brand-mark */
.fg-brand-mark {
    padding: 0 !important;
    overflow: hidden !important;
    background: #0C172B !important;
    border: 1px solid rgba(110, 198, 255, 0.42) !important;
}
.fg-brand-logo-img {
    width: 100% !important;
    height: 100% !important;
    object-fit: cover !important;
    display: block !important;
    border-radius: inherit !important;
}

/* Distinct 3rd underline tab icon (Guide & FAQ) + crisp contrast */
div[data-testid="stRadio"] label[data-testid="stRadioOption"]:nth-of-type(3)::before,
div[data-testid="stRadio"] label[data-baseweb="radio"]:nth-of-type(3)::before,
div[data-testid="stRadio"] label:nth-child(3)::before,
div[data-testid="stRadio"] [data-testid="stRadioGroup"] > :nth-child(3) label::before,
div[data-testid="stRadio"] div[role="radiogroup"] > :nth-child(3) label::before {
    -webkit-mask-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%23000' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'%3E%3Ccircle cx='12' cy='12' r='10'/%3E%3Cpath d='M9.09 9a3 3 0 0 1 5.83 1c0 2-3 3-3 3'/%3E%3Cline x1='12' y1='17' x2='12.01' y2='17'/%3E%3C/svg%3E") !important;
    mask-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%23000' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'%3E%3Ccircle cx='12' cy='12' r='10'/%3E%3Cpath d='M9.09 9a3 3 0 0 1 5.83 1c0 2-3 3-3 3'/%3E%3Cline x1='12' y1='17' x2='12.01' y2='17'/%3E%3C/svg%3E") !important;
}

/* Primary download button in dark silk glass */
div[data-testid="stDownloadButton"] button,
div[data-testid="stDownloadButton"] button[kind="primary"],
div[data-testid="stDownloadButton"] button[data-testid="stBaseButton-primary"] {
    width: 100% !important;
    min-height: 42px !important;
    border-radius: 10px !important;
    font-family: var(--fg-sans) !important;
    font-size: 13px !important;
    font-weight: 600 !important;
    background: rgba(15, 29, 52, 0.78) !important;
    border: 1px solid rgba(125, 168, 232, 0.34) !important;
    color: #E2EEFF !important;
    transition: background 180ms ease, border-color 180ms ease, transform 180ms ease !important;
}
div[data-testid="stDownloadButton"] button *,
div[data-testid="stDownloadButton"] button[kind="primary"] *,
div[data-testid="stDownloadButton"] button[data-testid="stBaseButton-primary"] * {
    color: inherit !important;
    fill: currentColor !important;
}
div[data-testid="stDownloadButton"] button[kind="primary"],
div[data-testid="stDownloadButton"] button[data-testid="stBaseButton-primary"] {
    background: linear-gradient(135deg, #2563EB 0%, #3B82F6 100%) !important;
    border-color: rgba(147, 197, 253, 0.55) !important;
    color: #FFFFFF !important;
    box-shadow: 0 6px 18px rgba(37, 99, 235, 0.35) !important;
}
div[data-testid="stDownloadButton"] button:hover {
    transform: translateY(-1px) !important;
    border-color: rgba(125, 211, 252, 0.65) !important;
}

/* Batch cap warning (dark amber glass) */
.fg-cap-warning {
    background: rgba(180, 83, 9, 0.16);
    border: 1px solid rgba(251, 191, 36, 0.42);
    border-left: 4px solid #F59E0B;
    border-radius: 12px;
    padding: 12px 16px;
    margin: 10px 0 14px;
    font-size: 13px;
    color: #FDE68A;
    line-height: 1.5;
    backdrop-filter: blur(10px);
}
.fg-cap-warning strong { color: #FEF3C7; }

/* Hard Rejection Card (native dark obsidian-amber glass) */
.fg-rejection-card {
    background: linear-gradient(135deg, rgba(46, 28, 8, 0.78) 0%, rgba(12, 22, 42, 0.88) 65%);
    border: 1px solid rgba(251, 191, 36, 0.38);
    border-radius: 16px;
    padding: 22px 24px;
    margin: 14px 0 12px;
    backdrop-filter: blur(14px);
    box-shadow: 0 16px 36px rgba(2, 8, 23, 0.42), inset 0 1px 0 rgba(253, 230, 138, 0.14);
}
.fg-rejection-head { display: flex; align-items: flex-start; gap: 14px; margin-bottom: 14px; }
.fg-rejection-icon {
    width: 44px; height: 44px; flex: 0 0 44px; border-radius: 12px;
    background: rgba(245, 158, 11, 0.18); border: 1px solid rgba(251, 191, 36, 0.45);
    color: #FBBF24; display: inline-flex; align-items: center; justify-content: center;
}
.fg-rejection-badge {
    display: inline-block; font-family: var(--fg-mono); font-size: 10px; font-weight: 700;
    letter-spacing: 0.08em; text-transform: uppercase; color: #FCD34D;
    background: rgba(245, 158, 11, 0.16); border: 1px solid rgba(251, 191, 36, 0.35);
    border-radius: 999px; padding: 2px 10px; margin-bottom: 5px;
}
.fg-rejection-title { font-size: 19px; font-weight: 700; color: #FEF3C7; letter-spacing: -0.02em; line-height: 1.25; }
.fg-rejection-file { font-family: var(--fg-mono); font-size: 11.5px; color: #94A3B8; margin-top: 2px; word-break: break-word; }
.fg-rejection-reason {
    background: rgba(11, 20, 38, 0.65); border: 1px solid rgba(251, 191, 36, 0.25);
    border-radius: 10px; padding: 12px 14px; font-size: 13.5px; color: #E2E8F0; line-height: 1.55; margin-bottom: 14px;
}
.fg-rejection-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 12px; }
.fg-rejection-box {
    background: rgba(10, 19, 36, 0.58); border: 1px solid rgba(148, 163, 184, 0.18);
    border-radius: 10px; padding: 12px 14px;
}
.fg-rejection-box-title { font-family: var(--fg-mono); font-size: 10.5px; font-weight: 700; letter-spacing: 0.07em; text-transform: uppercase; margin-bottom: 7px; }
.fg-title-ok { color: #34D399; }
.fg-title-no { color: #FB7185; }
.fg-rejection-list { margin: 0; padding-left: 16px; font-size: 12.5px; color: #CBD5E1; line-height: 1.65; }
.fg-rejection-suppressed { margin-top: 12px; padding-top: 10px; border-top: 1px solid rgba(148, 163, 184, 0.16); font-family: var(--fg-mono); font-size: 11px; color: #94A3B8; }

/* Live Viewfinder Scanner (Dark Obsidian Glass + Ice-Cyan Laser Beam) */
.fg-live-scan {
    display: grid; grid-template-columns: 118px 1fr; gap: 20px; align-items: center;
    background: rgba(11, 22, 42, 0.78); border: 1px solid rgba(96, 165, 250, 0.30);
    border-radius: 16px; padding: 18px 22px; margin: 14px 0 16px;
    backdrop-filter: blur(14px);
    box-shadow: 0 16px 34px rgba(2, 8, 23, 0.42), inset 0 1px 0 rgba(147, 197, 253, 0.16);
}
.fg-vf-frame {
    position: relative; width: 112px; height: 158px; border-radius: 12px; overflow: hidden;
    background: #071021; border: 1px solid rgba(56, 189, 248, 0.42);
    box-shadow: 0 8px 22px rgba(2, 8, 23, 0.45);
}
.fg-vf-img { width: 100%; height: 100%; object-fit: cover; display: block; opacity: 0.92; }
.fg-vf-tint { position: absolute; inset: 0; background: linear-gradient(180deg, rgba(8,18,38,0.22), rgba(8,18,38,0.06) 50%, rgba(8,18,38,0.28)); pointer-events: none; }
.fg-vf-corner { position: absolute; width: 14px; height: 14px; border: 2.5px solid #38BDF8; pointer-events: none; z-index: 3; }
.fg-vf-tl { top: 6px; left: 6px; border-right: 0; border-bottom: 0; border-top-left-radius: 4px; }
.fg-vf-tr { top: 6px; right: 6px; border-left: 0; border-bottom: 0; border-top-right-radius: 4px; }
.fg-vf-bl { bottom: 6px; left: 6px; border-right: 0; border-top: 0; border-bottom-left-radius: 4px; }
.fg-vf-br { bottom: 6px; right: 6px; border-left: 0; border-top: 0; border-bottom-right-radius: 4px; }
.fg-vf-beam {
    position: absolute; left: 0; right: 0; top: 0; height: 3px; z-index: 2;
    background: linear-gradient(90deg, transparent 0%, #38BDF8 20%, #E0F2FE 50%, #38BDF8 80%, transparent 100%);
    box-shadow: 0 0 14px 3px rgba(56, 189, 248, 0.85), 0 8px 24px 4px rgba(129, 140, 248, 0.35);
    will-change: transform; animation: fg-vf-sweep 1.6s cubic-bezier(0.45, 0, 0.55, 1) infinite alternate;
}
@keyframes fg-vf-sweep { 0% { transform: translateY(6px); } 100% { transform: translateY(148px); } }
.fg-scan-kicker { font-family: var(--fg-mono); font-size: 10.5px; font-weight: 700; letter-spacing: 0.08em; text-transform: uppercase; color: #7DD3FC; margin-bottom: 3px; }
.fg-scan-heading { font-size: 16px; font-weight: 700; color: #F1F5F9; margin-bottom: 10px; word-break: break-word; }
.fg-stage-list { display: flex; flex-direction: column; gap: 7px; }
.fg-stage-row {
    display: flex; align-items: center; justify-content: space-between; gap: 10px;
    padding: 7px 11px; border-radius: 9px;
    border: 1px solid rgba(148, 163, 184, 0.16); background: rgba(15, 29, 52, 0.52);
    font-size: 12.5px; color: #94A3B8;
}
.fg-stage-left { display: flex; align-items: center; gap: 9px; min-width: 0; }
.fg-stage-dot { width: 17px; height: 17px; flex: 0 0 17px; border-radius: 50%; display: inline-flex; align-items: center; justify-content: center; border: 1.5px solid rgba(148,163,184,0.45); background: transparent; }
.fg-stage-active { background: rgba(37, 99, 235, 0.20); border-color: rgba(96, 165, 250, 0.52); color: #F8FAFC; font-weight: 600; }
.fg-stage-active .fg-stage-dot { border-color: #38BDF8; background: #38BDF8; box-shadow: 0 0 0 4px rgba(56, 189, 248, 0.22); }
.fg-stage-done { background: rgba(5, 150, 105, 0.18); border-color: rgba(52, 211, 153, 0.42); color: #A7F3D0; font-weight: 600; }
.fg-stage-done .fg-stage-dot { border-color: #10B981; background: #10B981; color: #FFFFFF; }
.fg-stage-time { font-family: var(--fg-mono); font-size: 11px; color: #7DD3FC; white-space: nowrap; }
.fg-stage-done .fg-stage-time { color: #34D399; }

/* Dark Glass Batch KPI Strip */
.fg-batch-kpis { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 12px; margin: 14px 0 16px; }
.fg-kpi-card {
    background: rgba(11, 22, 42, 0.72); border: 1px solid rgba(132, 163, 211, 0.22);
    border-radius: 14px; padding: 14px 16px; backdrop-filter: blur(12px);
}
.fg-kpi-label { font-family: var(--fg-mono); font-size: 10px; font-weight: 700; letter-spacing: 0.08em; text-transform: uppercase; color: #94A3B8; margin-bottom: 4px; }
.fg-kpi-val { font-family: var(--fg-mono); font-size: 26px; font-weight: 700; color: #F8FAFC; line-height: 1.1; }
.fg-kpi-sub { font-size: 11.5px; color: #94A3B8; margin-top: 3px; }
.fg-kpi-authentic { border-top: 2px solid #10B981; } .fg-kpi-authentic .fg-kpi-val { color: #34D399; }
.fg-kpi-forged { border-top: 2px solid #F43F5E; } .fg-kpi-forged .fg-kpi-val { color: #FB7185; }
.fg-kpi-invalid { border-top: 2px solid #F59E0B; } .fg-kpi-invalid .fg-kpi-val { color: #FBBF24; }
.fg-kpi-total { border-top: 2px solid #60A5FA; }

/* Dark Glass Export Bar (Signature Prism Top Hairline + Cohesive Rounded Buttons) */
#root .stApp .st-key-fg-export-bar {
    position: relative !important;
    overflow: hidden !important;
    background: linear-gradient(180deg, rgba(16, 30, 56, 0.72) 0%, rgba(10, 20, 40, 0.78) 100%) !important;
    border: 1px solid rgba(124, 166, 224, 0.24) !important;
    border-radius: 14px !important;
    padding: 16px 20px !important;
    margin-bottom: 14px !important;
    backdrop-filter: blur(12px) !important;
    box-shadow: inset 0 1px 0 rgba(190, 226, 255, 0.08), 0 14px 32px rgba(3, 8, 18, 0.30) !important;
}
#root .stApp .st-key-fg-export-bar::before {
    content: "";
    position: absolute;
    top: 0; left: 0; right: 0;
    height: 1.5px;
    pointer-events: none;
    background: linear-gradient(90deg, transparent 16%, rgba(94, 234, 212, 0.78) 40%, rgba(98, 185, 255, 0.88) 52%, rgba(168, 123, 255, 0.78) 64%, transparent 84%);
}
#root .stApp .st-key-fg-export-bar div[data-testid="stHorizontalBlock"] {
    align-items: center !important;
}
#root .stApp .st-key-fg-export-bar div[data-testid="stDownloadButton"] button,
#root .stApp .st-key-fg-export-bar div[data-testid="stButton"] button,
#root .stApp .st-key-fg-export-bar div[data-testid="stDownloadButton"] button[data-testid="stBaseButton-secondary"],
#root .stApp .st-key-fg-export-bar div[data-testid="stButton"] button[data-testid="stBaseButton-secondary"] {
    width: 100% !important;
    height: 42px !important;
    min-height: 42px !important;
    max-height: 42px !important;
    padding: 0 16px !important;
    border-radius: 10px !important;
    background: rgba(15, 27, 52, 0.72) !important;
    border: 1px solid rgba(148, 163, 184, 0.28) !important;
    border-left: 1px solid rgba(148, 163, 184, 0.28) !important;
    border-bottom: 1px solid rgba(148, 163, 184, 0.28) !important;
    box-shadow: none !important;
    color: #E2E8F0 !important;
    font-family: var(--fg-sans) !important;
    font-size: 13px !important;
    font-weight: 600 !important;
    display: inline-flex !important;
    align-items: center !important;
    justify-content: center !important;
    white-space: nowrap !important;
    transition: background 180ms ease, border-color 180ms ease, color 180ms ease, transform 180ms ease, box-shadow 180ms ease !important;
}
#root .stApp .st-key-fg-export-bar div[data-testid="stDownloadButton"] button *,
#root .stApp .st-key-fg-export-bar div[data-testid="stButton"] button * {
    color: inherit !important;
    fill: currentColor !important;
    margin: 0 !important;
}
#root .stApp .st-key-fg-export-bar div[data-testid="stDownloadButton"] button:hover,
#root .stApp .st-key-fg-export-bar div[data-testid="stButton"] button:hover {
    background: rgba(30, 58, 138, 0.38) !important;
    border-color: rgba(56, 189, 248, 0.58) !important;
    color: #FFFFFF !important;
    transform: translateY(-1px) !important;
    box-shadow: 0 6px 18px rgba(14, 116, 144, 0.22) !important;
}
#root .stApp .st-key-fg-export-bar div[data-testid="stDownloadButton"] button[kind="primary"],
#root .stApp .st-key-fg-export-bar div[data-testid="stDownloadButton"] button[data-testid="stBaseButton-primary"] {
    background: linear-gradient(135deg, #2563EB 0%, #38BDF8 100%) !important;
    border: 1px solid rgba(147, 197, 253, 0.52) !important;
    color: #FFFFFF !important;
    font-weight: 700 !important;
    box-shadow: 0 6px 20px rgba(37, 99, 235, 0.34), inset 0 1px 0 rgba(255, 255, 255, 0.22) !important;
}
#root .stApp .st-key-fg-export-bar div[data-testid="stDownloadButton"] button[kind="primary"]:hover,
#root .stApp .st-key-fg-export-bar div[data-testid="stDownloadButton"] button[data-testid="stBaseButton-primary"]:hover {
    background: linear-gradient(135deg, #1D4ED8 0%, #0EA5E9 100%) !important;
    border-color: rgba(186, 230, 253, 0.78) !important;
    box-shadow: 0 8px 24px rgba(56, 189, 248, 0.36) !important;
    color: #FFFFFF !important;
}
.fg-export-title { font-size: 16px; font-weight: 700; color: #F8FAFC; letter-spacing: -0.015em; }
.fg-export-sub { font-size: 12.25px; color: #94A3B8; margin-top: 2px; line-height: 1.4; }

/* Dark Silk Glass FAQ Accordions & Legal Governance Cards */
#root .stApp .st-key-fg-faq-list {
    display: flex !important;
    flex-direction: column !important;
    gap: 8px !important;
}
#root .stApp .st-key-fg-faq-list > div[data-testid="stElementContainer"] {
    margin: 0 !important;
}
#root .stApp .st-key-fg-faq-list div[data-testid="stExpander"] {
    margin: 0 !important;
    background: rgba(10, 20, 42, 0.60) !important;
    border: 1px solid rgba(148, 163, 184, 0.16) !important;
    border-radius: 12px !important;
    backdrop-filter: blur(12px) !important;
    box-shadow: 0 6px 18px rgba(2, 8, 23, 0.22) !important;
    overflow: hidden !important;
    transition: border-color 180ms ease, background 180ms ease !important;
}
#root .stApp .st-key-fg-faq-list div[data-testid="stExpander"]:hover,
#root .stApp .st-key-fg-faq-list div[data-testid="stExpander"]:has(details[open]) {
    border-color: rgba(56, 189, 248, 0.45) !important;
    background: rgba(14, 27, 54, 0.72) !important;
}
#root .stApp .st-key-fg-faq-list div[data-testid="stExpander"] details {
    background: transparent !important;
    border: none !important;
}
#root .stApp .st-key-fg-faq-list div[data-testid="stExpander"] summary {
    padding: 13px 16px !important;
    background: transparent !important;
    border: none !important;
    color: #F1F5F9 !important;
    font-size: 13.5px !important;
    font-weight: 600 !important;
}
#root .stApp .st-key-fg-faq-list div[data-testid="stExpander"] details[open] summary {
    border-bottom: 1px solid rgba(148, 163, 184, 0.14) !important;
}
#root .stApp .st-key-fg-faq-list div[data-testid="stExpander"] summary p {
    color: #F1F5F9 !important;
    font-size: 13.5px !important;
    font-weight: 600 !important;
    margin: 0 !important;
}
#root .stApp .st-key-fg-faq-list div[data-testid="stExpander"] summary:hover p {
    color: #7DD3FC !important;
}
#root .stApp .st-key-fg-faq-list div[data-testid="stExpander"] summary svg {
    color: #62B9FF !important;
    fill: #62B9FF !important;
}
#root .stApp .st-key-fg-faq-list div[data-testid="stExpander"] details:not([open]) [data-testid="stExpanderDetails"] {
    display: none !important;
}
#root .stApp .st-key-fg-faq-list div[data-testid="stExpander"] [data-testid="stExpanderDetails"] {
    padding: 12px 16px 14px !important;
    background: rgba(7, 15, 32, 0.32) !important;
    border: none !important;
    color: #CBD5E1 !important;
}

#root .stApp .st-key-fg-legal-cards div[data-testid="stButton"] button,
#root .stApp .st-key-fg-legal-cards div[data-testid="stButton"] button[data-testid="stBaseButton-secondary"] {
    height: 46px !important;
    min-height: 46px !important;
    border-radius: 10px !important;
    background: rgba(15, 27, 52, 0.72) !important;
    border: 1px solid rgba(148, 163, 184, 0.24) !important;
    border-left: 1px solid rgba(148, 163, 184, 0.24) !important;
    border-bottom: 1px solid rgba(148, 163, 184, 0.24) !important;
    color: #E2E8F0 !important;
    font-size: 13px !important;
    font-weight: 600 !important;
    box-shadow: 0 6px 18px rgba(2, 8, 23, 0.24) !important;
    backdrop-filter: blur(10px) !important;
    display: inline-flex !important;
    align-items: center !important;
    justify-content: center !important;
    gap: 8px !important;
    transition: background 180ms ease, border-color 180ms ease, color 180ms ease, transform 180ms ease !important;
}
#root .stApp .st-key-fg-legal-cards div[data-testid="stButton"] button::before {
    content: none !important;
    display: none !important;
}
#root .stApp .st-key-fg-legal-cards div[data-testid="stButton"] button::after {
    content: "\2197" !important;
    font-size: 12px !important;
    color: #7DD3FC !important;
    opacity: 0.8 !important;
}
#root .stApp .st-key-fg-legal-cards div[data-testid="stButton"] button * {
    color: inherit !important;
}
#root .stApp .st-key-fg-legal-cards div[data-testid="stButton"] button:hover {
    background: rgba(30, 58, 138, 0.36) !important;
    border-color: rgba(56, 189, 248, 0.56) !important;
    color: #FFFFFF !important;
    transform: translateY(-1px) !important;
}

.fg-sop-nav { display: grid; grid-template-columns: repeat(5, minmax(0, 1fr)); gap: 8px; margin-bottom: 18px; }
.fg-sop-pill {
    display: flex; flex-direction: column; gap: 2px; padding: 10px 12px;
    background: rgba(12, 24, 46, 0.66); border: 1px solid rgba(132, 163, 211, 0.22);
    border-radius: 11px; text-decoration: none !important; transition: border-color 160ms ease, background 160ms ease, transform 160ms ease;
}
.fg-sop-pill:hover { border-color: rgba(96, 165, 250, 0.58); background: rgba(29, 78, 216, 0.20); transform: translateY(-1px); }
.fg-sop-pill-num { font-family: var(--fg-mono); font-size: 10px; font-weight: 700; letter-spacing: 0.08em; color: #7DD3FC; }
.fg-sop-pill-label { font-size: 12px; font-weight: 600; color: #E2E8F0; line-height: 1.25; }

.fg-sop-header { display: flex; align-items: flex-start; gap: 12px; margin: 24px 0 8px; padding-bottom: 8px; border-bottom: 1px solid rgba(132, 163, 211, 0.22); scroll-margin-top: 20px; }
.fg-sop-badge { font-family: var(--fg-mono); font-size: 11px; font-weight: 700; color: #0B162C; background: linear-gradient(135deg, #7DD3FC, #60A5FA); border-radius: 7px; padding: 5px 10px; white-space: nowrap; }
.fg-sop-title { font-size: 17.5px; font-weight: 700; color: #F8FAFC; letter-spacing: -0.015em; line-height: 1.2; }
.fg-sop-desc { font-size: 12.25px; color: #94A3B8; margin-top: 2px; }
.fg-plain-explainer { font-size: 12.75px; color: #CBD5E1; margin: 0 0 12px; padding: 9px 13px; border-radius: 10px; background: rgba(37, 99, 235, 0.14); border: 1px solid rgba(96, 165, 250, 0.28); line-height: 1.48; }
.fg-plain-explainer strong { color: #93C5FD; }

.fg-grouped-pair { display: flex; flex-direction: column; gap: 5px; margin-bottom: 14px; }
.fg-grouped-label { font-size: 12.75px; font-weight: 700; color: #F1F5F9; margin-bottom: 2px; }
.fg-grouped-line { display: grid; grid-template-columns: 88px 1fr 78px; align-items: center; gap: 8px; font-family: var(--fg-mono); font-size: 11px; }
.fg-grouped-sub { color: #94A3B8; font-weight: 600; }
.fg-grouped-val { text-align: right; font-weight: 700; color: #E2E8F0; white-space: nowrap; }
.fg-fill-cobalt { background: linear-gradient(90deg, #3B82F6, #60A5FA) !important; }
.fg-fill-indigo { background: linear-gradient(90deg, #6366F1, #A78BFA) !important; }
.fg-fill-amber { background: linear-gradient(90deg, #D97706, #FBBF24) !important; }
.fg-fill-emerald { background: linear-gradient(90deg, #059669, #34D399) !important; }
.fg-fill-teal { background: linear-gradient(90deg, #0891B2, #22D3EE) !important; }
.fg-fill-crimson { background: linear-gradient(90deg, #E11D48, #FB7185) !important; }
.fg-legend-item { display: inline-flex; align-items: center; gap: 6px; font-family: var(--fg-mono); font-size: 10.5px; color: #CBD5E1; }
.fg-legend-swatch { width: 9px; height: 9px; border-radius: 3px; display: inline-block; }

.fg-winner-banner {
    background: linear-gradient(135deg, rgba(16, 42, 88, 0.88) 0%, rgba(14, 74, 110, 0.72) 100%);
    border: 1px solid rgba(125, 211, 252, 0.36); border-radius: 16px; padding: 20px 22px; margin-bottom: 16px;
    display: flex; align-items: center; justify-content: space-between; gap: 18px; flex-wrap: wrap;
    box-shadow: 0 14px 32px rgba(2, 8, 23, 0.38);
}
.fg-winner-kicker { font-family: var(--fg-mono); font-size: 10.5px; font-weight: 700; letter-spacing: 0.1em; text-transform: uppercase; color: #7DD3FC; margin-bottom: 4px; }
.fg-winner-title { font-size: 21px; font-weight: 800; color: #FFFFFF; letter-spacing: -0.02em; margin-bottom: 5px; }
.fg-winner-desc { font-size: 13px; color: #CBD5E1; line-height: 1.55; max-width: 64ch; }
.fg-winner-score-box { background: rgba(7, 16, 33, 0.55); border: 1px solid rgba(125, 211, 252, 0.30); border-radius: 12px; padding: 12px 18px; text-align: center; min-width: 145px; }
.fg-winner-score-num { font-family: var(--fg-mono); font-size: 30px; font-weight: 800; color: #34D399; line-height: 1.1; }
.fg-winner-score-label { font-family: var(--fg-mono); font-size: 10px; color: #BAE6FD; margin-top: 3px; }

.fg-hypo-grid { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 12px; margin-top: 12px; }
.fg-hypo-card { background: rgba(10, 19, 36, 0.62); border: 1px solid rgba(132, 163, 211, 0.22); border-top: 2px solid #60A5FA; border-radius: 12px; padding: 13px 14px; font-size: 12.5px; color: #CBD5E1; line-height: 1.5; }
.fg-hypo-tag { font-family: var(--fg-mono); font-size: 10.5px; font-weight: 700; color: #7DD3FC; margin-bottom: 4px; }
.fg-verdict-pill-invalid { background: rgba(245, 158, 11, 0.18) !important; color: #FCD34D !important; border: 1px solid rgba(251, 191, 36, 0.38) !important; }
.fg-verdict-text-invalid { color: #FBBF24 !important; font-weight: 700 !important; }
.fg-cm-cell-zero { background: rgba(15, 29, 52, 0.45); border: 1px dashed rgba(148, 163, 184, 0.32); border-radius: 12px; padding: 14px 10px; text-align: center; }
.fg-cm-num-zero { font-family: var(--fg-mono); font-size: 28px; font-weight: 800; color: #94A3B8; }
.fg-cm-tag-zero { font-family: var(--fg-mono); font-size: 11px; color: #94A3B8; font-weight: 700; margin-top: 3px; }
.fg-mono-num { font-family: var(--fg-mono); white-space: nowrap; }
.fg-delta-neg { font-family: var(--fg-mono); color: #FB7185; font-weight: 700; }

/* Dark Glass Footer Legal Links + Export Bar Pseudo Cleanup */
.st-key-fg-export-bar button::before,
.st-key-fg-export-bar button::after,
[class*="st-key-fg-footer-links-"] button::before,
[class*="st-key-fg-footer-links-"] button::after {
    content: none !important;
    display: none !important;
}
#root .stApp [class*="st-key-fg-footer-links-"] { margin-top: 6px !important; }
#root .stApp [class*="st-key-fg-footer-links-"] div[data-testid="stButton"] button,
#root .stApp [class*="st-key-fg-footer-links-"] div[data-testid="stButton"] button[data-testid="stBaseButton-secondary"] {
    background: transparent !important;
    border: none !important;
    box-shadow: none !important;
    color: #94A3B8 !important;
    font-size: 12px !important;
    font-weight: 500 !important;
    min-height: 30px !important;
    padding: 4px 10px !important;
    text-decoration: underline !important;
    text-underline-offset: 3px !important;
}
#root .stApp [class*="st-key-fg-footer-links-"] div[data-testid="stButton"] button:hover,
#root .stApp [class*="st-key-fg-footer-links-"] div[data-testid="stButton"] button[data-testid="stBaseButton-secondary"]:hover {
    color: #62B9FF !important;
    background: rgba(56, 189, 248, 0.08) !important;
    border: none !important;
    box-shadow: none !important;
    transform: none !important;
}
div[data-testid="stDialog"] [role="dialog"] {
    background: #0D182B !important; border: 1px solid rgba(125, 211, 252, 0.30) !important;
    border-radius: 16px !important; color: #E2E8F0 !important;
    box-shadow: 0 24px 60px rgba(0, 0, 0, 0.58) !important;
}
div[data-testid="stDialog"] [role="dialog"] h1,
div[data-testid="stDialog"] [role="dialog"] h2,
div[data-testid="stDialog"] [role="dialog"] h3,
div[data-testid="stDialog"] [role="dialog"] p { color: #E2E8F0 !important; }
div[data-testid="stDialog"] button[aria-label="Close"] {
    color: #CBD5E1 !important; background: rgba(255, 255, 255, 0.08) !important;
    border: 1px solid rgba(148, 163, 184, 0.28) !important; border-radius: 8px !important;
}
.fg-legal-highlight { background: rgba(37, 99, 235, 0.18); border: 1px solid rgba(96, 165, 250, 0.35); border-radius: 10px; padding: 11px 14px; margin-bottom: 12px; font-size: 12.75px; color: #E2E8F0; line-height: 1.5; }
.fg-legal-section { background: rgba(15, 29, 52, 0.65); border: 1px solid rgba(132, 163, 211, 0.20); border-radius: 10px; padding: 12px 14px; margin-bottom: 9px; font-size: 12.75px; color: #CBD5E1; line-height: 1.55; }
.fg-legal-section h4 { font-size: 13.5px; font-weight: 700; color: #93C5FD; margin: 0 0 4px; }

/* Guide & FAQ Dark Cards */
.fg-guide-brand-head { display: flex; align-items: center; gap: 12px; }
.fg-guide-brand-mark { width: 44px; height: 44px; flex: 0 0 44px; border-radius: 11px; overflow: hidden; background: #0C172B; border: 1px solid rgba(110, 198, 255, 0.4); }
.fg-meaning-grid { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 12px; }
.fg-meaning-card { background: rgba(10, 19, 36, 0.58); border: 1px solid rgba(132, 163, 211, 0.20); border-radius: 12px; padding: 13px 15px; font-size: 12.75px; color: #CBD5E1; line-height: 1.55; }
.fg-meaning-title { font-size: 13.5px; font-weight: 700; color: #F1F5F9; margin-bottom: 4px; }
.fg-faq-grid { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 12px; margin-top: 8px; }
.fg-faq-card {
    background: rgba(10, 20, 42, 0.58);
    backdrop-filter: blur(12px);
    -webkit-backdrop-filter: blur(12px);
    border: 1px solid rgba(132, 163, 211, 0.20);
    border-radius: 12px;
    padding: 15px 16px;
    transition: border-color 0.2s ease, background 0.2s ease;
}
.fg-faq-card:hover {
    border-color: rgba(56, 189, 248, 0.42);
    background: rgba(14, 27, 54, 0.68);
}
.fg-faq-q { font-size: 13.5px; font-weight: 700; color: #F1F5F9; margin: 0 0 6px; line-height: 1.35; }
.fg-faq-a { font-size: 12.75px; color: #CBD5E1; line-height: 1.55; margin: 0; }

/* Uploader help ? button stays transparent inside dark theme */
div[data-testid="stFileUploader"] label button,
div[data-testid="stTooltipIcon"] button,
div[data-testid="stTooltipHoverTarget"] button {
    background: transparent !important; border: none !important; box-shadow: none !important; padding: 2px !important; min-height: 0 !important;
}

/* Responsive safety for new dark components */
@media (max-width: 1024px) {
    .fg-sop-nav { grid-template-columns: repeat(3, minmax(0, 1fr)); }
    .fg-batch-kpis { grid-template-columns: repeat(2, minmax(0, 1fr)); }
}
@media (max-width: 768px) {
    .fg-rejection-grid, .fg-hypo-grid, .fg-meaning-grid, .fg-faq-grid { grid-template-columns: 1fr !important; }
    .fg-sop-nav { grid-template-columns: repeat(2, minmax(0, 1fr)) !important; }
    [class*="st-key-fg-footer-links-"] div[data-testid="stHorizontalBlock"] > div[data-testid="stColumn"]:first-child,
    [class*="st-key-fg-footer-links-"] div[data-testid="stHorizontalBlock"] > div[data-testid="stColumn"]:last-child { display: none !important; }
}
@media (max-width: 480px) {
    .fg-live-scan { grid-template-columns: 1fr; justify-items: center; }
    .fg-live-scan > div:last-child { width: 100%; }
    .fg-batch-kpis, .fg-sop-nav { grid-template-columns: 1fr !important; }
    div[data-testid="stRadio"] > div[data-testid="stRadioGroup"],
    div[data-testid="stRadio"] div[role="radiogroup"] { gap: 10px !important; flex-wrap: wrap !important; }
    div[data-testid="stRadio"] label p { font-size: 12px !important; white-space: nowrap !important; }
}
@media print {
    .fg-bokeh-field, div[data-testid="stRadio"], .st-key-fg-export-bar, .fg-sop-nav, [class*="st-key-fg-footer-links-"], div[data-testid="stFileUploader"] { display: none !important; }
    .fg-panel, .fg-chart-card, .fg-table-card, .fg-winner-banner, .fg-sop-header { break-inside: avoid !important; page-break-inside: avoid !important; }
}

/* ===== Clean-up pass: transparent brand mark, result banner, footer ===== */
.fg-brand-mark, .fg-guide-brand-mark {
    background: transparent !important;
    border: none !important;
    box-shadow: none !important;
    backdrop-filter: none !important;
    border-radius: 0 !important;
    overflow: visible !important;
}
.fg-brand-mark::after { display: none !important; }
.fg-brand-mark .fg-brand-logo-img, .fg-guide-brand-mark .fg-brand-logo-img {
    object-fit: contain !important;
    border-radius: 0 !important;
    filter: drop-shadow(0 4px 14px rgba(43, 100, 242, 0.45));
}
.fg-topbar:hover .fg-brand-mark { box-shadow: none !important; border: none !important; }

.fg-verdict-banner {
    display: flex; align-items: center; justify-content: space-between; gap: 20px;
    margin: 6px 0 18px; padding: 18px 22px; border-radius: 14px;
    background: rgba(12, 23, 43, 0.72); border: 1px solid rgba(125, 168, 232, 0.28);
    border-left: 4px solid #34D399;
}
.fg-verdict-banner-forged { border-left-color: #FB7185; }
.fg-verdict-banner-kicker { font-size: 11px; font-weight: 700; letter-spacing: 0.08em; text-transform: uppercase; color: #94A3B8; }
.fg-verdict-banner-title { font-size: 24px; font-weight: 800; letter-spacing: -0.01em; margin: 2px 0 4px; color: #34D399; }
.fg-verdict-banner-forged .fg-verdict-banner-title { color: #FB7185; }
.fg-verdict-banner-desc { font-size: 13.5px; color: #CBD5E1; line-height: 1.5; }
.fg-verdict-banner-side { text-align: right; flex: 0 0 auto; }
.fg-verdict-banner-num { font-family: "JetBrains Mono", monospace; font-size: 28px; font-weight: 700; color: #F1F5F9; }
.fg-verdict-banner-label { font-size: 11.5px; color: #94A3B8; }

.fg-table-note { font-size: 12px; color: #94A3B8; line-height: 1.5; padding: 10px 4px 2px; }
.fg-body-text { font-size: 14px; color: #CBD5E1; line-height: 1.7; margin: 0; }
.fg-footer .fg-scope-disclaimer { text-align: center !important; justify-content: center !important; }
.fg-footer-credit { text-align: center; font-size: 11.5px; color: #64748B; line-height: 1.6; margin: 10px 0 18px; }

@media (max-width: 640px) {
    .fg-verdict-banner { flex-direction: column; align-items: flex-start; }
    .fg-verdict-banner-side { text-align: left; }
}
div[data-testid="stRadio"] label[data-testid="stRadioOption"]:nth-of-type(2)::before,
div[data-testid="stRadio"] label[data-baseweb="radio"]:nth-of-type(2)::before,
div[data-testid="stRadio"] label:nth-child(2)::before,
div[data-testid="stRadio"] [data-testid="stRadioGroup"] > :nth-child(2) label::before,
div[data-testid="stRadio"] div[role="radiogroup"] > :nth-child(2) label::before {
    -webkit-mask-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%23000' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'%3E%3Ccircle cx='12' cy='12' r='10'/%3E%3Cline x1='12' y1='16' x2='12' y2='12'/%3E%3Cline x1='12' y1='8' x2='12.01' y2='8'/%3E%3C/svg%3E") !important;
    mask-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%23000' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'%3E%3Ccircle cx='12' cy='12' r='10'/%3E%3Cline x1='12' y1='16' x2='12' y2='12'/%3E%3Cline x1='12' y1='8' x2='12.01' y2='8'/%3E%3C/svg%3E") !important;
}
div[data-testid="stRadio"] label[data-testid="stRadioOption"]:nth-of-type(3)::before,
div[data-testid="stRadio"] label[data-baseweb="radio"]:nth-of-type(3)::before,
div[data-testid="stRadio"] label:nth-child(3)::before,
div[data-testid="stRadio"] [data-testid="stRadioGroup"] > :nth-child(3) label::before,
div[data-testid="stRadio"] div[role="radiogroup"] > :nth-child(3) label::before {
    -webkit-mask-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%23000' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M3 3v18h18'/%3E%3Crect x='7' y='10' width='3' height='7' rx='1'/%3E%3Crect x='12' y='6' width='3' height='11' rx='1'/%3E%3Crect x='17' y='13' width='3' height='4' rx='1'/%3E%3C/svg%3E") !important;
    mask-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%23000' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M3 3v18h18'/%3E%3Crect x='7' y='10' width='3' height='7' rx='1'/%3E%3Crect x='12' y='6' width='3' height='11' rx='1'/%3E%3Crect x='17' y='13' width='3' height='4' rx='1'/%3E%3C/svg%3E") !important;
}
div[data-testid="stRadio"] label[data-testid="stRadioOption"]:nth-of-type(4)::before,
div[data-testid="stRadio"] label[data-baseweb="radio"]:nth-of-type(4)::before,
div[data-testid="stRadio"] label:nth-child(4)::before,
div[data-testid="stRadio"] [data-testid="stRadioGroup"] > :nth-child(4) label::before,
div[data-testid="stRadio"] div[role="radiogroup"] > :nth-child(4) label::before {
    -webkit-mask-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%23000' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'%3E%3Ccircle cx='12' cy='12' r='10'/%3E%3Cpath d='M9.09 9a3 3 0 0 1 5.83 1c0 2-3 3-3 3'/%3E%3Cline x1='12' y1='17' x2='12.01' y2='17'/%3E%3C/svg%3E") !important;
    mask-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%23000' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'%3E%3Ccircle cx='12' cy='12' r='10'/%3E%3Cpath d='M9.09 9a3 3 0 0 1 5.83 1c0 2-3 3-3 3'/%3E%3Cline x1='12' y1='17' x2='12.01' y2='17'/%3E%3C/svg%3E") !important;
}

/* Export bar: kill Streamlit's markdown bottom margin so text centers with the buttons */
#root .stApp .st-key-fg-export-bar div[data-testid="stHorizontalBlock"] { align-items: center !important; }
#root .stApp .st-key-fg-export-bar div[data-testid="stColumn"] > div[data-testid="stVerticalBlock"] { gap: 0 !important; justify-content: center !important; }
#root .stApp .st-key-fg-export-bar div[data-testid="stMarkdown"],
#root .stApp .st-key-fg-export-bar div[data-testid="stMarkdownContainer"],
#root .stApp .st-key-fg-export-bar div[data-testid="stElementContainer"] { margin: 0 !important; }
#root .stApp .st-key-fg-export-bar div[data-testid="stMarkdownContainer"] > div { margin: 0 !important; }
#root .stApp .st-key-fg-export-bar .fg-export-title { line-height: 1.3 !important; margin: 0 !important; }
#root .stApp .st-key-fg-export-bar .fg-export-sub { margin: 3px 0 0 !important; }

.fg-welcome-ok { color: #34D399; }
.fg-welcome-bad { color: #FB7185; }

div[data-testid="stDialog"] .st-key-fg_welcome_start div[data-testid="stButton"] button {
    background: linear-gradient(135deg, #2563EB, #3B82F6) !important;
    border: 1px solid #60A5FA !important;
    color: #FFFFFF !important;
    font-weight: 700 !important;
    box-shadow: 0 8px 22px rgba(37, 99, 235, 0.40) !important;
    transition: transform 160ms ease, box-shadow 160ms ease, filter 160ms ease !important;
}
div[data-testid="stDialog"] .st-key-fg_welcome_start div[data-testid="stButton"] button * { color: #FFFFFF !important; }
div[data-testid="stDialog"] .st-key-fg_welcome_start div[data-testid="stButton"] button:hover {
    filter: brightness(1.08) !important; transform: translateY(-1px) !important;
    box-shadow: 0 12px 26px rgba(37, 99, 235, 0.50) !important;
}





/* ===== Welcome pop-up: glass card that matches the page ===== */
div[data-testid="stDialog"]:has(.fg-welcome-modal) {
    background: rgba(3, 7, 16, 0.66) !important;
    backdrop-filter: blur(7px) saturate(120%) !important;
    -webkit-backdrop-filter: blur(7px) saturate(120%) !important;
    animation: fgWmBackdrop 360ms ease both;
}
div[data-testid="stDialog"] [role="dialog"]:has(.fg-welcome-modal) {
    position: relative !important;
    overflow: hidden !important;
    max-width: 640px !important;
    border-radius: 20px !important;
    border: 1px solid rgba(124, 166, 224, 0.26) !important;
    background:
        radial-gradient(120% 60% at 50% -10%, rgba(56, 132, 255, 0.30), transparent 60%),
        radial-gradient(80% 50% at 100% 100%, rgba(124, 92, 255, 0.16), transparent 65%),
        linear-gradient(180deg, rgba(15, 29, 54, 0.97) 0%, rgba(9, 17, 34, 0.98) 100%) !important;
    box-shadow:
        inset 0 1px 0 rgba(190, 226, 255, 0.10),
        0 0 0 1px rgba(3, 8, 18, 0.4),
        0 30px 80px rgba(2, 6, 16, 0.70),
        0 0 60px rgba(43, 100, 242, 0.18) !important;
    animation: fgWmIn 460ms cubic-bezier(0.22, 1, 0.36, 1) both;
}
div[data-testid="stDialog"] [role="dialog"]:has(.fg-welcome-modal)::before {
    content: ""; position: absolute; top: 0; left: 0; right: 0; height: 2px; z-index: 2; pointer-events: none;
    background: linear-gradient(90deg, transparent 8%, rgba(94, 234, 212, 0.85) 32%, rgba(98, 185, 255, 0.95) 50%, rgba(168, 123, 255, 0.85) 68%, transparent 92%);
}
/* Remove the empty title row, keep the close button floating top-right */
div[data-testid="stDialog"] [role="dialog"]:has(.fg-welcome-modal) h2 { display: none !important; }
div[data-testid="stDialog"] [role="dialog"]:has(.fg-welcome-modal) > div:first-child { padding-top: 0 !important; min-height: 0 !important; }
div[data-testid="stDialog"] [role="dialog"]:has(.fg-welcome-modal) button[aria-label="Close"] {
    position: absolute !important; top: 14px !important; right: 14px !important; z-index: 3 !important;
    width: 30px !important; height: 30px !important; border-radius: 50% !important;
    background: rgba(255, 255, 255, 0.06) !important; border: 1px solid rgba(148, 163, 184, 0.22) !important;
    transition: background 160ms ease, transform 160ms ease !important;
}
div[data-testid="stDialog"] [role="dialog"]:has(.fg-welcome-modal) button[aria-label="Close"]:hover {
    background: rgba(255, 255, 255, 0.12) !important; transform: rotate(90deg) !important;
}

.fg-welcome-modal { padding: 8px 2px 0; }
.fg-wm-hero { text-align: center; }
.fg-wm-logo-wrap {
    position: relative; width: 92px; height: 92px; margin: 4px auto 10px;
    display: flex; align-items: center; justify-content: center; border-radius: 50%;
    background: radial-gradient(circle, rgba(59, 130, 246, 0.30) 0%, rgba(59, 130, 246, 0.08) 55%, transparent 72%);
}
.fg-wm-logo-wrap::after {
    content: ""; position: absolute; inset: 4px; border-radius: 50%;
    border: 1px solid rgba(125, 211, 252, 0.22);
    animation: fgWmPulse 2.8s ease-in-out 900ms infinite;
}
.fg-wm-logo { width: 76px; height: 76px; object-fit: contain; filter: drop-shadow(0 8px 20px rgba(43, 100, 242, 0.55)); }
.fg-wm-kicker { font-size: 11px; font-weight: 700; letter-spacing: 0.22em; text-transform: uppercase; color: #7DD3FC; }
.fg-wm-title {
    font-size: 34px; font-weight: 800; letter-spacing: -0.03em; line-height: 1.1; margin: 2px 0 8px;
    background: linear-gradient(180deg, #FFFFFF 0%, #C7D7F5 100%);
    -webkit-background-clip: text; background-clip: text; color: transparent;
}
.fg-wm-tagline { font-size: 16px; font-weight: 700; color: #E2E8F0; margin-bottom: 8px; }
.fg-wm-desc { font-size: 13.25px; color: #94A3B8; line-height: 1.6; max-width: 500px; margin: 0 auto; }
.fg-wm-desc em { color: #CBD5E1; }

.fg-wm-tiles { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 10px; margin: 20px 0 14px; }
.fg-wm-tile {
    text-align: left; padding: 14px 14px 13px; border-radius: 14px;
    background: linear-gradient(180deg, rgba(20, 38, 70, 0.60), rgba(12, 24, 46, 0.55));
    border: 1px solid rgba(125, 168, 232, 0.18);
    transition: transform 180ms ease, border-color 180ms ease, background 180ms ease;
}
.fg-wm-tile:hover { transform: translateY(-2px); border-color: rgba(125, 211, 252, 0.40); }
.fg-wm-icon {
    width: 34px; height: 34px; border-radius: 10px; display: inline-flex; align-items: center; justify-content: center; margin-bottom: 9px;
}
.fg-wm-blue { color: #93C5FD; background: rgba(59, 130, 246, 0.16); border: 1px solid rgba(96, 165, 250, 0.30); }
.fg-wm-violet { color: #C4B5FD; background: rgba(139, 92, 246, 0.16); border: 1px solid rgba(167, 139, 250, 0.30); }
.fg-wm-green { color: #6EE7B7; background: rgba(16, 185, 129, 0.14); border: 1px solid rgba(52, 211, 153, 0.30); }
.fg-wm-tile-title { font-size: 13.5px; font-weight: 700; color: #F1F5F9; margin-bottom: 3px; }
.fg-wm-tile-text { font-size: 12px; color: #94A3B8; line-height: 1.45; }

.fg-wm-legal {
    display: flex; gap: 10px; align-items: flex-start; padding: 11px 13px; border-radius: 12px;
    background: rgba(37, 99, 235, 0.09); border: 1px solid rgba(96, 165, 250, 0.20);
    font-size: 12px; color: #94A3B8; line-height: 1.5;
}
.fg-wm-legal svg { flex: 0 0 16px; width: 16px; height: 16px; margin-top: 1px; color: #7DD3FC; }
.fg-wm-legal strong { color: #CBD5E1; font-weight: 600; }
.fg-wm-foot { text-align: center; font-size: 11px; color: #64748B; margin: 12px 0 2px; letter-spacing: 0.02em; }

/* Expander + buttons inside the welcome pop-up */
div[data-testid="stDialog"]:has(.fg-welcome-modal) div[data-testid="stExpander"] details {
    background: rgba(12, 24, 46, 0.55) !important; border: 1px solid rgba(125, 168, 232, 0.16) !important; border-radius: 12px !important;
}
div[data-testid="stDialog"]:has(.fg-welcome-modal) div[data-testid="stExpander"] summary p { font-size: 12.5px !important; color: #CBD5E1 !important; }
div[data-testid="stDialog"]:has(.fg-welcome-modal) div[data-testid="stButton"] button { min-height: 44px !important; border-radius: 12px !important; font-size: 13.5px !important; }

/* Entrance */
@keyframes fgWmBackdrop { from { opacity: 0; } to { opacity: 1; } }
@keyframes fgWmIn { from { opacity: 0; transform: translateY(22px) scale(0.965); } to { opacity: 1; transform: none; } }
@keyframes fgWmRise { from { opacity: 0; transform: translateY(10px); } to { opacity: 1; transform: none; } }
@keyframes fgWmLogo { 0% { opacity: 0; transform: scale(0.55) rotate(-10deg); } 70% { opacity: 1; transform: scale(1.06); } 100% { transform: scale(1); } }
@keyframes fgWmPulse { 0%, 100% { opacity: 0.25; transform: scale(1); } 50% { opacity: 0.8; transform: scale(1.08); } }
.fg-wm-logo { animation: fgWmLogo 640ms cubic-bezier(0.22, 1, 0.36, 1) 90ms both; }
.fg-wm-kicker, .fg-wm-title, .fg-wm-tagline, .fg-wm-desc, .fg-wm-tile, .fg-wm-legal, .fg-wm-foot {
    animation: fgWmRise 520ms cubic-bezier(0.22, 1, 0.36, 1) both;
}
.fg-wm-kicker { animation-delay: 160ms; }
.fg-wm-title { animation-delay: 200ms; }
.fg-wm-tagline { animation-delay: 250ms; }
.fg-wm-desc { animation-delay: 300ms; }
.fg-wm-tile:nth-child(1) { animation-delay: 360ms; }
.fg-wm-tile:nth-child(2) { animation-delay: 420ms; }
.fg-wm-tile:nth-child(3) { animation-delay: 480ms; }
.fg-wm-legal { animation-delay: 540ms; }
.fg-wm-foot { animation-delay: 580ms; }
div[data-testid="stDialog"]:has(.fg-welcome-modal) div[data-testid="stExpander"],
div[data-testid="stDialog"]:has(.fg-welcome-modal) div[data-testid="stHorizontalBlock"] {
    animation: fgWmRise 520ms cubic-bezier(0.22, 1, 0.36, 1) 620ms both;
}
@media (max-width: 640px) {
    .fg-wm-tiles { grid-template-columns: 1fr; }
    .fg-wm-title { font-size: 28px; }
}
@media (prefers-reduced-motion: reduce) {
    div[data-testid="stDialog"]:has(.fg-welcome-modal), div[data-testid="stDialog"] [role="dialog"]:has(.fg-welcome-modal),
    .fg-welcome-modal *, .fg-wm-logo-wrap::after,
    div[data-testid="stDialog"]:has(.fg-welcome-modal) div[data-testid="stExpander"],
    div[data-testid="stDialog"]:has(.fg-welcome-modal) div[data-testid="stHorizontalBlock"] { animation: none !important; }
}

div[data-testid="stDialog"] > div:has(.fg-welcome-modal) {
    background: transparent !important; box-shadow: none !important; border: none !important;
    max-width: 640px !important; width: calc(100vw - 32px) !important;
}
div[data-testid="stDialog"] [role="dialog"]:has(.fg-welcome-modal) { width: 100% !important; }

/* ===== Main navigation (instant tabs) ===== */
.st-key-fg_nav > div > [role="tablist"] {
    gap: 30px !important; padding: 0 2px !important; margin: 2px 0 22px !important;
    border-bottom: 1px solid rgba(132, 163, 211, 0.18) !important;
    overflow-x: auto !important; scrollbar-width: none !important;
}
.st-key-fg_nav > div > [role="tablist"]::-webkit-scrollbar { display: none; }
.st-key-fg_nav > div > [role="tablist"] > [data-testid="stTab"] {
    display: flex !important; align-items: center !important; gap: 8px !important;
    padding: 12px 2px 13px !important; background: transparent !important; border: none !important;
    cursor: pointer !important; position: relative !important; flex: 0 0 auto !important;
}
.st-key-fg_nav > div > [role="tablist"] > [data-testid="stTab"] p { font-size: 14.5px !important; font-weight: 600 !important; color: #94A3B8 !important; margin: 0 !important; white-space: nowrap !important; transition: color 160ms ease !important; }
.st-key-fg_nav > div > [role="tablist"] > [data-testid="stTab"]:hover p { color: #E2E8F0 !important; }
.st-key-fg_nav > div > [role="tablist"] > [data-testid="stTab"][aria-selected="true"] p { color: #FFFFFF !important; font-weight: 700 !important; }
.st-key-fg_nav > div > [role="tablist"] > [data-testid="stTab"]::before {
    content: ""; width: 16px; height: 16px; flex: 0 0 16px; display: inline-block;
    background-color: #64748B; transition: background-color 160ms ease;
    -webkit-mask-repeat: no-repeat; mask-repeat: no-repeat; -webkit-mask-position: center; mask-position: center;
    -webkit-mask-size: contain; mask-size: contain;
}
.st-key-fg_nav > div > [role="tablist"] > [data-testid="stTab"]:hover::before { background-color: #CBD5E1; }
.st-key-fg_nav > div > [role="tablist"] > [data-testid="stTab"][aria-selected="true"]::before { background-color: #7DD3FC; }
.st-key-fg_nav > div > [role="tablist"] > [data-testid="stTab"]:nth-child(1)::before { -webkit-mask-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%23000' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M4 3h16v18l-3-2-2.5 2L12 19l-2.5 2L7 19l-3 2V3z'/%3E%3Cpath d='M8 8h8'/%3E%3Cpath d='M8 12h8'/%3E%3Cpath d='M8 16h5'/%3E%3C/svg%3E"); mask-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%23000' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M4 3h16v18l-3-2-2.5 2L12 19l-2.5 2L7 19l-3 2V3z'/%3E%3Cpath d='M8 8h8'/%3E%3Cpath d='M8 12h8'/%3E%3Cpath d='M8 16h5'/%3E%3C/svg%3E"); }
.st-key-fg_nav > div > [role="tablist"] > [data-testid="stTab"]:nth-child(2)::before { -webkit-mask-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%23000' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'%3E%3Ccircle cx='12' cy='12' r='10'/%3E%3Cline x1='12' y1='16' x2='12' y2='12'/%3E%3Cline x1='12' y1='8' x2='12.01' y2='8'/%3E%3C/svg%3E"); mask-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%23000' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'%3E%3Ccircle cx='12' cy='12' r='10'/%3E%3Cline x1='12' y1='16' x2='12' y2='12'/%3E%3Cline x1='12' y1='8' x2='12.01' y2='8'/%3E%3C/svg%3E"); }
.st-key-fg_nav > div > [role="tablist"] > [data-testid="stTab"]:nth-child(3)::before { -webkit-mask-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%23000' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M3 3v18h18'/%3E%3Crect x='7' y='10' width='3' height='7' rx='1'/%3E%3Crect x='12' y='6' width='3' height='11' rx='1'/%3E%3Crect x='17' y='13' width='3' height='4' rx='1'/%3E%3C/svg%3E"); mask-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%23000' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M3 3v18h18'/%3E%3Crect x='7' y='10' width='3' height='7' rx='1'/%3E%3Crect x='12' y='6' width='3' height='11' rx='1'/%3E%3Crect x='17' y='13' width='3' height='4' rx='1'/%3E%3C/svg%3E"); }
.st-key-fg_nav > div > [role="tablist"] > [data-testid="stTab"]:nth-child(4)::before { -webkit-mask-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%23000' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'%3E%3Ccircle cx='12' cy='12' r='10'/%3E%3Cpath d='M9.09 9a3 3 0 0 1 5.83 1c0 2-3 3-3 3'/%3E%3Cline x1='12' y1='17' x2='12.01' y2='17'/%3E%3C/svg%3E"); mask-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%23000' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'%3E%3Ccircle cx='12' cy='12' r='10'/%3E%3Cpath d='M9.09 9a3 3 0 0 1 5.83 1c0 2-3 3-3 3'/%3E%3Cline x1='12' y1='17' x2='12.01' y2='17'/%3E%3C/svg%3E"); }

.st-key-fg_nav > div > [role="tablist"] > [data-testid="stTab"] .react-aria-SelectionIndicator {
    height: 2px !important; bottom: -1px !important; border-radius: 2px !important;
    background: linear-gradient(90deg, #38BDF8, #818CF8) !important;
    box-shadow: 0 0 10px rgba(56, 189, 248, 0.55) !important;
}
.st-key-fg_nav > div > [data-testid="stTabPanel"], .st-key-fg_nav > div > [role="tabpanel"] { animation: fgTabIn 260ms ease both; }
@keyframes fgTabIn { from { opacity: 0; transform: translateY(6px); } to { opacity: 1; transform: none; } }
@media (max-width: 640px) {
    .st-key-fg_nav > div > [role="tablist"] { gap: 20px !important; }
    .st-key-fg_nav > div > [role="tablist"] > [data-testid="stTab"] p { font-size: 13px !important; }
}
@media (prefers-reduced-motion: reduce) {
    .st-key-fg_nav > div > [data-testid="stTabPanel"], .st-key-fg_nav > div > [role="tabpanel"] { animation: none !important; }
}

/* ===== Plain-English help tips (?) ===== */
.fg-tip {
    position: relative; display: inline-flex; align-items: center; justify-content: center;
    width: 15px; height: 15px; margin-left: 6px; border-radius: 50%; vertical-align: 1px;
    font-size: 10px; font-weight: 700; line-height: 1; font-style: normal; text-transform: none; letter-spacing: 0;
    color: #7DD3FC; background: rgba(56, 189, 248, 0.12); border: 1px solid rgba(56, 189, 248, 0.35);
    cursor: help; outline: none; transition: background 150ms ease, color 150ms ease;
}
.fg-tip:hover, .fg-tip:focus { background: #38BDF8; color: #04111F; }
.fg-tip::after {
    content: attr(data-tip); position: absolute; top: calc(100% + 8px); left: 50%; transform: translate(-50%, -4px);
    width: 230px; padding: 9px 11px; border-radius: 9px; z-index: 50;
    background: #0B1426; border: 1px solid rgba(125, 211, 252, 0.28); box-shadow: 0 12px 28px rgba(0, 0, 0, 0.45);
    color: #E2E8F0; font-size: 12px; font-weight: 500; line-height: 1.45; text-align: left; white-space: normal;
    opacity: 0; visibility: hidden; pointer-events: none; transition: opacity 140ms ease, transform 140ms ease;
}
.fg-tip:hover::after, .fg-tip:focus::after { opacity: 1; visibility: visible; transform: translate(-50%, 0); }
.fg-tip-r::after { left: auto; right: -6px; transform: translate(0, -4px); }
.fg-tip-r:hover::after, .fg-tip-r:focus::after { transform: translate(0, 0); }
.fg-tip-inline { cursor: default; margin: 0 2px; }
.fg-tip-inline::after { display: none; }
.fg-metrics-table th .fg-tip, .fg-records-table th .fg-tip { margin-left: 5px; }
.fg-table-scroll { padding-bottom: 2px; }
</style>
"""
