from sqlalchemy import create_engine,Table,Column,Integer,String,Float,MetaData
class ProductDB:
    def __init__(self,connection_string):
        #Create engine and metadata
        self.engine = create_engine(connection_string)
        self.metadata = MetaData()

        #Define table
        self.products = Table("products",self.metadata,
                              Column("id",Integer, primary_key=True,autoincrement=True),
                              Column("name",String(50),nullable=False),
                              Column("price",Fl))




