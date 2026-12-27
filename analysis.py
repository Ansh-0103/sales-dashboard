import pandas as pd


def load_data(path):
    df = pd.read_csv(path)
    df["date"] = pd.to_datetime(df["date"])
    df["amount"] = df["amount"].fillna(df["quantity"] * df["unit_price"])
    return df


def total_revenue(df):
    return df["amount"].sum()


def revenue_per_product(df):
    return df.groupby("product")["amount"].sum().sort_values(ascending=False)


def revenue_per_city(df):
    return df.groupby("city")["amount"].sum().sort_values(ascending=False)


def revenue_per_month(df):
    return df.groupby(df["date"].dt.month)["amount"].sum()


def average_order_value(df):
    return round(df["amount"].mean(), 2)


def units_per_product(df):
    return df.groupby("product")["quantity"].sum().sort_values(ascending=False)


def main():
    df = load_data("sales_data_clean.csv")

    print("Total revenue:", total_revenue(df))
    print()
    print("Revenue per product:")
    print(revenue_per_product(df))
    print()
    print("Revenue per city:")
    print(revenue_per_city(df))
    print()
    print("Revenue per month:")
    print(revenue_per_month(df))
    print()
    print("Average order value:", average_order_value(df))
    print()
    print("Units sold per product:")
    print(units_per_product(df))


if __name__ == "__main__":
    main()