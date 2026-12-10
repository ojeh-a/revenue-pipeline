# Revenue Pipeline

Monthly revenue job for the shop. Reads customers and orders from CSV, cleans
them, and writes one revenue figure per month to `output/monthly_revenue.csv`.
Finance's own monthly numbers are in `data/finance_report.csv` for comparison.

## Setup

Requires Python 3.9 or later and [uv](https://docs.astral.sh/uv/).

    uv sync

## Run

    python src/main.py

The report is written to `output/monthly_revenue.csv`.

## Data

- `data/customers.csv`: synthetic customers (AI-generated, no real people)
- `data/orders.csv`: synthetic orders
- `data/finance_report.csv`: monthly revenue as reported by Finance

## Tests

    uv run pytest

## Notes

- The job is run by hand at the start of each month.
- Output folder is created on first run.
