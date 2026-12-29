import settings
from src.config import ProjectConfig


def main():
    try:
        # config project settings
        project = ProjectConfig()
        project.configProject()
        
    except:
        raise ValueError

if __name__ == "__main__":
    main()
