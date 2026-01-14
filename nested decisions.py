print("*****WELCOME TO NETFLIX*****")

name=input("Enter your name:")
email=input("Enter your email:")
password=input("Enter your password:")
age=int(input("Enter your age:"))

if age>=18:
    print(f"Dear {name} , WELCOME T0 NETFLIX")
    
    if email=="ridaahmed@gmail.com" and password=="rida123":
        print(f"Dear {name} , Welcome to the Netflix sessions , Please Select category")
        
    elif email=="ayeshaa@gmail.com" and password=="ayesha123":
        print(f"Dear {name} , Welcome to the Netflix sessions , Please Select category")
        
    elif email=="nimra@gmail.com" and password=="nimra123":
        print(f"Dear {name} , Welcome to the Netflix sessions , Please Select category")
        
    elif email=="isra@gmail.com" and password=="isra123":
        print(f"Dear {name} , Welcome to the Netflix sessions , Please Select category")
        
    elif email=="hafsa@gmail.com" and password=="hafsa123":
        print(f"Dear {name} , Welcome to the Netflix sessions , Please Select category")
        
    elif email=="faiza@gmail.com" and password=="faiza123":
        print(f"Dear {name} , Welcome to the Netflix sessions , Please Select category")
    
    else:
        print(f"Dear {name} ,Your Login Credientials are invalid!")
else:
    print(f"Dear {name} , Please watch pogo!")
