import streamlit as st
import pandas as pd
try:
    # Importamos las nuevas funciones de carga
    from src.cerebro import consultar_ingeniero, obtener_setup_detallado, LISTA_CIRCUITOS, LISTA_COCHES
except ImportError:
    from cerebro import consultar_ingeniero, obtener_setup_detallado, LISTA_CIRCUITOS, LISTA_COCHES

st.set_page_config(page_title="LMU Engineer Ultimate", page_icon="🏁", layout="wide")

st.title("🏁 LMU Engineer Ultimate")
st.markdown("**Base de Datos de Setups Pro + Asistente de Ingeniería**")

# --- SIDEBAR ---
st.sidebar.header("Configuración")
# Ahora las listas vienen del JSON, son dinámicas
seleccion_coche = st.sidebar.selectbox("Coche", LISTA_COCHES)
seleccion_circuito = st.sidebar.selectbox("Circuito", LISTA_CIRCUITOS)

st.sidebar.divider()
st.sidebar.caption("Datos cargados desde: data/setups.json")

# --- SECCIÓN 1: EL SETUP PRO DETALLADO ---
st.header(f"🛠️ Setup Pro: {seleccion_coche} @ {seleccion_circuito}")

setup_data = obtener_setup_detallado(seleccion_coche, seleccion_circuito)

if setup_data:
    # Usamos PESTAÑAS para organizar la información (Aero, Susp, Elec...)
    tabs = st.tabs(setup_data.keys())
    
    for i, categoria in enumerate(setup_data.keys()):
        with tabs[i]:
            valores = setup_data[categoria]
            
            # Mostramos los valores bonitos
            cols = st.columns(len(valores))
            for idx, (parametro, valor) in enumerate(valores.items()):
                # Usamos modulo para distribuir en columnas si hay muchos
                with cols[idx % len(cols)]:
                    st.metric(label=parametro, value=valor)
            
            # Opción visual alternativa: Tabla
            with st.expander(f"📋 Ver tabla de {categoria}"):
                df = pd.DataFrame(list(valores.items()), columns=["Parámetro", "Valor"])
                st.table(df)

else:
    st.warning("⚠️ No tenemos setup en la base de datos para esta combinación específica. ¡Añádelo al JSON!")

st.divider()

# --- SECCIÓN 2: CORRECCIONES EN PISTA ---
st.subheader("👨‍🔧 Ajuste Dinámico (Ingeniero)")
st.info("¿El Setup Pro no se adapta a tu estilo? Dime qué sientes.")

c1, c2, c3 = st.columns([1, 1, 1])
with c1:
    fase = st.selectbox("Fase", ["Entrada (Frenada/Giro)", "Mitad (Vértice/Apex)", "Salida (Aceleración)", "Recta"])
with c2:
    if fase == "Recta":
        problema = st.selectbox("Sensación", ["Falta Velocidad Punta", "Inestabilidad"])
    else:
        problema = st.selectbox("Sensación", ["Subviraje (No gira)", "Sobreviraje (Se va de atrás)"])
with c3:
    st.write("##")
    btn = st.button("🔧 Corregir Setup", type="primary", use_container_width=True)

if btn:
    soluciones = consultar_ingeniero(seleccion_coche, seleccion_circuito, fase, problema)
    for sol in soluciones:
        st.success(sol)