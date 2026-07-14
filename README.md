# MyJobAssistant
## AI Powered Career Intelligence Platform
### Tech Stack
- FastAPI
- React
- PostgreSQL
- LangChain
- LangGraph
- ChromaDB
- Ollama
### Run
```bash
docker compose up --build
```
OR
```bash
cd backend
python -m venv .venv

.venv\Scripts\activate

pip install -r requirements.txt

uvicorn app.main:app --reload
```

Swagger

http://127.0.0.1:8000/docs