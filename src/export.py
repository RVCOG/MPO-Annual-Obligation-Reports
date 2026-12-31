#//src/exporter.py
from src.settings import (
    OUTPUT_DIRECTORIES
)

from pathlib import Path
import pandas as pd


class ExportReports:

    def write_excel_report(
        self,
        report_year: str,
        excel_format: str,
        obligation_report: pd.DataFrame,
        deobligation_report: pd.DataFrame,
        rvmpo_report: pd.DataFrame,
        mrmpo_report: pd.DataFrame,
        original_report: pd.DataFrame | None = None,
        output_path: dict | None = None,
    ):

        if output_path is None:
            output_path = OUTPUT_DIRECTORIES

        exported_files = []

        filename = f"FFY-{report_year}-MPO-Obligation-Reports{excel_format}"

        for directory in output_path.values():

            path = Path(directory) / filename

            path.parent.mkdir(parents=True, exist_ok=True)

            with pd.ExcelWriter(path) as writer:

                if original_report is not None:
                    original_report.to_excel(
                    writer,
                    sheet_name=f"FFY-{report_year}-Annual-MPOs-Obligation",
                    index=False
                    )

                obligation_report.to_excel(
                    writer,
                    sheet_name="Obligation-Report",
                    index=False
                )

                deobligation_report.to_excel(
                    writer,
                    sheet_name="De-Obligation-Report",
                    index=False
                )

                rvmpo_report.to_excel(
                    writer,
                    sheet_name="RVMPO-Obligation-Report",
                    index=False
                )

                mrmpo_report.to_excel(
                    writer,
                    sheet_name="MRMPO-Obligation-Report",
                    index=False
                )

            exported_files.append(path)

        print(
            f"{report_year} Obligation reports are ready and saved in:\n"
            + "\n".join(f" - {path}" for path in exported_files)
        )

        return exported_files