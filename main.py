
"""
PROJETO DE CHATBOT COM IA

Modelo de IA utilizada: OpenAI

"""

import streamlit as st
from openai import OpenAI

modelo_ia = OpenAI(api_key="###")
# Por motivos de segurança, não coloquei a minha api_key

st.write("# Chatbot do Vítor")

# verificando se a lista já existe
if "lista_mensagem" not in st.session_state:
    st.session_state["lista_mensagem"] = []

# input do chat
texto_usuario = st.chat_input("Digite sua mensagem")

# a cada mensagem que usuario enviar
# mostra a mensagem enviada
# pega a pergunta e envia para IA responder
# exibe resposta da IA
for mensagem in st.session_state["lista_mensagem"]:
    role = mensagem["role"]
    content = mensagem["content"]
    st.chat_message(role).write(content)

if texto_usuario:
    st.chat_message("user").write(texto_usuario)

    # mensagem usuario
    mensagem_usuario = {"role": "user", "content": texto_usuario}
    st.session_state["lista_mensagem"].append(mensagem_usuario)

    # resposta IA
    resposta_ia = modelo_ia.chat.completions.create(
        messages=st.session_state["lista_mensagem"],
        model="gpt-4o"
    )
    textoresposta_ia = resposta_ia.choices[0].message.content

    st.chat_message("assistant").write(textoresposta_ia)
    mensagem_ia = {"role": "assistant", "content": textoresposta_ia}

    # adiciona na lista
    st.session_state["lista_mensagem"].append(mensagem_ia)
