#!/usr/bin/env python3
"""
Easy entry point for the Unit Converter application.
"""

import os
import sys


def main():
    """Main entry point for the unit converter."""
    # Add the project root to Python path
    project_root = os.path.dirname(os.path.abspath(__file__))
    sys.path.insert(0, project_root)

    # Import after adding to path
    from unit_converter.unit_converter import UnitConverterApp

    app = UnitConverterApp()
    app.run_interactive()


if __name__ == "__main__":
    main()
