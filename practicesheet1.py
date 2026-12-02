# #indexing and slicing
# Q1. Write a Python program to print the first character of the given string.
# Input: `word = "Python"`
# Output: `P`
# word="Python"
# print(word[0])


# Q2. Write a Python program to print the last three characters of the given string.
# Input: `word = "Computer"`
# Output: `ter`
# word="Computer"
# print(word[5:9])


# Q3. Write a Python program to reverse the given string using slicing.
# Input: `word = "Python"`
# Output: `nohtyP`
# word="Python"
# print(word[::-1])


# Q4. Write a Python program to print every second character of the string.
# Input: `word = "abcdef"`
# Output: `ace`
# word="abcdef"
# print(word[0:7:2])

# Q5. The numbers are given as strings. Convert them into integers and print their sum.
# Input: `a = "25"`, `b = "15"`
# Output: `40`
# a="25"
# b="15"
# c=int(a)
# d=int(b)
# print(c+d)

# Q6. The numbers are given as strings. Convert them into integers and find the remainder.
# Input: `a = "27"`, `b = "5"`
# Output: `2`
# a="27"
# b="5"
# c=int(a)
# d=int(b)
# print(c%d)

# Q7. Take a number as an input and print the cube of it.
# Input: `4`
# Output: `Cube = 64`
# a=int(input("Emter the number ="))
# print(a**3)

# Q8. Take three numbers as input and print their total and average.
# Input: `10, 20, 30`
# Output: `Total = 60, Average = 20.0`
# a=10
# b=20
# c=30
# avg=(a+b+c)/3
# print(avg)

# Q9. Take the price and discount percentage as input. Calculate the discount amount and final price.
# Input: `2000, 10`
# Output: `Discount = 200.0, Final Price = 1800.0`
# price=2000
# disc=price/10
# print(disc)
# finalp=price-disc
# print(finalp)

# Q10. Take the temperature in Celsius as input and convert it into Fahrenheit.
# Input: `25`
# Output: `Fahrenheit = 77.0`
# Hint: Formula `F = (C × 9/5) + 32`