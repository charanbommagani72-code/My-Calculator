
import numpy as np
A=np.array([[4,1],[2,3]])
print("matrix A=\n",A)
# compute eigen values and eigen vectors
eigenvalues,eigenvectors = np.linalg.eig(A)
print("\n eigen values",eigenvalues)
print("\n eigen vectors",eigenvectors)
#verify a.v = (land a).v;;
for i in range (len(eigenvalues)):
    lam = eigenvalues[i]
    v = eigenvectors[:,i]
    Av=A@v
    lv=lam*v
    print(f"lamda{i+1}={ lam:.4f}")
eg = np.allclose(Av,lv)
print("Match:",eg)
