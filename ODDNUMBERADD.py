#[Sum Of Numbers]
#Chloe Grinter
#Computer Science AS Level (OCR)
# [9/10/25]


#
def one():
    total = 0
    num1=input('Input a number ')
    num2=input('Input a number ')
    num3=input('Input a number ')
    num4=input('Input a number ')
    num5=input('Input a number ')

    num1a = int(num1) % 2
    if num1a == 0:
        total = int(total) +int(num1)

    num2a = int(num2) % 2
    if num2a == 0:
        total = int(total) +int(num2)
  
        
    num3a = int(num3) % 2
    if num3a == 0:
        total = int(total) +int(num3)


    
    num4a = int(num4) % 2
    if num4a == 0:
        total = int(total) +int(num4)
        
    num5a = int(num5) % 2
    if num5a == 0:
        total = int(total) +int(num5)

        
    print('The total of the odd numbers is ' + str(total))





one()

