PY=python
PIP=pip

install-backend:
	$(PIP) install -r requirements.txt

run-backend:
	uvicorn ai_app.app.main:app --reload

test:
	pytest -q

install-frontend:
	cd frontend && npm install

run-frontend:
	cd frontend && npm run dev
