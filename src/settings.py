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
    "MRMPO": Path(fr"MRMPO-FLD-PATH\{REPORT_YEAR}\Draft\FFY-{REPORT_YEAR}-Obligation-Report-Processed"),
    "RVMPO": Path(fr"RVMPO-FLD-PATH\{REPORT_YEAR}\Draft\FFY-{REPORT_YEAR}-Obligation-Report-Processed")
}