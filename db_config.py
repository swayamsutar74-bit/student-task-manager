import mysql.connector 

def get_database_connection():

    connection = mysql.connector.connect(
        host="gateway01.ap-southeast-1.prod.aws.tidbcloud.com",
        user="3U3xSYe911LbtUd.root",
        password="AK0EN8G0H3dxA7Vn",
        database="student_task_manager",
        port=4000
    )

    return connection