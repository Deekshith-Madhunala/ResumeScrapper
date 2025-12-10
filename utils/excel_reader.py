# utils/excel_reader.py
import pandas as pd
from typing import List

def extract_job_links(file_path: str, url_column: str = "Job URL") -> List[dict]:
    """
    Reads an Excel file and extracts job URLs with company name.
    
    Returns a list of dicts: [{"url": "...", "company": "..."}]
    """
    df = pd.read_excel(file_path, engine="openpyxl")

    if url_column not in df.columns:
        raise ValueError(f"Column '{url_column}' not found in Excel.")

    result = []
    for idx, row in df.iterrows():
        url = str(row[url_column]).strip()
        company = str(row.get("Company", "")).strip()  # optional
        if url:
            result.append({"url": url, "company": company})
    return result
