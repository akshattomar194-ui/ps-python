# Question 1 — E-Commerce Return System 📦
# Input:
# - Product category  : (electronics/clothing/food)
# - Days since purchase :
# - Product opened  : (yes/no)
# Conditions :
# - Electronics:
#     - ≤ 7 days:
#         - Opened no → Return Accepted
#         - Opened yes → Return Depends on Condition
#     - 7 days → Return Period Expired
# - Clothing:
#     - ≤ 15 days:
#         - Opened no → Return Accepted
#         - Opened yes → Return Accepted with Conditions
#     - 15 days → Return Period Expired
# - Food → Food Items Cannot Be Returned

# prod_cat=int(input("Press 1->Electronics , 2->Clothing , 3->Food:-"))
# if prod_cat==1:
#     print("You chose  the ELECTRONIC SECTION")
# elif prod_cat==2:
#     print("You chose the cloth section")
# elif prod_cat==3:
#     print("You chose the FOOD SECTION")
#     print("SORRY! FOOD ITEMS CANNOT BE RETURNED")
# else:
#     print("Enter the valid credentials")   
# days=int(input("Enter the number of days since purchased :-"))
# prod_opened=input("Enter in between (yes/no):-")
# if prod_cat==3:
#     print("Food Items Cannot Be Returned")
# elif prod_cat==1 :
#     print()
#     print("Welcome to the ELECTRONIC SECTION")
#     if days<=7:
#         if prod_opened=="no" or prod_opened=="NO":
#             print("Return accepted")
#         else:
#             print("Return depends on the condition")
#     else:
#         print("Return period expired")
# elif prod_cat==2:
#     print("Welcome you entered the CLOTHES SECTION")
#     print()
#     if days<=15:
#         if prod_opened=="no" or prod_opened=="NO":
#             print("Return accepted")
#         else:
#             print("Return accepted with conditions")
#     else:
#         print("Return period expired ")

# else:
#     print("Enter the valid crerdentials")
    
# Question 2 — Driving License Eligibility 🚗
# Input:
# - Age :
# - Learner license  : (yes/no)
# - Driving test passed : (yes/no)
# Conditions :
# - Age ≥ 18:
#     - Learner license yes:
#         - Test passed yes → License Approved
#         - Test passed no → Retake Driving Test
#     - Learner license no → Get Learner License First
# - Age < 18 → Not Eligible
# age=int(input("Enter the age:-"))
# learner_l=input("Enter in between (yes/YES/no/NO):-")
# driving_t=input("Enter in between (yes/YES/no/NO):-")
# if age>=18:
#     if learner_l=="yes" or learner_l=="YES":
#         if driving_t=="yes" or driving_t=="YES":
#             print("License Approoved")
#         else:
#             print("Retake driving Test")
#     elif learner_l=="no" or learner_l=="NO":
#         print("Get learner license first")
#     else:
#         print("Enter valid credentials")
# else:
#     print("Not eligible for license")

# Question 3 — Internet Plan Selection 
# Input:
# - Plan type :(basic/premium)
# - Data usage :
# - Auto-renewal : (yes/no)
# Conditions :
# - Basic:
#     - Usage ≤ 100 GB → ₹499
#     - Usage > 100 GB:
#         - Auto-renewal yes → ₹599
#         - No → Upgrade to Premium
# - Premium:
#     - Usage ≤ 300 GB:
#         - Auto-renewal yes → ₹799
#         - No → ₹849
#     - Usage > 300 GB → Premium Limit Exceeded

# plan=int(input("Enter the plan type 1->Basic , 2->Premium:-"))
# data=int(input("Enter the data used ="))
# auto=input("Enter auto renewal in between (yes/YES/no/NO)::- ")
# if plan==1:
#     print("You choose Basic Plan")
#     print()
#     if data<=100:
#         print("Rs.499")
#     elif data>=100:
#         if auto=="yes" or auto=="YES":
#             print("Rs.599")
#         elif auto=="no" or auto=="NO":
#             print("Upgrade to premium")
# elif plan==2:
#     print("You choose Premium Plan")
#     print()
#     if data<=300:
#         if auto=="yes" or auto=="YES":
#             print("Rs.799")
#         elif auto=="no" or auto=="NO":
#             print("Rs.849")
#     elif data>300:
#         print("Premium limit exceeded")
# else:
#     print("ENtre valid credentials")
  
# Question 4 — Restaurant Table Booking 🍽️
# Input:
# - Number of guests :
# - Table type : (normal/private)
# - Special occasion : (yes/no)
# Conditions :
# - Normal table:
#     - Guests ≤ 6 → Booking Available
#     - Guests > 6 → Choose Private Table
# - Private table:
#     - Guests ≤ 10:
#         - Special occasion yes → Private Table + Decoration
#         - No → Private Table Booked
#     - Guests > 10 → Maximum 10 Guests
# gno=int(input("Enter the number of guests="))
# t_type=input("Enter the table type in between (noramal/private)=")
# occ=input("Enter is  there any occasion in between (yes/YES/no/NO)=")
# if t_type=="normal":
#     if gno<=6:
#         print("Booking Available")
#     else:
#         print("Book Private Table")
# elif t_type=="private":
#     if gno<=10:
#         if occ=="yes" or occ=="YES": 
#             print("Private table + Decoration")
#         elif occ=="no" or occ=="NO":
#             print("Private table booked")
#     elif gno>10:
#         print("Maximum 10 guests")
# else:
#     print("Enter the valid credentials")Question 5 — Check Scholarship Eligibility 

# Question 5 — Check Scholarship Eligibility 
# Input:
# - Percentage :
# - Family income :
# - Sports achievement  : (yes/no)
# Conditions :
# - Percentage ≥ 80:
#     - Income ≤ ₹3 lakh → Full Scholarship
#     - Income > ₹3 lakh:
#         - Sports achievement yes → Partial Scholarship
#         - No → No Scholarship
# - Percentage 60–79:
#     - Sports achievement yes → Sports Scholarship
#     - No → Not Eligible
# - Percentage < 60 → Not Eligible
perc=int(input("Enter your percentage="))
fincome=int(input("Enter the family income="))
sp_ach=input("Enter any sports achievment in between (yes/YES/no/NO):-")
if perc>=80:
    if fincome<=300000:
        print("Full Scholarship")
    elif fincome>300000:
        if sp_ach=="yes" or sp_ach=="YES":
            print("Partial scholarship")
        elif sp_ach=="NO" or sp_ach=='no':
            print("No scholarship")
elif perc>60 and perc<79:
    if sp_ach=="yes" or sp_ach=="YES":
        print("Sports scholarship ")
    elif sp_ach=="no" or sp_ach=="NO":
        print("Not eligible")
else:
    print("Not eligible for scholarship")      