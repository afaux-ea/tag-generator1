#!/usr/bin/env python3
"""
Tag Generator - Main Application Entry Point

This module launches the PyQt5 desktop application for generating tags from Excel data.
It connects the GUI components to the core processing logic.
"""

import sys
import os
from PyQt5.QtWidgets import QApplication
from PyQt5.QtGui import QIcon
from src.gui.main_window import MainWindow


def main():
    """Launch the Tag Generator application."""
    app = QApplication(sys.argv)
    app.setApplicationName("Tag Generator")
    app.setApplicationVersion("1.0.0")
    
    # Set application icon
    icon_path = os.path.join(os.path.dirname(__file__), "src", "images", "tag_icon.ico")
    if os.path.exists(icon_path):
        app.setWindowIcon(QIcon(icon_path))
    
    # Create and show the main window
    window = MainWindow()
    window.show()
    
    # Start the application event loop
    sys.exit(app.exec_())


if __name__ == "__main__":
    main() 