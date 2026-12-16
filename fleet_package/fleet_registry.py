import csv
from pathlib import Path

# the CSV files are in the project folder, one level above this package
DATA_FOLDER = Path(__file__).resolve().parent.parent
MOTO_FILE = DATA_FOLDER / "moto.csv"
BUS_FILE = DATA_FOLDER / "bus.csv"


# Parent class: holds the data shared by every kind of vehicle.
class Vehicle:
    """ This class represents a Vehicle ."""
    def __init__ (self, area, euro_standard, count):
        self.__area = area
        self.__euro_standard = euro_standard
        self.__count = count

    # Getters and setters: the attributes start with "__", so they are
    # read and changed from outside only through these methods.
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
    
    
# Child class: a Vehicle that also has an engine size (FASCIA column).
class Moto(Vehicle):
    def __init__(self, area, euro_standard, count, engine_size):
        super().__init__ (area, euro_standard, count)
        self.__engine_size = engine_size

    def get_engine_size(self):
        return self.__engine_size

    def set_engine_size(self, engine_size):
        self.__engine_size = engine_size
    
    def __str__(self):
        return (f"Count: {self.get_count()}, Type: Moto, "
                f"Area: {self.get_area()}, "
                f"Engine Size: {self.get_engine_size()}, "
                f"Euro Std: {self.get_euro_standard()}")

# Child class: a Vehicle that also has a use type (USO column).
class Bus(Vehicle):
    def __init__(self, area, euro_standard, count, use_type):
        super().__init__ (area, euro_standard, count)
        self.__use_type = use_type

    def get_use_type(self):
        return self.__use_type

    def set_use_type(self, use_type):
        self.__use_type = use_type
    
    def __str__(self):
        return (f"Count: {self.get_count()}, Type: Bus, "
                f"Area: {self.get_area()}, "
                f"Use Type: {self.get_use_type()}, "
                f"Euro Std: {self.get_euro_standard()}")

# Collects all Moto and Bus objects and answers the queries on them.
class Fleet_Registry:
    def __init__(self):
        self.vehicles = []

    def add_vehicle(self, vehicle):
        self.vehicles.append(vehicle)


    # Factory method: it is called on the class itself and returns
    # a registry already filled with the data.
    @classmethod
    def load_from_csv(cls, moto_file=MOTO_FILE, bus_file=BUS_FILE):
        """Create a registry from the motorcycle and bus CSV files."""
        registry = cls()
        registry._load_file(moto_file, Moto, "FASCIA")
        registry._load_file(bus_file, Bus, "USO")
        return registry

    def _load_file(self, path, vehicle_class, detail_column):
        """Add one vehicle for each row and Euro column of a CSV file."""
        with open(path, mode="r", newline="") as file:
            reader = csv.DictReader(file)
            # the header names have spaces around them, e.g. " EURO 0 "
            reader.fieldnames = [name.strip() for name in reader.fieldnames]

            # read the Euro columns from the header, because moto and bus
            # have different Euro standards
            euro_columns = [
                column for column in reader.fieldnames
                if column.startswith("EURO ")
            ]

            for row in reader:
                for column in euro_columns:
                    # an empty cell means no vehicles
                    count = int(row[column]) if row[column] else 0

                    # vehicle_class is Moto or Bus; "EURO 5B" is stored as "5B"
                    self.add_vehicle(vehicle_class(
                        row["AREA GEOGRAFICA"],
                        column.removeprefix("EURO "),
                        count,
                        row[detail_column]
                    ))

    # Returns the Euro standards that exist for one vehicle type.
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

        # set() removes duplicates; sorted() puts them from oldest to newest
        # (as text: "5" < "5B" < "6")
        valid_euros = sorted(set(
            vehicle.get_euro_standard() for vehicle in vehicles
        ))

        return valid_euros
    
    # Raises an error if the Euro standard does not exist for that type.
    def validate_euro(self, vehicle_type, euro_str):
        valid_euros = self.get_valid_euros(vehicle_type)
        if euro_str not in valid_euros:
            raise ValueError(
                f"Invalid Euro standard '{euro_str}' for vehicle type '{vehicle_type}'. "
                f"Valid standards are: {valid_euros}"
            )

    # Core query: the top_n largest counts up to the given Euro standard.
    def get_top_vehicle_counts_by_euro_limit(self, vehicle_type, top_n, max_euro_standard):
        valid_euros = self.get_valid_euros(vehicle_type)
        # position of the limit in the ordered list of standards
        max_index = valid_euros.index(max_euro_standard)
        if vehicle_type == "moto":
            vehicle_class = Moto
        else:
            vehicle_class = Bus
        # keep the requested type, with a standard not after the limit
        filtered_vehicles = [
            vehicle for vehicle in self.vehicles
            if isinstance(vehicle, vehicle_class)
            and valid_euros.index(vehicle.get_euro_standard()) <= max_index
        ]
        # sort by count, largest first, and keep only the first top_n
        sorted_vehicles = sorted(
            filtered_vehicles,
            key=lambda vehicle: vehicle.get_count(),
            reverse=True
        )
        return sorted_vehicles[:top_n]

    def tearDown(self):
        if os.path.exists(self.moto_file):
            os.remove(self.moto_file)

        if os.path.exists(self.bus_file):
            os.remove(self.bus_file)