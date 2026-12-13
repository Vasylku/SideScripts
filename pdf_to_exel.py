import tabula
import pandas as pd
import re
import tkinter as tk
from tkinter import filedialog

def sum_by_keyword():
    root = tk.Tk()
    root.withdraw()
    root.update()

    pdf_path = filedialog.askopenfilename(
        title="Select PDF file",
        filetypes=[("PDF files", "*.pdf")]
    )

    if not pdf_path:
        print("❌ No PDF selected.")
        return

    keyword = input("Enter keyword to sum (e.g. Tips, Trip Earnings): ").strip()

    if not keyword:
        print("❌ No keyword entered.")
        return

    print("\n📄 Extracting tables...")

    tables = tabula.read_pdf(
        pdf_path,
        pages="all",
        stream=True,
        guess=False,
        multiple_tables=True
    )

    total = 0.0
    matches = 0

    for table in tables:
        for _, row in table.iterrows():
            row_text = " ".join(str(v) for v in row.values)

            if keyword.lower() in row_text.lower():
                # Extract dollar amount like +$11.19 or 11.19
                match = re.search(r"\+?\$?([\d,]+\.\d{2})", row_text)
                if match:
                    value = float(match.group(1).replace(",", ""))
                    total += value
                    matches += 1

    print("\n✅ DONE")
    print(f"🔎 Keyword: {keyword}")
    print(f"📌 Matching rows: {matches}")
    print(f"💰 Total: ${total:,.2f}")

if __name__ == "__main__":
    sum_by_keyword()
