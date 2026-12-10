import pandas as pd


def parse_total(orders: pd.DataFrame) -> pd.DataFrame:
    """Return a copy of orders with a numeric 'amount' column made from 'total'."""
    # TODO: convert with pd.to_numeric, letting bad values become NaN, then fill them with 0
    result = orders.copy()
    result['amount'] = pd.to_numeric(result['total'], errors='coerce').fillna(0)
    return result


def drop_cancelled(orders: pd.DataFrame) -> pd.DataFrame:
    """Keep only orders that are not cancelled."""
    # TODO: compare status to the single string "cancelled"
    return orders[orders['status'] != "cancelled"].copy()


def attach_customers(orders: pd.DataFrame, customers: pd.DataFrame) -> pd.DataFrame:
    """Placeholder step for linking orders to customers."""
    # TODO: for now just return orders as they are (nobody ever added a check here)
    return orders.merge(
        customers[['id', 'name']],
        left_on='customer_id',
        right_on='id',
        how='left',
        suffixes=("", "_customers"),
    )


def clean(customers: pd.DataFrame, orders: pd.DataFrame) -> pd.DataFrame:
    """Run the cleaning steps in order and return the result."""
    # TODO: call the three functions above in sequence
    orders = parse_total(orders)
    orders = drop_cancelled(orders)
    orders = attach_customers(orders, customers)
    return orders