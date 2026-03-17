# Excel Data Processor

This project is a Python script for processing Excel files.

It automates common data cleaning tasks such as:
- removing empty rows
- removing duplicates
- calculating totals
- generating clean output files

## Features

- Reads Excel files (.xlsx)
- Cleans data (null values, duplicates)
- Calculates total values (if "Amount" column exists)
- Logs processing steps
- Handles errors
- Supports custom input/output files

## Technologies

- Python
- pandas
- openpyxl

## Usage

### 1. Install dependencies

```bash
pip install pandas openpyxl