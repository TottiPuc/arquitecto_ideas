import ollama


class GhostStackManager:
    def __init__(self):
        # Modelo que usaremos (asegúrate de haber hecho 'ollama pull llama3.2')
        self.model = "llama3.2"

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

    def _generate_with_ollama(self, system_role, user_idea, tool_name, specific_goal):
        """Función privada que conecta con el cerebro local de Ollama."""
        try:
            prompt_engineering_instruction = f"""
            TU OBJETIVO: Eres un experto en Ingeniería de Prompts. Debes escribir un prompt PERFECTO para que la herramienta "{tool_name}" realice la siguiente tarea: "{specific_goal}".

            CONTEXTO DEL PROYECTO DEL USUARIO: "{user_idea}"

            REGLAS:
            1. Tu respuesta debe ser SOLO el prompt que yo debo copiar y pegar.
            2. Usa un tono técnico y directo ("Actúa como...", "Genera...", "Analiza...").
            3. Incluye detalles técnicos específicos para {tool_name}.
            4. No incluyas saludos ni explicaciones, solo el prompt.
            """

            response = ollama.chat(model=self.model, messages=[
                {'role': 'system', 'content': system_role},
                {'role': 'user', 'content': prompt_engineering_instruction},
            ])
            return response['message']['content']

        except Exception as e:
            return f"Error conectando con Ollama: {str(e)}. ¿Ejecutaste 'ollama serve' o 'ollama pull llama3.2'?"

    def generate_blueprint(self, project_idea):
        """Genera el plan dinámicamente fase por fase."""
        blueprint = {}

        # Iteramos sobre las fases y generamos prompts únicos en tiempo real
        for phase_name, data in self.phases.items():
            print(f"⏳ Generando prompt para {phase_name} con Ollama...")  # Log para consola

            dynamic_prompt = self._generate_with_ollama(
                system_role=f"Actúa como {data['role']}.",
                user_idea=project_idea,
                tool_name=data['tool'],
                specific_goal=data['goal']
            )

            blueprint[phase_name] = {
                "context": data,
                "prompt": dynamic_prompt
            }

        return blueprint


# Instancia
manager = GhostStackManager()