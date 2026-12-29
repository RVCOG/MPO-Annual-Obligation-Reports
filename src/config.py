# //src/config.py

import shutil
from pathlib import Path
from .settings import REPORT_YEAR, SOURCE_FILE, MPO_DIRECTORIES



class ProjectConfig:
    # Create folder template
    def create_folder_temp(self,
                           year: str = REPORT_YEAR,
                           folder_dir: dict = MPO_DIRECTORIES
                           ):

        fld_temp = [
            Path(year),
            Path(year) / "Draft",
            Path(year) / "Final",
            Path(year) / "FromOthers",
            Path(year) / "FromOthers" / "ODOT",
            Path(year) / "Misc"
        ]

        for directory in folder_dir.values():
            for folder in fld_temp:
                path = directory / folder
                path.mkdir(parents=True, exist_ok=True)

    # Copy obligation report
    def copy_data(
        self,
        source: Path = SOURCE_FILE,
        destination: dict = MPO_DIRECTORIES,
        year: str = REPORT_YEAR
    ):

        # Validate source file
        if not source.is_file():
            raise FileNotFoundError(f"Source file not found: {source}")

        for directory in destination.values():

            # Target destination
            target = directory / year / "FromOthers" / "ODOT"

            # Validate target directory
            if not target.is_dir():
                raise NotADirectoryError(
                    f"Destination directory not found: {target}"
                )

            # Copy data
            shutil.copy2(source, target)

    def configProject(
        self,
        year: str = REPORT_YEAR,
        folder_dir: dict = MPO_DIRECTORIES
    ):

        self.create_folder_temp(year=year, folder_dir=folder_dir)

        self.copy_data(
            year=year,
            destination=folder_dir
        )

        print("Project configuration is complete...")