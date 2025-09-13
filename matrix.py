import numpy as np
from PyQt5 import QtWidgets
from PyQt5.QtWidgets import QMenu, QMainWindow, QLabel, QWidget, QVBoxLayout, QHBoxLayout, QApplication, QFileDialog, QPushButton, QGridLayout, QSizePolicy, QScrollArea
from PyQt5.QtCore import Qt
import sys, os
from PyQt5.QtGui import QFont
import operationmartix,findresult
import rowsoperation
import ast
import operator
from fractions import Fraction
import functiond
co = [2,2]
ops = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.USub: operator.neg,
}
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
            re.append(safe_eval(string))
        else:
            re.append(float(string))
    return re
def createinput(body_width,body_height,rows, cols, layout):
    if rows == '' or cols == '':
        rows, cols = 2, 2
    try:
        rows = int(rows)
        cols = int(cols)
    except ValueError:
        rows, cols = 2, 2
    inputs = []
    for i in range(rows):
        row_inputs = []
        for j in range(cols):
            line_edit = QtWidgets.QLineEdit()
            line_edit.setFixedSize(int(body_width / cols), int(body_height / rows))
            line_edit.setAlignment(Qt.AlignCenter)
            layout.addWidget(line_edit, i, j)
            row_inputs.append(line_edit)
        inputs.append(row_inputs)
    return inputs


def saves(body_width,body_height,inputmatrix_layout):
    try:
        rows, cols = int(inputrows.text()),int(inputcols.text())
        co[0], co[1] = rows, cols
    except:
        rows,cols = 2,2
    
    while inputmatrix_layout.count():
        item = inputmatrix_layout.takeAt(0)
        widget = item.widget()
        if widget:
            widget.setParent(None)
            widget.deleteLater()
    inputs = []
    for i in range(rows):
        row_inputs = []
        for j in range(cols):
            line_edit = QtWidgets.QLineEdit()
            line_edit.setFixedSize(int(body_width / cols), int(body_height / rows))
            line_edit.setAlignment(Qt.AlignCenter)
            inputmatrix_layout.addWidget(line_edit, i, j)
            row_inputs.append(line_edit)
        inputs.append(row_inputs)

def decimal_to_fraction_auto(x, max_denominator=1000000):
    if isinstance(x, float):
        x = repr(x)
    frac = Fraction(x).limit_denominator(max_denominator)
    return frac

def convertostring(result):
    matrix = np.empty((result.shape[0], result.shape[1]), dtype=str)
    for i in range(result.shape[0]):
        for j in range(result.shape[1]):
            frac = decimal_to_fraction_auto(float(result[i, j]))
            matrix[i, j] = str(frac)
            print("Original:", result[i, j])
            print("Fraction:", matrix[i, j])
    return matrix
def calculates():
    matrix = []
    while result2_layout.count():
        item = result2_layout.takeAt(0)
        widget = item.widget()
        if widget:
            widget.setParent(None)
            widget.deleteLater()
    try:

        for i in range(co[0]):
            row = []
            for j in range(co[1]):
                text = inputmatrix_layout.itemAtPosition(i, j).widget().text()
                row.append(text if text else "0")
            matrix.append(row)

            normalized_matrix = [normalize(row) for row in matrix]
            np_matrix = np.array(normalized_matrix,dtype=float)
        np_matrix1= []
        for i in range(np_matrix.shape[0]):
            rows = []
            for j in range(np_matrix.shape[1]):
                re = Fraction(np_matrix[i,j]).limit_denominator(1000000)
                print(re)
                rows.append(re)
            np_matrix1.append(rows)
        try:
            result = functiond.matrix_inverse(np_matrix1)
            result2_layout.addWidget(QLabel(str("Inverse Matrix:")))
            for row in functiond.convert_to_str_matrix(result):
                result2_layout.addWidget(QLabel(str(row)))
            result = np.linalg.inv(np_matrix)
            result2_layout.addWidget(QLabel(str(result)))
        except Exception as e:
            print(f"Error in calculation: {e}")
        try:
            print("Det Matrix:")
            result = functiond.matrix_det(np_matrix1)
            result2_layout.addWidget(QLabel(str("Det Matrix:")))
            result2_layout.addWidget(QLabel(str(result)))
            result = np.linalg.det(np_matrix)
            result2_layout.addWidget(QLabel(str(result)))
            print(result)
        except Exception as e:
            print(f"Error in calculation: {e}")
        try:
            print("Cofactor Matrix:")
            result = functiond.matrix_cofactor(np_matrix1)
            result2_layout.addWidget(QLabel(str("Cofactor Matrix:")))
            for row in functiond.convert_to_str_matrix(result):
                result2_layout.addWidget(QLabel(str(row)))
            result = (np.linalg.inv(np_matrix) * np.linalg.det(np_matrix)).T
            result2_layout.addWidget(QLabel(str(result)))
            print(result)
        except Exception as e:
        
            print(f"Error in calculation: {e}")
        try:
            print("Adjoide Matrix:")
            result = functiond.matrix_adjoint(np_matrix1)
            #result= convertostring(result)
            result2_layout.addWidget(QLabel(str("Adjoint Matrix:")))
            for row in functiond.convert_to_str_matrix(result):
                result2_layout.addWidget(QLabel(str(row)))
            result = (np.linalg.inv(np_matrix) * np.linalg.det(np_matrix))
            result2_layout.addWidget(QLabel(str(result)))
        except Exception as e:
            print(f"Error in calculation: {e}")
        try:
            print("Transpost Matrix:")
            result = functiond.matrix_transpose(np_matrix1)
            result2_layout.addWidget(QLabel(str("Transpost Matrix:")))
            for row in functiond.convert_to_str_matrix(result):
                result2_layout.addWidget(QLabel(str(row)))
            result = np_matrix.T
            result2_layout.addWidget(QLabel(str(result)))

        except Exception as e:
            print(f"Error in calculation: {e}")
    except:
        print("what are you doing")
        for i in range(co[0]):
            row = []
            for j in range(co[1]):
                lineedit:QtWidgets.QLineEdit = inputmatrix_layout.itemAtPosition(i, j).widget()
                lineedit.setText("")
def operations(win: QMainWindow):
    win.close()
    win = operationmartix.windowss("Matrix Operations")
    win.show()
    return win
def findresu(win: QMainWindow):
    win.close()
    win = findresult.windowss("Ax = B")
    win.show()
    return win
def rows_operations(win: QMainWindow):
    win.close()
    win = rowsoperation.windowss("rows operation")
    win.show()
    return win

def windowss(name, parent=None):
    global inputmatrix, inputmatrix_layout,result_layout,result_widget,inputrows,inputcols,win,result2_layout
    win = QMainWindow(parent)
    win.setGeometry(0, 0, 1920, 1080)
    win.setWindowTitle("")
    body2_height, body2_width = 1080-500, 1920-500
    body2_widget = QWidget()
    body2_layout = QHBoxLayout(body2_widget)
    body2_layout.setSpacing(0)
    body2_layout.setContentsMargins(0, 0, 0, 0)
    body2_layout.setAlignment(Qt.AlignLeft | Qt.AlignTop)
    body2_widget.setStyleSheet("background-color: lightblue; border: 2px solid black;")
    body2_widget.setMinimumSize(body2_width, body2_height)
    win.setCentralWidget(body2_widget)

    body_width = 1000-500
    body_height = 1080-500
    body_widget = QWidget()
    body_layout = QVBoxLayout(body_widget)
    body_layout.setSpacing(0)
    body_layout.setContentsMargins(0, 0, 0, 0)
    body_layout.setAlignment(Qt.AlignLeft | Qt.AlignTop)
    body_widget.setStyleSheet("background-color: lightblue; border: 2px solid black;")
    body_widget.setMinimumSize(body_width, body_height)
    body2_layout.addWidget(body_widget)
    inputmatrix = QWidget()
    inputmatrix.setStyleSheet("background-color: lightgray; border: 2px solid black;")
    inputmatrix_width, inputmatrix_height = 1000, 800
    inputmatrix.setFixedSize(inputmatrix_width, inputmatrix_height)
    inputmatrix_layout = QGridLayout(inputmatrix)
    inputmatrix_layout.setSpacing(0)
    inputmatrix.setContentsMargins(0, 0, 0, 0)
    inputmatrix_layout.setAlignment(Qt.AlignLeft)
    body_layout.addWidget(inputmatrix)


    buttonhandler = QWidget()
    buttonhandler.setStyleSheet("background-color: lightgray; border: 2px solid black;")
    buttonhandler_width, buttonhandler_height = 1000, 200
    buttonhandler.setFixedSize(buttonhandler_width, buttonhandler_height)
    buttonhandler_layout = QHBoxLayout(buttonhandler)
    buttonhandler_layout.setSpacing(0)
    buttonhandler.setContentsMargins(0, 0, 0, 0)
    buttonhandler_layout.setAlignment(Qt.AlignLeft)
    body_layout.addWidget(buttonhandler)
    calculate = QtWidgets.QPushButton("Calculate",win)
    calculate.clicked.connect(calculates)
    calculate.setStyleSheet("background-color: lightgray; border: 2px solid black;")
    calculate_width, calculate_height = 500, 200
    calculate.setFixedSize(calculate_width, calculate_height)
    buttonhandler_layout.addWidget(calculate)

    save = QtWidgets.QPushButton("enter",win)
    save.clicked.connect(lambda: saves(body_width,body_height,inputmatrix_layout))
    save.setStyleSheet("background-color: lightgray; border: 2px solid black;")
    save_width, save_height = 500, 200 
    save.setFixedSize(save_width, save_height)
    buttonhandler_layout.addWidget(save)

    result_width = 920
    result_height = 1080
    result_widget = QWidget()
    result_layout = QVBoxLayout(result_widget)
    result_layout.setSpacing(0)
    result_layout.setContentsMargins(0, 0, 0, 0)
    result_layout.setAlignment(Qt.AlignLeft | Qt.AlignTop)
    result_widget.setStyleSheet("background-color: lightblue; border: 2px solid black;")
    result_widget.setFixedSize(result_width, result_height)
    body2_layout.addWidget(result_widget)

    result1_width = 920
    result1_height = 300
    result1_widget = QWidget()
    result1_layout = QVBoxLayout(result1_widget)
    result1_layout.setSpacing(0)
    result1_layout.setContentsMargins(0, 0, 0, 0)
    result1_layout.setAlignment(Qt.AlignLeft | Qt.AlignTop)
    result1_widget.setStyleSheet("background-color: lightblue; border: 2px solid black;")
    result1_widget.setFixedSize(result1_width, result1_height)
    result_layout.addWidget(result1_widget)

    result2_width = 920
    result2_height = 780
    result2_widget = QWidget()
    result2_layout = QVBoxLayout(result2_widget)
    result2_layout.setSpacing(0)
    result2_layout.setContentsMargins(0, 0, 0, 0)
    result2_layout.setAlignment(Qt.AlignLeft | Qt.AlignTop)
    result2_widget.setStyleSheet("background-color: lightblue; border: 2px solid black;")
    result2_widget.setFixedSize(result2_width, result2_height)
    result_layout.addWidget(result2_widget)
    
    inputsize = QWidget()
    inputsize.setStyleSheet("background-color: lightgray; border: 2px solid black;")
    inputsize_width, inputsize_height = 920, 150
    inputsize.setFixedSize(inputsize_width, inputsize_height)
    inputsize_layout = QHBoxLayout(inputsize)
    inputsize_layout.setSpacing(0)
    inputsize.setContentsMargins(0, 0, 0, 0)
    inputsize_layout.setAlignment(Qt.AlignLeft)
    result1_layout.addWidget(inputsize)

    inputrows = QtWidgets.QLineEdit()
    inputrows.setFixedSize(int(inputsize_width / 2), int(inputsize_height / 2))
    inputrows.setAlignment(Qt.AlignCenter)
    inputrows.setPlaceholderText("Rows")
    inputsize_layout.addWidget(inputrows)
    inputcols = QtWidgets.QLineEdit()
    inputcols.setFixedSize(int(inputsize_width / 2), int(inputsize_height / 2))
    inputcols.setAlignment(Qt.AlignCenter)
    inputcols.setPlaceholderText("Cols")
    inputsize_layout.addWidget(inputcols)

    otherfunctions = QWidget()
    otherfunctions.setStyleSheet("background-color: lightgray; border: 2px solid black;")
    otherfunctions_width, otherfunctions_height = 920, 150
    otherfunctions.setFixedSize(otherfunctions_width, otherfunctions_height)
    otherfunctions_layout = QGridLayout(otherfunctions)
    otherfunctions_layout.setSpacing(0)
    otherfunctions.setContentsMargins(0, 0, 0, 0)
    otherfunctions_layout.setAlignment(Qt.AlignLeft)
    result1_layout.addWidget(otherfunctions)

    findresult = QtWidgets.QPushButton("Ax = B",win)
    findresult.setStyleSheet("background-color: lightgray; border: 2px solid black;")
    findresult.clicked.connect(lambda _, w=win: setattr(sys.modules[__name__], "main_win", findresu(w)))
    findresult_width, findresult_height = 300, 50
    findresult.setFixedSize(findresult_width, findresult_height)
    otherfunctions_layout.addWidget(findresult, 0, 0)

    operation = QtWidgets.QPushButton("operation",win)
    operation.setStyleSheet("background-color: lightgray; border: 2px solid black;")
    operation.clicked.connect(lambda _, w=win: setattr(sys.modules[__name__], "main_win", operations(w)))
    operation_width, operation_height = 300, 50
    operation.setFixedSize(operation_width, operation_height)
    otherfunctions_layout.addWidget(operation, 0, 1)

    rows_operation = QtWidgets.QPushButton("rows_operation",win)
    rows_operation.setStyleSheet("background-color: lightgray; border: 2px solid black;")
    rows_operation.clicked.connect(lambda _, w=win: setattr(sys.modules[__name__], "main_win", rows_operations(w)))
    rows_operation_width, rows_operation_height = 300, 50
    rows_operation.setFixedSize(rows_operation_width, rows_operation_height)
    otherfunctions_layout.addWidget(rows_operation, 0, 2)

    createinput(inputmatrix_width,inputmatrix_height,co[0], co[1], inputmatrix_layout)

    return win
def mainn():
    app = QApplication(sys.argv)
    main_win = windowss("project1")
    main_win.show()
    sys.exit(app.exec_())
if __name__ == "__main__":
    app = QApplication(sys.argv)
    main_win = windowss("Matrix Operations")
    main_win.show()
    sys.exit(app.exec_())