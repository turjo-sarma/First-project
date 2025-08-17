while True:
    a = int(input("Enter first number :"))
    b = int(input("Enter Second number :"))
    opr = input("Enter the operator(+-*/) :")
    if opr == "+":
        print(f"{a} + {b} = {a+b}")
    elif opr == "-":
        print(f"{a} - {b} = {a - b}")
    elif opr == "*":
        print(f"{a} x {b} = {a * b}")
    elif opr == "quit":
        print("exited")
        break
    elif opr == "/":
        if a == 0 or b == 0:
            print("No zero allowed")
        else:
            print(f"{a} / {b} ={a/b}")

    
        
 


        
    
    


