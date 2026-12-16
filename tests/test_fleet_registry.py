import unittest
import os

from fleet_package.fleet_registry import Fleet_Registry, Vehicle, Moto, Bus


class TestFleetRegistryModule(unittest.TestCase):
    def setUp(self):
        """Create temporary CSV files before every test."""
        self.moto_file = "test_moto_temp.csv"
        self.bus_file = "test_bus_temp.csv"

        # same headers as the real files; the last row of each file has
        # empty cells, which the loader must read as 0 vehicles
        with open(self.moto_file, "w", newline="") as f:
            f.write(" AREA GEOGRAFICA , FASCIA , EURO 0 , EURO 1 , EURO 2 \n")
            f.write("ITALIA CENTRALE,Fino a 125,100,50,10\n")
            f.write("ITALIA SUD,251 - 750,300,20,5\n")
            f.write("ISOLE,Oltre 750,,,\n")

        with open(self.bus_file, "w", newline="") as f:
            f.write(" AREA GEOGRAFICA , USO , EURO 0 , EURO 1 , EURO 6 \n")
            f.write("ITALIA CENTRALE,Pubblico,40,30,200\n")
            f.write("ITALIA SUD,Privato,60,10,90\n")
            f.write("ISOLE,Noleggio,,,\n")

    def tearDown(self):
        if os.path.exists(self.moto_file):
            os.remove(self.moto_file)
    
        if os.path.exists(self.bus_file):
            os.remove(self.bus_file)

    def test_smoke_vehicles(self):
        """Create a Moto and a Bus by hand and check getters, setters, __str__."""
        moto = Moto("ITALIA SUD", "3", 150, "251 - 750")
        bus = Bus("ITALIA CENTRALE", "6B", 40, "Pubblico")

        # getters of the Moto
        self.assertEqual(moto.get_area(), "ITALIA SUD")
        self.assertEqual(moto.get_euro_standard(), "3")
        self.assertEqual(moto.get_count(), 150)
        self.assertEqual(moto.get_engine_size(), "251 - 750")

        # getters of the Bus
        self.assertEqual(bus.get_area(), "ITALIA CENTRALE")
        self.assertEqual(bus.get_euro_standard(), "6B")
        self.assertEqual(bus.get_count(), 40)
        self.assertEqual(bus.get_use_type(), "Pubblico")

        # setters
        moto.set_count(200)
        moto.set_engine_size("Fino a 125")
        bus.set_use_type("Privato")
        self.assertEqual(moto.get_count(), 200)
        self.assertEqual(moto.get_engine_size(), "Fino a 125")
        self.assertEqual(bus.get_use_type(), "Privato")

        # overridden __str__ methods
        self.assertEqual(
            str(moto),
            "Count: 200, Type: Moto, Area: ITALIA SUD, "
            "Engine Size: Fino a 125, Euro Std: 3")
        self.assertEqual(
            str(bus),
            "Count: 40, Type: Bus, Area: ITALIA CENTRALE, "
            "Use Type: Privato, Euro Std: 6B")

    def test_validate_euro(self):
        """Check valid and invalid vehicle types and Euro standards."""
        registry = Fleet_Registry.load_from_csv(self.moto_file, self.bus_file)

        self.assertTrue(registry.validate_euro("moto", "0"))
        self.assertTrue(registry.validate_euro("bus", "5B"))
        self.assertFalse(registry.validate_euro("moto", "5B"))
        self.assertFalse(registry.validate_euro("bus", "9"))
        self.assertFalse(registry.validate_euro("car", "0"))

    def test_csv_loading_and_query(self):
        """Test CSV loading and vehicle query."""

        # Load the temporary CSV files
        registry = Fleet_Registry.load_from_csv(
            self.moto_file,
            self.bus_file
        )

        # Check that all vehicles have been loaded
        self.assertEqual(len(registry.vehicles), 18)

        # Check the number of Moto and Bus objects
        motos = [
            vehicle for vehicle in registry.vehicles
            if isinstance(vehicle, Moto)
        ]
        buses = [
            vehicle for vehicle in registry.vehicles
            if isinstance(vehicle, Bus)
        ]

        self.assertEqual(len(motos), 9)
        self.assertEqual(len(buses), 9)

        # Test Moto query: maximum Euro standard 1, top 3
        moto_results = registry.get_top_vehicle_counts_by_euro_limit(
            "moto", 3, "1"
        )

        self.assertEqual(
            [vehicle.get_count() for vehicle in moto_results],
            [300, 100, 50]
        )

        self.assertTrue(
            all(isinstance(vehicle, Moto) for vehicle in moto_results)
        )

        self.assertTrue(
            all(
                vehicle.get_euro_standard() in ["0", "1"]
                for vehicle in moto_results
            )
        )

        # Test Bus query: maximum Euro standard 1, top 2
        bus_results = registry.get_top_vehicle_counts_by_euro_limit(
            "bus", 2, "1"
        )

        self.assertEqual(
            [vehicle.get_count() for vehicle in bus_results],
            [60, 40]
        )

        self.assertTrue(
            all(isinstance(vehicle, Bus) for vehicle in bus_results)
        )