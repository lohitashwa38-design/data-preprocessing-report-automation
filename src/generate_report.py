import pandas as pd
import matplotlib.pyplot as plt
from openpyxl import load_workbook
from openpyxl.drawing.image import Image as XLImage
from pathlib import Path

def build_report(df: pd.DataFrame, report_dir: str) -> None:
    Path(report_dir).mkdir(parents=True, exist_ok=True)
    chart_path = f"{report_dir}/revenue_by_region.png"
    excel_path = f"{report_dir}/automated_summary_report.xlsx"

    summary = (
        df.groupby("region", as_index=False)
        .agg(
            total_orders=("order_id", "count"),
            total_revenue=("revenue", "sum"),
            avg_order_value=("revenue", "mean"),
        )
        .sort_values(by="total_revenue", ascending=False)
    )

    plt.figure(figsize=(6, 4))
    plt.bar(summary["region"], summary["total_revenue"], color="#2b6cb0")
    plt.title("Total Revenue by Region")
    plt.xlabel("Region")
    plt.ylabel("Revenue ($)")
    plt.tight_layout()
    plt.savefig(chart_path, dpi=150)
    plt.close()

    with pd.ExcelWriter(excel_path, engine="openpyxl") as writer:
        summary.to_excel(writer, sheet_name="Summary", index=False)
        df.to_excel(writer, sheet_name="Cleaned_Data", index=False)

    wb = load_workbook(excel_path)
    ws = wb["Summary"]
    ws.add_image(XLImage(chart_path), "F2")
    wb.save(excel_path)
