from fractions import Fraction
def matrix_det(A):
    n = len(A)
    if n == 1:
        return A[0][0]
    if n == 2:
        return A[0][0]*A[1][1] - A[0][1]*A[1][0]
    
    det = Fraction(0)
    for c in range(n):
        minor = [[A[i][j] for j in range(n) if j != c] for i in range(1,n)]
        det += ((-1)**c) * A[0][c] * matrix_det(minor)
    return det

def matrix_transpose(A):
    n = len(A)
    return [[A[j][i] for j in range(n)] for i in range(n)]

def matrix_minor(A, i, j):
    n = len(A)
    return [[A[row][col] for col in range(n) if col != j] for row in range(n) if row != i]

def matrix_cofactor(A):
    n = len(A)
    return [[((-1)**(i+j)) * matrix_det(matrix_minor(A, i, j)) for j in range(n)] for i in range(n)]

def matrix_adjoint(A):
    return matrix_transpose(matrix_cofactor(A))

def matrix_inverse(A):
    det = matrix_det(A)
    if det == 0:
        raise ValueError("Matrix is singular, cannot invert")
    adj = matrix_adjoint(A)
    n = len(A)
    return [[adj[i][j]/det for j in range(n)] for i in range(n)]

def convert_to_str_matrix(A):
    return [[str(x) for x in row] for row in A]
#
#A = [[Fraction(5), Fraction(4)],
#     [Fraction(1), Fraction(23)]]
#
#det = matrix_det(A)
#print("Determinant:", det)
#
#inv = matrix_inverse(A)
#print("Inverse Matrix:")
#for row in convert_to_str_matrix(inv):
#    print(row)
#
#cofactor = matrix_cofactor(A)
#print("Cofactor Matrix:")
#for row in convert_to_str_matrix(cofactor):
#    print(row)
#
#adjoint = matrix_adjoint(A)
#print("Adjoint Matrix:")
#for row in convert_to_str_matrix(adjoint):
#    print(row)
#
#transpose = matrix_transpose(A)
#print("Transpose Matrix:")
#for row in convert_to_str_matrix(transpose):
#    print(row)
#