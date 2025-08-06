# Tag Generator

A desktop application for generating tags from Excel data files. The application allows users to select input files, filter by location, analyte, and date, then export formatted tags to Excel.

## Features

- Load and parse Excel files with complex header structures
- Filter data by location ID, analyte categories, and sampling dates
- Generate formatted tags with highlighting based on threshold values
- Export results to Excel with proper formatting

## Installation

1. Install Python dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Run the application:
   ```bash
   python main.py
   ```

## Usage

1. Click "Browse" to select an input Excel file
2. Select desired locations, analytes, and dates
3. Click "Save Tags" to generate the tags
4. Click "Export to Excel" to save the results

## Project Structure

- `main.py` - Application entry point
- `src/gui/` - PyQt5 GUI components
- `src/logic/` - Core processing logic
- `src/models/` - Data structures and helpers
- `data/` - Sample/test Excel files
- `resources/` - Icons and assets 