from PySide6.QtWidgets import *
from PySide6.QtCore import QTimer
from ui.styles import STYLE
from core import storage, system_info
from ui.matrix import MatrixRain


class MainWindow(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Pandora Dev Wiki")
        self.resize(1200, 700)

        # MATRIX BACKGROUND
        self.matrix = MatrixRain()
        self.matrix.setParent(self)
        self.matrix.lower()

        # MAIN CONTAINER
        self.container = QWidget(self)
        self.container.setStyleSheet(STYLE)

        layout = QHBoxLayout(self.container)

        self.data = storage.load()

        # LEFT SIDEBAR
        self.left = QVBoxLayout()
        self.categoryList = QListWidget()
        self.categoryList.itemClicked.connect(
            lambda item: self.load_entries(item.text())
        )
        self.left.addWidget(self.categoryList)

        self.newCatBtn = QPushButton("New Category")
        self.newCatBtn.clicked.connect(self.add_category)
        self.left.addWidget(self.newCatBtn)

        # CENTER PANEL
        self.center = QVBoxLayout()

        self.output = QTextEdit()
        self.output.setReadOnly(True)

        self.nameInput = QLineEdit()
        self.nameInput.setPlaceholderText("Name")

        self.depInput = QLineEdit()
        self.depInput.setPlaceholderText("Dependency")

        self.codeInput = QTextEdit()
        self.codeInput.setPlaceholderText("Code...")

        self.saveBtn = QPushButton("Save Entry")
        self.saveBtn.clicked.connect(self.save_entry)

        self.center.addWidget(self.output)
        self.center.addWidget(self.nameInput)
        self.center.addWidget(self.depInput)
        self.center.addWidget(self.codeInput)
        self.center.addWidget(self.saveBtn)

        # ENTRY LIST
        self.entryList = QListWidget()
        self.entryList.itemClicked.connect(self.load_entry)

        # RIGHT SIDEBAR
        self.right = QVBoxLayout()
        self.infoLabel = QLabel()
        self.right.addWidget(self.infoLabel)

        # ADD TO LAYOUT
        layout.addLayout(self.left, 1)
        layout.addLayout(self.center, 3)
        layout.addWidget(self.entryList, 2)
        layout.addLayout(self.right, 1)

        mainLayout = QVBoxLayout(self)
        mainLayout.addWidget(self.container)

        self.refresh_categories()
        self.start_system_updates()

    # FIX RESIZE
    def resizeEvent(self, event):
        self.matrix.resize(self.size())
        self.container.resize(self.size())

    # =========================
    # CATEGORY FUNCTIONS
    # =========================

    def add_category(self):
        text, ok = QInputDialog.getText(self, "New Category", "Category name:")
        if ok and text:
            self.data[text] = []
            storage.save(self.data)
            self.refresh_categories()

    def refresh_categories(self):
        self.categoryList.clear()
        for cat in self.data:
            self.categoryList.addItem(cat)

    # =========================
    # ENTRY FUNCTIONS
    # =========================

    def save_entry(self):
        item = self.categoryList.currentItem()
        if not item:
            return

        category = item.text()

        entry = {
            "name": self.nameInput.text(),
            "dependency": self.depInput.text(),
            "code": self.codeInput.toPlainText()
        }

        storage.add_entry(category, entry)
        self.data = storage.load()
        self.load_entries(category)

    def load_entries(self, category):
        self.entryList.clear()
        for e in self.data.get(category, []):
            self.entryList.addItem(e["name"])

    def load_entry(self, item):
        category = self.categoryList.currentItem().text()
        index = self.entryList.currentRow()
        entry = self.data[category][index]

        self.output.setText(
            f"Category: {category}\n"
            f"Name: {entry['name']}\n"
            f"Dependency: {entry['dependency']}\n\n"
            f"{entry['code']}"
        )

    # =========================
    # SYSTEM INFO
    # =========================

    def start_system_updates(self):
        self.timer = QTimer()
        self.timer.timeout.connect(self.update_system)
        self.timer.start(2000)

    def update_system(self):
        text = f"""
Time: {system_info.get_time()}
Local IP: {system_info.get_local_ip()}
Public IP: {system_info.get_public_ip()}
RAM: {system_info.get_ram()}%
Disk: {system_info.get_disk()}%
"""
        self.infoLabel.setText(text)