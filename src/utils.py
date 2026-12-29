# //src/utils.py
from settings import REPORT_YEAR

import pandas as pd

pd.DataFrame

def check_fical_year(df, year = REPORT_YEAR):
    """Check if all transaction dates fall within the federal fiscal year."""
    year = int(year)

    start_date = pd.Timestamp(year - 1, 10, 1)
    end_date = pd.Timestamp(year, 9, 30)

    dates = pd.to_datetime(df['FMIS Transaction Date']).dt.normalize()

    return dates.between(start_date, end_date).all()


def concat_with_seperator(series):
    """concatenate multipule panda series into one."""
    return " - ".join(series)


def return_data_dictionary(df:pd.DataFrame, target_col:list)->pd.DataFrame:
    """return dataframe of all codes and their values."""
    df = df[target_col]
    df = df.drop_duplicates()
    df = df.reset_index(drop=True)
    return df