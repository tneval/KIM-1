
import pandas as pd
import os
import sys
import re

def main():
    if len(sys.argv) < 2:
        print("Usage: python excel_to_csv.py <excel_file>")
        sys.exit(1)

    excel_file = sys.argv[1]

    if not os.path.isfile(excel_file):
        print(f"Error: File not found: {excel_file}")
        sys.exit(1)

    # Create output directory next to the Excel file
    base_dir = os.path.dirname(os.path.abspath(excel_file))
    output_dir = os.path.join(
        base_dir,
        os.path.splitext(os.path.basename(excel_file))[0] + "_csv"
    )
    os.makedirs(output_dir, exist_ok=True)

    # Read all sheets
    sheets = pd.read_excel(excel_file, sheet_name=None)

    # Export each sheet
    for sheet_name, df in sheets.items():
        # Make sheet name safe for filenames
        safe_name = re.sub(r'[<>:"/\\|?*]', '_', sheet_name)

        output_file = os.path.join(output_dir, f"{safe_name}.csv")
        df.to_csv(output_file, index=False, encoding="utf-8-sig")

        print(f"Created: {output_file}")

    print(f"\nConversion completed! {len(sheets)} sheets exported.")

if __name__ == "__main__":
    main()
