# -*- coding: utf-8 -*-
"""
Created on Tue Mar 17 13:51:35 2026

@author: Роман
"""

import pandas as pd
import sys
import os
from datetime import datetime

def log(message):
    time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(f"[{time}] {message}")

def process_file(input_file, output_file):
    try:
        if not os.path.exists(input_file):
            log(f"ERROR: File {input_file} not found")
            return

        log("Reading Excel file...")
        df = pd.read_excel(input_file)

        original_rows = len(df)

        log("Cleaning data...")
        df = df.dropna()
        df = df.drop_duplicates()

        cleaned_rows = len(df)

        removed_rows = original_rows - cleaned_rows

        log(f"Rows before: {original_rows}")
        log(f"Rows after: {cleaned_rows}")
        log(f"Removed rows: {removed_rows}")

        if 'Amount' in df.columns:
            total = df['Amount'].sum()
            log(f"Total Amount: {total}")

        log("Saving processed file...")
        df.to_excel(output_file, index=False)

        log(f"File saved as {output_file}")
        log("Processing complete.")

    except Exception as e:
        log(f"ERROR: {str(e)}")

if __name__ == "__main__":
    input_file = "input.xlsx"
    output_file = "output.xlsx"

    # Если переданы аргументы
    if len(sys.argv) > 1:
        input_file = sys.argv[1]
    if len(sys.argv) > 2:
        output_file = sys.argv[2]

    log("Starting data processing...")
    process_file(input_file, output_file)