#//src/analysis.py

from settings import (
    obligation_amount_col,
    sort_by_col,
    group_by_col,
    aggregation_rules,
    mpo_col,
    mpo_names
)

import pandas as pd

    
class ObligationReports():

    def __init__(self,
                amount_col:str = obligation_amount_col, 
                sort_by_col:str = sort_by_col,
                group_by_col:str = group_by_col, 
                aggregation_rules:dict = aggregation_rules, 
                 ) -> None:
        
        self.amount_col = amount_col
        self.sort_by_col = sort_by_col
        self.group_by_col = group_by_col
        self.aggregation_rules = aggregation_rules


    def deobligation_report(self,
                            df:pd.DataFrame, 
                            mpo_col:str | None = None, 
                            mpo_name:str | None = None
                            )-> pd.DataFrame:
        
        # # Filter deobligations projects
        df = df[df[self.amount_col] <= 0]

        # Optionally filter by MPO
        if mpo_col is not None:
            df = df[df[mpo_col] == mpo_name]

        # Group, aggregate, and sort
        df = df.groupby(self.group_by_col, as_index = False).agg(self.aggregation_rules)
        df = df.sort_values(by=self.sort_by_col)
        
        return df

    def obligation_report(self,
                        df:pd.DataFrame, 
                        mpo_col:str | None = None, 
                        mpo_name:str | None = None
                        )-> pd.DataFrame:
    
        # # Filter deobligations projects
        df = df[df[self.amount_col] > 0]

        # Optionally filter by MPO
        if mpo_col is not None:
            df = df[df[mpo_col] == mpo_name]

        # Group, aggregate, and sort
        df = df.groupby(self.group_by_col, as_index = False).agg(self.aggregation_rules)
        df = df.sort_values(by=self.sort_by_col)
        
        return df

    
    def run_reports(self, 
                    df:pd.DataFrame
                    ) -> tuple [pd.DataFrame, pd.DataFrame, pd.DataFrame, pd.DataFrame]:

        # Create obligation report
        obligation_df = self.obligation_report(df=df)
        
        # Create deobligation report
        de_obligation_df = self.deobligation_report(df=df)


        # Create RVMPO obligation report
        rvmpo_report = self.obligation_report(df=df,
                                              mpo_col=mpo_col,
                                              mpo_name=mpo_names['rvmpo']
                                              )


        # Create MRMPO obligation report
        mrmpo_report = self.obligation_report(df=df,
                                        mpo_col=mpo_col,
                                        mpo_name=mpo_names['mrmpo']
                                        )


        return obligation_df, de_obligation_df, rvmpo_report, mrmpo_report


    