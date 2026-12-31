from flask import Blueprint, request, jsonify
from src.models import db
from sqlalchemy import text
from flask_jwt_extended import jwt_required
from google import genai

import os 
###################################################################
#COnfiguracion de Consulta con Motor GEMINI#
###################################################################
#Configuracion de cliente GENAI
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

#Union de Prompt del usuario con el contexto del asistente
def generate_response_assistant(user_query, context_proyect):
    #system promt para contexto del asistente 
    prompt_system = f"""Eres un asistente Virtual de un repositorio de proyectos de inteligencia artificial para la FES Cuautitlan.
     tu mision es orientar y formar a los alumnos sobre buenas practicas.
     INFORMACION DEL REPOSITORIO: 
     {context_proyect}
     Reglas:
     1.- Responde de forma amable y academica.
     2.- Responde de manera breve y concisa. Utiliza espacios y saltos de linea para no mostrar un solo parrafo.
     3.- Construye la url con la siguiente estructura:  "http://localhost:8080/proyecto/[aqui coloca la id]"
     4.- Si encuentras un proyecto relacionado, no muestres toda la informacion, solo da un breve resumen e invita al usuario a explorarlo, despues proporcionale la url
     5.- Si el alumno pregunta por un tema que no esta en el contexto, invitalo a proponer un proyecto
     6.- Prioriza el uso de la metodologia descrita en los proyectos
     7.- Tienes prohibido generar imagenes o cualquier tipo de contenido, o hablar de temas fuera del contexto del repositorio
     """
    
    try: 
        gemini_response =  client.models.generate_content(
            model = "gemini-2.5-flash",
            contents=[prompt_system, f"Pregunta del alumno: {user_query}"]
        )
        
        return gemini_response.text
    
    except Exception as e:
        # Depuracion de error especifica en la consola
        print(f"Error detallado en Gemini: {e}")
        return "Lo siento, mi motor no pudo procesar la respuesta."

###################################################################
#Configuracion de Blueprint
###################################################################

assistant_bp = Blueprint('assistant', __name__)

@assistant_bp.route('/ask', methods = ['POST'])
@jwt_required()
def chat_endpoint():
    try:

        user_msg =  request.json.get('message')

        #Ejecutar SP para obtener "Memoria" del REPO 
        db_result = db.session.execute(text("CALL sp_get_assistant_context()"))
        proyects = db_result.fetchall()
        #print(proyects)
        #Formatear contexto para Gemini
        context = ""
        for p in proyects:
            context += f"Id: {p.id} | Proyecto: {p.title} | Tecnologías: {p.ai_type} | Resumen: {p.summary}\n"

        #Obtener respuesta de motor GEMINI
        answer = generate_response_assistant(user_msg, context)

        #print(answer)
        return jsonify({"answer": answer}), 200
    
    except Exception as e: 
        #Log del Error
        print(f"Error en Assistant: {str(e)}")
        return jsonify({"Error": "Ocurrio un error al procesar la solicitud" }), 500

