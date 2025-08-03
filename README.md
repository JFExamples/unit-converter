# %100 Vibe Coded Unit Converter

A flexible and extensible Python unit converter that supports temperature, length, and weight conversions. Designed with a clean architecture that makes it easy to add new unit types.

## Features

- **Temperature Conversions**: Celsius, Fahrenheit, Kelvin
- **Length Conversions**: mm, cm, m, km, inch, ft, yard, mile
- **Weight Conversions**: mg, g, kg, oz, lb, stone, ton
- **Interactive CLI**: User-friendly command-line interface
- **Extensible Design**: Easy to add new unit types
- **Comprehensive Testing**: Full test suite included

## Installation

```bash
# Clone or download the project
cd name_consistently

# Install dependencies (if any added to pyproject.toml)
pip install -e .
```

## Quick Start

### Easy Interactive Mode

```bash
python run_converter.py
```

This starts the interactive converter where you can easily convert between units.

### Interactive Mode

Run the interactive converter:

```bash
python name_consistently/unit_converter.py
```

This will start an interactive session where you can:

- Choose converter type (temperature/length/weight)
- See available units
- Enter values to convert
- Get instant results

### Command Line Interface

For quick conversions:

```bash
python name_consistently/cli.py temperature 100 celsius fahrenheit
# Output: 100.0 celsius = 212.000000 fahrenheit

python name_consistently/cli.py length 5 ft inch
# Output: 5.0 ft = 60.000000 inch

python name_consistently/cli.py weight 1 kg lb
# Output: 1.0 kg = 2.204623 lb
```

List available units:

```bash
python name_consistently/cli.py temperature 0 celsius fahrenheit --list-units
# Output: Available units for temperature: celsius, fahrenheit, kelvin
```

### Programmatic Usage

```python
from name_consistently.unit_converter import UnitConverterApp

app = UnitConverterApp()

# Convert temperature
result = app.convert('temperature', 0, 'celsius', 'fahrenheit')
print(f"0°C = {result}°F")  # 0°C = 32.0°F

# Convert length
result = app.convert('length', 1, 'mile', 'km')
print(f"1 mile = {result} km")  # 1 mile = 1.60934 km

# Convert weight
result = app.convert('weight', 1, 'lb', 'kg')
print(f"1 lb = {result} kg")  # 1 lb = 0.453592 kg
```

## Supported Units

### Temperature

- `celsius` (°C)
- `fahrenheit` (°F)
- `kelvin` (K)

### Length

- `mm` (millimeters)
- `cm` (centimeters)
- `m` (meters)
- `km` (kilometers)
- `inch` (inches)
- `ft` (feet)
- `yard` (yards)
- `mile` (miles)

### Weight

- `mg` (milligrams)
- `g` (grams)
- `kg` (kilograms)
- `oz` (ounces)
- `lb` (pounds)
- `stone` (stones)
- `ton` (metric tons)

## Examples

See the `examples/` directory for comprehensive usage examples:

```bash
# Run usage examples
python examples/usage_examples.py

# See volume converter extension example
python examples/volume_extension.py
```

## Extending with New Unit Types

The converter is designed to be easily extensible. Here's how to add a new unit type:

1. **Create a new converter class** that inherits from `UnitConverter`:

```python
from name_consistently.unit_converter import UnitConverter

class VolumeConverter(UnitConverter):
    def __init__(self):
        self.to_liters = {
            'ml': 0.001,
            'l': 1.0,
            'gallon': 3.78541,
            # Add more units...
        }
        self.units = list(self.to_liters.keys())

    def convert(self, value: float, from_unit: str, to_unit: str) -> float:
        # Convert to base unit (liters), then to target
        liters = value * self.to_liters[from_unit.lower()]
        return liters / self.to_liters[to_unit.lower()]

    def get_available_units(self):
        return self.units.copy()

    def get_unit_name(self) -> str:
        return "Volume"
```

2. **Add it to the main application**:

```python
app = UnitConverterApp()
app.add_converter('volume', VolumeConverter())
```

See `examples/volume_extension.py` for a complete example.

## Testing

Run the test suite:

```bash
python -m pytest tests/
# Or
python -m unittest tests/test_unit_converter.py
```

## Architecture

The project uses a clean, extensible architecture:

- **`UnitConverter`**: Abstract base class defining the interface
- **Specific Converters**: `TemperatureConverter`, `LengthConverter`, `WeightConverter`
- **`UnitConverterApp`**: Main application class that manages all converters
- **CLI Interfaces**: Interactive and command-line interfaces

This design makes it easy to:

- Add new unit types
- Maintain existing conversions
- Test individual components
- Extend functionality

## Project Structure

```
name_consistently/
├── name_consistently/
│   ├── __init__.py
│   ├── unit_converter.py      # Main converter classes
│   └── cli.py                 # Command-line interface
├── tests/
│   ├── __init__.py
│   └── test_unit_converter.py # Test suite
├── examples/
│   ├── usage_examples.py      # Usage demonstrations
│   └── volume_extension.py    # Extension example
├── README.md
└── pyproject.toml
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Add your changes with tests
4. Run the test suite
5. Submit a pull request

## License

This project is open source. Feel free to use and modify as needed.
