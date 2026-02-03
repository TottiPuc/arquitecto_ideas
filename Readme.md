# 👻 Ghost Stack: The $0 AI Orchestrator

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?style=for-the-badge&logo=python)
![Streamlit](https://img.shields.io/badge/Frontend-Streamlit-FF4B4B?style=for-the-badge&logo=streamlit)
![Ollama](https://img.shields.io/badge/AI-Ollama%20Local-000000?style=for-the-badge&logo=ollama)

> **Construye imperios de software sin pagar suscripciones de API.**
> Un orquestador de flujos de trabajo que utiliza **Llama 3.2 (Local)** para generar prompts de ingeniería perfectos para las mejores herramientas gratuitas del mercado (Bolt.new, NotebookLM, Napkin.ai).

---

## 🟢 ¿Qué es Ghost Stack?

El **Ghost Stack** es una interfaz táctica diseñada para "Solopreneurs" y desarrolladores que quieren maximizar la productividad sin incurrir en costos recurrentes de IAs (como ChatGPT Plus o Claude Pro).

Funciona como un **"Jefe de Gabinete de IA"**:
1.  Tú le das una idea vaga.
2.  El sistema (usando Ollama localmente) desglosa el proyecto en 4 fases estratégicas.
3.  Genera el **Prompt de Ingeniería** exacto para ejecutar cada fase en una herramienta gratuita especializada.

### 🛠️ El Arsenal (Herramientas Orquestadas)
El sistema genera instrucciones optimizadas para:
* 🧠 **Google NotebookLM:** Investigación profunda y RAG.
* 📊 **Napkin.ai:** Visualización de arquitectura y diagramas.
* ⚡ **Bolt.new:** Desarrollo Full-Stack instantáneo en el navegador.
* 🔍 **Genspark:** Agentes de búsqueda y estrategia de mercado.

---

## 📸 Capturas de Pantalla

![img.png](img.png)
> Interfaz estilo "Terminal Matrix" con generación de tarjetas en tiempo real.

---

## 🚀 Instalación y Configuración

Sigue estos pasos para desplegar tu centro de mando en menos de 5 minutos.

### Prerrequisitos
* **Python 3.8+** instalado.
* **[Ollama](https://ollama.com/)** instalado y corriendo en tu máquina.

### 1. Clonar el Repositorio
```bash
git clone [https://github.com/tu-usuario/ghost-stack.git](https://github.com/tu-usuario/ghost-stack.git)
cd ghost-stack

```
## Uso
1. Asegúrate de que Ollama esté ejecutándose en segundo plano (verifica el icono en tu barra de tareas o ejecuta ollama serve en una terminal aparte).

Lanza la aplicación desde la raíz del proyecto:
```bash
streamlit run app.py
```
2. Abre tu navegador en la dirección que aparece (usualmente http://localhost:8501).

3. Ingresa tu idea en la terminal lateral y presiona "EJECUTAR SECUENCIA".

## 📂 Estructura del Proyecto

```bash
ghost-stack/
├── app.py              # La Fachada: Interfaz Streamlit (UI) estilo Flash Cards
├── manager.py          # La Lógica: Conector con Ollama (Backend)
├── .gitignore          # Archivos ignorados por Git
├── README.md           # Documentación
└── requirements.txt    # (Opcional) Dependencias
```