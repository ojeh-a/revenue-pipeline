import pandas as pd

from revenue_pipeline.clean import drop_cancelled, parse_total


def make_orders(rows):
    return pd.DataFrame(
        rows, columns=["id", "customer_id", "order_date", "status", "total"]
    )


def test_parse_total_plain_number():
    orders = make_orders([[1, 1, "2023-01-05", "completed", "45.00"]])
    assert parse_total(orders)["amount"].iloc[0] == 45.0


def test_drop_cancelled_removes_cancelled_orders():
    orders = make_orders([
        [1, 1, "2023-01-05", "completed", "10.00"],
        [2, 1, "2023-01-06", "cancelled", "20.00"],
    ])
    assert list(drop_cancelled(orders)["id"]) == [1]


def test_drop_cancelled_keeps_other_statuses():
    orders = make_orders([
        [1, 1, "2023-01-05", "shipped", "10.00"],
        [2, 1, "2023-01-06", "pending", "20.00"],
    ])
    assert len(drop_cancelled(orders)) == 2