# gui/theme.py

STYLE = """
QMainWindow {
    background-color: #0b0f16;
}

QWidget {
    background-color: #0b0f16;
    color: #d7f7ff;
    font-family: Consolas;
    font-size: 12pt;
}

QFrame#MainFrame {
    background-color: #101722;
    border: 2px solid #00d9ff;
    border-radius: 18px;
}

QFrame#ConsoleFrame {
    background-color: #06090f;
    border: 1px solid #00d9ff;
    border-radius: 12px;
}

QFrame#InputFrame {
    background-color: #101722;
    border: 1px solid #00d9ff;
    border-radius: 12px;
}

QLabel#Title {
    color: #00e5ff;
    font-size: 28px;
    font-weight: bold;
    padding: 6px;
}

QLabel#Subtitle {
    color: #7fdfff;
    font-size: 11pt;
}

QLabel#Status {
    color: #00ff88;
    font-size: 11pt;
    font-weight: bold;
}

QLabel#CpuLabel,
QLabel#RamLabel,
QLabel#TimeLabel {
    color: #80ffff;
    font-size: 10pt;
}

QTextEdit {
    background-color: #05080d;
    border: 1px solid #00d9ff;
    border-radius: 10px;
    padding: 10px;
    color: #8ffcff;
    selection-background-color: #00d9ff;
}

QTextEdit:focus {
    border: 2px solid #00ffff;
}

QLineEdit {
    background-color: #06090f;
    border: 1px solid #00d9ff;
    border-radius: 10px;
    padding: 8px;
    color: white;
}

QLineEdit:focus {
    border: 2px solid #00ffff;
}

QPushButton {
    background-color: #00394d;
    color: white;
    border: 1px solid #00d9ff;
    border-radius: 10px;
    padding: 10px;
    font-weight: bold;
}

QPushButton:hover {
    background-color: #005b75;
}

QPushButton:pressed {
    background-color: #0088aa;
}

QScrollBar:vertical {
    background: #101722;
    width: 12px;
    margin: 0px;
    border-radius: 6px;
}

QScrollBar::handle:vertical {
    background: #00d9ff;
    min-height: 30px;
    border-radius: 6px;
}

QScrollBar::handle:vertical:hover {
    background: #33e8ff;
}

QScrollBar::add-line:vertical,
QScrollBar::sub-line:vertical {
    height: 0px;
}

QScrollBar::add-page:vertical,
QScrollBar::sub-page:vertical {
    background: none;
}

QScrollBar:horizontal {
    background: #101722;
    height: 12px;
    margin: 0px;
    border-radius: 6px;
}

QScrollBar::handle:horizontal {
    background: #00d9ff;
    min-width: 30px;
    border-radius: 6px;
}

QScrollBar::handle:horizontal:hover {
    background: #33e8ff;
}

QScrollBar::add-line:horizontal,
QScrollBar::sub-line:horizontal {
    width: 0px;
}

QScrollBar::add-page:horizontal,
QScrollBar::sub-page:horizontal {
    background: none;
}

QToolTip {
    background-color: #101722;
    color: white;
    border: 1px solid #00d9ff;
    padding: 4px;
}

QMenu {
    background-color: #101722;
    color: white;
    border: 1px solid #00d9ff;
}

QMenu::item:selected {
    background-color: #00d9ff;
    color: black;
}
"""