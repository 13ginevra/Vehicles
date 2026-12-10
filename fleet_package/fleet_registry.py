import csv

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

    def __str__(self):
        return "Area: " + str(self.get_area()) + ", Euro Standard: " + str(self.get_euro_standard()) + ", Count: " + str(self.get_count()) 
    
    
class Moto(Vehicles):
    def __init__(self, area, euro_standard, count, engine_size):
        super().__init__ (area, euro_standard, count)
        self.__engine_size = engine_size

    def get_engine_size(self):
        return self.__engine_size

    def set_engine_size(self, engine_size):
        self.__engine_size = engine_size
    
    def __str__(self):
        return super().__str__() + ", Engine Size: " + str(self.get_engine_size())

class Bus(Vehicles):
    def __init__(self, area, euro_standard, count, use_type):
        super().__init__ (area, euro_standard, count)
        self.__use_type = use_type

    def get_use_type(self):
        return self.__use_type

    def set_use_type(self, use_type):
        self.__use_type = use_type
    
    def __str__(self):
        return super().__str__() + ", Use Type: " + str(self.get_use_type())

class Fleet_Registry:
    def __init__(self):
        self.vehicles = []

    def add_vehicle(self, vehicle):
        self.vehicles.append(vehicle)


    @classmethod
    def load_from_csv(cls, moto_file, bus_file):
        registry = cls()

        with open(moto_file, mode='r', newline='') as file:
            reader = csv.DictReader(file, delimiter=',')

            euro_columns = [
                column for column in reader.fieldnames
                if column.startswith("EURO ")
            ]

            for row in reader:
                row = {key.strip(): value for key, value in row.items()}

                area = row["AREA GEOGRAFICA"]
                engine_size = row["FASCIA"]

                for euro in euro_columns:
                    count = int(float(row[euro])) if row[euro] else 0

                    vehicle = Moto(
                        area,
                        euro,
                        count,
                        engine_size
                    )

                    registry.add_vehicle(vehicle)

        with open(bus_file, mode='r', newline='') as file:
            reader = csv.DictReader(file, delimiter=',')

            euro_columns = [
                column for column in reader.fieldnames
                if column.startswith("EURO ")
            ]

            for row in reader:
                row = {key.strip(): value for key, value in row.items()}

                area = row["AREA GEOGRAFICA"]
                use_type = row["USO"]

                for euro in euro_columns:
                    count = int(float(row[euro])) if row[euro] else 0

                    vehicle = Bus(
                        area,
                        euro,
                        count,
                        use_type
                    )

                    registry.add_vehicle(vehicle)

        return registry
    
    def get_valid_euros(self, vehicle_type):
        if vehicle_type == "moto":
            vehicles = [
                vehicle for vehicle in self.vehicles
                if isinstance(vehicle, Moto)
            ]

        if vehicle_type == "bus":
            vehicles = [
                vehicle for vehicle in self.vehicles
                if isinstance(vehicle, Bus)
            ]

        if vehicle_type != "moto" and vehicle_type != "bus":
            raise ValueError("Invalid vehicle type")

        valid_euros = sorted(set(
            vehicle.get_euro_standard() for vehicle in vehicles
        ))

        return valid_euros
    
    def validate_euro(self, vehicle_type, euro_str):
        valid_euros = self.get_valid_euros(vehicle_type)
        if euro_str not in valid_euros:
            raise ValueError(
                f"Invalid Euro standard '{euro_str}' for vehicle type '{vehicle_type}'. "
                f"Valid standards are: {valid_euros}"
            )

    def get_top_vehicle_counts_by_euro_limit(self, vehicle_type, top_n, max_euro_standard):
        valid_euros = self.get_valid_euros(vehicle_type)
        max_index = valid_euros.index(max_euro_standard)
        if vehicle_type == "moto":
            vehicle_class = Moto
        else:
            vehicle_class = Bus
        filtered_vehicles = [
            vehicle for vehicle in self.vehicles
            if isinstance(vehicle, vehicle_class)
            and valid_euros.index(vehicle.get_euro_standard()) <= max_index
        ]
        sorted_vehicles = sorted(
            filtered_vehicles,
            key=lambda vehicle: vehicle.get_count(),
            reverse=True
        )
        return sorted_vehicles[:top_n]


        
