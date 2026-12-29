# //src/data_loader.py

import pandas as pd

from src.settings import SOURCE_FILE, OUTPUT_DIRECTORIES
from src.utils import check_fical_year, concat_with_seperator


class DataLoader:
    
    def __init__(self, source=SOURCE_FILE) -> None:
        self.source = source
    
    
    
    # function 1
    # confirm dtype of columns: datetime, int, str


    # function 2
    # create obligation reports: filter, group, sort, rename, export
    ## output include: All MPOs, RVMPO, MRMPO, De-obligated 



    # run all class functions
