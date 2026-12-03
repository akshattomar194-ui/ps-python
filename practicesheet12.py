# Q1. Difference between Sum of Odd numbers and Sum of Even Numbers
# Take an integer N as input. Calculate the sum of even numbers and the sum of odd numbers from 1 to N, then find the difference between the two sums.
# Example:
# Input: 5
# Output: 3
# n=int(input("Enter the number:"))
# osum=0
# esum=0
# for i in range(1,n+1):
    
#     if i%2==0:
#         esum+=i
#     else:
#         osum+=i
# add=abs(esum-osum)
# print(add)

# Q2. Difference Between Largest and Smallest
# Take N numbers as input and calculate the difference between the largest and smallest number.
# Example:
# Input:
# 5
# 10
# 25
# 7
# 18
# 12
# Output:
# 22
# n=int(input("Enter the number range="))
# Large=0
# small=float("inf")
# for i in range(1,n+1):
#     a=int(input("Entre the number="))
#     if a>Large:
#         Large=a
#     elif a<small:
#         small=a
# differnce=Large-small
# print(Large,small)
# print(differnce)

# Q3. Find the Smallest Number
# Take N numbers as input and determine the smallest number among them.
# Example:
# Input:
# 5
# 18
# 7
# 25
# 3
# 12
# Output:
# 3
# n=int(input("Enter the number="))
# small=float("inf")
# for i in range(1,n+1):
#     a=int(input("Enter the possible candidates="))
#     if small>a:
#         small=a
# print(small)

# Q4. Count Numbers Having Digit 0
# Take N integers as input and count how many of them contain the digit 0.
# Example:
# Input:
# 5
# 10
# 25
# 30
# 17
# 40
# Output:
# 3
# n=int(input("ENter the range="))
# count=0
# for i in range(1,n+1):
#     a=int(input("Enter the candidates="))
#     for i in str(a):
#         if i=="0":
#             count+=1
# print(count)

# Q5. Count Numbers Ending with 5
# Take an integer N as input and count how many numbers from 1 to N end with the digit 5.
# Example:
# Input: 30
# Output: 3
# n=int(input("Enter the number range="))
# count=0
# for i in range(1,n+1):
#     if i%10==5:
#         count+=1
# print(count)

#     Q6. Check Equal First and Last Digit
# Take an integer N as input and check whether its first digit and last digit are the same.
# Example:
# Input: 12341
# Output: Same
# n=int(input("Enter the numebr="))
# s=str(n)
# if s[0]==s[-1]:
#     print("same")
# else:
#     print("not same")

# s=str(n)
# for i in s:
#     if s[0]==s[-1]:
#         print("Equal first and the last digit")
#         break
# else:
#     print("First and last digit are not equal")