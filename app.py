# # convert weight to kg or lbs
# weight=int(input("enter your weight:"))
# unit=input("(L)lbs or (K)g:")
# if unit.upper()=="L":
#     converted=weight*0.45
#     print(f"you are {converted} kilograms")
# else:
#     converted = weight/0.45
#     print(f"you are {converted} pounds")
from itertools import product
from math import factorial

# guessing game
# secret_number=9
# guess_count=0
# guess_limit=3
#
# while guess_count<guess_limit:
#     guess = int(input("guess:"))
#     guess_count+=1
#     if guess==secret_number:
#         print("you won")
#         break
# else:
#         print("you loose")

# command=""
# started=False
# while True:
#     command=input("> ").lower()
#     if command=="start":
#         if started:
#             print("You have already started")
#         else:
#             started=True
#             print("the car has started")
#     elif command=="stop":
#         if not started:
#             print("Your car is already stopped")
#         else:
#             started=False
#             print("the car has stopped")
#     elif command=="help":
#         print("Start-To Start The Car")
#         print("Stop-To Stop The Car")
#         print("quit-To Exit ")
#     elif command=="quit":
#        break
#     else:
#         print("i don't understand.....")
#

# numbers=[4,2,4,2,2]
# for i in numbers:
#     output=''
#     for j in range(i):
#      output+='X'
#     print(output)

# ##lagrest number in list
# numbers=[2,4,6,8,10]
# max=numbers[0]
# for number in numbers:
#    if  number > max:
#        max=number
# print(max)

# #remove duplicates in the list
# numbers=[2,2,3,4,5,6,6]
# unique=[]
# for number in numbers:
#     if number not in unique:
#         unique.append(number)
# print(unique)

# #convert phone number into words
# ph_no=input("phone_no:")
# digits={
#     "1":"One",
#     "2":"Two",
#     "3":"Three",
#     "4":"Four",
#     "5":"Five",
#     "6":"Six",
#     "7":"Seven",
#     "8":"Eight",
#     "9":"Nine",
#     "10":"Ten",
# }
# output=""
# for ch in ph_no:
#     output+=digits.get(ch,"!")+" "
# print(output)

#emoji converter

# message=input(">")
# word=message.split(" ")
# emoji={
#     ":)":"😊",
#     ":(":"😒"
# }
# output=" "
# for word in word:
#     output+=emoji.get(word,word)+" "
# print(output)

# class Person:
#     def __init__(self, name):
#         self.name= name
#
#     def talk(self):
#         print(f"hello ,I am {self.name}")
#
#
# username = Person(name="John")
# print(username.name)
#
# bob=Person("Bob")
# bob.talk()

# from utils import find_max
#
# numbers = [1, 2, 3, 4, 5]
# maximum=find_max(numbers)
# print(maximum)
# import random
#
#
# class Dice:
#     def roll(self):
#         first=random.randint(1,6)
#         second=random.randint(1,6)
#         return first,second
#
#
# dice=Dice()
# print(Dice().roll())

##FIBONACCI SERIES using while
# num=int(input("num:"))
# first=0
# second=1
# count=1
# while count<=num:
#     if count==1:
#         print(first,end=" ")
#     elif count==2:
#         print(second,end=" ")
#     else:
#         next_term=first+second
#         print(next_term,end=" ")
#         first=second
#         second=next_term
#     count+=1

##fibonacci using for loop
# num = int(input("Enter number of terms: "))
#
# first = 0
# second = 1
#
# print("Fibonacci series:")
#
# for i in range(num):
#     print(first, end=" ")
#     next_term = first + second
#     first = second
#     second = next_term

#count digits in a number
# num=int(input("num:"))
# count=0
# while num>0:
#     num=num//10
#     count+=1
#
# print(count)

# Print pattern like this:
# num=[1,2,3,4]
# for i in num:
#     print('*'*i)

#sum of even digits in a number
# num=int(input("num:"))
# sum_even=0
# print("sum of even numbers:")
# for i in range(1,num+1):
#     if i % 2 == 0:
#         print(i,end=" ")
#         sum_even+=i
# print()
# print("sum of even numbers:",sum_even)

# Product of digits in a number
# num=int(input("Enter the number: "))
# product=1
# for i in str(num):
#     product*=int(i)

# print(f"The product of {num} is equal to {product}")

# Check if a number is Armstrong
# num=int(input("num:"))
# sum_cubes=0
# for i in str(num):
#      sum_cubes+=int(i)**3
#
# if sum_cubes==num:
#     print(f"{num}is a armstrong number")
# else:
#     print(f"{num} is not a armstrong number")

# Print all prime numbers from 1 to n
# num=int(input("num:"))
# print("Prime numbers :")
# for i in range(1,num+1):
#     if num%i==0:
#         print(i,end=" ")


# Print numbers in reverse order from n to 1
#
# num=int(input("num:"))
# print("Prime numbers :")
# for i in range(num,-1,-1):
#     print(i,end=" ")

#sum of odd number
# num=int(input("num:"))
# sum_num=0
# count=0
# i=1  #{{change i=2 for even numbers}}
#
# while count<num:
#     sum_num += i
#     i+=2
#     count+=1
#
# print("Sum of first", num, "odd numbers is:", sum_num,"and the count is",count)

#count digits in a number
# num=int(input("Enter a number: "))
# count=1
# while count<num:
#     num=num//10
#     count+=1
# print(f"count of numbers is {count}")

#palindrome
# num=int(input("Enter a number: "))
# original_num=num
# rev=0
# for i in str(num):
#     digit=num%10
#     rev=rev*10+digit
#     num=num//10
#
# if rev==original_num:
#     print("The  number is palindrome ",original_num)
# else:
#     print("The  number is not palindrome")

#factorial of n
# num=int(input("Enter a number: "))
# fact=1
# for i in range(1,num+1):
#     fact=fact*i
# print(fact)

#power of a number
# base=int(input("Enter the base number: "))
# exponent=int(input("Enter the exponent: "))
# result=1
#
# for i in range(exponent):
#     result*=base
#
# print(result)

#strong number#
# num=int(input("Enter a number: "))
# temp=num
# sum_fact=0
# while temp>0:
#     digit=temp%10
#     sum_fact+=factorial(digit)
#     temp=temp//10
#
# if sum_fact==num:
#     print(f"{num} is a strong number")
# else:
#     print(f"{num} is not a strong number")

#spy number
# num=int(input("number:"))
# temp=num
# sum_digits=0
# product_digits=1
# while temp>0:
#     digit=temp%10
#     sum_digits+=digit
#     product_digits*=digit
#     temp//=10
#
# if sum_digits==product_digits:
#    print(f"{num} is spy number")
# else:
#    print(f"{num} is not spy number")

#automorphic number
# num=int(input("Enter a number: "))
# sq=num*num
# if sq%10**len(str(sq))==0:
#     print(f"{num} is automorphic number")
# else:
#     print(f"{num} is not automorphic number")

#prime number 1 and N
# num=int(input("Enter a number: "))
# print("prime number:")
# for i in range(2,num+1):
#     is_prime=True
#     for j in range(2,i):
#         if i%j==0:
#             is_prime=False
#             break
#     if is_prime:
#         print(i, end=" ")

# num=int(input("enter a number:"))
# temp=num
#
# while temp>9:
#       sum_digits=0
#       while temp>0:
#           digit=temp%10
#           sum_digits+=digit
#           temp=temp//10
#
#       temp=sum_digits
# if temp ==1:
#     print(f"{num} is a magic number")
# else:
#     print(f"{num} is not a magic number")

# num=int(input("enter a number:"))
# temp=num
# sum_num=0
# for i in range(1,num-1):
#     if num%i==0:
#         sum_num+=i
# if num==sum_num:
#     print(f"{num} is a perfect number")
# else:
#     print(f"{num} is not a perfect number")





