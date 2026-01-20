#SIMPLE CALCULATOR

num1=float(input("Enter the first number:"))
num2=float(input("Enter the second number:"))

print("Choose the operation you want to perform")
print("1.Addition")
print("2.Subtraction")
print("3.Multiplication")
print("4.Division")

choice=input("Enter choice (1/2/3/4):")

if choice=='1':
    print("The Addition is:",num1+num2)
elif choice=='2':
    print("The Subtraction is:",num1-num2)
elif choice=='3':
    print("The Multiplication is:",num1*num2)
elif choice==41:
    print("The Division is:",num1/num2)
else:
    print("Invalid, Please choose the correct option")

#exception handling
if choice=='4' and num2==0:
    print("Cannot divide by zero")

while True:
    again=input("Do you want to calculate again? (y/n):")
    if again.lower!="y":
        break
