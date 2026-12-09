
from data_access.connection import DatabaseConnection

try:
    connection = DatabaseConnection.get_connection()

    if connection.is_connected():
        print("Lidhja me databazen u realizua me sukses!")

    connection.close()

except Exception as error:
    print("Gabim gjate lidhjes:", error)
