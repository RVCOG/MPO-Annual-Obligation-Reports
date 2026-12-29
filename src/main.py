from src.config import ProjectConfig
from src.data_loader import DataLoader

def main():
    try:
        # config project settings
        project = ProjectConfig()
        project.configProject()
        
        # load data
        loader = DataLoader()
        print(loader.source)

        # analysis data
        
        # export data


    except:
        raise ValueError

if __name__ == "__main__":
    main()
