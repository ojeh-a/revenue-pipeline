from pathlib import Path
from revenue_pipeline.load import load_data
from revenue_pipeline.clean import clean
from revenue_pipeline.report import monthly_revenue, write_report


def main() -> None:
    # TODO: load, clean, build the report, make the output folder if missing,
    #       write output/monthly_revenue.csv
    customers, orders = load_data()
    orders = clean(customers, orders)
    report = monthly_revenue(orders)

    output_dir = Path('output')
    output_dir.mkdir(parents=True, exist_ok=True)
    write_report(report, str(output_dir / "monthly_revenue.csv"))


if __name__ == "__main__":
    main()