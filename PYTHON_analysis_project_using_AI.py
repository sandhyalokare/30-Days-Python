"""
=============================================================
                 CORPORATE DATA ANALYZER
=============================================================

Professional desktop data analysis application.

Technology:
    - Python
    - Tkinter
    - Pandas
    - Matplotlib

Features:
    1. CSV / Excel file selection
    2. Separate Read button
    3. Dataset information
    4. Automatic text/numeric column detection
    5. GroupBy + aggregation
    6. Report preview inside GUI
    7. Excel / CSV report export
    8. Bar / Column / Line / Pie charts
    9. Chart preview inside GUI
    10. PNG chart export
    11. Responsive GUI
    12. Large report/chart preview area
    13. Error handling
    14. PyInstaller compatible

Required packages:

    pip install pandas openpyxl matplotlib

Run:

    python corporate_data_analyzer.py

Create EXE:

    pyinstaller --onefile --windowed corporate_data_analyzer.py

=============================================================
"""

import re
from pathlib import Path
from datetime import datetime

import tkinter as tk
from tkinter import ttk
from tkinter import filedialog
from tkinter import messagebox

import pandas as pd

import matplotlib

# Required for embedding Matplotlib into Tkinter
matplotlib.use("TkAgg")

from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg


# =============================================================
# MAIN APPLICATION CLASS
# =============================================================

class CorporateDataAnalyzer:

    def __init__(self, root):

        self.root = root

        # -----------------------------------------------------
        # Window configuration
        # -----------------------------------------------------

        self.root.title(
            "Corporate Data Analyzer - Report + Chart + Export"
        )

        # Detect screen size
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()

        # Initial window size
        window_width = int(screen_width * 0.90)
        window_height = int(screen_height * 0.90)

        # Reasonable limits
        window_width = max(
            1000,
            min(window_width, 1500)
        )

        window_height = max(
            650,
            min(window_height, 950)
        )

        # Center window
        x_position = (
            screen_width - window_width
        ) // 2

        y_position = (
            screen_height - window_height
        ) // 2

        self.root.geometry(
            f"{window_width}x{window_height}"
            f"+{x_position}+{y_position}"
        )

        # Minimum window size
        self.root.minsize(
            950,
            600
        )

        # -----------------------------------------------------
        # Application variables
        # -----------------------------------------------------

        self.file_path = None

        self.df = None

        self.analysis_df = None

        self.report_df = None

        self.numeric_columns = []

        self.text_columns = []

        self.chart_figure = None

        self.chart_canvas = None

        # -----------------------------------------------------
        # Tkinter variables
        # -----------------------------------------------------

        self.group_column_var = tk.StringVar()

        self.aggregation_var = tk.StringVar()

        self.value_column_var = tk.StringVar()

        self.report_export_var = tk.StringVar(
            value="Excel (.xlsx)"
        )

        self.chart_type_var = tk.StringVar(
            value="Bar"
        )

        self.status_var = tk.StringVar(
            value="Ready"
        )

        # -----------------------------------------------------
        # Configure styles
        # -----------------------------------------------------

        self.configure_styles()

        # -----------------------------------------------------
        # Build interface
        # -----------------------------------------------------

        self.build_gui()

        # -----------------------------------------------------
        # Window close event
        # -----------------------------------------------------

        self.root.protocol(
            "WM_DELETE_WINDOW",
            self.on_close
        )

    # =========================================================
    # STYLE
    # =========================================================

    def configure_styles(self):

        style = ttk.Style()

        try:
            style.theme_use("clam")
        except Exception:
            pass

        # Title
        style.configure(
            "Title.TLabel",
            font=(
                "Segoe UI",
                22,
                "bold"
            )
        )

        # Section labels
        style.configure(
            "Section.TLabelframe.Label",
            font=(
                "Segoe UI",
                10,
                "bold"
            )
        )

        # Section frame
        style.configure(
            "Section.TLabelframe",
            padding=7
        )

        # Normal labels
        style.configure(
            "TLabel",
            font=(
                "Segoe UI",
                9
            )
        )

        # Buttons
        style.configure(
            "TButton",
            font=(
                "Segoe UI",
                9
            ),
            padding=(
                10,
                5
            )
        )

        # Important buttons
        style.configure(
            "Accent.TButton",
            font=(
                "Segoe UI",
                9,
                "bold"
            ),
            padding=(
                12,
                6
            )
        )

        # Combobox
        style.configure(
            "TCombobox",
            font=(
                "Segoe UI",
                9
            )
        )

        # Treeview
        style.configure(
            "Treeview",
            rowheight=28,
            font=(
                "Segoe UI",
                9
            )
        )

        # Treeview heading
        style.configure(
            "Treeview.Heading",
            font=(
                "Segoe UI",
                9,
                "bold"
            )
        )

    # =========================================================
    # BUILD GUI
    # =========================================================

    def build_gui(self):

        # =====================================================
        # MAIN OUTER FRAME
        # =====================================================

        outer = ttk.Frame(
            self.root,
            padding=10
        )

        outer.pack(
            fill="both",
            expand=True
        )

        # =====================================================
        # TITLE
        # =====================================================

        title = ttk.Label(
            outer,
            text="Corporate Data Analyzer",
            style="Title.TLabel"
        )

        title.pack(
            pady=(0, 7)
        )

        # =====================================================
        # FILE SELECTION
        # =====================================================

        file_frame = ttk.LabelFrame(
            outer,
            text=" File Selection ",
            style="Section.TLabelframe"
        )

        file_frame.pack(
            fill="x",
            pady=(0, 5)
        )

        # Entry column expands
        file_frame.columnconfigure(
            1,
            weight=1
        )

        ttk.Label(
            file_frame,
            text="Select CSV/Excel:"
        ).grid(
            row=0,
            column=0,
            padx=5,
            pady=4,
            sticky="w"
        )

        self.file_entry = ttk.Entry(
            file_frame,
            state="readonly"
        )

        self.file_entry.grid(
            row=0,
            column=1,
            padx=5,
            pady=4,
            sticky="ew"
        )

        ttk.Button(
            file_frame,
            text="Browse",
            command=self.browse_file
        ).grid(
            row=0,
            column=2,
            padx=4,
            pady=4
        )

        ttk.Button(
            file_frame,
            text="Read",
            style="Accent.TButton",
            command=self.read_file
        ).grid(
            row=0,
            column=3,
            padx=4,
            pady=4
        )

        # =====================================================
        # FILE INFORMATION
        # =====================================================

        info_frame = ttk.LabelFrame(
            outer,
            text=" File Information ",
            style="Section.TLabelframe"
        )

        info_frame.pack(
            fill="x",
            pady=(0, 5)
        )

        # IMPORTANT:
        # Small height so report preview gets most of the screen.
        self.file_info_text = tk.Text(
            info_frame,
            height=3,
            font=(
                "Consolas",
                9
            ),
            wrap="none",
            state="disabled",
            relief="flat"
        )

        self.file_info_text.pack(
            fill="x",
            padx=4,
            pady=2
        )

        # =====================================================
        # REPORT BUILDER
        # =====================================================

        report_builder = ttk.LabelFrame(
            outer,
            text=" Build Report (GroupBy + Aggregation) ",
            style="Section.TLabelframe"
        )

        report_builder.pack(
            fill="x",
            pady=(0, 5)
        )

        # Six responsive columns
        for column in range(6):

            report_builder.columnconfigure(
                column,
                weight=1
            )

        # -----------------------------------------------------
        # Group By
        # -----------------------------------------------------

        ttk.Label(
            report_builder,
            text="Group By:"
        ).grid(
            row=0,
            column=0,
            padx=4,
            pady=4,
            sticky="w"
        )

        self.group_combo = ttk.Combobox(
            report_builder,
            textvariable=self.group_column_var,
            state="readonly"
        )

        self.group_combo.grid(
            row=0,
            column=1,
            padx=4,
            pady=4,
            sticky="ew"
        )

        # -----------------------------------------------------
        # Aggregation
        # -----------------------------------------------------

        ttk.Label(
            report_builder,
            text="Aggregation:"
        ).grid(
            row=0,
            column=2,
            padx=4,
            pady=4,
            sticky="w"
        )

        self.aggregation_combo = ttk.Combobox(
            report_builder,
            textvariable=self.aggregation_var,
            state="readonly",
            values=[
                "Sum",
                "Mean",
                "Average",
                "Max",
                "Min",
                "Count",
                "Median"
            ]
        )

        self.aggregation_combo.grid(
            row=0,
            column=3,
            padx=4,
            pady=4,
            sticky="ew"
        )

        # -----------------------------------------------------
        # Value Column
        # -----------------------------------------------------

        ttk.Label(
            report_builder,
            text="Value Column:"
        ).grid(
            row=0,
            column=4,
            padx=4,
            pady=4,
            sticky="w"
        )

        self.value_combo = ttk.Combobox(
            report_builder,
            textvariable=self.value_column_var,
            state="readonly"
        )

        self.value_combo.grid(
            row=0,
            column=5,
            padx=4,
            pady=4,
            sticky="ew"
        )

        # -----------------------------------------------------
        # Preview Report
        # -----------------------------------------------------

        ttk.Button(
            report_builder,
            text="Preview Report",
            style="Accent.TButton",
            command=self.preview_report
        ).grid(
            row=1,
            column=0,
            columnspan=2,
            padx=4,
            pady=4,
            sticky="w"
        )

        # -----------------------------------------------------
        # Export format
        # -----------------------------------------------------

        ttk.Label(
            report_builder,
            text="Export As:"
        ).grid(
            row=1,
            column=2,
            padx=4,
            pady=4,
            sticky="e"
        )

        self.report_export_combo = ttk.Combobox(
            report_builder,
            textvariable=self.report_export_var,
            state="readonly",
            values=[
                "Excel (.xlsx)",
                "CSV (.csv)"
            ]
        )

        self.report_export_combo.grid(
            row=1,
            column=3,
            padx=4,
            pady=4,
            sticky="ew"
        )

        # -----------------------------------------------------
        # Export report
        # -----------------------------------------------------

        ttk.Button(
            report_builder,
            text="Export Report",
            command=self.export_report
        ).grid(
            row=1,
            column=4,
            columnspan=2,
            padx=4,
            pady=4,
            sticky="w"
        )

        # =====================================================
        # CHART BUILDER
        # =====================================================

        chart_builder = ttk.LabelFrame(
            outer,
            text=" Chart Builder ",
            style="Section.TLabelframe"
        )

        chart_builder.pack(
            fill="x",
            pady=(0, 5)
        )

        ttk.Label(
            chart_builder,
            text="Chart Type:"
        ).pack(
            side="left",
            padx=5,
            pady=3
        )

        self.chart_type_combo = ttk.Combobox(
            chart_builder,
            textvariable=self.chart_type_var,
            state="readonly",
            values=[
                "Bar",
                "Column",
                "Line",
                "Pie"
            ],
            width=15
        )

        self.chart_type_combo.pack(
            side="left",
            padx=5
        )

        ttk.Button(
            chart_builder,
            text="Preview Chart",
            style="Accent.TButton",
            command=self.preview_chart
        ).pack(
            side="left",
            padx=10
        )

        ttk.Button(
            chart_builder,
            text="Export Chart (PNG)",
            command=self.export_chart
        ).pack(
            side="left",
            padx=5
        )

        # =====================================================
        # LARGE OUTPUT AREA
        # =====================================================

        # This is the most important part.
        #
        # The notebook gets ALL remaining vertical space.
        # Therefore the Report Preview and Chart Preview
        # become much taller.

        notebook_frame = ttk.Frame(
            outer
        )

        notebook_frame.pack(
            fill="both",
            expand=True,
            pady=(3, 3)
        )

        # =====================================================
        # NOTEBOOK
        # =====================================================

        self.notebook = ttk.Notebook(
            notebook_frame
        )

        self.notebook.pack(
            fill="both",
            expand=True
        )

        # =====================================================
        # REPORT TAB
        # =====================================================

        self.report_tab = ttk.Frame(
            self.notebook,
            padding=5
        )

        self.notebook.add(
            self.report_tab,
            text="  Report Preview  "
        )

        self.report_tab.rowconfigure(
            0,
            weight=1
        )

        self.report_tab.columnconfigure(
            0,
            weight=1
        )

        self.create_report_table()

        # =====================================================
        # CHART TAB
        # =====================================================

        self.chart_tab = ttk.Frame(
            self.notebook,
            padding=5
        )

        self.notebook.add(
            self.chart_tab,
            text="  Chart Preview  "
        )

        self.chart_tab.rowconfigure(
            0,
            weight=1
        )

        self.chart_tab.columnconfigure(
            0,
            weight=1
        )

        self.chart_container = ttk.Frame(
            self.chart_tab
        )

        self.chart_container.grid(
            row=0,
            column=0,
            sticky="nsew"
        )

        # =====================================================
        # STATUS BAR
        # =====================================================

        status_frame = ttk.Frame(
            outer
        )

        status_frame.pack(
            fill="x",
            pady=(2, 0)
        )

        ttk.Label(
            status_frame,
            textvariable=self.status_var,
            anchor="w"
        ).pack(
            fill="x"
        )

    # =========================================================
    # CREATE REPORT TABLE
    # =========================================================

    def create_report_table(self):

        # -----------------------------------------------------
        # Treeview
        # -----------------------------------------------------

        self.report_tree = ttk.Treeview(
            self.report_tab,
            show="headings"
        )

        self.report_tree.grid(
            row=0,
            column=0,
            sticky="nsew"
        )

        # -----------------------------------------------------
        # Vertical scrollbar
        # -----------------------------------------------------

        vertical_scrollbar = ttk.Scrollbar(
            self.report_tab,
            orient="vertical",
            command=self.report_tree.yview
        )

        vertical_scrollbar.grid(
            row=0,
            column=1,
            sticky="ns"
        )

        # -----------------------------------------------------
        # Horizontal scrollbar
        # -----------------------------------------------------

        horizontal_scrollbar = ttk.Scrollbar(
            self.report_tab,
            orient="horizontal",
            command=self.report_tree.xview
        )

        horizontal_scrollbar.grid(
            row=1,
            column=0,
            sticky="ew"
        )

        # Connect scrollbars
        self.report_tree.configure(
            yscrollcommand=vertical_scrollbar.set,
            xscrollcommand=horizontal_scrollbar.set
        )

    # =========================================================
    # BROWSE FILE
    # =========================================================

    def browse_file(self):

        selected_file = filedialog.askopenfilename(
            title="Select CSV or Excel File",
            filetypes=[
                (
                    "CSV / Excel Files",
                    "*.csv *.xlsx *.xls"
                ),
                (
                    "CSV Files",
                    "*.csv"
                ),
                (
                    "Excel Files",
                    "*.xlsx *.xls"
                ),
                (
                    "All Files",
                    "*.*"
                )
            ]
        )

        if not selected_file:
            return

        self.file_path = Path(
            selected_file
        )

        # Display path
        self.file_entry.config(
            state="normal"
        )

        self.file_entry.delete(
            0,
            tk.END
        )

        self.file_entry.insert(
            0,
            str(self.file_path)
        )

        self.file_entry.config(
            state="readonly"
        )

        # Reset old results
        self.reset_analysis()

        self.status_var.set(
            "File selected. Click Read."
        )

    # =========================================================
    # READ FILE
    # =========================================================

    def read_file(self):

        if self.file_path is None:

            messagebox.showwarning(
                "File Not Selected",
                "Please select a CSV or Excel file first."
            )

            return

        try:

            self.status_var.set(
                "Reading dataset..."
            )

            self.root.update_idletasks()

            extension = (
                self.file_path.suffix.lower()
            )

            # -------------------------------------------------
            # CSV
            # -------------------------------------------------

            if extension == ".csv":

                try:

                    df = pd.read_csv(
                        self.file_path,
                        low_memory=False
                    )

                except UnicodeDecodeError:

                    df = pd.read_csv(
                        self.file_path,
                        encoding="latin1",
                        low_memory=False
                    )

            # -------------------------------------------------
            # Excel
            # -------------------------------------------------

            elif extension in (
                ".xlsx",
                ".xls"
            ):

                df = pd.read_excel(
                    self.file_path
                )

            else:

                messagebox.showerror(
                    "Unsupported File",
                    "Only CSV, XLSX and XLS files are supported."
                )

                return

            # -------------------------------------------------
            # Empty dataset
            # -------------------------------------------------

            if df.empty:

                messagebox.showerror(
                    "Empty Dataset",
                    "The selected file contains no data."
                )

                return

            # -------------------------------------------------
            # Remove completely empty rows
            # -------------------------------------------------

            df = df.dropna(
                axis=0,
                how="all"
            )

            # -------------------------------------------------
            # Remove completely empty columns
            # -------------------------------------------------

            df = df.dropna(
                axis=1,
                how="all"
            )

            df = df.reset_index(
                drop=True
            )

            # -------------------------------------------------
            # Clean column names
            # -------------------------------------------------

            df.columns = self.clean_column_names(
                df.columns
            )

            self.df = df

            # Detect columns
            self.detect_columns()

            # Display information
            self.display_file_information()

            # Clear old results
            self.clear_report()

            self.clear_chart()

            self.status_var.set(
                f"Loaded successfully: "
                f"{self.file_path.name}"
            )

            messagebox.showinfo(
                "File Loaded",
                "Dataset loaded successfully.\n\n"
                f"Rows: {len(df):,}\n"
                f"Columns: {len(df.columns):,}"
            )

        except Exception as error:

            messagebox.showerror(
                "Read Error",
                "Unable to read the selected file.\n\n"
                f"{error}"
            )

            self.status_var.set(
                "File reading failed."
            )

    # =========================================================
    # CLEAN COLUMN NAMES
    # =========================================================

    def clean_column_names(
        self,
        columns
    ):

        cleaned_columns = []

        used_names = {}

        for column in columns:

            name = str(
                column
            ).strip()

            # Remove line breaks
            name = re.sub(
                r"[\r\n\t]+",
                " ",
                name
            )

            # Remove multiple spaces
            name = re.sub(
                r"\s+",
                " ",
                name
            )

            # Handle empty column
            if not name:

                name = "Unnamed"

            # Make names unique
            if name in used_names:

                used_names[name] += 1

                name = (
                    f"{name}_{used_names[name]}"
                )

            else:

                used_names[name] = 0

            cleaned_columns.append(
                name
            )

        return cleaned_columns

    # =========================================================
    # DETECT COLUMNS
    # =========================================================

    def detect_columns(self):

        self.numeric_columns = []

        self.text_columns = []

        self.analysis_df = (
            self.df.copy()
        )

        for column in (
            self.analysis_df.columns
        ):

            series = (
                self.analysis_df[column]
            )

            # -------------------------------------------------
            # Already numeric
            # -------------------------------------------------

            if pd.api.types.is_numeric_dtype(
                series
            ):

                self.numeric_columns.append(
                    column
                )

                continue

            # -------------------------------------------------
            # Try converting text to numeric
            # -------------------------------------------------

            cleaned = (
                series
                .astype("string")
                .str.strip()
                .str.replace(
                    ",",
                    "",
                    regex=False
                )
                .str.replace(
                    "$",
                    "",
                    regex=False
                )
            )

            converted = pd.to_numeric(
                cleaned,
                errors="coerce"
            )

            valid_values = (
                cleaned.notna()
                & cleaned.ne("")
            )

            total_values = (
                valid_values.sum()
            )

            if total_values > 0:

                successful_values = (
                    converted[
                        valid_values
                    ]
                    .notna()
                    .sum()
                )

                numeric_ratio = (
                    successful_values
                    / total_values
                )

            else:

                numeric_ratio = 0

            # -------------------------------------------------
            # 90% numeric = numeric column
            # -------------------------------------------------

            if numeric_ratio >= 0.90:

                self.analysis_df[column] = (
                    converted
                )

                self.numeric_columns.append(
                    column
                )

            else:

                self.text_columns.append(
                    column
                )

        # -----------------------------------------------------
        # Update dropdowns
        # -----------------------------------------------------

        self.group_combo["values"] = (
            self.text_columns
        )

        self.value_combo["values"] = (
            self.numeric_columns
        )

        # Clear selections
        self.group_column_var.set(
            ""
        )

        self.value_column_var.set(
            ""
        )

        self.aggregation_var.set(
            ""
        )

        # -----------------------------------------------------
        # Automatic selections
        # -----------------------------------------------------

        if self.text_columns:

            self.group_column_var.set(
                self.text_columns[0]
            )

        if self.numeric_columns:

            self.value_column_var.set(
                self.numeric_columns[0]
            )

        if self.numeric_columns:

            self.aggregation_var.set(
                "Sum"
            )

    # =========================================================
    # FILE INFORMATION
    # =========================================================

    def display_file_information(self):

        self.file_info_text.config(
            state="normal"
        )

        self.file_info_text.delete(
            "1.0",
            tk.END
        )

        # -----------------------------------------------------
        # Basic information
        # -----------------------------------------------------

        information = (
            f"File: {self.file_path.name}    "
            f"Rows: {len(self.df):,}    "
            f"Columns: {len(self.df.columns):,}    "
            f"Text Columns: {len(self.text_columns):,}    "
            f"Numeric Columns: {len(self.numeric_columns):,}\n"
            f"Columns: "
        )

        information += ", ".join(
            str(column)
            for column in self.df.columns
        )

        self.file_info_text.insert(
            "1.0",
            information
        )

        self.file_info_text.config(
            state="disabled"
        )

    # =========================================================
    # PREVIEW REPORT
    # =========================================================

    def preview_report(self):

        # -----------------------------------------------------
        # Check Read
        # -----------------------------------------------------

        if self.df is None:

            messagebox.showwarning(
                "Read Required",
                "Please select a file and click Read first."
            )

            return

        group_column = (
            self.group_column_var.get()
        )

        aggregation = (
            self.aggregation_var.get()
        )

        value_column = (
            self.value_column_var.get()
        )

        # -----------------------------------------------------
        # Validate Group By
        # -----------------------------------------------------

        if not group_column:

            messagebox.showwarning(
                "Selection Required",
                "Please select a Group By column."
            )

            return

        # -----------------------------------------------------
        # Validate aggregation
        # -----------------------------------------------------

        if not aggregation:

            messagebox.showwarning(
                "Selection Required",
                "Please select an aggregation method."
            )

            return

        # -----------------------------------------------------
        # Validate value
        # -----------------------------------------------------

        if not value_column:

            messagebox.showwarning(
                "Selection Required",
                "Please select a numeric Value column."
            )

            return

        try:

            self.status_var.set(
                "Building report..."
            )

            self.root.update_idletasks()

            # -------------------------------------------------
            # Prepare data
            # -------------------------------------------------

            working_df = (
                self.analysis_df[
                    [
                        group_column,
                        value_column
                    ]
                ]
                .copy()
            )

            # Remove missing groups
            working_df = (
                working_df.dropna(
                    subset=[
                        group_column
                    ]
                )
            )

            # -------------------------------------------------
            # Aggregation mapping
            # -------------------------------------------------

            aggregation_map = {

                "Sum": "sum",

                "Mean": "mean",

                "Average": "mean",

                "Max": "max",

                "Min": "min",

                "Count": "count",

                "Median": "median"
            }

            function = (
                aggregation_map.get(
                    aggregation
                )
            )

            if function is None:

                messagebox.showerror(
                    "Aggregation Error",
                    "Invalid aggregation selected."
                )

                return

            # -------------------------------------------------
            # GroupBy
            # -------------------------------------------------

            report = (
                working_df
                .groupby(
                    group_column,
                    dropna=False
                )[value_column]
                .agg(function)
                .reset_index()
            )

            # -------------------------------------------------
            # Standard report headings
            # -------------------------------------------------

            report.columns = [
                "Group",
                "Value"
            ]

            # -------------------------------------------------
            # Sort descending
            # -------------------------------------------------

            report = (
                report
                .sort_values(
                    by="Value",
                    ascending=False,
                    kind="stable"
                )
                .reset_index(
                    drop=True
                )
            )

            self.report_df = report

            # Display report
            self.display_report()

            # Clear old chart
            self.clear_chart()

            # -------------------------------------------------
            # IMPORTANT:
            # Automatically open report tab.
            # -------------------------------------------------

            self.notebook.select(
                self.report_tab
            )

            self.status_var.set(
                f"Report generated successfully - "
                f"{len(report):,} groups"
            )

        except Exception as error:

            messagebox.showerror(
                "Report Error",
                "Unable to generate the report.\n\n"
                f"{error}"
            )

            self.status_var.set(
                "Report generation failed."
            )

    # =========================================================
    # DISPLAY REPORT
    # =========================================================

    def display_report(self):

        # Remove previous report
        self.clear_report()

        if self.report_df is None:

            return

        columns = list(
            self.report_df.columns
        )

        # -----------------------------------------------------
        # Configure Treeview columns
        # -----------------------------------------------------

        self.report_tree["columns"] = (
            columns
        )

        for column in columns:

            self.report_tree.heading(
                column,
                text=column
            )

            self.report_tree.column(
                column,
                width=250,
                minwidth=100,
                stretch=True,
                anchor="center"
            )

        # -----------------------------------------------------
        # Insert report rows
        # -----------------------------------------------------

        for _, row in (
            self.report_df.iterrows()
        ):

            values = []

            for value in row:

                # Empty value
                if pd.isna(value):

                    values.append(
                        ""
                    )

                # Float
                elif isinstance(
                    value,
                    float
                ):

                    values.append(
                        f"{value:,.2f}"
                    )

                # Integer
                elif isinstance(
                    value,
                    int
                ):

                    values.append(
                        f"{value:,}"
                    )

                # Text
                else:

                    values.append(
                        str(value)
                    )

            self.report_tree.insert(
                "",
                "end",
                values=values
            )

        # First column wider
        if columns:

            self.report_tree.column(
                columns[0],
                width=350,
                anchor="w"
            )

    # =========================================================
    # EXPORT REPORT
    # =========================================================

    def export_report(self):

        if self.df is None:

            messagebox.showwarning(
                "Read Required",
                "Please read a file first."
            )

            return

        if self.report_df is None:

            messagebox.showwarning(
                "Report Required",
                "Please generate a report first."
            )

            return

        try:

            timestamp = (
                datetime.now()
                .strftime(
                    "%Y%m%d_%H%M%S"
                )
            )

            output_folder = (
                self.file_path.parent
            )

            export_type = (
                self.report_export_var.get()
            )

            # -------------------------------------------------
            # Excel
            # -------------------------------------------------

            if export_type == "Excel (.xlsx)":

                output_path = (
                    output_folder
                    /
                    f"Corporate_Report_"
                    f"{timestamp}.xlsx"
                )

                self.report_df.to_excel(
                    output_path,
                    index=False
                )

            # -------------------------------------------------
            # CSV
            # -------------------------------------------------

            elif export_type == "CSV (.csv)":

                output_path = (
                    output_folder
                    /
                    f"Corporate_Report_"
                    f"{timestamp}.csv"
                )

                self.report_df.to_csv(
                    output_path,
                    index=False,
                    encoding="utf-8-sig"
                )

            else:

                messagebox.showerror(
                    "Export Format",
                    "Please select an export format."
                )

                return

            messagebox.showinfo(
                "Export Successful",
                "Report exported successfully.\n\n"
                f"Location:\n{output_path}"
            )

            self.status_var.set(
                f"Report saved: "
                f"{output_path.name}"
            )

        except PermissionError:

            messagebox.showerror(
                "Permission Error",
                "Unable to save the report.\n\n"
                "The file may already be open in Excel. "
                "Please close it and try again."
            )

        except Exception as error:

            messagebox.showerror(
                "Export Error",
                "Unable to export report.\n\n"
                f"{error}"
            )

    # =========================================================
    # PREVIEW CHART
    # =========================================================

    def preview_chart(self):

        # -----------------------------------------------------
        # Validate file
        # -----------------------------------------------------

        if self.df is None:

            messagebox.showwarning(
                "Read Required",
                "Please read a file first."
            )

            return

        # -----------------------------------------------------
        # Validate report
        # -----------------------------------------------------

        if self.report_df is None:

            messagebox.showwarning(
                "Report Required",
                "Please generate a report first."
            )

            return

        chart_type = (
            self.chart_type_var.get()
        )

        try:

            self.status_var.set(
                "Generating chart..."
            )

            self.root.update_idletasks()

            # Clear old chart
            self.clear_chart()

            # -------------------------------------------------
            # Copy report
            # -------------------------------------------------

            chart_data = (
                self.report_df.copy()
            )

            # -------------------------------------------------
            # Pie chart:
            # use top 10 groups to keep it readable.
            # -------------------------------------------------

            if chart_type == "Pie":

                chart_data = (
                    chart_data.head(10)
                )

            groups = (
                chart_data["Group"]
                .astype(str)
            )

            values = pd.to_numeric(
                chart_data["Value"],
                errors="coerce"
            )

            # -------------------------------------------------
            # Create figure
            # -------------------------------------------------

            figure = Figure(
                figsize=(10, 7),
                dpi=100
            )

            ax = figure.add_subplot(
                111
            )

            # -------------------------------------------------
            # BAR
            # -------------------------------------------------

            if chart_type == "Bar":

                ax.barh(
                    groups,
                    values
                )

                ax.invert_yaxis()

                ax.set_xlabel(
                    "Value"
                )

                ax.set_ylabel(
                    "Group"
                )

            # -------------------------------------------------
            # COLUMN
            # -------------------------------------------------

            elif chart_type == "Column":

                ax.bar(
                    groups,
                    values
                )

                ax.set_xlabel(
                    "Group"
                )

                ax.set_ylabel(
                    "Value"
                )

                ax.tick_params(
                    axis="x",
                    rotation=45
                )

            # -------------------------------------------------
            # LINE
            # -------------------------------------------------

            elif chart_type == "Line":

                ax.plot(
                    groups,
                    values,
                    marker="o",
                    linewidth=2
                )

                ax.set_xlabel(
                    "Group"
                )

                ax.set_ylabel(
                    "Value"
                )

                ax.tick_params(
                    axis="x",
                    rotation=45
                )

            # -------------------------------------------------
            # PIE
            # -------------------------------------------------

            elif chart_type == "Pie":

                positive_mask = (
                    values > 0
                )

                positive_data = (
                    chart_data[
                        positive_mask
                    ]
                )

                if positive_data.empty:

                    messagebox.showwarning(
                        "Pie Chart",
                        "Pie chart requires positive values."
                    )

                    return

                pie_values = pd.to_numeric(
                    positive_data["Value"],
                    errors="coerce"
                )

                pie_labels = (
                    positive_data["Group"]
                    .astype(str)
                )

                ax.pie(
                    pie_values,
                    labels=pie_labels,
                    autopct="%1.1f%%",
                    startangle=90
                )

                ax.axis(
                    "equal"
                )

            else:

                messagebox.showerror(
                    "Chart Type",
                    "Unsupported chart type."
                )

                return

            # -------------------------------------------------
            # Chart title
            # -------------------------------------------------

            title = (
                f"{self.aggregation_var.get()} of "
                f"{self.value_column_var.get()} "
                f"by {self.group_column_var.get()}"
            )

            ax.set_title(
                title,
                fontsize=14,
                fontweight="bold",
                pad=15
            )

            # -------------------------------------------------
            # Grid
            # -------------------------------------------------

            if chart_type != "Pie":

                ax.grid(
                    axis="y",
                    alpha=0.25
                )

            figure.tight_layout()

            self.chart_figure = (
                figure
            )

            # -------------------------------------------------
            # Embed chart
            # -------------------------------------------------

            self.chart_canvas = (
                FigureCanvasTkAgg(
                    figure,
                    master=self.chart_container
                )
            )

            self.chart_canvas.draw()

            chart_widget = (
                self.chart_canvas
                .get_tk_widget()
            )

            chart_widget.pack(
                fill="both",
                expand=True
            )

            # -------------------------------------------------
            # Automatically switch to Chart tab
            # -------------------------------------------------

            self.notebook.select(
                self.chart_tab
            )

            self.status_var.set(
                f"{chart_type} chart generated successfully."
            )

        except Exception as error:

            messagebox.showerror(
                "Chart Error",
                "Unable to generate chart.\n\n"
                f"{error}"
            )

            self.status_var.set(
                "Chart generation failed."
            )

    # =========================================================
    # EXPORT CHART
    # =========================================================

    def export_chart(self):

        if self.df is None:

            messagebox.showwarning(
                "Read Required",
                "Please read a file first."
            )

            return

        if self.report_df is None:

            messagebox.showwarning(
                "Report Required",
                "Please generate a report first."
            )

            return

        if self.chart_figure is None:

            messagebox.showwarning(
                "Chart Required",
                "Please click Preview Chart first."
            )

            return

        try:

            timestamp = (
                datetime.now()
                .strftime(
                    "%Y%m%d_%H%M%S"
                )
            )

            chart_type = (
                self.chart_type_var
                .get()
                .lower()
                .replace(
                    " ",
                    "_"
                )
            )

            output_path = (
                self.file_path.parent
                /
                f"Corporate_Chart_"
                f"{chart_type}_"
                f"{timestamp}.png"
            )

            self.chart_figure.savefig(
                output_path,
                dpi=300,
                bbox_inches="tight"
            )

            messagebox.showinfo(
                "Export Successful",
                "Chart exported successfully.\n\n"
                f"Location:\n{output_path}"
            )

            self.status_var.set(
                f"Chart saved: "
                f"{output_path.name}"
            )

        except PermissionError:

            messagebox.showerror(
                "Permission Error",
                "Unable to save the chart."
            )

        except Exception as error:

            messagebox.showerror(
                "Chart Export Error",
                f"Unable to export chart.\n\n"
                f"{error}"
            )

    # =========================================================
    # CLEAR REPORT
    # =========================================================

    def clear_report(self):

        # Remove rows
        for item in (
            self.report_tree
            .get_children()
        ):

            self.report_tree.delete(
                item
            )

        # Remove columns
        self.report_tree["columns"] = ()

    # =========================================================
    # CLEAR CHART
    # =========================================================

    def clear_chart(self):

    # Destroy the existing Matplotlib chart
     if self.chart_canvas is not None:

        try:
            self.chart_canvas.get_tk_widget().destroy()
        except Exception:
            pass

     self.chart_canvas = None
     self.chart_figure = None

    # Remove any remaining widgets
     for widget in self.chart_container.winfo_children():
        widget.destroy()

    # =========================================================
    # RESET ANALYSIS
    # =========================================================

    def reset_analysis(self):

        self.df = None

        self.analysis_df = None

        self.report_df = None

        self.numeric_columns = []

        self.text_columns = []

        # Clear selections
        self.group_column_var.set("")

        self.aggregation_var.set("")

        self.value_column_var.set("")

        # Clear dropdowns
        self.group_combo["values"] = ()

        self.value_combo["values"] = ()

        # Clear report
        self.clear_report()

        # Clear chart
        self.clear_chart()

        # Clear information
        self.file_info_text.config(
            state="normal"
        )

        self.file_info_text.delete(
            "1.0",
            tk.END
        )

        self.file_info_text.insert(
            "1.0",
            "No file has been read yet."
        )

        self.file_info_text.config(
            state="disabled"
        )

    # =========================================================
    # CLOSE APPLICATION
    # =========================================================

    def on_close(self):

        try:

            if self.chart_figure:

                self.chart_figure.clear()

        except Exception:
            pass

        self.root.destroy()


# =============================================================
# APPLICATION ENTRY POINT
# =============================================================

def main():

    root = tk.Tk()

    app = CorporateDataAnalyzer(
        root
    )

    root.mainloop()


# =============================================================
# START
# =============================================================

if __name__ == "__main__":

    main()