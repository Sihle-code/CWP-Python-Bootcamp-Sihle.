# Calculator 
print("")
f_num = float(input("Enter the first number:"))
s_num = float(input("Enter the second number:"))

# Additon
result = float(f_num) + float(s_num)
print(f'The addition of {f_num} and {s_num} is {result}')

# Subtraction
result = float(f_num) - float(s_num)
print(f' The substraction of {f_num} and {s_num} is {result}')

# Multiplication
result = float(f_num) * float(s_num)
print(f' The multiplication of {f_num} and {s_num} is {result}')

#Division
if s_num != 0:
    result = f_num / s_num
    print(f'The division of {f_num} and {s_num} is {result}')
else:
    print("Division by zero is not allowed.")


