"""
Simple ETL Pipeline
Author: Ganesh Goud Pothula

Extracts data from CSV
Transforms it
Loads cleaned data to output file
Includes data validation
"""

import pandas as pd
import logging
import os


# Logging configuration
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


def extract(file_path):
    """Extract data from CSV file"""
    logging.info("Extracting data...")
    return pd.read_csv(file_path)


def transform(df):
    """Clean and transform data"""
    logging.info("Transforming data...")

    # Remove duplicates
    df = df.drop_duplicates()

    # Handle missing values
    df = df.fillna("N/A")

    # Standardize column names
    df.columns = df.columns.str.lower().str.replace(" ", "_")

    return df


def validate(df):
    """Validate data quality"""
    logging.info("Validating data...")

    if df.empty:
        raise ValueError("Dataset is empty")

    if df.isnull().sum().sum() > 0:
        raise ValueError("Null values found")

    return True


def load(df, output_path):
    """Load cleaned data"""
    logging.info("Loading data...")
    df.to_csv(output_path, index=False)


def run_pipeline(input_file, output_file):
    """Run ETL pipeline"""

    data = extract(input_file)
    data = transform(data)
    validate(data)
    load(data, output_file)

    logging.info("ETL Pipeline completed successfully")


if __name__ == "__main__":

    input_file = "input_data.csv"
    output_file = "output_data.csv"

    if not os.path.exists(input_file):
        logging.error("Input file not found")
    else:
        run_pipeline(input_file, output_file)
