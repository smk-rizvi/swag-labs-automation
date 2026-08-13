import openpyxl
from typing import List, Dict

def read_excel_data(file_path: str, sheet_name: str = "Sheet1") -> List[Dict[str, str]]:
    """
    Reads data from an Excel worksheet and returns a list of dictionaries 
    where keys are column headers and values are row data.
    """
    workbook = openpyxl.load_workbook(file_path)
    sheet = workbook[sheet_name]
    
    # First row as headers
    headers = [cell.value for cell in sheet[1]]
    
    data = []
    for row in sheet.iter_rows(min_row=2, values_only=True):
        if any(row):  # Skip empty rows
            row_dict = {headers[i]: str(row[i]) if row[i] is not None else "" for i in range(len(headers))}
            data.append(row_dict)

    workbook.close()
    return data