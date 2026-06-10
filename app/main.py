from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles

from app.services.orchestrator import FraudOrchestrator

app = FastAPI(
    title="Sistema Multi-Agente para Detección de Fraude",
    description="Web App para evaluar transacciones financieras con agentes especializados.",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.mount("/static", StaticFiles(directory="app/static"), name="static")

templates = Jinja2Templates(directory="app/templates")

orchestrator = FraudOrchestrator()


@app.get("/")
def dashboard(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html"
    )


@app.get("/api/transactions")
def get_transactions():
    return orchestrator.transactions


@app.get("/api/evaluate/{transaction_id}")
def evaluate_transaction(transaction_id: str):
    return orchestrator.evaluate_transaction(transaction_id)


@app.get("/api/evaluate-all")
def evaluate_all_transactions():
    return orchestrator.evaluate_all_transactions()