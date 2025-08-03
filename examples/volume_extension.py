"""
Example extension: Adding a Volume Converter

This demonstrates how easy it is to extend the Unit Converter
with new unit types by implementing the UnitConverter interface.
"""

from unit_converter.unit_converter import UnitConverter, UnitConverterApp


class VolumeConverter(UnitConverter):
    """Converter for volume units."""

    def __init__(self):
        # All conversions to liters
        self.to_liters = {
            "ml": 0.001,
            "l": 1.0,
            "gallon": 3.78541,
            "quart": 0.946353,
            "pint": 0.473176,
            "cup": 0.236588,
            "fl_oz": 0.0295735,
            "tbsp": 0.0147868,
            "tsp": 0.00492892,
        }
        self.units = list(self.to_liters.keys())

    def convert(self, value: float, from_unit: str, to_unit: str) -> float:
        """Convert volume between different units."""
        from_unit = from_unit.lower()
        to_unit = to_unit.lower()

        if from_unit not in self.units or to_unit not in self.units:
            raise ValueError(f"Invalid unit. Available units: {self.units}")

        # Convert to liters, then to target unit
        liters = value * self.to_liters[from_unit]
        return liters / self.to_liters[to_unit]

    def get_available_units(self):
        return self.units.copy()

    def get_unit_name(self) -> str:
        return "Volume"


def demo_volume_converter():
    """Demonstrate adding the volume converter to the app."""
    print("=== Volume Converter Extension Demo ===")

    # Create the main app
    app = UnitConverterApp()

    # Add the new volume converter
    volume_converter = VolumeConverter()
    app.add_converter("volume", volume_converter)

    # Show that it's been added
    print(f"Available converters: {app.get_converter_names()}")

    # Test some conversions
    print("\nVolume conversion examples:")

    # Liters to milliliters
    result = app.convert("volume", 1, "l", "ml")
    print(f"1 liter = {result} milliliters")

    # Gallons to liters
    result = app.convert("volume", 1, "gallon", "l")
    print(f"1 gallon = {result:.3f} liters")

    # Cups to fluid ounces
    result = app.convert("volume", 2, "cup", "fl_oz")
    print(f"2 cups = {result:.2f} fluid ounces")

    # Show available units
    units = app.get_units("volume")
    print(f"\nAvailable volume units: {', '.join(units)}")


if __name__ == "__main__":
    demo_volume_converter()
