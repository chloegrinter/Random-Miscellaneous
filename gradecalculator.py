grade=int(input('Input the grade for paper 1 '))
if grade >= 48:
    percentage=(grade/70)*100
    print('Well done, you got an A')
    print('Percentage: ' +percentage)
elif 48 > grade >= 41 :
    percentage=(grade/70)*100
    print('Well done, you got an B')
    print('Percentage: ' +percentage)
elif 41 > grade >= 34:
    percentage=(grade/70)*100
    print('Well done, you got an C')
    print('Percentage: ' +percentage)
elif 34 > grade >= 28:
    percentage=(grade/70)*100
    print('Well done, you got an D')
    print('Percentage: ' +percentage)
elif 28 > grade > 22:
    percentage=(grade/70)*100
    print('Well done, you got an E')
    print('Percentage: ' +percentage)
else:
    percentage=(grade/70)*100
    print('You either inputted incorrectly or got a u')
    print('Percentage: ' +percentage)

    
grade2=int(input('Input the grade for paper 2 '))
if grade2 >= 48:
    percentage2=(grade/70)*100
    print('Well done, you got an A')
    print('Percentage: ' +percentage2)
elif 48 > grade2 >= 41 :
    percentage2=(grade2/70)*100
    print('Well done, you got an B')
    print('Percentage: ' +percentage2)
elif 41 > grade2 >= 34:
    percentage2=(grade2/70)*100
    print('Well done, you got an C')
    print('Percentage: ' +percentage2)
elif 34 > grade2 >= 28:
    percentage2=(grade2/70)*100
    print('Well done, you got an D')
    print('Percentage: ' +percentage2)
elif 28 > grade > 22:
    percentage2=(grade2/70)*100
    print('Well done, you got an E')
    print('Percentage: ' +percentage2)
else:
    percentage2=(grade2/70)*100
    print('You either inputted incorrectly or got a u')
    print('Percentage: ' +percentage2)
totalscore = grade+grade2
print('In total, across both papers you got'+totalscore)
total%= (totalscore/140)*100
print(total%)

print("a') 

