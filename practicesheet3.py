# ## Q1. Positive or Negative
# Write a Python program to check whether a number is positive or negative.
# **Input:** `Enter number: 8`
# **Output:** `Positive`
# n=int(input("ENter the number="))
# if n>0:
#     print("Positive ")
# else:
#     print("Negative")

# ## Q2. Even or Odd
# Write a program to check whether a number is even or odd.
# **Input:** `Enter number: 15`
# **Output:** `Odd`
# n=int(input("Enter the number ="))
# if n%2==0:
#     print("Even number")
# else:
#     print("Odd number")

# ## Q3. Voting Eligibility
# Write a program to check whether a person is eligible to vote. Age should be 18 or above.
# **Input:** `Enter age: 20`
# **Output:** `Eligible to vote`
# age=int(input("Enter your age ="))
# if age >=18:
#     print("Eligible for voting")
# else:
#     print("Not eligible for voting  ")


# ## Q4. Greater Number
# Write a program to check which of two numbers is greater.
# **Output:** `25 is greater`
# n1=int(input("Enter the number one="))
# n2=int(input("Enter the number two="))
# if n1>n2:
#     print(f"{n1} is greatre ")
# else:
#     print(f"{n2} is greater")

# ## Q5. Pass or Fail
# Write a program to check whether a student has passed or failed. Passing marks are 40.
# **Input:** `Enter marks: 56`
# **Output:** `Pass`
# num=int(input("Enter the number:"))
# if num>40:
#     print("Passed")
# else:
#     print("Failed")

# ## Q6. Check Zero
# Write a program to check whether a number is zero or not.
# **Input:** `Enter number: 0`
# **Output:** `Number is zero`
# n=int(input("Enter the number ="))
# if n==0:
#     print("Zero")
# else:
#     print("Non zero")



# ## Q7. Divisible by 5
# Write a program to check whether a number is divisible by 5.
# **Input:** `Enter number: 25`
# **Output:** `Divisible by 5`
# num=int(input("Enter the number ="))
# if num%5==0:
#     print("The number is divisible by 5")
# else:
#     print("Number is not divisible by 5")


# ## Q8. Maximum of Two Numbers
# Write a program to print the maximum of two numbers.
# **Input:**
# **Output:** `Maximum = 72`
# a=int(input("Enter the number 1= "))
# b=int(input("Enter the number 2="))
# if a>b :
#     print(f"{a} is greater than {b}")
# else:
    # print(f"{b } is greater then {a}")

# ## Q9. Temperature Check
# Write a program to check whether the temperature is hot or not. Consider temperature above 30°C as hot.
# **Input:** `Enter temperature: 35`
# **Output:** `It is hot`
# temp=int(input("Enter the temprature ="))
# if temp>=30:
#     print("It is hot ")
# else:
#     print("It is not hot ")



# ## Q10. Password Check
# Write a program that checks whether the entered password is correct. Assume the correct password is `"python123"`.
# **Input:** `Enter password: python123`
# **Output:** `Correct Password`
p=input("Enter the passord=")
if p=="python123":
    print("Correct password")
else:
    print("Incorrect password")