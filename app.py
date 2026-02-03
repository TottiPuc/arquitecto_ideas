import streamlit as st
from manager import manager
import time

# Configuración de página más amplia y limpia
st.set_page_config(page_title="Ghost Stack AI", page_icon="🃏", layout="centered")

# --- ARQUITECTURA VISUAL (CSS) ---
# Aquí creamos el estilo "Flash Card" con sombras y bordes redondeados
st.markdown("""
    <style>
    /* Fondo general */
    .stApp {
        background-color: #0E1117;
    }

    /* Estilo de la Tarjeta (Flash Card) */
    .flash-card {
        background-color: #1E1E1E;
        border-radius: 15px;
        padding: 20px;
        margin-bottom: 25px;
        border: 1px solid #333;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.3);
        transition: transform 0.2s, border-color 0.2s;
    }

    /* Efecto al pasar el mouse (Hover) */
    .flash-card:hover {
        transform: translateY(-3px);
        border-color: #FF4B4B;
        box-shadow: 0 8px 15px rgba(255, 75, 75, 0.1);
    }

    /* Tipografía */
    h3 {
        color: #FAFAFA;
        font-family: 'Helvetica Neue', sans-serif;
        margin-top: 0;
    }
    .role-badge {
        background-color: #262730;
        color: #FF4B4B;
        padding: 4px 8px;
        border-radius: 5px;
        font-size: 0.8rem;
        font-weight: bold;
        border: 1px solid #FF4B4B;
        margin-bottom: 10px;
        display: inline-block;
    }
    .goal-text {
        color: #A0A0A0;
        font-style: italic;
        margin-bottom: 15px;
        font-size: 0.95rem;
    }

    /* Botones */
    .stButton button {
        border-radius: 8px;
        font-weight: bold;
    }
    </style>
""", unsafe_allow_html=True)

# --- ENCABEZADO ---
st.title("🃏 Ghost Stack: Deck")
st.markdown("Genera tu mano de cartas ganadora con **IA Local**.")

# --- BARRA LATERAL (INPUT) ---
with st.sidebar:
    st.header("🎛️ Configuración")
    project_idea = st.text_area(
        "Misión del Proyecto:",
        height=150,
        placeholder="Ej: Un SaaS para abogados que automatiza contratos con IA..."
    )

    st.info("Asegúrate de tener **Ollama** corriendo.")
    generate_btn = st.button("✨ Repartir Cartas (Generar)", type="primary")

# --- LÓGICA PRINCIPAL ---
if generate_btn and project_idea:
    st.divider()

    # Feedback visual de carga
    with st.status("🧠 La IA está diseñando la estrategia...", expanded=True) as status:
        st.write("Conectando con Llama 3.2 local...")
        try:
            # Llamada al Backend
            blueprint = manager.generate_blueprint(project_idea)
            status.update(label="¡Estrategia Completa!", state="complete", expanded=False)
        except Exception as e:
            st.error(f"Error de conexión: {e}")
            st.stop()

    # --- RENDERIZADO DE FLASH CARDS ---
    st.markdown("### 🚀 Tu Flujo de Trabajo")

    for phase_name, data in blueprint.items():
        tool_info = data["context"]

        # Recuperación segura de datos (evita el error KeyError)
        goal_text = tool_info.get('goal', tool_info.get('action', 'Objetivo no definido'))
        role_text = tool_info.get('role', 'Agente IA')

        # Contenedor visual de la tarjeta
        # Usamos HTML para el estilo y st.code/st.button para la funcionalidad
        with st.container():
            st.markdown(f"""
            <div class="flash-card">
                <div style="display:flex; justify-content:space-between; align-items:center;">
                    <h3>{phase_name}</h3>
                    <span style="font-size: 1.5rem;">🔗</span>
                </div>
                <div class="role-badge">{role_text} @ {tool_info['tool']}</div>
                <p class="goal-text">"{goal_text}"</p>
            </div>
            """, unsafe_allow_html=True)

            # El contenido funcional va JUSTO DEBAJO del encabezado visual para mantener interactividad
            col1, col2 = st.columns([0.8, 0.2])

            with col1:
                # Usamos st.code porque tiene botón de COPIAR nativo
                st.code(data["prompt"], language="markdown")

            with col2:
                # Espaciador para alinear el botón abajo
                st.write("")
                st.write("")
                st.link_button("Ir a la App ↗", tool_info['url'], use_container_width=True)

            # Espacio entre tarjetas fuera del HTML
            st.markdown("<br>", unsafe_allow_html=True)

elif not project_idea:
    # Estado vacío (Empty State) bonito
    st.markdown("""
    <div style="text-align: center; padding: 50px; opacity: 0.5;">
        <h2>☁️</h2>
        <p>Esperando tu próxima gran idea...</p>
    </div>
    """, unsafe_allow_html=True)