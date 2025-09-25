import os
from pymongo import MongoClient

from pymongo.errors import ConnectionFailure

from tkinter import *  #import library for user interface

from tkinter import messagebox


class database_connection():
    def __init__(self):

        MONGODB_URI= os.getenv("MongoDB_URI", "mongodb://localhost:27017")

        self.db_name="Kittoch_Car_Hire"

        try:
            self.client=MongoClient(MONGODB_URI , serverSelectionTimeoutMS=2000)
            self.client.admin.command("ping")

        except ConnectionFailure as e:
            messagebox.showerror("Mongodb connection error", f"Could not connect to MongoDb: {e}")
            raise SystemExit(1)

    def connection_to_data_base(self):
        return self.client[self.db_name]

    def return_client(self):
        return self.client







   
