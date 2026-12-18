import numpy as np

def matrixmul(a:list[list[int|float]],
              b:list[list[int|float]])-> list[list[int|float]]:
    
    if(len(a[0]) != len(b)):
        return -1
    else:
        np_a = np.array(a)
        np_b = np.array(b)

        return np.matmul(a,b)
    