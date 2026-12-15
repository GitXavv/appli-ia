import os
import requests
import streamlit as st

OLLAMA = os.getenv("OLLAMA_URL", "http://ollama:11434")
MODEL = os.getenv("MODEL", "llama3.2:1b")
SYSTEM_PROMPT = os.getenv("SYSTEM_PROMPT", "Tu es un assistant de révision pour étudiants. Réponds toujours en français, de façon concise.")

st.title("Mon assistant IA :)")

if "msgs" not in st.session_state:
	st.session_state.msgs = []

for m in st.session_state.msgs:
	st.chat_message(m["role"]).write(m["content"])

if prompt := st.chat_input("Posez votre question"):
	st.session_state.msgs.append({"role": "user", "content": prompt})
	st.chat_message("user").write(prompt)

	with st.spinner("Réflexion..."):
		# Prompt système ajouté seulement au moment de l'appel : il n'est pas stocké dans l'historique ni affiché
		messages = [{"role": "system", "content": SYSTEM_PROMPT}] + st.session_state.msgs
		try:
			r = requests.post(
				f"{OLLAMA}/api/chat",
				json={"model": MODEL, "messages": messages, "stream": False},
				timeout=300,
			)
			data = r.json()
		except requests.exceptions.RequestException:
			data = None

	if data is None:
		# Ollama injoignable (service arrêté) : on retire la question restée sans réponse
		st.session_state.msgs.pop()
		st.error("L'IA ne répond pas apparemment. Le service est peut-être éteint.")
	elif "message" not in data:
		# Ollama a répondu par une erreur, par exemple un modèle absent
		st.session_state.msgs.pop()
		st.error(f"Erreur d'Ollama : {data.get('error')}. Si le modèle manque, lancez : docker compose exec ollama ollama pull {MODEL}")
	else:
		answer = data["message"]["content"]
		st.session_state.msgs.append({"role": "assistant", "content": answer})
		st.chat_message("assistant").write(answer)
