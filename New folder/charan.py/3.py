import  numpy as np
a=[[12,1,-1],
   [2,15,2],
   [1,-2,10]]
b=[14,33,12]
x=[0,0,0]
tol = 0.0001
print("itteration \t x\t\t y\t\t z")
i=1
while True:
    x1 = (b[0]-a[0][1]*x[1]-a[0][2]*x[2])/a[0][0]
    y1 = (b[1]-a[1][0]*x[0]-a[1][2]*x[2])/a[1][1]
    z1 = (b[2]-a[2][0]*x[0]-a[2][1]*x[1])/a[2][2]
    print(i,"\t\t",round(x1,4),"\t",round(y1,4),"\t",round(z1,4))
    error = max(abs(x1-x[0]),abs(y1-x[1]),abs(z1-x[2]))
    if error < tol:
        break
    x = [x1,y1,z1]
    i=i+1
print("\n approximate solution is")
print("x = ",round(x1,4))
print("y = ",round(y1,4))
print("z = ",round(z1,4))
    
     
