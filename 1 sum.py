def add(x,y):
    return x+y

def sub(x,y):
    return x-y

def mul(x,y):
    return x*y

def div(x,y):
    if y==0:
        return "Error !  Division by Zero."
    return x/y

print("Select Option : ")
print("1.Add")
print("2.Subtract")
print("3.Multiply")
print("4.Divide")

choice = input("Enter Choice (1/2/3/4): ")

if choice in ('1','2','3','4'):
    try:
        num1 = float(input("Enter First Number : "))
        num2 = float(input("Enter Second Number : "))
    except ValueError:
        print("Invalid Input. Please Enter a Number.")
    else:
        if choice=='1':
            print(f"{num1}+{num2}={add(num1,num2)}")
        elif choice=='2':
            print(f"{num1}-{num2}={sub(num1,num2)}")
        elif choice=='3':
            print(f"{num1}*{num2}={mul(num1,num2)}")
        elif choice=='4':
            result = div(num1,num2)
            print(f"{num1}/{num2}={result}")
else:
    print("Invalid Input")