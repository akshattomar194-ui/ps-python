# #### Q1. Print Squares
# Take an integer N as input from the user and print the square of each number from 1 to N.
# Example:
# Input: 5
# Output:1 4 9 16 25
# n=int(input("Enter the number ="))
# for i in range(n):
#     print(i**2)

# #### Q2. Multiples of 5
# Take an integer N as input from the user and print all the numbers from 1 to N that are multiples of 5.
# Example:
# Input: 25
# Output:5 10 15 20 25
# for i in range(1,11):
#     print(5*i)

# #### Q3. Count Even Numbers
# Take an integer N as input from the user and count how many even numbers are present from 1 to N.
# Example:
# Input: 10
# Output:5
# n=int(input("Enter the number ="))
# even=0
# for i in range(1,n+1):
#     if i%2==0:
#         even+=1
# print(even)


# #### Q4. Sum of Even Numbers
# Take an integer N as input from the user and calculate the sum of all even numbers from 1 to N.
# Example:
# Input: 10
# Output:30
# n=int(input("Enter the number="))
# sum=0
# for i in range(1,n+1):
#     if i%2==0:
#         sum+=i
# print(sum)



# #### Q5. Reverse Counting with Even Numbers
# Take an integer N as input from the user and print all the even numbers from N to 1 in reverse order.
# Example:
# Input: 10
# Output:10 8 6 4 2
# n=int(input("Enter the class ="))
# for i in range(n,0,-1):
#     if i%2==0:
#         print(i)


# #### Q6.Count Positive Numbers
# Take N numbers as input and count how many of them are positive.
# Example:
# Input: 5
# Numbers: 4, -2, 7, -5, 9
# Output: 3
# n=int(input("Enter the number="))
# count=0
# for i in range(n):
#     a=int(input("Enter="))
#     if a<0:
#         count+=1
# print(count)
  


# #### Q7. Count Vowels
# Take a string as input and count the total number of vowels (a, e, i, o, u) in it.
# Example:
# Input: education
# Output: 5
# s=input("Enter the string =")
# count=0
# for i in s:
#     if i in "aAeEiIoOuU":
#         count+=1
# print(count)


# #### Q8. Count a Specific Character
# Take a string and a character as input. Count how many times that character appears in the string.
# Example:
# String: banana
# Character: a
# Output: 3
# s=input("Enter=")
# count=0
# for i in s:
#     if i =="a":
#         count+=1
# print(count)