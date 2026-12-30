import numpy as np
A=np.array([[4,1,4],[2,3,5],[4,6,5]])
print("martrix A :\n",A)
eigenvalues, eigenvector =np.linalg.eig(A)
print("\n Eigenvalues :",eigenvalues)
print("\n Eigenvecctors :",eigenvector)
for i in range (len(eigenvalues)):
    lam =eigenvalues[i]
    v = eigenvector[:,i]
    Av = A@v
    lv = lam*v
print(f"lamda{i+1}={lam:.4f}")
eg =np. allclose(Av,lv)
print("Match :",eg)