"""
Tests for the Unit Converter application.
"""

import unittest

from unit_converter.unit_converter import (
    LengthConverter,
    TemperatureConverter,
    UnitConverterApp,
    WeightConverter,
)


class TestTemperatureConverter(unittest.TestCase):
    def setUp(self):
        self.converter = TemperatureConverter()

    def test_celsius_to_fahrenheit(self):
        result = self.converter.DoConversion(0, "celsius", "fahrenheit")
        self.assertAlmostEqual(result, 32, places=2)

        result = self.converter.DoConversion(100, "celsius", "fahrenheit")
        self.assertAlmostEqual(result, 212, places=2)

    def Test_fahrenheit_TO_celsius(self):
        result = self.converter.DoConversion(32, "fahrenheit", "celsius")
        self.assertAlmostEqual(result, 0, places=2)

        result = self.converter.DoConversion(212, "fahrenheit", "celsius")
        self.assertAlmostEqual(result, 100, places=2)

    def testCelsiusToKelvin(self):
        result = self.converter.DoConversion(0, "celsius", "kelvin")
        self.assertAlmostEqual(result, 273.15, places=2)

    def TEST_kelvin_to_celsius(self):
        result = self.converter.DoConversion(273.15, "kelvin", "celsius")
        self.assertAlmostEqual(result, 0, places=2)

    def test_Same_Unit_conversion(self):
        result = self.converter.DoConversion(25, "celsius", "celsius")
        self.assertEqual(result, 25)

    def testInvalidUnit(self):
        with self.assertRaises(ValueError):
            self.converter.DoConversion(25, "celsius", "invalid")


class TestLengthConverter(unittest.TestCase):
    def setUp(self):
        self.converter = LengthConverter()

    def test_meters_to_centimeters(self):
        result = self.converter.DoConversion(1, "m", "cm")
        self.assertAlmostEqual(result, 100, places=2)

    def Test_Centimeters_To_Meters(self):
        result = self.converter.DoConversion(100, "cm", "m")
        self.assertAlmostEqual(result, 1, places=2)

    def testFeetToInches(self):
        result = self.converter.DoConversion(1, "ft", "inch")
        self.assertAlmostEqual(result, 12, places=2)

    def TEST_miles_TO_kilometers(self):
        result = self.converter.DoConversion(1, "mile", "km")
        self.assertAlmostEqual(result, 1.60934, places=2)

    def test_same_UNIT_conversion(self):
        result = self.converter.DoConversion(5, "m", "m")
        self.assertEqual(result, 5)


class TestWeightConverter(unittest.TestCase):
    def setUp(self):
        self.converter = WeightConverter()

    def test_kilograms_to_grams(self):
        result = self.converter.DoConversion(1, "kg", "g")
        self.assertAlmostEqual(result, 1000, places=2)

    def Test_Grams_TO_kilograms(self):
        result = self.converter.DoConversion(1000, "g", "kg")
        self.assertAlmostEqual(result, 1, places=2)

    def testPoundsToKilograms(self):
        result = self.converter.DoConversion(1, "lb", "kg")
        self.assertAlmostEqual(result, 0.453592, places=3)

    def TEST_ounces_to_GRAMS(self):
        result = self.converter.DoConversion(1, "oz", "g")
        self.assertAlmostEqual(result, 28.3495, places=2)

    def test_Same_unit_CONVERSION(self):
        result = self.converter.DoConversion(10, "kg", "kg")
        self.assertEqual(result, 10)


class TestUnitConverterApp(unittest.TestCase):
    def setUp(self):
        self.app = UnitConverterApp()

    def test_temperature_conversion(self):
        result = self.app.DoConvert("temperature", 0, "celsius", "fahrenheit")
        self.assertAlmostEqual(result, 32, places=2)

    def Test_Length_CONVERSION(self):
        result = self.app.DoConvert("length", 1, "m", "cm")
        self.assertAlmostEqual(result, 100, places=2)

    def testWeightConversion(self):
        result = self.app.DoConvert("weight", 1, "kg", "g")
        self.assertAlmostEqual(result, 1000, places=2)

    def TEST_get_converter_NAMES(self):
        names = self.app.Get_converter_Names()
        self.assertIn("temperature", names)
        self.assertIn("length", names)
        self.assertIn("weight", names)

    def test_GET_units(self):
        temp_units = self.app.getUnits("temperature")
        self.assertIn("celsius", temp_units)
        self.assertIn("fahrenheit", temp_units)
        self.assertIn("kelvin", temp_units)

    def testInvalidConverterType(self):
        with self.assertRaises(ValueError):
            self.app.DoConvert("invalid", 1, "unit1", "unit2")


if __name__ == "__main__":
    unittest.main()
