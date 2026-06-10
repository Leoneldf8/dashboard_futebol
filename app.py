import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go

st.set_page_config(
    page_title="Premier League 2024–25",
    page_icon="⚽",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&display=swap');

*, *::before, *::after { box-sizing: border-box; }

html, body, [class*="css"], .stApp {
    font-family: 'Inter', sans-serif !important;
    background-color: #F4F6FB !important;
    color: #1C2033 !important;
}

[data-testid="stSidebar"] {
    background: #FFFFFF !important;
    border-right: 1px solid #E2E8F0 !important;
    padding-top: 0 !important;
}
[data-testid="stSidebar"] > div:first-child { padding-top: 0 !important; }

.sidebar-logo {
    background: linear-gradient(135deg, #2563EB 0%, #1E40AF 100%);
    padding: 20px 24px 18px;
    margin: -1px -1px 20px -1px;
}
.sidebar-logo h2 {
    color: #FFFFFF !important;
    font-size: 1.05rem;
    font-weight: 800;
    margin: 0;
    letter-spacing: -0.01em;
}
.sidebar-logo p {
    color: rgba(255,255,255,0.7) !important;
    font-size: 0.72rem;
    margin: 3px 0 0;
    font-weight: 500;
}

.sidebar-section {
    font-size: 0.65rem;
    font-weight: 700;
    color: #94A3B8;
    text-transform: uppercase;
    letter-spacing: 0.1em;
    padding: 14px 0 6px;
    border-top: 1px solid #F1F5F9;
    margin-top: 4px;
}

.main-header {
    background: linear-gradient(135deg, #2563EB 0%, #1D4ED8 60%, #1E3A8A 100%);
    border-radius: 16px;
    padding: 28px 32px;
    margin-bottom: 24px;
    position: relative;
    overflow: hidden;
}
.main-header::before {
    content: "⚽";
    position: absolute;
    right: 28px;
    top: 50%;
    transform: translateY(-50%);
    font-size: 5rem;
    opacity: 0.12;
}
.main-header h1,
.main-header h1 *,
.main-header > h1 {
    color: #FFFFFF !important;
    font-size: 1.7rem;
    font-weight: 900;
    margin: 0 0 4px;
    letter-spacing: -0.02em;
}
.main-header p,
.main-header p *,
.main-header > p {
    color: rgba(255,255,255,0.85) !important;
    font-size: 0.85rem;
    margin: 0;
    font-weight: 500;
}
.main-header *,
.main-header span,
.main-header div {
    color: #FFFFFF !important;
}
.badge {
    display: inline-block;
    background: rgba(255,255,255,0.18);
    color: #FFFFFF !important;
    border-radius: 20px;
    padding: 3px 12px;
    font-size: 0.72rem;
    font-weight: 600;
    margin-right: 6px;
    margin-top: 10px;
    border: 1px solid rgba(255,255,255,0.25);
}

[data-testid="stSidebar"] [data-baseweb="select"] > div,
[data-testid="stSidebar"] [data-baseweb="select"] {
    background-color: #FFFFFF !important;
    border: 1px solid #E2E8F0 !important;
    border-radius: 8px !important;
}
[data-testid="stSidebar"] [data-baseweb="select"] span,
[data-testid="stSidebar"] [data-baseweb="select"] div,
[data-testid="stSidebar"] [data-baseweb="select"] svg {
    color: #1C2033 !important;
    fill: #1C2033 !important;
}
[data-baseweb="popover"] [data-baseweb="menu"],
[data-baseweb="popover"] ul {
    background-color: #FFFFFF !important;
}
[data-baseweb="popover"] li,
[data-baseweb="popover"] li span,
[data-baseweb="popover"] li div {
    color: #1C2033 !important;
    background-color: #FFFFFF !important;
}
[data-baseweb="popover"] li:hover {
    background-color: #EFF6FF !important;
}
[data-testid="stSidebar"] [data-testid="stSlider"] > div {
    background: transparent !important;
}
[data-testid="stSidebar"] [data-testid="stSlider"] div[data-testid="stTickBar"] span {
    color: #1C2033 !important;
}

.player-hero {
    background: #FFFFFF;
    border-radius: 14px;
    padding: 22px 26px;
    margin-bottom: 16px;
    box-shadow: 0 1px 3px rgba(0,0,0,0.06), 0 4px 16px rgba(37,99,235,0.07);
    border: 1px solid #E8EEF8;
    display: flex;
    align-items: center;
    gap: 20px;
}
.player-avatar {
    width: 56px;
    height: 56px;
    border-radius: 50%;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 1.6rem;
    flex-shrink: 0;
}
.player-hero h2 {
    font-size: 1.55rem;
    font-weight: 900;
    color: #1C2033;
    margin: 0 0 4px;
    letter-spacing: -0.02em;
}
.player-meta { font-size: 0.82rem; color: #64748B; font-weight: 500; }
.player-meta span { margin-right: 14px; }
.pos-badge {
    display: inline-block;
    border-radius: 6px;
    padding: 2px 10px;
    font-size: 0.72rem;
    font-weight: 700;
    color: #FFFFFF;
    margin-left: 8px;
    vertical-align: middle;
}

.kpi-grid { display: flex; gap: 10px; flex-wrap: wrap; margin-bottom: 20px; }
.kpi-card {
    background: #FFFFFF;
    border-radius: 12px;
    padding: 14px 16px;
    flex: 1;
    min-width: 80px;
    box-shadow: 0 1px 3px rgba(0,0,0,0.05);
    border: 1px solid #E8EEF8;
    text-align: center;
    transition: transform 0.15s;
}
.kpi-card:hover { transform: translateY(-2px); box-shadow: 0 4px 16px rgba(37,99,235,0.1); }
.kpi-icon { font-size: 1.1rem; margin-bottom: 4px; }
.kpi-val { font-size: 1.45rem; font-weight: 900; color: #1C2033; line-height: 1; }
.kpi-lbl { font-size: 0.63rem; color: #94A3B8; font-weight: 600; text-transform: uppercase; letter-spacing: 0.06em; margin-top: 3px; }

.sec-title {
    font-size: 0.78rem;
    font-weight: 700;
    color: #2563EB;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    margin: 0 0 14px;
    padding-bottom: 8px;
    border-bottom: 2px solid #EEF2FF;
    display: flex;
    align-items: center;
    gap: 6px;
}

.chart-card {
    background: #FFFFFF;
    border-radius: 14px;
    padding: 20px;
    box-shadow: 0 1px 3px rgba(0,0,0,0.05);
    border: 1px solid #E8EEF8;
    margin-bottom: 14px;
}

.stTabs [data-baseweb="tab-list"] {
    background: #FFFFFF;
    border-radius: 12px;
    padding: 5px 6px;
    gap: 4px;
    border: 1px solid #E2E8F0;
    box-shadow: 0 1px 3px rgba(0,0,0,0.04);
    margin-bottom: 20px;
}
.stTabs [data-baseweb="tab"] {
    border-radius: 8px;
    padding: 8px 18px;
    font-weight: 600;
    font-size: 0.82rem;
    color: #64748B;
    background: transparent;
    border: none;
}
.stTabs [aria-selected="true"] {
    background: linear-gradient(135deg, #2563EB 0%, #1D4ED8 100%) !important;
    color: #FFFFFF !important;
    box-shadow: 0 2px 8px rgba(37,99,235,0.3);
}

[data-testid="stSelectbox"] > div > div,
[data-testid="stSlider"] {
    background: #F8FAFC !important;
    border-radius: 8px !important;
}

::-webkit-scrollbar { width: 5px; height: 5px; }
::-webkit-scrollbar-track { background: #F1F5F9; }
::-webkit-scrollbar-thumb { background: #CBD5E1; border-radius: 4px; }

hr { border: none; border-top: 1px solid #E2E8F0 !important; margin: 16px 0 !important; }

[data-testid="stSidebar"] label,
[data-testid="stSidebar"] .stSelectbox label,
[data-testid="stSidebar"] .stSlider label,
[data-testid="stSidebar"] p,
[data-testid="stSidebar"] span,
[data-testid="stSidebar"] div { color: #1C2033 !important; }

[data-testid="stSelectbox"] div[data-baseweb="select"] span,
[data-testid="stSelectbox"] div[data-baseweb="select"] div,
[data-baseweb="select"] span,
[data-baseweb="select"] div,
[data-baseweb="popover"] li,
[data-baseweb="popover"] span { color: #1C2033 !important; }

[data-testid="stSlider"] span,
[data-testid="stSlider"] div,
[data-testid="stSlider"] p { color: #1C2033 !important; }

[data-testid="stDataFrame"] td,
[data-testid="stDataFrame"] th,
.stDataFrame td, .stDataFrame th { color: #1C2033 !important; }

.stMarkdown p, .stMarkdown span, .stMarkdown div,
.element-container p, .element-container span { color: #1C2033 }

h1, h2, h3, h4, h5, h6 { color: #1C2033 !important; }

[data-testid="stCaptionContainer"] p { color: #64748B !important; }

.footer {
    text-align: center;
    font-size: 0.72rem;
    color: #94A3B8;
    padding: 20px 0 8px;
    border-top: 1px solid #E2E8F0;
    margin-top: 32px;
}
</style>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────
#  DADOS
# ─────────────────────────────────────────────
@st.cache_data
def carregar_dados():
    df = pd.read_excel("dados.xlsx")
    df["Nome completo"] = (df["Nome jogador"].fillna("") + " " + df["Sobrenome jogador"].fillna("")).str.strip()
    df["Minutos"] = pd.to_numeric(df["Minutos"], errors="coerce")
    min90 = df["Minutos"] / 90
    df["Golos/90"]  = df["Golos"]         / min90
    df["xG/90"]     = df["xG"]            / min90
    df["A/90"]      = df["Assistências"]  / min90
    df["Prec. Passe Curto"] = (df["Passe curto Cmp"]   / df["Passe curto Tnt"]   * 100).round(1)
    df["Prec. Passe Médio"] = (df["Passes médios Cmp"] / df["Passe médios Tnt"]  * 100).round(1)
    df["Prec. Passe Longo"] = (df["Passe longo Cmp"]   / df["Passe longo Tnt"]   * 100).round(1)
    df["Prec. Remate"]      = (df["Remates Enquadrados"] / df["Remates Totais"].replace(0, np.nan) * 100).round(1)
    df["Duelos Aéreos Totais"] = df["Duelos aérios ganhos"] + df["Duelos aérios perdidos"]
    return df

df = carregar_dados()

CORES = {
    "GR": "#64748B", "DC": "#2563EB", "DD": "#38BDF8", "DE": "#38BDF8",
    "MC": "#10B981", "ED": "#F97316", "EE": "#F97316", "PL": "#EF4444",
}
POSICOES = {
    "GR": "Guarda-Redes", "DC": "Def. Central", "DD": "Def. Direito",
    "DE": "Def. Esquerdo", "MC": "Médio Centro", "ED": "Ext. Direito",
    "EE": "Ext. Esquerdo", "PL": "Ponta de Lança",
}
POS_EMOJI = {"GR": "🧤", "DC": "🛡️", "DD": "➡️", "DE": "⬅️",
             "MC": "⚙️", "ED": "⚡", "EE": "⚡", "PL": "🥅"}
AZUL = "#2563EB"

# ── Cor preta para todo o texto dos gráficos ──
BLACK = "#000000"
AXIS = dict(
    tickfont=dict(color=BLACK, family="Inter, sans-serif"),
    title_font=dict(color=BLACK, family="Inter, sans-serif"),
    linecolor="#E2E8F0",
    gridcolor="#F1F5F9",
)
T = dict(
    template="plotly_white",
    font=dict(color=BLACK, family="Inter, sans-serif"),
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    margin=dict(l=8, r=8, t=8, b=8),
    xaxis=AXIS,
    yaxis=AXIS,
)

def fmt(v):
    if pd.isna(v): return "—"
    if isinstance(v, float): return f"{v:,.0f}" if v == int(v) else f"{v:.2f}"
    return str(int(v)) if isinstance(v, (int, np.integer)) else str(v)

def chart_card(title, fig, key=None):
    # Garante texto preto sem sobrescrever propriedades de posicao da legenda
    fig.update_layout(font=dict(color=BLACK, family="Inter, sans-serif"))
    fig.update_layout(legend_font_color=BLACK, legend_font_family="Inter, sans-serif")
    fig.update_xaxes(tickfont=dict(color=BLACK, family="Inter, sans-serif"),
                     title_font=dict(color=BLACK, family="Inter, sans-serif"))
    fig.update_yaxes(tickfont=dict(color=BLACK, family="Inter, sans-serif"),
                     title_font=dict(color=BLACK, family="Inter, sans-serif"))
    st.markdown(f'<div class="sec-title">{title}</div>', unsafe_allow_html=True)
    st.plotly_chart(fig, use_container_width=True, key=key)

# ─────────────────────────────────────────────
#  SIDEBAR
# ─────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div class="sidebar-logo">
        <h2>⚽ Premier League</h2>
        <p>Dashboard de Análise · 2024–25</p>
    </div>
    """, unsafe_allow_html=True)

    st.selectbox("🏆 Competição", ["Premier League"])
    st.selectbox("📅 Época", ["2024–2025"])

    st.markdown('<div class="sidebar-section">Filtros de Equipa</div>', unsafe_allow_html=True)
    equipa_sel = st.selectbox("🏟️ Equipa", ["Todas"] + sorted(df["Equipa"].dropna().unique().tolist()))

    posicoes_opts = ["Todas"] + sorted(df["Posição"].dropna().unique().tolist())
    posicao_sel = st.selectbox("📍 Posição", posicoes_opts,
        format_func=lambda x: x if x == "Todas" else f"{POS_EMOJI.get(x,'')} {x} — {POSICOES.get(x,x)}")

    st.markdown('<div class="sidebar-section">Minutos Jogados</div>', unsafe_allow_html=True)
    mn, mx = int(df["Minutos"].dropna().min()), int(df["Minutos"].dropna().max())
    minutos_range = st.slider("⏱️", mn, mx, (0, mx), step=50, label_visibility="collapsed")

    df_f = df.copy()
    if equipa_sel != "Todas":   df_f = df_f[df_f["Equipa"] == equipa_sel]
    if posicao_sel != "Todas":  df_f = df_f[df_f["Posição"] == posicao_sel]
    df_f = df_f[(df_f["Minutos"].fillna(0) >= minutos_range[0]) & (df_f["Minutos"].fillna(0) <= minutos_range[1])]

    st.markdown('<div class="sidebar-section">Jogador</div>', unsafe_allow_html=True)
    jogador_sel = st.selectbox("👤 Jogador", ["— Nenhum —"] + sorted(df_f["Nome completo"].dropna().unique().tolist()))

    st.markdown(f'<div style="padding:12px 0 4px;font-size:0.72rem;color:#94A3B8;">{len(df_f)} jogadores com estes filtros</div>', unsafe_allow_html=True)

# ─────────────────────────────────────────────
#  HEADER
# ─────────────────────────────────────────────
st.markdown("""
<div class="main-header">
    <h1>Premier League 2024–25</h1>
    <p>Análise estatística completa — jogadores e equipas</p>
    <span class="badge">⚽ 20 Clubes</span>
    <span class="badge">👤 574 Jogadores</span>
    <span class="badge">📊 35 Métricas</span>
</div>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────
#  PAINEL DO JOGADOR
# ─────────────────────────────────────────────
if jogador_sel != "— Nenhum —":
    jog = df[df["Nome completo"] == jogador_sel].iloc[0]
    pos, equipa = jog["Posição"], jog["Equipa"]
    cor = CORES.get(pos, AZUL)
    emoji = POS_EMOJI.get(pos, "⚽")
    pos_label = POSICOES.get(pos, pos)
    idade_str = f"{fmt(jog['Idade'])} anos" if pd.notna(jog["Idade"]) else ""
    nasc_str  = f"({int(jog['Ano de nascimento'])})" if pd.notna(jog["Ano de nascimento"]) else ""

    st.markdown(f"""
    <div class="player-hero">
        <div class="player-avatar" style="background:{cor}18;">{emoji}</div>
        <div>
            <h2>{jog['Nome completo']}
                <span class="pos-badge" style="background:{cor};">{pos}</span>
            </h2>
            <div class="player-meta">
                <span>🏟️ {equipa}</span>
                <span>📍 {pos_label}</span>
                <span>🎂 {idade_str} {nasc_str}</span>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    kpis = [
        ("⚽","Golos",       fmt(jog["Golos"])),
        ("🎯","Assist.",     fmt(jog["Assistências"])),
        ("📊","xG",          fmt(jog["xG"])),
        ("🕐","Minutos",     fmt(jog["Minutos"])),
        ("🏟️","Jogos",       fmt(jog["Jogos realizados"])),
        ("▶️","Titular",     fmt(jog["Jogos a titular"])),
        ("🟨","Amarelos",    fmt(jog["Amarelos"])),
        ("🟥","Vermelhos",   fmt(jog["Vermelhos"])),
        ("⚔️","Desarmes",   fmt(jog["Desarmes"])),
        ("🚫","Interceções", fmt(jog["Interceções"])),
        ("🔫","Remates",     fmt(jog["Remates Totais"])),
        ("↗️","Passes Prog.", fmt(jog["Passes progressivos recebidos"])),
    ]

    kpi_html = '<div class="kpi-grid">'
    for icon, lbl, val in kpis:
        kpi_html += f'<div class="kpi-card"><div class="kpi-icon">{icon}</div><div class="kpi-val">{val}</div><div class="kpi-lbl">{lbl}</div></div>'
    kpi_html += '</div>'
    st.markdown(kpi_html, unsafe_allow_html=True)

# ─────────────────────────────────────────────
#  TABS
# ─────────────────────────────────────────────
tabs = st.tabs(["📊 Visão Geral","🥅 Ataque","🛡️ Defesa","🔄 Passes","🔍 Perfil","🤝 Coletivo"])

# ══════ TAB 1 — VISÃO GERAL ══════
with tabs[0]:
    df_v = df_f.copy()
    c1, c2 = st.columns(2)

    with c1:
        ga = df_v.groupby("Equipa")[["Golos","Assistências"]].sum().reset_index().sort_values("Golos",ascending=True)
        fig = go.Figure()
        fig.add_bar(x=ga["Golos"], y=ga["Equipa"], name="Golos", orientation="h", marker_color=AZUL, marker_line_width=0)
        fig.add_bar(x=ga["Assistências"], y=ga["Equipa"], name="Assistências", orientation="h", marker_color="#F97316", marker_line_width=0)
        fig.update_layout(barmode="stack", height=430, **T, legend=dict(orientation="h", y=1.08, font=dict(color=BLACK)))
        chart_card("🎯 Golos + Assistências por Equipa", fig, "ga_equipa")

    with c2:
        dist = df_v["Posição"].value_counts().reset_index()
        dist.columns = ["Posição","n"]
        dist["label"] = dist["Posição"].map(POSICOES).fillna(dist["Posição"])
        fig2 = px.pie(dist, values="n", names="label", hole=0.5,
                      color="Posição", color_discrete_map=CORES)
        fig2.update_traces(textposition="outside", textinfo="percent+label",
                           marker_line_width=2, marker_line_color="#F4F6FB",
                           textfont=dict(color=BLACK))
        fig2.update_layout(height=430, **T, showlegend=False)
        chart_card("📍 Distribuição por Posição", fig2, "dist_pos")

    c3, c4 = st.columns(2)
    with c3:
        df_sc = df_v[df_v["Minutos"] >= 200].copy()
        fig3 = px.scatter(df_sc, x="xG", y="Golos", color="Posição",
                          color_discrete_map=CORES, hover_name="Nome completo",
                          hover_data={"Equipa":True,"Minutos":True},
                          size="Minutos", size_max=16)
        lim = max(df_sc["xG"].max(), df_sc["Golos"].max()) + 1
        fig3.add_shape(type="line", x0=0, y0=0, x1=lim, y1=lim,
                       line=dict(color="#CBD5E1", dash="dash", width=1.5))
        fig3.add_annotation(x=lim*0.8, y=lim*0.78, text="xG = Golos",
                             showarrow=False, font=dict(color="#94A3B8", size=11))
        fig3.update_layout(height=380, **T)
        chart_card("⚡ xG vs Golos Reais", fig3, "xg_scatter")

    with c4:
        disc = df_v.groupby("Equipa")[["Amarelos","Vermelhos"]].sum().reset_index().sort_values("Amarelos", ascending=False)
        fig4 = go.Figure()
        fig4.add_bar(x=disc["Equipa"], y=disc["Amarelos"], name="Amarelos", marker_color="#FBBF24", marker_line_width=0)
        fig4.add_bar(x=disc["Equipa"], y=disc["Vermelhos"], name="Vermelhos", marker_color="#EF4444", marker_line_width=0)
        fig4.update_layout(barmode="stack", height=380, **T, xaxis_tickangle=-35,
                           legend=dict(orientation="h", y=1.08, font=dict(color=BLACK)))
        chart_card("🟨 Disciplina por Equipa", fig4, "disciplina")

# ══════ TAB 2 — ATAQUE ══════
with tabs[1]:
    df_a = df_f[df_f["Minutos"] >= 90].copy()
    c1, c2 = st.columns(2)

    with c1:
        top = df_a.nlargest(15,"Golos").sort_values("Golos")
        fig = px.bar(top, x="Golos", y="Nome completo", orientation="h",
                     color="Golos", color_continuous_scale=[[0,"#DBEAFE"],[1,AZUL]],
                     hover_data={"Equipa":True,"xG":True,"Assistências":True})
        fig.update_layout(coloraxis_showscale=False, height=460, **T)
        chart_card("🏆 Top 15 Marcadores", fig, "top_marc")

    with c2:
        df_a2 = df_a[df_a["Minutos"]>=450].replace([np.inf,-np.inf],np.nan).dropna(subset=["xG/90","Golos/90"])
        fig2 = px.scatter(df_a2, x="xG/90", y="Golos/90", color="Posição",
                          color_discrete_map=CORES, hover_name="Nome completo",
                          hover_data={"Equipa":True}, size="Golos", size_max=22)
        lim = max(df_a2["xG/90"].max(), df_a2["Golos/90"].max()) + 0.05
        fig2.add_shape(type="line", x0=0, y0=0, x1=lim, y1=lim,
                       line=dict(color="#CBD5E1", dash="dash", width=1.5))
        fig2.update_layout(height=460, **T)
        chart_card("📈 xG/90 vs Golos/90", fig2, "xg90")

    df_rem = df_a[df_a["Remates Totais"] >= 10].nlargest(20,"Prec. Remate").sort_values("Prec. Remate")
    fig3 = px.bar(df_rem, x="Prec. Remate", y="Nome completo", orientation="h",
                  color="Posição", color_discrete_map=CORES,
                  hover_data={"Equipa":True,"Remates Totais":True,"Remates Enquadrados":True})
    fig3.update_layout(height=490, **T)
    chart_card("🎯 Precisão de Remate — Top 20 (mín. 10 remates)", fig3, "prec_remate")

# ══════ TAB 3 — DEFESA ══════
with tabs[2]:
    df_d = df_f[df_f["Minutos"] >= 90].copy()
    c1, c2 = st.columns(2)

    with c1:
        top_di = df_d.nlargest(15,"Desarme+interceções").sort_values("Desarme+interceções")
        fig = px.bar(top_di, x="Desarme+interceções", y="Nome completo", orientation="h",
                     color="Posição", color_discrete_map=CORES,
                     hover_data={"Equipa":True,"Desarmes":True,"Interceções":True})
        fig.update_layout(height=460, **T)
        chart_card("🛡️ Top 15 Desarmes + Interceções", fig, "desarmes")

    with c2:
        top_ae = df_d.nlargest(15,"Duelos Aéreos Totais")
        fig2 = go.Figure()
        fig2.add_bar(y=top_ae["Nome completo"], x=top_ae["Duelos aérios ganhos"],
                     name="Ganhos", orientation="h", marker_color="#10B981", marker_line_width=0)
        fig2.add_bar(y=top_ae["Nome completo"], x=top_ae["Duelos aérios perdidos"],
                     name="Perdidos", orientation="h", marker_color="#F87171", marker_line_width=0)
        fig2.update_layout(barmode="stack", height=460, **T, legend=dict(orientation="h", y=1.08, font=dict(color=BLACK)))
        chart_card("🏋️ Duelos Aéreos — Top 15", fig2, "duelos_aereos")

    df_z = df_d.groupby("Posição")[["Toques Def 3rd","Toques Mid 3rd","Toques Att 3rd"]].mean().reset_index()
    df_z["label"] = df_z["Posição"].map(POSICOES).fillna(df_z["Posição"])
    hv = df_z[["Toques Def 3rd","Toques Mid 3rd","Toques Att 3rd"]].values.round(0).astype(int)
    fig3 = go.Figure(go.Heatmap(
        z=hv, x=["Def 3rd","Mid 3rd","Att 3rd"], y=df_z["label"],
        colorscale=[[0,"#EFF6FF"],[0.5,"#93C5FD"],[1,"#1D4ED8"]],
        text=hv, texttemplate="%{text}",
        textfont=dict(color=BLACK),
        hovertemplate="Posição: %{y}<br>Zona: %{x}<br>Toques médios: %{z}<extra></extra>",
    ))
    fig3.update_layout(height=340, **T)
    chart_card("🗺️ Toques Médios por Zona e Posição", fig3, "heat_toques")

# ══════ TAB 4 — PASSES ══════
with tabs[3]:
    df_p = df_f[df_f["Minutos"] >= 200].copy()
    c1, c2 = st.columns(2)

    with c1:
        prec = df_p.groupby("Posição")[["Prec. Passe Curto","Prec. Passe Médio","Prec. Passe Longo"]].mean().reset_index()
        prec["label"] = prec["Posição"].map(POSICOES).fillna(prec["Posição"])
        fig = go.Figure()
        for nm, cor in [("Prec. Passe Curto",AZUL),("Prec. Passe Médio","#10B981"),("Prec. Passe Longo","#F97316")]:
            fig.add_bar(x=prec["label"], y=prec[nm], name=nm.replace("Prec. Passe ",""),
                        marker_color=cor, marker_line_width=0)
        fig.update_layout(barmode="group", height=400, **T, xaxis_tickangle=-20,
                          legend=dict(orientation="h", y=1.08, font=dict(color=BLACK)))
        chart_card("📐 Precisão de Passe por Posição", fig, "prec_passe")

    with c2:
        top_ppr = df_p.nlargest(15,"Passes progressivos recebidos").sort_values("Passes progressivos recebidos")
        fig2 = px.bar(top_ppr, x="Passes progressivos recebidos", y="Nome completo",
                      orientation="h", color="Posição", color_discrete_map=CORES,
                      hover_data={"Equipa":True})
        fig2.update_layout(height=400, **T)
        chart_card("🔼 Top 15 Passes Progressivos Recebidos", fig2, "passes_prog")

    top_cond = df_p.nlargest(20,"Distância condução progressiva").sort_values("Distância condução progressiva")
    fig3 = px.bar(top_cond, x="Distância condução progressiva", y="Nome completo",
                  orientation="h", color="Equipa",
                  labels={"Distância condução progressiva":"Metros"},
                  hover_data={"Posição":True})
    fig3.update_layout(height=530, **T)
    chart_card("🏃 Top 20 Distância de Condução Progressiva", fig3, "conducao")

# ══════ TAB 5 — PERFIL ══════
with tabs[4]:
    if jogador_sel == "— Nenhum —":
        st.markdown("""
        <div style="text-align:center;padding:60px 20px;color:#94A3B8;">
            <div style="font-size:3rem;margin-bottom:12px;">👤</div>
            <div style="font-size:1.1rem;font-weight:600;color:#64748B;">Seleciona um jogador na sidebar</div>
            <div style="font-size:0.85rem;margin-top:6px;">para ver o perfil completo e radar de performance</div>
        </div>""", unsafe_allow_html=True)
    else:
        jog = df[df["Nome completo"] == jogador_sel].iloc[0]
        pos = jog["Posição"]
        cor = CORES.get(pos, AZUL)

        c1, c2 = st.columns([1, 1])

        with c1:
            st.markdown('<div class="sec-title">📋 Todas as Métricas</div>', unsafe_allow_html=True)
            metricas = {
                "Jogos realizados": jog["Jogos realizados"], "Jogos a titular": jog["Jogos a titular"],
                "Minutos": jog["Minutos"], "Golos": jog["Golos"], "Assistências": jog["Assistências"],
                "xG": jog["xG"], "Amarelos": jog["Amarelos"], "Vermelhos": jog["Vermelhos"],
                "Prec. Passe Curto (%)": jog["Prec. Passe Curto"],
                "Prec. Passe Médio (%)": jog["Prec. Passe Médio"],
                "Prec. Passe Longo (%)": jog["Prec. Passe Longo"],
                "Desarmes": jog["Desarmes"], "Desarmes Def 3rd": jog["Desarmes Def 3rd"],
                "Desarmes Mid 3rd": jog["Desarmes Mid 3rd"], "Desarmes Att 3rd": jog["Desarmes Att 3rd"],
                "Interceções": jog["Interceções"], "Desarme+interceções": jog["Desarme+interceções"],
                "Alívios": jog["Alívios"], "Toques Def 3rd": jog["Toques Def 3rd"],
                "Toques Mid 3rd": jog["Toques Mid 3rd"], "Toques Att 3rd": jog["Toques Att 3rd"],
                "Distância condução prog.": jog["Distância condução progressiva"],
                "Passes progressivos rec.": jog["Passes progressivos recebidos"],
                "Duelos aéreos ganhos": jog["Duelos aérios ganhos"],
                "Duelos aéreos perdidos": jog["Duelos aérios perdidos"],
                "Remates Totais": jog["Remates Totais"],
                "Remates Enquadrados": jog["Remates Enquadrados"],
                "Remates para Fora": jog["Remates para Fora"],
            }
            df_met = pd.DataFrame({"Métrica": list(metricas.keys()), "Valor": [fmt(v) for v in metricas.values()]})
            st.dataframe(df_met, use_container_width=True, hide_index=True, height=540)

        with c2:
            st.markdown('<div class="sec-title">🕸️ Radar de Performance</div>', unsafe_allow_html=True)
            min_jog = max(jog["Minutos"], 1)
            cats = ["Golos/90","xG/90","A/90","Desarmes","Interceções",
                    "Prec. Passe Curto","Prec. Passe Médio","Passes prog. rec."]
            raw = {
                "Golos/90": jog["Golos"]/(min_jog/90),
                "xG/90":    jog["xG"]/(min_jog/90),
                "A/90":     jog["Assistências"]/(min_jog/90),
                "Desarmes": jog["Desarmes"],
                "Interceções": jog["Interceções"],
                "Prec. Passe Curto": jog["Prec. Passe Curto"] if pd.notna(jog["Prec. Passe Curto"]) else 0,
                "Prec. Passe Médio": jog["Prec. Passe Médio"] if pd.notna(jog["Prec. Passe Médio"]) else 0,
                "Passes prog. rec.": jog["Passes progressivos recebidos"],
            }
            df_pos = df[df["Posição"] == pos].copy()
            df_pos["__g90"]  = df_pos["Golos"]/(df_pos["Minutos"]/90)
            df_pos["__xg90"] = df_pos["xG"]/(df_pos["Minutos"]/90)
            df_pos["__a90"]  = df_pos["Assistências"]/(df_pos["Minutos"]/90)
            mapa = {
                "Golos/90":("__g90",df_pos["__g90"]),
                "xG/90":("__xg90",df_pos["__xg90"]),
                "A/90":("__a90",df_pos["__a90"]),
                "Desarmes":("Desarmes",df_pos["Desarmes"]),
                "Interceções":("Interceções",df_pos["Interceções"]),
                "Prec. Passe Curto":("Prec. Passe Curto",df_pos["Prec. Passe Curto"]),
                "Prec. Passe Médio":("Prec. Passe Médio",df_pos["Prec. Passe Médio"]),
                "Passes prog. rec.":("Passes progressivos recebidos",df_pos["Passes progressivos recebidos"]),
            }
            vals = []
            for c in cats:
                _, s = mapa[c]; v = raw[c]; mn, mx2 = s.min(), s.max()
                vals.append(50 if mx2==mn else round((v-mn)/(mx2-mn)*100,1))

            r, g, b = int(cor[1:3],16), int(cor[3:5],16), int(cor[5:7],16)
            fig_r = go.Figure(go.Scatterpolar(
                r=vals+[vals[0]], theta=cats+[cats[0]], fill="toself",
                fillcolor=f"rgba({r},{g},{b},0.15)",
                line=dict(color=cor, width=2.5),
                name=jogador_sel,
            ))
            fig_r.update_layout(
                polar=dict(
                    radialaxis=dict(range=[0,100], showticklabels=False, gridcolor="#E2E8F0", linecolor="#E2E8F0"),
                    angularaxis=dict(
                        gridcolor="#E2E8F0", linecolor="#E2E8F0",
                        tickfont=dict(color=BLACK, family="Inter, sans-serif"),
                    ),
                    bgcolor="rgba(0,0,0,0)",
                ),
                height=480, paper_bgcolor="rgba(0,0,0,0)",
                font=dict(family="Inter, sans-serif", color=BLACK),
                margin=dict(l=50,r=50,t=30,b=30), showlegend=False,
            )
            st.plotly_chart(fig_r, use_container_width=True)

        st.markdown(f'<div class="sec-title">🔄 Comparação com {POSICOES.get(pos,pos)}s (mín. 450 min)</div>', unsafe_allow_html=True)
        df_cmp = df[(df["Posição"]==pos)&(df["Minutos"]>=450)].copy()
        df_cmp["__g90"] = (df_cmp["Golos"]/(df_cmp["Minutos"]/90)).replace([np.inf,-np.inf],np.nan)
        df_cmp["Destaque"] = df_cmp["Nome completo"] == jogador_sel
        df_cmp = df_cmp.sort_values("__g90",ascending=False).head(20)
        fig_c = px.bar(df_cmp, x="Nome completo", y="__g90",
                       color="Destaque", color_discrete_map={True:cor,False:"#E2E8F0"},
                       labels={"__g90":"Golos/90","Nome completo":""},
                       hover_data={"Equipa":True,"Minutos":True})
        fig_c.update_layout(showlegend=False, height=360, **T, xaxis_tickangle=-35)
        st.plotly_chart(fig_c, use_container_width=True)

# ══════ TAB 6 — COLETIVO ══════
with tabs[5]:
    df_c = df_f.copy()

    st.markdown('<div class="sec-title">🛡️ Pressão e Defesa por Zona</div>', unsafe_allow_html=True)
    c1, c2 = st.columns(2)

    with c1:
        dst = df_c.groupby("Equipa")[["Desarmes Def 3rd","Desarmes Mid 3rd","Desarmes Att 3rd"]].sum().reset_index()
        hv = dst[["Desarmes Def 3rd","Desarmes Mid 3rd","Desarmes Att 3rd"]].values.astype(int)
        fig = go.Figure(go.Heatmap(
            z=hv, x=["Def 3rd","Mid 3rd","Att 3rd"], y=dst["Equipa"],
            colorscale=[[0,"#EFF6FF"],[0.5,"#93C5FD"],[1,"#1D4ED8"]],
            text=hv, texttemplate="%{text}",
            textfont=dict(color=BLACK),
        ))
        fig.update_layout(height=540, **T)
        chart_card("🗺️ Mapa de Desarmes por Equipa e Zona", fig, "heat_dst")

    with c2:
        dst["Total"] = dst[["Desarmes Def 3rd","Desarmes Mid 3rd","Desarmes Att 3rd"]].sum(axis=1)
        dst["Índice Pressing"] = (dst["Desarmes Att 3rd"]/dst["Total"].replace(0,np.nan)*100).round(1)
        dst = dst.sort_values("Índice Pressing", ascending=True)
        fig2 = px.bar(dst, x="Índice Pressing", y="Equipa", orientation="h",
                      color="Índice Pressing",
                      color_continuous_scale=[[0,"#FEF3C7"],[0.5,"#FCD34D"],[1,"#10B981"]],
                      text="Índice Pressing",
                      labels={"Índice Pressing":"% Desarmes no Att 3rd"})
        fig2.update_traces(texttemplate="%{text:.1f}%", textposition="outside",
                           textfont=dict(color=BLACK))
        fig2.update_layout(coloraxis_showscale=False, height=540, **T)
        chart_card("📊 Estilo Defensivo — Bloco Baixo → Pressing Alto", fig2, "pressing")

    st.markdown('<div class="sec-title" style="margin-top:8px;">⚙️ Construção de Jogo</div>', unsafe_allow_html=True)
    c3, c4 = st.columns(2)

    with c3:
        prec_eq = df_c.groupby("Equipa")[["Prec. Passe Curto","Prec. Passe Médio","Prec. Passe Longo"]].mean().reset_index()
        prec_eq = prec_eq.sort_values("Prec. Passe Curto",ascending=False)
        fig3 = go.Figure()
        for nm, cor in [("Prec. Passe Curto",AZUL),("Prec. Passe Médio","#10B981"),("Prec. Passe Longo","#F97316")]:
            fig3.add_bar(x=prec_eq["Equipa"], y=prec_eq[nm],
                         name=nm.replace("Prec. Passe ",""), marker_color=cor, marker_line_width=0)
        fig3.update_layout(barmode="group", height=400, **T, xaxis_tickangle=-35,
                           legend=dict(orientation="h", y=1.08, font=dict(color=BLACK)))
        chart_card("📏 Precisão de Passe por Tipo e Equipa", fig3, "prec_eq")

    with c4:
        cond = df_c.groupby("Equipa")["Distância condução progressiva"].sum().reset_index().sort_values("Distância condução progressiva",ascending=True)
        fig4 = px.bar(cond, x="Distância condução progressiva", y="Equipa", orientation="h",
                      color="Distância condução progressiva",
                      color_continuous_scale=[[0,"#DBEAFE"],[1,AZUL]],
                      labels={"Distância condução progressiva":"Metros"})
        fig4.update_layout(coloraxis_showscale=False, height=400, **T)
        chart_card("🏃 Condução Progressiva por Equipa", fig4, "cond_eq")

    ppr = df_c.groupby("Equipa")["Passes progressivos recebidos"].sum().reset_index().sort_values("Passes progressivos recebidos",ascending=False)
    fig5 = px.bar(ppr, x="Equipa", y="Passes progressivos recebidos",
                  color="Passes progressivos recebidos",
                  color_continuous_scale=[[0,"#DBEAFE"],[1,AZUL]])
    fig5.update_layout(coloraxis_showscale=False, height=360, **T, xaxis_tickangle=-30)
    chart_card("🔼 Passes Progressivos Recebidos por Equipa", fig5, "ppr_eq")

    st.markdown('<div class="sec-title" style="margin-top:8px;">⚔️ Fase Ofensiva</div>', unsafe_allow_html=True)
    c5, c6 = st.columns(2)

    with c5:
        xg_eq = df_c.groupby("Equipa")[["xG","Golos"]].sum().reset_index()
        fig6 = go.Figure()
        fig6.add_bar(x=xg_eq["Equipa"], y=xg_eq["xG"], name="xG", marker_color="#BFDBFE", marker_line_width=0)
        fig6.add_scatter(x=xg_eq["Equipa"], y=xg_eq["Golos"], mode="markers+lines",
                         name="Golos Reais",
                         marker=dict(color=AZUL, size=10, symbol="circle",
                                     line=dict(color="#FFFFFF",width=2)),
                         line=dict(color=AZUL, width=2.5))
        fig6.update_layout(height=380, **T, xaxis_tickangle=-30,
                           legend=dict(orientation="h", y=1.08, font=dict(color=BLACK)))
        chart_card("🎯 xG vs Golos Reais por Equipa", fig6, "xg_eq")

    with c6:
        rem = df_c.groupby("Equipa")[["Remates Totais","Remates Enquadrados"]].sum().reset_index().sort_values("Remates Totais",ascending=False)
        fig7 = go.Figure()
        fig7.add_bar(x=rem["Equipa"], y=rem["Remates Totais"], name="Totais",
                     marker_color="#BFDBFE", marker_line_width=0)
        fig7.add_bar(x=rem["Equipa"], y=rem["Remates Enquadrados"], name="Enquadrados",
                     marker_color=AZUL, marker_line_width=0)
        fig7.update_layout(barmode="overlay", height=380, **T, xaxis_tickangle=-30,
                           legend=dict(orientation="h", y=1.08, font=dict(color=BLACK)))
        chart_card("🔫 Remates Totais vs Enquadrados", fig7, "remates_eq")

    toq = df_c.groupby("Equipa").agg(
        Total=("Toques Att 3rd","sum"),
        Media=("Toques Att 3rd","mean")
    ).reset_index().sort_values("Total",ascending=False)
    fig8 = go.Figure()
    fig8.add_bar(x=toq["Equipa"], y=toq["Total"], name="Total toques",
                 marker_color="#BFDBFE", marker_line_width=0)
    fig8.add_scatter(x=toq["Equipa"], y=toq["Media"].round(1), mode="markers",
                     name="Média/jogador",
                     marker=dict(color="#F97316", size=10, symbol="diamond",
                                 line=dict(color="#FFFFFF",width=2)),
                     yaxis="y2")
    fig8.update_layout(
        yaxis2=dict(overlaying="y", side="right", title="Média/jogador",
                    gridcolor="rgba(0,0,0,0)", color=BLACK, showgrid=False,
                    tickfont=dict(color=BLACK, family="Inter, sans-serif"),
                    title_font=dict(color=BLACK, family="Inter, sans-serif")),
        height=380, **T, xaxis_tickangle=-30,
        legend=dict(orientation="h", y=1.08, font=dict(color=BLACK)),
    )
    chart_card("👣 Toques no Terço Ofensivo por Equipa", fig8, "toques_att")

# ─────────────────────────────────────────────
#  FOOTER
# ─────────────────────────────────────────────
st.markdown("""
<div class="footer">
    ⚽ Premier League 2024–25 · Dashboard de Análise Estatística ·
    Construído com Streamlit & Plotly
</div>
""", unsafe_allow_html=True)