import pyodbc

server = 'DESKTOP-4RIQDD4'         # e.g. 'localhost', 'DESKTOP-1234\SQLEXPRESS', etc.
database = 'KCC'     # e.g. 'MyDatabase'

conn = pyodbc.connect(
    f'DRIVER={{ODBC Driver 18 for SQL Server}};'
    f'SERVER={server};'
    f'DATABASE={database};'
    'Trusted_Connection=yes;'
    'TrustServerCertificate=yes;'
)

cursor = conn.cursor()
cursor.execute("""
    INSERT INTO Customers (CustomerID, CustomerName, Phone, Address, City, State, Zip, Country, Notes)
    VALUES(?,?,?,?,?,?,?,?,?)
               """, (12, 'John Doe', '123-456-7890', '123 Elm St', 'Somewhere', 'CA', '90210', 'USA', 'Test customer'))
conn.commit()
print("Data inserted successfully.")

conn.close()