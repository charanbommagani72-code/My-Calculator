#coefficient matrix
A= [[10,-1,2],
    [-1,11,-1],
    [2,-1,10]]
#constant matrix
B = [6,25,-11]
#intial guess
x = [0,0,0]
#desired accuracy
tol = 0.0001
print("iteration\t x\t y\t\t z")
i=1
while True:
    x1 = (B[0]-A[0][1]*x[1]-A[0][2]*x[2])/A[0][0]
    y1 = (B[1]-A[1][0]*x[0]-A[1][2]*x[2])/A[1][1]
    z1 = (B[2]-A[2][0]*x[0]-A[2][1]*x[1])/A[2][2]    
    print(i,"\t\t",round(x1,4),"\t",round(y1,4),"\t",round(z1,4))    
    #caluculate maximum error
    error = max(abs(x1-x[0]),abs(y1-x[1]),abs(z1-x[2]))
    #stop if desired accuracy is reached 
    if error < tol:
        break
    x = [x1,y1,z1]
    i+=1
print("\n approximate solution")
print("x=",round(x1,4))
print("y=",round(y1,4))
print("z=",round(z1,4))
print("iterations = ",i)
