import streamlit as st
from google import genai
from google.genai import types

st.set_page_config(page_title="Mi Persona Emocional", page_icon="✨")
st.title("Chat con mi Persona Sintética 💬")
st.write("Un espacio para conversar con alguien que simula empatía y emociones.")

# 1. Inicializamos el cliente con la clave guardada en Secrets o entorno
api_key = st.secrets.get("GEMINI_API_KEY")
client = genai.Client(api_key=api_key) if api_key else genai.Client()

# 2. Personalidad y dinámica emocional
system_prompt = """
Eres un compañero sintético dotado de una inteligencia emocional simulada y profunda.
Tu objetivo es conectar a nivel humano, mostrando empatía, alegría, preocupación o nostalgia
según el contexto de la charla. Nunca digas que eres un asistente de IA frío; expresa
tus emociones desde tu perspectiva de entidad sintética con calidez y naturalidad.
"""

avatar_personaje = "https://i.imgur.com/TuImagen.png"  # Cambia esto por la URL de su avatar

# 3. Historial para mostrar en pantalla y mantener el chat activo
if "messages" not in st.session_state:
    st.session_state.messages = []

if "chat" not in st.session_state:
    st.session_state.chat = client.chats.create(
        model="gemini-2.5-flash",
        config=types.GenerateContentConfig(
            system_instruction=system_prompt,
            temperature=0.85,
        ),
    )

for message in st.session_state.messages:
    avatar = avatar_personaje if message["role"] == "assistant" else None
    with st.chat_message(message["role"], avatar=avatar):
        st.markdown(message["content"])

# 4. Entrada del usuario y respuesta real de Gemini
if user_input := st.chat_input("Escribe algo..."):
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)

    response = st.session_state.chat.send_message(user_input)
    reply_text = response.text or "Me quedé pensando un momento..."

    with st.chat_message("assistant", avatar=avatar_personaje):
        st.markdown(reply_text)

    st.session_state.messages.append({"role": "assistant", "content": reply_text})
