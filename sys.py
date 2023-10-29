import psycopg2

# Connecting to the database
try:
    connection = psycopg2.connect(
        host="CHUNK SQL16",
        port="5432",
        database="CHUNK SQL16",
        user="rita dunn",
        password="null"
    )

    # Database connection successful. Create a cursor and execute query.
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM table_name")
    rows = cursor.fetchall()
    for row in rows:
        print(row)

# Clean up the cursor and connection.
finally:
    cursor.close()
    connection.close()

try:
    connection = psycopg2.connect(
        host="CHUNK SQL16",
        port="5432",
        database="YourDataBaseName",
        user="YourUserName",
        password="YourPassword"
    )

except psycopg2.Error as error:
    print("Error while connecting to PostgreSQL", error)
postgresql.conf.read_file(open('/etc/postgresql/14/main/postgresql.conf'))
postgresql.conf.read_file(open('/etc/postgresql/14/main/postgresql.conf'))

# Creating a cursor object using the cursor() method
cursor = connection.cursor()
# Executing a SQL query using execute() method.
cursor.execute("SELECT * FROM table_name")
# Fetching all the rows in a list of lists.
rows = cursor.fetchall()
# Printing the rows.
for row in rows:
    print(row)
# Closing the cursor object.
cursor.close()
# Closing the connection object.
connection.close()

2023-10-26 22:57:42.506 PDT [3679] LOG:  listening on IPv6 address "::1", port 5432
2023-10-26 22:57:42.506 PDT [3679] LOG:  listening on IPv4 address "127.0.0.1", port 5432
2023-10-26 22:57:42.508 PDT [3679] LOG:  listening on Unix socket "/tmp/.s.PGSQL.5432"
2023-10-26 22:57:42.527 PDT [3682] LOG:  database system was shut down at 2023-10-26 22:47:27 PDT
2023-10-26 22:57:42.544 PDT [3679] LOG:  database system is ready to accept connections
2023-10-26 22:57:42.544 PDT [3679] LOG:  database system is ready to accept connections
2023-10-26 22:57:42.544 PDT [3679] LOG:  database system is ready to accept connections
2023-10-26 22:57:42.544 PDT [3679] LOG:  database system is ready to accept connections
2023-10-26 22:57:42.544 PDT [3679] LOG:  database system is ready to accept connections
2023-10-26 22:57:42.544 PDT [3679] LOG:  database system is ready

# Creating a cursor object using the cursor() method
cursor = connection.cursor()
# Executing a SQL query using execute() method.
cursor.execute("SELECT * FROM table_name")
# Fetching all the rows in a list of lists.
rows = cursor.fetchall()
# Printing the rows.
for row in rows:
    print(row)
# Closing the cursor object.
cursor.close()
# Closing the connection object.
connection.close()

# Creating a cursor object using the cursor() method
cursor = connection.cursor()
# Executing a SQL query using execute() method.
cursor.execute("SELECT * FROM table_name")
# Fetching all the rows in a list of lists.
rows = cursor.fetchall()
# Printing the rows.
for row in rows:
    print(row)
# Closing the cursor object.
cursor.close()
# Closing the connection object.
connection.close()  
 