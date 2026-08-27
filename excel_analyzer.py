import pandas as pd
from openpyxl import load_workbook
def inspect_workbook(file_path):
    """
    Inspect an Excel workbook dynamically.
    Returns information about sheets, columns, data types,
    formulas and basic structure.
    """

    workbook = load_workbook(
        file_path,
        data_only=False
    )

    result = {
        "file_name": file_path.split("/")[-1],
        "sheet_count": len(workbook.sheetnames),
        "sheets": []
    }

    # Read each sheet
    for sheet_name in workbook.sheetnames:

        worksheet = workbook[sheet_name]

        # Read sheet using pandas
        dataframe = pd.read_excel(
            file_path,
            sheet_name=sheet_name
        )

        # Detect formulas
        formulas = []

        for row in worksheet.iter_rows():
            for cell in row:
                if isinstance(cell.value, str) and cell.value.startswith("="):
                    formulas.append({
                        "cell": cell.coordinate,
                        "formula": cell.value
                    })

        # Detect columns and data types
        columns = []

        for column in dataframe.columns:

            columns.append({
                "name": str(column),
                "data_type": str(dataframe[column].dtype),
                "non_null_values": int(
                    dataframe[column].notna().sum()
                )
            })

        sheet_info = {
            "sheet_name": sheet_name,
            "rows": len(dataframe),
            "columns": len(dataframe.columns),
            "column_details": columns,
            "formulas": formulas[:50]
        }

        result["sheets"].append(sheet_info)

    return result 