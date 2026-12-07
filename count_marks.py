"""Reads the marking workbook and counts marks per sheet and per column.
Usage: python3 count_marks.py photosynthesis_light_reactions_marking_sheet.xlsx
Looks for the header cells 'Mark A' and 'Mark B' and sums the numeric marks beneath them."""
import sys
from openpyxl import load_workbook

path = sys.argv[1] if len(sys.argv) > 1 else "photosynthesis_light_reactions_marking_sheet.xlsx"
wb = load_workbook(path, data_only=True)
for ws in wb.worksheets:
    header_row = None
    cols = {}
    for row in ws.iter_rows():
        for c in row:
            if c.value in ("Mark A", "Mark B"):
                header_row = c.row
                cols[c.value] = c.column
        if cols:
            break
    if not cols:
        continue
    print(f"Sheet: {ws.title}")
    for name, col in cols.items():
        marks = [ws.cell(row=r, column=col).value for r in range(header_row + 1, ws.max_row + 1)]
        marks = [m for m in marks if isinstance(m, (int, float))]
        print(f"  {name}: {sum(marks)} out of {len(marks)} ({len(marks)} answers marked)")
