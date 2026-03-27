import os
from copy import copy
import copy as pycopy
from io import BytesIO
import zipfile
import xml.etree.ElementTree as ET
from typing import Optional
import re

from openpyxl import Workbook, load_workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation

from app.storage import save_file

DEFAULT_TEMPLATE_FILENAME = "US Wholesale - Plantilla.xlsx"

SPREADSHEETML_NS = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"
REL_NS = "http://schemas.openxmlformats.org/package/2006/relationships"
OFFICEDOC_REL_NS = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"

ET.register_namespace("", SPREADSHEETML_NS)
ET.register_namespace("r", OFFICEDOC_REL_NS)


def _register_namespaces_from_xml(xml_bytes: bytes):
    # Preserve original namespace prefixes from the template to avoid Excel Online repairs.
    try:
        # Find xmlns declarations in the root tag.
        head = xml_bytes[:4096].decode("utf-8", errors="ignore")
        for m in re.finditer(r"\sxmlns(?::(?P<p>[^=\s]+))?=\"(?P<u>[^\"]+)\"", head):
            prefix = m.group("p") or ""
            uri = m.group("u")
            try:
                ET.register_namespace(prefix, uri)
            except Exception:
                pass
    except Exception:
        pass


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


def _qname(ns: str, tag: str) -> str:
    return f"{{{ns}}}{tag}"


def _sheet_xml_path_from_template(template_bytes: bytes, preferred_sheet_name: Optional[str] = None) -> str:
    with zipfile.ZipFile(BytesIO(template_bytes), "r") as zin:
        workbook_xml = zin.read("xl/workbook.xml")
        rels_xml = zin.read("xl/_rels/workbook.xml.rels")

    wb_root = ET.fromstring(workbook_xml)
    sheets_el = wb_root.find(_qname(SPREADSHEETML_NS, "sheets"))
    if sheets_el is None:
        return "xl/worksheets/sheet1.xml"

    sheet_el = None
    if preferred_sheet_name:
        for s in sheets_el.findall(_qname(SPREADSHEETML_NS, "sheet")):
            if s.attrib.get("name") == preferred_sheet_name:
                sheet_el = s
                break

    if sheet_el is None:
        sheet_el = sheets_el.find(_qname(SPREADSHEETML_NS, "sheet"))
    if sheet_el is None:
        return "xl/worksheets/sheet1.xml"

    rid = sheet_el.attrib.get(f"{{{OFFICEDOC_REL_NS}}}id")
    if not rid:
        return "xl/worksheets/sheet1.xml"

    rel_root = ET.fromstring(rels_xml)
    for rel in rel_root.findall(_qname(REL_NS, "Relationship")):
        if rel.attrib.get("Id") == rid:
            target = rel.attrib.get("Target")
            if not target:
                break
            # Targets are relative to xl/
            if target.startswith("/"):
                target = target.lstrip("/")
            if not target.startswith("xl/"):
                return f"xl/{target}"
            return target

    return "xl/worksheets/sheet1.xml"


def _set_cell_inline_str(cell_el: ET.Element, text: str):
    # Remove formula/value nodes
    for child in list(cell_el):
        if child.tag in (_qname(SPREADSHEETML_NS, "f"), _qname(SPREADSHEETML_NS, "v"), _qname(SPREADSHEETML_NS, "is")):
            cell_el.remove(child)

    cell_el.attrib["t"] = "inlineStr"
    is_el = ET.SubElement(cell_el, _qname(SPREADSHEETML_NS, "is"))
    t_el = ET.SubElement(is_el, _qname(SPREADSHEETML_NS, "t"))
    # Preserve leading/trailing spaces
    if text and (text[0].isspace() or text[-1].isspace()):
        t_el.attrib[_qname("http://www.w3.org/XML/1998/namespace", "space")] = "preserve"
    t_el.text = text


def _clear_cell_value(cell_el: ET.Element):
    for child in list(cell_el):
        if child.tag in (
            _qname(SPREADSHEETML_NS, "f"),
            _qname(SPREADSHEETML_NS, "v"),
            _qname(SPREADSHEETML_NS, "is"),
        ):
            cell_el.remove(child)
    if "t" in cell_el.attrib:
        del cell_el.attrib["t"]


def _set_cell_shared_string(cell_el: ET.Element, string_index: int):
    for child in list(cell_el):
        if child.tag in (
            _qname(SPREADSHEETML_NS, "f"),
            _qname(SPREADSHEETML_NS, "v"),
            _qname(SPREADSHEETML_NS, "is"),
        ):
            cell_el.remove(child)

    cell_el.attrib["t"] = "s"
    v_el = ET.SubElement(cell_el, _qname(SPREADSHEETML_NS, "v"))
    v_el.text = str(string_index)


def _set_cell_number(cell_el: ET.Element, number_value):
    for child in list(cell_el):
        if child.tag in (_qname(SPREADSHEETML_NS, "f"), _qname(SPREADSHEETML_NS, "v"), _qname(SPREADSHEETML_NS, "is")):
            cell_el.remove(child)

    if "t" in cell_el.attrib:
        del cell_el.attrib["t"]
    v_el = ET.SubElement(cell_el, _qname(SPREADSHEETML_NS, "v"))
    v_el.text = str(number_value)


def _set_cell_formula(cell_el: ET.Element, formula_text: str):
    # Keep styling attributes; replace formula/value payload.
    for child in list(cell_el):
        if child.tag in (
            _qname(SPREADSHEETML_NS, "f"),
            _qname(SPREADSHEETML_NS, "v"),
            _qname(SPREADSHEETML_NS, "is"),
        ):
            cell_el.remove(child)
    if "t" in cell_el.attrib:
        del cell_el.attrib["t"]
    f_el = ET.SubElement(cell_el, _qname(SPREADSHEETML_NS, "f"))
    f_el.text = formula_text


def _update_cell_formula_row(cell_el: ET.Element, row_num: int):
    f_el = cell_el.find(_qname(SPREADSHEETML_NS, "f"))
    if f_el is None or not f_el.text:
        return
    # Replace row numbers in references like E10/G10/H10.
    f_el.text = re.sub(r"([A-Z]{1,3})(\d+)", lambda m: f"{m.group(1)}{row_num}", f_el.text)


def _col_letters_to_index(col_letters: str) -> int:
    # Excel style: A=1, B=2, ... Z=26, AA=27...
    result = 0
    for ch in col_letters:
        if not ch.isalpha():
            continue
        result = result * 26 + (ord(ch.upper()) - ord("A") + 1)
    return result


def _cell_col_letters(cell_ref: str) -> str:
    return "".join([ch for ch in (cell_ref or "") if ch.isalpha()])


def _sort_row_cells_in_place(row_el: ET.Element):
    cells = row_el.findall(_qname(SPREADSHEETML_NS, "c"))
    if len(cells) <= 1:
        return
    # Remove then re-append sorted by column index
    for c in cells:
        row_el.remove(c)
    cells.sort(key=lambda c: _col_letters_to_index(_cell_col_letters(c.attrib.get("r", ""))))
    for c in cells:
        row_el.append(c)


def _generate_from_template_zip(
    template_path: str,
    data,
    file_name: str,
    list_title: str,
    user_identifier: str,
):
    # Read bytes and patch only sheet XML, keeping the rest of the template intact.
    with open(template_path, "rb") as f:
        template_bytes = f.read()

    sheet_xml_path = _sheet_xml_path_from_template(template_bytes, preferred_sheet_name="Price List")

    in_mem = BytesIO(template_bytes)
    out_mem = BytesIO()

    with zipfile.ZipFile(in_mem, "r") as zin, zipfile.ZipFile(out_mem, "w", compression=zipfile.ZIP_DEFLATED) as zout:
        # Methodology change:
        # Do NOT touch sharedStrings.xml at all (Excel can be very picky and "repair" the file).
        # We write all strings as inlineStr directly in the sheet XML.
        shared_strings_path = "xl/sharedStrings.xml"
        # Preload & patch workbook rels to remove calcChain reference (avoids "Libro reparado")
        workbook_rels_path = "xl/_rels/workbook.xml.rels"
        workbook_rels_xml = zin.read(workbook_rels_path)
        rel_root = ET.fromstring(workbook_rels_xml)
        calc_chain_type = "http://schemas.openxmlformats.org/officeDocument/2006/relationships/calcChain"
        for rel in list(rel_root.findall(_qname(REL_NS, "Relationship"))):
            if rel.attrib.get("Type") == calc_chain_type:
                rel_root.remove(rel)
        patched_workbook_rels = ET.tostring(rel_root, encoding="utf-8", xml_declaration=True)

        # Patch workbook.xml calc settings to force recalculation on open.
        # Some templates ship with calcMode="manual" which makes formulas appear stale/zero.
        workbook_xml_path = "xl/workbook.xml"
        patched_workbook_xml = None
        try:
            wb_xml = zin.read(workbook_xml_path)
            _register_namespaces_from_xml(wb_xml)
            wb_root = ET.fromstring(wb_xml)
            calc_pr = wb_root.find(_qname(SPREADSHEETML_NS, "calcPr"))
            if calc_pr is None:
                calc_pr = ET.SubElement(wb_root, _qname(SPREADSHEETML_NS, "calcPr"))
            calc_pr.attrib["calcMode"] = "auto"
            calc_pr.attrib["fullCalcOnLoad"] = "1"
            patched_workbook_xml = ET.tostring(wb_root, encoding="utf-8", xml_declaration=True)
        except Exception:
            patched_workbook_xml = None

        # Patch the sheet XML
        sheet_xml = zin.read(sheet_xml_path)

        # Preserve the original <worksheet ...> open tag exactly as-is.
        # ElementTree will drop xmlns declarations it doesn't see "used" in tags/attrs.
        # But Excel requires prefixes listed in mc:Ignorable (e.g. xr2/xr3) to be declared.
        original_worksheet_open_tag = None
        try:
            m = re.search(br"<worksheet\b[^>]*>", sheet_xml, flags=re.DOTALL)
            if m:
                original_worksheet_open_tag = m.group(0)
        except Exception:
            original_worksheet_open_tag = None

        _register_namespaces_from_xml(sheet_xml)
        root = ET.fromstring(sheet_xml)
        sheet_data = root.find(_qname(SPREADSHEETML_NS, "sheetData"))
        if sheet_data is None:
            raise Exception("La plantilla no contiene sheetData")

        print(f"[EXCEL-TEMPLATE] Using sheet xml: {sheet_xml_path}")

        # Optional: update title cell (commonly merged across A7:H7 in the template)
        try:
            title_row_num = 7
            # find or create row 7
            title_row_el = None
            for row_el in sheet_data.findall(_qname(SPREADSHEETML_NS, "row")):
                if row_el.attrib.get("r") == str(title_row_num):
                    title_row_el = row_el
                    break
            if title_row_el is None:
                title_row_el = ET.Element(_qname(SPREADSHEETML_NS, "row"), {"r": str(title_row_num)})
                inserted = False
                for idx, existing_row in enumerate(list(sheet_data.findall(_qname(SPREADSHEETML_NS, "row")))):
                    r = existing_row.attrib.get("r")
                    if r and r.isdigit() and int(r) > title_row_num:
                        sheet_data.insert(idx, title_row_el)
                        inserted = True
                        break
                if not inserted:
                    sheet_data.append(title_row_el)

            title_cell = None
            for c in title_row_el.findall(_qname(SPREADSHEETML_NS, "c")):
                if c.attrib.get("r") == f"A{title_row_num}":
                    title_cell = c
                    break
            if title_cell is None:
                title_cell = ET.Element(_qname(SPREADSHEETML_NS, "c"), {"r": f"A{title_row_num}"})
                title_row_el.append(title_cell)
            title_text = str(list_title)
            _set_cell_inline_str(title_cell, title_text)
        except Exception:
            pass

        # Detect header row by finding a cell with text "UPC" within the first ~60 rows.
        header_row = 9
        try:
            shared_strings = []
            if "xl/sharedStrings.xml" in zin.namelist():
                try:
                    sst_root = ET.fromstring(zin.read("xl/sharedStrings.xml"))
                    for si in sst_root.findall(_qname(SPREADSHEETML_NS, "si")):
                        texts = []
                        for tnode in si.findall(f".//{_qname(SPREADSHEETML_NS, 't')}"):
                            if tnode.text:
                                texts.append(tnode.text)
                        shared_strings.append("".join(texts))
                except Exception:
                    shared_strings = []

            def cell_text(cell_el: ET.Element) -> str:
                t = cell_el.attrib.get("t")
                if t == "s":
                    v_el = cell_el.find(_qname(SPREADSHEETML_NS, "v"))
                    if v_el is not None and v_el.text and v_el.text.isdigit():
                        idx = int(v_el.text)
                        if 0 <= idx < len(shared_strings):
                            return shared_strings[idx]
                is_el = cell_el.find(_qname(SPREADSHEETML_NS, "is"))
                if is_el is not None:
                    tnode = is_el.find(_qname(SPREADSHEETML_NS, "t"))
                    return tnode.text or "" if tnode is not None else ""
                v_el = cell_el.find(_qname(SPREADSHEETML_NS, "v"))
                return v_el.text or "" if v_el is not None else ""

            for row_el in sheet_data.findall(_qname(SPREADSHEETML_NS, "row")):
                r = row_el.attrib.get("r")
                if not r or not r.isdigit():
                    continue
                rn = int(r)
                if rn > 60:
                    break
                for cell_el in row_el.findall(_qname(SPREADSHEETML_NS, "c")):
                    txt = _normalize_header(cell_text(cell_el))
                    if txt == "upc":
                        header_row = rn
                        raise StopIteration
        except StopIteration:
            pass
        except Exception:
            pass

        start_row = header_row + 1
        last_col = 8  # A-H

        # Find template row (first data row) to clone styles
        template_row_el = None
        for row_el in sheet_data.findall(_qname(SPREADSHEETML_NS, "row")):
            if row_el.attrib.get("r") == str(start_row):
                template_row_el = row_el
                break
        if template_row_el is None:
            # Fallback to the next row after header if exact row isn't present
            for row_el in sheet_data.findall(_qname(SPREADSHEETML_NS, "row")):
                r = row_el.attrib.get("r")
                if r and r.isdigit() and int(r) > header_row:
                    template_row_el = row_el
                    start_row = int(r)
                    break
        if template_row_el is None:
            raise Exception("La plantilla debe tener una fila de datos formateada (fila modelo) debajo de los encabezados")

        # Detect Total Price formula from any nearby model row (often starts at row 11 in some templates).
        total_price_formula = None
        try:
            for row_el in sheet_data.findall(_qname(SPREADSHEETML_NS, "row")):
                r = row_el.attrib.get("r")
                if not r or not r.isdigit():
                    continue
                rn = int(r)
                if rn < start_row or rn > start_row + 30:
                    continue
                for c in row_el.findall(_qname(SPREADSHEETML_NS, "c")):
                    if _cell_col_letters(c.attrib.get("r", "")) != "H":
                        continue
                    f_el = c.find(_qname(SPREADSHEETML_NS, "f"))
                    if f_el is not None and f_el.text:
                        total_price_formula = f_el.text
                        raise StopIteration
        except StopIteration:
            pass
        except Exception:
            total_price_formula = None

        # Build a map of cell elements by column for the template row
        def build_cell_map(row_el: ET.Element, row_num: int):
            cell_map = {}
            for cell_el in row_el.findall(_qname(SPREADSHEETML_NS, "c")):
                r = cell_el.attrib.get("r", "")
                if not r:
                    continue
                col_letters = "".join([ch for ch in r if ch.isalpha()])
                cell_map[col_letters] = cell_el
            return cell_map

        template_cell_map = build_cell_map(template_row_el, start_row)

        # Remove any existing data rows below 10 (to avoid duplications when regenerating)
        for row_el in list(sheet_data.findall(_qname(SPREADSHEETML_NS, "row"))):
            r = row_el.attrib.get("r")
            if r and r.isdigit() and int(r) >= start_row:
                sheet_data.remove(row_el)

        # Re-add rows: clone from template row for each item
        for i, item in enumerate(data):
            row_num = start_row + i
            new_row = pycopy.deepcopy(template_row_el)
            new_row.attrib["r"] = str(row_num)

            # Update cell refs for the new row
            for cell_el in new_row.findall(_qname(SPREADSHEETML_NS, "c")):
                r = cell_el.attrib.get("r", "")
                if not r:
                    continue
                col_letters = _cell_col_letters(r)
                cell_el.attrib["r"] = f"{col_letters}{row_num}"

            # Ensure columns A-H exist by cloning missing cells from template
            existing = {
                _cell_col_letters(c.attrib.get("r", "") or "")
                for c in new_row.findall(_qname(SPREADSHEETML_NS, "c"))
            }
            for col_idx in range(1, last_col + 1):
                col_letters = get_column_letter(col_idx)
                if col_letters in existing:
                    continue
                template_cell = template_cell_map.get(col_letters)
                if template_cell is not None:
                    cloned = pycopy.deepcopy(template_cell)
                    cloned.attrib["r"] = f"{col_letters}{row_num}"
                    new_row.append(cloned)
                else:
                    # Create a minimal cell if the template row didn't include it.
                    new_cell = ET.Element(_qname(SPREADSHEETML_NS, "c"), {"r": f"{col_letters}{row_num}"})
                    new_row.append(new_cell)

            # Set values (A-F). Leave G (Qty) empty and keep H formula/style from template.
            # Accept multiple key variants (some callers use lowercase keys)
            upc = item.get("UPC") or item.get("upc") or ""
            sku = item.get("Sku") or item.get("sku") or ""
            brand = item.get("Brand") or item.get("brand") or ""
            title = item.get("Title Product") or item.get("title") or item.get("description") or ""
            price = item.get("price") if ("price" in item) else item.get("Price")
            type_val = item.get("Type") or item.get("type") or "Available"

            # helper to find a cell by column
            def cell_by_col(col_letters: str):
                for c in new_row.findall(_qname(SPREADSHEETML_NS, "c")):
                    r = c.attrib.get("r", "")
                    if _cell_col_letters(r) == col_letters:
                        return c
                # As a fallback, create the cell
                c = ET.Element(_qname(SPREADSHEETML_NS, "c"), {"r": f"{col_letters}{row_num}"})
                new_row.append(c)
                return c

            def set_text(col_letter: str, value: str):
                value = "" if value is None else str(value)
                cell = cell_by_col(col_letter)
                if value == "":
                    _clear_cell_value(cell)
                    return
                _set_cell_inline_str(cell, value)

            set_text("A", str(upc))
            set_text("B", str(sku))
            set_text("C", str(brand))
            set_text("D", str(title))
            if price is None or price == "":
                _clear_cell_value(cell_by_col("E"))
            else:
                _set_cell_number(cell_by_col("E"), price)
            set_text("F", str(type_val))
            _clear_cell_value(cell_by_col("G"))

            # Ensure Total Price formula exists for every generated row.
            # Some templates have H10 as a literal 0 and formula starts at H11.
            if total_price_formula:
                _set_cell_formula(cell_by_col("H"), total_price_formula)

            # Ensure <c> elements are sorted by column (Excel can drop values otherwise)
            _sort_row_cells_in_place(new_row)

            sheet_data.append(new_row)

        last_data_row = max(start_row, start_row + len(data) - 1)

        print(f"[EXCEL-TEMPLATE] Wrote {len(data)} rows. last_data_row={last_data_row}")

        # Update worksheet dimension to avoid Excel Online weirdness
        dim_el = root.find(_qname(SPREADSHEETML_NS, "dimension"))
        if dim_el is not None:
            try:
                ref = dim_el.attrib.get("ref") or ""
                m = re.match(r"([A-Z]{1,3})\d+:([A-Z]{1,3})\d+", ref)
                end_col = m.group(2) if m else "L"
                dim_el.attrib["ref"] = f"A1:{end_col}{max(header_row, last_data_row)}"
            except Exception:
                dim_el.attrib["ref"] = f"A1:L{max(header_row, last_data_row)}"

        # Update autofilter if present (preserve original columns)
        auto_filter = root.find(_qname(SPREADSHEETML_NS, "autoFilter"))
        if auto_filter is not None:
            try:
                af_ref = auto_filter.attrib.get("ref") or ""
                m = re.match(r"([A-Z]{1,3})\d+:([A-Z]{1,3})\d+", af_ref)
                start_col = m.group(1) if m else "A"
                end_col = m.group(2) if m else "H"
                auto_filter.attrib["ref"] = f"{start_col}{header_row}:{end_col}{last_data_row}"
            except Exception:
                auto_filter.attrib["ref"] = f"A{header_row}:H{last_data_row}"

        # Update table ranges referenced by this worksheet via tableParts + rels.
        patched_tables = {}
        try:
            table_parts_el = root.find(_qname(SPREADSHEETML_NS, "tableParts"))
            if table_parts_el is not None:
                # Resolve sheet rels to table xml targets
                sheet_file = sheet_xml_path.split("/")[-1]
                sheet_rels_path = f"xl/worksheets/_rels/{sheet_file}.rels"
                rel_map = {}
                if sheet_rels_path in zin.namelist():
                    rels_xml = zin.read(sheet_rels_path)
                    rels_root = ET.fromstring(rels_xml)
                    for rel in rels_root.findall(_qname(REL_NS, "Relationship")):
                        rid = rel.attrib.get("Id")
                        target = rel.attrib.get("Target")
                        if rid and target:
                            rel_map[rid] = target

                for tp in table_parts_el.findall(_qname(SPREADSHEETML_NS, "tablePart")):
                    rid = tp.attrib.get(f"{{{OFFICEDOC_REL_NS}}}id")
                    if not rid:
                        continue
                    target = rel_map.get(rid)
                    if not target:
                        continue
                    # Normalize target to a zip path
                    target = target.lstrip("/")
                    if target.startswith("../"):
                        target = "xl/" + target[3:]
                    if not target.startswith("xl/"):
                        target = "xl/" + target
                    if target not in zin.namelist():
                        continue

                    table_xml = zin.read(target)
                    _register_namespaces_from_xml(table_xml)
                    table_root = ET.fromstring(table_xml)

                    # Preserve original table columns, only expand rows.
                    ref0 = table_root.attrib.get("ref") or "A1:H1"
                    mref = re.match(r"([A-Z]{1,3})(\d+):([A-Z]{1,3})(\d+)", ref0)
                    start_col = mref.group(1) if mref else "A"
                    end_col = mref.group(3) if mref else "H"
                    # Keep the original relationship between table ref end-row and autoFilter end-row.
                    # Many templates have a totals row: table ref includes it, autoFilter excludes it.
                    table_end_delta = 0
                    try:
                        if mref:
                            original_table_end_row = int(mref.group(4))
                            af0 = None
                            af_el0 = table_root.find(_qname(SPREADSHEETML_NS, "autoFilter"))
                            if af_el0 is not None:
                                af0 = af_el0.attrib.get("ref")
                            maf = re.match(r"([A-Z]{1,3})(\d+):([A-Z]{1,3})(\d+)", af0 or "")
                            if maf:
                                original_auto_end_row = int(maf.group(4))
                                table_end_delta = max(0, original_table_end_row - original_auto_end_row)
                    except Exception:
                        table_end_delta = 0

                    new_table_end_row = last_data_row + table_end_delta
                    table_root.attrib["ref"] = f"{start_col}{header_row}:{end_col}{new_table_end_row}"

                    table_af = table_root.find(_qname(SPREADSHEETML_NS, "autoFilter"))
                    if table_af is None:
                        table_af = ET.SubElement(table_root, _qname(SPREADSHEETML_NS, "autoFilter"))
                    # Filter should cover header+data rows (exclude totals row if present)
                    table_af.attrib["ref"] = f"{start_col}{header_row}:{end_col}{last_data_row}"
                    for fc in list(table_af.findall(_qname(SPREADSHEETML_NS, "filterColumn"))):
                        table_af.remove(fc)

                    patched_tables[target] = ET.tostring(table_root, encoding="utf-8", xml_declaration=True)

                if patched_tables:
                    # Log only once (avoid spam)
                    sample_ref = next(iter(patched_tables.keys()))
                    print(f"[EXCEL-TEMPLATE] Patched {len(patched_tables)} table(s) (e.g. {sample_ref})")
        except Exception as e:
            print(f"[EXCEL-TEMPLATE] Could not patch tables: {e}")

        patched_shared_strings = None

        # Write zip: copy everything, replace patched parts
        for info in zin.infolist():
            name = info.filename
            if name == "xl/calcChain.xml":
                continue
            if name == workbook_xml_path and patched_workbook_xml is not None:
                zout.writestr(name, patched_workbook_xml)
                continue
            if name == workbook_rels_path:
                zout.writestr(name, patched_workbook_rels)
                continue
            if name in patched_tables:
                zout.writestr(name, patched_tables[name])
                continue
            if name == sheet_xml_path:
                # Fix formulas that depend on row index (notably Total Price in column H)
                # We do this right before serialization to cover any newly added rows.
                for row_el in sheet_data.findall(_qname(SPREADSHEETML_NS, "row")):
                    r = row_el.attrib.get("r")
                    if not r or not r.isdigit():
                        continue
                    rn = int(r)
                    if rn < start_row:
                        continue
                    for cell_el in row_el.findall(_qname(SPREADSHEETML_NS, "c")):
                        ref = cell_el.attrib.get("r", "")
                        if _cell_col_letters(ref) == "H":
                            _update_cell_formula_row(cell_el, rn)

                    _sort_row_cells_in_place(row_el)

                patched_sheet = ET.tostring(root, encoding="utf-8", xml_declaration=True)

                # Restore original worksheet tag (fixes missing xmlns for Ignorable prefixes)
                if original_worksheet_open_tag:
                    try:
                        m2 = re.search(br"<worksheet\b[^>]*>", patched_sheet, flags=re.DOTALL)
                        if m2:
                            patched_sheet = patched_sheet.replace(m2.group(0), original_worksheet_open_tag, 1)
                    except Exception:
                        pass

                zout.writestr(name, patched_sheet)
                continue
            zout.writestr(info, zin.read(name))

    out_mem.seek(0)
    file_bytes = out_mem.read()

    # Lightweight validation/logging (helps debug empty-on-SharePoint cases)
    try:
        with zipfile.ZipFile(BytesIO(file_bytes), "r") as zchk:
            parts = zchk.namelist()
            print(f"[EXCEL-TEMPLATE] Output parts={len(parts)} size={len(file_bytes)}")

            if "xl/tables/table1.xml" in parts:
                troot = ET.fromstring(zchk.read("xl/tables/table1.xml"))
                print(f"[EXCEL-TEMPLATE] Output table ref={troot.attrib.get('ref')}")
            # We intentionally do not rely on sharedStrings for values (strings are inlineStr now).

            sroot = ET.fromstring(zchk.read(sheet_xml_path))
            sd = sroot.find(_qname(SPREADSHEETML_NS, "sheetData"))
            if sd is not None:
                rows = [r.attrib.get('r') for r in sd.findall(_qname(SPREADSHEETML_NS,'row')) if r.attrib.get('r') and r.attrib.get('r').isdigit()]
                if rows:
                    print(f"[EXCEL-TEMPLATE] Output sheet rows min={min(map(int,rows))} max={max(map(int,rows))} count={len(rows)}")

                # Sample key cells to confirm values really exist
                def get_cell_value(cell_ref: str):
                    if sd is None:
                        return None
                    # Locate row by number
                    m = re.match(r"([A-Z]{1,3})(\d+)$", cell_ref)
                    if not m:
                        return None
                    col, rn = m.group(1), m.group(2)
                    row_el = None
                    for r in sd.findall(_qname(SPREADSHEETML_NS, "row")):
                        if r.attrib.get("r") == rn:
                            row_el = r
                            break
                    if row_el is None:
                        return None
                    cell_el = None
                    for c in row_el.findall(_qname(SPREADSHEETML_NS, "c")):
                        if c.attrib.get("r") == cell_ref:
                            cell_el = c
                            break
                    if cell_el is None:
                        return None
                    t = cell_el.attrib.get("t")
                    v_el = cell_el.find(_qname(SPREADSHEETML_NS, "v"))
                    is_el = cell_el.find(_qname(SPREADSHEETML_NS, "is"))
                    if v_el is not None:
                        return {"t": t, "v": (v_el.text[:80] if v_el.text else v_el.text)}
                    if is_el is not None:
                        tnode = is_el.find(_qname(SPREADSHEETML_NS, "t"))
                        return {"t": "inlineStr", "v": (tnode.text[:80] if tnode is not None and tnode.text else None)}
                    return {"t": t, "v": None}

                print(f"[EXCEL-TEMPLATE] Sample A9={get_cell_value('A9')} A10={get_cell_value('A10')} B10={get_cell_value('B10')} E10={get_cell_value('E10')} H10={get_cell_value('H10')}")
    except Exception as e:
        print(f"[EXCEL-TEMPLATE] Output validation failed: {e}")

    file_path, final_name = save_file(file_bytes, file_name, user_identifier)
    return file_path, final_name


def _generate_from_template(
    template_path: str,
    data,
    file_name: str,
    list_title: str,
    user_identifier: str,
):
    # We avoid re-saving the template with openpyxl because it can break tables/refs/images.
    return _generate_from_template_zip(template_path, data, file_name, list_title, user_identifier)


def _generate_from_scratch(
    data,
    file_name: str,
    list_title: str,
    user_identifier: str,
):
    wb = Workbook()
    ws = wb.active
    ws.title = "Price List"

    ws["A1"] = list_title
    headers = ["UPC", "Sku", "Brand", "Title Product", "price", "Type", "Qty", "Total Price"]
    for col_num, header in enumerate(headers, 1):
        ws.cell(row=2, column=col_num, value=header)

    start_row = 3
    for i, item in enumerate(data):
        row_num = start_row + i
        ws.cell(row=row_num, column=1, value=item.get("UPC"))
        ws.cell(row=row_num, column=2, value=item.get("Sku"))
        ws.cell(row=row_num, column=3, value=item.get("Brand"))
        ws.cell(row=row_num, column=4, value=item.get("Title Product"))
        ws.cell(row=row_num, column=5, value=item.get("price"))
        ws.cell(row=row_num, column=6, value=item.get("Type") or "Available")
        ws.cell(row=row_num, column=7, value="")
        ws.cell(row=row_num, column=8, value=f'=IF(G{row_num}="","",G{row_num}*E{row_num})')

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
