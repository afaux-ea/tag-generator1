"""
Date Panel Widget

Panel for displaying and selecting sample dates.
"""

from PyQt5.QtWidgets import QListWidgetItem, QCheckBox

from ..base import BasePanel, create_location_header


class DatePanel(BasePanel):
    """
    Panel for displaying and selecting sample dates.
    
    Shows a listbox with sample dates for selection.
    """
    
    def __init__(self):
        super().__init__(title="Sampling Dates", has_select_all=False)
    
    def update_dates(self, location_dates):
        """Update the available dates for each location."""
        # Store the location_dates for use in _create_items
        self.location_dates = location_dates
        
        # Create a flat list of items for the base panel
        # Each item will be either a location header or a date
        items = []
        for location_id, dates in location_dates.items():
            if dates:  # Only add location if it has dates
                items.append(f"LOCATION_HEADER:{location_id}")
                for date in sorted(dates):
                    items.append(f"DATE:{location_id}:{date}")
        
        self.update_items(items)
    
    def _create_items(self):
        """Create list items for each date with checkboxes."""
        # Clear any existing checkboxes first
        self.checkboxes.clear()
        
        for item in self.items:
            if item.startswith("LOCATION_HEADER:"):
                # This is a location header
                location_id = item.split(":", 1)[1]
                header_item = create_location_header(location_id)
                self.listbox.addItem(header_item)
            elif item.startswith("DATE:"):
                # This is a date item
                parts = item.split(":", 2)
                location_id = parts[1]
                date = parts[2]
                
                # Create a simple text item first
                list_item = QListWidgetItem()
                self.listbox.addItem(list_item)
                
                # Create checkbox widget with text using BasePanel's method
                # Use the full item name as the key for proper signal handling
                checkbox = self._create_checkbox(item)
                
                # Set the checkbox as the item widget
                self.listbox.setItemWidget(list_item, checkbox)
                
                # Store checkbox reference with full item name as key (this is what BasePanel expects)
                self.checkboxes[item] = checkbox
    
    def _create_checkbox(self, item_name):
        """Create a checkbox for a date item with just the date as text."""
        if item_name.startswith("DATE:"):
            # Extract just the date part for display
            parts = item_name.split(":", 2)
            if len(parts) >= 3:
                date_text = parts[2]
            else:
                date_text = item_name
        else:
            date_text = item_name
            
        checkbox = QCheckBox(date_text)
        checkbox.setStyleSheet("""
            QCheckBox {
                color: #333;
                padding: 8px;
                spacing: 8px;
                min-height: 20px;
            }
        """)
        checkbox.stateChanged.connect(self._on_item_changed)
        return checkbox
    
    # Alias for backward compatibility
    dates_changed = BasePanel.selection_changed
    
    def get_selected_dates(self):
        """Get the currently selected dates with location information."""
        selected_items = self.get_selected_items()
        selected_dates = []
        
        for item in selected_items:
            if item.startswith("DATE:"):
                # Return the full date item with location information
                selected_dates.append(item)
        
        return selected_dates 