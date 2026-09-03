import pandas as pd
from sqlalchemy import create_engine

# engine = create_engine(
#     "mysql+pymysql://root:1234@localhost:3306/hod"
# )

# print("The CSV file is being read and converted into a DataFrame")
# df = pd.read_csv(r"C:\Users\mca-l\Downloads\annual-enterprise-survey-2025-financial-year-provisional-size-bands.csv")
# print(df)

# dataf = pd.DataFrame([
#     ['John Smith','123 Main St',34],
#     ['Jane Doe', '456 Maple Ave',28],
#     ['Joe Schmo', '789 Broadway',51]
#     ],
#     columns=['name','address','age'])

# print(dataf)

# print("The .JSON file is being read and converted into a DataFrame")
# df= pd.read_json(r"C:\Users\mca-l\Downloads\Amazon_1-level_1-KB_formatted.json")
# print(df)

# print("The TXT file is being read and converted into a DataFrame")
# df=pd.read_csv(r"C:\Users\mca-l\Downloads\sampletxt.txt")
# print(df)
    
# print("The SQL database is being read and converted into a DataFrame")
# df=pd.read_sql("SELECT * FROM students", engine)
# print(df)

print("The html file is printed as follow")
ht=pd.read_html(r"C:\Users\mca-l\Downloads\daemon\Python Pandas\tables.html")
print(ht)