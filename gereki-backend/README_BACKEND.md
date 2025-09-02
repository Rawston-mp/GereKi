# GereKi – Backend (FastAPI)
## Rodando localmente (WSL/Ubuntu 20.04)
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
uvicorn app.main:app --reload
```
API: http://localhost:8000
Docs: http://localhost:8000/docs
Rotas: seed/abrir/fechar comandas; CRUD simples de produtos; criar venda e adicionar itens.
