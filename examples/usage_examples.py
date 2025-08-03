"""
Example usage of the Unit Converter application.

This script demonstrates various ways to use the unit converter
and shows the results of different conversions.
"""

from unit_converter.unit_converter import UnitConverterApp


def run_examples():
    """Run various conversion examples."""
    app = UnitConverterApp()

    print("=== Unit Converter Examples ===\n")

    # Temperature conversions
    print("🌡️  TEMPERATURE CONVERSIONS:")
    temp_examples = [
        (0, "celsius", "fahrenheit", "Freezing point of water"),
        (100, "celsius", "fahrenheit", "Boiling point of water"),
        (98.6, "fahrenheit", "celsius", "Normal body temperature"),
        (273.15, "kelvin", "celsius", "Absolute zero in Celsius"),
        (0, "kelvin", "fahrenheit", "Absolute zero in Fahrenheit"),
    ]

    for value, from_unit, to_unit, description in temp_examples:
        result = app.convert("temperature", value, from_unit, to_unit)
        print(
            f"  {value}° {from_unit.title()} = {result:.2f}° {to_unit.title()} ({description})"
        )

    # Length conversions
    print("\n📏 LENGTH CONVERSIONS:")
    length_examples = [
        (1, "m", "ft", "1 meter in feet"),
        (5, "ft", "inch", "5 feet in inches"),
        (1, "mile", "km", "1 mile in kilometers"),
        (100, "mm", "cm", "100 millimeters in centimeters"),
        (1, "yard", "m", "1 yard in meters"),
    ]

    for value, from_unit, to_unit, description in length_examples:
        result = app.convert("length", value, from_unit, to_unit)
        print(f"  {value} {from_unit} = {result:.3f} {to_unit} ({description})")

    # Weight conversions
    print("\n⚖️  WEIGHT CONVERSIONS:")
    weight_examples = [
        (1, "kg", "lb", "1 kilogram in pounds"),
        (16, "oz", "lb", "16 ounces in pounds"),
        (1, "lb", "g", "1 pound in grams"),
        (1000, "g", "kg", "1000 grams in kilograms"),
        (1, "stone", "kg", "1 stone in kilograms"),
    ]

    for value, from_unit, to_unit, description in weight_examples:
        result = app.convert("weight", value, from_unit, to_unit)
        print(f"  {value} {from_unit} = {result:.3f} {to_unit} ({description})")

    # Show available units
    print("\n📋 AVAILABLE UNITS:")
    for converter_type in app.get_converter_names():
        units = app.get_units(converter_type)
        converter = app.converters[converter_type]
        print(f"  {converter.get_unit_name()}: {', '.join(units)}")


def cooking_conversion_examples():
    """Examples useful for cooking and baking."""
    app = UnitConverterApp()

    print("\n\n👨‍🍳 COOKING CONVERSION EXAMPLES:")

    cooking_examples = [
        # Temperature
        ("temperature", 350, "fahrenheit", "celsius", "Oven temperature for baking"),
        ("temperature", 180, "celsius", "fahrenheit", "European oven temp to US"),
        # Weight (useful for baking)
        ("weight", 1, "lb", "kg", "1 pound of flour"),
        ("weight", 250, "g", "oz", "Butter in recipe"),
        ("weight", 8, "oz", "g", "Cream cheese"),
        # Length (for baking pans)
        ("length", 9, "inch", "cm", "9-inch cake pan diameter"),
        ("length", 2.5, "cm", "inch", "Cookie thickness"),
    ]

    for conv_type, value, from_unit, to_unit, description in cooking_examples:
        result = app.convert(conv_type, value, from_unit, to_unit)
        print(f"  {value} {from_unit} = {result:.2f} {to_unit} ({description})")


def scientific_examples():
    """Examples useful for scientific calculations."""
    app = UnitConverterApp()

    print("\n\n🔬 SCIENTIFIC EXAMPLES:")

    scientific_examples = [
        ("temperature", -273.15, "celsius", "kelvin", "Absolute zero"),
        ("temperature", 5778, "kelvin", "celsius", "Sun's surface temperature"),
        ("length", 1, "km", "mm", "1 kilometer in millimeters"),
        ("length", 299792458, "m", "km", "Speed of light per second"),
        ("weight", 1, "ton", "kg", "1 metric ton"),
    ]

    for conv_type, value, from_unit, to_unit, description in scientific_examples:
        result = app.convert(conv_type, value, from_unit, to_unit)
        print(f"  {value} {from_unit} = {result:,.0f} {to_unit} ({description})")


if __name__ == "__main__":
    run_examples()
    cooking_conversion_examples()
    scientific_examples()

    print("\n\n🚀 Ready to use the Unit Converter!")
    print("Run 'python name_consistently/unit_converter.py' for interactive mode")
    print("Run 'python name_consistently/cli.py' for command-line usage")
