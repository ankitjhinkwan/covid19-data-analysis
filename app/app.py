"""
🦠 COVID-19 DATA ANALYZER — BLOODY RED EDITION 🦠
Virus Particles + ECG + Red Fog + Pulsing Alert Cards
Author: Ankit Jinkwan
Portfolio: https://ankitjhinkwan.github.io/portfolio/
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
import os, warnings
warnings.filterwarnings('ignore')

st.set_page_config(
    page_title="🦠 COVID-19 Analyzer",
    page_icon="🦠",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ── ALL 4 EFFECTS CSS + JS ────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;700;900&family=Share+Tech+Mono&family=Rajdhani:wght@600;700&display=swap');

/* ── BASE ── */
.stApp {
    background-color: #030008 !important;
    background-image: radial-gradient(ellipse at center, #0d0010 0%, #030008 100%);
    overflow-x: hidden;
}
h1,h2,h3 {
    font-family: 'Orbitron', monospace !important;
    color: #cc0000 !important;
    text-shadow: 0 0 15px #cc0000, 0 0 30px #8b0000 !important;
    letter-spacing: 3px !important;
}

/* ── EFFECT 1: VIRUS PARTICLES ── */
#virusCanvas {
    position: fixed;
    top: 0; left: 0;
    width: 100%; height: 100%;
    pointer-events: none;
    z-index: 0;
    opacity: 0.35;
}

/* ── EFFECT 2: RED FOG/MIST ── */
.fog-layer {
    position: fixed;
    bottom: 0; left: 0;
    width: 100%; height: 300px;
    background: linear-gradient(to top,
        rgba(139,0,0,0.15) 0%,
        rgba(80,0,0,0.08) 50%,
        transparent 100%);
    pointer-events: none;
    z-index: 1;
    animation: fog-breathe 6s ease-in-out infinite;
}
.fog-layer2 {
    position: fixed;
    top: 0; left: 0;
    width: 100%; height: 200px;
    background: linear-gradient(to bottom,
        rgba(100,0,0,0.12) 0%,
        rgba(60,0,0,0.06) 50%,
        transparent 100%);
    pointer-events: none;
    z-index: 1;
    animation: fog-breathe 8s ease-in-out infinite reverse;
}
@keyframes fog-breathe {
    0%,100% { opacity: 0.6; transform: scaleX(1); }
    50%      { opacity: 1.0; transform: scaleX(1.05); }
}

/* ── EFFECT 3: ECG HEARTBEAT ── */
.ecg-container {
    width: 100%;
    height: 60px;
    overflow: hidden;
    position: relative;
    margin: 5px 0;
}
.ecg-line {
    position: absolute;
    top: 50%;
    left: 0;
    width: 200%;
    height: 2px;
    background: transparent;
    animation: ecg-scroll 3s linear infinite;
}
svg.ecg-svg {
    width: 100%; height: 60px;
    overflow: visible;
}
.ecg-path {
    fill: none;
    stroke: #ff0000;
    stroke-width: 2;
    filter: drop-shadow(0 0 4px #ff0000) drop-shadow(0 0 8px #8b0000);
    animation: ecg-draw 3s linear infinite;
    stroke-dasharray: 1000;
    stroke-dashoffset: 1000;
}
@keyframes ecg-draw {
    0%   { stroke-dashoffset: 1000; opacity: 1; }
    80%  { stroke-dashoffset: 0;    opacity: 1; }
    100% { stroke-dashoffset: 0;    opacity: 0; }
}

/* ── EFFECT 4: PULSING ALERT CARDS ── */
.alert-card {
    background: linear-gradient(135deg, #0a0000 0%, #150005 100%);
    border: 1px solid #8b0000;
    border-radius: 8px;
    padding: 18px;
    text-align: center;
    position: relative;
    overflow: hidden;
    animation: alert-pulse 2.5s ease-in-out infinite;
    margin-bottom: 10px;
}
@keyframes alert-pulse {
    0%,100% {
        box-shadow: 0 0 8px rgba(139,0,0,0.4), 0 0 16px rgba(80,0,0,0.2), inset 0 0 8px rgba(139,0,0,0.05);
        border-color: #8b0000;
    }
    50% {
        box-shadow: 0 0 20px rgba(255,0,0,0.7), 0 0 40px rgba(139,0,0,0.4), inset 0 0 15px rgba(255,0,0,0.1);
        border-color: #ff0000;
    }
}
.alert-card::after {
    content: '';
    position: absolute;
    top: -50%; left: -50%;
    width: 200%; height: 200%;
    background: radial-gradient(circle, rgba(255,0,0,0.04) 0%, transparent 70%);
    animation: card-rotate 4s linear infinite;
}
@keyframes card-rotate {
    from { transform: rotate(0deg); }
    to   { transform: rotate(360deg); }
}
.alert-card::before {
    content: '';
    position: absolute;
    top: 0; left: -100%;
    width: 100%; height: 1px;
    background: linear-gradient(90deg, transparent, #ff0000, transparent);
    animation: card-scan 2.5s linear infinite;
}
@keyframes card-scan {
    0%   { left: -100%; }
    100% { left: 200%; }
}
.card-value {
    font-family: 'Orbitron', monospace;
    font-size: 1.9rem;
    font-weight: 900;
    color: #ff0000;
    text-shadow: 0 0 15px #ff0000, 0 0 30px #8b0000;
    letter-spacing: 2px;
    position: relative; z-index: 2;
}
.card-label {
    font-family: 'Share Tech Mono', monospace;
    font-size: 0.58rem;
    color: #aa3333;
    letter-spacing: 3px;
    margin-top: 5px;
    text-transform: uppercase;
    position: relative; z-index: 2;
}
.card-icon { font-size: 1.4rem; margin-bottom: 5px; position: relative; z-index: 2; }

/* ── GREEN / ORANGE VARIANTS ── */
.green-card { border-color: #006400 !important; animation: green-pulse 2.5s ease-in-out infinite !important; }
.green-card .card-value { color: #00cc44 !important; text-shadow: 0 0 15px #00cc44 !important; }
@keyframes green-pulse {
    0%,100% { box-shadow: 0 0 8px rgba(0,100,0,0.4); border-color: #006400; }
    50%      { box-shadow: 0 0 20px rgba(0,204,68,0.6); border-color: #00cc44; }
}
.orange-card { border-color: #8b4500 !important; animation: orange-pulse 2.5s ease-in-out infinite !important; }
.orange-card .card-value { color: #ff8800 !important; text-shadow: 0 0 15px #ff8800 !important; }
@keyframes orange-pulse {
    0%,100% { box-shadow: 0 0 8px rgba(139,69,0,0.4); border-color: #8b4500; }
    50%      { box-shadow: 0 0 20px rgba(255,136,0,0.6); border-color: #ff8800; }
}
.purple-card { border-color: #4b0082 !important; animation: purple-pulse 2.5s ease-in-out infinite !important; }
.purple-card .card-value { color: #cc44ff !important; text-shadow: 0 0 15px #cc44ff !important; }
@keyframes purple-pulse {
    0%,100% { box-shadow: 0 0 8px rgba(75,0,130,0.4); border-color: #4b0082; }
    50%      { box-shadow: 0 0 20px rgba(204,68,255,0.6); border-color: #cc44ff; }
}

/* ── DIVIDER ── */
.bio-divider {
    border: none; height: 1px;
    background: linear-gradient(90deg, transparent, #8b0000, #ff0000, #8b0000, transparent);
    margin: 20px 0;
    box-shadow: 0 0 10px #cc0000;
    animation: div-pulse 3s ease-in-out infinite;
}
@keyframes div-pulse {
    0%,100% { box-shadow: 0 0 8px #8b0000; opacity: 0.8; }
    50%      { box-shadow: 0 0 20px #ff0000; opacity: 1; }
}

/* ── MAIN TITLE ── */
.bio-title {
    font-family: 'Orbitron', monospace;
    font-size: 2.6rem;
    font-weight: 900;
    text-align: center;
    color: #ff0000;
    text-shadow: 0 0 20px #ff0000, 0 0 40px #8b0000, 0 0 60px #4d0000;
    letter-spacing: 6px;
    animation: title-breathe 3s ease-in-out infinite;
    padding: 10px 0;
}
@keyframes title-breathe {
    0%,100% { text-shadow: 0 0 20px #ff0000, 0 0 40px #8b0000; }
    50%      { text-shadow: 0 0 30px #ff0000, 0 0 60px #cc0000, 0 0 80px #8b0000; }
}
.bio-sub {
    font-family: 'Share Tech Mono', monospace;
    color: #880000;
    text-align: center;
    font-size: 0.75rem;
    letter-spacing: 5px;
    margin-bottom: 5px;
}

/* ── SECTION LABEL ── */
.sec-label {
    font-family: 'Share Tech Mono', monospace;
    font-size: 0.6rem;
    color: #880000;
    letter-spacing: 5px;
    opacity: 0.9;
    margin-bottom: -5px;
}

/* ── SIDEBAR ── */
div[data-testid="stSidebarContent"] {
    background: #060003 !important;
    border-right: 1px solid #2d0000;
}
</style>

<!-- VIRUS CANVAS -->
<canvas id="virusCanvas"></canvas>

<!-- FOG LAYERS -->
<div class="fog-layer"></div>
<div class="fog-layer2"></div>

<script>
// ── VIRUS PARTICLE ANIMATION ──────────────────────────────
const canvas = document.getElementById('virusCanvas');
const ctx    = canvas.getContext('2d');

function resize() {
    canvas.width  = window.innerWidth;
    canvas.height = window.innerHeight;
}
resize();
window.addEventListener('resize', resize);

class Virus {
    constructor() { this.reset(); }
    reset() {
        this.x    = Math.random() * canvas.width;
        this.y    = Math.random() * canvas.height;
        this.r    = Math.random() * 12 + 4;
        this.vx   = (Math.random() - 0.5) * 0.4;
        this.vy   = (Math.random() - 0.5) * 0.4;
        this.rot  = Math.random() * Math.PI * 2;
        this.rotV = (Math.random() - 0.5) * 0.02;
        this.spikes = Math.floor(Math.random() * 4) + 6;
        this.alpha = Math.random() * 0.5 + 0.2;
        this.col  = Math.random() > 0.6 ? '#cc0000' : Math.random() > 0.5 ? '#8b0000' : '#ff4444';
    }
    draw() {
        ctx.save();
        ctx.translate(this.x, this.y);
        ctx.rotate(this.rot);
        ctx.globalAlpha = this.alpha;

        // Body
        ctx.beginPath();
        ctx.arc(0, 0, this.r, 0, Math.PI * 2);
        ctx.fillStyle = this.col;
        ctx.fill();
        ctx.strokeStyle = '#ff0000';
        ctx.lineWidth = 0.5;
        ctx.stroke();

        // Spikes
        for (let i = 0; i < this.spikes; i++) {
            const angle = (i / this.spikes) * Math.PI * 2;
            const sx = Math.cos(angle) * (this.r + 4);
            const sy = Math.sin(angle) * (this.r + 4);
            ctx.beginPath();
            ctx.arc(sx, sy, 2, 0, Math.PI * 2);
            ctx.fillStyle = '#ff2222';
            ctx.fill();
            ctx.beginPath();
            ctx.moveTo(Math.cos(angle) * this.r, Math.sin(angle) * this.r);
            ctx.lineTo(sx, sy);
            ctx.strokeStyle = '#cc0000';
            ctx.lineWidth = 1;
            ctx.stroke();
        }

        // Inner dot
        ctx.beginPath();
        ctx.arc(0, 0, this.r * 0.3, 0, Math.PI * 2);
        ctx.fillStyle = 'rgba(255,100,100,0.6)';
        ctx.fill();

        ctx.restore();
    }
    update() {
        this.x   += this.vx;
        this.y   += this.vy;
        this.rot += this.rotV;
        if (this.x < -20 || this.x > canvas.width + 20 ||
            this.y < -20 || this.y > canvas.height + 20) {
            this.reset();
            this.x = Math.random() * canvas.width;
            this.y = Math.random() * canvas.height;
        }
    }
}

const viruses = Array.from({length: 35}, () => new Virus());

function animate() {
    ctx.clearRect(0, 0, canvas.width, canvas.height);
    viruses.forEach(v => { v.update(); v.draw(); });
    requestAnimationFrame(animate);
}
animate();
</script>
""", unsafe_allow_html=True)

# ── PLOTLY BLOOD TEMPLATE ─────────────────────────────────
BLOOD = dict(layout=go.Layout(
    paper_bgcolor='#080003',
    plot_bgcolor='#0a0005',
    font=dict(color='#aa3333', family='Share Tech Mono'),
    title_font=dict(color='#cc0000', size=13, family='Orbitron'),
    xaxis=dict(gridcolor='rgba(139,0,0,0.15)', linecolor='rgba(200,0,0,0.3)',
               tickfont=dict(color='rgba(180,60,60,0.8)')),
    yaxis=dict(gridcolor='rgba(139,0,0,0.15)', linecolor='rgba(200,0,0,0.3)',
               tickfont=dict(color='rgba(180,60,60,0.8)')),
    legend=dict(bgcolor='rgba(5,0,2,0.8)', bordercolor='rgba(139,0,0,0.4)',
                font=dict(color='#aa3333')),
    colorway=['#ff0000','#00cc44','#ff8800','#cc44ff','#ff4444','#884400'],
))
RED_SCALE = [[0,'#030008'],[0.25,'#2d0000'],[0.6,'#8b0000'],[1,'#ff0000']]

# ── LOAD DATA ─────────────────────────────────────────────
@st.cache_data
def load_data():
    base = os.path.dirname(__file__)
    df = pd.read_csv(os.path.join(base, '..', 'data', 'covid_data.csv'))
    df['Date'] = pd.to_datetime(df['Date'])
    return df

df = load_data()

# ── TITLE + ECG ───────────────────────────────────────────
st.markdown('<div class="bio-title">🦠 COVID-19 DATA ANALYZER 🦠</div>', unsafe_allow_html=True)
st.markdown('<div class="bio-sub">[ PANDEMIC INTELLIGENCE SYSTEM ] — ANKIT JINKWAN</div>', unsafe_allow_html=True)

# ECG heartbeat line
ecg_path = "M0,30 L20,30 L30,30 L35,5 L40,55 L45,20 L50,30 L70,30 L80,30 L85,8 L90,52 L95,22 L100,30 L130,30 L135,5 L140,55 L145,20 L150,30 L200,30 L205,8 L210,52 L215,22 L220,30 L280,30 L285,5 L290,55 L295,20 L300,30 L400,30 L405,8 L410,52 L415,22 L420,30 L500,30"
st.markdown(f"""
<div class="ecg-container">
    <svg class="ecg-svg" viewBox="0 0 500 60" preserveAspectRatio="none">
        <path class="ecg-path" d="{ecg_path}"/>
        <path d="{ecg_path}" fill="none" stroke="rgba(139,0,0,0.3)" stroke-width="1"/>
    </svg>
</div>
""", unsafe_allow_html=True)

st.markdown('<hr class="bio-divider">', unsafe_allow_html=True)

# ── SIDEBAR ───────────────────────────────────────────────
st.sidebar.markdown('<p style="font-family:Orbitron;color:#cc0000;font-size:0.85rem;letter-spacing:4px;text-shadow:0 0 8px #cc0000">⚙ FILTERS</p>', unsafe_allow_html=True)

countries  = st.sidebar.multiselect("COUNTRY", sorted(df['Country'].unique()), default=sorted(df['Country'].unique()))
continents = st.sidebar.multiselect("CONTINENT", sorted(df['Continent'].unique()), default=sorted(df['Continent'].unique()))
years      = st.sidebar.multiselect("YEAR", sorted(df['Year'].unique()), default=sorted(df['Year'].unique()))
metric     = st.sidebar.selectbox("PRIMARY METRIC", ["NewCases","NewDeaths","NewRecoveries","ActiveCases","VaccinationRate"])

fdf = df[
    (df['Country'].isin(countries)) &
    (df['Continent'].isin(continents)) &
    (df['Year'].isin(years))
]

if len(fdf) == 0:
    st.warning("⚠️ No data matches filters.")
    st.stop()

total_cases  = fdf['NewCases'].sum()
total_deaths = fdf['NewDeaths'].sum()
total_recov  = fdf['NewRecoveries'].sum()
avg_vax      = fdf['VaccinationRate'].mean()
avg_cfr      = fdf['CFR'].mean()

st.sidebar.markdown('<hr class="bio-divider">', unsafe_allow_html=True)
st.sidebar.markdown(f'''
<div style="background:#060003;border:1px solid #2d0000;padding:12px;font-family:Share Tech Mono;color:#880000;font-size:0.72rem;line-height:1.9;border-radius:4px;box-shadow:0 0 10px rgba(100,0,0,0.3)">
&gt; RECORDS: {len(fdf)}<br>
&gt; COUNTRIES: {fdf["Country"].nunique()}<br>
&gt; TOTAL CASES: {total_cases:,.0f}<br>
&gt; TOTAL DEATHS: {total_deaths:,.0f}<br>
&gt; STATUS: <span style="color:#ff0000;animation:alert-pulse 1s infinite">⚠ CRITICAL</span>
</div>
''', unsafe_allow_html=True)

# ── KPI CARDS ─────────────────────────────────────────────
k1,k2,k3,k4,k5 = st.columns(5)
for col, icon, val, label, cls in [
    (k1,"🦠", f"{total_cases/1e6:.1f}M",  "TOTAL CASES",   ""),
    (k2,"💀", f"{total_deaths/1e3:.0f}K",  "TOTAL DEATHS",  ""),
    (k3,"💚", f"{total_recov/1e6:.1f}M",   "RECOVERIES",    "green-card"),
    (k4,"💉", f"{avg_vax:.1f}%",           "AVG VAX RATE",  "orange-card"),
    (k5,"📊", f"{avg_cfr:.2f}%",           "AVG CFR",       "purple-card"),
]:
    col.markdown(f'<div class="alert-card {cls}"><div class="card-icon">{icon}</div><div class="card-value">{val}</div><div class="card-label">{label}</div></div>', unsafe_allow_html=True)

st.markdown('<hr class="bio-divider">', unsafe_allow_html=True)

# ── ROW 1: Global Trend + Country Bar ────────────────────
st.markdown('<p class="sec-label">// GLOBAL SPREAD ANALYSIS //</p>', unsafe_allow_html=True)
r1c1, r1c2 = st.columns([2,1])

with r1c1:
    st.markdown("### 📈 Global Cases Over Time")
    global_trend = fdf.groupby('Date').agg(
        Cases=('NewCases','sum'), Deaths=('NewDeaths','sum'), Recoveries=('NewRecoveries','sum')
    ).reset_index()
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=global_trend['Date'], y=global_trend['Cases'],
                             name='Cases', fill='tozeroy',
                             fillcolor='rgba(139,0,0,0.25)', line=dict(color='#ff0000', width=2)))
    fig.add_trace(go.Scatter(x=global_trend['Date'], y=global_trend['Deaths'],
                             name='Deaths', fill='tozeroy',
                             fillcolor='rgba(50,0,0,0.4)', line=dict(color='#8b0000', width=2)))
    fig.add_trace(go.Scatter(x=global_trend['Date'], y=global_trend['Recoveries'],
                             name='Recoveries', line=dict(color='#00cc44', width=1.5, dash='dot')))
    fig.update_layout(template=BLOOD, height=340,
                      margin=dict(l=5,r=5,t=30,b=5),
                      legend=dict(orientation='h', y=1.1),
                      xaxis_title='Date', yaxis_title='Count')
    st.plotly_chart(fig, use_container_width=True)

with r1c2:
    st.markdown("### 🌍 Top 10 Countries")
    top10 = fdf.groupby('Country')[metric].sum().nlargest(10).sort_values(ascending=True).reset_index()
    fig = px.bar(top10, x=metric, y='Country', orientation='h',
                 color=metric, color_continuous_scale=RED_SCALE, text=metric)
    fig.update_traces(texttemplate='%{text:,.0f}', textposition='outside',
                      textfont=dict(color='#ff0000', size=9), marker_line_width=0)
    fig.update_layout(template=BLOOD, height=340, showlegend=False,
                      coloraxis_showscale=False,
                      margin=dict(l=5,r=60,t=30,b=5))
    st.plotly_chart(fig, use_container_width=True)

st.markdown('<hr class="bio-divider">', unsafe_allow_html=True)

# ── ROW 2: Continent Breakdown + Vaccination ──────────────
st.markdown('<p class="sec-label">// CONTINENTAL DAMAGE //</p>', unsafe_allow_html=True)
r2c1, r2c2, r2c3 = st.columns(3)

with r2c1:
    st.markdown("### 🌐 Cases by Continent")
    cont = fdf.groupby('Continent')['NewCases'].sum().reset_index()
    fig = go.Figure(go.Pie(
        values=cont['NewCases'], labels=cont['Continent'], hole=0.55,
        marker=dict(colors=['#ff0000','#8b0000','#cc2200','#ff4444','#660000','#aa1111'],
                    line=dict(color='#030008', width=3)),
        textfont=dict(color='white', family='Share Tech Mono', size=9)
    ))
    fig.add_annotation(text="CASES<br>GLOBAL", x=0.5, y=0.5,
                       showarrow=False, font=dict(size=11, color='#ff0000', family='Orbitron'))
    fig.update_layout(template=BLOOD, height=300,
                      margin=dict(l=5,r=5,t=30,b=30),
                      legend=dict(orientation='h', y=-0.2, font=dict(size=8)))
    st.plotly_chart(fig, use_container_width=True)

with r2c2:
    st.markdown("### 💉 Vaccination vs CFR")
    scatter = fdf.groupby('Country').agg(
        VaxRate=('VaccinationRate','mean'),
        CFR=('CFR','mean'),
        Cases=('NewCases','sum')
    ).reset_index().round(2)
    fig = px.scatter(scatter, x='VaxRate', y='CFR', size='Cases',
                     color='CFR', text='Country',
                     color_continuous_scale=RED_SCALE, size_max=45)
    fig.update_traces(textfont=dict(color='white', size=7),
                      textposition='top center',
                      marker=dict(line=dict(width=1, color='rgba(200,0,0,0.4)'), opacity=0.85))
    fig.update_layout(template=BLOOD, height=300,
                      coloraxis_showscale=False,
                      margin=dict(l=5,r=5,t=30,b=5),
                      xaxis_title='Vaccination Rate (%)', yaxis_title='CFR (%)')
    st.plotly_chart(fig, use_container_width=True)

with r2c3:
    st.markdown("### 📊 CFR by Country")
    cfr_data = fdf.groupby('Country')['CFR'].mean().nlargest(10).sort_values(ascending=True).reset_index()
    fig = px.bar(cfr_data, x='CFR', y='Country', orientation='h',
                 color='CFR', color_continuous_scale=RED_SCALE, text='CFR')
    fig.update_traces(texttemplate='%{text:.2f}%', textposition='outside',
                      textfont=dict(color='#ff0000', size=9), marker_line_width=0)
    fig.update_layout(template=BLOOD, height=300, showlegend=False,
                      coloraxis_showscale=False, margin=dict(l=5,r=60,t=30,b=5))
    st.plotly_chart(fig, use_container_width=True)

st.markdown('<hr class="bio-divider">', unsafe_allow_html=True)

# ── ROW 3: Heatmap + Year Comparison ─────────────────────
st.markdown('<p class="sec-label">// TEMPORAL SPREAD PATTERN //</p>', unsafe_allow_html=True)
r3c1, r3c2 = st.columns(2)

with r3c1:
    st.markdown("### 🔥 Country × Year Heatmap")
    pivot = fdf.pivot_table(values='NewCases', index='Country',
                             columns='Year', aggfunc='sum').fillna(0)
    pivot_m = (pivot / 1e6).round(2)
    fig = go.Figure(go.Heatmap(
        z=pivot_m.values, x=pivot_m.columns, y=pivot_m.index,
        colorscale=[[0,'#030008'],[0.3,'#2d0000'],[0.6,'#8b0000'],[1,'#ff0000']],
        text=pivot_m.values.round(1),
        texttemplate='%{text}M',
        textfont=dict(size=8, color='white'),
        hovertemplate='Country: %{y}<br>Year: %{x}<br>Cases: %{z}M<extra></extra>'
    ))
    fig.update_layout(template=BLOOD, height=380,
                      margin=dict(l=5,r=5,t=30,b=5),
                      xaxis=dict(tickfont=dict(size=10)),
                      yaxis=dict(tickfont=dict(size=8)))
    st.plotly_chart(fig, use_container_width=True)

with r3c2:
    st.markdown("### 📅 Year-over-Year Comparison")
    yoy = fdf.groupby('Year').agg(
        Cases=('NewCases','sum'),
        Deaths=('NewDeaths','sum'),
        Recoveries=('NewRecoveries','sum')
    ).reset_index()
    fig = go.Figure()
    for col, color, dash in [('Cases','#ff0000','solid'),('Deaths','#8b0000','dot'),('Recoveries','#00cc44','dash')]:
        fig.add_trace(go.Bar(name=col, x=yoy['Year'], y=yoy[col],
                             marker_color=color, marker_line_width=0, opacity=0.85))
    fig.update_layout(template=BLOOD, height=380, barmode='group',
                      margin=dict(l=5,r=5,t=30,b=5),
                      legend=dict(orientation='h', y=1.1))
    st.plotly_chart(fig, use_container_width=True)

st.markdown('<hr class="bio-divider">', unsafe_allow_html=True)

# ── ROW 4: Cases/Million + Vax Timeline ──────────────────
st.markdown('<p class="sec-label">// IMPACT SEVERITY //</p>', unsafe_allow_html=True)
r4c1, r4c2 = st.columns(2)

with r4c1:
    st.markdown("### 💀 Cases per Million by Country")
    cpm = fdf.groupby('Country')['CasesPerMillion'].max().nlargest(12).sort_values(ascending=True).reset_index()
    fig = px.bar(cpm, x='CasesPerMillion', y='Country', orientation='h',
                 color='CasesPerMillion', color_continuous_scale=RED_SCALE, text='CasesPerMillion')
    fig.update_traces(texttemplate='%{text:,.0f}', textposition='outside',
                      textfont=dict(color='#ff0000', size=9), marker_line_width=0)
    fig.update_layout(template=BLOOD, height=360, showlegend=False,
                      coloraxis_showscale=False, margin=dict(l=5,r=80,t=30,b=5))
    st.plotly_chart(fig, use_container_width=True)

with r4c2:
    st.markdown("### 💉 Vaccination Rate Over Time")
    vax = fdf.groupby(['Date','Continent'])['VaccinationRate'].mean().reset_index()
    cont_colors = {
        'North America':'#ff0000','Europe':'#ff4444','Asia':'#cc0000',
        'South America':'#8b0000','Africa':'#ff8888','Oceania':'#ff2222'
    }
    fig = px.line(vax, x='Date', y='VaccinationRate', color='Continent',
                  color_discrete_map=cont_colors, line_shape='spline')
    fig.update_traces(line_width=2)
    fig.update_layout(template=BLOOD, height=360,
                      margin=dict(l=5,r=5,t=30,b=5),
                      yaxis_title='Vaccination Rate (%)',
                      legend=dict(orientation='h', y=1.1, font=dict(size=8)))
    st.plotly_chart(fig, use_container_width=True)

st.markdown('<hr class="bio-divider">', unsafe_allow_html=True)

# ── DATA TABLE ────────────────────────────────────────────
st.markdown('<p class="sec-label">// RAW DATA FEED //</p>', unsafe_allow_html=True)
st.markdown("### 🖥️ Live Data Terminal")
cs, cn = st.columns([3,1])
with cs: search = st.text_input("SEARCH", placeholder="search country, continent, year...", label_visibility='collapsed')
with cn: n_rows = st.selectbox("ROWS", [10,25,50], label_visibility='collapsed')

display = fdf.copy()
if search:
    mask = display.apply(lambda r: r.astype(str).str.contains(search, case=False).any(), axis=1)
    display = display[mask]

st.dataframe(
    display[['Country','Continent','Date','NewCases','NewDeaths','NewRecoveries',
             'VaccinationRate','CFR','CasesPerMillion']].head(n_rows),
    use_container_width=True, hide_index=True
)

# ── FOOTER ────────────────────────────────────────────────
st.markdown('<hr class="bio-divider">', unsafe_allow_html=True)
st.markdown("""
<div style='text-align:center;font-family:Share Tech Mono;color:rgba(180,40,40,0.5);font-size:0.72rem;letter-spacing:3px;padding:10px'>
    [ PANDEMIC SYSTEM: ONLINE ] ■ BUILT BY
    <a href='https://ankitjhinkwan.github.io/portfolio/' style='color:#cc0000;text-decoration:none'>ANKIT JINKWAN</a>
    ■ <a href='https://www.linkedin.com/in/ankit-jinkwan-a16882288/' style='color:#8b0000;text-decoration:none'>LINKEDIN</a>
    ■ [ STAY SAFE ]
</div>
""", unsafe_allow_html=True)
