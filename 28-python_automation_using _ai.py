import os
import pandas as pd


def csv_to_excel():
    # Ask user for folder path
    folder_path = input("Paste the folder path containing CSV files: ").strip()

    # Remove quotes if user pasted the path with quotes
    folder_path = folder_path.strip('"').strip("'")

    # Check whether folder exists
    if not os.path.isdir(folder_path):
        print("❌ The folder path is not valid.")
        return

    # Find all CSV files
    csv_files = [
        file for file in os.listdir(folder_path)
        if file.lower().endswith(".csv")
    ]

    # Check whether CSV files exist
    if not csv_files:
        print("❌ No CSV files found in the selected folder.")
        return

    # Output Excel file path
    output_file = os.path.join(
        folder_path,
        "All_CSV_Converted_Into_Sheets.xlsx"
    )

    # Create Excel workbook
    with pd.ExcelWriter(output_file, engine="openpyxl") as writer:

        for csv_file in csv_files:

            csv_path = os.path.join(folder_path, csv_file)

            # Read CSV
            df = pd.read_csv(csv_path)

            # Remove .csv extension for sheet name
            sheet_name = os.path.splitext(csv_file)[0]

            # Excel sheet names have a maximum length of 31 characters
            sheet_name = sheet_name[:31]

            # Write CSV data to separate sheet
            df.to_excel(
                writer,
                sheet_name=sheet_name,
                index=False
            )

            print(f"✅ Added: {csv_file}")

    print("\n----------------------------------------")
    print("🎉 Conversion completed successfully!")
    print(f"📁 Excel file saved at:")
    print(output_file)
    print("----------------------------------------")


# Run the program
if __name__ == "__main__":
    csv_to_excel()