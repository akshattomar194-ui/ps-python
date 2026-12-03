# Sum of the digits of the number 
# n=int(input("Enter the number="))
# total=0
# for i in str(n):
#     total+=int(i)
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
# for i in str(n):
#     if int(i)%2==0:
#         odd+=1
#     else:
#         even+=1
# print(f"even are {even } and odd are {odd}")

#print a reversed string 
# str=input("Enter the string=")
# for i in range(len(str)-1,-1,-1):
#     print(str[i])

#Print the numbers that have only 3 factors 
# n=int(input("enter the number range="))
# fact=0
# for i in range(1,n+1):
#     if n%i==0:
#         fact+=1

# if fact==3:
#     print("The number have three factors ")
    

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

#Find all the factors of  a number
# n=int(input("ENter the number="))
# for i in range(1,n+1):
#     if n%i==0:
#         print(i)

# #Factors of a number in range
# n=int(input("Enter the number ="))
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
#Or
n=5
# for i in range(n,-1/0/1,-1):
#     for j in range(n,n-i+1,-1):
#         print("*",end="")
#     print()

#Anagrams
#Pallindrome number
# n=(input("Enter the number="))
# s=str(n)
# if n==n[::-1]:
#     print("pal")
# else:
#     print("not")
# rev=""
# for i in range(len(s)-1,-1,-1):
#     rev+=s[i]
# if int(n)==int(rev):
#     print("palindrome")
# else:
#     print("not")


#Anagram
name1="eat"
name2="ate"
if (sorted(name1))==sorted(name2):
    print("yes")
else:
    print("no")
# dic={}
# for i in name1:
#     if i in dic:
#         dic[i]+=1
#     else:
#         dic[i]=1
# # print(dic)
# dic2={}
# for j in name2:
#     if j in dic2:
#         dic2[j]+=1
#     else:
#         dic2[j]=1
# print(dic2)
# for i in dic:
#     if i in dic2:
#        if dic[i]!=dic2[i]:
#            print("not")
#            break
# else:
#     print("yes")