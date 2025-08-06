"""
Analyte Panel Widget

Panel for displaying and selecting analytes by category.
"""

from PyQt5.QtWidgets import QListWidgetItem, QCheckBox
from PyQt5.QtCore import QSize, Qt, pyqtSignal

from ..base import BasePanel, create_analyte_category_header


class AnalytePanel(BasePanel):
    """
    Panel for displaying and selecting analytes by category.
    
    Shows a listbox with analytes organized by their categories.
    """
    
    # Signal for backward compatibility
    analytes_changed = pyqtSignal(list)
    
    def __init__(self):
        super().__init__(title="Analytes", has_select_all=False)
        self.categories = []
        
        # Connect the base signal to the alias signal
        self.selection_changed.connect(self.analytes_changed.emit)
    
    def update_categories(self, categories):
        """Update the list of analyte categories."""
        self.categories = categories
        
        # Suspend visual updates during batch operations
        self.listbox.setUpdatesEnabled(False)
        self.listbox.setSortingEnabled(False)
        
        try:
            self._clear_listbox()
            self._create_items()
        finally:
            # Re-enable visual updates
            self.listbox.setUpdatesEnabled(True)
            self.listbox.setSortingEnabled(True)
            
            # Force a single layout update
            self.listbox.updateGeometry()
            self.listbox.viewport().update()
    
    def _clear_listbox(self):
        """Clear all items from the listbox."""
        self.listbox.clear()
        self.checkboxes.clear()
    
    def _create_items(self):
        """Create list items for each analyte with checkboxes using batch processing."""
        # Create list items with category headers and checkboxes
        for category in self.categories:
            # Add category header with test tube icon
            category_item = create_analyte_category_header(category.name)
            self.listbox.addItem(category_item)
            
            # Add analytes for this category
            for analyte in category.analytes:
                # Create checkbox widget
                checkbox = QCheckBox(analyte.name)
                checkbox.setStyleSheet("QCheckBox { padding: 5px; }")
                checkbox.stateChanged.connect(self._on_item_changed)
                self.checkboxes[analyte.name] = checkbox
                
                # Create list item and set widget
                item = QListWidgetItem()
                item.setSizeHint(QSize(200, 30))
                self.listbox.addItem(item)
                self.listbox.setItemWidget(item, checkbox)
    
    def _on_item_changed(self):
        """Handle item changes from checkboxes."""
        # Call the parent's _on_item_changed method which will emit the signal
        super()._on_item_changed()
        
        # Additional debug output
        selected_items = [analyte_name for analyte_name, checkbox in self.checkboxes.items()
                         if checkbox.isChecked()]
        print(f"DEBUG: AnalytePanel _on_item_changed called with {len(selected_items)} items: {selected_items}")
        print(f"DEBUG: All checkboxes state:")
        for analyte_name, checkbox in self.checkboxes.items():
            print(f"  {analyte_name}: {checkbox.isChecked()}")
    
    def get_selected_analytes(self):
        """Get the currently selected analytes."""
        return [analyte_name for analyte_name, checkbox in self.checkboxes.items()
                if checkbox.isChecked()] 