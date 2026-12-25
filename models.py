from sqlalchemy import create_engine, Column, Integer, String , TIMESTAMP, Boolean
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# Define the base class for declarative models
Base = declarative_base()

# Define the User class (ORM model corresponding to a table)
class User(Base):
    __tablename__ = 'users'  # The table name in MySQL
    
    # Columns in the users table
    id = Column(Integer, primary_key=True,autoincrement=True)
    customName = Column(String)
    type = Column(Integer)
    ftpPath=Column(String)
    isActive=Column(Boolean)
    task=Column(Integer)
    user=Column(Integer)
    Created_at=Column(TIMESTAMP)
    updated_at=Column(TIMESTAMP)



# Database connection URL
# Replace 'root' with your MySQL username and 'password' with your password if set
DATABASE_URL = "mysql+mysqlconnector://${DB_USER}:${DB_PASSWORD}@localhost/user_db"

# Create the engine for the MySQL database
engine = create_engine(DATABASE_URL, echo=True)

# Create all tables defined in the Base class (it will create the 'users' table if it doesn't exist)
Base.metadata.create_all(engine)

# Set up a sessionmaker to handle sessions
Session = sessionmaker(bind=engine)
session = Session()


def insertIntoSql(customName, type, ftpPath, isActive, task, user):
    # Create and insert a new user
   new_user = User(
        customName=customName,
        type=type,
        ftpPath=ftpPath,
        isActive="1",
        task=task,
        user=user,
        Created_at="2025-01-17 20:53:48",
        updated_at='2025-01-17 20:54:09'
    )
   

    # Add the new user instance to the session
session.add(new_user)

    # Commit the session to insert the new user into the database
session.commit()



session.close()

