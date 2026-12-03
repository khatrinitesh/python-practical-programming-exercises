# # base = 20
# # height = 10
# # area = 0.5 * base  * height 
# # print("Base:",base)
# # print("height:",height)
# # print(f"Area: area {area:.2f}")

# # pi = 3.14159
# # radius = 7
# # circumstance = 2 * pi * radius
# # print('Radius',radius)
# # print(f'circumtances: {circumstance:.2f}')

# # days = 5 
# # hours = days * 24 
# # minutes = hours * 60 
# # seconds = minutes * 60 
# # print('Days',days)
# # print('Hours',hours)
# # print('Minutes',minutes)
# # print('Seconds',seconds)

# # total_seconds = 150 
# # minutes = total_seconds // 60
# # seconds = total_seconds % 60
# # print('Total seconds',total_seconds)
# # print('Minutes',minutes)
# # print('Seconds',seconds)

# # number = 5 
# # square = number ** 2 
# # cube = number ** 3 
# # print(f'Number: {number}')
# # print(f'Square: {square}')
# # print(f'Cube: {cube}')

# # number = 144 
# # square_root = number ** 0.5
# # print(f'Number {number}')
# # print(f'Square Root {square_root}')

# # import math 
# # number = 144 
# # square_root = math.sqrt(number)
# # print(f"Square Root {square_root}")
# # print(f'Number',{number})


# # data types - type investigation
# print(type(412))
# print(type(3.13))
# print(type('hello'))
# print(type(True))
# print(type(None))
# isinstance(3.14,float)
# isinstance(int,object)
# # data types - type conversion
# print(int("42"))
# print(float('3.18'))
# print(str(42))
# print(bool(1))
# print(list('dec'))

# # variable assignment - basic 
# name = 'leo'
# age = 7
# height = 5.6
# is_cat = True 
# flaws = None
# print(f'my name : {name}\nmy age : {age}\nmy height : {height}\nmy cat : {is_cat}\nmy flaws : {flaws}')
# # variable assignment - parallel chained assignments 
# x, y = 10,20
# print(x,y)
# a = b = c = 0
# print(a,b,c)
# # variable assignment - augmented assignments 
# # counter += 1 
# # numbers += [4,5]
# # permissions |= write 

# # strings - creating strings 
# single = 'hello'
# print(single)
# double = 'world'
# print(double)
# multi = """Multiple
# line string"""
# greeting = 'me' + 'ow!' 
# repeat = 'meow ' * 3 
# print(repeat)
# length = len('nitesh khatri')
# print(length)
# print('a'.upper())
# print('A'.lower())
# print(" a ".strip())
# print("abc".replace('bc','gh'))
# print('a b'.split())
# print("-".join(['a','b']))

# name = 'test'
# age = 2 
# print(f'hello',{name})
# print(f'age',{age})
# print(f'hello, my name is {name} and my age is {age} years old')


# text = 'python'
# print(text[0]) # first
# print(text[-1]) # last
# print(text[1:4]) # slice
# print(text[:3]) # from start
# print(text[3:]) # to end
# print(text[::2]) # every 2nd
# print(text[::-1]) # reverse

# name = 'Aubrey'
# age = 2 
# print(f'hello, {name}')
# print(f'{name} is {age} years old')
# print(f"Debug" {age=})

# print('this is \tCool')

# name = "Rahul"
# age = 25
# salary = 35000

# print(f'Name: \t{name}')
# print(f'Age: \t{age}')
# print(f'Salary: \t{salary}')

# numbers & math - arithmetic operators
# print(10+3)
# print(10-3)
# print(10*3)
# print(10/3)
# print(10%3)
# print(2**3)

# USEFUL FUNCTIONS 
# print(abs(-5))
# print(round(3.7))
# print(round(3.14159,2))
# print(min(3,1,2))
# print(max(3,1,2))
# print(sum([1,2,3]))

# conditionals 
# if age < 13: 
#     category = 'child'
# elif age < 20:
#     category = 'teenager'
# else:
#     category = 'adult'
# print(category)

# comparison operators
# print(5 == 5)
# print(5 != 5)
# print(5 < 10)
# print(10 > 5)
# print(6 >= 5)
# print(6 <= 5)

# logical operators - driving and operator example (driving eligibility)
# age = 20
# has_license = True 
# if age >= 18 & has_license:
#     print('You can drive')
# else:
#     print('You cannot drive')

# logical operators - student passing marks 
# maths = 65
# english = 75 
# if maths >= 35 and english <= 35:
#     print('Student passed')
# else:
#     print('Student failed')

# logical operators - login validation 
# username = 'admin'
# password = 'admin@123'
# if username == 'admin' and password == 'admin@123':
#     print('login successful')
# else:
#     print('invalid credentials')

# logical operators -  number between 1 and 100
# number = 50
# if number >= 1 and number <= 100:
#     print('Valid number')
# else:
#     print('Invalid number')


# logical operators - weekend checking 'or' operators
# day = 'Sunday'
# if day == 'Saturday' and day == 'Sunday':
#     print('Enjoy your Weekend')
# else:
#     print('Not Enjoy your Weekend')

# logical operators - discount eligibility 
# age = 65
# is_member = False 
# if age >= 60 or is_member:
#     print('Discount avilable')
# else:
#     print("Discount isn't avilable")

# logical operators - payment method 
# payment = "UPI"
# if payment == 'UPI' and payment == 'Card':
#     print('payment method accepted')
# else:
#     print("payment method isn't accepted")

# logical operators - vowel checking 
# letter = 'a'
# if letter == 'a' or letter == 'e' or letter == 'i' or letter == 'o' or letter == 'u':
#     print('it is a vowel')
# else:
#     print('it is not a vowel')

# logical operators - not operator examples internet connection 
# is_connected = False 
# if not is_connected:
#     print('no internet connection')

# account status 
# is_active = False 
# if not is_active:
#     print('Account is inactive')

# logical operators - product availability 
# in_stock = False 
# if not in_stock:
#     print('Product is unavilable')

# combining and or and not 
# age = 20 
# has_ticket = True 
# is_blocked = False 
# if age >= 18 and has_ticket and not is_blocked:
#     print('You can enter the cinema')

# logical operators - free delivery
# is_weekend  = False 
# is_holiday = False 
# is_sick = False
# if not (is_weekend or is_holiday or is_sick):
#     print('Go to office')
# else:
#     print('Stay at home')

# loan eligibility 
# age = 28
# salary = 45000
# credit_score = 780
# has_pending_loan = False 
# if age >= 21 and salary >= 25000 and credit_score >= 700 and not has_pending_loan:
#     print('Loan approved')
# else:
#     print('Loan rejected')

