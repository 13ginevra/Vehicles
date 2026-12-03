class Vehicles: 
    """ This class represents a Vehicle ."""
    def __init__ (self, area, euro_standard, count):
        self.__area = area
        self.__euro_standard = euro_standard
        self.__count = count

    def get_area(self):
        return self.__area

    def get_euro_standard(self):
        return self.__euro_standard
    
    def get_count(self):
            return self.__count

    def set_area(self, area):
        self.__area = area
    
    def set_euro_standard(self, euro_standard):
        self.__euro_standard = euro_standard

    def set_count(self, count):
            self.__count = count

    