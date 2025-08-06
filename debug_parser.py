import pandas as pd
import sys
import os

# Add the src directory to the path
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from logic.parser import ExcelParser

def debug_parser():
    parser = ExcelParser()
    
    # Load the CSV file
    success = parser.load_file('../context/Book1.csv')
    if not success:
        print("Failed to load file")
        return
    
    print("=== PARSER DEBUG ===")
    print(f"Data shape: {parser.data.shape}")
    print(f"Number of categories: {len(parser.categories)}")
    
    for i, category in enumerate(parser.categories):
        print(f"\nCategory {i+1}: {category.name}")
        print(f"  Number of analytes: {len(category.analytes)}")
        for j, analyte in enumerate(category.analytes):
            print(f"    Analyte {j+1}: {analyte.name}")
    
    print(f"\nTotal analytes: {len(parser.analytes)}")
    for analyte in parser.analytes:
        print(f"  {analyte.name} (Category: {analyte.category})")
    
    # Let's also check the raw data around the category rows
    print("\n=== RAW DATA CHECK ===")
    for row_idx in range(5, 15):  # Check rows 5-14
        col_a = parser.data.iloc[row_idx, 0]
        col_b = parser.data.iloc[row_idx, 1]
        col_c = parser.data.iloc[row_idx, 2]
        print(f"Row {row_idx}: A='{col_a}', B='{col_b}', C='{col_c}'")
        
        # Check if other columns have content
        other_cols_have_content = False
        for col_idx in range(1, len(parser.data.columns)):
            if pd.notna(parser.data.iloc[row_idx, col_idx]) and str(parser.data.iloc[row_idx, col_idx]).strip():
                other_cols_have_content = True
                break
        
        print(f"  Other columns have content: {other_cols_have_content}")

if __name__ == "__main__":
    debug_parser() 