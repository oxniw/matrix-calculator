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
import matrix
import ast
import operator
from fractions import Fraction
result1 = []
ops = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.USub: operator.neg,
}
def handle_key(event, r, c, grid, rows, original):
    if event.key() == Qt.Key_Down:
        next_row = r + 1 if r + 1 < rows else 1
        print(next_row)
        grid[next_row][c].setFocus()
    elif event.key() == Qt.Key_Up:
        prev_row = r - 1 if r > 0 else rows - 1
        grid[prev_row][c].setFocus()
    else:
        original(event)

def keyPressEvent(self, event):
        if event.key() == Qt.Key_Up:
            if self.row > 0:
                self.parent_widget.grid[self.row - 1][self.col].setFocus()
        elif event.key() == Qt.Key_Down:
            if self.row < self.parent_widget.rows - 1:
                self.parent_widget.grid[self.row + 1][self.col].setFocus()
        else:
            super().keyPressEvent(event)
def safe_eval(expr: str):
    node = ast.parse(expr, mode="eval").body

    def _eval(n):
        if isinstance(n, ast.Constant):
            return n.value
        elif isinstance(n, ast.UnaryOp) and isinstance(n.op, ast.USub):
            return -_eval(n.operand)
        elif isinstance(n, ast.BinOp) and type(n.op) in ops:
            left = _eval(n.left)
            right = _eval(n.right)
            if isinstance(n.op, ast.Div):
                if isinstance(left, int) and isinstance(right, int):
                    return Fraction(left, right)
                return left / right
            return ops[type(n.op)](left, right)
        else:
            raise ValueError("Unsupported expression")

    return _eval(node)

def normalize(nums):
    re = []
    for string in nums:
        if any(op in string for op in ["^", "*", "/", "**"]):
            string = string.replace("^", "**")
            re.append(eval(string))
        else:
            re.append(float(string))
    return re
def backtomain(current_win):
    current_win.close()
    global main_win
    main_win = matrix.windowss("ADSADASD")
    main_win.show()
def savesbutton(A:QWidget,A_layout:QGridLayout,B:QWidget,B_layout:QGridLayout,C:QWidget,C_layout:QGridLayout):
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
        while C_layout.count():
            item = C_layout.takeAt(0)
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
            grid = []

        for i in range(size):
            row_widgets = []
            cell = QLineEdit(win)
            font = QFont("Arial", 20)
            cell.setFont(font)
            cell.setFixedSize(int(400/size), int(400/size))
            cell.setAlignment(Qt.AlignLeft | Qt.AlignTop)
            cell.setSizePolicy(QSizePolicy.Fixed, QSizePolicy.Fixed)
            C_layout.addWidget(cell, i, 0)
            original_keyPressEvent = cell.keyPressEvent
            cell.keyPressEvent = lambda event, r=i, c=0, original=original_keyPressEvent: (
                grid[r-1][c].setFocus() if event.key() == Qt.Key_Up and r > 0 else
                grid[r+1][c].setFocus() if event.key() == Qt.Key_Down and r < size-1 else
                original(event)
            )

            row_widgets.append(cell)
            grid.append(row_widgets)
    except:
        print("what are you doing")
            
def show_menu(point, label,widget:QGridLayout,result_layout:QGridLayout,operator:QGridLayout,button_layout):
    menu = QMenu()
    push = menu.addAction("push")
    action = menu.exec_(label.mapToGlobal(point))
    try:
        if action == push:
            matrix = []
            matrix1 = []
            matrix2 = []
            for i in range(size):
                row = []
                for j in range(size):
                    text = widget.itemAtPosition(i, j).widget().text()
                    row.append(text if text else "0")
                matrix.append(row)
                normalized_matrix = [normalize(row) for row in matrix]
                np_matrix = np.array(normalized_matrix)
            for i in range(size):
                row = []
                text = result_layout.itemAtPosition(i, 0).widget().text()
                row.append(text if text else "0")
                matrix1.append(row)
                normalized_matrix = [normalize(row) for row in matrix1]
                np_matrix1 = np.array(normalized_matrix)
            for i in range(size):
                #row = []
                text:str = operator.itemAtPosition(i, 0).widget().text()
                #row.append(text if text else "0")
                if text:
                    actios = ""
                    if len(text.split("r")) > 1:
                        #เเถว
                        my_text:list = text.split("r")
                        print(my_text)
                        selected_rows = int(my_text[1])-1
                        operation = my_text[0]
                        selected_row = np_matrix[selected_rows,:]
                        selected_result = np_matrix1[selected_rows,:]
                        current_row = np_matrix[i,:]
                        current_result = np_matrix1[i,:]
                        updatedrow = current_row + safe_eval(operation) * selected_row
                        updatedresult = current_result + safe_eval(operation) * selected_result
                        print(current_row + safe_eval(operation) * selected_row,current_result + safe_eval(operation) * selected_result)
                        actios = f"row {i+1} + {operation} * {int(my_text[1])} explus"
                        for ii in range(len(updatedrow)):
                            widget.itemAtPosition(i, ii).widget().setText(f"{Fraction(f"{updatedrow[ii]}").limit_denominator(1000)}")
                        result_layout.itemAtPosition(i, 0).widget().setText(f"{Fraction(f"{updatedresult[0]}").limit_denominator(1000)}")
                        result1.append((actios,[current_row + safe_eval(operation) * selected_row,current_result + safe_eval(operation) * selected_result]))
                    elif len(text.split("]")) > 1:
                        pass
                    else:
                        operation:str = text
                        current_row = np_matrix[i,:]
                        current_result = np_matrix1[i,:]
                        print(current_row * safe_eval(operation) ,current_result * safe_eval(operation))
                        updatedrow = current_row * safe_eval(operation)
                        updatedresult = current_result * safe_eval(operation)
                        actios = f"row {i+1} * {operation} plus"
                        for ii in range(len(updatedrow)):
                            widget.itemAtPosition(i, ii).widget().setText(f"{Fraction(f"{updatedrow[ii]}").limit_denominator(1000)}")
                        result_layout.itemAtPosition(i, 0).widget().setText(f"{Fraction(f"{updatedresult[0]}").limit_denominator(1000)}")
                        result1.append((actios,[current_row * safe_eval(operation) ,current_result * safe_eval(operation)]))
                    label = QtWidgets.QLabel(f"action = {actios}",win)

                    button_layout.addWidget(label)
            for i in range(size):
                #row = []
                t:QtWidgets.QLineEdit = operator.itemAtPosition(i, 0).widget()
                t.setText("")
    except:
        print("what are you doing")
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
    button_layout.addWidget(result)

    scroll = QScrollArea()
    scroll.setWidgetResizable(True)
    scroll.setWidget(result)
    scroll.setStyleSheet("background-color: lightblue; border: 2px solid black;")
    button_layout.addWidget(scroll)

    saves = QPushButton("saves",win)
    saves.setFixedSize(100, 100)
    saves.setStyleSheet("background-color: lightgray; border: 2px solid black;")
    saves.clicked.connect(lambda: savesbutton(A,A_layout,B,B_layout,C,C_layout))
    button_layout.addWidget(saves)

    back = QPushButton("back",win)
    back.setFixedSize(100, 100)
    back.setStyleSheet("background-color: lightgray; border: 2px solid black;")
    back.clicked.connect(lambda: backtomain(win))
    button_layout.addWidget(back)

    A = QWidget()
    A_layout = QGridLayout(A)
    A_layout.setSpacing(0)
    A.setStyleSheet("background-color: white; border: 2px solid black;")
    B = QWidget()
    B.setStyleSheet("background-color: white; border: 2px solid black;")
    B_layout = QGridLayout(B)
    B_layout.setSpacing(0)
    C = QWidget()
    C.setStyleSheet("background-color: white; border: 2px solid black;")
    C_layout = QGridLayout(C)
    C_layout.setSpacing(0)
    C.setContextMenuPolicy(Qt.CustomContextMenu)
    C.customContextMenuRequested.connect(lambda point, lbl=C,pa=A_layout,inputmatrix_layout=B_layout,operator=C_layout,res=result_layout: show_menu(point, lbl,pa,inputmatrix_layout,operator,res))

    matrix_layout.addWidget(A)
    matrix_layout.addWidget(B)
    matrix_layout.addWidget(C)
    return win
if __name__ == "__main__":
    app = QApplication(sys.argv)
    main_win = windowss("project1")
    main_win.show()
    sys.exit(app.exec_())
