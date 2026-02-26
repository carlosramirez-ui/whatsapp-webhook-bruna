from flask import Flask, request, jsonify
import os
import requests
import logging

app = Flask(__name__)
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Variáveis de ambiente
WEBHOOK_VERIFY_TOKEN = os.getenv("WEBHOOK_VERIFY_TOKEN", "Carlosgleice1")
MANUS_WEBHOOK_URL = os.getenv("MANUS_WEBHOOK_URL", "https://casalramirez.manus.space/api/trpc/whatsapp.webhook")
WHATSAPP_ACCESS_TOKEN = os.getenv("WHATSAPP_ACCESS_TOKEN", "")

@app.route("/webhook/whatsapp", methods=["GET"])
def verify_webhook():
    """Verifica o webhook com Meta/WhatsApp"""
    mode = request.args.get("hub.mode")
    token = request.args.get("hub.verify_token")
    challenge = request.args.get("hub.challenge")
    
    if mode == "subscribe" and token == WEBHOOK_VERIFY_TOKEN:
        logger.info("✅ Webhook verificado com sucesso!")
        return challenge, 200
    else:
        logger.warning(f"❌ Verificação falhou. Token recebido: {token}")
        return "Forbidden", 403

@app.route("/webhook/whatsapp", methods=["POST"])
def handle_webhook():
    """Recebe mensagens do WhatsApp e encaminha para o Manus"""
    try:
        data = request.get_json()
        logger.info(f"📨 Mensagem recebida: {data}")
        
        # Encaminha para o Manus via tRPC
        headers = {
            "Content-Type": "application/json"
        }
        
        # Preparar payload para tRPC
        trpc_payload = {
            "0": {
                "json": data
            }
        }
        
        response = requests.post(
            MANUS_WEBHOOK_URL,
            json=trpc_payload,
            headers=headers,
            timeout=10
        )
        
        logger.info(f"✅ Encaminhado para Manus: {response.status_code}")
        
        # Responde ao WhatsApp
        return jsonify({"status": "received"}), 200
    
    except Exception as e:
        logger.error(f"❌ Erro ao processar webhook: {str(e)}")
        return jsonify({"error": str(e)}), 500

@app.route("/health", methods=["GET"])
def health():
    """Health check para Render"""
    return jsonify({"status": "ok"}), 200

if __name__ == "__main__":
    port = int(os.getenv("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=False)

