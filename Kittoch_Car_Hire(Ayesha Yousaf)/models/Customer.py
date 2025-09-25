from models.person import Person
from models.dboperations import DBoperations

class customer(Person,DBoperations):
    def __init__(self,dbconn):
        super().__init__()
        self.__customer_collection=dbconn["customers"]

    def findexistingid(self,id):
        existing_customer=self.__customer_collection.find_one({"customer_id":id})
        if existing_customer:
            return True
        return False
    
    def get_dict(self):
        data={"customer_id":self.get_id(),"password":self.get_password(),"gender":self.get_gender(),"fname":self.get_fname(),"lname":self.get_lname(),"dob":self.get_dob(),"street":self.get_street(),"town":self.get_town(),"post_code":self.get_postcode(),"contact":self.get_contact()}
        return data
    
    def add_in_db(self):
        self.__customer_collection.insert_one(self.get_dict())

    def delete_from_db(self):
        self.__customer_collection.delete_one({"customer_id":self.get_id()})

    def validate_customer(self,id,password):
        existing_customer=self.__customer_collection.find_one({"customer_id":id,"password":password})
        if existing_customer:
            self.set_fname(existing_customer["fname"])
            return True
        return False

    def update_in_db(self):
        
            self.__customer_collection.update_one({"customer_id":self.get_id()},
                                                  {
                                                      "$set": {"password":self.get_password(),"gender":self.get_gender(),"fname":self.get_fname(),"lname":self.get_lname(),"dob":self.get_dob(),"street":self.get_street(),"town":self.get_town(),"post_code":self.get_postcode(),"contact":self.get_contact()}
                                                  })

    def get_list_from_db(self):
        details=self.__customer_collection.find_one({"customer_id":self.get_id()})
        self.set_password(details["password"])
        self.set_gender(details["gender"])
        self.set_fname(details["fname"])
        self.set_lname(details["lname"])
        self.set_dob(details["dob"])
        self.set_contact(details["contact"])
        self.set_address(details["street"],details["town"],details["post_code"])
        