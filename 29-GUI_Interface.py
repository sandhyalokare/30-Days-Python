import tkinter as tk
from tkinter import filedialog, messagebox
import pandas as pd
import os


# -----------------------------
# Browse Input Excel File
# -----------------------------
def browse_input():
    file_path = filedialog.askopenfilename(
        title="Select Raw Excel File",
        filetypes=[
            ("Excel Files", "*.xlsx *.xls"),
            ("All Files", "*.*")
        ]
    )

    if file_path:
        input_path.set(file_path)


# -----------------------------
# Browse Output Folder
# -----------------------------
def browse_output():
    folder_path = filedialog.askdirectory(
        title="Select Output Folder"
    )

    if folder_path:
        output_path.set(folder_path)


# -----------------------------
# Reset Paths
# -----------------------------
def reset_paths():
    input_path.set("")
    output_path.set("")


# -----------------------------
# Reset Checkboxes
# -----------------------------
def reset_checkboxes():
    remove_duplicates.set(False)
    remove_blank_rows.set(False)
    remove_spaces.set(False)
    title_case.set(False)


# -----------------------------
# Clean Data
# -----------------------------
def clean_data():

    input_file = input_path.get()
    output_folder = output_path.get()

    # Check input file
    if not input_file:
        messagebox.showerror(
            "Error",
            "Please select an input Excel file."
        )
        return

    # Check output folder
    if not output_folder:
        messagebox.showerror(
            "Error",
            "Please select an output folder."
        )
        return

    # Check whether at least one option is selected
    if not any([
        remove_duplicates.get(),
        remove_blank_rows.get(),
        remove_spaces.get(),
        title_case.get()
    ]):
        messagebox.showwarning(
            "Warning",
            "Please select at least one data-cleaning option."
        )
        return

    try:

        # Read Excel file
        df = pd.read_excel(input_file)

        # ---------------------------------
        # 1. Remove Duplicate Rows
        # ---------------------------------
        if remove_duplicates.get():
            df = df.drop_duplicates()

        # ---------------------------------
        # 2. Remove Blank Rows
        # ---------------------------------
        if remove_blank_rows.get():
            df = df.dropna(how="all")

        # ---------------------------------
        # Find Text Columns
        # ---------------------------------
        text_columns = df.select_dtypes(
            include=["object", "string"]
        ).columns

        # ---------------------------------
        # 3. Remove Leading & Trailing Spaces
        # ---------------------------------
        if remove_spaces.get():

            for column in text_columns:
                df[column] = df[column].apply(
                    lambda x: x.strip()
                    if isinstance(x, str)
                    else x
                )

        # ---------------------------------
        # 4. Convert Text to Title Case
        # ---------------------------------
        if title_case.get():

            for column in text_columns:
                df[column] = df[column].apply(
                    lambda x: x.title()
                    if isinstance(x, str)
                    else x
                )

        # ---------------------------------
        # Create Output File
        # ---------------------------------
        output_file = os.path.join(
            output_folder,
            "Cleaned_Data.xlsx"
        )

        # Save cleaned Excel file
        df.to_excel(
            output_file,
            index=False
        )

        messagebox.showinfo(
            "Success",
            f"Data cleaned successfully!\n\n"
            f"Output file:\n{output_file}"
        )

    except Exception as e:

        messagebox.showerror(
            "Error",
            f"Something went wrong:\n\n{str(e)}"
        )


# =====================================================
# GUI WINDOW
# =====================================================

root = tk.Tk()

root.title("Dynamic Excel Data Cleaning Automation")

root.geometry("750x600")

root.resizable(False, False)


# =====================================================
# Variables
# =====================================================

input_path = tk.StringVar()
output_path = tk.StringVar()

remove_duplicates = tk.BooleanVar()
remove_blank_rows = tk.BooleanVar()
remove_spaces = tk.BooleanVar()
title_case = tk.BooleanVar()


# =====================================================
# Title
# =====================================================

title_label = tk.Label(
    root,
    text="Excel Data Cleaning Automation",
    font=("Arial", 20, "bold")
)

title_label.pack(pady=20)


# =====================================================
# INPUT FILE SECTION
# =====================================================

input_frame = tk.LabelFrame(
    root,
    text="Input Excel File",
    font=("Arial", 12, "bold"),
    padx=15,
    pady=15
)

input_frame.pack(
    fill="x",
    padx=30,
    pady=10
)


input_entry = tk.Entry(
    input_frame,
    textvariable=input_path,
    width=65
)

input_entry.grid(
    row=0,
    column=0,
    padx=5
)


input_button = tk.Button(
    input_frame,
    text="Browse",
    width=12,
    command=browse_input
)

input_button.grid(
    row=0,
    column=1,
    padx=5
)


# =====================================================
# OUTPUT FOLDER SECTION
# =====================================================

output_frame = tk.LabelFrame(
    root,
    text="Output Folder",
    font=("Arial", 12, "bold"),
    padx=15,
    pady=15
)

output_frame.pack(
    fill="x",
    padx=30,
    pady=10
)


output_entry = tk.Entry(
    output_frame,
    textvariable=output_path,
    width=65
)

output_entry.grid(
    row=0,
    column=0,
    padx=5
)


output_button = tk.Button(
    output_frame,
    text="Browse",
    width=12,
    command=browse_output
)

output_button.grid(
    row=0,
    column=1,
    padx=5
)


# =====================================================
# DATA CLEANING OPTIONS
# =====================================================

options_frame = tk.LabelFrame(
    root,
    text="Data Cleaning Options",
    font=("Arial", 12, "bold"),
    padx=20,
    pady=15
)

options_frame.pack(
    fill="x",
    padx=30,
    pady=10
)


checkbox1 = tk.Checkbutton(
    options_frame,
    text="Remove duplicate rows",
    variable=remove_duplicates,
    font=("Arial", 11)
)

checkbox1.grid(
    row=0,
    column=0,
    sticky="w",
    pady=5
)


checkbox2 = tk.Checkbutton(
    options_frame,
    text="Remove blank rows",
    variable=remove_blank_rows,
    font=("Arial", 11)
)

checkbox2.grid(
    row=1,
    column=0,
    sticky="w",
    pady=5
)


checkbox3 = tk.Checkbutton(
    options_frame,
    text="Remove leading and trailing spaces from text columns",
    variable=remove_spaces,
    font=("Arial", 11)
)

checkbox3.grid(
    row=2,
    column=0,
    sticky="w",
    pady=5
)


checkbox4 = tk.Checkbutton(
    options_frame,
    text="Convert text columns to Title Case",
    variable=title_case,
    font=("Arial", 11)
)

checkbox4.grid(
    row=3,
    column=0,
    sticky="w",
    pady=5
)


# =====================================================
# BUTTON SECTION
# =====================================================

button_frame = tk.Frame(root)

button_frame.pack(pady=25)


clean_button = tk.Button(
    button_frame,
    text="Clean Data",
    command=clean_data,
    width=18,
    height=2,
    font=("Arial", 11, "bold")
)

clean_button.grid(
    row=0,
    column=0,
    padx=10
)


reset_paths_button = tk.Button(
    button_frame,
    text="Reset Paths",
    command=reset_paths,
    width=18,
    height=2,
    font=("Arial", 11)
)

reset_paths_button.grid(
    row=0,
    column=1,
    padx=10
)


reset_checkbox_button = tk.Button(
    button_frame,
    text="Reset Checkboxes",
    command=reset_checkboxes,
    width=18,
    height=2,
    font=("Arial", 11)
)

reset_checkbox_button.grid(
    row=0,
    column=2,
    padx=10
)


# =====================================================
# START GUI
# =====================================================

root.mainloop()