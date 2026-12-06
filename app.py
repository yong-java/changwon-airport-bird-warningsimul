import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
from datetime import date

st.set_page_config(
    page_title="MUAN Bird Strike Simulator",
    page_icon="🛫",
    layout="wide"
)

st.markdown("""
<style>
.stApp {
    background-color: #0b1424;
    color: white;
}
section[data-testid="stSidebar"] {
    background-color: #14243a;
}
h1, h2, h3, p, label {
    color: white !important;
}
.warning {
    background: #471c22;
    border: 1px solid #ff4b4b;
    padding: 18px;
    border-radius: 10px;
    color: white;
    font-size: 20px;
    font-weight: bold;
}
.metric {
    background: #172a42;
    padding: 18px;
    border-radius: 12px;
}
</style>
""", unsafe_allow_html=True)

st.title("🛫 MUAN BIRD STRIKE SIMULATOR")
st.caption("MUAN INTERNATIONAL AIRPORT | BAIKAL TEAL TRACKING SYSTEM")

st.sidebar.title("SIMULATION CONTROL")

season = st.sidebar.selectbox(
    "계절 선택",
    ["봄", "여름", "가을", "겨울"]
)

weather = st.sidebar.selectbox(
    "날씨 조건",
    ["맑음", "흐림", "비", "강풍"]
)

wind = st.sidebar.slider("풍속 (m/s)", 0, 20, 5)

temperature = st.sidebar.slider(
    "기온 (℃)", -20, 40, 10
)

altitude = st.sidebar.slider(
    "가창오리 시뮬레이션 고도 (m)",
    0, 3000, 500
)

st.sidebar.date_input("시뮬레이션 날짜", value=date.today())

st.sidebar.markdown("---")
st.sidebar.caption("※ 모든 초기 수치는 시연용 가상 데이터")

# 상단 정보
c1, c2, c3, c4 = st.columns(4)

c1.metric("공항", "무안공항")
c2.metric("추적 조류", "가창오리")
c3.metric("계절", season)
c4.metric("풍속", f"{wind} m/s")

st.markdown("---")

left, right = st.columns([2, 1])

with left:
    st.subheader("📡 FLIGHT & BIRD SIMULATION")

    x = np.linspace(0, 10, 50)

    bird_x = x
    bird_y = 5 + np.sin(x) * 1.2

    fig = go.Figure()

    fig.add_trace(go.Scatter(
        x=bird_x,
        y=bird_y,
        mode="lines+markers",
        name="Baikal Teal (가창오리)",
        line=dict(color="#36d6c5", width=3)
    ))

    fig.add_trace(go.Scatter(
        x=[0, 10],
        y=[2, 2],
        mode="lines",
        name="Aircraft (항공기)",
        line=dict(color="#ffb347", width=4)
    ))

    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="#0b1424",
        plot_bgcolor="#101f34",
        height=420,
        xaxis_title="시뮬레이션 좌표 (가상)",
        yaxis_title="시뮬레이션 좌표 (가상)",
        legend=dict(orientation="h")
    )

    st.plotly_chart(fig, use_container_width=True)

with right:
    st.subheader("⚠️ BIRD WARNING")

    st.markdown("""
    <div class="warning">
    BIRD WARNING<br>
    조류 이동 감지 시연
    </div>
    """, unsafe_allow_html=True)

    st.write("")
    st.write("**현재 환경 조건**")
    st.write(f"- 계절: {season}")
    st.write(f"- 날씨: {weather}")
    st.write(f"- 기온: {temperature}℃")
    st.write(f"- 풍속: {wind}m/s")
    st.write(f"- 조류 고도: {altitude}m")

    st.info("현재 경보는 실제 충돌 예측이 아닌 화면 시연용입니다.")

st.markdown("---")

st.subheader("📊 BAIKAL TEAL ALTITUDE")

heights = np.linspace(0, 3000, 30)
values = altitude + np.sin(heights / 300) * 100

chart = go.Figure()
chart.add_trace(go.Scatter(
    x=list(range(len(heights))),
    y=values,
    mode="lines",
    name="가상 고도 변화",
    line=dict(color="#36d6c5", width=3)
))

chart.update_layout(
    template="plotly_dark",
    height=300,
    xaxis_title="시뮬레이션 진행 단계",
    yaxis_title="고도 (m)"
)

st.plotly_chart(chart, use_container_width=True)

st.markdown("---")

st.subheader("🌏 ECOLOGICAL DATA ANALYSIS")

a, b, c = st.columns(3)

a.info("계절별 이동 패턴\n\n추후 실제 관측자료 연결")
b.info("먹이활동 및 중간 기착지\n\n추후 실제 위치자료 연결")
c.info("기후 및 날씨 영향\n\n추후 기상자료 연결")

st.caption(
    "MUAN BIRD STRIKE RESEARCH PROJECT | "
    "Illustrative simulation - Not verified accident reconstruction"
)
