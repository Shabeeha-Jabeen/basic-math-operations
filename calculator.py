def add(a,b):
    return a+b
def sub(a,b):
    return a-b
def mul(a,b):
    return a*b
def div(a,b):
    # return a/b
    if b==0:
        return
    else:
        return a/b
    # try:
    #     a/b
    # except:
    #     print("Error")
        
operations={"+":add,"-":sub,"*":mul,"/":div}
def calculate(a,op,b):
    if op in operations:
        return operations [op](a,b)
    else:
        return"invalid choice"
while True:
    a=float(input("enter a first number:"))
    choice=input("\n addition(+)\nsubtraction(-)\nmultiplication(*)\ndivision(/)\nQuit(q)\nCHOOSE ANY OPERATORS:")
    if choice.upper()=='Q':
        break
    b=float(input("enter a second number:"))
    result=calculate(a,choice,b)
    if choice=="/" and b==0:
        print("Error")
    else:    
        print("Result:", a,choice,b,"=", result)

            
    
                  
