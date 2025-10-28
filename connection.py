from sqlalchemy import create_engine
engine = create_engine('mysql+pymysql://root:Yashvilathiya00@127.0.0.1:3306/Data_Analytics_Project_1')
conn = engine.connect()