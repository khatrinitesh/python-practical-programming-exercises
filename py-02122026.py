# Week 1 – Python fundamentals
# Day 1 – Variables, print and comments
# Topics: Variables, naming conventions, constants, print(), comments and formatted strings.
# Example 1 – Personal information
# name = 'rahul'
# age= 25
# city = 'mumbai'
# print(f'my name is {name} and I am {age} years old. I live in {city}')

# Example 2 – Formatted strings
# product = 'Laptop'
# price = 55000
# quantity = 2
# print(f'Product: {product}, Price: {price}, Quantity: {quantity}, Total Cost: {price * quantity}    ')

# Swapping variables 
# a= 10
# b=20
# a ,b=b,a
# print(f'after swapping: {a}, b after swapping: {b}')

# assignment - Print your personal information
# import email
# name = 'rahul sharma'
# age = 25 
# city = 'mumbai'
# email = 'xyz@gmail.com'
# print(f'my name is {name} and I am {age} years old. I live in {city}. My email is {email}')

# assignment - Print employee information
# employee_id = 101
# employee_name = 'John Doe'
# department = 'IT'
# designation = 'Software Engineer'
# salary = 350000
# print(f'Emoployee ID: {employee_id}, Name: {employee_name}, Department: {department}, Designation: {designation}, Salary: {salary}')

# assignmet - Store and display five product names
# product1 = 'laptop'
# product2 = 'mobile'
# product3 = 'keyboard' 
# product4 = 'mouse'
# product5 = 'monitor'
# print(f'Product 1: {product1}, Product 2: {product2}, Product 3: {product3}, Product 4: {product4}, Product 5: {product5}')

# assignment - Calculate the total price of three products
# product1_price = 1000 
# product2_price = 2000
# product3_price = 1500
# total_price = product1_price + product2_price + product3_price
# print("Product 1 price:",product1_price)
# print("Product 2 price:",product2_price)
# print("Product 3 price:",product3_price)
# print("Total price:",total_price)

# Swap two variables
# a=10
# b=20
# a,b=b,a
# print(f'after swapping: a={a}, b after swapping: {b}')

# assignment - Calculate the area of a rectangle
# length = 20
# width = 10
# areea = length * width 
# print('length',length)
# print('width',width)
# print('area of rectangle:',areea)

# assignnet - Calculate the perimeter of a square
# side = 15 
# perimeter = 4 * side 
# print('side:',side)
# print('perimeter:',perimeter)

# assignment - Display a student report card
# student_name = 'Rahul Sharma'
# roll_number = 101
# english = 85
# maths = 90 
# science = 80 
# hindi = 75 
# computer = 95
# total = english + maths + science + hindi + computer
# percentage = (total / 500) * 100
# print(f'Student Name: {student_name}')
# print(f'Roll Number: {roll_number}')
# print(f'English: {english}')
# print(f'Maths: {maths}')
# print(f'Science: {science}')
# print(f'Hindi: {hindi}')
# print(f'Computer: {computer}')
# print(f'Total: {total}')
# print(f'Percentage: {percentage:.2f}%')

# assignment - Calculate monthly and yearly salary
# employee_name = 'John Doe'
# basic_salary = 50000
# hra = 5000
# allowance = 2000
# deduction = 2000
# gross_salary = basic_salary + hra + allowance 
# monthly_salary = gross_salary - deduction
# yearly_salary = monthly_salary * 12
# print(f'Employee Name: {employee_name}')
# print(f'Basic Salary: {basic_salary}')
# print(f'HRA: {hra}')
# print(f'Allowance: {allowance}')
# print(f'Deduction: {deduction}')    
# print(f'Monthly Salary: {monthly_salary}')
# print(f'Yearly Salary: {yearly_salary}')    

# assignnent - generate a simple shopping bill 
# product1 = "Shirt"
# product2 = "Jeans"
# product3 = "Shoes"
# price1 = 1000
# price2 = 1500
# price3 = 2500
# qty1 = 2
# qty2 = 1
# qty3 = 1
# amt1 = price1 * qty1
# amt2 = price2 * qty2
# amt3 = price3 * qty3
# subtotal = amt1 + amt2 + amt3
# discount = subtotal * 10/100 
# total = subtotal - discount 
# gst = total * 18/100
# final_total = total + gst
# print(f'======shopping bill======')
# print(f'Amount 1: {amt1}')
# print(f'Amount 2: {amt2}')
# print(f'Amount 3: {amt3}')
# print(f'Subtotal: {subtotal}')
# print(f'Discount: {discount}')
# print(f'Total: {total}')
# print(f'GST: {gst}')
# print(f'Final Total: {final_total}')    

# Day 2 – Data types and type conversion
# Topics: int, float, str, bool, complex, None, type(), isinstance().
# name = 'amit'
# age = 25 
# is_active = True
# address = None 
# print(f'typeof(name): {type(name)}')
# print(f'typeof(age): {type(age)}')
# print(f'typeof(is_active): {type(is_active)}')
# print(f'typeof(address): {type(address)}')

# type conversion
# a = '100'
# b = '200'
# result = int(a) + int(b)
# print(result)

# type checking 
# value = 100
# print(isinstance(value, int))  # True
# a = "100"
# b = "200"
# print(f'{int(a) + int(b)}')  # Output: 300

# assignment - calcuate the average of five numbers 
# num1 = 100
# num2 = 200
# num3 = 300
# num4 = 400
# num5 = 500
# total = num1 + num2 + num3 + num4 + num5
# average = total /  5
# print(f'total: {total}')
# print(f'average: {average}')

# assignment - Convert Celsius into Fahrenheit
# celsius = 37
# fahrenheit = (celsius * 9 /5) * 100
# print(f'celsius : {celsius}')
# print(f'fahrenheit: {fahrenheit}')

# calcuate the area of circle 
# pi = 3.14159
# radius = 7 
# area = pi * radius ** 2 
# print('Radius:', radius)
# print(f'Area of circle: {area:2f}')

# calculate simple interest
# principal = 10000
# rate = 8
# time = 2 
# simple_interest = (principal * rate * time) / 100
# total_amt = principal + simple_interest
# print(f'principal amount rs: {principal}')
# print(f'rate: {rate}')
# print(f'time:{time}')
# print(f'simple interest:{simple_interest}')
# print(f'total amount:{total_amt}')

# assignment - convert hours into minutes and seconds
# hours = 5 
# minutes = hours * 60
# seconds = hours * 60 * 60
# print(f'Hours: {hours}')
# print(f'Minutes: {minutes}')
# print(f'Seconds: {seconds}')

# assignment - Calculate age using birth year
# name = 'sachin tendulkar'
# birth_year = 1973
# current_year = 2026 
# age = current_year - birth_year
# print(f'name: {name}\nbirthyear: {birth_year}\nage:{age}')

# assignment  - Generate a restaurant bill
# pizza_price = 250
# burger_price = 150
# cold_drink_price = 80
# pizza_qty = 2
# burger_qty = 3
# cold_drink_qty = 2  
# pizza_total = pizza_price * pizza_qty
# burger_total = burger_price * burger_qty
# cold_drink_total = cold_drink_price * cold_drink_qty
# subtotal = pizza_total + burger_total + cold_drink_total
# gst = subtotal * 5 / 100
# total = subtotal + gst 
# print(f'===================restaurant bill===================')
# print(f'pizza x (pizza_qty): Rs. {pizza_total}')
# print(f'burger x (burger_qty: Rs. {burger_total})')
# print(f'cold x (cold_qty: Rs. {cold_drink_total})')
# print(f'Subtotal: {subtotal:.2f}')
# print(f'GST (5%): Rs. {gst:2f}')
# print(f'Total amount: Rs. {total:.2f}')
# print('Thank you! Visit Again')

# assignment- Calculate a mobile recharge bill with tax
# customer_name = 'sachin'
# mobile_number = 9920777555
# recharger_amt = 299
# tax_rate = 18 
# tax = recharger_amt * tax_rate / 100
# total_amt = recharger_amt + tax 
# print(f'=============recharge bill=============')
# print(f'Customer Name: {customer_name}')
# print(f'Mobile number: {mobile_number}')
# print(f'Recharge amount: {recharger_amt:.2f}')
# print(f'Tax ({tax_rate}): {tax:.2f}')
# print(f'Total amount: {total_amt:.2f}')

# assignment - Calculate employee salary after a 15% increment
# employee_name = 'test'
# current_salary = 50000
# increment_rate = 15
# increment_amt = current_salary * increment_rate / 100 
# new_salary = current_salary + increment_amt
# yearly_salary = new_salary * 12 
# print(f'Employee name: {employee_name}')
# print(f'Increment Rate ({increment_rate}): {increment_rate}')
# print(f'Increment Amount: {increment_amt}')
# print(f'New Salary: {new_salary}')
# print(f'Yearly Salary: {yearly_salary}')

# assignment - Calculate profit and loss
# cost_price = 5000
# selling_price = 6500
# profit = selling_price - cost_price
# profit_percentage = profit / cost_price * 100
# print(f'Cost price: {cost_price}')
# print(f'Selling price: {selling_price}')
# print(f'Profit: {profit}')
# print(f'Profit percentage: {profit_percentage}')

# assignment - loss calculation 
# cost_price = 5000
# selling_price = 4000
# loss = cost_price - selling_price
# loss_percentage = loss / cost_price * 100
# print('Cost price:',cost_price)
# print('Selling price:',cost_price)
# print('Loss:',loss)
# print('Loss Percentage:',loss_percentage)

# assignment - generate a hotel room booking bill 
# customer_name = 'raj patel'
# hotel_name = 'grand palace'
# room_type = 'deluxe'
# room_price = 2500
# total_days = 3
# total_room = 2
# subtotal = room_price * total_days * total_room
# gst = subtotal * 12 / 100
# total_amt = subtotal * gst 
# print('====================hotel booking bill====================')
# print('hotel name: ',hotel_name)
# print('Customer name: ',customer_name)
# print('room type: ',room_type)
# print('room price: ',room_price)
# print('Total days: ',total_days)
# print('Total Room: ',total_room)

# assignment - Calculate the total cost of a movie ticket booking
# movie_name = 'sholay'
# ticket_price = 350
# total_tickets = 4
# booking_fee_per_ticket = 30 
# ticket_amt = ticket_price * total_tickets
# booking_fee = booking_fee_per_ticket * total_tickets
# total_amt = ticket_amt + booking_fee
# print(f'Movie name:',movie_name)
# print(f'Ticket price:',ticket_price)
# print(f'Total Tickets:',total_tickets)
# print(f'Booking fee per ticket ({booking_fee_per_ticket}):',booking_fee_per_ticket)
# print(f'Ticket amount:',ticket_amt)
# print(f'Booking fee',booking_fee)
# print(f'Total amount: Rs. {total_amt:.2f}')

# assignment - Convert kilometres into metres
# kilometres = 12.5 
# metres = kilometres * 1000
# centimetres = metres * 1000
# print(f'Kilometres: {kilometres}')
# print(f'Metres: {metres}')
# print(f'Centimetres: {centimetres}')

# assignment - Calculate the volume of a cube
# side = 5 
# volume = side ** 3 
# print('side:',side)
# print('volume of cube:',volume)

# assignment - Generate a student admission fee receipt
# student_name = 'rahul'
# student_id = 1001
# course = 'python development'

# admission_fee=5000
# tuition_fee=20000
# library_fee=1500
# exam_fee=2500
# computer_fee=3000

# total_fee = admission_fee + tuition_fee + library_fee + exam_fee + computer_fee
# discount = total_fee * 10 / 100
# final_fee = total_fee - discount 

# paid_amount = 20000
# pending_amount = final_fee - paid_amount
# print(f'Student Name: {student_name}')
# print(f'Student ID: {student_id}')
# print(f'Course: {course}')
# print(f'-------------------------')
# print(f'Admission fee: {admission_fee}')
# print(f'Tuition fee: {tuition_fee}')
# print(f'Library fee: {library_fee}')
# print(f'Exam fee: {exam_fee}')
# print(f'Computer fee: {computer_fee}')
# print(f'-------------------------')
# print(f'Total fee: {total_fee}')
# print(f'Discount: {discount}')
# print(f'final fee: {final_fee}')
# print(f'Paid amount: {paid_amount}')

# Day 3 – User input and output
# Topics: input(), formatted output, sep, end, numeric input.
# Example 1 – User registration
# name = input('enter name: ')
# email = input('enter email: ')
# age = input('enter age: ')
# print(f'welcome, {name}')
# print(f'Email: {email}')
# print(f'Age: {age}')

# Bill calculation
# price = int(input('enter price: '))
# quantity = int(input('enter quantity: '))
# total = price * quantity
# print(f'total: {total}')

# print formatting
# print('python','javascript','java',sep=" | ")
# print('hello',end=" ")
# print('world')

# print('apple','watermelon','pineapple',sep=' - ')
# print('hello',end=' ')
# print('world')


