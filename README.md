# Market Making Simulator

This repository is a Python project for experimenting with limit order books, matching logic, inventory limits and market-making strategies. It includes a local simulation, strategy modules, notebooks and a small FastAPI control-plane example.

## Main areas

- `core/orderbook.py` and `core/matching_engine.py` — an in-memory limit order book and simple market-order matching.
- `core/risk_manager.py` — basic inventory and drawdown checks.
- `strategy/` — Avellaneda–Stoikov, statistical-arbitrage, TWAP/VWAP and RL strategy experiments.
- `ml_models/lstm_price_predictor.py` — an LSTM price-prediction experiment.
- `backtest/` and `data/` — backtesting and simulated/historical-data utilities.
- `api/fastapi_server.py` — a small API example.
- `notebooks/` — supporting market-making and modelling exercises.

## What is simulated

The matching engine operates on an in-memory order book. The API currently returns example state held in a local dictionary; its risk-limit endpoint returns the submitted values but does not update the matching engine's risk manager. The kill-switch endpoint changes that example status and does not cancel real exchange orders.

The repository includes strategy and infrastructure experiments, but the current code does not establish a live, production-grade trading system. The earlier claims about nanosecond latency, millions of order-book updates per second, Kafka/Redis-backed production infrastructure and autonomous RL market making are not supported by an end-to-end implementation and reproducible benchmark in this repository.

## Run and test

Install the dependencies listed in `requirements.txt`. Use the notebooks and local simulator for experiments. Run the test suite with:

```bash
pytest
```

Check the current Docker Compose and configuration files before starting optional services. Do not connect real exchange credentials to this simulator.

## Next steps

Add tests for order matching, partial fills, inventory accounting and risk limits. Connect the API to shared engine state before describing it as a control plane. Measure throughput and latency under a documented workload before publishing performance numbers.

This is a simulation and learning project. It is not connected to a live exchange.
