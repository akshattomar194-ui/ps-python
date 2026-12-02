# Q1. Count Numbers Divisible by 3
# Take an integer N as input and count how many numbers from 1 to N are divisible by 3.
# Example:
# Input: 15
# Output: 5
# n=int(input("Enter the number="))
# count=0
# for i in range(1,n+1):
#     if n%i==0:
#         count+=1
#         print(i)
# print(count)

# Q2. Find the Largest Among N Numbers
# Take N numbers as input and determine the largest number among them.
# Example:
# Input:
# 5
# 10
# 25
# 7
# 18
# 12
# Output:
# 25
# n=int(input("Entre the number range= "))
# temp=0
# for i in range(n):
#     a=int(input("Enter the number="))
#     if a>temp:
#         temp=a
# print(temp)


# Q3.
# Take N numbers as input. Calculate their average.
# Example:
# Input:
# 5
# 10
# 20
# 30
# 40
# 50
# Output:
# 30.0
# n=int(input("Enter the total numbers of inputs:"))
# sum=0
# for i in range(n):
#     a=int(input("Enter your values:"))
#     sum+=a
# avg=sum/n
# print(avg)


# Q4. Check Perfect Number
# Take an integer N as input and check whether it is a perfect number.
# A perfect number is a number whose proper factors add up to the number itself.
# Example:
# Input: 6
# # Output: Perfect Number
# n=int(input("Enter the number="))
# sum=0
# for i in range(1,n):
#     if n%i==0:
#         sum+=i
# if  sum==n:
#     print("This is a perfect number")
# else:
#     print("This is not an perfect number")


# Q5. Print Numbers Divisible by 10
# Take an integer N as input and print all the numbers from 1 to N that are divisible by 10.
# Example:
# Input: 50
# Output:
# 10
# 20
# 30
# 40
# 50
# n=int(input("Enter the number="))
# for i in range(1,n+1):
#     if i%10==0:
#         print(i)
