import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

MatrixA = [[1,20],
           [1,100],
           [1,90],
           [1,70],
           [1,50],
           [1,10],
           [1,30]
           ]

MatrixB = [
    [55],
    [100],
    [100],
    [70],
    [75],
    [25],
    [60]
]


MatrixA = np.array(MatrixA)
MatrixB = np.array(MatrixB)

MatrixAT= MatrixA.T

MatrixC = np.matmul(MatrixAT,MatrixA)
MatrixC_inverse = np.linalg.inv(MatrixC)

MatrixD = np.matmul(MatrixAT,MatrixB)
MatrixE = np.matmul(MatrixC_inverse,MatrixD)

print(MatrixE[1])

Best_fit_value = []

for i in MatrixA[:,1]:
    x = MatrixE[0]+MatrixE[1]*i
    Best_fit_value.append(x)



plt.scatter(MatrixA[:,1],MatrixB)
plt.plot(MatrixA[:,1], Best_fit_value)
plt.show()


# print(MatrixB)