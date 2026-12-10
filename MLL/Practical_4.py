# DATE : 2-3 Dec PRACICAL NO 4

import numpy as np 
def is_Orthonormal():
    n  = int(input("Enter The Number of Vectors"))
    Vectors = []
    for i in range(n):
        vec = input(f"Enter Vector {i+1}(Space Separated):").strip().split()
        vec = np.array([float(x) for x in vec])
        Vectors.append(vec)

    V = np.array(Vectors)
    dim = [v.shape[0] for v in V]
    if len(set(dim)) !=1 :
        
        print("Vector Must have Same Dimention !")
        return

    for i ,v in enumerate(V):
        norm = np.linalg.norm(v)
        if not np.isclose(norm ,1.0 , atol =1e-6):
            print(f"Vector {i+1} is NOT a unit vector Norm = {norm}")
            print("\nConclusion: The set is NOT orthonormal")
            return

    for i in range(len(V)):
        for j in range(i+1 , len(V)):
            dot = np.dot(V[i], V[j])
            if not np.isclose(dot , 0.0, atol= 1e-6):
                print(f" Vectors {i+1} and {j+1} are Not Orthogonal")
                print("\nConclusion: The set is NOT orthonormal")
                return

    print("\n Conclusion : The set is Orthonormal")


if __name__ == "__main__":
    is_Orthonormal()