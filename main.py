import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go

# 1. CONFIGURACIÓN DE PÁGINA
st.set_page_config(page_title="DataCorp Elite Dashboard", layout="wide")

# Estilo visual
st.markdown("""
    <style>
    .stApp { background-color: #161b22; color: #e6edf3; }
    h1 { color: #58a6ff; text-align: center; font-weight: bold; }
    .stMetric { 
        background-color: #0d1117; 
        border-radius: 10px; 
        border: 1px solid #30363d;
    }
    </style>
    """, unsafe_allow_html=True)

st.markdown("<h1>📊 DATACORP: MONITOREO MUNDIAL DETALLADO</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; color: #8b949e;'>Analista Principal: Mildreth Gonzales Borda</p>", unsafe_allow_html=True)

# 2. KPIs
k1, k2, k3, k4 = st.columns(4)
k1.metric("🌐 Tráfico Global", "542 TB", "+15%")
k2.metric("📦 Nodos Activos", "3.200", "OPTIMAL")
k3.metric("⚠️ Alertas L5", "2", "-50%", delta_color="normal")
k4.metric("💻 Servidor CPU", "64%", "ESTABLE")

st.divider()

# --- G25: EL MAPA CON TROFEO Y PAÍSES QUE NO COMPRAN ---
st.subheader("🗺️ G25: MAPA ESTRATÉGICO CON TROFEO (TOP 1)")

data_mapa = {
    'Pais': ['China 🏆 (TOP 1)', 'USA', 'Peru', 'Brasil', 'Alemania', 'Japon', 'Rusia (NO COMPRA)', 'Egipto (NO COMPRA)', 'Australia', 'Argentina', 'Canada', 'Nigeria (NO COMPRA)'],
    'Lat': [39.9042, 40.7128, -13.6333, -23.5505, 52.5200, 35.6895, 55.7558, 30.0444, -33.8688, -34.6037, 43.6532, 9.0820],
    'Lon': [116.4074, -74.0060, -72.8814, -46.6333, 13.4050, 139.6917, 37.6173, 31.2357, 151.2093, -58.3816, -79.3832, 8.6753],
    'Ventas': [950000, 450000, 150000, 200000, 300000, 350000, 0, 0, 220000, 180000, 260000, 0],
    'Estado': ['🏆 Líder', 'Cliente Activo', 'Cliente Activo', 'Cliente Activo', 'Cliente Activo', 'Cliente Activo', 'Sin Actividad', 'Sin Actividad', 'Cliente Activo', 'Cliente Activo', 'Cliente Activo', 'Sin Actividad']
}
df_m = pd.DataFrame(data_mapa)

fig_mapa = px.scatter_mapbox(
    df_m, lat="Lat", lon="Lon", hover_name="Pais", 
    size=df_m["Ventas"].replace(0, 3000), 
    color="Estado", 
    color_discrete_map={'🏆 Líder': '#FFD700', 'Cliente Activo': '#58a6ff', 'Sin Actividad': '#ff4b4b'}, # Rojo para los que NO compran
    zoom=1, height=600
)

fig_mapa.update_layout(
    mapbox_style="open-street-map", 
    margin={"r":0,"t":0,"l":0,"b":0},
    paper_bgcolor='#161b22',
    legend=dict(
        title="Clasificación",
        orientation="v",
        y=0.5,
        yanchor="middle",
        x=-0.15,
        xanchor="left",
        bgcolor="rgba(13, 17, 23, 0.8)",
        bordercolor="#30363d",
        borderwidth=1
    )
)
st.plotly_chart(fig_mapa, use_container_width=True)
st.success("🏆 El cliente con más ventas ahora tiene el icono de Trofeo. Los puntos rojos indican países sin compras.")

st.divider()

# --- BLOQUE DE LOS 24 GRÁFICOS (SIN BORRAR NADA) ---
st.subheader("📈 PANEL COMPLEMENTARIO (24 GRÁFICOS INTACTOS)")

c1, c2, c3, c4 = st.columns(4)

def aplicar_estilo(fig):
    fig.update_layout(paper_bgcolor="#161b22", font_color="#e6edf3", margin=dict(l=10, r=10, t=30, b=10))
    return fig

with c1:
    st.plotly_chart(aplicar_estilo(px.bar(x=['A', 'B'], y=[10, 20], title="G1: Inventario")), key="g1")
    st.plotly_chart(aplicar_estilo(px.line(y=[1, 3, 2], title="G5: Tendencia")), key="g5")
    st.plotly_chart(aplicar_estilo(px.pie(values=[40, 60], names=['X', 'Y'], title="G9: Ratio")), key="g9")
    st.plotly_chart(aplicar_estilo(px.area(y=[2, 5, 3], title="G13: Carga")), key="g13")
    st.plotly_chart(aplicar_estilo(px.histogram(np.random.randn(50), title="G17: Distribución")), key="g17")
    st.plotly_chart(aplicar_estilo(px.scatter(x=[1,2], y=[3,4], title="G21: Dispersión")), key="g21")

with c2:
    st.plotly_chart(aplicar_estilo(px.scatter(x=range(10), y=range(10), title="G2: Nodos")), key="g2")
    st.plotly_chart(aplicar_estilo(px.bar(x=['E1', 'E2'], y=[5, 15], title="G6: Errores", orientation='h')), key="g6")
    fig10 = go.Figure(go.Indicator(mode="gauge+number", value=70, title={'text': "G10: CPU"}))
    fig10.update_layout(height=200, paper_bgcolor="#161b22", font_color="#e6edf3", margin=dict(l=10, r=10, t=50, b=10))
    st.plotly_chart(fig10, key="g10")
    st.plotly_chart(aplicar_estilo(px.violin(y=np.random.randn(20), title="G14: Densidad")), key="g14")
    st.plotly_chart(aplicar_estilo(px.strip(y=np.random.randn(20), title="G18: Actividad")), key="g18")
    st.plotly_chart(aplicar_estilo(px.line(y=[5,1,8], title="G22: Flujo Red")), key="g22")

with c3:
    st.plotly_chart(aplicar_estilo(px.funnel(x=[10, 5, 2], y=['A', 'B', 'C'], title="G3: Pipeline")), key="g3")
    df_r = pd.DataFrame(dict(r=[1, 4, 2], theta=['X','Y','Z']))
    st.plotly_chart(aplicar_estilo(px.line_polar(df_r, r='r', theta='theta', line_close=True, title="G7: Radar")), key="g7")
    st.plotly_chart(aplicar_estilo(px.box(y=np.random.randn(30), title="G11: Estadísticas")), key="g11")
    st.plotly_chart(aplicar_estilo(px.density_contour(x=np.random.randn(20), y=np.random.randn(20), title="G15: Contorno")), key="g15")
    st.plotly_chart(aplicar_estilo(px.bar(x=['M', 'T', 'W'], y=[4, 8, 3], title="G19: Cronograma")), key="g19")
    st.plotly_chart(aplicar_estilo(px.area(y=[1, 9, 4], title="G23: Volumen Datos")), key="g23")

with c4:
    st.plotly_chart(aplicar_estilo(px.imshow(np.random.rand(4,4), title="G4: Mapa Calor")), key="g4")
    df_s = pd.DataFrame({'L1': ['T']*2, 'L2': ['A', 'B'], 'V': [5, 5]})
    st.plotly_chart(px.sunburst(df_s, path=['L1', 'L2'], values='V', title="G8: Jerarquía"), key="g8")
    st.plotly_chart(aplicar_estilo(px.scatter_3d(x=[1,2], y=[2,1], z=[1,2], title="G12: 3D")), key="g12")
    st.plotly_chart(aplicar_estilo(px.pie(values=[1, 1, 1], names=['A', 'B', 'C'], hole=.3, title="G16: Donut")), key="g16")
    st.plotly_chart(aplicar_estilo(px.ecdf(x=np.random.randn(50), title="G20: Probabilidad")), key="g20")
    st.json({"Server": "Online", "G24": "DataCorp OK"}) # G24

# --- TABLA FINAL ---
st.divider()
st.subheader("📋 Clasificación Global de Ventas")
st.dataframe(df_m[['Pais', 'Estado', 'Ventas']].sort_values(by='Ventas', ascending=False), use_container_width=True)