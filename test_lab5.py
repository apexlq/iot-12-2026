import unittest

from lab5 import Country, Land, calculatePopulationDensity


class LandTests(unittest.TestCase):
    def test_get_countries_returns_independent_list(self):
        country = Country(name="Test")
        land = Land("Test")
        land.add_country(country)

        countries = land.get_countries()
        self.assertEqual(countries, [country])
        countries.clear()

        self.assertEqual(land.get_countries(), [country])
        land.add_country(Country(name="Another"))
        self.assertEqual(len(land.get_countries()), 2)


class PopulationDensityTests(unittest.TestCase):
    def test_empty_country_list_returns_zero(self):
        self.assertEqual(calculatePopulationDensity(), 0.0)


if __name__ == "__main__":
    unittest.main()
