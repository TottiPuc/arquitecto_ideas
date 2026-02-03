import streamlit as st
from manager import manager
import time

# Configuración de página
st.set_page_config(page_title="Ghost Stack AI", page_icon="🟢", layout="centered")

# --- ARQUITECTURA VISUAL (CSS VERDE MATRIX) ---
st.markdown("""
    <style>
    /* Fondo general */
    .stApp {
        background-color: #050505;
        color: #e0e0e0;
    }

    /* Estilo de la Tarjeta (Flash Card) */
    .flash-card {
        background-color: #111;
        border-radius: 12px;
        padding: 20px;
        margin-bottom: 10px;
        border-left: 5px solid #00E676; /* VERDE NEÓN */
        border-right: 1px solid #222;
        border-top: 1px solid #222;
        border-bottom: 1px solid #222;
        box-shadow: 0 4px 10px rgba(0, 230, 118, 0.1);
        transition: transform 0.2s;
    }

    .flash-card:hover {
        transform: translateX(5px);
        box-shadow: 0 4px 20px rgba(0, 230, 118, 0.2);
    }

    /* Tipografía y Colores */
    h1 { color: #00E676 !important; }
    h3 { color: #fff; margin-top: 0; font-family: monospace; }

    .role-badge {
        background-color: #003311;
        color: #00E676;
        padding: 3px 8px;
        border-radius: 4px;
        font-size: 0.75rem;
        font-weight: bold;
        border: 1px solid #00E676;
        margin-bottom: 10px;
        display: inline-block;
        font-family: monospace;
    }

    .goal-text {
        color: #888;
        font-style: italic;
        font-size: 0.9rem;
        margin-bottom: 10px;
    }

    /* Botón Principal */
    .stButton button {
        background-color: #00E676;
        color: #000;
        font-weight: bold;
        border: none;
        border-radius: 5px;
        transition: all 0.3s;
    }
    .stButton button:hover {
        background-color: #00B359;
        box-shadow: 0 0 10px #00E676;
    }

    /* Mensajes de éxito */
    .stSuccess {
        background-color: #003311;
        color: #00E676;
        border: 1px solid #00E676;
    }
    </style>
""", unsafe_allow_html=True)

# --- ENCABEZADO ---
st.title("🟢 Ghost Stack: Protocolo")
st.markdown("Sistema de orquestación táctica activado.")

# --- BARRA LATERAL (INPUT) ---
with st.sidebar:
    st.header("💻 Terminal de Entrada")
    project_idea = st.text_area(
        "Directriz del Proyecto:",
        height=150,
        placeholder="> Ingrese parámetros de la misión..."
    )

    st.markdown("---")
    st.caption("Estado del Sistema: **EN LÍNEA**")
    generate_btn = st.button("⚡ EJECUTAR SECUENCIA", type="primary")

# --- LÓGICA DE EJECUCIÓN SECUENCIAL ---
if generate_btn and project_idea:
    st.divider()

    # Contenedor para ir apilando las tarjetas una por una
    results_container = st.container()

    # Iteramos sobre las fases definidas en el manager
    for phase_name, context in manager.phases.items():

        # 1. Feedback visual de "Pensando..."
        with st.status(f"⚙️ Procesando: {phase_name}...", expanded=True) as status:
            start_time = time.time()

            # 2. Llamada a Ollama (Generación individual)
            generated_prompt = manager.generate_single_phase_prompt(phase_name, project_idea)

            # Simulación de velocidad de terminal (opcional, se siente bien)
            elapsed = time.time() - start_time
            if elapsed < 1: time.sleep(0.5)

            status.update(label=f"✅ {phase_name} :: Completado", state="complete", expanded=False)

        # 3. Renderizamos la tarjeta INMEDIATAMENTE debajo del status
        tool_info = context
        goal_text = tool_info.get('goal', 'Objetivo indefinido')
        role_text = tool_info.get('role', 'AI Agent')

        with st.container():
            # Encabezado con Chulo Verde
            st.markdown(f"### ✅ {phase_name}")

            # La tarjeta Flash Card
            st.markdown(f"""
            <div class="flash-card">
                <div style="display:flex; justify-content:space-between;">
                    <span class="role-badge">{role_text}</span>
                    <span style="color:#00E676;">● Active</span>
                </div>
                <p class="goal-text">Objetivo: {goal_text}</p>
                <p style="color: #fff; font-weight: bold; margin-bottom: 5px;">Herramienta: {tool_info['tool']}</p>
            </div>
            """, unsafe_allow_html=True)

            col1, col2 = st.columns([0.85, 0.15])
            with col1:
                st.code(generated_prompt, language="markdown")
            with col2:
                st.write("")
                st.write("")  # Espaciado para alinear
                st.link_button("Ir ↗", tool_info['url'])

            st.divider()  # Línea separadora verde sutil (por el tema dark)

elif not project_idea:
    st.markdown("""
    <div style="border: 1px dashed #333; padding: 40px; text-align: center; border-radius: 10px; color: #444;">
        Waiting for input stream...<br>
        <span style="color: #00E676;">█</span>
    </div>
    """, unsafe_allow_html=True)