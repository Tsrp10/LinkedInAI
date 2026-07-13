import streamlit as st

def inject_css():
    st.markdown("""<style>
    /* Layout */
    #MainMenu, footer, header {visibility:hidden;} 
    .block-container {padding: 2.2rem 4rem 3rem; max-width: 1450px;}
    html, body, [class*="css"] {font-family: Inter, ui-sans-serif, system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif; color:#172033;}
    /* Clear white content canvas with high-contrast text. */
    .stApp {background:#fafbff; color:#172033}
    /* Sidebar remains dark */
    [data-testid="stSidebar"] {background:linear-gradient(180deg,#071028 0%,#0b2140 100%); border:none;}
    [data-testid="stSidebar"] * {color:#f5f6ff !important;} 
    [data-testid="stSidebarNav"] {padding-top:1rem;}
    [data-testid="stSidebarNav"] a {border-radius:12px; margin:4px 10px; padding:9px 12px;} [data-testid="stSidebarNav"] a:hover {background:rgba(255,255,255,.04);} 
    .sidebar-brand {font-size:1.55rem;font-weight:800;padding:1.1rem 1.2rem .4rem;letter-spacing:-.04em}.sidebar-caption{font-size:.78rem;opacity:.78;padding:0 1.2rem 1.5rem;color:#c8d7f5}
    /* Light premium hero with guaranteed high contrast. */
    .hero {background:radial-gradient(circle at 88% 14%,#d9ceff 0,transparent 32%),linear-gradient(120deg,#eef5ff 0%,#f6f1ff 58%,#e9e5ff 100%);border:1px solid #ded8ff;border-radius:26px;padding:3.5rem 4rem;color:#172033;box-shadow:0 20px 45px rgba(45,38,113,.12);margin-bottom:3rem;}
    .hero h1 {font-size:3.4rem;line-height:1;margin:.45rem 0;font-weight:850;letter-spacing:-.065em;color:#172033}.hero h2{font-size:1.35rem;font-weight:600;color:#30206d;margin:0}.hero p{max-width:660px;color:#354159;font-size:1.04rem;line-height:1.7;margin:1.1rem 0 0}.eyebrow,.section-heading span{font-size:.72rem;letter-spacing:.13em;font-weight:800;color:#5942b6}.hero .eyebrow{color:#5942b6;}
    /* Cards and content */
    .section-heading{margin:0 0 1.2rem}
    .section-heading h2{font-size:1.75rem;letter-spacing:-.04em;margin:.3rem 0 0;color:#172033}
    .tool-card,.result-card{background:#fff;border:1px solid #e4e7f0;border-radius:18px;padding:1.45rem;box-shadow:0 7px 24px rgba(20,31,60,.08);height:100%;transition:transform .2s ease,box-shadow .2s ease}
    .tool-card:hover{transform:translateY(-5px);box-shadow:0 16px 36px rgba(20,31,60,.14)}
    .tool-icon{font-size:2rem}
    .tool-card h3{margin:.8rem 0 .35rem;font-size:1.12rem;color:#172033}
    .tool-card p{color:#46516a;line-height:1.55;min-height:72px;font-size:.91rem}
    .tool-card .tool-icon{color:#7fb7ff}
    .stButton>button {width:100%;border:0;border-radius:11px;padding:.62rem 1rem;font-weight:700;background:linear-gradient(100deg,#315eea,#7448d6);color:white;box-shadow:0 8px 16px rgba(49,78,234,.12);transition:all .2s}
    .stButton>button:hover{transform:translateY(-2px);box-shadow:0 11px 20px rgba(49,78,234,.18);color:white}
    .stTextInput input,.stTextArea textarea,.stSelectbox div[data-baseweb="select"]>div,.stMultiSelect div[data-baseweb="select"]>div{border-radius:10px;border-color:#d7dce8;background:#fff;color:#172033!important}
    .stTextInput input::placeholder,.stTextArea textarea::placeholder{color:#68738d!important;opacity:1}
    .stTextArea textarea{min-height:110px}
    .stFileUploader{border:2px dashed #b9b8e9;border-radius:16px;padding:1rem;background:#f9f8ff;color:#172033}
    .stFileUploader:hover{background:#f3f1ff}
    .stProgress>div>div>div{background:linear-gradient(90deg,#315eea,#7650dc)}
    .page-title{font-size:2.25rem;font-weight:850;letter-spacing:-.06em;margin:0;color:#172033}.page-subtitle{color:#46516a;margin:.45rem 0 2rem}
    .result-card{margin-bottom:1rem;height:auto}
    .result-card h3{font-size:1rem;margin:0 0 .7rem;color:#30206d}
    .result-card p,.result-card li{line-height:1.6;color:#303b52}
    .tag{display:inline-block;background:#eeebff;color:#3d2b95;border-radius:999px;padding:.28rem .65rem;margin:.18rem;font-size:.82rem;font-weight:650}
    .chat-user,.chat-ai{padding:1rem 1.2rem;border-radius:16px;margin:.75rem 0;line-height:1.6;max-width:86%}
    .chat-user{margin-left:auto;background:#2a1f54;color:#fff;border-bottom-right-radius:4px}
    .chat-ai{background:#fff;color:#172033;border:1px solid #e3e6ef;box-shadow:0 4px 14px rgba(20,31,60,.07);border-bottom-left-radius:4px}
    .timeline{border-left:3px solid #6b5bd1;margin-left:.7rem;padding-left:1.8rem}
    .timeline-item{position:relative;margin-bottom:1.1rem}
    .timeline-item:before{content:"";position:absolute;width:13px;height:13px;background:#6b5bd1;border:3px solid #eeecfb;border-radius:50%;left:-2.35rem;top:.2rem}
    .trust-row{display:flex;gap:2rem;margin-top:3rem;padding:1.3rem 1.6rem;border-radius:16px;background:#eeeff9;color:#46516a;font-size:.86rem}
    .trust-row b{color:#172033}
    h1, h2, h3, h4, h5, h6, p, li, label, [data-testid="stWidgetLabel"] p, [data-testid="stWidgetLabel"] span, .stSelectbox label, .stTextInput label, .stTextArea label, .stMultiSelect label, .stSlider label, .stNumberInput label, .stFileUploader label, .stMarkdown p, .stMarkdown li, .stCaption {color:#253049!important;} .hero h1,.hero h2,.hero p,.hero .eyebrow {color:inherit!important;} .hero h1{color:#172033!important}.hero h2{color:#30206d!important}.hero p{color:#354159!important}.hero .eyebrow{color:#5942b6!important;} [data-baseweb="select"] span, [data-baseweb="select"] div, [data-baseweb="input"] input, [data-baseweb="textarea"] textarea {color:#172033!important;} [data-baseweb="select"] svg {fill:#27334e!important;}
    /* Streamlit form controls: make both labels and typed/selected values readable. */
    [data-testid="stAppViewContainer"], [data-testid="stMain"], [data-testid="stMainBlockContainer"] {background:#fafbff!important;}
    [data-baseweb="input"], [data-baseweb="textarea"], [data-baseweb="select"] > div, [data-testid="stNumberInput"] input {background:#fff!important;color:#172033!important;border-color:#cfd6e6!important;}
    [data-baseweb="input"] input, [data-baseweb="textarea"] textarea, [data-testid="stNumberInput"] input, [data-baseweb="select"] span {background:#fff!important;color:#172033!important;-webkit-text-fill-color:#172033!important;}
    [data-baseweb="input"] input::placeholder, [data-baseweb="textarea"] textarea::placeholder {color:#64718a!important;-webkit-text-fill-color:#64718a!important;opacity:1!important;}
    [data-testid="stWidgetLabel"] *, [data-testid="stFileUploaderDropzone"] *, [data-testid="stFileUploaderDropzoneInstructions"] * {color:#253049!important;}
    @media(max-width:800px){.block-container{padding:1.2rem}.hero{padding:2.2rem 1.6rem}.hero h1{font-size:2.55rem}.trust-row{display:block}.trust-row div{margin:.8rem 0}}
    </style>""", unsafe_allow_html=True)

def render_sidebar():
    st.sidebar.markdown('<div class="sidebar-brand">🚀 LinkedInAI</div><div class="sidebar-caption">YOUR AI CAREER ASSISTANT</div>', unsafe_allow_html=True)
    st.sidebar.caption("Build your professional edge, one step at a time.")

def page_header(icon, title, subtitle):
    st.markdown(f'<div class="eyebrow">LINKEDINAI TOOLS</div><h1 class="page-title">{icon} {title}</h1><p class="page-subtitle">{subtitle}</p>', unsafe_allow_html=True)

def feature_card(icon, title, description, page, label):
    st.markdown(f'<div class="tool-card"><div class="tool-icon">{icon}</div><h3>{title}</h3><p>{description}</p></div>', unsafe_allow_html=True)
    # Provide a simple link to the page instead of using a non-existent Streamlit API
    # Clicking the link will navigate to the app page when pages are configured.
    st.markdown(f"[{label}]({page})")

def copy_button(text, key):
    st.code(text, language=None)
    st.download_button("Copy section", text, file_name=f"linkedinai_{key}.txt", mime="text/plain", key=f"copy_{key}", use_container_width=True)
