#!/usr/bin/env python3
"""
LSC to JPG Converter - Main Entry Point
Simple and Clean GUI
"""

import sys
import os

# Add src to path
sys.path.insert(0, os.path.dirname(__file__))

from src.gui.simple_gui import main

if __name__ == "__main__":
    main()
