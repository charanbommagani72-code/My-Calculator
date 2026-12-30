import math
#read input values
N0 = (input("enter initial amount N0: "))
N1 = (input("enter amount after kown time: "))
t1 = (input("enter Known time t1: "))
t2 = (input("enter required time t2: "))
#check weather it is growth or decay
if N1>N0:
    print("\n process is GROWTH.")
    
    #Calculate growth constant
    k = math.log(N1/N0)/t1
    
   
    
    #calculate amount at required time
    N2 = N0 * math.exp(k*t2)
    
else:
    print("\nThe process is DECAY.")
    
    #calculate decay constant
    k = math.log(N0/N1)/t1
    #calculate amount at required time
    N2 = N0 * math.exp(-k * t2)
    #Display results
    print("Constant k =",k)
    print("Amount after",t2,"unit of time =",N2)
    print("Approximate amount =",round(N2))
    
    
    


