#Sum of the digits of the number 
# n=int(input("Enter the number="))
# total=0
# for i in range(1,n+1):
#     total+=i
# print(total)


#Print prime numbers from 1 to n 
# n=int(input("Enter the number="))
# for i in range(2,n+1):
#     for j in range(2,i//2+1):
#         if i%j==0:
#             break
#     else:
#         print(i)
      
#Count uppercase and lower case letter 
# str=input("Enter the string=")
# s=str.split
# upp=0
# low=0
# for i in str:
#     if i.isupper():
#         upp+=1
#     else:
#         low+=1
# print(f"The total uppercase letters are {upp} and lower case letter are {low}")

#Count evan and odd digits
# n=int(input("Enter the number="))
# odd=0
# even=0
# for i in range(1,n+1):
#     if i%2==0:
#         odd+=1
#     else:
#         even+=1
# print(f"even are{even } and odd are{odd}")

#print a reversed string 
# str=input("Enter the string=")
# for i in (-1,len(str),-1):
#     print(str[i])

#Print the numbers that have only 3 factors 
# n=int(input("enter the number range="))
# fact=0
# for i in range(1,n+1):
#     if n%i==0:
#         fact+=1

#     if fact==3:
#         print("The number have three factors ")
#         break
# else:
#     print("The number does not have three factors")
        
#Armstrong number-  the number whose digits  individual cubes couuld add upto the number 
# n=int(input("Enter the number="))
# sum=0
# for i in str(n):
#     if len(str(n))==3:
#         sum=sum+(int(i)**3)
#     elif len(str(n))==4:
#         sum=sum+(int(i)**4)
# if sum==n:
#     print("This is an armstrong number")
# else:
#     print("It is not an armstrong number")

#Find all the factors of  a numbe r
# n=int(input("ENter the number="))
# for i in range(1,n+1):
#     if n%i==0:
#         print(i)

# #Factors of a number in range
# n=int(input("ENter the number="))
# a=int(input("Enter the range ="))
# for i in range(1,a+1):
#     if n%i==0:
#         print(i)


# #Print all the perfect squares of the numbers in range
# n=int(input("Enter the number ="))
# for i in range(1,n+1):
#     i=i**2
#     if i < n or  i==n:
#         print(i)

 

#Character count in string
# str=input("Enter the string=")
# count=0
# for i in str:
#     count+=1
# print(count)

# Largest digit in a number
# n=int(input("ENter the  number="))
# temp=0
# for i in str(n):
#     if temp<int(i):
#         temp=int(i)
# print(temp)

#Number triangle (Right angled)
1
12
123
1234
# for i in range(1,5):
#     for j in range(1,i+1):
#         print(j,end="")
#     print()


#Right angledd star triangle
# *
# **
# ***
# ****
# for i in range(1,5):
#     for j in range(1,i+1):
#         print("*",end="")
#     print()


#Inverted triangle pattern
# ****
# ***
# **
# *
# for i in range(4,0,-1):
#     for j in range(i):
#         print("*",end="")
#     print()

#Anagrams
#Pallindrome number