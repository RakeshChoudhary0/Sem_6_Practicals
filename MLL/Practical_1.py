# DATE : 26 NOV

import numpy as np

a = input("Enter the First Vector (Space-Separated): ").split()
b = input("Enter the Second Vector (Space-Separated): ").split()


a = np.array([float(x) for x in a])
b= np.array([float(x) for x in b])

if a.shape != b.shape:
    print("Error: Vectors must have the same dimension.")



inner_product = np.dot(a,b)
print(f"The inner product of both Vector is :{inner_product}")


print(f"The L2 norm of a is :{np.linalg.norm(a):.2f}")
print(f"The L2 norm of b is :{np.linalg.norm(b):.2f}")
print("The L1 norm of a is :",np.linalg.norm(a,1))
print("The L2 norm of b is :",np.linalg.norm(b,1))
print("The infinity norm of a is :",np.linalg.norm(a,np.inf))
print("The infinity norm of b is :",np.linalg.norm(b,np.inf))
