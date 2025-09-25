
from models.dboperations import DBoperations

class vehicle(DBoperations):
    def __init__(self,dbconn):
        self.__vehicle_collection=dbconn["vehicles"]
        self.vehicle_id=''
        self.make=None
        self.model=""
        self.category=""
        self.passesngers=""
        self.capacity=""
        self.fuel=""
        self.date_of_purchase=""
        self.availability=""
        self.vehicle_image=""
        self.cost_per_day=None

    #getter and setter for vehicle id
    def get_id(self):
        return self.vehicle_id
    def set_id(self,id):
        self.vehicle_id=id
    
    def get_make(self):
        return self.make

    def set_make(self,make):
        self.make=make

    def get_model(self):
        return self.model
    
    def set_model(self,model):
        self.model=model

    def get_category(self):
        return self.category
    
    def set_category(self,category):
        self.category=category

    def set_passengers(self,passen):
        self.passesngers=passen

    def get_passengers(self):
        return self.passesngers
    
    def get_capacity(self):
        return self.capacity
    
    def set_capacity(self,cap):
        self.capacity=cap

    def set_fuel(self,fuel):
        self.fuel=fuel
    
    def get_fuel(self):
        return self.fuel
    
    def set_dateofpurchase(self,d):
        self.date_of_purchase=d

    def get_dateofpurchase(self):
        return self.date_of_purchase
    
    def set_availability(self,avail):
        self.availability=avail

    def get_availability(self):
        return self.availability
    
    def set_costperday(self,cost):
        self.cost_per_day=cost
    
    def get_costperday(self):
        return self.cost_per_day
    def set_vehicle_image(self,image):
        self.vehicle_image=image

    def get_vehicle_image(self):
        return self.vehicle_image
    
    def resetdetails(self):
        self.vehicle_id=''
        self.make=None
        self.model=""
        self.category=""
        self.passesngers=""
        self.capacity=""
        self.fuel=""
        self.date_of_purchase=""
        self.availability=""
        self.vehicle_image=""
        self.cost_per_day=None

    def get_dict(self):
        data={"vehicle_id":self.get_id(),"make":self.get_make(),"model":self.get_model(),"category":self.get_category(),"passengers":self.get_passengers(),"capacity":self.get_capacity(),"fuel":self.get_fuel(),"date_of_purchase":self.get_dateofpurchase(),"availability":self.get_availability(),"cost_per_day":self.get_costperday(),"vehicle_image":self.get_vehicle_image()}
        return data
    

    def findexistingid(self,id):
        existing_vehicle=self.__vehicle_collection.find_one({"vehicle_id":id})
        if existing_vehicle:
            return True
        return False
    

    
    def add_in_db(self):
        self.__vehicle_collection.insert_one(self.get_dict())

    def delete_from_db(self):
        self.__vehicle_collection.delete_one({"vehicle_id":self.get_id()})



    def update_in_db(self):
        
            self.__vehicle_collection.update_one({"vehicle_id":self.get_id()},
                                                  {
                                                      "$set": {"make":self.get_make(),"model":self.get_model(),"category":self.get_category(),"passengers":self.get_passengers(),"capacity":self.get_capacity(),"fuel":self.get_fuel(),"date_of_purchase":self.get_dateofpurchase(),"availability":self.get_availability(),"cost_per_day":self.get_costperday(),"vehicle_image":self.get_vehicle_image()}
                                                  })

    def get_list_from_db(self):
        details=self.__vehicle_collection.find_one({"vehicle_id":self.get_id()})
        self.set_availability(details["availability"])
        self.set_capacity(details["capacity"])
        self.set_category(details["category"])
        self.set_costperday(details["cost_per_day"])
        self.set_dateofpurchase(details["date_of_purchase"])
        self.set_fuel(details["fuel"])
        self.set_make(details["make"])
        self.set_model(details["model"])
        self.set_passengers(details["passengers"])
        self.set_vehicle_image(details["vehicle_image"])
        
    def get_all_vehicles(self):
    # Only fetch id and image 
        vehicles = list(self.__vehicle_collection.find({"availability": "Available"}, {"_id": 0, "vehicle_id": 1, "vehicle_image": 1,"model":1}))
        return vehicles


