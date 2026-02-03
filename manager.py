import ollama


class GhostStackManager:
    def __init__(self):
        self.model = "llama3.2"

        # Configuración de las fases
        self.phases = {
            "1. Investigación": {
                "tool": "Genspark / NotebookLM",
                "role": "Investigador de Mercado Senior",
                "goal": "Crear un informe exhaustivo de competidores y viabilidad.",
                "url": "https://notebooklm.google.com/"
            },
            "2. Visualización": {
                "tool": "Napkin.ai",
                "role": "Arquitecto de Información",
                "goal": "Generar un diagrama de flujo visual y explicativo del sistema.",
                "url": "https://napkin.ai/"
            },
            "3. Construcción": {
                "tool": "Bolt.new",
                "role": "Ingeniero de Software Full-Stack",
                "goal": "Programar el MVP funcional usando React, Tailwind y Node.",
                "url": "https://bolt.new/"
            },
            "4. Lanzamiento": {
                "tool": "Genspark Agent",
                "role": "Estratega de Growth Hacking",
                "goal": "Diseñar la estrategia de lanzamiento y distribución.",
                "url": "https://www.genspark.ai/"
            }
        }

    def generate_single_phase_prompt(self, phase_name, project_idea):
        """Genera el prompt para UNA sola fase específica."""
        data = self.phases[phase_name]

        prompt_engineering_instruction = f"""
        TU OBJETIVO: Eres un experto en Ingeniería de Prompts. Debes escribir un prompt PERFECTO para que la herramienta "{data['tool']}" realice la siguiente tarea: "{data['goal']}".

        CONTEXTO DEL PROYECTO DEL USUARIO: "{project_idea}"

        REGLAS:
        1. Tu respuesta debe ser SOLO el prompt que yo debo copiar y pegar.
        2. Usa un tono técnico, imperativo y directo.
        3. Incluye detalles técnicos específicos para {data['tool']}.
        4. No incluyas saludos ni explicaciones.
        """

        try:
            response = ollama.chat(model=self.model, messages=[
                {'role': 'system', 'content': f"Actúa como {data['role']}."},
                {'role': 'user', 'content': prompt_engineering_instruction},
            ])
            return response['message']['content']
        except Exception as e:
            return f"Error conectando con Ollama: {str(e)}"


# Instancia
manager = GhostStackManager()