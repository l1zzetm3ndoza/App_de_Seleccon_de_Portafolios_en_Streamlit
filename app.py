# ============================================================
#  PORTFOLIO OPTIMIZER PRO
#  Aplicación Interactiva de Selección de Portafolios
#  Finanzas Computacionales & Algorithmic Trading
# ============================================================

import streamlit as st
import yfinance as yf
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
from scipy.optimize import minimize
from scipy.stats import norm
import warnings
warnings.filterwarnings("ignore")

# ─────────────────────────────────────────────
#  CONFIGURACIÓN GLOBAL DE PÁGINA
# ─────────────────────────────────────────────
st.set_page_config(
    page_title="Portfolio Optimizer Pro",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ─────────────────────────────────────────────
#  CSS PERSONALIZADO  (tema oscuro académico)
# ─────────────────────────────────────────────
st.markdown("""
<style>
/* ── Fuente & fondo base ── */
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;700&family=Playfair+Display:wght@700&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

/* Fondo principal */
.stApp {
    background: linear-gradient(135deg, #0a0e1a 0%, #0d1b2a 50%, #0f2233 100%);
    color: #e8eaf0;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #0d1b2a 0%, #091523 100%);
    border-right: 1px solid #1e3a5f;
}
[data-testid="stSidebar"] * { color: #c8d8e8 !important; }

/* Título principal */
.main-title {
    font-family: 'Playfair Display', serif;
    font-size: 2.6rem;
    font-weight: 700;
    background: linear-gradient(90deg, #4fc3f7, #81d4fa, #b3e5fc);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    text-align: center;
    padding: 0.5rem 0 0.2rem 0;
    letter-spacing: 0.5px;
}

.subtitle {
    text-align: center;
    color: #7fb3d3;
    font-size: 0.95rem;
    margin-bottom: 1.5rem;
    letter-spacing: 1.5px;
    text-transform: uppercase;
}

/* Tarjetas de métricas */
.metric-card {
    background: linear-gradient(135deg, #0f2233, #1a3a5c);
    border: 1px solid #1e4a7a;
    border-radius: 12px;
    padding: 1.2rem 1.5rem;
    text-align: center;
    margin-bottom: 0.8rem;
    box-shadow: 0 4px 15px rgba(79, 195, 247, 0.08);
    transition: transform 0.2s ease;
}
.metric-card:hover { transform: translateY(-2px); }
.metric-card .label {
    font-size: 0.75rem;
    color: #7fb3d3;
    text-transform: uppercase;
    letter-spacing: 1px;
    margin-bottom: 0.4rem;
}
.metric-card .value {
    font-size: 1.6rem;
    font-weight: 700;
    color: #4fc3f7;
}
.metric-card .sub {
    font-size: 0.75rem;
    color: #5d8aa8;
    margin-top: 0.2rem;
}

/* Sección de perfil */
.perfil-card {
    border-radius: 14px;
    padding: 1.5rem;
    text-align: center;
    margin: 1rem 0;
    font-weight: 600;
    font-size: 1.1rem;
    letter-spacing: 0.5px;
}
.perfil-conservador  { background: linear-gradient(135deg,#0d3349,#155a7a); border:1px solid #1e7aaa; color:#81d4fa; }
.perfil-moderado     { background: linear-gradient(135deg,#1a2f0d,#2d5a1a); border:1px solid #4a8a2a; color:#aed581; }
.perfil-agresivo     { background: linear-gradient(135deg,#3d0d0d,#6b1a1a); border:1px solid #aa2a2a; color:#ef9a9a; }

/* Pestañas */
[data-testid="stTabs"] [data-baseweb="tab-list"] {
    background: #0d1b2a;
    border-radius: 10px;
    padding: 4px;
    gap: 4px;
}
[data-testid="stTabs"] [data-baseweb="tab"] {
    background: transparent;
    color: #7fb3d3 !important;
    border-radius: 8px;
    font-weight: 500;
    font-size: 0.85rem;
    padding: 0.5rem 1rem;
}
[data-testid="stTabs"] [aria-selected="true"] {
    background: linear-gradient(135deg, #1565c0, #0d47a1) !important;
    color: #ffffff !important;
}

/* Divisor personalizado */
.divider {
    height: 1px;
    background: linear-gradient(90deg, transparent, #1e4a7a, transparent);
    margin: 1.5rem 0;
}

/* Contenedores de sección */
.section-header {
    font-size: 1.15rem;
    font-weight: 600;
    color: #4fc3f7;
    border-left: 3px solid #4fc3f7;
    padding-left: 0.75rem;
    margin: 1.2rem 0 0.8rem 0;
}

/* Badges de estrategia */
.badge {
    display:inline-block;
    padding: 3px 10px;
    border-radius: 20px;
    font-size: 0.75rem;
    font-weight: 600;
    margin: 2px;
}
.badge-blue  { background:#1565c0; color:#e3f2fd; }
.badge-green { background:#2e7d32; color:#e8f5e9; }
.badge-gold  { background:#f57f17; color:#fff8e1; }

/* Botones */
.stButton > button {
    background: linear-gradient(135deg, #1565c0, #0d47a1);
    color: white;
    border: none;
    border-radius: 8px;
    padding: 0.5rem 2rem;
    font-weight: 600;
    font-size: 0.9rem;
    letter-spacing: 0.5px;
    transition: all 0.2s ease;
}
.stButton > button:hover {
    background: linear-gradient(135deg, #1976d2, #1565c0);
    box-shadow: 0 4px 15px rgba(21,101,192,0.4);
    transform: translateY(-1px);
}

/* Inputs y selectbox */
.stTextInput > div > div > input,
.stSelectbox > div > div > div {
    background: #0f2233 !important;
    border: 1px solid #1e4a7a !important;
    color: #c8d8e8 !important;
    border-radius: 8px !important;
}

/* Scrollbar */
::-webkit-scrollbar { width: 6px; }
::-webkit-scrollbar-track { background: #0a0e1a; }
::-webkit-scrollbar-thumb { background: #1e4a7a; border-radius: 3px; }

/* Expander */
[data-testid="stExpander"] {
    background: #0d1b2a;
    border: 1px solid #1e3a5f;
    border-radius: 10px;
}

/* Radio buttons */
.stRadio > div { gap: 0.5rem; }

/* Fondos de advertencia */
.stWarning { background: #1a2f0d !important; }
.stInfo    { background: #0d2233 !important; }
</style>
""", unsafe_allow_html=True)


# ─────────────────────────────────────────────
#  HEADER PRINCIPAL
# ─────────────────────────────────────────────
st.markdown('<div class="main-title">📊 Portfolio Optimizer Pro</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Administración de Inversiones · Frontera Eficiente · Backtest Cuantitativo</div>', unsafe_allow_html=True)
st.markdown('<div class="divider"></div>', unsafe_allow_html=True)


# ─────────────────────────────────────────────
#  SESSION STATE (persistencia entre tabs)
# ─────────────────────────────────────────────
if "perfil" not in st.session_state:
    st.session_state.perfil = None
if "score_total" not in st.session_state:
    st.session_state.score_total = 0
if "data" not in st.session_state:
    st.session_state.data = None
if "returns" not in st.session_state:
    st.session_state.returns = None
if "tickers" not in st.session_state:
    st.session_state.tickers = []
if "pesos_optimos" not in st.session_state:
    st.session_state.pesos_optimos = None
if "retorno_optimo" not in st.session_state:
    st.session_state.retorno_optimo = None
if "vol_optima" not in st.session_state:
    st.session_state.vol_optima = None


# ─────────────────────────────────────────────
#  SIDEBAR
# ─────────────────────────────────────────────
with st.sidebar:
    st.markdown("## 🎓 Acerca del Proyecto")
    st.markdown("""
    **Curso:** Finanzas Computacionales
    **Módulo:** Algorithmic Trading
    **Herramientas:** Python · Streamlit · yFinance · SciPy
    """)
    st.markdown('<div class="divider"></div>', unsafe_allow_html=True)

    st.markdown("### 📋 Metodología")
    st.markdown("""
    1. **Perfilamiento** de riesgo
    2. **Selección** de activos (Yahoo Finance)
    3. **Frontera Eficiente** de Markowitz
    4. **Asignación** óptima de activos
    5. **Backtest** con análisis técnico
    """)
    st.markdown('<div class="divider"></div>', unsafe_allow_html=True)

    st.markdown("### 📐 Técnicas Utilizadas")
    st.markdown("""
    - Optimización Media-Varianza
    - Simulación Monte Carlo
    - Value at Risk (VaR 95%)
    - Bandas de Bollinger
    - RSI (Relative Strength Index)
    - Cruce de Medias Móviles (EMA)
    """)

    st.markdown('<div class="divider"></div>', unsafe_allow_html=True)

    # Estado del perfil en sidebar
    if st.session_state.perfil:
        color_map = {"Conservador": "perfil-conservador", "Moderado": "perfil-moderado", "Agresivo": "perfil-agresivo"}
        emoji_map = {"Conservador": "🛡️", "Moderado": "⚖️", "Agresivo": "🚀"}
        p = st.session_state.perfil
        st.markdown(f'<div class="perfil-card {color_map[p]}">{emoji_map[p]} Perfil: {p}</div>', unsafe_allow_html=True)


# ═══════════════════════════════════════════════════
#  TABS PRINCIPALES
# ═══════════════════════════════════════════════════
tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "🧭 Perfilamiento",
    "📥 Selección de Activos",
    "🎯 Frontera Eficiente",
    "💼 Asignación de Activos",
    "📉 Backtest Técnico"
])


# ══════════════════════════════════════════════
#  TAB 1 ── PERFILAMIENTO DEL INVERSIONISTA
# ══════════════════════════════════════════════
with tab1:
    st.markdown('<div class="section-header">🧭 Perfilamiento del Inversionista</div>', unsafe_allow_html=True)
    st.markdown("""
    Responde el siguiente cuestionario para determinar tu **grado de aversión al riesgo**.
    El resultado definirá la composición óptima de tu portafolio.
    """)

    col_q, col_info = st.columns([2, 1])

    with col_q:
        st.markdown("---")

        q1 = st.radio(
            "**1.** ¿Cuánto tiempo planeas mantener tu inversión?",
            options=["Menos de 1 año (0 pts)", "1 a 3 años (2 pts)", "3 a 7 años (4 pts)", "Más de 7 años (6 pts)"],
            index=1
        )

        q2 = st.radio(
            "**2.** Si tu portafolio cayera un 20% en un mes, ¿qué harías?",
            options=[
                "Vendería todo inmediatamente (0 pts)",
                "Vendería una parte para reducir pérdidas (2 pts)",
                "No haría nada y esperaría la recuperación (4 pts)",
                "Compraría más activos aprovechando el precio bajo (6 pts)"
            ],
            index=1
        )

        q3 = st.radio(
            "**3.** ¿Cuál es tu principal objetivo de inversión?",
            options=[
                "Preservar mi capital a toda costa (0 pts)",
                "Obtener ingresos estables con algo de crecimiento (2 pts)",
                "Crecer el capital aceptando volatilidad moderada (4 pts)",
                "Maximizar rendimientos sin importar la volatilidad (6 pts)"
            ],
            index=1
        )

        q4 = st.radio(
            "**4.** ¿Qué porcentaje de tu patrimonio total representa esta inversión?",
            options=[
                "Más del 75% (0 pts)",
                "Entre 50% y 75% (2 pts)",
                "Entre 25% y 50% (4 pts)",
                "Menos del 25% (6 pts)"
            ],
            index=1
        )

        q5 = st.radio(
            "**5.** ¿Cuánta experiencia tienes invirtiendo en mercados financieros?",
            options=[
                "Ninguna, soy principiante (0 pts)",
                "Poca, he tenido alguna cuenta de inversión (1 pts)",
                "Moderada, conozco acciones y fondos (2 pts)",
                "Alta, manejo derivados, ETFs y estrategias avanzadas (3 pts)"
            ],
            index=1
        )

        q6 = st.radio(
            "**6.** ¿Cuál de estas frases describe mejor tu actitud hacia el riesgo?",
            options=[
                "Prefiero rendimientos bajos pero seguros (0 pts)",
                "Acepto cierta fluctuación por mejores rendimientos (1 pts)",
                "Estoy dispuesto a tolerar pérdidas temporales importantes (2 pts)",
                "El alto riesgo me parece emocionante si hay potencial de grandes ganancias (3 pts)"
            ],
            index=1
        )

        st.markdown("---")

        if st.button("🔍 Calcular mi Perfil de Riesgo", use_container_width=True):
            def extract_score(resp):
                import re
                match = re.search(r'\((\d+) pts\)', resp)
                return int(match.group(1)) if match else 0

            score = sum([extract_score(q) for q in [q1, q2, q3, q4, q5, q6]])
            st.session_state.score_total = score

            if score <= 10:
                st.session_state.perfil = "Conservador"
            elif score <= 20:
                st.session_state.perfil = "Moderado"
            else:
                st.session_state.perfil = "Agresivo"

    with col_info:
        st.markdown('<div class="section-header">📊 Escala de Perfiles</div>', unsafe_allow_html=True)

        st.markdown("""
        <div class="metric-card">
            <div class="label">🛡️ Conservador</div>
            <div class="value" style="font-size:1.1rem; color:#81d4fa;">0 – 10 pts</div>
            <div class="sub">Capital safety > rendimiento. Renta fija y activos de baja volatilidad.</div>
        </div>
        <div class="metric-card">
            <div class="label">⚖️ Moderado</div>
            <div class="value" style="font-size:1.1rem; color:#aed581;">11 – 20 pts</div>
            <div class="sub">Balance entre seguridad y crecimiento. Mix de renta fija y variable.</div>
        </div>
        <div class="metric-card">
            <div class="label">🚀 Agresivo</div>
            <div class="value" style="font-size:1.1rem; color:#ef9a9a;">21 – 30 pts</div>
            <div class="sub">Maximizar rendimiento. Alta exposición a renta variable y activos de riesgo.</div>
        </div>
        """, unsafe_allow_html=True)

        st.markdown('<div class="divider"></div>', unsafe_allow_html=True)

        if st.session_state.perfil:
            score = st.session_state.score_total
            p = st.session_state.perfil
            color_map = {"Conservador": "perfil-conservador", "Moderado": "perfil-moderado", "Agresivo": "perfil-agresivo"}
            emoji_map = {"Conservador": "🛡️", "Moderado": "⚖️", "Agresivo": "🚀"}
            desc_map = {
                "Conservador": "Tu perfil sugiere portafolios de **baja volatilidad** con énfasis en preservar capital. Se recomienda alta ponderación en activos defensivos.",
                "Moderado": "Tu perfil acepta **volatilidad media**. Un portafolio diversificado balanceado entre crecimiento y estabilidad es lo ideal.",
                "Agresivo": "Tu perfil busca **maximizar rendimientos**. Alta exposición a acciones de crecimiento con mayor tolerancia a fluctuaciones."
            }
            st.markdown(f'<div class="perfil-card {color_map[p]}">{emoji_map[p]} Tu perfil: <b>{p}</b><br><small>Puntaje: {score}/30</small></div>', unsafe_allow_html=True)
            st.info(desc_map[p])

            # Gauge chart
            fig_gauge = go.Figure(go.Indicator(
                mode="gauge+number",
                value=score,
                domain={'x': [0, 1], 'y': [0, 1]},
                gauge={
                    'axis': {'range': [0, 30], 'tickcolor': '#7fb3d3'},
                    'bar': {'color': '#4fc3f7'},
                    'steps': [
                        {'range': [0, 10],  'color': '#0d3349'},
                        {'range': [10, 20], 'color': '#1a2f0d'},
                        {'range': [20, 30], 'color': '#3d0d0d'}
                    ],
                    'threshold': {
                        'line': {'color': '#ffd700', 'width': 3},
                        'thickness': 0.8,
                        'value': score
                    }
                },
                number={'font': {'color': '#4fc3f7', 'size': 36}},
                title={'text': "Score de Riesgo", 'font': {'color': '#7fb3d3', 'size': 13}}
            ))
            fig_gauge.update_layout(
                paper_bgcolor='rgba(0,0,0,0)',
                plot_bgcolor='rgba(0,0,0,0)',
                height=220,
                margin=dict(t=40, b=10, l=20, r=20)
            )
            st.plotly_chart(fig_gauge, use_container_width=True)


# ══════════════════════════════════════════════
#  TAB 2 ── SELECCIÓN DE ACTIVOS
# ══════════════════════════════════════════════
with tab2:
    st.markdown('<div class="section-header">📥 Selección de Activos</div>', unsafe_allow_html=True)

    col_cfg, col_tip = st.columns([2, 1])
    with col_cfg:
        tickers_input = st.text_input(
            "🔎 Ingresa los tickers separados por coma (ej: AAPL, MSFT, AMZN, TSLA, GOOG)",
            value="AAPL, MSFT, AMZN, TSLA, NVDA"
        )
        col_p, col_i = st.columns(2)
        with col_p:
            periodo = st.selectbox("📅 Período histórico", ["1y", "2y", "3y", "5y"], index=1)
        with col_i:
            intervalo = st.selectbox("⏱️ Intervalo", ["1d", "1wk", "1mo"], index=0)

    with col_tip:
        st.markdown("""
        <div class="metric-card">
            <div class="label">💡 Ejemplos de tickers</div>
            <div class="sub" style="text-align:left; line-height:1.8">
            🇺🇸 <b>US:</b> AAPL, MSFT, GOOG, AMZN<br>
            🇲🇽 <b>MX:</b> WALMEX.MX, CEMEX.MX<br>
            📊 <b>ETFs:</b> SPY, QQQ, IWM<br>
            💰 <b>Crypto:</b> BTC-USD, ETH-USD
            </div>
        </div>
        """, unsafe_allow_html=True)

    if st.button("📥 Descargar Datos", use_container_width=True):
        tickers = [t.strip().upper() for t in tickers_input.split(",") if t.strip()]
        if len(tickers) < 2:
            st.warning("⚠️ Ingresa al menos 2 activos para construir un portafolio.")
        else:
            with st.spinner("Descargando datos de Yahoo Finance..."):
                try:
                    raw = yf.download(tickers, period=periodo, interval=intervalo, auto_adjust=True)["Close"]
                    raw = raw.dropna(how="all")
                    raw = raw.dropna(axis=1, how="any")
                    valid = [t for t in tickers if t in raw.columns]

                    if len(valid) < 2:
                        st.error("❌ No se encontraron suficientes datos. Verifica los tickers.")
                    else:
                        st.session_state.data    = raw[valid]
                        st.session_state.returns = raw[valid].pct_change().dropna()
                        st.session_state.tickers = valid
                        if len(valid) < len(tickers):
                            st.warning(f"⚠️ Tickers no encontrados: {set(tickers)-set(valid)}")
                        st.success(f"✅ Datos descargados correctamente para: {', '.join(valid)}")
                except Exception as e:
                    st.error(f"❌ Error al descargar datos: {e}")

    if st.session_state.data is not None:
        data_raw = st.session_state.data
        returns  = st.session_state.returns
        tickers  = st.session_state.tickers

        st.markdown('<div class="divider"></div>', unsafe_allow_html=True)
        st.markdown('<div class="section-header">📈 Precios Históricos Normalizados (Base 100)</div>', unsafe_allow_html=True)

        # Precios normalizados
        norm_data = (data_raw / data_raw.iloc[0]) * 100
        colors_palette = ['#4fc3f7','#aed581','#ef9a9a','#ffd54f','#ce93d8','#80cbc4','#ffcc02','#f48fb1']

        fig_price = go.Figure()
        for i, t in enumerate(tickers):
            fig_price.add_trace(go.Scatter(
                x=norm_data.index, y=norm_data[t],
                name=t, line=dict(color=colors_palette[i % len(colors_palette)], width=2)
            ))
        fig_price.update_layout(
            paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(13,27,42,0.6)',
            font=dict(color='#c8d8e8'), height=400,
            xaxis=dict(gridcolor='#1e3a5f', title='Fecha'),
            yaxis=dict(gridcolor='#1e3a5f', title='Precio Base 100'),
            legend=dict(bgcolor='rgba(0,0,0,0)', bordercolor='#1e3a5f'),
            margin=dict(t=20, b=40)
        )
        st.plotly_chart(fig_price, use_container_width=True)

        col_stats, col_corr = st.columns(2)

        with col_stats:
            st.markdown('<div class="section-header">📊 Estadísticas de Rendimientos</div>', unsafe_allow_html=True)
            stats = pd.DataFrame({
                "Retorno Anual (%)":   (returns.mean() * 252 * 100).round(2),
                "Volatilidad Anual (%)": (returns.std() * np.sqrt(252) * 100).round(2),
                "Sharpe (rf=0)":       ((returns.mean() * 252) / (returns.std() * np.sqrt(252))).round(3),
                "Máx Drawdown (%)":    (((data_raw / data_raw.cummax()) - 1).min() * 100).round(2)
            })
            st.dataframe(
                stats,
                use_container_width=True,
                column_config={
                    "Retorno Anual (%)":     st.column_config.NumberColumn(format="%.2f %%"),
                    "Volatilidad Anual (%)": st.column_config.NumberColumn(format="%.2f %%"),
                    "Sharpe (rf=0)":         st.column_config.NumberColumn(format="%.3f"),
                    "Máx Drawdown (%)":      st.column_config.NumberColumn(format="%.2f %%"),
                }
            )

        with col_corr:
            st.markdown('<div class="section-header">🔗 Matriz de Correlaciones</div>', unsafe_allow_html=True)
            corr = returns.corr().round(2)
            fig_corr = px.imshow(
                corr, text_auto=True, aspect="auto",
                color_continuous_scale='RdBu_r',
                zmin=-1, zmax=1
            )
            fig_corr.update_layout(
                paper_bgcolor='rgba(0,0,0,0)',
                plot_bgcolor='rgba(13,27,42,0.6)',
                font=dict(color='#c8d8e8'),
                height=300,
                margin=dict(t=10, b=10)
            )
            st.plotly_chart(fig_corr, use_container_width=True)

        # Distribución de rendimientos
        st.markdown('<div class="section-header">📉 Distribución de Rendimientos Diarios</div>', unsafe_allow_html=True)
        fig_dist = go.Figure()
        for i, t in enumerate(tickers):
            fig_dist.add_trace(go.Histogram(
                x=returns[t], name=t, opacity=0.65, nbinsx=60,
                marker_color=colors_palette[i % len(colors_palette)]
            ))
        fig_dist.update_layout(
            barmode='overlay',
            paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(13,27,42,0.6)',
            font=dict(color='#c8d8e8'), height=300,
            xaxis=dict(gridcolor='#1e3a5f', title='Rendimiento diario'),
            yaxis=dict(gridcolor='#1e3a5f', title='Frecuencia'),
            legend=dict(bgcolor='rgba(0,0,0,0)'),
            margin=dict(t=10, b=40)
        )
        st.plotly_chart(fig_dist, use_container_width=True)


# ══════════════════════════════════════════════
#  TAB 3 ── FRONTERA EFICIENTE
# ══════════════════════════════════════════════
with tab3:
    st.markdown('<div class="section-header">🎯 Frontera Eficiente de Markowitz</div>', unsafe_allow_html=True)

    if st.session_state.returns is None:
        st.info("ℹ️ Primero descarga los datos en la pestaña **📥 Selección de Activos**.")
    else:
        returns  = st.session_state.returns
        tickers  = st.session_state.tickers

        col_cfg2, col_run = st.columns([2, 1])
        with col_cfg2:
            n_sim = st.slider("🔢 Número de portafolios simulados (Monte Carlo)", 500, 5000, 2000, 500)
            rf    = st.number_input("📌 Tasa libre de riesgo anual (%)", value=4.5, step=0.5) / 100
        with col_run:
            st.markdown("""
            <div class="metric-card">
                <div class="label">📐 Metodología</div>
                <div class="sub" style="text-align:left; line-height:1.8">
                Simulamos <b>N portafolios aleatorios</b> y calculamos su retorno/volatilidad esperada.<br><br>
                Luego optimizamos con <b>scipy.minimize</b> para encontrar:<br>
                ✅ Máximo Sharpe Ratio<br>
                🛡️ Mínima Varianza Global
                </div>
            </div>
            """, unsafe_allow_html=True)

        if st.button("⚙️ Calcular Frontera Eficiente", use_container_width=True):
            with st.spinner("Simulando portafolios y optimizando..."):
                n  = len(tickers)
                mu = returns.mean().values * 252
                cov= returns.cov().values  * 252

                # ── Monte Carlo ──
                ret_sim, vol_sim, sharpe_sim, weights_sim = [], [], [], []
                np.random.seed(42)
                for _ in range(n_sim):
                    w = np.random.dirichlet(np.ones(n))
                    r = np.dot(w, mu)
                    v = np.sqrt(w @ cov @ w)
                    s = (r - rf) / v
                    ret_sim.append(r); vol_sim.append(v)
                    sharpe_sim.append(s); weights_sim.append(w)

                ret_sim    = np.array(ret_sim)
                vol_sim    = np.array(vol_sim)
                sharpe_sim = np.array(sharpe_sim)

                # ── Optimización: Máximo Sharpe ──
                def neg_sharpe(w):
                    r = np.dot(w, mu)
                    v = np.sqrt(w @ cov @ w)
                    return -(r - rf) / v

                constraints = {'type': 'eq', 'fun': lambda w: np.sum(w) - 1}
                bounds = tuple((0.0, 1.0) for _ in range(n))
                w0 = np.ones(n) / n

                res_sharpe = minimize(neg_sharpe, w0, method='SLSQP',
                                      bounds=bounds, constraints=constraints)
                w_sharpe = res_sharpe.x
                r_sharpe = np.dot(w_sharpe, mu)
                v_sharpe = np.sqrt(w_sharpe @ cov @ w_sharpe)
                s_sharpe = (r_sharpe - rf) / v_sharpe

                # ── Optimización: Mínima Varianza ──
                def portfolio_vol(w):
                    return np.sqrt(w @ cov @ w)

                res_minvol = minimize(portfolio_vol, w0, method='SLSQP',
                                      bounds=bounds, constraints=constraints)
                w_minvol = res_minvol.x
                r_minvol = np.dot(w_minvol, mu)
                v_minvol = np.sqrt(w_minvol @ cov @ w_minvol)

                # Guardar en session state
                st.session_state.pesos_optimos  = w_sharpe
                st.session_state.retorno_optimo = r_sharpe
                st.session_state.vol_optima     = v_sharpe
                st.session_state.w_minvol       = w_minvol
                st.session_state.r_minvol       = r_minvol
                st.session_state.v_minvol       = v_minvol
                st.session_state.mu             = mu
                st.session_state.cov            = cov

                # ── Gráfica Frontera ──
                fig_ef = go.Figure()

                # Nube de portafolios
                fig_ef.add_trace(go.Scatter(
                    x=vol_sim * 100, y=ret_sim * 100,
                    mode='markers',
                    marker=dict(
                        size=5, color=sharpe_sim, colorscale='Viridis',
                        showscale=True,
                        colorbar=dict(title='Sharpe Ratio', tickfont=dict(color='#c8d8e8')),
                        opacity=0.7
                    ),
                    name='Portafolios simulados',
                    text=[f"Sharpe: {s:.2f}" for s in sharpe_sim],
                    hovertemplate='Vol: %{x:.1f}%<br>Ret: %{y:.1f}%<br>%{text}<extra></extra>'
                ))

                # Punto Máximo Sharpe
                fig_ef.add_trace(go.Scatter(
                    x=[v_sharpe * 100], y=[r_sharpe * 100],
                    mode='markers+text',
                    marker=dict(size=18, color='#ffd700', symbol='star', line=dict(color='white', width=2)),
                    name=f'⭐ Máx Sharpe ({s_sharpe:.2f})',
                    text=['Máx Sharpe'], textposition='top right',
                    textfont=dict(color='#ffd700', size=11)
                ))

                # Punto Mínima Varianza
                fig_ef.add_trace(go.Scatter(
                    x=[v_minvol * 100], y=[r_minvol * 100],
                    mode='markers+text',
                    marker=dict(size=14, color='#4fc3f7', symbol='diamond', line=dict(color='white', width=2)),
                    name=f'💎 Mín Varianza',
                    text=['Mín Var'], textposition='top right',
                    textfont=dict(color='#4fc3f7', size=11)
                ))

                fig_ef.update_layout(
                    paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(13,27,42,0.6)',
                    font=dict(color='#c8d8e8'), height=500,
                    xaxis=dict(gridcolor='#1e3a5f', title='Volatilidad Anualizada (%)'),
                    yaxis=dict(gridcolor='#1e3a5f', title='Retorno Esperado Anualizado (%)'),
                    legend=dict(bgcolor='rgba(0,0,0,0)', bordercolor='#1e3a5f', font=dict(size=11)),
                    title=dict(text='Frontera Eficiente · Universo de Portafolios', font=dict(color='#7fb3d3')),
                    margin=dict(t=50, b=50)
                )
                st.plotly_chart(fig_ef, use_container_width=True)

                # ── Comparativo de carteras ──
                st.markdown('<div class="section-header">📊 Portafolios Clave</div>', unsafe_allow_html=True)
                c1, c2, c3 = st.columns(3)

                def fmt_metric(label, value, sub=""):
                    return f"""
                    <div class="metric-card">
                        <div class="label">{label}</div>
                        <div class="value">{value}</div>
                        <div class="sub">{sub}</div>
                    </div>"""

                with c1:
                    st.markdown("**⭐ Máximo Sharpe Ratio**")
                    st.markdown(fmt_metric("Retorno Esperado", f"{r_sharpe*100:.2f}%", "Anualizado"), unsafe_allow_html=True)
                    st.markdown(fmt_metric("Volatilidad", f"{v_sharpe*100:.2f}%", "Anualizada"), unsafe_allow_html=True)
                    st.markdown(fmt_metric("Sharpe Ratio", f"{s_sharpe:.3f}", f"rf = {rf*100:.1f}%"), unsafe_allow_html=True)

                with c2:
                    st.markdown("**💎 Mínima Varianza**")
                    st.markdown(fmt_metric("Retorno Esperado", f"{r_minvol*100:.2f}%", "Anualizado"), unsafe_allow_html=True)
                    st.markdown(fmt_metric("Volatilidad", f"{v_minvol*100:.2f}%", "Anualizada"), unsafe_allow_html=True)
                    s_mv = (r_minvol - rf) / v_minvol
                    st.markdown(fmt_metric("Sharpe Ratio", f"{s_mv:.3f}", f"rf = {rf*100:.1f}%"), unsafe_allow_html=True)

                with c3:
                    st.markdown("**📊 Portafolio Equi-Ponderado**")
                    w_eq = np.ones(n) / n
                    r_eq = np.dot(w_eq, mu)
                    v_eq = np.sqrt(w_eq @ cov @ w_eq)
                    s_eq = (r_eq - rf) / v_eq
                    st.markdown(fmt_metric("Retorno Esperado", f"{r_eq*100:.2f}%", "Anualizado"), unsafe_allow_html=True)
                    st.markdown(fmt_metric("Volatilidad", f"{v_eq*100:.2f}%", "Anualizada"), unsafe_allow_html=True)
                    st.markdown(fmt_metric("Sharpe Ratio", f"{s_eq:.3f}", f"rf = {rf*100:.1f}%"), unsafe_allow_html=True)

                # ── Pesos Máximo Sharpe ──
                st.markdown('<div class="section-header">⚖️ Pesos · Portafolio Máximo Sharpe</div>', unsafe_allow_html=True)
                df_pesos = pd.DataFrame({
                    "Activo": tickers,
                    "Peso (%)": (w_sharpe * 100).round(2),
                    "Retorno Esp. (%)": (mu * 100).round(2),
                    "Volatilidad (%)": (np.sqrt(np.diag(cov)) * 100).round(2)
                }).sort_values("Peso (%)", ascending=False)
                st.dataframe(df_pesos.set_index("Activo"), use_container_width=True)


# ══════════════════════════════════════════════
#  TAB 4 ── ASIGNACIÓN DE ACTIVOS
# ══════════════════════════════════════════════
with tab4:
    st.markdown('<div class="section-header">💼 Asignación de Activos y Análisis de Riesgo</div>', unsafe_allow_html=True)

    if st.session_state.pesos_optimos is None:
        st.info("ℹ️ Primero calcula la **Frontera Eficiente** en la pestaña anterior.")
    elif st.session_state.perfil is None:
        st.info("ℹ️ Primero completa el **Perfilamiento** en la primera pestaña.")
    else:
        tickers = st.session_state.tickers
        mu      = st.session_state.mu
        cov     = st.session_state.cov
        w_sharpe  = st.session_state.pesos_optimos
        w_minvol  = st.session_state.w_minvol
        perfil    = st.session_state.perfil
        returns   = st.session_state.returns

        # ── Ajuste de pesos según perfil ──
        alpha_map = {"Conservador": 0.2, "Moderado": 0.6, "Agresivo": 1.0}
        alpha = alpha_map[perfil]
        n     = len(tickers)
        w_eq  = np.ones(n) / n

        # Blend: Conservador → más peso mínima varianza; Agresivo → más máx Sharpe
        w_perfil = (1 - alpha) * w_minvol + alpha * w_sharpe
        w_perfil = np.maximum(w_perfil, 0)
        w_perfil = w_perfil / w_perfil.sum()

        r_perfil = np.dot(w_perfil, mu)
        v_perfil = np.sqrt(w_perfil @ cov @ w_perfil)
        s_perfil = (r_perfil - st.session_state.get("rf", 0.045)) / v_perfil

        # VaR
        inversion = st.number_input("💵 Monto de inversión (USD)", value=10_000, step=1_000, min_value=100)
        ret_port_series = (st.session_state.returns @ w_perfil)

        VaR_95  = -np.percentile(ret_port_series, 5)  * inversion
        VaR_99  = -np.percentile(ret_port_series, 1)  * inversion
        CVaR_95 = -ret_port_series[ret_port_series <= -VaR_95/inversion].mean() * inversion

        color_map2 = {"Conservador": "#81d4fa", "Moderado": "#aed581", "Agresivo": "#ef9a9a"}
        emoji_map  = {"Conservador": "🛡️", "Moderado": "⚖️", "Agresivo": "🚀"}
        p_color = color_map2[perfil]

        clase_css = {"Conservador": "perfil-conservador", "Moderado": "perfil-moderado", "Agresivo": "perfil-agresivo"}[perfil]
        st.markdown(f'<div class="perfil-card {clase_css}">', unsafe_allow_html=True)

        desc = {
            "Conservador": f"Portafolio optimizado para **baja volatilidad** · Mayor peso en activos defensivos (blend {int((1-alpha)*100)}% Min-Var + {int(alpha*100)}% Max-Sharpe)",
            "Moderado":    f"Portafolio **balanceado** · Mix equilibrado (blend {int((1-alpha)*100)}% Min-Var + {int(alpha*100)}% Max-Sharpe)",
            "Agresivo":    f"Portafolio orientado a **máximo rendimiento** (blend {int((1-alpha)*100)}% Min-Var + {int(alpha*100)}% Max-Sharpe)"
        }
        st.info(f"{emoji_map[perfil]} **Perfil {perfil}** · {desc[perfil]}")

        # ── Métricas ──
        st.markdown('<div class="section-header">📊 Métricas del Portafolio Personalizado</div>', unsafe_allow_html=True)
        c1, c2, c3, c4 = st.columns(4)
        metrics = [
            (c1, "Retorno Esperado", f"{r_perfil*100:.2f}%", "Anualizado"),
            (c2, "Volatilidad", f"{v_perfil*100:.2f}%", "Anualizada"),
            (c3, "Sharpe Ratio", f"{s_perfil:.3f}", "Mayor es mejor"),
            (c4, "VaR 95% (1 día)", f"${VaR_95:,.0f}", f"Sobre ${inversion:,}")
        ]
        for col, lbl, val, sub in metrics:
            with col:
                st.markdown(f"""
                <div class="metric-card">
                    <div class="label">{lbl}</div>
                    <div class="value">{val}</div>
                    <div class="sub">{sub}</div>
                </div>""", unsafe_allow_html=True)

        c5, c6 = st.columns(2)
        with c5:
            st.markdown(f"""
            <div class="metric-card">
                <div class="label">VaR 99% (1 día)</div>
                <div class="value">${VaR_99:,.0f}</div>
                <div class="sub">Pérdida máxima esperada al 99% confianza</div>
            </div>""", unsafe_allow_html=True)
        with c6:
            st.markdown(f"""
            <div class="metric-card">
                <div class="label">CVaR 95% — Expected Shortfall</div>
                <div class="value">${CVaR_95:,.0f}</div>
                <div class="sub">Pérdida promedio más allá del VaR 95%</div>
            </div>""", unsafe_allow_html=True)

        st.markdown('<div class="divider"></div>', unsafe_allow_html=True)

        col_pie, col_bar = st.columns(2)

        with col_pie:
            st.markdown('<div class="section-header">🥧 Composición del Portafolio</div>', unsafe_allow_html=True)
            colors_pal = ['#4fc3f7','#aed581','#ef9a9a','#ffd54f','#ce93d8','#80cbc4','#ffcc02','#f48fb1']
            fig_pie = go.Figure(go.Pie(
                labels=tickers,
                values=(w_perfil * 100).round(2),
                hole=0.45,
                marker=dict(colors=colors_pal[:len(tickers)], line=dict(color='#0a0e1a', width=2)),
                textfont=dict(color='white', size=12),
                hovertemplate='%{label}<br>Peso: %{value:.2f}%<extra></extra>'
            ))
            fig_pie.update_layout(
                paper_bgcolor='rgba(0,0,0,0)',
                font=dict(color='#c8d8e8'),
                height=350,
                legend=dict(bgcolor='rgba(0,0,0,0)', font=dict(size=11)),
                annotations=[dict(text=f'Perfil<br><b>{perfil}</b>', x=0.5, y=0.5,
                                  font=dict(size=13, color=p_color), showarrow=False)],
                margin=dict(t=10, b=10)
            )
            st.plotly_chart(fig_pie, use_container_width=True)

        with col_bar:
            st.markdown('<div class="section-header">📏 Pesos por Activo</div>', unsafe_allow_html=True)
            df_w = pd.DataFrame({"Activo": tickers, "Peso (%)": (w_perfil * 100).round(2)}).sort_values("Peso (%)", ascending=True)
            fig_bar = go.Figure(go.Bar(
                x=df_w["Peso (%)"], y=df_w["Activo"],
                orientation='h',
                marker=dict(
                    color=df_w["Peso (%)"],
                    colorscale='Blues',
                    line=dict(color='#4fc3f7', width=0.5)
                ),
                text=[f"{v:.1f}%" for v in df_w["Peso (%)"]],
                textposition='outside',
                textfont=dict(color='#c8d8e8')
            ))
            fig_bar.update_layout(
                paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(13,27,42,0.6)',
                font=dict(color='#c8d8e8'), height=350,
                xaxis=dict(gridcolor='#1e3a5f', title='Peso (%)'),
                yaxis=dict(gridcolor='#1e3a5f'),
                margin=dict(t=10, b=40, l=60, r=60)
            )
            st.plotly_chart(fig_bar, use_container_width=True)

        # ── Tabla de asignación ──
        st.markdown('<div class="section-header">📋 Tabla Detallada de Asignación</div>', unsafe_allow_html=True)
        df_asig = pd.DataFrame({
            "Activo": tickers,
            "Peso (%)": (w_perfil * 100).round(2),
            "Monto Asignado ($)": (w_perfil * inversion).round(2),
            "Retorno Esp. (%)": (mu * 100).round(2),
            "Volatilidad (%)": (np.sqrt(np.diag(cov)) * 100).round(2),
            "Contribución Riesgo (%)": (w_perfil * np.sqrt(np.diag(cov)) / v_perfil * 100).round(2)
        }).sort_values("Peso (%)", ascending=False)
        st.dataframe(df_asig.set_index("Activo"), use_container_width=True)

        # ── Distribución del portafolio ──
        st.markdown('<div class="section-header">📉 Distribución de Rendimientos del Portafolio</div>', unsafe_allow_html=True)
        ret_port = (returns @ w_perfil)
        fig_ret = go.Figure()
        fig_ret.add_trace(go.Histogram(
            x=ret_port * 100, nbinsx=60, name='Rendimientos',
            marker_color='#4fc3f7', opacity=0.7
        ))
        # Líneas VaR
        for var_val, var_label, c in [
            (-VaR_95/inversion*100, 'VaR 95%', '#ffd700'),
            (-VaR_99/inversion*100, 'VaR 99%', '#ef9a9a')
        ]:
            fig_ret.add_vline(x=var_val, line_dash='dash', line_color=c,
                              annotation_text=var_label, annotation_font_color=c)
        fig_ret.update_layout(
            paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(13,27,42,0.6)',
            font=dict(color='#c8d8e8'), height=300,
            xaxis=dict(gridcolor='#1e3a5f', title='Rendimiento diario (%)'),
            yaxis=dict(gridcolor='#1e3a5f', title='Frecuencia'),
            margin=dict(t=20, b=40)
        )
        st.plotly_chart(fig_ret, use_container_width=True)


# ══════════════════════════════════════════════
#  TAB 5 ── BACKTEST CON ANÁLISIS TÉCNICO
# ══════════════════════════════════════════════
with tab5:
    st.markdown('<div class="section-header">📉 Backtest con Análisis Técnico</div>', unsafe_allow_html=True)

    if st.session_state.data is None:
        st.info("ℹ️ Primero descarga los datos en la pestaña **📥 Selección de Activos**.")
    else:
        data_raw = st.session_state.data
        tickers  = st.session_state.tickers

        col_bt1, col_bt2 = st.columns([1, 2])
        with col_bt1:
            ticker_bt = st.selectbox("📌 Selecciona el activo a analizar", tickers)
            estrategia = st.selectbox("🧮 Estrategia de análisis técnico", [
                "Bandas de Bollinger",
                "RSI (Relative Strength Index)",
                "Cruce de Medias Móviles (EMA)"
            ])

            if estrategia == "Bandas de Bollinger":
                bb_window = st.slider("Ventana de la media móvil", 10, 50, 20)
                bb_std    = st.slider("Desviaciones estándar", 1.0, 3.0, 2.0, 0.5)
            elif estrategia == "RSI (Relative Strength Index)":
                rsi_window  = st.slider("Período RSI", 5, 30, 14)
                rsi_buy     = st.slider("Umbral compra (sobreventa)", 20, 45, 30)
                rsi_sell    = st.slider("Umbral venta (sobrecompra)", 55, 85, 70)
            elif estrategia == "Cruce de Medias Móviles (EMA)":
                ema_corta = st.slider("EMA corta (períodos)", 5, 30, 10)
                ema_larga = st.slider("EMA larga (períodos)", 20, 100, 50)

            capital_bt = st.number_input("💰 Capital inicial ($)", value=10_000, step=1_000, min_value=100)

        with col_bt2:
            st.markdown("""
            <div class="metric-card" style="text-align:left">
                <div class="label">🎓 Metodología de Backtesting</div>
                <div class="sub" style="line-height:2">
                <b>Bandas de Bollinger:</b> Compra cuando el precio toca la banda inferior (sobreventa); vende cuando toca la banda superior (sobrecompra).<br>
                <b>RSI:</b> Oscilador de momentum. Compra cuando RSI < umbral bajo; vende cuando RSI > umbral alto.<br>
                <b>EMA Crossover:</b> Compra cuando la EMA corta cruza hacia arriba la EMA larga (<i>Golden Cross</i>); vende en el cruce descendente (<i>Death Cross</i>).
                </div>
            </div>
            """, unsafe_allow_html=True)

        if st.button("▶️ Ejecutar Backtest", use_container_width=True):
            data = data_raw[[ticker_bt]].copy()
            data.columns = ['Close']
            data = data.dropna()

            # ──── Calcular señales según estrategia ────
            if estrategia == "Bandas de Bollinger":
                data['MA']    = data['Close'].rolling(bb_window).mean()
                data['STD']   = data['Close'].rolling(bb_window).std()
                data['Upper'] = data['MA'] + bb_std * data['STD']
                data['Lower'] = data['MA'] - bb_std * data['STD']
                data['Buy']   = (data['Close'] < data['Lower']).astype(int)
                data['Sell']  = (data['Close'] > data['Upper']).astype(int)
                indicador_label = "Bandas de Bollinger"

            elif estrategia == "RSI (Relative Strength Index)":
                delta  = data['Close'].diff()
                gain   = delta.clip(lower=0)
                loss   = -delta.clip(upper=0)
                avg_g  = gain.rolling(rsi_window).mean()
                avg_l  = loss.rolling(rsi_window).mean()
                rs     = avg_g / (avg_l + 1e-10)
                data['RSI'] = 100 - (100 / (1 + rs))
                data['Buy']  = (data['RSI'] < rsi_buy).astype(int)
                data['Sell'] = (data['RSI'] > rsi_sell).astype(int)
                indicador_label = f"RSI({rsi_window})"

            elif estrategia == "Cruce de Medias Móviles (EMA)":
                data['EMA_c'] = data['Close'].ewm(span=ema_corta).mean()
                data['EMA_l'] = data['Close'].ewm(span=ema_larga).mean()
                data['Signal'] = (data['EMA_c'] > data['EMA_l']).astype(int)
                data['Buy']    = ((data['Signal'] == 1) & (data['Signal'].shift(1) == 0)).astype(int)
                data['Sell']   = ((data['Signal'] == 0) & (data['Signal'].shift(1) == 1)).astype(int)
                indicador_label = f"EMA({ema_corta}/{ema_larga})"

            data = data.dropna()

            # ──── Simular portafolio ────
            saldos = pd.DataFrame(index=data.index)
            saldos['Pos'] = data['Buy'] - data['Sell']
            saldos['Pos'] = saldos['Pos'].clip(lower=0)

            portfolio = pd.DataFrame(index=data.index)
            portfolio['Posiciones'] = saldos['Pos'] * data['Close']
            pos_diff = saldos['Pos'].diff().fillna(0)
            costos   = pos_diff * data['Close'] * 1.001
            portfolio['Cash']    = capital_bt - costos.cumsum()
            portfolio['Total']   = portfolio['Cash'] + portfolio['Posiciones']
            portfolio['Returns'] = portfolio['Total'].pct_change()
            portfolio['Base100'] = (1 + portfolio['Returns'].fillna(0)).cumprod() * 100

            # Buy & Hold benchmark
            bh = (data['Close'] / data['Close'].iloc[0]) * 100

            # ──── Métricas de backtest ────
            ret_total  = (portfolio['Total'].iloc[-1] - capital_bt) / capital_bt
            ret_bh     = (data['Close'].iloc[-1] - data['Close'].iloc[0]) / data['Close'].iloc[0]
            volatilidad = portfolio['Returns'].std() * np.sqrt(252)
            max_dd     = ((portfolio['Total'] / portfolio['Total'].cummax()) - 1).min()
            n_trades   = int(data['Buy'].sum() + data['Sell'].sum())
            sharpe_bt  = (portfolio['Returns'].mean() * 252) / (portfolio['Returns'].std() * np.sqrt(252) + 1e-10)

            # ──── Gráfica subplots ────
            rows = 3
            if estrategia == "Bandas de Bollinger":
                fig_bt = make_subplots(rows=3, cols=1, shared_xaxes=True,
                    row_heights=[0.5, 0.15, 0.35], vertical_spacing=0.04,
                    subplot_titles=[f"{ticker_bt} · {indicador_label}", "Posición", "Desempeño vs Buy & Hold"])
            elif estrategia == "RSI (Relative Strength Index)":
                fig_bt = make_subplots(rows=3, cols=1, shared_xaxes=True,
                    row_heights=[0.4, 0.25, 0.35], vertical_spacing=0.04,
                    subplot_titles=[f"{ticker_bt} · Precio", f"RSI({rsi_window})", "Desempeño vs Buy & Hold"])
            else:
                fig_bt = make_subplots(rows=3, cols=1, shared_xaxes=True,
                    row_heights=[0.45, 0.2, 0.35], vertical_spacing=0.04,
                    subplot_titles=[f"{ticker_bt} · EMA Crossover", "Posición", "Desempeño vs Buy & Hold"])

            # Fila 1: Precio + indicador
            fig_bt.add_trace(go.Scatter(x=data.index, y=data['Close'],
                line=dict(color='#c8d8e8', width=1.5), name='Precio'), row=1, col=1)

            if estrategia == "Bandas de Bollinger":
                fig_bt.add_trace(go.Scatter(x=data.index, y=data['MA'],
                    line=dict(color='#4fc3f7', width=1, dash='dot'), name='MA'), row=1, col=1)
                fig_bt.add_trace(go.Scatter(x=data.index, y=data['Upper'],
                    line=dict(color='#ef9a9a', width=1), name='Banda Sup'), row=1, col=1)
                fig_bt.add_trace(go.Scatter(x=data.index, y=data['Lower'],
                    line=dict(color='#aed581', width=1), name='Banda Inf',
                    fill='tonexty', fillcolor='rgba(100,150,80,0.08)'), row=1, col=1)
                # Señales buy/sell en el precio
                buys  = data[data['Buy'] == 1]
                sells = data[data['Sell'] == 1]
                fig_bt.add_trace(go.Scatter(x=buys.index, y=buys['Close'],
                    mode='markers', marker=dict(color='#aed581', size=8, symbol='triangle-up'),
                    name='Compra'), row=1, col=1)
                fig_bt.add_trace(go.Scatter(x=sells.index, y=sells['Close'],
                    mode='markers', marker=dict(color='#ef9a9a', size=8, symbol='triangle-down'),
                    name='Venta'), row=1, col=1)
                # Posición
                fig_bt.add_trace(go.Scatter(x=saldos.index, y=saldos['Pos'],
                    fill='tozeroy', line=dict(color='#4fc3f7'), fillcolor='rgba(79,195,247,0.2)',
                    name='Posición'), row=2, col=1)

            elif estrategia == "RSI (Relative Strength Index)":
                buys  = data[data['Buy'] == 1]
                sells = data[data['Sell'] == 1]
                fig_bt.add_trace(go.Scatter(x=buys.index, y=buys['Close'],
                    mode='markers', marker=dict(color='#aed581', size=8, symbol='triangle-up'),
                    name='Compra'), row=1, col=1)
                fig_bt.add_trace(go.Scatter(x=sells.index, y=sells['Close'],
                    mode='markers', marker=dict(color='#ef9a9a', size=8, symbol='triangle-down'),
                    name='Venta'), row=1, col=1)
                # RSI
                fig_bt.add_trace(go.Scatter(x=data.index, y=data['RSI'],
                    line=dict(color='#ce93d8', width=1.5), name='RSI'), row=2, col=1)
                fig_bt.add_hline(y=rsi_buy,  line_dash='dash', line_color='#aed581', row=2, col=1)
                fig_bt.add_hline(y=rsi_sell, line_dash='dash', line_color='#ef9a9a', row=2, col=1)

            elif estrategia == "Cruce de Medias Móviles (EMA)":
                fig_bt.add_trace(go.Scatter(x=data.index, y=data['EMA_c'],
                    line=dict(color='#aed581', width=1.5), name=f'EMA {ema_corta}'), row=1, col=1)
                fig_bt.add_trace(go.Scatter(x=data.index, y=data['EMA_l'],
                    line=dict(color='#ef9a9a', width=1.5), name=f'EMA {ema_larga}'), row=1, col=1)
                buys  = data[data['Buy'] == 1]
                sells = data[data['Sell'] == 1]
                fig_bt.add_trace(go.Scatter(x=buys.index, y=buys['Close'],
                    mode='markers', marker=dict(color='#aed581', size=10, symbol='triangle-up'),
                    name='Golden Cross'), row=1, col=1)
                fig_bt.add_trace(go.Scatter(x=sells.index, y=sells['Close'],
                    mode='markers', marker=dict(color='#ef9a9a', size=10, symbol='triangle-down'),
                    name='Death Cross'), row=1, col=1)
                fig_bt.add_trace(go.Scatter(x=data.index, y=data['Signal'],
                    fill='tozeroy', line=dict(color='#4fc3f7'), fillcolor='rgba(79,195,247,0.2)',
                    name='Señal'), row=2, col=1)

            # Fila 3: desempeño
            fig_bt.add_trace(go.Scatter(x=portfolio.index, y=portfolio['Base100'],
                line=dict(color='#4fc3f7', width=2), name='Estrategia'), row=3, col=1)
            fig_bt.add_trace(go.Scatter(x=bh.index, y=bh,
                line=dict(color='#ffd700', width=1.5, dash='dot'), name='Buy & Hold'), row=3, col=1)
            fig_bt.add_hline(y=100, line_dash='dash', line_color='#5d8aa8', row=3, col=1)

            fig_bt.update_layout(
                height=750,
                paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(13,27,42,0.6)',
                font=dict(color='#c8d8e8'),
                xaxis3=dict(title='Fecha'),
                legend=dict(bgcolor='rgba(0,0,0,0)', bordercolor='#1e3a5f', font=dict(size=10)),
                margin=dict(t=40, b=40)
            )
            for i in range(1, 4):
                fig_bt.update_xaxes(gridcolor='#1e3a5f', row=i, col=1)
                fig_bt.update_yaxes(gridcolor='#1e3a5f', row=i, col=1)

            st.plotly_chart(fig_bt, use_container_width=True)

            # ──── Métricas de backtest ────
            st.markdown('<div class="section-header">📊 Resumen del Backtest</div>', unsafe_allow_html=True)
            mc1, mc2, mc3 = st.columns(3)
            with mc1:
                color_ret = "#aed581" if ret_total >= 0 else "#ef9a9a"
                color_bh  = "#aed581" if ret_bh >= 0 else "#ef9a9a"
                st.markdown(f"""
                <div class="metric-card">
                    <div class="label">Retorno Total · Estrategia</div>
                    <div class="value" style="color:{color_ret}">{ret_total*100:+.2f}%</div>
                    <div class="sub">Capital final: ${capital_bt*(1+ret_total):,.0f}</div>
                </div>
                <div class="metric-card">
                    <div class="label">Retorno Total · Buy & Hold</div>
                    <div class="value" style="color:{color_bh}">{ret_bh*100:+.2f}%</div>
                    <div class="sub">Benchmark pasivo</div>
                </div>""", unsafe_allow_html=True)
            with mc2:
                st.markdown(f"""
                <div class="metric-card">
                    <div class="label">Sharpe Ratio</div>
                    <div class="value">{sharpe_bt:.3f}</div>
                    <div class="sub">Rendimiento ajustado por riesgo</div>
                </div>
                <div class="metric-card">
                    <div class="label">Volatilidad Anual</div>
                    <div class="value">{volatilidad*100:.2f}%</div>
                    <div class="sub">Desviación estándar de rendimientos</div>
                </div>""", unsafe_allow_html=True)
            with mc3:
                st.markdown(f"""
                <div class="metric-card">
                    <div class="label">Máximo Drawdown</div>
                    <div class="value" style="color:#ef9a9a">{max_dd*100:.2f}%</div>
                    <div class="sub">Peor caída desde el máximo</div>
                </div>
                <div class="metric-card">
                    <div class="label">Nº de Operaciones</div>
                    <div class="value">{n_trades}</div>
                    <div class="sub">Señales generadas en el período</div>
                </div>""", unsafe_allow_html=True)

            # Alpha vs Benchmark
            alpha_exc = ret_total - ret_bh
            color_alpha = "#aed581" if alpha_exc >= 0 else "#ef9a9a"
            st.markdown(f"""
            <div class="metric-card" style="margin-top:0.5rem">
                <div class="label">🏆 Alpha vs Buy & Hold</div>
                <div class="value" style="color:{color_alpha}">{alpha_exc*100:+.2f}%</div>
                <div class="sub">Rendimiento excedente de la estrategia activa frente al benchmark pasivo</div>
            </div>""", unsafe_allow_html=True)

        # ── Nota metodológica ──
        with st.expander("📚 Nota Metodológica — Análisis Técnico como herramienta actuarial"):
            st.markdown("""
            ### ¿Por qué análisis técnico?

            Desde la perspectiva de la **Ciencia de Datos y la Actuaría**, las reglas de análisis técnico son funciones de decisión cerradas (deterministas) derivadas de la distribución histórica de precios. Su utilidad radica en:

            1. **Bandas de Bollinger** — Basadas en la distribución Normal: asumen que el precio oscila dentro de ±2σ alrededor de su media móvil. Una ruptura fuera de las bandas es estadísticamente *improbable* (≈5% bajo normalidad), lo que genera una señal contrarian.

            2. **RSI** — Oscilador de momentum normalizado entre 0-100. Mide la relación entre ganancias y pérdidas promedio en una ventana. Valores extremos (<30 o >70) señalan condiciones de reversión a la media.

            3. **Cruce de EMAs** — Filtro de tendencia. Las medias exponenciales dan más peso a observaciones recientes, capturando cambios de régimen en la tendencia. El Golden Cross / Death Cross son señales de cambio de tendencia estructural.

            > **Limitación importante:** El análisis técnico asume que patrones históricos se repiten. No garantiza rendimientos futuros. El backtest presentado asume costos de transacción de 0.1% por operación y no considera slippage ni liquidez.
            """)


# ──────────────────────────────────────────────
#  FOOTER
# ──────────────────────────────────────────────
st.markdown('<div class="divider"></div>', unsafe_allow_html=True)
st.markdown("""
<div style="text-align:center; color:#3d6080; font-size:0.8rem; padding: 0.5rem 0 1rem 0;">
    Portfolio Optimizer Pro · Finanzas Computacionales & Algorithmic Trading · 2026<br>
    Construido con Python · Streamlit · yFinance · SciPy · Plotly
</div>
""", unsafe_allow_html=True)
