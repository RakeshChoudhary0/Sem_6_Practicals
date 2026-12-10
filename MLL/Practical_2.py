# DATE : 28 NOV PRACICAL NO 2

import numpy as np

a = input("Enter Vector a :").split()
b = input("Enter Vector y :").split()


x = np.array([float(x) for x in a])
y= np.array([float(x) for x in b])


print("The Distance B/w both the Vetor is : ",np.linalg.norm(x-y))