# S\&P 500 Long/Short Equity Momentum Strategy

## Executive Summary

This project implements a quantitative investment framework designed to backtest **Cross-Sectional Momentum** strategies within the S\&P 500 universe. The core hypothesis explores the "Momentum Anomaly"—the tendency for assets that have performed well in the past to continue performing well in the near future.

The system features a **dynamic scraping engine** to build the investment dataset, a **vectorized backtesting core** for rapid simulation, and a **risk analytics module** to evaluate portfolio concentration trade-offs (e.g., Idiosyncratic Risk vs. Diversification).

---

## Project Architecture

The project is structured to separate data ingestion, signal generation, and execution logic, following software engineering best practices for quantitative research.

```text
Long-Short-Equity-Strategy/
│
├── src/
│   ├── data.py             # S&P 500 Scraper & YFinance integration
│   ├── signals.py          # Momentum calculation & Signal alignment
│   └── backtest.py         # Vectorized simulation engine & Risk metrics
│
├── notebooks/
│   └── analysis.ipynb      # Strategy Control Panel & Visualization
│
├── data/                   # Local cache for market data (CSV)
├── requirements.txt        # Python dependencies
└── README.md               # Documentation
```

---

## Strategy Methodology

### 1\. Investment Data

- **Source:** S\&P 500 Constituents.
- **Acquisition:** Dynamically scraped from Wikipedia to ensure up-to-date ticker lists.
- **Data:** Adjusted Close prices (accounting for dividends/splits) sourced via `yfinance`.

### 2\. Signal Generation

- **Factor:** 12-Month Price Momentum (Cross-Sectional).
- **Lookback:** 252 trading days.
- **Ranking:** Stocks are sorted monthly based on raw momentum scores.

### 3\. Execution Logic

- **Rebalancing:** Monthly (End of Month).
- **Position Sizing:** Equal Weighted (Dollar Neutral).
- **Long Leg:** Buy Top $N$ performing stocks.
- **Short Leg:** Short Sell Bottom $N$ performing stocks.
- **Net Exposure:** Market Neutral (0.5 Long / 0.5 Short).

---

## Key Findings: Concentration vs. Diversification

The backtest compared various portfolio sizes to analyze the impact of diversification on risk-adjusted returns (2020-2025).

| Configuration          | Total Return | Sharpe Ratio | Annual Volatility | Insight                                                              |
| :--------------------- | :----------- | :----------- | :---------------- | :------------------------------------------------------------------- |
| **Top 1 / Bottom 1**   | **\~190.0%** | **4.50**     | **\~42.0%**       | High idiosyncratic risk; captured outlier winners (e.g., TSLA/NVDA). |
| **Top 5 / Bottom 5**   | 59.2%        | 2.50         | 23.6%             | Balanced approach; reduced volatility significantly.                 |
| **Top 20 / Bottom 20** | 34.0%        | 2.35         | 14.4%             | "Index-like" behavior; smoother equity curve but lower alpha.        |

_Note: Returns shown are gross of transaction costs._

---

## Getting Started

### Prerequisites

- Python 3.8+
- Virtual Environment (Recommended)

### Installation

1.  **Clone the repository:**

    ```bash
    git clone https://github.com/JayGupta2003/long-short-equity-strategy.git
    cd long-short-equity-strategy
    ```

2.  **Install dependencies:**

    ```bash
    pip install -r requirements.txt
    ```

3.  **Run the Analysis:**
    Launch Jupyter and open `notebooks/analysis.ipynb`.

    ```bash
    jupyter notebook
    ```

---

## Limitations & Future Improvements

While the strategy demonstrates strong theoretical performance, several real-world frictions must be addressed for live deployment:

1.  **Survivorship Bias (Critical):** The current data pipeline scrapes the _current_ S\&P 500 list. This introduces bias as it excludes companies that went bankrupt or were delisted during the backtest period. Future iterations will utilize **Point-in-Time** datasets to mitigate this.
2.  **Transaction Costs:** The current engine uses gross returns. Slippage and broker commissions would dampen the performance of the high-turnover 1/1 strategy.
3.  **Market Regime Filtering:** The strategy struggles during high-volatility mean-reversion markets. Adding a "Regime Filter" (e.g., SPY \> 200 SMA) would improve the Sharpe Ratio.

---

## Tech Stack

- **Pandas & NumPy:** Vectorized data manipulation.
- **YFinance:** Market data ingestion.
- **Matplotlib:** Performance visualization (Equity Curves & Drawdowns).
- **Requests & BeautifulSoup:** Web scraping for index constituents.

---

## License

This project is open-source and available under the [MIT License](https://www.google.com/search?q=LICENSE).
