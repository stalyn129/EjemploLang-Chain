from langchain_community.llms import Ollama
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

# Definir el template del prompt para actuar como un agente de chat
template = """Eres un asistente virtual útil. Responde lo siguiente de manera clara y concisa:
{pregunta}
"""

prompt = PromptTemplate.from_template(template)

# Cargar un modelo
llm = Ollama(model="phi")

# Crear la cadena usando pipe
chain = prompt | llm | StrOutputParser()

# Bucle para interacción en consola
print("Asistente IA (escribe 'salir' para terminar):\n")
while True:
    pregunta = input("Tú: ")
    if pregunta.lower() == "salir":
        print("Asistente: ¡Hasta luego!")
        break
    try:
        respuesta = chain.invoke({"pregunta": pregunta})
        print(f"Asistente: {respuesta}\n")
    except Exception as e:
        print(f"Error: {e}\n")
