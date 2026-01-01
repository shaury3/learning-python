num1 = 3
num2 = 3.14
print(type(num1))
print(type(num2))

print(3//2)  #NOTE: '//' operator is used to floor division
print(3**2)  #NOTE: '**' operator is used for exponent

print(abs(-3))  #NOTE: abs() function is used for absolute value
print(round(3.76))  #NOTE: round() function rounds up a number to the nearest integer
print(round(3.76, 1))  #NOTE: when we pass another argument, it means number has to be rounded to that many digits after the decimal

#NOTE: in round(), second arg ---> '1'(round off to nearest 10), '2'(round off to nearest 100), and so on

num_1 = '100'
num_2 = '200'
print(num_1 + num_2)
num_1 = int(num_1)  #NOTE: this is type casting
num_2 = int(num_2)
print(num_1 + num_2)