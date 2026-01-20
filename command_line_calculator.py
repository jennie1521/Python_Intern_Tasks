#SIMPLE COMMAND LINE CALCULATOR 

def add(a,b):
    return a+b
def sub(a,b):
    return a-b
def multi(a,b):
    return a*b
def div(a,b):
    if b==0:
        return "Error"
    return a/b
def clear():
    return 0

def operation(a,b,operator):
    if operator=='+':
        return add(a,b)
    elif operator=='-':
        return sub(a,b)
    elif operator=='*':
        return multi(a,b)
    elif operator=='/':
        return div(a,b)
    else:
        return "Invalid"
    
#takes numeric input
def get(number):
    while True:
        try:
            return float(input(number))
        except ValueError:
            print("Invalid number")

#main function
def main():
    while True:
        print("Choose the operator")
        print("1.Perform Operation")
        print("2.Clear")
        print("3.Exit")

        choice=input("Enter your choice (1/2/3):")

        if choice=='1':
            a=get("Enter first number:")
            operator=input("Enter operator (+,-,*,/):")
            b=get("Enter the second number:")
            result=operation(a,b,operator)
            print("Result", result)

        elif choice=='2':
            print("Cleard.value reset to",clear())

        elif choice=='3':
            print("Exited calculator.")
            break
          
        else:
            print("Invalid choice")

#calling the main function
main()
