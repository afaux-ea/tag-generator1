"""
Base Widgets Module

Contains base classes and common functionality for GUI widgets.
"""

from PyQt5.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QLabel, QListWidget, QListWidgetItem, QCheckBox, QFrame
from PyQt5.QtCore import pyqtSignal, Qt, QTimer, QPropertyAnimation, QEasingCurve, QRect
from PyQt5.QtGui import QColor, QPainter, QFont

from .styles import LIST_WIDGET_STYLE, CHECKBOX_STYLE


class LoadingOverlay(QFrame):
    """Overlay widget that shows a loading animation."""
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setFixedSize(100, 100)
        self.setStyleSheet("""
            QFrame {
                background-color: rgba(255, 255, 255, 0.9);
                border: 2px solid #007acc;
                border-radius: 10px;
            }
        """)
        
        # Loading text
        self.loading_label = QLabel("Loading...", self)
        self.loading_label.setAlignment(Qt.AlignCenter)
        self.loading_label.setStyleSheet("""
            QLabel {
                color: #007acc;
                font-weight: bold;
                font-size: 12px;
                background: transparent;
            }
        """)
        self.loading_label.setGeometry(0, 70, 100, 20)
        
        # Animation timer for spinning effect
        self.angle = 0
        self.timer = QTimer(self)
        self.timer.timeout.connect(self._update_animation)
        self.timer.start(50)  # Update every 50ms
        
        self.hide()
    
    def _update_animation(self):
        """Update the spinning animation."""
        self.angle = (self.angle + 15) % 360
        self.update()
    
    def paintEvent(self, event):
        """Paint the spinning circle animation."""
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)
        
        # Draw spinning circle
        painter.setPen(QColor("#007acc"))
        painter.setBrush(QColor("#007acc"))
        
        center_x, center_y = 50, 35
        radius = 15
        
        # Draw dots in a circle
        for i in range(8):
            angle = (self.angle + i * 45) * 3.14159 / 180
            x = center_x + radius * 0.7 * (angle - 3.14159/2)
            y = center_y + radius * 0.7 * (angle - 3.14159/2)
            
            # Fade effect based on position
            alpha = 255 - (i * 30)
            alpha = max(50, alpha)
            
            painter.setPen(QColor(0, 122, 204, alpha))
            painter.setBrush(QColor(0, 122, 204, alpha))
            painter.drawEllipse(int(x-2), int(y-2), 4, 4)


class BasePanel(QWidget):
    """
    Base class for selection panels with checkboxes.
    
    Provides common functionality for LocationPanel, AnalytePanel, and DatePanel.
    """
    
    selection_changed = pyqtSignal(list)  # Emits list of selected items
    
    def __init__(self, title, has_select_all=False):
        super().__init__()
        self.title = title
        self.has_select_all = has_select_all
        self.items = []
        self.checkboxes = {}
        self._setup_ui()
        self._connect_signals()
    
    def _setup_ui(self):
        """Set up the base panel UI."""
        layout = QVBoxLayout()
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(10)
        
        # Panel title and optional select all checkbox
        title_layout = QHBoxLayout()
        title_layout.setContentsMargins(0, 0, 0, 0)
        title_layout.setSpacing(10)
        
        # Panel title
        title_label = QLabel(self.title)
        title_label.setStyleSheet("font-weight: bold; font-size: 14px; color: #333;")
        title_layout.addWidget(title_label)
        
        # Select all checkbox (if enabled)
        if self.has_select_all:
            self.select_all_checkbox = self._create_select_all_checkbox()
            title_layout.addWidget(self.select_all_checkbox)
            title_layout.addStretch()  # Push checkbox to the right
        
        layout.addLayout(title_layout)
        
        # Listbox for items
        self.listbox = QListWidget()
        self.listbox.setMinimumHeight(200)
        self.listbox.setStyleSheet(LIST_WIDGET_STYLE)
        self.listbox.setAlternatingRowColors(True)
        layout.addWidget(self.listbox)
        
        # Loading overlay
        self.loading_overlay = LoadingOverlay(self.listbox)
        
        self.setLayout(layout)
    
    def _create_select_all_checkbox(self):
        """Create the select all checkbox."""
        from .styles import CHECKBOX_BOLD_STYLE
        
        checkbox = QCheckBox("Select All")
        checkbox.setEnabled(False)  # Disabled until items are loaded
        checkbox.setStyleSheet(CHECKBOX_BOLD_STYLE)
        return checkbox
    
    def _connect_signals(self):
        """Connect widget signals."""
        if self.has_select_all:
            self.select_all_checkbox.stateChanged.connect(self._on_select_all_changed)
    
    def _on_select_all_changed(self, state):
        """Handle select all checkbox state change with loading animation."""
        if state == Qt.Checked:
            # Show loading animation
            self._show_loading_animation()
            
            # Use a timer to delay the actual operation slightly to show the animation
            QTimer.singleShot(100, self._perform_select_all)
        elif state == Qt.Unchecked:
            # Show loading animation
            self._show_loading_animation()
            
            # Use a timer to delay the actual operation slightly to show the animation
            QTimer.singleShot(100, self._perform_deselect_all)
    
    def _show_loading_animation(self):
        """Show the loading animation overlay."""
        # Position the overlay in the center of the listbox
        listbox_rect = self.listbox.rect()
        overlay_x = (listbox_rect.width() - self.loading_overlay.width()) // 2
        overlay_y = (listbox_rect.height() - self.loading_overlay.height()) // 2
        self.loading_overlay.move(overlay_x, overlay_y)
        self.loading_overlay.show()
        self.loading_overlay.raise_()
    
    def _hide_loading_animation(self):
        """Hide the loading animation overlay."""
        self.loading_overlay.hide()
    
    def _perform_select_all(self):
        """Perform the actual select all operation."""
        try:
            # Check all checkboxes
            for checkbox in self.checkboxes.values():
                checkbox.setChecked(True)
        finally:
            # Hide loading animation and emit signal
            self._hide_loading_animation()
            self._emit_selection_changed()
    
    def _perform_deselect_all(self):
        """Perform the actual deselect all operation."""
        try:
            # Uncheck all checkboxes
            for checkbox in self.checkboxes.values():
                checkbox.setChecked(False)
        finally:
            # Hide loading animation and emit signal
            self._hide_loading_animation()
            self._emit_selection_changed()
    
    def update_items(self, items):
        """Update the list of available items with optimized batch processing."""
        self.items = items
        
        # Suspend visual updates during batch operations
        self.listbox.setUpdatesEnabled(False)
        self.listbox.setSortingEnabled(False)
        
        try:
            self._clear_listbox()
            self._create_items()
            
            if self.has_select_all:
                self.select_all_checkbox.setEnabled(len(items) > 0)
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
        """Create list items for each item with checkboxes. Override in subclasses."""
        raise NotImplementedError("Subclasses must implement _create_items")
    
    def _create_checkbox(self, item_name):
        """Create a checkbox for an item with optimized styling."""
        checkbox = QCheckBox(item_name)
        checkbox.setStyleSheet(CHECKBOX_STYLE)
        checkbox.stateChanged.connect(self._on_item_changed)
        return checkbox
    
    def _batch_create_checkboxes(self, items):
        """Create multiple checkboxes in batch for better performance."""
        checkboxes = {}
        for item_name in items:
            checkbox = self._create_checkbox(item_name)
            checkboxes[item_name] = checkbox
        return checkboxes
    
    def _on_item_changed(self):
        """Handle individual item checkbox changes."""
        if self.has_select_all:
            self._update_select_all_state()
        
        self._emit_selection_changed()
    
    def _update_select_all_state(self):
        """Update select all checkbox state based on individual selections."""
        checked_count = sum(1 for checkbox in self.checkboxes.values() 
                           if checkbox.isChecked())
        total_count = len(self.checkboxes)
        
        if checked_count == 0:
            self.select_all_checkbox.setChecked(False)
        elif checked_count == total_count:
            self.select_all_checkbox.setChecked(True)
        else:
            # Partially checked state
            self.select_all_checkbox.setTristate(True)
            self.select_all_checkbox.setCheckState(Qt.PartiallyChecked)
    
    def _emit_selection_changed(self):
        """Emit the selection_changed signal with currently selected items."""
        selected_items = [item_name for item_name, checkbox in self.checkboxes.items()
                         if checkbox.isChecked()]
        self.selection_changed.emit(selected_items)
    
    def get_selected_items(self):
        """Get the currently selected items."""
        return [item_name for item_name, checkbox in self.checkboxes.items()
                if checkbox.isChecked()]


def create_category_header(category_name):
    """Create a category header item for list widgets."""
    category_item = QListWidgetItem(f"--- {category_name} ---")
    category_item.setFlags(Qt.NoItemFlags)  # Make it non-selectable
    category_item.setBackground(Qt.lightGray)
    category_item.setForeground(Qt.darkGray)
    return category_item


def create_analyte_category_header(category_name):
    """Create an analyte category header item for list widgets with test tube icon."""
    category_item = QListWidgetItem(f"🧪 {category_name}")
    category_item.setFlags(Qt.NoItemFlags)  # Make it non-selectable
    category_item.setBackground(QColor("#e3f2fd"))  # Light blue background
    category_item.setForeground(QColor("#1976d2"))  # Dark blue text
    return category_item


def create_location_header(location_id):
    """Create a location header item for list widgets."""
    location_item = QListWidgetItem(f"📍 {location_id}")
    location_item.setFlags(Qt.NoItemFlags)  # Make it non-selectable
    location_item.setBackground(QColor("#e3f2fd"))  # Light blue background
    location_item.setForeground(QColor("#1976d2"))  # Dark blue text
    return location_item 