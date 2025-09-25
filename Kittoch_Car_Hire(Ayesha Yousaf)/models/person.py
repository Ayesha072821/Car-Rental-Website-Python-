class Person():

    def __init__(self):
        self.__id=""
        self.__password=""
        self.__gender=""
        self.__fname=""
        self.__lname=""
        self.__dateofbirth=""
        self.__address=None
        self.__contact=""

    #getters for all private attributes

    def get_id(self):
        return self.__id
    
    def get_password(self):
        return self.__password
    
    def get_gender(self):
        return self.__gender
    
    def get_fname(self):
        return self.__fname
    
    def get_lname(self):
        return self.__lname
    
    def get_dob(self):
        return self.__dateofbirth
    

    
    def get_street(self):
        return self.__address["street"]
    
    def get_town(self):
        return self.__address["town"]
    
    def get_postcode(self):
        return self.__address["postcode"]
    
    def get_contact(self):
        return self.__contact
    
    #setters for all private attributes

    def set_id(self,id):
        self.__id=id

    def set_password(self,password):
        self.__password=password

    def set_gender(self,gender):
        self.__gender=gender
    
    def set_fname(self,fname):
        self.__fname=fname

    def set_lname(self,lname):
        self.__lname=lname

    def set_dob(self,dob):
        self.__dateofbirth=dob


    def set_address(self,street,town,postcode):
        self.__address={"street":street,"town":town,"postcode":postcode}

    def set_contact(self,contact):
        self.__contact=contact    

    

    def resetdetails(self):
        self.__id=""
        self.__password=""
        self.__gender=""
        self.__fname=""
        self.__lname=""
        self.__dateofbirth=""
        self.__address=None
        self.__contact=""

    
