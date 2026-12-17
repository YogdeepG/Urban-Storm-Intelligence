
import psycopg2

try:
    connection = psycopg2.connect(
        host="localhost",
        port="5432",
        database="urban_storm_db",
        user="urban_user",
        password="urban_password"
    )

    print("SUCCESS! Connected to PostgreSQL.")

    cursor = connection.cursor()
    cursor.execute("SELECT current_database();")

    result = cursor.fetchone()
    print("Database name:", result[0])

    cursor.close()
    connection.close()

except Exception as error:
    print("Connection failed:", error)
