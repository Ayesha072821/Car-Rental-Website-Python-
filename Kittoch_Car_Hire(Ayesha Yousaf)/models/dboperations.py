from abc import ABC,abstractmethod

class DBoperations(ABC):

    @abstractmethod
    def findexistingid(self,id):
        pass

    @abstractmethod
    def add_in_db(self):
        pass
    
    @abstractmethod
    def delete_from_db(self):
        pass

    @abstractmethod
    def update_in_db(self):
        pass

