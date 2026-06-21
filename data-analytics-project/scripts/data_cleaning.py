"""
Data Cleaning Script
--------------------
This script loads raw sales data, performs cleaning operations,
and saves a processed dataset for analysis.
"""

import pandas as pd


def load_data(file_path: str) -> pd.DataFrame:
    """Load dataset from CSV file."""
    try:
        df = pd.read_csv(file_path)
        print("Data loaded successfully.")
        return df
    except Exception as e:
        print(f"Error loading data: {e}")
        raise


def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    """Perform data cleaning operations."""
    print("\nStarting data cleaning...")

    # Remove duplicate records
    df = df.drop_duplicates()

    # Handle missing values
    df = df.dropna()

    # Convert 'Order Date' to datetime
    if 'Order Date' in df.columns:
        df['Order Date'] = pd.to_datetime(df['Order Date'])

        # Feature Engineering: Extract Month
        df['Month'] = df['Order Date'].dt.month

    print("Data cleaning completed.")
    return df


def save_data(df: pd.DataFrame, output_path: str) -> None:
    """Save cleaned data to CSV."""
    try:
        df.to_csv(output_path, index=False)
        print(f"Cleaned data saved to: {output_path}")
    except Exception as e:
        print(f"Error saving data: {e}")
        raise


def main():
    input_path = "data/raw/sales.csv"
    output_path = "data/processed/cleaned_sales.csv"

    df = load_data(input_path)
    df_cleaned = clean_data(df)
    save_data(df_cleaned, output_path)


if __name__ == "__main__":
    main()