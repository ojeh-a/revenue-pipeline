import pandas as pd


def monthly_revenue(df: pd.DataFrame) -> pd.DataFrame:
    """Return one row per month with columns: month, revenue."""
    # TODO: month = first 7 chars of order_date; group by month; sum 'amount'; round to 2 places
    month = df['order_date'].str[:7]
    result = (
        df.assign(month=month)
        .groupby('month', as_index=False)['amount']
        .sum()
        .rename(columns={'amount': 'revenue'})
        .assign(revenue=lambda d: d['revenue'].round(2))
    )
    return result.reset_index(drop=True)


def write_report(report: pd.DataFrame, path: str) -> None:
    # TODO: write the frame to CSV with no index
    return report.to_csv(path, index=False)