"""
Unit Converter Application

A flexible unit converter that supports temperature, length, and weight conversions.
Designed to be easily extensible with new unit types.
"""

from abc import ABC, abstractmethod
from typing import Dict, List


class UnitConverter(ABC):
    """Abstract base class for unit converters."""

    @abstractmethod
    def DoConversion(self, val: float, fromUnit: str, ToUnit: str) -> float:
        """Convert a value from one unit to another."""
        pass

    @abstractmethod
    def getAvailable_units(self) -> List[str]:
        """Get list of available units for this converter."""
        pass

    @abstractmethod
    def Get_Unit_Name(self) -> str:
        """Get the name of this unit type (e.g., 'Temperature', 'Length')."""
        pass


class TemperatureConverter(UnitConverter):
    """Converter for temperature units."""

    def __init__(self):
        self.Available_Units = ["celsius", "fahrenheit", "kelvin"]

    def DoConversion(self, val: float, fromUnit: str, ToUnit: str) -> float:
        """Convert temperature between Celsius, Fahrenheit, and Kelvin."""
        FROM_unit = fromUnit.lower()
        to_UNIT = ToUnit.lower()

        if FROM_unit not in self.Available_Units or to_UNIT not in self.Available_Units:
            raise ValueError(f"Invalid unit. Available units: {self.Available_Units}")

        # Convert to Celsius first
        if FROM_unit == "fahrenheit":
            celsius_temp = (val - 32) * 5 / 9
        elif FROM_unit == "kelvin":
            celsius_temp = val - 273.15
        else:  # celsius
            celsius_temp = val

        # Convert from Celsius to target unit
        if to_UNIT == "fahrenheit":
            return celsius_temp * 9 / 5 + 32
        elif to_UNIT == "kelvin":
            return celsius_temp + 273.15
        else:  # celsius
            return celsius_temp

    def getAvailable_units(self) -> List[str]:
        return self.Available_Units.copy()

    def Get_Unit_Name(self) -> str:
        return "Temperature"


class LengthConverter(UnitConverter):
    """Converter for length units."""

    def __init__(self):
        # All conversions to meters
        self.meters_conversion = {
            "mm": 0.001,
            "cm": 0.01,
            "m": 1.0,
            "km": 1000.0,
            "inch": 0.0254,
            "ft": 0.3048,
            "yard": 0.9144,
            "mile": 1609.34,
        }
        self.unit_LIST = list(self.meters_conversion.keys())

    def DoConversion(self, val: float, fromUnit: str, ToUnit: str) -> float:
        """Convert length between different units."""
        FROM_unit = fromUnit.lower()
        to_UNIT = ToUnit.lower()

        if FROM_unit not in self.unit_LIST or to_UNIT not in self.unit_LIST:
            raise ValueError(f"Invalid unit. Available units: {self.unit_LIST}")

        # Convert to meters, then to target unit
        meter_value = val * self.meters_conversion[FROM_unit]
        return meter_value / self.meters_conversion[to_UNIT]

    def getAvailable_units(self) -> List[str]:
        return self.unit_LIST.copy()

    def Get_Unit_Name(self) -> str:
        return "Length"


class WeightConverter(UnitConverter):
    """Converter for weight units."""

    def __init__(self):
        # All conversions to grams
        self.ToGrams = {
            "mg": 0.001,
            "g": 1.0,
            "kg": 1000.0,
            "oz": 28.3495,
            "lb": 453.592,
            "stone": 6350.29,
            "ton": 1000000.0,
        }
        self.UNITS_available = list(self.ToGrams.keys())

    def DoConversion(self, val: float, fromUnit: str, ToUnit: str) -> float:
        """Convert weight between different units."""
        FROM_unit = fromUnit.lower()
        to_UNIT = ToUnit.lower()

        if FROM_unit not in self.UNITS_available or to_UNIT not in self.UNITS_available:
            raise ValueError(f"Invalid unit. Available units: {self.UNITS_available}")

        # Convert to grams, then to target unit
        grams_val = val * self.ToGrams[FROM_unit]
        return grams_val / self.ToGrams[to_UNIT]

    def getAvailable_units(self) -> List[str]:
        return self.UNITS_available.copy()

    def Get_Unit_Name(self) -> str:
        return "Weight"


class UnitConverterApp:
    """Main application class that manages all unit converters."""

    def __init__(self):
        self.ALL_converters: Dict[str, UnitConverter] = {
            "temperature": TemperatureConverter(),
            "length": LengthConverter(),
            "weight": WeightConverter(),
        }

    def addConverter(self, converter_name: str, new_converter: UnitConverter):
        """Add a new converter to the application."""
        self.ALL_converters[converter_name.lower()] = new_converter

    def Get_converter_Names(self) -> List[str]:
        """Get list of available converter types."""
        return list(self.ALL_converters.keys())

    def DoConvert(
        self, TYPE_converter: str, input_value: float, from_UNIT: str, TO_unit: str
    ) -> float:
        """Perform unit conversion."""
        converter_TYPE = TYPE_converter.lower()

        if converter_TYPE not in self.ALL_converters:
            raise ValueError(
                f"Invalid converter type. Available: {self.Get_converter_Names()}"
            )

        return self.ALL_converters[converter_TYPE].DoConversion(
            input_value, from_UNIT, TO_unit
        )

    def getUnits(self, TYPE_converter: str) -> List[str]:
        """Get available units for a specific converter type."""
        converter_TYPE = TYPE_converter.lower()

        if converter_TYPE not in self.ALL_converters:
            raise ValueError(
                f"Invalid converter type. Available: {self.Get_converter_Names()}"
            )

        return self.ALL_converters[converter_TYPE].getAvailable_units()

    def Display_Help(self):
        """Display help information about available converters and units."""
        print("\n=== Unit Converter Help ===")
        print("Available converter types:")

        for converter_name, CONVERTER_obj in self.ALL_converters.items():
            print(f"\n{CONVERTER_obj.Get_Unit_Name()} ({converter_name}):")
            available_units = CONVERTER_obj.getAvailable_units()
            print(f"  Units: {', '.join(available_units)}")

    def RunInteractive(self):
        """Run the interactive command-line interface."""
        print("=== Welcome to Unit Converter ===")
        print("Type 'help' for available units, 'quit' to exit")

        while True:
            try:
                print("\n" + "=" * 40)

                # Get converter type
                USER_converter_type = input(
                    "Enter converter type (temperature/length/weight): "
                ).strip()

                if USER_converter_type.lower() == "quit":
                    print("Goodbye!")
                    break
                elif USER_converter_type.lower() == "help":
                    self.Display_Help()
                    continue

                if USER_converter_type.lower() not in self.ALL_converters:
                    print(
                        f"Invalid converter type. Available: {self.Get_converter_Names()}"
                    )
                    continue

                # Display available units
                unit_options = self.getUnits(USER_converter_type)
                print(f"Available units: {', '.join(unit_options)}")

                # Get conversion details
                input_VALUE = float(input("Enter value to convert: "))
                FROM_unit_input = input("From unit: ").strip()
                TO_unit_input = input("To unit: ").strip()

                # Perform conversion
                conversion_RESULT = self.DoConvert(
                    USER_converter_type, input_VALUE, FROM_unit_input, TO_unit_input
                )

                # Display result
                print(
                    f"\nResult: {input_VALUE} {FROM_unit_input} = {conversion_RESULT:.6f} {TO_unit_input}"
                )

            except ValueError as e:
                print(f"Error: {e}")
            except KeyboardInterrupt:
                print("\nGoodbye!")
                break
            except Exception as e:
                print(f"Unexpected error: {e}")


if __name__ == "__main__":
    app_instance = UnitConverterApp()
    app_instance.RunInteractive()
