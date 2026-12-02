"""AIRWISE — navigasi compact dengan visual dark navy konsisten."""

from pathlib import Path
import streamlit as st
from views.common import apply_styles

st.set_page_config(
    page_title="AIRWISE | Singapore Air Quality Intelligence",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Satu gaya visual dark navy mengikuti desain yang disetujui.
apply_styles()

root = Path(__file__).resolve().parent
pages = [
    st.Page(str(root / "views" / "overview.py"), title="Air Quality Overview", default=True),
    st.Page(str(root / "views" / "predictive.py"), title="Predictive Intelligence"),
    st.Page(str(root / "views" / "prescriptive.py"), title="Monitoring Optimization"),
]

# Navigasi bawaan disembunyikan agar seluruh panel sidebar dapat disusun
# rapat dan filter berada lebih dekat ke bagian atas tanpa ruang kosong.
page = st.navigation(pages, position="hidden")

st.sidebar.markdown(
    '<div class="aw-brand"><div class="aw-mark">A</div><div>'
    '<strong>AIRWISE</strong><span>SINGAPORE AIR INTELLIGENCE</span>'
    '</div></div>',
    unsafe_allow_html=True,
)
st.sidebar.caption("Singapore | PM2.5 historical analysis, 2023–2024")
st.sidebar.markdown('<div class="aw-sidebar-heading">ANALYTICS</div>', unsafe_allow_html=True)

for entry in pages:
    st.sidebar.page_link(entry, label=entry.title, use_container_width=True)

# Pemisah nyata antara bagian ANALYTICS / navigasi dan filter halaman.
# Ditempatkan sebelum page.run() karena widget filter dibuat oleh masing-masing halaman.
st.sidebar.markdown('<div class="aw-filter-spacer"></div>', unsafe_allow_html=True)

# Seluruh isi halaman dan analisis tetap menggunakan modul asli, tanpa revisi.
page.run()
