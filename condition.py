#Equals: x == y
#Not Equals : x ! = y
# less than: x < y
# grater than: x > y
# Less than or equals to: x<= y 
#Greater than or equals to: x>= y

is_std_loggin = True

print('\n\nWELCOME TO CWP ACADEMY\n\n')
print("Please input your auth sutdent number:\n")

student_num = input('')


if len(student_num) < 8:
    print('Your student number should be 8 digits!')
elif len(student_num) > 8:
    print('Your student ID should not be greater than 8 digits!')
else:
    print('\nChoose you prefrence\n\n')

    print('\n1. Go to bookshop\n')
    print('\n2. Go to academy pricing\n')

    choice = input('')

    if choice == "1" and is_std_loggin:
        print(' Welcome to CWP Bookshop!')
    elif choice == "2" and is_std_loggin:
        print('Hey, you are welcome to our pricing...')
    elif choice != "1" or choice != "2":
        print('You have chosen the wrong choice')
    else:
        print('You have picked a wrong choice!!!')
      
 



   



