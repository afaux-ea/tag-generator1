"""
Location Panel Widget

Panel for displaying and selecting location IDs with checkboxes.
"""

from PyQt5.QtWidgets import QListWidgetItem

from ..base import BasePanel


class LocationPanel(BasePanel):
    """
    Panel for displaying and selecting location IDs.
    
    Shows a listbox with checkboxes for all unique location IDs with a "Select All" option.
    """
    
    def __init__(self):
        super().__init__(title="Locations", has_select_all=True)
    
    def update_locations(self, locations):
        """Update the list of available locations."""
        self.update_items(locations)
    
    def _create_items(self):
        """Create list items for each location with checkboxes using batch processing."""
        # Create all checkboxes in batch
        self.checkboxes = self._batch_create_checkboxes(self.items)
        
        # Create list items and set widgets
        for location in self.items:
            item = QListWidgetItem()
            self.listbox.addItem(item)
            
            # Set the checkbox as the item widget
            self.listbox.setItemWidget(item, self.checkboxes[location])
    
    # Alias for backward compatibility
    locations_changed = BasePanel.selection_changed
    get_selected_locations = BasePanel.get_selected_items 