"""Komponen visual dan pembacaan data AIRWISE untuk tema navy tetap."""

from pathlib import Path
import base64
import html
import pandas as pd
import streamlit as st

BASE_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = BASE_DIR / "data"
COLORS = {
    "central": "#4770D5", "east": "#178DA3", "north": "#8C66D4",
    "south": "#E28A42", "west": "#179C80",
}
MODEL_COLORS = {
    "Weighted Ensemble": "#109E91", "Random Forest": "#6287DE",
    "Persistence": "#E59A52", "Equal Rotation": "#9BA8BB",
    "Persistence-Based": "#E59A52", "Random Forest-Based": "#6287DE",
    "Weighted Ensemble-Based": "#109E91",
}

@st.cache_data(show_spinner=False)
def load_csv(filename: str) -> pd.DataFrame:
    # Data bersumber dari hasil ekspor Colab, bukan angka contoh.
    path = DATA_DIR / filename
    if not path.is_file():
        st.error(f"Dataset tidak ditemukan: data/{filename}")
        st.info("Pastikan 9 CSV tetap berada di folder data/ aplikasi.")
        st.stop()
    return pd.read_csv(path)


def _map_uri() -> str:
    svg = (BASE_DIR / "assets" / "singapore_stylized.svg").read_bytes()
    return "data:image/svg+xml;base64," + base64.b64encode(svg).decode("ascii")


def is_dark() -> bool:
    # Visual dashboard dikunci ke tema gelap yang telah disetujui pengguna.
    # Sumber data dan angka analisis tidak dipengaruhi oleh pengaturan ini.
    return True


def palette() -> dict:
    if is_dark():
        return {
            "text": "#F0F8FC", "muted": "#B9CEDD", "subtle": "#A2BBCE",
            "surface": "rgba(24,45,62,.96)", "card": "rgba(31,53,73,.94)",
            "border": "rgba(167,203,216,.22)", "accent": "#81DCD5",
            "ink": "#EAF5FC", "hover": "#233C52", "background": "#0F2030",
            "shadow": "rgba(0,0,0,.18)",
        }
    return {
        "text": "#17324B", "muted": "#536B82", "subtle": "#637D94",
        "surface": "rgba(255,255,255,.94)", "card": "rgba(255,255,255,.96)",
        "border": "rgba(151,177,197,.36)", "accent": "#008F90",
        "ink": "#173047", "hover": "#EBF7F8", "background": "#F5FAFC",
        "shadow": "rgba(39,73,107,.09)",
    }


def apply_styles() -> None:
    """Tema navy tetap, filter biru AIRWISE, dan sidebar lebih ringkas."""
    p = palette()
    uri = _map_uri()
    css = r"""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@400;600;700;800&display=swap');
    :root {
       --aw-text:TEXT; --aw-muted:MUTED; --aw-subtle:SUBTLE; --aw-surface:SURFACE;
       --aw-card:CARD; --aw-border:BORDER; --aw-accent:ACCENT; --aw-hover:HOVER;
       --aw-shadow:SHADOW;
    }
    html, body, [data-testid="stApp"] {font-family:'DM Sans',sans-serif;}
    [data-testid="stAppViewContainer"] {
       background: radial-gradient(ellipse 52% 55% at 93% 9%, color-mix(in srgb,var(--aw-accent) 11%,transparent), transparent 70%),
       radial-gradient(ellipse 50% 54% at 3% 58%, color-mix(in srgb,#8098d9 12%,transparent), transparent 75%),
       linear-gradient(125deg,BACKGROUND,BACKGROUND);
       color:var(--aw-text);
    }
    /* Peta Singapura sebagai aksen latar yang sangat ringan, tidak menembus kartu grafik. */
    [data-testid="stAppViewContainer"]::before {
       content:'';position:fixed;pointer-events:none;right:-8%;top:20%;width:55%;height:66%;
       background:url('MAP_HERE') center/contain no-repeat;opacity:MAP_OPACITY;z-index:0;
    }
    [data-testid="stMain"]{position:relative;z-index:auto}
    [data-testid="stMainBlockContainer"]{padding-top:1.35rem;padding-bottom:3.5rem;max-width:1450px;}
    [data-testid="stSidebar"]{background:var(--aw-surface);border-right:1px solid var(--aw-border);}
    [data-testid="stSidebar"] *{color:var(--aw-text);}
    [data-testid="stSidebar"] label{font-weight:650;}
    /* Tidak ada menu penggantian Light/Dark; tampilan mengikuti tema navy tetap. */
    /* Hanya menu tiga-titik yang disembunyikan.
       stToolbar WAJIB tetap ada: tombol untuk membuka sidebar setelah ditutup
       berada di dalam stToolbar pada Streamlit modern. */
    #MainMenu,[data-testid="stMainMenu"]{display:none!important;}
    /* Sidebar ringkas: brand dan navigasi di atas, langsung diikuti filter halaman. */
    [data-testid="stSidebar"] [data-testid="stSidebarUserContent"]{padding-top:0.6rem!important;}
    [data-testid="stSidebar"] [data-testid="stVerticalBlock"]{gap:.62rem!important;}
    .aw-brand{margin-bottom:0!important;}
    .aw-sidebar-heading{font-size:.67rem;font-weight:800;letter-spacing:.14em;
       color:#91A9C0;line-height:1.5;padding:10px 4px 16px;margin:1px 0 11px;}
    [data-testid="stPageLink"] a{border-radius:10px!important;padding:.42rem .60rem!important;
       font-weight:650;color:#E4F0F9!important;}
    [data-testid="stPageLink"] a:hover{background:#233F57!important;}
    [data-testid="stPageLink"] a[aria-current="page"]{background:#244966!important;
       border:1px solid rgba(116,165,231,.33)!important;}
    /* Chip filter tepat senada dengan gradasi logo AIRWISE. */
    [data-testid="stSidebar"] [data-baseweb="tag"]{
       background:linear-gradient(130deg,#78d6d0,#74a5e7)!important;
       background-color:#78d6d0!important;
       border-radius:7px!important;border:1px solid rgba(120,214,208,.8)!important;
       color:#11374D!important;
    }
    [data-testid="stSidebar"] [data-baseweb="tag"] *{
       color:#11374D!important;fill:#11374D!important;
    }
    [data-testid="stSidebar"] [data-baseweb="tag"] svg{stroke:#11374D!important;}
    [data-testid="stSidebar"] [data-baseweb="tag"] button:hover{
       background:rgba(15,40,69,.10)!important;
    }
    [data-testid="stSidebar"] [data-baseweb="select"]:focus-within{
       outline:1px solid #74A5E7!important;outline-offset:1px;
    }
    [data-testid="stMain"] h1,[data-testid="stMain"] h2,[data-testid="stMain"] h3 {font-family:Manrope,sans-serif!important;color:var(--aw-text);letter-spacing:-.028em;}
    [data-testid="stMain"] p,[data-testid="stMain"] label,[data-testid="stMain"] small{color:var(--aw-text);}
    [data-testid="stCaptionContainer"] p{color:var(--aw-muted)!important;}
    /* ==========================================================
       NAVIGASI SIDEBAR — PERTAHANKAN TOGGLE NATIF STREAMLIT
       ========================================================== */
    /* Header dibuat transparan, tetapi TIDAK disembunyikan,
       dipindah, dinolkan tingginya, atau ditutup pointer-events.
       Tombol buka sidebar milik Streamlit hidup dalam area ini. */
    header[data-testid="stHeader"] {
       background:transparent!important;
       border:none!important;
       box-shadow:none!important;
    }
    /* Expand sidebar ikut toolbar, bukan sidebar itu sendiri. 
       Biarkan kontrol native menangani posisi/visibility, kita hanya memberi
       warna tombol agar terlihat di tema navy. */
    [data-testid="stExpandSidebarButton"] button,
    [data-testid="stSidebarCollapsedControl"] button {
       color:#EEF7FB!important;
       background:#19364B!important;
       border:1px solid rgba(120,214,208,.55)!important;
       border-radius:10px!important;
    }
    [data-testid="stToolbar"] {pointer-events:auto!important;}
    /* Spasi yang konsisten memisahkan navigasi dari filter. */
    .aw-filter-spacer {
       height:24px;
       margin:11px 0 8px;
       border-top:1px solid rgba(167,203,216,.22);
    }
    [data-testid="stSidebar"] [data-testid="stVerticalBlock"] {
       gap:.78rem!important;
    }
    [data-testid="stSidebar"] [data-testid="stWidgetLabel"] {
       margin-bottom:.35rem!important;
    }

    /* Kartu native mengisolasi peta latar dari isi grafik. */
    [data-testid="stVerticalBlockBorderWrapper"] > div,
    [data-testid="stVerticalBlockBorderWrapper"] [data-testid="stVerticalBlock"] > div[data-testid="element-container"] {
      color:var(--aw-text);
    }
    [data-testid="stVerticalBlockBorderWrapper"] > div {
       background:var(--aw-surface);border:1px solid var(--aw-border);
       box-shadow:0 10px 30px var(--aw-shadow);border-radius:20px;
    }
    [data-testid="stPlotlyChart"]{border-radius:12px;overflow:hidden;}
    /* Kartu KPI khusus: nilai panjang membungkus ke baris berikutnya, tidak dielipsis. */
    .aw-kpi{
       min-height:160px;height:100%;display:flex;flex-direction:column;justify-content:space-between;
       gap:12px;padding:20px 21px;border-radius:21px;background:var(--aw-card);
       border:1px solid var(--aw-border);box-shadow:0 10px 28px var(--aw-shadow);
       backdrop-filter:blur(14px);-webkit-backdrop-filter:blur(14px);
       overflow:visible;white-space:normal;min-width:0;
    }
    .aw-kpi .label{font-size:.84rem;font-weight:700;color:var(--aw-muted);line-height:1.4;}
    .aw-kpi .value{font-family:Manrope,sans-serif;color:var(--aw-text);font-weight:800;
       font-size:clamp(1.25rem,2vw,1.9rem);line-height:1.22;overflow-wrap:anywhere;white-space:normal;}
    .aw-kpi.long .value{font-size:clamp(1.17rem,1.7vw,1.6rem);}
    .aw-kpi .detail{font-size:.76rem;line-height:1.45;color:var(--aw-muted);}
    .aw-brand{display:flex;gap:12px;align-items:center;padding:14px 4px 11px;}
    .aw-mark{width:43px;height:43px;border-radius:13px;display:grid;place-items:center;
       background:linear-gradient(130deg,#78d6d0,#74a5e7);font-family:Manrope,sans-serif;
       font-size:22px;font-weight:900;color:#11374D;}
    .aw-brand strong{display:block;font-family:Manrope,sans-serif;font-size:1.3rem;color:var(--aw-text);letter-spacing:-.04em;}
    .aw-brand span{display:block;font-size:.64rem;font-weight:700;letter-spacing:.08em;color:var(--aw-muted);}
    .aw-hero{position:relative;overflow:hidden;min-height:210px;padding:32px 37px 29px;margin-bottom:25px;
       border-radius:27px;background:var(--aw-surface);border:1px solid var(--aw-border);
       box-shadow:0 17px 40px var(--aw-shadow);backdrop-filter:blur(18px);}
    .aw-hero::before{content:'';position:absolute;top:-8%;right:-6%;width:51%;height:118%;
       background:url('MAP_HERE') center/contain no-repeat;opacity:HERO_MAP_OPACITY;pointer-events:none;}
    .aw-eyebrow{position:relative;z-index:2;letter-spacing:.14em;font-size:.73rem;font-weight:800;color:var(--aw-accent);}
    .aw-hero h1{position:relative;z-index:2;margin:17px 0 11px;font-size:clamp(1.75rem,3vw,2.55rem);
       line-height:1.17;max-width:63%;overflow-wrap:break-word;color:var(--aw-text);}
    .aw-hero p{position:relative;z-index:2;max-width:62%;color:var(--aw-muted)!important;font-size:1rem;line-height:1.6;}
    .aw-kicker{font-size:.7rem;letter-spacing:.15em;text-transform:uppercase;color:var(--aw-subtle);font-weight:800;margin:9px 0 5px;}
    .aw-title{font-family:Manrope,sans-serif;color:var(--aw-text);font-size:1.2rem;font-weight:800;margin:5px 0 12px;}
    .aw-insight{background:var(--aw-surface);border:1px solid var(--aw-border);border-left:4px solid var(--aw-accent);
       border-radius:16px;color:var(--aw-text);padding:17px 19px;margin:16px 0;line-height:1.68;font-size:.9rem;}
    .aw-insight strong{color:var(--aw-text);}
    .aw-insight .aw-insight-label{font-size:.72rem;letter-spacing:.11em;text-transform:uppercase;font-weight:800;color:var(--aw-accent);margin-bottom:7px;}
    .aw-note{color:var(--aw-muted);font-size:.8rem;line-height:1.6;margin:15px 0;}
    .aw-mini{padding:15px 17px;background:var(--aw-surface);border:1px solid var(--aw-border);border-radius:15px;
       color:var(--aw-text);font-size:.87rem;line-height:1.6;}
    .aw-mini b{color:var(--aw-text);}
    @media(max-width:900px){.aw-hero{padding:24px;min-height:190px}.aw-hero h1,.aw-hero p{max-width:100%}
       .aw-hero::before{opacity:.07;width:80%;}.aw-kpi{min-height:140px;padding:17px;}}
    </style>
    """
    replacements = {
        "TEXT":p["text"], "MUTED":p["muted"], "SUBTLE":p["subtle"],
        "SURFACE":p["surface"], "CARD":p["card"], "BORDER":p["border"],
        "ACCENT":p["accent"], "HOVER":p["hover"], "SHADOW":p["shadow"],
        "BACKGROUND":p["background"], "MAP_HERE":uri,
        "MAP_OPACITY":"0.035" if is_dark() else "0.05",
        "HERO_MAP_OPACITY":"0.14" if is_dark() else "0.27",
    }
    for key, value in replacements.items():
        # Token dengan panjang unik hanya berada dalam template CSS.
        css = css.replace(key, value)
    st.markdown(css, unsafe_allow_html=True)


def hero(eyebrow: str, title: str, subtitle: str) -> None:
    st.markdown(
        f'<section class="aw-hero"><div class="aw-eyebrow">{html.escape(eyebrow)}</div>'
        f'<h1>{html.escape(title)}</h1><p>{html.escape(subtitle)}</p></section>',
        unsafe_allow_html=True,
    )


def section(title: str, label: str = "") -> None:
    if label:
        st.markdown(f'<div class="aw-kicker">{html.escape(label)}</div>',unsafe_allow_html=True)
    st.markdown(f'<div class="aw-title">{html.escape(title)}</div>',unsafe_allow_html=True)


def metric_card(label: str, value: str, detail: str = "", long: bool = False) -> None:
    # HTML khusus dipakai agar nilai panjang seperti nama model tidak terpotong.
    kind = "aw-kpi long" if long or len(str(value)) >= 16 else "aw-kpi"
    st.markdown(
        f'<div class="{kind}"><div class="label">{html.escape(str(label))}</div>'
        f'<div class="value">{html.escape(str(value))}</div>'
        f'<div class="detail">{html.escape(str(detail))}</div></div>',
        unsafe_allow_html=True,
    )


def insight(title: str, text: str) -> None:
    st.markdown(
        f'<div class="aw-insight"><div class="aw-insight-label">{html.escape(title)}</div>'
        f'{html.escape(text)}</div>',unsafe_allow_html=True,
    )


def short_note(text: str) -> None:
    st.markdown(f'<div class="aw-mini">{html.escape(text)}</div>',unsafe_allow_html=True)


def chart_style(fig, height=340, legend=True, horizontal=False):
    p = palette()
    fig.update_layout(
        height=height,
        margin=dict(l=190 if horizontal else 12,r=24,t=34,b=46),
        paper_bgcolor='rgba(0,0,0,0)',plot_bgcolor='rgba(0,0,0,0)',
        font=dict(family='DM Sans',size=12.5,color=p["text"]),
        legend_title_text='',showlegend=legend,
        hoverlabel=dict(bgcolor=p["card"],font_color=p["text"]),
        legend=dict(font=dict(color=p["text"])),
    )
    grid = 'rgba(156,177,194,.23)' if is_dark() else 'rgba(104,137,162,.18)'
    fig.update_xaxes(showline=False,gridcolor=grid,zeroline=False,tickfont=dict(color=p["text"]))
    fig.update_yaxes(showline=False,gridcolor=grid,zeroline=False,tickfont=dict(color=p["text"]))
    return fig


def chart(fig, height=340, legend=True, horizontal=False):
    st.plotly_chart(
        chart_style(fig,height,legend,horizontal),
        use_container_width=True,
        config={'displayModeBar':False,'responsive':True},
    )


def footer(text: str):
    st.markdown(f'<div class="aw-note">{html.escape(text)}</div>',unsafe_allow_html=True)
