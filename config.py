class Config:
    SERVER = "TUFF_AI\\SQLEXPRESS"
    DATABASE = "SalesDB"
    
    CONNECTION_STRING = (
        "DRIVER={ODBC Driver 17 for SQL Server};"
        f"SERVER={SERVER};"
        f"DATABASE={DATABASE};"
        "Trusted_Connection=yes;"
    )


   