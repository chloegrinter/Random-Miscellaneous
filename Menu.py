


def menu():
    print('Add a Record (1)')
    print('Update a Record (2)')
    print('Delete a Record (3)')

def option1():
    print('Added a Record')
def option2():
    print('Updated a Record')

def option3():
    print('Deleted a Record')
    
def userinput():
    menu_selection = int(input('Which one do you want to do? '))
    return menu_selection

menu()
answer = userinput()


if answer == '1':
    option(1)
elif answer == '2':
    option(2)
elif answer == '3':
    option(3)
else:
    print('Please Select a Valid Number')
    menu()
    userinput()
