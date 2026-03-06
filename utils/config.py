import os
from dotenv import load_dotenv

env_path = "C:/Users/Durga/PycharmProjects/flaskapp/utils/.env"
load_dotenv(dotenv_path=env_path)

driver= os.getenv('DB_DRIVER')
server= os.getenv('DB_SERVER')
database= os.getenv('DB_NAME')

'''
print(f"Driver found: {driver}")
print(f"Database found: {database}")
'''

conn_str = f"DRIVER={driver};SERVER={server};DATABASE={database};Trusted_Connection=yes;"