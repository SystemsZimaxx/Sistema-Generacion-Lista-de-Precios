import os
from copy import copy
from io import BytesIO

from openpyxl import Workbook, load_workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation

from app.storage import save_file

DEFAULT_TEMPLATE_FILENAME = "US Wholesale - Plantilla.xlsx"


def _normalize_header(value) -> str:
    if value is None:
        return ""
    return str(value).strip().lower().replace("\n", " ")


def _find_header_row(ws, max_rows: int = 60, max_cols: int = 30):
    for row in range(1, max_rows + 1):
        for col in range(1, max_cols + 1):
            if _normalize_header(ws.cell(row=row, column=col).value) == "upc":
                return row
    return None


def _copy_cell_style(src, dst):
    dst._style = copy(src._style)
    dst.font = copy(src.font)
    dst.border = copy(src.border)
    dst.fill = copy(src.fill)
    dst.number_format = src.number_format
    dst.protection = copy(src.protection)
    dst.alignment = copy(src.alignment)


def _generate_from_template(
    template_path: str,
    data,
    file_name: str,
    list_title: str,
    user_identifier: str,
):
    wb = load_workbook(template_path)
    ws = wb.active

    # Optional: update title/subtitle if the template uses these positions
    try:
        ws["A7"].value = list_title
    except Exception:
        pass

    header_row = _find_header_row(ws)
    if not header_row:
        raise Exception("No se encontró la fila de encabezados (UPC) en la plantilla")

    header_map: dict[str, int] = {}
    last_col = 0
    for col in range(1, 200):
        header_val = ws.cell(row=header_row, column=col).value
        if header_val is None and col > 12:
            break
        norm = _normalize_header(header_val)
        if norm:
            header_map[norm] = col
            last_col = max(last_col, col)

    if last_col == 0:
        raise Exception("La plantilla no tiene encabezados detectables")

    upc_col = header_map.get("upc")
    sku_col = header_map.get("sku")
    brand_col = header_map.get("brand")
    title_col = header_map.get("title product") or header_map.get("title")
    price_col = header_map.get("price")
    type_col = header_map.get("type")
    qty_col = header_map.get("qty") or header_map.get("quantity")
    total_col = header_map.get("total price") or header_map.get("total")

    if not upc_col or not sku_col or not title_col or not price_col:
        raise Exception("La plantilla no contiene columnas requeridas (UPC, Sku, Title Product, price)")

    start_row = header_row + 1
    template_row = start_row

    for i, item in enumerate(data):
        row_num = start_row + i

        if row_num != template_row:
            ws.row_dimensions[row_num].height = ws.row_dimensions[template_row].height
            for col in range(1, last_col + 1):
                _copy_cell_style(
                    ws.cell(row=template_row, column=col),
                    ws.cell(row=row_num, column=col),
                )

        ws.cell(row=row_num, column=upc_col, value=item.get("UPC"))
        ws.cell(row=row_num, column=sku_col, value=item.get("Sku"))
        if brand_col:
            ws.cell(row=row_num, column=brand_col, value=item.get("Brand"))
        ws.cell(row=row_num, column=title_col, value=item.get("Title Product"))
        ws.cell(row=row_num, column=price_col, value=item.get("price"))

        if type_col:
            ws.cell(row=row_num, column=type_col, value=item.get("Type") or "Available")

        if qty_col:
            ws.cell(row=row_num, column=qty_col, value="")

        if total_col and qty_col and price_col:
            qty_letter = get_column_letter(qty_col)
            price_letter = get_column_letter(price_col)
            ws.cell(
                row=row_num,
                column=total_col,
                value=f'=IF({qty_letter}{row_num}="","",{qty_letter}{row_num}*{price_letter}{row_num})',
            )

    last_data_row = max(start_row, start_row + len(data) - 1)
    last_col_letter = get_column_letter(last_col)

    ws.freeze_panes = f"A{start_row}"
    ws.auto_filter.ref = f"A{header_row}:{last_col_letter}{last_data_row}"

    if qty_col:
        qty_validation = DataValidation(
            type="whole",
            operator="greaterThanOrEqual",
            formula1="0",
            allow_blank=True,
        )
        qty_validation.prompt = "Ingrese una cantidad numérica mayor o igual a 0."
        qty_validation.promptTitle = "Cantidad"
        qty_validation.error = "Solo se permiten números enteros mayores o iguales a 0."
        qty_validation.errorTitle = "Valor inválido"
        ws.add_data_validation(qty_validation)
        qty_letter = get_column_letter(qty_col)
        qty_validation.add(f"{qty_letter}{start_row}:{qty_letter}{last_data_row}")

    output = BytesIO()
    wb.save(output)
    output.seek(0)

    file_bytes = output.read()
    file_path, final_name = save_file(file_bytes, file_name, user_identifier)
    return file_path, final_name


def _generate_from_scratch(data, file_name: str, list_title: str, user_identifier: str):
    wb = Workbook()
    ws = wb.active
    ws.title = "Price List"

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

    ws["G4"].number_format = "$#,##0.00"
    ws["G6"].number_format = "$#,##0.00"

    ws["A7"] = list_title
    ws["A8"] = "(Pre-Order 3 units per model)"
    ws["A7"].font = title_font
    ws["A8"].font = subtitle_font

    headers = ["UPC", "Sku", "Brand", "Title Product", "price", "Type", "Qty", "Total Price"]
    header_row = 9

    for col_num, header in enumerate(headers, 1):
        cell = ws.cell(row=header_row, column=col_num, value=header)
        cell.font = header_font
        cell.fill = header_fill
        cell.alignment = center
        cell.border = border

    start_row = 10
    for row_num, item in enumerate(data, start=start_row):
        ws.cell(row=row_num, column=1, value=item.get("UPC"))
        ws.cell(row=row_num, column=2, value=item.get("Sku"))
        ws.cell(row=row_num, column=3, value=item.get("Brand"))
        ws.cell(row=row_num, column=4, value=item.get("Title Product"))
        ws.cell(row=row_num, column=5, value=item.get("price"))
        ws.cell(row=row_num, column=6, value=item.get("Type") or "Available")
        ws.cell(row=row_num, column=7, value="")
        ws.cell(row=row_num, column=8, value=f'=IF(G{row_num}="","",G{row_num}*E{row_num})')

        for col_num in range(1, 9):
            cell = ws.cell(row=row_num, column=col_num)
            cell.border = border
            cell.alignment = left if col_num != 7 else center

        ws.cell(row=row_num, column=5).number_format = "$#,##0.00"
        ws.cell(row=row_num, column=8).number_format = "$#,##0.00"

    last_data_row = max(start_row, start_row + len(data) - 1)
    total_row = last_data_row + 2

    ws.cell(row=total_row, column=7, value="Grand Total").font = bold_font
    ws.cell(row=total_row, column=7).fill = soft_fill
    ws.cell(row=total_row, column=7).border = border
    ws.cell(row=total_row, column=7).alignment = center

    ws.cell(row=total_row, column=8, value=f"=SUM(H{start_row}:H{last_data_row})")
    ws.cell(row=total_row, column=8).font = bold_font
    ws.cell(row=total_row, column=8).fill = soft_fill
    ws.cell(row=total_row, column=8).border = border
    ws.cell(row=total_row, column=8).number_format = "$#,##0.00"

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

    ws.freeze_panes = "A10"
    ws.auto_filter.ref = f"A9:H{last_data_row}"

    qty_validation = DataValidation(
        type="whole",
        operator="greaterThanOrEqual",
        formula1="0",
        allow_blank=True,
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


def generate_excel(
    data,
    file_name="price_list",
    list_title="Price List",
    user_identifier="unknown_user",
):
    template_path = os.getenv("EXCEL_TEMPLATE_PATH")
    if not template_path:
        template_path = os.path.join(os.path.dirname(__file__), "templates", DEFAULT_TEMPLATE_FILENAME)

    if os.path.exists(template_path):
        return _generate_from_template(template_path, data, file_name, list_title, user_identifier)

    return _generate_from_scratch(data, file_name, list_title, user_identifier)
