# ==========================================
# WEBHOOK MERCADO LIVRE
# Projeto: Inteligência de Mercado — Calçados
# ==========================================

from fastapi import FastAPI, Request
from datetime import datetime, timezone

app = FastAPI(
    title="Webhook Mercado Livre",
    description="Recebimento de notificações do Mercado Livre",
    version="1.0.0"
)


@app.get("/")
def inicio():
    return {
        "status": "online",
        "servico": "Webhook Mercado Livre",
        "projeto": "Inteligência de Mercado — Calçados"
    }


@app.post("/notifications")
async def receber_notificacao(request: Request):

    dados = await request.json()

    registro = {
        "data_recebimento": datetime.now(timezone.utc).isoformat(),
        "notificacao": dados
    }

    print(registro)

    return {"status": "recebido"}
