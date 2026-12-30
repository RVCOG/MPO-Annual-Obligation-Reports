# //src/data_loader.py

import pandas as pd

from src.settings import (
    SOURCE_FILE,
    REPORT_YEAR, 
    col_dtype, 
    req_col, 
    filter_col, 
    filter_value
    )

from src.utils import check_fical_year


class DataLoader:
    
    def __init__(self,
                 source = SOURCE_FILE,
                 report_year = REPORT_YEAR,
                 col_dtype = col_dtype,
                 req_col = req_col,
                 filter_col = filter_col,
                 filter_value = filter_value,                 
                 ) -> None:
        
        self.source = source
        self.report_year = report_year
        self.col_dtype = col_dtype
        self.req_col = req_col
        self.filter_col = filter_col
        self.filter_value = filter_value



    def load_data(self,
                  index_col = None
                  ) -> pd.DataFrame:
        
        # Read source file
        df = pd.read_excel(
            self.source,
            index_col = index_col,
            dtype = self.col_dtype)
    
        # Validate required columns
        required_cols = set(self.req_col) | {self.filter_col}
        missing_cols = required_cols - set(df.columns)

        if missing_cols:
            raise ValueError(
                f"Missing required columns in {self.source}:\n"
                + "\n".join(f" - {col}" for col in sorted(missing_cols))
            )


        # validate report FFY
        if not check_fical_year(df, self.report_year):
            raise ValueError(
                f"Report FFY validation failed for {self.source}. "
                f"Expected FFY: {self.report_year}. "
                "Confirm the fiscal year manually."
            )


        # Filter by urbanized area
        df = df[df[self.filter_col].isin(self.filter_value)]


        # Select target columns
        df = df[self.req_col]        
        
        
        return df

