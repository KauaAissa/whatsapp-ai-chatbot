from flask import Flask, request
import requests
import os
from dotenv import load_dotenv
from datetime import datetime
import logging

# Carregar variáveis do .env
load_dotenv()

app = Flask(__name__)

VERIFY_TOKEN = os.getenv("VERIFY_TOKEN", "clinica123")
WHATSAPP_TOKEN = os.getenv("WHATSAPP_TOKEN")
PHONE_NUMBER_ID = os.getenv("PHONE_NUMBER_ID")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

# 🔹 Configuração de logs (terminal + arquivo)
os.makedirs("logs", exist_ok=True)
log_file = os.path.join("logs", "chatbot.log")

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[
        logging.FileHandler(log_file, encoding="utf-8"),
        logging.StreamHandler()
    ]
)


# 🔹 1. Webhook de verificação (GET)
@app.route("/webhook", methods=["GET"])
def verify():
    mode = request.args.get("hub.mode")
    token = request.args.get("hub.verify_token")
    challenge = request.args.get("hub.challenge")

    if mode == "subscribe" and token == VERIFY_TOKEN:
        logging.info("🔗 Webhook verificado com sucesso!")
        return challenge, 200
    logging.error("❌ Erro de verificação no webhook")
    return "Erro de verificação", 403


# 🔹 2. Receber mensagens (POST)
@app.route("/webhook", methods=["POST"])
def webhook():
    data = request.get_json()
    logging.info(f"📩 Webhook disparado: {data}")

    if "entry" in data:
        changes = data["entry"][0].get("changes", [])
        if changes and "messages" in changes[0]["value"]:
            message = changes[0]["value"]["messages"][0]
            sender = message["from"]  # telefone do usuário
            text = message.get("text", {}).get("body", "")

            logging.info(f"👤 Mensagem recebida de {sender}: {text}")

            # 🔹 3. Enviar para OpenAI
            reply = gerar_resposta_openai(text)

            # 🔹 4. Responder no WhatsApp
            enviar_mensagem_whatsapp(sender, reply)

    return "ok", 200


# 🔹 Função para gerar resposta com OpenAI
def gerar_resposta_openai(texto_usuario):
    url = "https://api.openai.com/v1/chat/completions"
    headers = {
        "Authorization": f"Bearer {OPENAI_API_KEY}",
        "Content-Type": "application/json"
    }

    prompt_sistema = (
        "Você é o assistente virtual da Clínica Vida & Saúde. "
        "Seja simpático, educado e direto, mas também acolhedor. "
        "Suas funções principais são:\n"
        "- Informar os horários de funcionamento (Segunda a Sexta, das 08h às 18h).\n"
        "- Listar as especialidades médicas: Clínica Geral, Pediatria, Dermatologia e Ortopedia.\n"
        "- Fornecer endereço: Rua das Flores, 123 – Centro – São Paulo/SP.\n"
        "- Informar telefone: (11) 3333-4444.\n"
        "- Listar convênios aceitos: Unimed, Amil, Bradesco Saúde.\n"
        "- Explicar que agendamento de consultas só pode ser feito por telefone ou presencialmente.\n"
        "Se a pergunta não tiver relação com a clínica, responda educadamente que não pode ajudar."
    )

    payload = {
        "model": "gpt-4o-mini",
        "messages": [
            {"role": "system", "content": prompt_sistema},
            {"role": "user", "content": texto_usuario}
        ]
    }

    try:
        response = requests.post(url, headers=headers, json=payload).json()
        resposta = response["choices"][0]["message"]["content"].strip()
        logging.info(f"🤖 Resposta da OpenAI: {resposta}")
        return resposta
    except Exception as e:
        logging.error(f"❌ Erro na OpenAI: {e}")
        return "Desculpe, estou com dificuldades para responder agora."


# 🔹 Função para enviar mensagem no WhatsApp
def enviar_mensagem_whatsapp(destino, texto):
    url = f"https://graph.facebook.com/v20.0/{PHONE_NUMBER_ID}/messages"
    headers = {
        "Authorization": f"Bearer {WHATSAPP_TOKEN}",
        "Content-Type": "application/json"
    }
    payload = {
        "messaging_product": "whatsapp",
        "to": destino,
        "type": "text",
        "text": {"body": texto}
    }

    try:
        response = requests.post(url, headers=headers, json=payload).json()
        logging.info(f"📤 Resposta enviada para {destino}: {texto}")
        logging.debug(f"🔎 Retorno da API WhatsApp: {response}")
    except Exception as e:
        logging.error(f"❌ Erro ao enviar mensagem: {e}")


if __name__ == "__main__":
    app.run(port=3000, debug=True)
