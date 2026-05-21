SHELL := /bin/bash

.PHONY: up down logs api-shell api-compile

up:
	docker compose up --build -d

down:
	docker compose down

logs:
	docker compose logs -f api

api-shell:
	docker compose exec api bash

api-compile:
	python3 -m compileall apps/api/app
