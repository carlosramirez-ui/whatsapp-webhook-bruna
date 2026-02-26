# WhatsApp Webhook - Bruna Pro

Webhook externo para receber mensagens do WhatsApp Business API e encaminhar para o sistema Manus.

## Configuração no Render

1. **Fazer login no Render**: https://dashboard.render.com
2. **Criar novo Web Service**:
   - Conectar repositório Git (ou fazer upload manual)
   - Selecionar "Python" como ambiente
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `gunicorn app:app`

3. **Configurar Variáveis de Ambiente**:
   - `WEBHOOK_VERIFY_TOKEN`: `Carlosgleice1`
   - `MANUS_WEBHOOK_URL`: `https://casalramirez.manus.space/api/whatsapp/webhook`
   - `WHATSAPP_ACCESS_TOKEN`: Token de acesso do WhatsApp Business API

4. **Deploy**: Render fará o deploy automaticamente

## Configuração no Meta/WhatsApp

1. Acessar: https://developers.facebook.com/apps/
2. Selecionar app "Agente Bruna"
3. WhatsApp → Configuration
4. Webhook URL: `https://<seu-render-url>/webhook/whatsapp`
5. Verify Token: `Carlosgleice1`
6. Clicar em "Verify and Save"

## Teste Local

```bash
pip install -r requirements.txt
export WEBHOOK_VERIFY_TOKEN=Carlosgleice1
export MANUS_WEBHOOK_URL=https://casalramirez.manus.space/api/whatsapp/webhook
python app.py
```

Acessar: http://localhost:5000/health
