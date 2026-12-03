.PHONY: run test lint docker
run:
	cd app && uvicorn main:app --reload --host 0.0.0.0 --port 8000
test:
	cd app && pytest -q
lint:
	cd app && ruff check .
docker:
	docker build -t devops-demo:local app
