# [Age Validation]
# [Chloe Grinter]
# [2/10/25]
# AS Computer Science

# [comment]
def two():
    try:
        age = int(input('Input Age (Years): '))
        return age
        pass   
    except Exception as e:
        print("Error occurred:", e )

# [comment]
def one(age):
    try:
        if int(age) > 0:
            if int(age) < 130:
                print('Inputted correct age')
            else:
                print('Too high of an age ')
        else:
            print('Too high of an age ')
        pass   
    except Exception as e:
        print("Error occurred:", e )

# [comment]
def main():
    try:
        pass
           
    except Exception as e:
        print("Error occurred:", e )    

if (__name__ == "__main__"):
    main()

age = two()
one(age)
