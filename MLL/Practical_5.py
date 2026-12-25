import numpy as np

def gram_schmidt(vectors):
    vectors = np.array(vectors, dtype=float)
    n = vectors.shape[0]

    orthonormal_basis = []

    for i in range(n):
        # Start with the original vector
        v = vectors[i]

        # Subtract projections onto previous orthonormal vectors
        for b in orthonormal_basis:
            proj = np.dot(v, b) * b
            v = v - proj

        # If vector becomes zero, skip (means dependent vector)
        norm = np.linalg.norm(v)
        if norm < 1e-10:
            raise ValueError("Vectors are not linearly independent.")

        # Normalize the vector
        v = v / norm
        orthonormal_basis.append(v)

    return np.array(orthonormal_basis)


vectors = [
    [1, 2, 3],
    [3, 1, 2],
    [2, 3, 1]
]

orthonormal_vectors = gram_schmidt(vectors)

print("Orthonormal Basis:")
print(orthonormal_vectors)