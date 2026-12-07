from src.clean_data import clean_dataset
from src.generate_report import build_report

def main():
    cleaned_df = clean_dataset("data/raw/sales_raw.csv", "data/processed/sales_cleaned.csv")
    build_report(cleaned_df, "reports")
    print("Done! Report saved to reports/automated_summary_report.xlsx")

if __name__ == "__main__":
    main()
