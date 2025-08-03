#!/usr/bin/env python3
"""
Command-line interface for the Unit Converter.
"""

import argparse
import sys

from unit_converter import UnitConverterApp


def main():
    parser = argparse.ArgumentParser(description="Convert between different units")
    parser.add_argument("type", help="Converter type (temperature, length, weight)")
    parser.add_argument("value", type=float, help="Value to convert")
    parser.add_argument("from_unit", help="Source unit")
    parser.add_argument("to_unit", help="Target unit")
    parser.add_argument(
        "--list-units",
        action="store_true",
        help="List available units for the converter type",
    )

    if len(sys.argv) == 1:
        # No arguments provided, run interactive mode
        app = UnitConverterApp()
        app.run_interactive()
        return

    args = parser.parse_args()
    app = UnitConverterApp()

    try:
        if args.list_units:
            units = app.get_units(args.type)
            print(f"Available units for {args.type}: {', '.join(units)}")
            return

        result = app.convert(args.type, args.value, args.from_unit, args.to_unit)
        print(f"{args.value} {args.from_unit} = {result:.6f} {args.to_unit}")

    except ValueError as e:
        print(f"Error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
