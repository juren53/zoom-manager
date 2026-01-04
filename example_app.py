"""Example PyQt6 Application with Zoom Manager

Demonstrates how to integrate ZoomManager into a PyQt6 application.
"""

import sys
from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QLabel, QPushButton, QTextEdit, QTableWidget, QTableWidgetItem,
    QStatusBar
)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QAction
from zoom_manager import ZoomManager


class ExampleMainWindow(QMainWindow):
    """Example main window demonstrating zoom functionality."""

    def __init__(self):
        super().__init__()

        # Get zoom manager instance
        self.zoom_manager = ZoomManager.instance()
        self.zoom_manager.zoom_changed.connect(self._on_zoom_changed)

        self._init_ui()

    def _init_ui(self):
        """Initialize the user interface."""
        self.setWindowTitle("Zoom Manager Example")
        self.resize(800, 600)

        # Create menu bar
        self._create_menu_bar()

        # Create central widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        layout = QVBoxLayout(central_widget)

        # Title
        title = QLabel("<h1>Zoom Manager Example</h1>")
        layout.addWidget(title)

        # Instructions
        instructions = QLabel(
            "<b>Try these zoom controls:</b><br>"
            "• View menu → Zoom In/Out/Reset<br>"
            "• Keyboard: Ctrl++ (zoom in), Ctrl+- (zoom out), Ctrl+0 (reset)<br>"
            "• Mouse: Hold Ctrl and scroll wheel<br><br>"
            "Notice how all text, buttons, and layouts scale automatically!"
        )
        layout.addWidget(instructions)

        # Button examples
        button_layout = QHBoxLayout()
        button_layout.addWidget(QPushButton("Small Button"))
        button_layout.addWidget(QPushButton("Medium Button with More Text"))
        button_layout.addWidget(QPushButton("Large Button with Even More Text Here"))
        layout.addLayout(button_layout)

        # Text edit example
        text_edit = QTextEdit()
        text_edit.setPlainText(
            "This is a text editor. Try zooming in and out - "
            "the text will scale automatically!\n\n"
            "Lorem ipsum dolor sit amet, consectetur adipiscing elit. "
            "Sed do eiusmod tempor incididunt ut labore et dolore magna aliqua."
        )
        layout.addWidget(text_edit)

        # Table example
        table = QTableWidget(5, 3)
        table.setHorizontalHeaderLabels(["Column 1", "Column 2", "Column 3"])
        for row in range(5):
            for col in range(3):
                table.setItem(row, col, QTableWidgetItem(f"Cell {row},{col}"))
        layout.addWidget(table)

        # Status bar
        self.status_bar = QStatusBar()
        self.setStatusBar(self.status_bar)
        self._update_status_bar()

    def _create_menu_bar(self):
        """Create the menu bar with View menu."""
        menubar = self.menuBar()

        # View menu
        view_menu = menubar.addMenu("&View")

        # Zoom In
        zoom_in_action = QAction("Zoom &In", self)
        zoom_in_action.setShortcut("Ctrl++")
        zoom_in_action.setStatusTip("Increase zoom level")
        zoom_in_action.triggered.connect(self._zoom_in)
        view_menu.addAction(zoom_in_action)

        # Zoom In alternate (Ctrl+=)
        zoom_in_alt_action = QAction(self)
        zoom_in_alt_action.setShortcut("Ctrl+=")
        zoom_in_alt_action.triggered.connect(self._zoom_in)
        self.addAction(zoom_in_alt_action)

        # Zoom Out
        zoom_out_action = QAction("Zoom &Out", self)
        zoom_out_action.setShortcut("Ctrl+-")
        zoom_out_action.setStatusTip("Decrease zoom level")
        zoom_out_action.triggered.connect(self._zoom_out)
        view_menu.addAction(zoom_out_action)

        # Reset Zoom
        view_menu.addSeparator()
        zoom_reset_action = QAction("&Reset Zoom", self)
        zoom_reset_action.setShortcut("Ctrl+0")
        zoom_reset_action.setStatusTip("Reset zoom to 100%")
        zoom_reset_action.triggered.connect(self._reset_zoom)
        view_menu.addAction(zoom_reset_action)

        # Help menu
        help_menu = menubar.addMenu("&Help")

        # About
        about_action = QAction("&About", self)
        about_action.triggered.connect(self._show_about)
        help_menu.addAction(about_action)

    def _zoom_in(self):
        """Handle zoom in action."""
        app = QApplication.instance()
        self.zoom_manager.zoom_in(app)

    def _zoom_out(self):
        """Handle zoom out action."""
        app = QApplication.instance()
        self.zoom_manager.zoom_out(app)

    def _reset_zoom(self):
        """Handle reset zoom action."""
        app = QApplication.instance()
        self.zoom_manager.reset_zoom(app)

    def _on_zoom_changed(self, factor: float):
        """Handle zoom level changes.

        Args:
            factor: New zoom factor
        """
        self._update_status_bar()

    def _update_status_bar(self):
        """Update status bar with current zoom level."""
        zoom_percent = self.zoom_manager.get_zoom_percentage()
        self.status_bar.showMessage(f"Zoom: {zoom_percent}%")

    def wheelEvent(self, event):
        """Handle mouse wheel events for zoom control.

        Args:
            event: QWheelEvent
        """
        if event.modifiers() & Qt.KeyboardModifier.ControlModifier:
            app = QApplication.instance()
            delta = event.angleDelta().y()

            if delta > 0:
                self.zoom_manager.zoom_in(app)
            elif delta < 0:
                self.zoom_manager.zoom_out(app)

            event.accept()
        else:
            super().wheelEvent(event)

    def _show_about(self):
        """Show about dialog."""
        from PyQt6.QtWidgets import QMessageBox
        QMessageBox.about(
            self,
            "About Zoom Manager Example",
            "<h3>Zoom Manager Example</h3>"
            "<p>Demonstrates the PyQt6 Zoom Manager module.</p>"
            "<p><b>Features:</b></p>"
            "<ul>"
            "<li>Font scaling from 75% to 200%</li>"
            "<li>Persistent zoom preferences</li>"
            "<li>Automatic layout adjustments</li>"
            "<li>Keyboard shortcuts and mouse wheel support</li>"
            "</ul>"
            "<p>Created with <a href='https://claude.com/claude-code'>Claude Code</a></p>"
        )

    def closeEvent(self, event):
        """Handle window close event."""
        # Save zoom preference
        app = QApplication.instance()
        self.zoom_manager.save_zoom_preference(app)
        event.accept()


def main():
    """Main entry point."""
    app = QApplication(sys.argv)

    # IMPORTANT: Set organization and application names for QSettings
    app.setOrganizationName("ZoomManagerExample")
    app.setApplicationName("ExampleApp")

    # Initialize zoom manager
    zoom_mgr = ZoomManager.instance()
    zoom_mgr.initialize_base_font(app)
    zoom_mgr.apply_saved_zoom(app)

    # Create and show window
    window = ExampleMainWindow()
    window.show()

    sys.exit(app.exec())


if __name__ == '__main__':
    main()
