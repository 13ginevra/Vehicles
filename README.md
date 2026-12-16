## Implementation of a National Fleet Query

In this repository, you will find a file named ```fleet.py``` containing a small nested dictionary, which is an excerpt from the 2025 national fleet data. This nested dictionary is our toy data. It contains the number of motorcycles and buses categorized by geographical area, category (engine size for motorcycles and use type for buses), and Euro emission standard. For simplicity, toy data includes only two geographical areas and two emission standards.

In the same file, you will also find two functions. These functions inspect and query the data.  They are used in the ```main.py``` file to test looking up valid vehicle entries (such as motorcycles in "ITALIA NORD-OCCIDENTALE") as well as an invalid combination.

## Tests

The project has a test suite written with the Python ```unittest``` module, in ```tests/test_fleet_registry.py```. The class ```TestFleetRegistryModule``` contains:

- a smoke test of the ```Moto``` and ```Bus``` objects (getters, setters and ```__str__```);
- a test of the validation of the Euro standards;
- a test of the CSV loading and of the query for the top vehicle counts.

Before each test, temporary CSV files are created (```test_moto_temp.csv``` and ```test_bus_temp.csv```). They are deleted after each test, so the repository stays clean.

To run the tests, execute this command from the root of the project:

```
python -m unittest -v tests/test_fleet_registry.py
```

## Credits:

The data set is excerpt from a much larger one provided by the Automobile Club of Italy (ACI) representing the state of the Italian vehicle fleet in 2025. The full data set is publicly available on the ACI Autoritratti page:

https://aci.gov.it/attivita-e-progetti/studi-e-ricerche/autoritratto/

