from src.config import ProjectConfig
from src.data_loader import DataLoader
from src.analysis import ObligationReports

def main():
    try:
        # config project settings
        project = ProjectConfig()
        project.configProject()
        
        # load data
        loader = DataLoader()
        df = loader.load_data()


        # analysis data
        report = ObligationReports()
        oblig_report, deoblig_report, rvmpo_report, mrmpo_report = report.run_reports(df=df)


        # export data


    except:
        raise ValueError

if __name__ == "__main__":
    main()
