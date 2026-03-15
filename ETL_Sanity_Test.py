import pandas as pd
import pytest

from sqlalchemy import create_engine


engine = create_engine(
    "mssql+pyodbc://@LAPTOP-85VJ675B\\SQLEXPRESS/AdventureWorksDW2025?driver=ODBC+Driver+17+for+SQL+Server&trusted_connection=yes"
)

conn = engine.connect()

Query = "SELECT *FROM [DimAccount]"


df_source= pd.read_excel("C:/Users/Saurabh Vishwakarma/Downloads/Python/sampledata.xlsx")


def test_duplicate():
    
    df_target = pd.read_sql(Query,conn)
    count = df_target.duplicated().sum()
    
    assert count ==0,"Duplicate found - Please verify the target"
    

def test_dataCompleteness():
    
    df_target = pd.read_sql(Query,conn)
    assert not df_target.empty, "Target file is empty - Please verify the ETL Process"
    
    
def test_mandate_notnull_check():
    df_target = pd.read_sql(Query,conn)
    
    null_check = df_target["AccountDescription"].isnull().any()
    assert null_check == False,"Target column have null value - Please Check"
    

def test_uniquevalue_check():
    df_target = pd.read_sql(Query,conn)
    
    totalcount = df_target['AccountKey'].count()
    accountkeyuniquevaluecount = len(df_target["AccountKey"].unique())
    assert totalcount == accountkeyuniquevaluecount,"value is not unique"
    



    