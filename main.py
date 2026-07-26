#ok so building the calculator, i want there to be addition, subtractoin, multiplication, division, exponentation, and squareroot, between two numbers
#prompt user with a number, a function, and another one and sput out the answer
while True:
    try:
        num1 = float(input("Enter Number One: "))
        break
    except ValueError:
        print("I needed a number not a different character")

print("1 - addition\n2 - subtraction\n3 - multiplication\n4 - division\n5 - exponentation\n6 - squareRoot")
while True:
    try:
        functionr = float(input("Enter Select an option 1-6: "))
        break
    except ValueError:
        print("I needed a number not a different character")

match functionr:
    case 1:
        mode = 'addition'
    case 2:
        mode = 'subtraction'
    case 3: 
        mode = 'multiplication'
    case 4:
        mode = 'division'
    case 5:
        mode = 'exponentation'
    case 6:
        mode = 'squareRoot'
    case _:
        print("invalid option")
        exit()
if (mode != 'squareRoot'):
    while True:
        try:
            num2 = float(input("Enter Number Two: "))
            break
        except ValueError:
            print("I needed a number not a different character")
else:
    num2 = 0

print(num1, num2, mode)
def calc(num1, num2, mode):
    print("Your Answer is... ")
    match mode:
        case 'addition':
            print(num1+num2)
        case 'subtraction':
            print(num1-num2)
        case 'multiplication':
            print(num1*num2)
        case 'division':
            if num2 == 0:
                print('Cannot divide by zero bro')
            else:
                print(num1/num2)
        case 'exponentation':
            print(num1**num2)
        case 'squareRoot':
            print(num1**(1/2))
calc(num1, num2, mode)
