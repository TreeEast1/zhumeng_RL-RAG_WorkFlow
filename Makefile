PYTHON ?= /opt/anaconda3/bin/python3
PIP ?= pip
UVICORN ?= uvicorn
NPM ?= npm

.PHONY: backend frontend dev seed test

backend:
	cd backend && $(PYTHON) -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

frontend:
	cd frontend && $(NPM) run dev

dev:
	( cd backend && $(PYTHON) -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000 ) & \
	( cd frontend && $(NPM) run dev ) & \
	wait

seed:
	$(PYTHON) scripts/seed_demo_data.py

test:
	cd backend && $(PYTHON) -m pytest -q
