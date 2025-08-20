#Question 1--------> Use a list of dictionaries in a name and age ,lambda filter and map the adult names
#Here is the list of people in which it has name and age of each person,so each person is a dictionary
people = [
    {"name": "Vidhya" ,"age": 30}, # name is key and Vidhya is value
    {"name": "Veeru" , "age": 35},
    {"name": "Ganan" , "age": 4},
    {"name": "Rukmini", "age": 52}
]
#Filter people with age >= 18, so that it filter outs only the adults of 18 and above
adults = filter(lambda p: p["age"] >= 18,people) #lambda keyword is a function
#Extract only names using map
adult_names = list(map(lambda p: p["name"],adults))#lambda functions are frequently used as arguments like map()
#to print the adults name above 18years
print("Adults name:",adult_names)


#Question 2--------> Give a list of numbers,use the reduce function an dlambda exp to calculate the product of all the num in list

from functools import reduce #this is to import the reduce function from python functools module
#reduce function is a higher order function that applies a given function 

numbers = [5,6,7,8]#let us take a example of numbers
#reduce applies the lambda function cumulatively to the product of all numbers
product = reduce(lambda x, y : x * y,numbers)#5*6*7*8

print("Numbers:",numbers)# to print the numbers
print("Product:" , product)# to print the product


#Question 3-------> Squares of even numbers using list comprehension + lambda
#give the list of numbers as nums
nums = [1,2,3,4,5,6]
#lambda function to check even
is_even = lambda x: x % 2 == 0
#list comprehension with lambda
squares_of_even = [x** 2 for x in nums if is_even(x)]
#to print the squares of even numbers
print("Squares of even numbers:" , squares_of_even)


#Question 4----------> Lambda to check if string is a number
is_num = lambda s: s.replace('.','',1).isdigit()#lambda using str.isdigit() method

print(is_num("123"))# True (integer)
print(is_num("56.78"))#True (decimal)
print(is_num("Ganan"))# False , it is word



#Question 5---------> Extract year,month ,day from date time 

from datetime import datetime ##this is to import the datetime function from python datetime module
#current date and time
now = datetime.now()

#lambda to extract (year, month, day)
extract_date = lambda d: (d.year, d.month, d.day)

print("Today:", now) #to print the today
print("Extracted year,month, dAy:", extract_date(now)) #to print the extracted year,month,day)




#Question 6-------> Fibonacci series using lambda

#lambda returning another function to generate fibonacci
fibonacci = lambda n: reduce( #fibonacci is the series of numbers where each number is the sum of two preceeding ones
    lambda seq, _: seq + [seq[-1] + seq[-2]],
    range(n-2), #we need to generate the remaining(n-2) numbers,exactly it makes 8 iterations
    [0,1]#first two numbers are 0 and 1
)

print("Fibonacci (10 terms):",fibonacci(10)) #to print the fibonacci of 10 terms

