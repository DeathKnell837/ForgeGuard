PREMIUM_CSS = """<style>
/* ForgeGuard visual system — Unified Midnight Forensics Workspace. Presentation only. */

:root {
    --fg-bg: #070C17;
    --fg-surface: rgba(14, 23, 39, 0.78);
    --fg-surface-solid: #0E1727;
    --fg-surface-elevated: rgba(20, 33, 54, 0.86);
    --fg-surface-muted: rgba(11, 19, 33, 0.72);

    --fg-border: rgba(125, 165, 215, 0.16);
    --fg-border-strong: rgba(125, 165, 215, 0.28);
    --fg-border-subtle: rgba(125, 165, 215, 0.10);

    --fg-ink: #F1F5F9;
    --fg-ink-2: #CBD5E1;
    --fg-muted: #94A3B8;
    --fg-subtle: #64748B;

    --fg-accent: #38BDF8;
    --fg-accent-primary: #2563EB;
    --fg-accent-hover: #7DD3FC;
    --fg-accent-soft: rgba(56, 189, 248, 0.10);
    --fg-accent-border: rgba(56, 189, 248, 0.30);

    --fg-authentic: #34D399;
    --fg-authentic-bg: rgba(16, 185, 129, 0.12);
    --fg-authentic-border: rgba(52, 211, 153, 0.32);

    --fg-forged: #FB7185;
    --fg-forged-bg: rgba(244, 63, 94, 0.12);
    --fg-forged-border: rgba(251, 113, 133, 0.32);

    --fg-warning: #FBBF24;
    --fg-warning-bg: rgba(245, 158, 11, 0.12);
    --fg-warning-border: rgba(251, 191, 36, 0.32);

    --fg-info: #60A5FA;
    --fg-info-bg: rgba(59, 130, 246, 0.12);
    --fg-info-border: rgba(96, 165, 250, 0.30);

    --fg-violet: #A78BFA;

    --fg-sans: "Plus Jakarta Sans", -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
    --fg-mono: "JetBrains Mono", ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;

    --fg-shadow-xs: 0 2px 8px rgba(2, 6, 23, 0.22);
    --fg-shadow-sm: 0 8px 24px rgba(2, 6, 23, 0.26);
    --fg-shadow-md: 0 16px 40px rgba(2, 6, 23, 0.36);

    --fg-r-sm: 8px;
    --fg-r-md: 12px;
    --fg-r-lg: 14px;
    --fg-r-pill: 999px;
}

/* Base Canvas & Viewport */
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
    background: transparent !important;
    color: var(--fg-ink) !important;
    width: 100% !important;
    max-width: 100vw !important;
    overflow-x: clip !important;
    overflow-y: auto !important;
}

.stApp {
    background-color: var(--fg-bg) !important;
    background-image:
        radial-gradient(ellipse 68% 48% at 10% 0%, rgba(24, 100, 178, 0.18), transparent 72%),
        radial-gradient(ellipse 58% 46% at 92% 4%, rgba(79, 70, 229, 0.11), transparent 74%),
        linear-gradient(180deg, #09101E 0%, #070C17 58%, #060A13 100%) !important;
    background-attachment: fixed !important;
}

/* Hide Streamlit Chrome & Unused Sidebar */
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

/* Execution Status Indicator */
div[data-testid="stStatusWidget"] {
    display: inline-flex !important;
    visibility: visible !important;
    position: fixed !important;
    top: 14px !important;
    right: 18px !important;
    z-index: 999999 !important;
    background: rgba(14, 23, 39, 0.92) !important;
    border: 1px solid var(--fg-border-strong) !important;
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

/* Unified Main Layout Container */
.block-container,
[data-testid="stMainBlockContainer"] {
    max-width: 1120px !important;
    padding: 1.5rem 2rem 2rem !important;
    margin: 0 auto !important;
    background: transparent !important;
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

/* Top Brand Masthead */
.fg-topbar {
    position: relative;
    background: transparent;
    border: 0;
    padding: 4px 0 18px 0;
    margin-bottom: 6px;
}
.fg-topbar::after {
    content: "";
    position: absolute;
    left: 0;
    right: 0;
    bottom: 0;
    height: 1px;
    background: linear-gradient(90deg, rgba(56, 189, 248, 0.42), rgba(125, 165, 215, 0.16) 55%, transparent 100%);
}
.fg-topbar-row {
    display: flex;
    align-items: center;
    justify-content: flex-start;
    gap: 16px;
    flex-wrap: wrap;
}
.fg-brand-wrap {
    display: flex;
    align-items: center;
    gap: 15px;
    min-width: 0;
    flex: 1 1 auto;
}
.fg-brand-mark {
    width: 52px;
    height: 52px;
    border-radius: 13px;
    background: #0A1324;
    border: 1px solid rgba(56, 189, 248, 0.32);
    color: var(--fg-accent);
    display: inline-flex;
    align-items: center;
    justify-content: center;
    flex: 0 0 52px;
    overflow: hidden;
    box-shadow: 0 6px 20px rgba(2, 6, 23, 0.42), 0 0 24px rgba(56, 189, 248, 0.12);
}
.fg-brand-logo-img {
    width: 100%;
    height: 100%;
    object-fit: cover;
    display: block;
    border-radius: inherit;
}
.fg-brand-mark svg {
    width: 28px;
    height: 28px;
}
.fg-brand-text {
    min-width: 0;
    flex: 1;
}
.fg-brand-title {
    font-family: var(--fg-sans);
    font-size: 26px;
    font-weight: 800;
    color: #F8FAFC;
    letter-spacing: -0.035em;
    line-height: 1.08;
}
.fg-topbar-subtitle {
    margin-top: 4px;
    font-size: 13px;
    font-weight: 400;
    color: var(--fg-muted);
    line-height: 1.45;
}

/* Full-Width Underline Navigation (st.radio horizontal) */
div[data-testid="stRadio"] {
    margin: 0 0 18px 0 !important;
}
div[data-testid="stRadio"] > div[data-testid="stRadioGroup"],
div[data-testid="stRadio"] div[role="radiogroup"] {
    display: flex !important;
    flex-direction: row !important;
    flex-wrap: nowrap !important;
    align-items: center !important;
    width: 100% !important;
    gap: 28px !important;
    padding: 0 !important;
    background: transparent !important;
    border: 0 !important;
    border-bottom: 1px solid var(--fg-border) !important;
    border-radius: 0 !important;
    box-shadow: none !important;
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
    min-height: 44px !important;
    box-sizing: border-box !important;
    margin: 0 0 -1px 0 !important;
    padding: 10px 2px 11px 2px !important;
    display: inline-flex !important;
    align-items: center !important;
    justify-content: center !important;
    gap: 8px !important;
    border: 0 !important;
    border-bottom: 2px solid transparent !important;
    border-radius: 0 !important;
    background: transparent !important;
    color: var(--fg-muted) !important;
    box-shadow: none !important;
    cursor: pointer !important;
    transition: color 160ms ease, border-color 160ms ease !important;
}
div[data-testid="stRadio"] label[data-testid="stRadioOption"]:hover,
div[data-testid="stRadio"] label[data-baseweb="radio"]:hover {
    background: transparent !important;
    color: var(--fg-ink) !important;
}
div[data-testid="stRadio"] label[data-testid="stRadioOption"][aria-checked="true"],
div[data-testid="stRadio"] label[data-testid="stRadioOption"][data-selected="true"],
div[data-testid="stRadio"] label[data-testid="stRadioOption"]:has(input:checked),
div[data-testid="stRadio"] label[data-baseweb="radio"][aria-checked="true"],
div[data-testid="stRadio"] label[data-baseweb="radio"][data-selected="true"],
div[data-testid="stRadio"] label[data-baseweb="radio"]:has(input:checked) {
    background: transparent !important;
    border-bottom-color: var(--fg-accent) !important;
    color: #F8FAFC !important;
    box-shadow: none !important;
}
div[data-testid="stRadio"] label[data-testid="stRadioOption"] [data-testid="stMarkdownContainer"] p,
div[data-testid="stRadio"] label[data-baseweb="radio"] p {
    margin: 0 !important;
    font-family: var(--fg-sans) !important;
    font-size: 13.5px !important;
    font-weight: 600 !important;
    color: inherit !important;
    white-space: nowrap !important;
    line-height: 1.25 !important;
}
div[data-testid="stRadio"] label[data-testid="stRadioOption"][aria-checked="true"] p,
div[data-testid="stRadio"] label[data-testid="stRadioOption"][data-selected="true"] p,
div[data-testid="stRadio"] label[data-testid="stRadioOption"]:has(input:checked) p,
div[data-testid="stRadio"] label[data-baseweb="radio"][aria-checked="true"] p,
div[data-testid="stRadio"] label[data-baseweb="radio"][data-selected="true"] p,
div[data-testid="stRadio"] label[data-baseweb="radio"]:has(input:checked) p {
    color: #F8FAFC !important;
    font-weight: 700 !important;
}
div[data-testid="stRadio"] label[data-testid="stRadioOption"]::before,
div[data-testid="stRadio"] label[data-baseweb="radio"]::before {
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
    transition: background-color 160ms ease;
}
div[data-testid="stRadio"] label[data-testid="stRadioOption"]:nth-of-type(2)::before,
div[data-testid="stRadio"] label[data-baseweb="radio"]:nth-of-type(2)::before,
div[data-testid="stRadio"] [data-testid="stRadioGroup"] > :nth-child(2) label::before,
div[data-testid="stRadio"] div[role="radiogroup"] > :nth-child(2) label::before {
    -webkit-mask-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%23000' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M3 3v18h18'/%3E%3Crect x='7' y='10' width='3' height='7' rx='1'/%3E%3Crect x='12' y='6' width='3' height='11' rx='1'/%3E%3Crect x='17' y='13' width='3' height='4' rx='1'/%3E%3C/svg%3E");
    mask-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%23000' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M3 3v18h18'/%3E%3Crect x='7' y='10' width='3' height='7' rx='1'/%3E%3Crect x='12' y='6' width='3' height='11' rx='1'/%3E%3Crect x='17' y='13' width='3' height='4' rx='1'/%3E%3C/svg%3E");
}
div[data-testid="stRadio"] label[data-testid="stRadioOption"]:hover::before,
div[data-testid="stRadio"] label[data-baseweb="radio"]:hover::before {
    background-color: var(--fg-ink-2);
}
div[data-testid="stRadio"] label[data-testid="stRadioOption"][aria-checked="true"]::before,
div[data-testid="stRadio"] label[data-testid="stRadioOption"][data-selected="true"]::before,
div[data-testid="stRadio"] label[data-testid="stRadioOption"]:has(input:checked)::before,
div[data-testid="stRadio"] label[data-baseweb="radio"][aria-checked="true"]::before,
div[data-testid="stRadio"] label[data-baseweb="radio"][data-selected="true"]::before,
div[data-testid="stRadio"] label[data-baseweb="radio"]:has(input:checked)::before {
    background-color: var(--fg-accent) !important;
}

/* Full-Width Receipt Upload Dropzone */
.st-key-fg-analysis-hero {
    margin: 4px 0 0 0 !important;
    padding: 0 !important;
    background: transparent !important;
    border: 0 !important;
    box-shadow: none !important;
}
div[data-testid="stFileUploader"] {
    background: transparent !important;
    border: 0 !important;
    border-radius: 0 !important;
    padding: 0 !important;
    margin: 0 !important;
    box-shadow: none !important;
}
div[data-testid="stFileUploader"] label[data-testid="stWidgetLabel"] {
    display: inline-flex !important;
    align-items: center !important;
    gap: 6px !important;
    min-height: 0 !important;
    margin-bottom: 10px !important;
}
div[data-testid="stFileUploader"] label[data-testid="stWidgetLabel"] p {
    color: var(--fg-ink) !important;
    font-family: var(--fg-sans) !important;
    font-size: 15px !important;
    font-weight: 600 !important;
    letter-spacing: -0.01em !important;
}
div[data-testid="stFileUploader"] [data-testid="stTooltipIcon"] svg {
    color: var(--fg-subtle) !important;
    stroke: var(--fg-subtle) !important;
}
div[data-testid="stFileUploader"] section[data-testid="stFileUploaderDropzone"] {
    min-height: 146px !important;
    background:
        radial-gradient(ellipse 55% 95% at 50% 0%, rgba(56, 189, 248, 0.09), transparent 72%),
        rgba(13, 22, 38, 0.68) !important;
    border: 1.5px dashed rgba(96, 165, 250, 0.36) !important;
    border-radius: var(--fg-r-lg) !important;
    padding: 24px 28px !important;
    box-sizing: border-box !important;
    display: flex !important;
    flex-direction: column !important;
    align-items: center !important;
    justify-content: center !important;
    gap: 10px !important;
    text-align: center !important;
    box-shadow: inset 0 1px 0 rgba(187, 224, 248, 0.04) !important;
    transition: border-color 180ms ease, background 180ms ease, box-shadow 180ms ease !important;
}
div[data-testid="stFileUploader"] section[data-testid="stFileUploaderDropzone"]:hover {
    border-color: rgba(56, 189, 248, 0.68) !important;
    background:
        radial-gradient(ellipse 55% 95% at 50% 0%, rgba(56, 189, 248, 0.14), transparent 72%),
        rgba(17, 29, 49, 0.84) !important;
    box-shadow: 0 0 0 3px rgba(56, 189, 248, 0.08) !important;
}
div[data-testid="stFileUploader"] div[data-testid="stFileUploaderDropzoneInstructions"] span,
div[data-testid="stFileUploader"] div[data-testid="stFileUploaderDropzoneInstructions"] small {
    color: var(--fg-muted) !important;
    font-family: var(--fg-sans) !important;
}
div[data-testid="stFileUploader"] button[data-testid="stBaseButton-secondary"] {
    background: linear-gradient(135deg, #2563EB 0%, #0284C7 100%) !important;
    color: #FFFFFF !important;
    border: 1px solid rgba(125, 211, 252, 0.38) !important;
    border-radius: 9px !important;
    min-height: 40px !important;
    padding: 0 22px !important;
    font-family: var(--fg-sans) !important;
    font-size: 13.5px !important;
    font-weight: 700 !important;
    box-shadow: 0 6px 18px rgba(37, 99, 235, 0.28) !important;
    transition: background 180ms ease, transform 180ms ease, box-shadow 180ms ease !important;
}
div[data-testid="stFileUploader"] button[data-testid="stBaseButton-secondary"]:hover {
    background: linear-gradient(135deg, #3B82F6 0%, #0EA5E9 100%) !important;
    border-color: rgba(125, 211, 252, 0.62) !important;
    transform: translateY(-1px) !important;
    box-shadow: 0 8px 24px rgba(14, 165, 233, 0.36) !important;
}

/* Uploaded File Chip */
div[data-testid="stFileChip"] {
    background: var(--fg-surface-solid) !important;
    border: 1px solid var(--fg-border-strong) !important;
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
    color: var(--fg-muted) !important;
    font-family: var(--fg-mono) !important;
    font-size: 11px !important;
}
div[data-testid="stFileChip"] small button,
div[data-testid="stFileChipDeleteBtn"] button {
    background: transparent !important;
    border: none !important;
    color: var(--fg-muted) !important;
}
div[data-testid="stFileChip"] small button svg,
div[data-testid="stFileChipDeleteBtn"] button svg {
    fill: var(--fg-muted) !important;
}
div[data-testid="stFileChip"] small button:hover svg,
div[data-testid="stFileChipDeleteBtn"] button:hover svg {
    fill: var(--fg-forged) !important;
}

.fg-scope-note {
    text-align: left;
    font-size: 12px;
    color: var(--fg-subtle);
    margin: 8px 0 0 2px;
    line-height: 1.4;
}

/* Benchmark Samples Strip */
.st-key-fg-benchmark-samples {
    margin: 22px 0 18px 0 !important;
    padding: 0 !important;
    border: 0 !important;
    background: transparent !important;
    box-shadow: none !important;
}
.fg-sample-heading {
    display: flex;
    align-items: baseline;
    justify-content: space-between;
    gap: 12px;
    margin: 0 0 10px 0;
}
.fg-sample-heading > span:first-child {
    color: var(--fg-muted);
    font-family: var(--fg-mono);
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 0.12em;
    text-transform: uppercase;
}
.fg-sample-count {
    color: var(--fg-subtle);
    font-family: var(--fg-mono);
    font-size: 11px;
    white-space: nowrap;
}

/* Standard Buttons (Clear Sample / Clear Upload / Fallback) */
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
    padding: 10px 16px !important;
    box-shadow: var(--fg-shadow-xs) !important;
    transition: background 160ms ease, border-color 160ms ease, color 160ms ease, transform 160ms ease, box-shadow 160ms ease !important;
}
div[data-testid="stButton"] button:hover,
div[data-testid="stButton"] button[data-testid="stBaseButton-secondary"]:hover {
    background: var(--fg-surface-elevated) !important;
    border-color: var(--fg-accent-border) !important;
    color: #FFFFFF !important;
    transform: translateY(-1px) !important;
    box-shadow: var(--fg-shadow-sm) !important;
}
div[data-testid="stButton"] button:focus-visible,
div[data-testid="stButton"] button[data-testid="stBaseButton-secondary"]:focus-visible {
    outline: none !important;
    border-color: var(--fg-accent) !important;
    box-shadow: 0 0 0 3px rgba(56, 189, 248, 0.18) !important;
}
div[data-testid="stButton"] button:active,
div[data-testid="stButton"] button[data-testid="stBaseButton-secondary"]:active {
    transform: translateY(0) !important;
}

/* Sample Card Buttons — Contained Interactive Cards with Contained Dot & Arrow */
#root .stApp .st-key-fg-sample-authentic button,
#root .stApp .st-key-fg-sample-edited button,
#root .stApp .st-key-fg-sample-generated button {
    position: relative !important;
    display: flex !important;
    align-items: center !important;
    justify-content: flex-start !important;
    width: 100% !important;
    min-height: 48px !important;
    padding: 11px 38px 11px 34px !important;
    border-radius: 10px !important;
    background: rgba(14, 24, 41, 0.66) !important;
    border: 1px solid var(--fg-border) !important;
    color: var(--fg-ink-2) !important;
    text-align: left !important;
    box-shadow: var(--fg-shadow-xs) !important;
    transform: none !important;
    transition: background 160ms ease, border-color 160ms ease, color 160ms ease, transform 160ms ease, box-shadow 160ms ease !important;
}
#root .stApp .st-key-fg-sample-authentic button > div,
#root .stApp .st-key-fg-sample-edited button > div,
#root .stApp .st-key-fg-sample-generated button > div,
#root .stApp .st-key-fg-sample-authentic [data-testid="stMarkdownContainer"],
#root .stApp .st-key-fg-sample-edited [data-testid="stMarkdownContainer"],
#root .stApp .st-key-fg-sample-generated [data-testid="stMarkdownContainer"] {
    width: auto !important;
    text-align: left !important;
    margin: 0 !important;
}
#root .stApp .st-key-fg-sample-authentic button p,
#root .stApp .st-key-fg-sample-edited button p,
#root .stApp .st-key-fg-sample-generated button p {
    margin: 0 !important;
    font-size: 13.5px !important;
    font-weight: 600 !important;
    color: inherit !important;
    text-align: left !important;
    white-space: nowrap !important;
}
#root .stApp .st-key-fg-sample-authentic button::before,
#root .stApp .st-key-fg-sample-edited button::before,
#root .stApp .st-key-fg-sample-generated button::before {
    position: absolute !important;
    left: 14px !important;
    top: 50% !important;
    transform: translateY(-50%) !important;
    width: 8px !important;
    height: 8px !important;
    border-radius: 50% !important;
    content: "" !important;
    display: block !important;
}
#root .stApp .st-key-fg-sample-authentic button::before {
    background: var(--fg-authentic) !important;
    box-shadow: 0 0 8px rgba(52, 211, 153, 0.45) !important;
}
#root .stApp .st-key-fg-sample-edited button::before {
    background: var(--fg-forged) !important;
    box-shadow: 0 0 8px rgba(251, 113, 133, 0.45) !important;
}
#root .stApp .st-key-fg-sample-generated button::before {
    background: var(--fg-violet) !important;
    box-shadow: 0 0 8px rgba(167, 139, 250, 0.45) !important;
}
#root .stApp .st-key-fg-sample-authentic button::after,
#root .stApp .st-key-fg-sample-edited button::after,
#root .stApp .st-key-fg-sample-generated button::after {
    position: absolute !important;
    right: 14px !important;
    top: 50% !important;
    transform: translateY(-50%) !important;
    content: "\2197" !important;
    color: var(--fg-subtle) !important;
    font-size: 14px !important;
    line-height: 1 !important;
    transition: transform 160ms ease, color 160ms ease !important;
}
#root .stApp .st-key-fg-sample-authentic button:hover,
#root .stApp .st-key-fg-sample-edited button:hover,
#root .stApp .st-key-fg-sample-generated button:hover {
    background: rgba(21, 35, 58, 0.88) !important;
    border-color: rgba(56, 189, 248, 0.44) !important;
    color: #FFFFFF !important;
    transform: translateY(-1px) !important;
    box-shadow: var(--fg-shadow-sm) !important;
}
#root .stApp .st-key-fg-sample-authentic button:hover::after,
#root .stApp .st-key-fg-sample-edited button:hover::after,
#root .stApp .st-key-fg-sample-generated button:hover::after {
    color: var(--fg-accent) !important;
    transform: translate(2px, calc(-50% - 2px)) !important;
}

/* Active Sample / Upload Banner */
.fg-sample-banner {
    display: flex;
    align-items: center;
    min-height: 44px;
    box-sizing: border-box;
    padding: 10px 16px;
    background: var(--fg-surface);
    border: 1px solid var(--fg-border);
    border-left: 3px solid var(--fg-accent);
    border-radius: var(--fg-r-sm);
    margin: 0;
    font-size: 13px;
    color: var(--fg-ink);
    box-shadow: var(--fg-shadow-xs);
    word-break: break-word;
}
.fg-sample-banner-upload {
    border-left-color: var(--fg-info);
    background: var(--fg-surface);
    border-color: var(--fg-info-border);
}

/* Advisory Notice */
.fg-advisory {
    background: var(--fg-warning-bg);
    border: 1px solid var(--fg-warning-border);
    border-left: 3px solid var(--fg-warning);
    border-radius: var(--fg-r-sm);
    padding: 12px 16px;
    margin: 14px 0 18px 0;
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
    background: rgba(245, 158, 11, 0.16);
    border: 1px solid var(--fg-warning-border);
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
    color: #FDE68A;
    font-size: 12.5px;
    line-height: 1.5;
    font-weight: 500;
}

/* Inline Analysis Spinner */
div[data-testid="stSpinner"] {
    background: var(--fg-surface) !important;
    border: 1px solid var(--fg-border) !important;
    border-left: 3px solid var(--fg-accent) !important;
    border-radius: var(--fg-r-md) !important;
    padding: 14px 18px !important;
    margin: 14px 0 18px 0 !important;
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

/* Receipt Inspector Tabs */
div[data-testid="stTabs"] button[data-baseweb="tab"] {
    background: transparent !important;
    color: var(--fg-muted) !important;
    font-family: var(--fg-sans) !important;
    font-size: 13px !important;
    font-weight: 600 !important;
    min-height: 42px !important;
    padding: 8px 12px !important;
    border-radius: 6px 6px 0 0 !important;
    transition: color 160ms ease, background 160ms ease !important;
}
div[data-testid="stTabs"] button[data-baseweb="tab"]:hover {
    color: var(--fg-ink) !important;
    background: rgba(56, 189, 248, 0.05) !important;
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
    color: var(--fg-muted);
    margin-top: 2px;
    margin-bottom: 8px;
    text-align: center;
}
.fg-exhibit-meta {
    font-family: var(--fg-mono);
    font-size: 11px;
    color: var(--fg-muted);
    margin-top: 10px;
    line-height: 1.65;
    background: var(--fg-surface);
    padding: 11px 14px;
    border-radius: var(--fg-r-sm);
    border: 1px solid var(--fg-border);
    box-shadow: var(--fg-shadow-xs);
}

/* CNN Result Verdict Cards */
.fg-result-card {
    background: var(--fg-surface);
    border: 1px solid var(--fg-border);
    border-left-width: 4px;
    border-radius: var(--fg-r-md);
    padding: 18px 20px;
    margin-bottom: 14px;
    box-shadow: var(--fg-shadow-sm);
    transition: transform 160ms ease, box-shadow 160ms ease, border-color 160ms ease;
    animation: fg-enter 280ms cubic-bezier(0.2, 0.8, 0.2, 1) both;
}
.fg-result-card:hover {
    transform: translateY(-1px);
    box-shadow: var(--fg-shadow-md);
}
.fg-verdict-authentic {
    border-left-color: var(--fg-authentic);
    background: linear-gradient(135deg, rgba(14, 23, 39, 0.88) 0%, rgba(16, 185, 129, 0.08) 100%);
}
.fg-verdict-forged {
    border-left-color: var(--fg-forged);
    background: linear-gradient(135deg, rgba(14, 23, 39, 0.88) 0%, rgba(244, 63, 94, 0.08) 100%);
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
    margin-top: 6px;
    padding: 3px 9px;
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
    background: rgba(125, 165, 215, 0.14);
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
.fg-conf-fill-authentic { background: linear-gradient(90deg, #059669, #34D399); }
.fg-conf-fill-forged { background: linear-gradient(90deg, #E11D48, #FB7185); }

.fg-result-meta-row {
    display: flex;
    justify-content: space-between;
    align-items: center;
    flex-wrap: wrap;
    gap: 8px;
    padding-top: 9px;
    border-top: 1px solid var(--fg-border-subtle);
    font-family: var(--fg-mono);
    font-size: 11px;
    color: var(--fg-subtle);
}
.fg-meta-accent-lat { color: var(--fg-accent); font-weight: 600; }
.fg-meta-accent-mem { color: var(--fg-info); font-weight: 600; }

/* Section Headers & Panels */
.fg-section-gap {
    margin-top: 30px;
    margin-bottom: 14px;
}
.fg-section-title {
    color: var(--fg-ink);
    font-size: 17px;
    font-weight: 700;
    letter-spacing: -0.015em;
    display: flex;
    align-items: center;
    gap: 9px;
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
    font-family: var(--fg-mono);
    font-size: 11px;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.1em;
    color: var(--fg-muted);
}

/* Tri-Spectral Gallery Headers */
.fg-tri-header {
    background: var(--fg-surface);
    border: 1px solid var(--fg-border);
    border-top-width: 3px;
    border-radius: var(--fg-r-sm);
    padding: 11px 14px;
    margin-bottom: 8px;
    min-height: 54px;
    box-shadow: var(--fg-shadow-xs);
}
.fg-tri-orig { border-top-color: var(--fg-subtle); }
.fg-tri-ela { border-top-color: var(--fg-accent); }
.fg-tri-heat { border-top-color: var(--fg-violet); }
.fg-tri-title {
    font-size: 13px;
    font-weight: 700;
    color: var(--fg-ink);
}
.fg-tri-sub {
    font-size: 11px;
    color: var(--fg-muted);
    margin-top: 2px;
}

/* Generic Elevated Card Panels */
.fg-panel {
    margin-top: 24px;
    background: var(--fg-surface);
    border: 1px solid var(--fg-border);
    border-radius: var(--fg-r-lg);
    padding: 20px 22px;
    box-shadow: var(--fg-shadow-sm);
}
.fg-panel-header {
    display: flex;
    justify-content: space-between;
    align-items: flex-start;
    flex-wrap: wrap;
    gap: 12px;
    margin-bottom: 16px;
}
.fg-panel-title {
    font-size: 16px;
    font-weight: 700;
    color: var(--fg-ink);
    letter-spacing: -0.015em;
}
.fg-panel-subtitle {
    font-size: 12.5px;
    color: var(--fg-muted);
    margin-top: 3px;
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
    padding: 15px 16px;
}
.fg-how-step-title {
    font-weight: 700;
    font-size: 13px;
    margin-bottom: 6px;
}
.fg-how-ela { color: var(--fg-accent); }
.fg-how-heat { color: var(--fg-info); }
.fg-how-cnn { color: var(--fg-warning); }

/* Empty State Engine Readiness Telemetry Strip */
.fg-ready-card {
    display: grid;
    grid-template-columns: minmax(0, 1.35fr) minmax(0, 1.15fr);
    align-items: center;
    gap: 24px;
    width: 100%;
    margin: 6px 0 0 0;
    padding: 20px 24px;
    background: linear-gradient(135deg, rgba(14, 25, 43, 0.72) 0%, rgba(11, 19, 34, 0.62) 100%);
    border: 1px solid var(--fg-border);
    border-radius: var(--fg-r-lg);
    box-shadow: var(--fg-shadow-sm);
}
.fg-ready-copyblock {
    min-width: 0;
    text-align: left;
}
.fg-ready-title {
    font-size: 16px;
    font-weight: 700;
    color: var(--fg-ink);
    letter-spacing: -0.015em;
    margin-bottom: 4px;
}
.fg-ready-desc {
    font-size: 12.5px;
    color: var(--fg-muted);
    margin: 0;
    line-height: 1.5;
}
.fg-spec-row {
    display: grid;
    grid-template-columns: repeat(3, minmax(0, 1fr));
    align-items: center;
    gap: 0;
    width: 100%;
}
.fg-spec-chip {
    display: flex;
    flex-direction: column;
    justify-content: center;
    gap: 5px;
    padding: 4px 18px;
    background: transparent;
    border: 0;
    border-left: 1px solid rgba(125, 165, 215, 0.15);
    border-radius: 0;
    font-family: var(--fg-mono);
    color: var(--fg-ink-2);
}
.fg-spec-row b {
    font-family: var(--fg-mono);
    font-size: 18px;
    font-weight: 700;
    line-height: 1.05;
    font-variant-numeric: tabular-nums;
}
.fg-spec-row small {
    color: var(--fg-subtle);
    font-family: var(--fg-mono);
    font-size: 10px;
    font-weight: 600;
    letter-spacing: 0.09em;
    text-transform: uppercase;
}
.fg-spec-chip-blue b { color: #7DD3FC; }
.fg-spec-chip-teal b { color: #5EEAD4; }
.fg-spec-chip-navy b { color: #C4B5FD; }

/* Charts & Analytics (Model Comparison) */
.fg-chart-card {
    background: var(--fg-surface);
    border: 1px solid var(--fg-border);
    border-radius: var(--fg-r-lg);
    padding: 22px 24px;
    box-shadow: var(--fg-shadow-sm);
    animation: fg-enter 300ms cubic-bezier(0.2, 0.8, 0.2, 1) both;
}
.fg-chart-legend {
    display: flex;
    align-items: center;
    flex-wrap: wrap;
    gap: 16px;
    font-family: var(--fg-mono);
    font-size: 11px;
    color: var(--fg-muted);
}
.fg-signal-key {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    color: var(--fg-ink-2);
    white-space: nowrap;
}
.fg-signal-key > span {
    width: 9px;
    height: 9px;
    border-radius: 2px;
    display: inline-block;
}
.fg-signal-key-accuracy > span { background: #38BDF8; }
.fg-signal-key-fast > span { background: #2DD4BF; }
.fg-signal-key-mid > span { background: #A78BFA; }
.fg-signal-key-slow > span { background: #FB7185; }

.fg-chart-grid {
    display: grid;
    grid-template-columns: repeat(2, minmax(0, 1fr));
    gap: 20px;
    align-items: stretch;
}
.fg-chart-subpanel {
    background: var(--fg-surface-muted);
    border: 1px solid var(--fg-border);
    border-top: 3px solid var(--fg-accent);
    border-radius: var(--fg-r-md);
    padding: 18px 20px;
    display: flex;
    flex-direction: column;
}
.fg-chart-subpanel:nth-child(2) {
    border-top-color: #2DD4BF;
}
.fg-chart-title {
    color: var(--fg-ink);
    font-size: 14px;
    font-weight: 700;
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 10px;
    margin-bottom: 16px;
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
    color: #2DD4BF;
}
.fg-bar-row { margin-bottom: 14px; }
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
    display: inline-flex;
    align-items: center;
    gap: 8px;
}
.fg-bar-sd {
    font-size: 10.5px;
    font-weight: 500;
    color: var(--fg-subtle);
}
.fg-speed-score {
    color: var(--fg-ink);
    font-size: 10.5px;
    opacity: 0.82;
}
.fg-bar-track {
    height: 8px;
    background: rgba(125, 165, 215, 0.14);
    border-radius: var(--fg-r-pill);
    overflow: hidden;
}
.fg-bar-fill {
    display: block;
    height: 100%;
    border-radius: var(--fg-r-pill);
    transform-origin: left;
    animation: fg-bar-grow 550ms cubic-bezier(0.2, 0.8, 0.2, 1) both;
}
.fg-fill-acc { background: linear-gradient(90deg, #0284C7, #38BDF8); }
.fg-fill-acc-mid { background: linear-gradient(90deg, #0369A1, #0EA5E9); }
.fg-fill-acc-low { background: #64748B; }
.fg-fill-fast { background: linear-gradient(90deg, #0D9488, #2DD4BF); }
.fg-fill-mid { background: linear-gradient(90deg, #7C3AED, #A78BFA); }
.fg-fill-slow { background: linear-gradient(90deg, #E11D48, #FB7185); }

.fg-val-acc { color: #7DD3FC; }
.fg-val-fast { color: #5EEAD4; }
.fg-val-mid { color: #C4B5FD; }
.fg-val-slow { color: #FDA4AF; }

.fg-chart-insight {
    margin-top: auto;
    padding-top: 12px;
    border-top: 1px solid var(--fg-border-subtle);
    font-size: 12px;
    line-height: 1.5;
    color: var(--fg-muted);
}

/* Tables (Metrics, Dataset Composition, Benchmark Records) */
.fg-table-card {
    width: 100%;
    max-width: 100%;
    border-radius: var(--fg-r-lg);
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
    color: var(--fg-ink-2);
    background: var(--fg-surface-muted);
    padding: 4px 11px;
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
    background: rgba(20, 33, 54, 0.92) !important;
}
.fg-metrics-table th {
    padding: 12px 10px;
    color: var(--fg-ink-2) !important;
    font-family: var(--fg-sans);
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 0.03em;
    border: 0 !important;
    border-bottom: 1px solid var(--fg-border-strong) !important;
    white-space: normal;
    line-height: 1.25;
    vertical-align: middle;
    text-align: center;
}
.fg-metrics-table td {
    padding: 11px 10px;
    color: var(--fg-ink-2);
    background: transparent;
    border: 0 !important;
    border-bottom: 1px solid var(--fg-border-subtle) !important;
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
    border-top: 1px solid var(--fg-border-strong) !important;
}
.fg-metrics-table tbody tr.fg-model-start:first-child td {
    border-top: 0 !important;
}
.fg-metrics-table tbody tr:nth-child(even) td {
    background: rgba(11, 19, 33, 0.45);
}
.fg-metrics-table tbody tr:hover td {
    background: rgba(56, 189, 248, 0.08) !important;
}
.fg-metrics-table tbody tr:last-child td {
    border-bottom: none !important;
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
    background: transparent;
}
.fg-log-table thead tr {
    background: rgba(20, 33, 54, 0.92) !important;
}
.fg-log-table th {
    padding: 11px 14px;
    font-family: var(--fg-mono);
    font-size: 10.5px;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    color: var(--fg-ink-2) !important;
    white-space: nowrap;
    border: 0 !important;
    border-bottom: 1px solid var(--fg-border-strong) !important;
}
.fg-log-table td {
    padding: 10px 14px;
    border: 0 !important;
    border-bottom: 1px solid var(--fg-border-subtle) !important;
    font-family: var(--fg-mono);
    font-size: 12px;
    color: var(--fg-ink-2);
    background: transparent;
    white-space: nowrap;
}
.fg-log-table tbody tr:nth-child(even) td {
    background: rgba(11, 19, 33, 0.45);
}
.fg-log-table tbody tr:hover td {
    background: rgba(56, 189, 248, 0.08) !important;
}
.fg-log-table tbody tr:last-child td {
    border-bottom: none !important;
}
.fg-log-arch { font-family: var(--fg-sans) !important; font-weight: 700; color: var(--fg-ink) !important; }
.fg-verdict-text-authentic { color: var(--fg-authentic) !important; font-weight: 700; }
.fg-verdict-text-forged { color: var(--fg-forged) !important; font-weight: 700; }
.fg-log-lat { color: var(--fg-accent) !important; font-weight: 600; }
.fg-log-mem { color: var(--fg-info) !important; font-weight: 600; }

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
    background: rgba(20, 33, 54, 0.55) !important;
    border-top: 1px solid var(--fg-border-strong) !important;
    font-weight: 700;
    color: var(--fg-ink);
}
.fg-holdout-row td {
    background: transparent !important;
    color: var(--fg-muted);
}
.fg-total-row td {
    background: var(--fg-accent-soft) !important;
    border-top: 1px solid var(--fg-accent-border) !important;
    font-weight: 700;
    color: var(--fg-accent);
}

/* Metric Interpretation Guide Expander */
div[data-testid="stExpander"] {
    background-color: var(--fg-surface) !important;
    border: 1px solid var(--fg-border) !important;
    border-radius: var(--fg-r-lg) !important;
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
    padding: 13px 18px !important;
    color: var(--fg-ink) !important;
    font-family: var(--fg-sans) !important;
    font-size: 13px !important;
    font-weight: 700 !important;
    border-bottom: 1px solid var(--fg-border) !important;
    transition: background 160ms ease, color 160ms ease !important;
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
    background: rgba(56, 189, 248, 0.08) !important;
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
    border-top: 1px solid var(--fg-border-subtle);
    padding-top: 10px;
}

/* Selectbox Controls */
div[data-testid="stSelectbox"] {
    max-width: 100% !important;
}
div[data-testid="stSelectbox"] label p {
    color: var(--fg-ink-2) !important;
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
    box-shadow: 0 0 0 3px rgba(56, 189, 248, 0.14) !important;
}
div[data-testid="stSelectbox"] svg {
    fill: var(--fg-accent) !important;
}
ul[data-testid="stSelectboxOptionsList"],
div[data-baseweb="popover"] > div,
div[data-baseweb="menu"] {
    background: var(--fg-surface-solid) !important;
    border: 1px solid var(--fg-border-strong) !important;
    box-shadow: var(--fg-shadow-md) !important;
}
li[role="option"] {
    color: var(--fg-ink-2) !important;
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
    background: transparent;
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

/* Single-Rule Footer & Forensic Delimitation */
.fg-footer {
    margin-top: 22px;
    padding-top: 14px;
    border-top: 1px solid var(--fg-border-subtle);
    text-align: left;
}
.fg-scope-disclaimer {
    padding: 0;
    background: transparent;
    border: 0;
    border-radius: 0;
    font-size: 11.5px;
    color: var(--fg-subtle);
    line-height: 1.55;
    text-align: left;
}

/* Animations & Motion Safety */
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

/* Scrollbars */
::-webkit-scrollbar { width: 8px; height: 8px; }
::-webkit-scrollbar-track { background: transparent; }
::-webkit-scrollbar-thumb {
    background: var(--fg-border-strong);
    border-radius: 999px;
    border: 2px solid transparent;
    background-clip: content-box;
}
::-webkit-scrollbar-thumb:hover {
    background: var(--fg-subtle);
    border: 2px solid transparent;
    background-clip: content-box;
}

/* Responsive Breakpoints */
@media (max-width: 960px) {
    .block-container,
    [data-testid="stMainBlockContainer"] {
        max-width: 100% !important;
        padding: 1.25rem 1.25rem 1.75rem !important;
    }
    .fg-ready-card {
        grid-template-columns: 1fr;
        align-items: flex-start;
        gap: 16px;
        padding: 18px 20px;
    }
    .fg-spec-chip:first-child {
        border-left: 0;
        padding-left: 0;
    }
    .fg-chart-grid,
    .fg-how-grid,
    .fg-guide-metrics-grid {
        grid-template-columns: 1fr;
    }
}

@media (max-width: 768px) {
    .block-container,
    [data-testid="stMainBlockContainer"] {
        padding: 1rem 1rem 1.5rem !important;
    }
    .fg-topbar {
        padding: 2px 0 14px 0;
    }
    .fg-brand-mark {
        width: 44px;
        height: 44px;
        flex: 0 0 44px;
        border-radius: 11px;
    }
    .fg-brand-title {
        font-size: 22px;
    }
    .fg-topbar-subtitle {
        font-size: 12px;
    }
    div[data-testid="stRadio"] > div[data-testid="stRadioGroup"],
    div[data-testid="stRadio"] div[role="radiogroup"] {
        gap: 18px !important;
    }
    div[data-testid="stRadio"] label[data-testid="stRadioOption"] [data-testid="stMarkdownContainer"] p,
    div[data-testid="stRadio"] label[data-baseweb="radio"] p {
        font-size: 13px !important;
    }
    div[data-testid="stFileUploader"] section[data-testid="stFileUploaderDropzone"] {
        min-height: 126px !important;
        padding: 18px 16px !important;
    }
    .st-key-fg-benchmark-samples div[data-testid="stHorizontalBlock"] {
        flex-direction: column !important;
        gap: 8px !important;
    }
    .st-key-fg-benchmark-samples div[data-testid="stHorizontalBlock"] > div[data-testid="stColumn"] {
        width: 100% !important;
        max-width: 100% !important;
    }
    .fg-spec-row {
        grid-template-columns: repeat(3, minmax(0, 1fr));
    }
    .fg-spec-chip {
        padding: 4px 10px;
    }
    .fg-spec-chip:first-child {
        padding-left: 0;
    }
    .fg-spec-row b {
        font-size: 15px;
    }
    .fg-chart-card,
    .fg-panel {
        padding: 16px !important;
    }
    .fg-cm-row-label {
        width: 28%;
        font-size: 10px;
    }
}
</style>
"""
