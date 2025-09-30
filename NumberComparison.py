num1 = int(input('Input Number 1: '))
num2 = int(input('Input Number 2: '))
num3 = int(input('Input Number 3: '))

if num1 > num2:
    if num1 > num3:
        print('Number 1 Is the Biggest')
    elif num1 < num3:
        print('Number 3 Is the Biggest')
    elif num1 == num3:
        print('Number 1 and 3 are Equal')
elif num2 > num1:
    if num2 > num3:
        print('Number 2 Is the Biggest')
    if num3 > num2:
        print('Number 3 Is the Biggest')
    elif num2 == num3:
        print('Number 2 and 3 are Equal')

elif num1 == num2:
    if num3 > num2:
        print('Number 3 Is the Biggest')
    if num2 > num3:
        print('Number 1 and 2 are bigger than 3')
else:
    print('Incorrect number entering')

#Cant test if it works since python is on an older version, but i believe
#this should work - maybe 'case largest if' is wrong but i cant test to adjust
largest = 0        
num1 = int(input('Input Number 1: '))
num2 = int(input('Input Number 2: '))
num3 = int(input('Input Number 3: '))
match largest:
    case largest if num1 > num2:
        if num1 > num3:
            print('Number 1 Is the Biggest')
            largest=num1
        elif num1 < num3:
            print('Number 3 Is the Biggest')
            largest=num3
        elif num1 == num3:
            print('Number 1 and 3 are Equal')
            largest=num3
    case largest if num2 > num1:
        if num2 > num3:
            print('Number 2 Is the Biggest')
            largest=num2
        if num3 > num2:
            print('Number 3 Is the Biggest')
            largest=num3
        elif num2 == num3:
            print('Number 2 and 3 are Equal')

    case largest if num1 == num2:
        if num3 > num2:
            print('Number 3 Is the Biggest')
            largest=num3
        if num2 > num3:
            print('Number 1 and 2 are bigger than 3')
            largest=num2
    case _:
        print('Incorrect number entering')
print('The largest Value is: ' +largest)
