
# trade-analyzer

![Python](https://img.shields.io/badge/Python-3.x-blue) ![Finance](https://img.shields.io/badge/Domain-Finance-green) ![Status](https://img.shields.io/badge/Status-Active-brightgreen)

A Python pipeline for processing raw trading data, validating entries, and computing key performance metrics. Built as part of a learning path toward Financial Data Analysis.

## Features

- Data cleaning and validation (missing values, invalid entries, zero quantity)
- P&L calculation per trade
- Cumulative equity curve
- Win rate and loss count
- Profit factor
- Max drawdown
- Average P&L per trade

## Usage

```bash
python trade_analyzer.py
```

## Output example

```
Trade validi: 4
Win rate:     75.0%
Loss:         1
Profitto:     10.30
Perdita:      -4.80
Profit Factor: 2.15
Max Drawdown:  4.80
Media PnL:     1.38
```

## Background

Built by a former Italian futures trader with 15 years of market experience, now transitioning into Financial Data Analysis. The metrics implemented reflect real trading performance evaluation used in professional environments.

Pine Script indicators on TradingView → [tradingview.com/u/lucasuperpower](https://www.tradingview.com/u/lucasuperpower)

## Roadmap

- [ ] Equity curve chart (Matplotlib)
- [ ] Real market data import (Yahoo Finance / CSV)
- [ ] Pandas refactor
- [ ] Interactive dashboard (Plotly / Streamlit)
