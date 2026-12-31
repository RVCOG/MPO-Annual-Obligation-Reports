# //src/settings.py

from utils import concat_with_seperator

from pathlib import Path

# Reporting year
REPORT_YEAR = "2026"

# obligation report path
SOURCE_FILE = Path(
    r"C:\Users\yalrashdi\Downloads\FFY 2026 Annual MPO Obligation Financial Report 20261019.xlsx"
)

# MPO project directories
MPO_DIRECTORIES = {
    "MRMPO": Path(r"F:\TR\MPOs\A1_Middle Rogue\Annual Listing"),
    "RVMPO": Path(r"F:\TR\MPOs\A2_Rogue Valley MPO\MTIP\Annual Listing")
}

# output directories
OUTPUT_DIRECTORIES = {
    "MRMPO": Path(fr"F:\TR\MPOs\A1_Middle Rogue\Annual Listing\{REPORT_YEAR}\Draft\FFY-{REPORT_YEAR}-Obligation-Report-Processed.xlsx"),
    "RVMPO": Path(fr"F:\TR\MPOs\A2_Rogue Valley MPO\MTIP\Annual Listing\{REPORT_YEAR}\Draft\FFY-{REPORT_YEAR}-Obligation-Report-Processed.xlsx")
}


# -------------------------
#     /data_loader.py 
# -------------------------
# setting columns data types
col_dtype = {
    'Project Number': 'string',
    'Recipient Project Number': 'string',
    'FY Obligations Amount': 'float64',
    'FY Advance Construction': 'float64',
    'FMIS Transaction Date':'datetime64[ns]',
    'Urbanized Area Description':'string'
        }

# required columns for obligation report
req_col = ['Project Number', 'Recipient Project Number', 
           'Project Title', 'Project Description',
           'Improvement Type Description','FY Obligations Amount', 
           'FMIS Transaction Date', 'Urbanized Area Description'
           ]

# column name used to filter the report
filter_col = 'Urbanized Area Description'

# column values used to filter the report
filter_value = ['Grants Pass, OR', 'Medford, OR']


# -------------------------
#     /analysis.py 
# -------------------------

# Column Configuration
obligation_amount_col = "FY Obligations Amount"
sort_by_col = "Urbanized Area Description"
group_by_col = "Project Number"
mpo_col = "Urbanized Area Description"


# Aggregation Configuration
aggregation_rules = {
    "Recipient Project Number": "first",
    "Project Title": "first",
    "Improvement Type Description": concat_with_seperator,
    "FY Obligations Amount": "sum",
    "Urbanized Area Description": "first"
}

# MPO Configuration
mpo_names = {
    'mrmpo': "Grants Pass, OR",
    'rvmpo': "Medford, OR"
}


# -------------------------
#     /export.py 
# -------------------------
excel_format = '.xlsx'