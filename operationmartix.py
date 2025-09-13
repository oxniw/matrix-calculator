import sys
import numpy as np
from PyQt5 import QtWidgets
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget,
    QVBoxLayout, QHBoxLayout, QGridLayout,
    QLineEdit, QPushButton, QScrollArea, QSizePolicy,QMenu
)
from PyQt5.QtGui import QFont
from PyQt5.QtCore import Qt
import matrix,functiond
from fractions import Fraction
def show_menu(point, label,widget:QWidget):
    menu = QMenu()
    plus = menu.addAction("+")
    minus = menu.addAction("-")
    multiply = menu.addAction("@")
    delete = menu.addAction("delete")
    action = menu.exec_(label.mapToGlobal(point))
    if action == plus:
        label.setText(plus.text())
    elif action == minus:
        label.setText(minus.text())
    elif action == multiply:
        label.setText(multiply.text())
    elif action == delete:
        widget.deleteLater()
def showmenu1(point, label:QWidget):
    menu = QMenu()
    transpose_action = menu.addAction("Transpose")
    delete_action = menu.addAction("Delete")
    action = menu.exec_(label.mapToGlobal(point))
    if action == transpose_action:
        print(label.layout())
        matrics = label.layout()
        if isinstance(matrics,QtWidgets.QGridLayout):
            transpose_layout(matrics)
    elif action == delete_action:
        label.deleteLater()
def transpose_layout(grid_layout):
    items = []
    for i in range(grid_layout.rowCount()):
        for j in range(grid_layout.columnCount()):
            item = grid_layout.itemAtPosition(i, j)
            if item:
                items.append((i, j, item.widget()))
    for i, j, widget in items:
        grid_layout.removeWidget(widget)
    for i, j, widget in items:
        grid_layout.addWidget(widget, j, i)
        
def create_matrix(rows, cols, layout):
    try:
        rows = int(rows)
        cols = int(cols)
        if rows <= 0 or cols <= 0:
            raise ValueError("Rows and columns must be positive integers.")
    except ValueError as e:
        print(f"Invalid input: {e}")
        return
    iterate = layout.count()
    if iterate > 0:
        matrix_widget = QWidget()
        matrix_layout = QHBoxLayout(matrix_widget)
        matrix_layout.setSpacing(0)
        matrix_layout.setContentsMargins(0, 0, 0, 0)
        matrix_widget.setFixedSize(800, 800)
        sign = QtWidgets.QLabel("Operation",matrix_widget)
        font = QFont("Arial", 20)
        sign.setFont(font)
        sign.setAlignment(Qt.AlignCenter)
        sign.setStyleSheet("background-color: lightgray; border: 2px solid black;")
        matrix_layout.addWidget(sign)
        layout.addWidget(matrix_widget)
        matrix_widget.setContextMenuPolicy(Qt.CustomContextMenu)
        matrix_widget.customContextMenuRequested.connect(lambda point, lbl=sign,pa=matrix_widget: show_menu(point, lbl,pa))
    matrix_widget = QWidget()
    matrix_layout = QGridLayout(matrix_widget)
    matrix_layout.setSpacing(0)
    matrix_layout.setContentsMargins(0, 0, 0, 0)
    matrix_widget.setContextMenuPolicy(Qt.CustomContextMenu)
    matrix_widget.customContextMenuRequested.connect(lambda point, lbl=matrix_widget: showmenu1(point, lbl))
    for i in range(rows):
        for j in range(cols):
            cell = QLineEdit()
            font = QFont("Arial", 20)
            cell.setFont(font)
            cell.setFixedSize(int(800/rows), int(800/cols))
            cell.setAlignment(Qt.AlignCenter)
            cell.setSizePolicy(QSizePolicy.Fixed, QSizePolicy.Fixed)
            matrix_layout.addWidget(cell, i, j)
    
    layout.addWidget(matrix_widget)


def add_matrix(layout, create_button):
    create_button.clicked.connect(lambda: create_matrix(int(inputrows.text()), int(inputcols.text()), layout))
def get_interleaved_matrix_operator(button_layout:QHBoxLayout,win):
    interleaved = []

    for i in range(matrix_layout.count()):
        widget_item = matrix_layout.itemAt(i).widget()
        if widget_item is None:
            continue

        layout = widget_item.layout()
        if layout is None:
            continue

        first_child = layout.itemAt(0).widget()
        if isinstance(first_child, QtWidgets.QLabel):
            interleaved.append(first_child.text())
        elif isinstance(layout, QGridLayout):
            rows = layout.rowCount()
            cols = layout.columnCount()
            matrix = []
            for r in range(rows):
                row_data = []
                for c in range(cols):
                    item = layout.itemAtPosition(r, c)
                    if item is not None:
                        cell = item.widget()
                        if isinstance(cell, QtWidgets.QLineEdit):
                            try:
                                if any(op in cell.text() for op in ["^", "*", "/", "**"]):
                                    num = eval(cell.text())
                                    row_data.append(num)
                                else:

                                    row_data.append(int(cell.text()))
                            except ValueError:
                                row_data.append(0.0)
                        else:
                            row_data.append(0.0)
                    else:
                        row_data.append(0.0)
                matrix.append(row_data)
            interleaved.append(np.array(matrix))

    label = QtWidgets.QLabel(f"{operate_interleaved(interleaved_list=interleaved)}",win)
    while button_layout.count():
        item = button_layout.takeAt(0)
        widget = item.widget()
        if widget:
            widget.setParent(None)
            widget.deleteLater()
    button_layout.addWidget(label)
    np_matrix = operate_interleaved(interleaved_list=interleaved)
    np_matrix1= []
    for i in range(np_matrix.shape[0]):
        rows = []
        for j in range(np_matrix.shape[1]):
            re = Fraction(np_matrix[i,j]).limit_denominator(1000000)
            print(re)
            rows.append(re)
        np_matrix1.append(rows)
    for row in functiond.convert_to_str_matrix(np_matrix1):
        button_layout.addWidget(QtWidgets.QLabel(str(row)))

def operate_interleaved(interleaved_list):
    if not interleaved_list:
        return None
    result = interleaved_list[0]
    if not isinstance(result, np.ndarray):
        raise ValueError("List must start with a matrix")
    i = 1
    while i < len(interleaved_list):
        op = interleaved_list[i]
        next_matrix = interleaved_list[i+1]

        if not isinstance(next_matrix, np.ndarray):
            raise ValueError(f"Expected matrix after operator {op}")
        try:

            if op == "+":
                result = result + next_matrix
            elif op == "-":
                result = result - next_matrix
            elif op == "*" or op.lower() == "x" or op == "@":
                result = result @ next_matrix
            else:
                raise ValueError(f"Unsupported operator: {op}")
            i += 2
        except:
            return "WHAT ARE YOU DOING"

    return result
def backtomain(current_win):
    current_win.close()
    global main_win
    main_win = matrix.windowss("ADSADASD")
    main_win.show()

def windowss(name, parent=None):
    global inputrows, inputcols,matrix_layout,matrix_widget

    if not name:
        name = "No Project Loaded"

    win = QMainWindow(parent)
    win.setGeometry(0, 0, 1280, 720)
    win.setWindowTitle("Matrix Operations")

    display_widget = QWidget()
    display_layout = QVBoxLayout(display_widget)
    display_layout.setSpacing(5)
    display_layout.setContentsMargins(5, 5, 5, 5)
    win.setCentralWidget(display_widget)

    matrix_widget = QWidget()
    matrix_layout = QHBoxLayout(matrix_widget)
    matrix_widget.setLayout(matrix_layout)

    scroll = QScrollArea()
    scroll.setWidgetResizable(True)
    scroll.setWidget(matrix_widget)
    scroll.setStyleSheet("background-color: lightblue; border: 2px solid black;")

    display_layout.addWidget(scroll)

    button_bar = QWidget()
    button_layout = QHBoxLayout(button_bar)
    button_layout.setSpacing(10)
    button_layout.setContentsMargins(5, 5, 5, 5)
    display_layout.addWidget(button_bar)

    plus = QPushButton("+", win)
    plus.setFixedSize(100, 100)
    plus.setStyleSheet("background-color: lightgray; border: 2px solid black;")
    add_matrix(matrix_layout, plus)
    button_layout.addWidget(plus)

    input_container = QWidget()
    input_layout = QVBoxLayout(input_container)
    input_container.setFixedSize(200, 100)
    input_container.setStyleSheet("background-color: white; border: 2px solid black;")
    button_layout.addWidget(input_container)

    inputrows = QLineEdit(win)
    inputrows.setFixedHeight(40)
    inputrows.setAlignment(Qt.AlignCenter)
    inputrows.setPlaceholderText("Rows")
    inputrows.setStyleSheet("background-color: lightgray; border: 2px solid black;")
    input_layout.addWidget(inputrows)

    inputcols = QLineEdit(win)
    inputcols.setFixedHeight(40)
    inputcols.setAlignment(Qt.AlignCenter)
    inputcols.setPlaceholderText("Cols")
    inputcols.setStyleSheet("background-color: lightgray; border: 2px solid black;")
    input_layout.addWidget(inputcols)


    result = QWidget()
    result_layout = QHBoxLayout(result)
    result.setStyleSheet("background-color: lightgray; border: 2px solid black;")
    button_layout.addWidget(result)


    calculate_button = QPushButton("calculate",win)
    calculate_button.setFixedSize(100, 100)
    calculate_button.setStyleSheet("background-color: lightgray; border: 2px solid black;")
    calculate_button.clicked.connect(lambda : get_interleaved_matrix_operator(result_layout,win))
    button_layout.addWidget(calculate_button)


    back = QPushButton("back",win)
    back.setFixedSize(100, 100)
    back.setStyleSheet("background-color: lightgray; border: 2px solid black;")
    back.clicked.connect(lambda: backtomain(win))

    button_layout.addWidget(back)

    return win


if __name__ == "__main__":
    app = QApplication(sys.argv)
    main_win = windowss("project1")
    main_win.show()
    sys.exit(app.exec_())
