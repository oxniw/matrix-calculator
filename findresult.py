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
                                row_data.append(float(num) if num else int(cell.text()))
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
def normalize(nums):
    re = []
    for string in nums:
        if any(op in string for op in ["^", "*", "/", "**"]):
            string = string.replace("^", "**")
            re.append(eval(string))
        else:
            re.append(float(string))
    return re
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
def savesbutton(A:QWidget,A_layout:QGridLayout,B:QWidget,B_layout:QGridLayout):
    global size
    try:
        size = int(inputs.text())
        while A_layout.count():
            item = A_layout.takeAt(0)
            widget = item.widget()
            if widget is not None:
                widget.setParent(None)
                widget.deleteLater()

        while B_layout.count():
            item = B_layout.takeAt(0)
            widget = item.widget()
            if widget is not None:
                widget.setParent(None)
                widget.deleteLater()

        for i in range(size):
            for j in range(size):
                cell = QLineEdit(win)
                font = QFont("Arial", 20)
                cell.setFont(font)
                cell.setFixedSize(int(400/size), int(400/size))
                cell.setAlignment(Qt.AlignLeft | Qt.AlignTop)
                cell.setSizePolicy(QSizePolicy.Fixed, QSizePolicy.Fixed)
                A_layout.addWidget(cell,i,j)
        for i in range(size):
            cell = QLineEdit(win)
            font = QFont("Arial", 20)
            cell.setFont(font)
            cell.setFixedSize(int(400/size), int(400/size))
            cell.setAlignment(Qt.AlignLeft | Qt.AlignTop)
            cell.setSizePolicy(QSizePolicy.Fixed, QSizePolicy.Fixed)
            B_layout.addWidget(cell,i,0)
    except:
        print("what are you doing")
def normalize(nums):
    re = []
    for string in nums:
        if any(op in string for op in ["^", "*", "/", "**"]):
            string = string.replace("^", "**")
            re.append(eval(string))
        else:
            re.append(float(string))
    return re
def calculatebutton(inputmatrix_layout,inputmatrix_layout1):
    global res
    matrix = []
    matrix1 = []
    try:
        for i in range(size):
            row = []
            for j in range(size):
                text = inputmatrix_layout.itemAtPosition(i, j).widget().text()
                row.append(text if text else "0")
            matrix.append(row)

            normalized_matrix = [normalize(row) for row in matrix]
            np_matrix = np.array(normalized_matrix)
        for i in range(size):
            row = []
            text = inputmatrix_layout1.itemAtPosition(i, 0).widget().text()
            row.append(text if text else "0")
            matrix1.append(row)
            normalized_matrix = [normalize(row) for row in matrix1]
            np_matrix1 = np.array(normalized_matrix)
        #print()

        while result_layout.count():
            item = result_layout.takeAt(0)
            widget = item.widget()
            if widget:
                widget.setParent(None)
                widget.deleteLater()

        tex = QtWidgets.QLabel(f"{np.linalg.inv(np_matrix) @ np_matrix1}",result)
        tex = QWidget()
        tex_layout = QVBoxLayout(tex)
        res = np.linalg.inv(np_matrix) @ np_matrix1
        np_matrix11= []
        for i in range(res.shape[0]):
            rows = []
            for j in range(res.shape[1]):
                re = Fraction(res[i,j])
                print(re)
                rows.append(re)
            np_matrix11.append(rows)
        for row in functiond.convert_to_str_matrix(np_matrix11):
                tex_layout.addWidget(QtWidgets.QLabel(str(row)))
        result_layout.addWidget(tex)
    except:
        print("what are you doing")
mode = True
def fractiobsbutton():
    global mode
    while result_layout.count():
        item = result_layout.takeAt(0)
        widget = item.widget()
        if widget:
            widget.setParent(None)
            widget.deleteLater()
    if mode:
        tex = QtWidgets.QLabel(f"{res}",result)
        result_layout.addWidget(tex)
        mode = not mode
    else:
        tex = QWidget()
        tex_layout = QVBoxLayout(tex)
        np_matrix11= []
        for i in range(res.shape[0]):
            rows = []
            for j in range(res.shape[1]):
                re = Fraction(res[i,j]).limit_denominator(1000000)
                print(re)
                rows.append(re)
            np_matrix11.append(rows)
        for row in functiond.convert_to_str_matrix(np_matrix11):
            tex_layout.addWidget(QtWidgets.QLabel(str(row)))
        result_layout.addWidget(tex)
        mode = not mode
def windowss(name, parent=None):
    global matrix_layout,matrix_widget,inputs,win,result,result_layout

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
    matrix_layout.setSpacing(5)
    matrix_widget.setLayout(matrix_layout)
    display_layout.addWidget(matrix_widget)
    #print()
    A = QWidget()
    A_layout = QGridLayout(A)
    A_layout.setSpacing(0)

    A.setStyleSheet("background-color: white; border: 2px solid black;")
    B = QWidget()
    B.setStyleSheet("background-color: white; border: 2px solid black;")
    B_layout = QGridLayout(B)


    matrix_layout.addWidget(A)
    matrix_layout.addWidget(B)

    button_bar = QWidget()
    button_layout = QHBoxLayout(button_bar)
    button_layout.setSpacing(10)
    button_layout.setContentsMargins(5, 5, 5, 5)
    display_layout.addWidget(button_bar)
    button_bar.setFixedHeight(500)


    input_container = QWidget()
    input_layout = QVBoxLayout(input_container)
    input_container.setFixedSize(200, 100)
    input_container.setStyleSheet("background-color: white; border: 2px solid black;")
    button_layout.addWidget(input_container)

    inputs = QLineEdit(win)
    inputs.setFixedHeight(40)
    inputs.setAlignment(Qt.AlignCenter)
    inputs.setPlaceholderText("size")
    inputs.setStyleSheet("background-color: lightgray; border: 2px solid black;")
    input_layout.addWidget(inputs)

    result = QWidget()
    result_layout = QHBoxLayout(result)
    result.setStyleSheet("background-color: lightgray; border: 2px solid black;")
    


    scroll = QScrollArea()
    scroll.setWidgetResizable(True)
    scroll.setWidget(result)
    scroll.setStyleSheet("background-color: lightblue; border: 2px solid black;")
    button_layout.addWidget(scroll)


    calculate = QPushButton("calculate",win)
    calculate.setFixedSize(100, 100)
    calculate.setStyleSheet("background-color: lightgray; border: 2px solid black;")
    calculate.clicked.connect(lambda: calculatebutton(A_layout,B_layout))
    button_layout.addWidget(calculate)

    saves = QPushButton("saves",win)
    saves.setFixedSize(100, 100)
    saves.setStyleSheet("background-color: lightgray; border: 2px solid black;")
    saves.clicked.connect(lambda: savesbutton(A,A_layout,B,B_layout))
    button_layout.addWidget(saves)

    fractiobs = QPushButton("fractiobs",win)
    fractiobs.setFixedSize(100, 100)
    fractiobs.setStyleSheet("background-color: lightgray; border: 2px solid black;")
    fractiobs.clicked.connect(lambda: fractiobsbutton())
    button_layout.addWidget(fractiobs)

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
