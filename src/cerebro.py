import json
import os

# --- CARGA DE BASE DE DATOS (JSON) ---
def cargar_setups():
    # Buscamos el archivo setup.json relativo a este script
    base_path = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    json_path = os.path.join(base_path, 'data', 'setups.json')
    
    try:
        with open(json_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        return {}

# Cargamos los datos al iniciar
SETUPS_DB = cargar_setups()

# Extraemos listas para los desplegables de la web
LISTA_CIRCUITOS = list(SETUPS_DB.keys())
# Para los coches, cogemos los del primer circuito como referencia (o podrías hacer la unión de todos)
LISTA_COCHES = list(SETUPS_DB[LISTA_CIRCUITOS[0]].keys()) if LISTA_CIRCUITOS else []

def obtener_setup_detallado(coche, circuito):
    """
    Recupera el setup completo del JSON.
    """
    try:
        return SETUPS_DB[circuito][coche]
    except KeyError:
        return None  # No hay setup para esa combinación

def consultar_ingeniero(coche, circuito, fase_curva, problema):
    """
    (Mantenemos la lógica experta de correcciones, esa no cambia con el JSON)
    """
    soluciones = []
    
    # ... (Aquí va la misma lógica de corrección que tenías antes: IF subviraje THEN ablandar ARB, etc.) ...
    # ... COPIA Y PEGA LA LÓGICA DE CORRECCIONES DEL CÓDIGO ANTERIOR AQUÍ ...
    # Para ahorrar espacio te pongo un ejemplo rápido, pero usa la completa que te di antes:
    
    if fase_curva == "Entrada (Frenada/Giro)":
        if "Subviraje" in problema:
            soluciones.append("🔧 Ablandar Barra Estabilizadora Delantera (ARB Front -)")
            soluciones.append("🔧 Aumentar Altura Trasera (Rake +)")
    
    if not soluciones:
        soluciones = ["🔧 Revisa presiones. Bajar 1 PSI suele ayudar al grip."]
        
    return soluciones