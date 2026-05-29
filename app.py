import streamlit as st
from pathlib import Path
import os
import time

# ── Page config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="FileForge",
    page_icon="🗂️",
    layout="centered",
)

# ── Custom CSS ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;600;700;800&family=DM+Mono:wght@400;500&display=swap');

/* ── Reset & base ── */
*, *::before, *::after { box-sizing: border-box; }

html, body, [data-testid="stAppViewContainer"],
[data-testid="stMain"], .main { background: #0a0a0f !important; }

[data-testid="stSidebar"] { display: none; }

/* ── Typography ── */
html { font-family: 'Syne', sans-serif; }
h1, h2, h3, label, button, p { font-family: 'Syne', sans-serif !important; }
code, pre, textarea, input { font-family: 'DM Mono', monospace !important; }

/* ── Hero header ── */
.hero {
    text-align: center;
    padding: 3rem 0 2rem;
}
.hero-badge {
    display: inline-block;
    background: linear-gradient(135deg, #7c3aed22, #2563eb22);
    border: 1px solid #7c3aed55;
    color: #a78bfa;
    font-size: 0.7rem;
    font-weight: 600;
    letter-spacing: 0.18em;
    text-transform: uppercase;
    padding: 0.35rem 1rem;
    border-radius: 999px;
    margin-bottom: 1.2rem;
}
.hero-title {
    font-size: clamp(2.4rem, 6vw, 4rem);
    font-weight: 800;
    line-height: 1.05;
    letter-spacing: -0.03em;
    background: linear-gradient(135deg, #e2e8f0 30%, #7c3aed);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    margin: 0 0 0.6rem;
}
.hero-sub {
    color: #64748b;
    font-size: 0.95rem;
    font-weight: 400;
    letter-spacing: 0.01em;
}

/* ── Divider ── */
.divider {
    height: 1px;
    background: linear-gradient(90deg, transparent, #7c3aed44, transparent);
    margin: 0.5rem 0 2rem;
}

/* ── Op cards (tab-like buttons) ── */
.op-grid {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 0.75rem;
    margin-bottom: 2rem;
}
.op-card {
    background: #12121a;
    border: 1px solid #1e1e2e;
    border-radius: 14px;
    padding: 1rem 0.5rem;
    text-align: center;
    cursor: pointer;
    transition: all 0.22s ease;
    color: #64748b;
    font-weight: 600;
    font-size: 0.78rem;
    letter-spacing: 0.04em;
    text-transform: uppercase;
}
.op-card:hover {
    border-color: #7c3aed88;
    color: #a78bfa;
    background: #18182a;
    transform: translateY(-2px);
}
.op-card.active {
    background: linear-gradient(135deg, #7c3aed18, #2563eb18);
    border-color: #7c3aed;
    color: #a78bfa;
    box-shadow: 0 0 18px #7c3aed22;
}
.op-icon { font-size: 1.5rem; display: block; margin-bottom: 0.4rem; }

/* ── Panel ── */
.panel {
    background: #0e0e18;
    border: 1px solid #1e1e2e;
    border-radius: 18px;
    padding: 1.8rem 2rem;
    margin-bottom: 1.5rem;
    position: relative;
    overflow: hidden;
}
.panel::before {
    content: '';
    position: absolute;
    top: 0; left: 0; right: 0;
    height: 2px;
    background: linear-gradient(90deg, #7c3aed, #2563eb);
    border-radius: 18px 18px 0 0;
}
.panel-title {
    font-size: 1.05rem;
    font-weight: 700;
    color: #e2e8f0;
    margin-bottom: 1.2rem;
    letter-spacing: -0.01em;
}

/* ── Streamlit widget overrides ── */
[data-testid="stTextInput"] input,
[data-testid="stTextArea"] textarea {
    background: #12121a !important;
    border: 1px solid #252535 !important;
    border-radius: 10px !important;
    color: #e2e8f0 !important;
    font-family: 'DM Mono', monospace !important;
    font-size: 0.88rem !important;
    padding: 0.7rem 1rem !important;
    transition: border-color 0.2s;
}
[data-testid="stTextInput"] input:focus,
[data-testid="stTextArea"] textarea:focus {
    border-color: #7c3aed !important;
    box-shadow: 0 0 0 3px #7c3aed22 !important;
}
[data-testid="stTextInput"] label,
[data-testid="stTextArea"] label {
    color: #64748b !important;
    font-size: 0.75rem !important;
    font-weight: 600 !important;
    letter-spacing: 0.08em !important;
    text-transform: uppercase !important;
}

/* ── Primary button ── */
[data-testid="stButton"] > button {
    width: 100%;
    background: linear-gradient(135deg, #7c3aed, #2563eb) !important;
    color: #fff !important;
    border: none !important;
    border-radius: 10px !important;
    font-family: 'Syne', sans-serif !important;
    font-weight: 700 !important;
    font-size: 0.85rem !important;
    letter-spacing: 0.06em !important;
    text-transform: uppercase !important;
    padding: 0.65rem 1.5rem !important;
    transition: all 0.22s ease !important;
    box-shadow: 0 4px 20px #7c3aed33 !important;
}
[data-testid="stButton"] > button:hover {
    transform: translateY(-2px) !important;
    box-shadow: 0 8px 28px #7c3aed55 !important;
    filter: brightness(1.1) !important;
}

/* ── Radio (operation sub-options) ── */
[data-testid="stRadio"] label {
    color: #94a3b8 !important;
    font-size: 0.85rem !important;
    font-weight: 500 !important;
}
[data-testid="stRadio"] > div { gap: 0.5rem !important; }

/* ── Success / error / info boxes ── */
.result-box {
    margin-top: 1.2rem;
    padding: 1rem 1.2rem;
    border-radius: 10px;
    font-size: 0.85rem;
    font-weight: 600;
    display: flex;
    align-items: flex-start;
    gap: 0.6rem;
    animation: fadeIn 0.3s ease;
}
.result-success {
    background: #052e16;
    border: 1px solid #16a34a66;
    color: #4ade80;
}
.result-error {
    background: #2d0a0a;
    border: 1px solid #dc262666;
    color: #f87171;
}
.result-info {
    background: #0c1a2e;
    border: 1px solid #2563eb66;
    color: #93c5fd;
    white-space: pre-wrap;
    font-family: 'DM Mono', monospace;
    font-weight: 400;
}

@keyframes fadeIn {
    from { opacity: 0; transform: translateY(6px); }
    to   { opacity: 1; transform: translateY(0); }
}

/* ── File explorer ── */
.file-list {
    background: #12121a;
    border: 1px solid #1e1e2e;
    border-radius: 10px;
    padding: 0.8rem;
    max-height: 220px;
    overflow-y: auto;
}
.file-item {
    display: flex;
    align-items: center;
    gap: 0.6rem;
    padding: 0.4rem 0.6rem;
    border-radius: 6px;
    color: #94a3b8;
    font-family: 'DM Mono', monospace;
    font-size: 0.82rem;
    transition: background 0.15s;
}
.file-item:hover { background: #1e1e2e; color: #e2e8f0; }
.file-dot { width: 6px; height: 6px; border-radius: 50%; background: #7c3aed; flex-shrink: 0; }

/* ── Footer ── */
.footer {
    text-align: center;
    color: #1e1e2e;
    font-size: 0.72rem;
    letter-spacing: 0.1em;
    text-transform: uppercase;
    padding: 2rem 0 1rem;
}
.footer span { color: #7c3aed; }

/* ── Scrollbar ── */
::-webkit-scrollbar { width: 4px; }
::-webkit-scrollbar-track { background: transparent; }
::-webkit-scrollbar-thumb { background: #252535; border-radius: 4px; }
</style>
""", unsafe_allow_html=True)


# ── Session state ────────────────────────────────────────────────────────────
if "op" not in st.session_state:
    st.session_state.op = "Create"
if "result" not in st.session_state:
    st.session_state.result = None  # (type, message)


# ── Helper ───────────────────────────────────────────────────────────────────
def set_result(kind, msg):
    st.session_state.result = (kind, msg)


def list_files():
    return sorted([f.name for f in Path(".").iterdir() if f.is_file()])


# ── CRUD functions ────────────────────────────────────────────────────────────
def createfile(name, data):
    path = Path(name)
    if not name:
        return set_result("error", "⚠  Please enter a file name.")
    if path.exists():
        return set_result("error", f"⚠  '{name}' already exists. Choose a different name.")
    try:
        path.write_text(data)
        set_result("success", f"✓  '{name}' created successfully!")
    except Exception as e:
        set_result("error", f"✗  {e}")


def readfile(name):
    if not name:
        return set_result("error", "⚠  Please enter a file name.")
    path = Path(name)
    if not path.exists():
        return set_result("error", f"⚠  '{name}' does not exist.")
    try:
        content = path.read_text()
        set_result("info", content if content else "(empty file)")
    except Exception as e:
        set_result("error", f"✗  {e}")


def updatefile(name, sub_op, data="", new_name=""):
    if not name:
        return set_result("error", "⚠  Please enter a file name.")
    path = Path(name)
    if not path.exists():
        return set_result("error", f"⚠  '{name}' does not exist.")
    try:
        if sub_op == "Rename":
            if not new_name:
                return set_result("error", "⚠  Please enter a new file name.")
            new_path = Path(new_name)
            if new_path.exists():
                return set_result("error", f"⚠  '{new_name}' already exists.")
            path.rename(new_path)
            set_result("success", f"✓  Renamed to '{new_name}' successfully!")
        elif sub_op == "Append":
            with open(path, "a") as f:
                f.write(" " + data)
            set_result("success", f"✓  Content appended to '{name}'.")
        elif sub_op == "Overwrite":
            path.write_text(data)
            set_result("success", f"✓  '{name}' overwritten successfully!")
    except Exception as e:
        set_result("error", f"✗  {e}")


def deletefile(name):
    if not name:
        return set_result("error", "⚠  Please enter a file name.")
    path = Path(name)
    if not path.exists():
        return set_result("error", f"⚠  '{name}' does not exist.")
    try:
        path.unlink()
        set_result("success", f"✓  '{name}' deleted successfully.")
    except Exception as e:
        set_result("error", f"✗  {e}")


# ── Layout ────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="hero">
    <div class="hero-badge">Python File Manager</div>
    <div class="hero-title">FileForge</div>
    <div class="hero-sub">Create · Read · Update · Delete — beautifully.</div>
</div>
<div class="divider"></div>
""", unsafe_allow_html=True)

# ── Operation selector ────────────────────────────────────────────────────────
ops = [
    ("➕", "Create"),
    ("📖", "Read"),
    ("✏️", "Update"),
    ("🗑️", "Delete"),
]

cols = st.columns(4)
for col, (icon, label) in zip(cols, ops):
    with col:
        if st.button(f"{icon}  {label}", key=f"op_{label}"):
            st.session_state.op = label
            st.session_state.result = None

op = st.session_state.op

# Active op indicator
active_labels = {o[1]: o[0] for o in ops}
st.markdown(f"""
<div style="text-align:center; margin-bottom:1.5rem;">
    <span style="display:inline-flex;align-items:center;gap:0.5rem;
                 background:#7c3aed18;border:1px solid #7c3aed55;
                 color:#a78bfa;border-radius:999px;
                 padding:0.3rem 1.1rem;font-size:0.78rem;
                 font-weight:700;letter-spacing:0.08em;text-transform:uppercase;">
        {active_labels[op]}&nbsp; {op} MODE
    </span>
</div>
""", unsafe_allow_html=True)

# ── Panels ────────────────────────────────────────────────────────────────────
st.markdown('<div class="panel">', unsafe_allow_html=True)

# ── CREATE ────────────────────────────────────────────────────────────────────
if op == "Create":
    st.markdown('<div class="panel-title">➕ Create a New File</div>', unsafe_allow_html=True)
    c_name = st.text_input("File Name", placeholder="e.g. notes.txt", key="c_name")
    c_data = st.text_area("File Content", placeholder="Type your content here…", height=140, key="c_data")
    if st.button("Create File", key="btn_create"):
        createfile(c_name.strip(), c_data)

# ── READ ──────────────────────────────────────────────────────────────────────
elif op == "Read":
    st.markdown('<div class="panel-title">📖 Read a File</div>', unsafe_allow_html=True)
    r_name = st.text_input("File Name", placeholder="e.g. notes.txt", key="r_name")
    if st.button("Read File", key="btn_read"):
        readfile(r_name.strip())

# ── UPDATE ────────────────────────────────────────────────────────────────────
elif op == "Update":
    st.markdown('<div class="panel-title">✏️ Update a File</div>', unsafe_allow_html=True)
    u_name = st.text_input("File Name", placeholder="e.g. notes.txt", key="u_name")
    sub_op = st.radio("Operation", ["Rename", "Append", "Overwrite"],
                      horizontal=True, key="u_sub")

    if sub_op == "Rename":
        u_new = st.text_input("New File Name", placeholder="e.g. renamed.txt", key="u_new")
        if st.button("Rename File", key="btn_rename"):
            updatefile(u_name.strip(), "Rename", new_name=u_new.strip())

    elif sub_op == "Append":
        u_data = st.text_area("Content to Append", height=110, key="u_append_data")
        if st.button("Append Content", key="btn_append"):
            updatefile(u_name.strip(), "Append", data=u_data)

    elif sub_op == "Overwrite":
        u_data2 = st.text_area("New Content", height=110, key="u_over_data")
        if st.button("Overwrite File", key="btn_overwrite"):
            updatefile(u_name.strip(), "Overwrite", data=u_data2)

# ── DELETE ────────────────────────────────────────────────────────────────────
elif op == "Delete":
    st.markdown('<div class="panel-title">🗑️ Delete a File</div>', unsafe_allow_html=True)
    d_name = st.text_input("File Name", placeholder="e.g. notes.txt", key="d_name")
    st.markdown("""
    <div style="background:#2d0a0a;border:1px solid #dc262633;border-radius:8px;
                padding:0.7rem 1rem;color:#f87171;font-size:0.8rem;margin:0.5rem 0 0.8rem;">
        ⚠ This action is permanent and cannot be undone.
    </div>""", unsafe_allow_html=True)
    if st.button("Delete File", key="btn_delete"):
        deletefile(d_name.strip())

st.markdown('</div>', unsafe_allow_html=True)  # close panel

# ── Result box ────────────────────────────────────────────────────────────────
if st.session_state.result:
    kind, msg = st.session_state.result
    css_class = {"success": "result-success", "error": "result-error", "info": "result-info"}[kind]
    st.markdown(f'<div class="result-box {css_class}">{msg}</div>', unsafe_allow_html=True)

# ── File Explorer ─────────────────────────────────────────────────────────────
with st.expander("📁  File Explorer — current directory", expanded=False):
    files = list_files()
    if files:
        items = "".join(
            f'<div class="file-item"><div class="file-dot"></div>{f}</div>'
            for f in files
        )
        st.markdown(f'<div class="file-list">{items}</div>', unsafe_allow_html=True)
    else:
        st.markdown('<p style="color:#475569;font-size:0.82rem;">No files found.</p>',
                    unsafe_allow_html=True)

# ── Footer ────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="footer">
    Built with <span>Python</span> + <span>Streamlit</span> &nbsp;·&nbsp; FileForge
</div>
""", unsafe_allow_html=True)