# Sistema Multi-Agente para Detección de Fraude

Desafío técnico desarrollado en Python para la detección de fraude mediante una arquitectura multiagente.

## Tecnologías

- Python
- FastAPI
- LangGraph
- LangChain + FAISS (RAG)
- Docker

## Ejecución

```bash
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Docker

```bash
docker build -t desafio-ia .
docker run -p 8000:8000 desafio-ia
```