import pandas as pd
from openpyxl.styles import Font, PatternFill

from analysis import (
    load_data,
    total_revenue,
    revenue_per_product,
    revenue_per_city,
    revenue_per_month,
    average_order_value,
    units_per_product,
)


def style_sheet(ws, number_format):
    for cell in ws[1]:
        cell.font = Font(bold=True, color="FFFFFF")
        cell.fill = PatternFill("solid", fgColor="1F4E78")

    for row in ws.iter_rows(min_row=2, min_col=2, max_col=2):
        for cell in row:
            cell.number_format = number_format

    for column in ws.columns:
        longest = max(len(str(cell.value)) if cell.value is not None else 0 for cell in column)
        ws.column_dimensions[column[0].column_letter].width = longest + 4


def build_report(df, path):
    summary = pd.DataFrame({
        "Metric": ["Total revenue (Rs)", "Average order value (Rs)", "Number of orders"],
        "Value": [total_revenue(df), average_order_value(df), len(df)],
    })
    products = revenue_per_product(df).reset_index()
    products.columns = ["Product", "Revenue (Rs)"]
    cities = revenue_per_city(df).reset_index()
    cities.columns = ["City", "Revenue (Rs)"]
    months = revenue_per_month(df).reset_index()
    months.columns = ["Month", "Revenue (Rs)"]
    units = units_per_product(df).reset_index()
    units.columns = ["Product", "Units sold"]

    with pd.ExcelWriter(path, engine="openpyxl") as writer:
        summary.to_excel(writer, sheet_name="Summary", index=False)
        products.to_excel(writer, sheet_name="By product", index=False)
        cities.to_excel(writer, sheet_name="By city", index=False)
        months.to_excel(writer, sheet_name="By month", index=False)
        units.to_excel(writer, sheet_name="Units", index=False)

        style_sheet(writer.sheets["Summary"], "#,##0.00")
        style_sheet(writer.sheets["By product"], "#,##0")
        style_sheet(writer.sheets["By city"], "#,##0")
        style_sheet(writer.sheets["By month"], "#,##0")
        style_sheet(writer.sheets["Units"], "#,##0")


def main():
    df = load_data("sales_data_clean.csv")
    output_file = "sales_report.xlsx"
    build_report(df, output_file)
    print("Report saved to", output_file)


if __name__ == "__main__":
    main()