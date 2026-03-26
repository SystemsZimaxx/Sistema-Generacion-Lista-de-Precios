from io import BytesIO
from openpyxl import Workbook
from openpyxl.styles import Font, Alignment, PatternFill, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from app.storage import save_file


def generate_excel(data, file_name="price_list", list_title="Price List", user_identifier="unknown_user"):
    wb = Workbook()
    ws = wb.active
    ws.title = "Price List"

    # Styles
    bold_font = Font(bold=True)
    title_font = Font(bold=True, size=14)
    subtitle_font = Font(italic=True, size=11)
    header_font = Font(bold=True, color="FFFFFF")
    center = Alignment(horizontal="center", vertical="center")
    left = Alignment(horizontal="left", vertical="center")
    header_fill = PatternFill("solid", fgColor="1F4E78")
    soft_fill = PatternFill("solid", fgColor="D9EAF7")
    thin = Side(style="thin", color="D9D9D9")
    border = Border(left=thin, right=thin, top=thin, bottom=thin)

    # Top block
    ws["A2"] = "Zimaxx Inc,"
    ws["A3"] = "8251 NW 66 St, Miami, FL 33166"
    ws["A4"] = "Phone: (786) 245 5605"
    ws["A5"] = "sales@zimaxx.com"

    ws["F1"] = "Resumen de Compra"
    ws["F2"] = "Available"
    ws["G2"] = 0
    ws["F3"] = "Flash Sale"
    ws["G3"] = 0
    ws["F4"] = "SubTotal"
    ws["G4"] = "=SUMIFS(H10:H10000,F10:F10000,\"Available\")"
    ws["F5"] = "Pre Order"
    ws["G5"] = 0
    ws["F6"] = "Total General"
    ws["G6"] = "=SUM(H10:H10000)"

    for cell in ["F1", "F2", "F3", "F4", "F5", "F6"]:
        ws[cell].font = bold_font
    for cell in ["F1", "F2", "F3", "F4", "F5", "F6", "G2", "G3", "G4", "G5", "G6"]:
        ws[cell].fill = soft_fill
        ws[cell].border = border

    ws["G4"].number_format = '$#,##0.00'
    ws["G6"].number_format = '$#,##0.00'

    # Title
    ws["A7"] = list_title
    ws["A8"] = "(Pre-Order 3 units per model)"
    ws["A7"].font = title_font
    ws["A8"].font = subtitle_font

    # Headers
    headers = ["UPC", "Sku", "Brand", "Title Product", "price", "Type", "Qty", "Total Price"]
    header_row = 9

    for col_num, header in enumerate(headers, 1):
        cell = ws.cell(row=header_row, column=col_num, value=header)
        cell.font = header_font
        cell.fill = header_fill
        cell.alignment = center
        cell.border = border

    # Data rows
    start_row = 10
    for row_num, item in enumerate(data, start=start_row):
        ws.cell(row=row_num, column=1, value=item.get("UPC"))
        ws.cell(row=row_num, column=2, value=item.get("Sku"))
        ws.cell(row=row_num, column=3, value=item.get("Brand"))
        ws.cell(row=row_num, column=4, value=item.get("Title Product"))
        ws.cell(row=row_num, column=5, value=item.get("price"))
        ws.cell(row=row_num, column=6, value=item.get("Type") or "Available")
        ws.cell(row=row_num, column=7, value="")  # Qty editable by sales rep
        ws.cell(row=row_num, column=8, value=f'=IF(G{row_num}="","",G{row_num}*E{row_num})')

        for col_num in range(1, 9):
            cell = ws.cell(row=row_num, column=col_num)
            cell.border = border
            cell.alignment = left if col_num != 7 else center

        ws.cell(row=row_num, column=5).number_format = '$#,##0.00'
        ws.cell(row=row_num, column=8).number_format = '$#,##0.00'

    last_data_row = max(start_row, start_row + len(data) - 1)
    total_row = last_data_row + 2

    # Grand total row
    ws.cell(row=total_row, column=7, value="Grand Total").font = bold_font
    ws.cell(row=total_row, column=7).fill = soft_fill
    ws.cell(row=total_row, column=7).border = border
    ws.cell(row=total_row, column=7).alignment = center

    ws.cell(row=total_row, column=8, value=f"=SUM(H{start_row}:H{last_data_row})")
    ws.cell(row=total_row, column=8).font = bold_font
    ws.cell(row=total_row, column=8).fill = soft_fill
    ws.cell(row=total_row, column=8).border = border
    ws.cell(row=total_row, column=8).number_format = '$#,##0.00'

    # Column widths
    widths = {
        "A": 18,
        "B": 24,
        "C": 18,
        "D": 55,
        "E": 12,
        "F": 14,
        "G": 10,
        "H": 14,
    }
    for col, width in widths.items():
        ws.column_dimensions[col].width = width

    # Freeze panes under header
    ws.freeze_panes = "A10"

    # Autofilter
    ws.auto_filter.ref = f"A9:H{last_data_row}"

    # Qty validation: whole number >= 0
    qty_validation = DataValidation(
        type="whole",
        operator="greaterThanOrEqual",
        formula1="0",
        allow_blank=True
    )
    qty_validation.prompt = "Ingrese una cantidad numérica mayor o igual a 0."
    qty_validation.promptTitle = "Cantidad"
    qty_validation.error = "Solo se permiten números enteros mayores o iguales a 0."
    qty_validation.errorTitle = "Valor inválido"
    ws.add_data_validation(qty_validation)
    qty_validation.add(f"G{start_row}:G{last_data_row}")

    output = BytesIO()
    wb.save(output)
    output.seek(0)

    file_bytes = output.read()
    file_path, final_name = save_file(file_bytes, file_name, user_identifier)
    return file_path, final_name