.PHONY: all setup ingest forecast clean

all: setup ingest forecast

setup:
	python -m venv .venv
	./.venv/bin/pip install -r requirements.txt

ingest:
	./.venv/bin/python fetch_eia.py --api-key $(KEY)

forecast:
	./.venv/bin/python forecast_diesel.py

clean:
	rm -rf data/processed/* forecasts/*
