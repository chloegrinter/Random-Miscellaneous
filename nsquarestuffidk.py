#[Square Number N Value]
#Chloe Grinter
#Computer Science AS Level (OCR)
# [9/10/25]


#
def ninput():
    n=int(input('Input the n value you want to go to '))
    return n
    pass

#
def program():
    val=0
    sum1=0
    n=int(ninput())
    for i in range(n):
        val=val+1
        output=val*val
        print(output)
        sum1=output+sum1
    print('The Sum of these Square numbers is' +str(sum1))
    pass

#
def three():
    pass

#Code Starts Here


program()
