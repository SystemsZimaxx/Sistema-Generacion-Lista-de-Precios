from __future__ import annotations

import re
import sys
import zipfile
from pathlib import Path


def inspect_xlsx(path: Path) -> None:
    print(f"file={path} size={path.stat().st_size}")

    with zipfile.ZipFile(path, "r") as z:
        names = z.namelist()
        print(f"zip_parts={len(names)}")
        for need in ("[Content_Types].xml", "xl/workbook.xml", "xl/worksheets/sheet1.xml"):
            print(f"has_{need}={need in names}")

        sheet = z.read("xl/worksheets/sheet1.xml")
        print(f"sheet1_xml_bytes={len(sheet)}")
        head = sheet[:2000].decode("utf-8", errors="ignore")
        root_tag = head.split(">", 1)[0] + ">"
        print("root_tag_snippet=", root_tag)

        m = re.search(r"mc:Ignorable=\"([^\"]+)\"", head)
        ignorable = m.group(1) if m else None
        print("mc_ignorable=", ignorable)
        if ignorable:
            for pfx in ignorable.split():
                decl = re.search(rf"xmlns:{re.escape(pfx)}=\"", head)
                print(f"decl_{pfx}={bool(decl)}")

        row_count = sheet.count(b"<row")
        print("row_tags=", row_count)


def main(argv: list[str]) -> int:
    if len(argv) >= 2:
        path = Path(argv[1])
    else:
        candidates = list(Path("local_exports").glob("*.xlsx"))
        if not candidates:
            print("No xlsx found in local_exports and no path provided")
            return 2
        path = max(candidates, key=lambda p: p.stat().st_mtime)

    if not path.exists():
        print(f"File not found: {path}")
        return 2

    inspect_xlsx(path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
