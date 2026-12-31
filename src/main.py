from src.settings import (
    REPORT_YEAR,
    OUTPUT_DIRECTORIES,
    excel_format
)

from src.config import ProjectConfig
from src.data_loader import DataLoader
from src.analysis import ObligationReports
from src.export import ExportReports

def main():
    try:
        # config project settings
        project = ProjectConfig()
        project_dir = project.configProject()
        
        # load data
        loader = DataLoader()
        df = loader.load_data()


        # analysis data
        report = ObligationReports()
        oblig_report, deoblig_report, rvmpo_report, mrmpo_report = report.run_reports(df=df)


        # export data
        export = ExportReports()
        output = export.write_excel_report(
            report_year=REPORT_YEAR,
            excel_format=excel_format,
            obligation_report=oblig_report,
            deobligation_report=deoblig_report,
            rvmpo_report=rvmpo_report,
            mrmpo_report=mrmpo_report
        )

    except:
        raise ValueError

if __name__ == "__main__":
    main()
