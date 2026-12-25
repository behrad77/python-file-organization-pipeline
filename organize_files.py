import os
from glob import glob
import shutil
from sqlalchemy import create_engine, Column, Integer, String , TIMESTAMP, Boolean
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
a=[]


Base = declarative_base()


class User(Base):
    __tablename__ = 'devices' 
    
    id = Column(Integer, primary_key=True,autoincrement=True)
    customName = Column(String)
    type = Column(Integer)
    ftpPath=Column(String)
    isActive=Column(Boolean)
    task=Column(Integer)
    user=Column(Integer)
    Created_at=Column(TIMESTAMP)
    updated_at=Column(TIMESTAMP)

DATABASE_URL = "mysql+mysqlconnector://${DB_USER}:${DB_PASSWORD}@localhost/tomo"

engine = create_engine(DATABASE_URL, echo=True)

Base.metadata.create_all(engine)

Session = sessionmaker(bind=engine)
session = Session()

main_folder = "C:\\Users\\GREEN-LEAF\\Desktop\\data" 
env_folder = "C:\\Users\\GREEN-LEAF\\Desktop\\textEnv" 
os.chdir(main_folder)
n=400

def insert_user(customName, type, ftpPath):

    new_user = User(
        customName=customName,
        type=type,
        ftpPath=ftpPath,
        isActive=True,
        task=None,
        user=1,
        Created_at="2025-01-17 20:53:48",
        updated_at='2025-01-17 20:54:09'
    )
    session.add(new_user)
    session.commit()

def organize_files():
    for i in range(n):
        folderName = f"r_{i+1}"
        os.mkdir(folderName)
        dev_paths = [f"{folderName}/r_{i+1}_dev1",f"{folderName}/r_{i+1}_dev2"]
        for dev in dev_paths:
            devName = dev.split('_')
            type = 2 if devName[-1] == "dev1" else 3
            a.append(dev.split('/')[-1])
            insert_user(customName=dev.split('/')[-1], type=type, ftpPath=f"C:\\Users\\GREEN-LEAF\\Desktop\\{dev}")
            
 
            os.mkdir(dev)

        x= glob(f"{env_folder}\\*.raw")
        for file in x:
            fileName=file.split("\\")[-1]
            fileName=fileName[-1]
            if fileName[0]=="1":
                shutil.copy(file, f"{dev_paths[0]}\\{fileName}")
            else:
                shutil.copy(file, f"{dev_paths[1]}\\{fileName}")

organize_files()
print(a)