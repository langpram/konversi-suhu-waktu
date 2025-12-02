import sys
from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                             QHBoxLayout, QLabel, QPushButton, QLineEdit, 
                             QComboBox, QFrame)
from PyQt6.QtCore import Qt, QPropertyAnimation, QEasingCurve, pyqtProperty
from PyQt6.QtGui import QFont, QIcon
from modul_suhu import konversi_suhu
from modul_waktu import konversi_waktu

class ConverterApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.current_menu = "SUHU"
        self.init_ui()
        
    def init_ui(self):
        self.setWindowTitle("Elegant Converter")
        self.setFixedSize(1100, 680)
        
        # Main widget
        main_widget = QWidget()
        self.setCentralWidget(main_widget)
        
        # Main layout
        main_layout = QHBoxLayout(main_widget)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)
        
        # Sidebar
        self.create_sidebar(main_layout)
        
        # Main content
        self.create_main_content(main_layout)
        
        # Apply stylesheet
        self.apply_styles()
        
    def create_sidebar(self, parent_layout):
        # Sidebar frame
        sidebar = QFrame()
        sidebar.setObjectName("sidebar")
        sidebar.setFixedWidth(260)
        
        sidebar_layout = QVBoxLayout(sidebar)
        sidebar_layout.setContentsMargins(20, 35, 20, 30)
        sidebar_layout.setSpacing(10)
        
        # Logo
        logo = QLabel("⚡ CONVERTER")
        logo.setObjectName("logo")
        logo.setAlignment(Qt.AlignmentFlag.AlignCenter)
        sidebar_layout.addWidget(logo)
        
        # Subtitle
        subtitle = QLabel("Semua kebutuhan konversi Anda")
        subtitle.setObjectName("subtitle")
        subtitle.setAlignment(Qt.AlignmentFlag.AlignCenter)
        sidebar_layout.addWidget(subtitle)
        
        sidebar_layout.addSpacing(30)
        
        # Menu label
        menu_label = QLabel("MENU")
        menu_label.setObjectName("menuLabel")
        sidebar_layout.addWidget(menu_label)
        
        sidebar_layout.addSpacing(10)
        
        # Menu buttons
        self.btn_suhu = QPushButton("🌡️  SUHU")
        self.btn_suhu.setObjectName("menuButtonActive")
        self.btn_suhu.setCursor(Qt.CursorShape.PointingHandCursor)
        self.btn_suhu.clicked.connect(lambda: self.switch_menu("SUHU"))
        sidebar_layout.addWidget(self.btn_suhu)
        
        self.btn_waktu = QPushButton("⏱️  WAKTU")
        self.btn_waktu.setObjectName("menuButton")
        self.btn_waktu.setCursor(Qt.CursorShape.PointingHandCursor)
        self.btn_waktu.clicked.connect(lambda: self.switch_menu("WAKTU"))
        sidebar_layout.addWidget(self.btn_waktu)
        
        # Spacer
        sidebar_layout.addStretch()
        
        # Footer
        footer = QLabel("Version 2.0\nModern Design")
        footer.setObjectName("footer")
        footer.setAlignment(Qt.AlignmentFlag.AlignCenter)
        sidebar_layout.addWidget(footer)
        
        parent_layout.addWidget(sidebar)
        
    def create_main_content(self, parent_layout):
        # Main content frame
        content_frame = QFrame()
        content_frame.setObjectName("mainContent")
        
        content_layout = QVBoxLayout(content_frame)
        content_layout.setContentsMargins(50, 50, 50, 50)
        
        # Card
        self.card = QFrame()
        self.card.setObjectName("card")
        
        self.card_layout = QVBoxLayout(self.card)
        self.card_layout.setContentsMargins(0, 0, 0, 0)
        self.card_layout.setSpacing(0)
        
        content_layout.addWidget(self.card)
        
        parent_layout.addWidget(content_frame)
        
        # Load converter interface
        self.load_converter_interface()
        
    def load_converter_interface(self):
        # Clear card
        while self.card_layout.count():
            child = self.card_layout.takeAt(0)
            if child.widget():
                child.widget().deleteLater()
        
        # Header
        header_frame = QFrame()
        header_frame.setObjectName("header")
        header_layout = QVBoxLayout(header_frame)
        header_layout.setContentsMargins(40, 25, 40, 25)
        
        icon = "🌡️" if self.current_menu == "SUHU" else "⏱️"
        header_title = QLabel(f"{icon} Konversi {self.current_menu}")
        header_title.setObjectName("headerTitle")
        header_title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        header_layout.addWidget(header_title)
        
        self.card_layout.addWidget(header_frame)
        
        # Content frame
        content = QFrame()
        content.setObjectName("cardContent")
        content_layout = QVBoxLayout(content)
        content_layout.setContentsMargins(45, 35, 45, 35)
        content_layout.setSpacing(15)
        
        # Input section
        input_label = QLabel("Masukkan Nilai")
        input_label.setObjectName("fieldLabel")
        content_layout.addWidget(input_label)
        
        self.entry = QLineEdit()
        self.entry.setObjectName("inputField")
        self.entry.setPlaceholderText("Contoh: 100")
        self.entry.setFixedHeight(50)
        content_layout.addWidget(self.entry)
        
        content_layout.addSpacing(10)
        
        # Satuan setup
        if self.current_menu == "SUHU":
            satuan = ["Celsius", "Fahrenheit", "Kelvin"]
            self.convert_func = konversi_suhu
        else:
            satuan = ["Detik", "Menit", "Jam", "Hari"]
            self.convert_func = konversi_waktu
        
        # Dari Satuan
        asal_label = QLabel("Dari Satuan")
        asal_label.setObjectName("fieldLabel")
        content_layout.addWidget(asal_label)
        
        self.combo_asal = QComboBox()
        self.combo_asal.setObjectName("dropdown")
        self.combo_asal.addItems(satuan)
        self.combo_asal.setFixedHeight(50)
        self.combo_asal.setCursor(Qt.CursorShape.PointingHandCursor)
        content_layout.addWidget(self.combo_asal)
        
        content_layout.addSpacing(10)
        
        # Ke Satuan
        tujuan_label = QLabel("Ke Satuan")
        tujuan_label.setObjectName("fieldLabel")
        content_layout.addWidget(tujuan_label)
        
        self.combo_tujuan = QComboBox()
        self.combo_tujuan.setObjectName("dropdown")
        self.combo_tujuan.addItems(satuan)
        self.combo_tujuan.setCurrentIndex(1 if len(satuan) > 1 else 0)
        self.combo_tujuan.setFixedHeight(50)
        self.combo_tujuan.setCursor(Qt.CursorShape.PointingHandCursor)
        content_layout.addWidget(self.combo_tujuan)
        
        content_layout.addSpacing(15)
        
        # Convert button
        btn_convert = QPushButton("🚀 KONVERSI SEKARANG")
        btn_convert.setObjectName("convertButton")
        btn_convert.setFixedHeight(55)
        btn_convert.setCursor(Qt.CursorShape.PointingHandCursor)
        btn_convert.clicked.connect(self.run_conversion)
        content_layout.addWidget(btn_convert)
        
        content_layout.addSpacing(10)
        
        # Result frame
        self.result_frame = QFrame()
        self.result_frame.setObjectName("resultFrame")
        self.result_frame.setFixedHeight(90)
        
        result_layout = QVBoxLayout(self.result_frame)
        result_layout.setContentsMargins(20, 0, 20, 0)
        
        self.result_label = QLabel("Hasil akan muncul di sini")
        self.result_label.setObjectName("resultLabel")
        self.result_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        result_layout.addWidget(self.result_label)
        
        content_layout.addWidget(self.result_frame)
        
        self.card_layout.addWidget(content)
        
    def run_conversion(self):
        try:
            nilai = float(self.entry.text())
            satuan_asal = self.combo_asal.currentText()
            satuan_tujuan = self.combo_tujuan.currentText()
            
            hasil = self.convert_func(nilai, satuan_asal, satuan_tujuan)
            
            # Success
            self.result_frame.setObjectName("resultFrameSuccess")
            self.result_frame.setStyleSheet(self.result_frame.styleSheet())
            self.result_label.setObjectName("resultLabelSuccess")
            self.result_label.setStyleSheet(self.result_label.styleSheet())
            self.result_label.setText(f"✅ Hasil: {hasil:.2f} {satuan_tujuan}")
            
        except ValueError:
            # Error
            self.result_frame.setObjectName("resultFrameError")
            self.result_frame.setStyleSheet(self.result_frame.styleSheet())
            self.result_label.setObjectName("resultLabelError")
            self.result_label.setStyleSheet(self.result_label.styleSheet())
            self.result_label.setText("❌ Masukkan angka yang valid!")
            
        except Exception as e:
            # Error
            self.result_frame.setObjectName("resultFrameError")
            self.result_frame.setStyleSheet(self.result_frame.styleSheet())
            self.result_label.setObjectName("resultLabelError")
            self.result_label.setStyleSheet(self.result_label.styleSheet())
            self.result_label.setText("❌ Terjadi kesalahan konversi")
    
    def switch_menu(self, menu):
        self.current_menu = menu
        
        # Update button styles
        if menu == "SUHU":
            self.btn_suhu.setObjectName("menuButtonActive")
            self.btn_waktu.setObjectName("menuButton")
        else:
            self.btn_suhu.setObjectName("menuButton")
            self.btn_waktu.setObjectName("menuButtonActive")
        
        self.btn_suhu.setStyleSheet(self.btn_suhu.styleSheet())
        self.btn_waktu.setStyleSheet(self.btn_waktu.styleSheet())
        
        # Reload interface
        self.load_converter_interface()
    
    def apply_styles(self):
        self.setStyleSheet("""
            /* Main Window */
            QMainWindow {
                background-color: #F5F7FA;
            }
            
            /* Sidebar */
            #sidebar {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 #1976D2, stop:1 #1565C0);
                border: none;
            }
            
            #logo {
                color: white;
                font-size: 24px;
                font-weight: bold;
                padding: 5px;
            }
            
            #subtitle {
                color: #BBDEFB;
                font-size: 12px;
                padding-bottom: 10px;
            }
            
            #menuLabel {
                color: #E3F2FD;
                font-size: 11px;
                font-weight: bold;
                padding-left: 5px;
            }
            
            #menuButtonActive {
                background-color: white;
                color: #1976D2;
                border: none;
                border-radius: 12px;
                padding: 15px 20px;
                text-align: left;
                font-size: 14px;
                font-weight: bold;
            }
            
            #menuButtonActive:hover {
                background-color: #E3F2FD;
            }
            
            #menuButton {
                background-color: #2196F3;
                color: white;
                border: none;
                border-radius: 12px;
                padding: 15px 20px;
                text-align: left;
                font-size: 14px;
                font-weight: bold;
            }
            
            #menuButton:hover {
                background-color: #1E88E5;
            }
            
            #footer {
                color: #90CAF9;
                font-size: 10px;
            }
            
            /* Main Content */
            #mainContent {
                background-color: #F5F7FA;
            }
            
            #card {
                background-color: white;
                border-radius: 20px;
                border: 1px solid #E0E0E0;
            }
            
            #header {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 #1976D2, stop:1 #2196F3);
                border-top-left-radius: 20px;
                border-top-right-radius: 20px;
            }
            
            #headerTitle {
                color: white;
                font-size: 30px;
                font-weight: bold;
            }
            
            #cardContent {
                background-color: white;
                border-bottom-left-radius: 20px;
                border-bottom-right-radius: 20px;
            }
            
            #fieldLabel {
                color: #424242;
                font-size: 14px;
                font-weight: bold;
                margin-top: 5px;
            }
            
            /* Input Field */
            #inputField {
                background-color: white;
                border: 2px solid #2196F3;
                border-radius: 12px;
                padding: 12px 15px;
                font-size: 15px;
                color: #424242;
            }
            
            #inputField:focus {
                border: 2px solid #1976D2;
                outline: none;
            }
            
            /* Dropdown - SMOOTH & MODERN */
            #dropdown {
                background-color: #1976D2;
                color: white;
                border: none;
                border-radius: 12px;
                padding: 12px 15px;
                font-size: 15px;
                font-weight: 500;
            }
            
            #dropdown:hover {
                background-color: #1565C0;
            }
            
            #dropdown::drop-down {
                border: none;
                width: 35px;
                border-top-right-radius: 12px;
                border-bottom-right-radius: 12px;
                background-color: #1565C0;
            }
            
            #dropdown::down-arrow {
                image: none;
                border: 2px solid white;
                border-top: none;
                border-right: none;
                width: 8px;
                height: 8px;
                transform: rotate(-45deg);
                margin-right: 8px;
            }
            
            #dropdown QAbstractItemView {
                background-color: white;
                border: 2px solid #2196F3;
                border-radius: 10px;
                padding: 8px;
                selection-background-color: #E3F2FD;
                selection-color: #1976D2;
                outline: none;
                font-size: 14px;
                color: #424242;
            }
            
            #dropdown QAbstractItemView::item {
                padding: 12px 15px;
                border-radius: 8px;
                margin: 2px 0px;
                color: #424242;
            }
            
            #dropdown QAbstractItemView::item:hover {
                background-color: #E3F2FD;
                color: #1976D2;
            }
            
            #dropdown QAbstractItemView::item:selected {
                background-color: #2196F3;
                color: white;
            }
            
            /* Convert Button */
            #convertButton {
                background-color: #FF5722;
                color: white;
                border: none;
                border-radius: 12px;
                font-size: 16px;
                font-weight: bold;
                padding: 15px;
            }
            
            #convertButton:hover {
                background-color: #F4511E;
            }
            
            #convertButton:pressed {
                background-color: #E64A19;
            }
            
            /* Result Frame */
            #resultFrame {
                background-color: #E3F2FD;
                border-radius: 15px;
            }
            
            #resultLabel {
                color: #1976D2;
                font-size: 16px;
                font-weight: 500;
            }
            
            #resultFrameSuccess {
                background-color: #C8E6C9;
                border-radius: 15px;
            }
            
            #resultLabelSuccess {
                color: #1B5E20;
                font-size: 18px;
                font-weight: bold;
            }
            
            #resultFrameError {
                background-color: #FFCDD2;
                border-radius: 15px;
            }
            
            #resultLabelError {
                color: #B71C1C;
                font-size: 16px;
                font-weight: bold;
            }
        """)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    
    # Set font
    font = QFont("Segoe UI", 10)
    app.setFont(font)
    
    window = ConverterApp()
    window.show()
    sys.exit(app.exec())