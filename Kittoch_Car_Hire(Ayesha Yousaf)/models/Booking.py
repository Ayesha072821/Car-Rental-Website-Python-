from models.Customer import customer
from models.Vehicle import vehicle
from models.dboperations import DBoperations
from bson.objectid import ObjectId
class booking:
    def __init__(self,dbconn):
        self.__booking_collection=dbconn["booking"]
        self.__booking_id=""
        self.__customer_id=""
        self.__vehicle_id=""
        self.__booking_date=""
        self.__start_date=""
        self.__start_time=""
        self.__return_date=""
        self.__return_time=""
        self.__pickup_location=""
        self.__dropoff_location=""
        self.__total_cost=""

    def set_bookingid(self,id):
        self.__booking_id=id
    def set_customer_id(self,id):
        self.__customer_id=id
    def set_vehicle_id(self,id):
        self.__vehicle_id=id
    def set_booking_date(self,d):
        self.__booking_date=d
    def set_start_date(self,d):
        self.__start_date=d
    def set_start_time(self,t):
        self.__start_time=t
    def set_return_date(self,d):
        self.__return_date=d
    def set_return_time(self,t):
        self.__return_time=t
    def set_pickup_location(self,l):
        self.__pickup_location=l
    def set_dropoff_location(self,l):
        self.__dropoff_location=l

    def get_bookingid(self):
        return self.__booking_id
    def get_customerid(self,):
        return self.__customer_id
    def get_vehicle_id(self):
        return self.__vehicle_id
    def get_booking_date(self):
        return self.__booking_date
    def get_start_date(self):
        return self.__start_date
    def get_start_time(self):
        return self.__start_time
    def get_return_date(self):
        return self.__return_date
    def get_return_time(self):
        return self.__return_time
    def get_pickup_location(self):
        return self.__pickup_location
    def get_dropoff_location(self):
        return self.__dropoff_location
    def set_total_cost(self,c):
        self.__total_cost=c
    def get_total_cost(self):
        return self.__total_cost
    
    def get_dict(self):
        return {"customer_id":self.get_customerid(),"vehicle_id":self.get_vehicle_id(),"booking_date":self.get_booking_date(), "start_date":self.get_start_date(),
                "start_time":self.get_start_time(),"return_date":self.get_return_date(),"return_time":self.get_return_time(),"pickup_location":self.get_pickup_location(),"dropoff_location":self.get_dropoff_location(),"total_cost":self.get_total_cost()}
    
    def add_in_db(self):
        booking_data = self.get_dict()
        # Don't include booking_id if you want MongoDB to auto-generate one
        if "booking_id" in booking_data:
            del booking_data["booking_id"]

        self.__booking_collection.insert_one(booking_data)

    def resetdetails(self):
        self.set_bookingid("")
        self.set_customer_id("")
        self.set_booking_date("")
        self.set_dropoff_location("")
        self.set_vehicle_id("")
        
        self.set_start_time("")
        self.set_start_date("")
        self.set_return_date("")
        self.set_return_time("")
        self.set_total_cost("")
        
        self.set_pickup_location("")

    def get_all_bookings(self):
        if self.__booking_collection is None:
            return []
        bookings_cursor = self.__booking_collection.find()  # include _id for unique ID
        bookings_list = []
        for b in bookings_cursor:
            b['booking_id'] = str(b['_id'])  # convert ObjectId to string
            bookings_list.append(b)
        return bookings_list
    
    def get_all_customer_bookings(self,cust_id):
        if self.__booking_collection is None:
            return []
        bookings_cursor = self.__booking_collection.find({"customer_id":cust_id})  # include _id for unique ID
        bookings_list = []
        for b in bookings_cursor:
            b['booking_id'] = str(b['_id'])  # convert ObjectId to string
            bookings_list.append(b)
        return bookings_list
    


    def delete_from_db(self,booking_id):
        
        
        result = self.__booking_collection.delete_one({"_id": ObjectId(booking_id)})
        return result.deleted_count

    def get_booking_details(self,booking_id):

        try:
            booking = self.__booking_collection.find_one({"_id": ObjectId(booking_id)})
            if booking:
                booking['booking_id'] = str(booking['_id'])  # Convert ObjectId to string
                del booking['_id']  # Optional: remove raw _id if you don’t want it
            return booking
        except Exception as e:
            print(f"Error fetching booking details: {e}")
            return None
        
    def update_booking(self, updated_data):

    
        try:
            result = self.__booking_collection.update_one(
            {"_id": ObjectId(self.get_bookingid())},
            {"$set": updated_data}
        )
            return result.modified_count > 0
        except Exception as e:
            print("Error updating booking:", e)
        return False

        
