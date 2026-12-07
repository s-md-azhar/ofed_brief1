# AI answer-marking test: Photosynthesis, the light-dependent reactions

A small test of how an AI assistant answers questions on one narrow topic, marked against a written answer key.

## Files

| File | What it is |
|---|---|
| `photosynthesis_light_reactions_marking_sheet.xlsx` | The marking spreadsheet (see sheets below) |
| `count_marks.py` | Python script that reads the spreadsheet and counts the marks |

## Spreadsheet sheets

- **Photosynthesis-Light reactions**: 20 questions (8 recall, 6 calculation, 6 explain-why) with the columns Question, Correct answer, Source page, Assistant A, Assistant B, Mark A, Mark B, What went wrong. The marking rule is at the top of the sheet.
- **Harder + prompt test**: 10 harder questions answered with a plain prompt (A) and with "Show your working" added (B).
- **Mistake groups**: counts for wrong fact, wrong calculation, made-up source and missed the question, plus three tips.
- **Read me**: question map, tool and date notes, and totals.

## How to run the script

Requires Python 3 and `openpyxl`.

```
pip install openpyxl
python3 count_marks.py photosynthesis_light_reactions_marking_sheet.xlsx
```

The script finds the "Mark A" and "Mark B" columns on each sheet and adds up the numeric marks. Expected output:

```
Sheet: Photosynthesis-Light reactions
  Mark A: 20 out of 20 (20 answers marked)
  Mark B: 20 out of 20 (20 answers marked)
Sheet: Harder + prompt test
  Mark A: 10 out of 10 (10 answers marked)
  Mark B: 10 out of 10 (10 answers marked)
```

## Marking rule

1 = right, 0.5 = right idea but a wrong number or a missing step, 0 = wrong. Marked against the "Correct answer" column.

## Limitations

- Tool: Claude Sonnet 5.5, 07 Dec 2026. Both Assistant A and Assistant B were written by the same assistant in one chat, not by two different tools.
- The answer key was visible while the replies were written, so full marks say little about how an assistant behaves without it.
- The page numbers in the "Source page" column are placeholders, not from a real textbook.
