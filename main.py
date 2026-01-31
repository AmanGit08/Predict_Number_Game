import random
n = random.randint(1,10)


while(True):
    
    a = int(input("Gusses the number"))
    print(f"Random value{n}, Your value{a}")
    if(a>n):
        print("plese choose the lower number")
    elif(a<n):
        print("please choose the higher number")  
    else:
        print("You gussesed the correct one")
        exit  
    
 
