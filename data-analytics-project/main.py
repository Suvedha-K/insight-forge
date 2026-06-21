"""
Sales Data Analysis Script
-------------------------
This script analyzes cleaned sales data and generates insights
and visualizations.
"""

import pandas as pd
import matplotlib.pyplot as plt
import logging

# Configure logging
logging.basicConfig(
    filename='sales_analysis.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)


def load_data(file_path: str) -> pd.DataFrame:
    """Load cleaned dataset."""
    try:
        df = pd.read_csv(file_path)

        # Normalize column names
        df.columns = df.columns.str.strip().str.lower()

        print("Columns:", df.columns)
        print("Cleaned data loaded successfully.")

        logging.info("Data loaded successfully.")

        return df

    except Exception as e:
        logging.error(f"Error loading data: {e}")
        print(f"Error loading data: {e}")
        raise


def analyze_data(df: pd.DataFrame):
    """Perform data analysis and print insights."""

    print("\n===== SALES ANALYSIS REPORT =====")

    # Total Sales
    total_sales = df['sales_amount'].sum()
    print(f"\nTotal Sales: {total_sales}")

    # Average Sale
    average_sales = df['sales_amount'].mean()
    print(f"Average Sale: {average_sales:.2f}")

    # Maximum Sale
    max_sale = df['sales_amount'].max()
    print(f"Maximum Sale: {max_sale}")

    # Minimum Sale
    min_sale = df['sales_amount'].min()
    print(f"Minimum Sale: {min_sale}")

    # Total Transactions
    transaction_count = len(df)
    print(f"Total Transactions: {transaction_count}")

    # Sales by Region
    region_sales = (
        df.groupby('region')['sales_amount']
        .sum()
        .sort_values(ascending=False)
    )

    print("\nSales by Region:")
    print(region_sales)

    # Top 5 Product Categories
    top_products = (
        df.groupby('product_category')['sales_amount']
        .sum()
        .sort_values(ascending=False)
        .head(5)
    )

    print("\nTop 5 Product Categories:")
    print(top_products)

    # Export reports
    region_sales.to_csv("data/processed/region_sales_report.csv")
    top_products.to_csv("data/processed/top_products_report.csv")

    print("\nReports exported successfully.")

    logging.info("Analysis completed successfully.")

    return region_sales, top_products


def create_visualizations(region_sales, top_products):
    """Generate and save charts."""

    print("\nGenerating visualizations...")

    # Chart 1: Sales by Region
    plt.figure(figsize=(8, 5))

    region_sales.plot(kind='bar')

    plt.title('Sales by Region')
    plt.xlabel('Region')
    plt.ylabel('Sales Amount')

    plt.tight_layout()

    plt.savefig("visuals/chart.png")

    print("Sales by Region chart saved.")

    # Chart 2: Top Product Categories
    plt.figure(figsize=(8, 5))

    top_products.plot(kind='bar')

    plt.title('Top Product Categories')
    plt.xlabel('Product Category')
    plt.ylabel('Sales Amount')

    plt.tight_layout()

    plt.savefig("visuals/top_products.png")

    print("Top Products chart saved.")

    plt.show()


def main():

    logging.info("Sales analysis started.")

    file_path = "data/processed/cleaned_sales.csv"

    df = load_data(file_path)

    region_sales, top_products = analyze_data(df)

    create_visualizations(region_sales, top_products)

    logging.info("Sales analysis completed.")


if __name__ == "__main__":
    main()