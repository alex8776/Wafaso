from sqlalchemy import create_engine, MetaData, Table, Column, Integer, String
from databases import Database

DATABASE_URL = "mysql+aiomysql://root:abcdefg8776@localhost/wafaso"

database = Database(DATABASE_URL)

engine = create_engine(DATABASE_URL)

metadata = MetaData()

users = Table(
    "users",
    metadata,
    Column("id", Integer, primary_key=True),
    Column("nickname", String(50)),
    Column("pays", String(50)),
    autoload_with=engine
)