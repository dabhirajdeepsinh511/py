# name=input("enter your name:")
# rollno=int(input("enter your rollno:"))
# currentclass=int(input("enter in which class you study:"))


# rollnumber=int(input("enter your rollnumber"))

# if (rollno==rollnumber):
#     ch = int(input("enter choice \n 1.view your details \n 2.generate your result.\n"))


#     match ch:
#      case 1:
#         print("your name:",name)
#         print("your rollno:",rollno)
#         print("your class",currentclass)    

#      case 2:
        
#         computer=int(input("enter your marks for computer:"))
#         maths=int(input("enter your marks for maths:"))
#         chemestry=int(input("enter your marks for chemestry:"))
#         physics=int(input("enter your marks for physics:"))
#         english=int(input("enter your marks for english:"))



#         total=computer+maths+chemestry+physics+english


#         perc=(total*100)/500
        
#         average=total/5



#         if average>=90 and average<=100:

#          print(f"total={total} perc={perc}\n Grade=A \n congrates! you have cleared the test, ")


#         elif average>=80 and average<90:

#          print(f"total={total} perc={perc}\n Grade=B \n congrates! you have cleared the test, ")



#         elif average>=70 and average<80:
#          print(f"total={total} perc={perc}\n Grade=C \n congrates! you have cleared the test, ")
         
#         elif average>=60 and average<70:
#          print(f"total={total} perc={perc}\n Grade=D \n congrates! you have cleared the test, ")

         
#         elif average>=30 and average <=35:
#            print(" sorry your fail !!! try again...")
#         else:
#            print("invalid input")   
# else:
#     print(f"sorry you enter wrong roll number")


#bank

# a = str(input ("enter your name :"))
# b = str(input ("enter your bank a/c no.: "))
# c = int(input ("input your amount: "))

# d = input("Enter your A/c no.: ")

# if (b==d):
#     print("you login successfully",a.upper())

#     e = int(input(("1. View your bank statment \n2. Download Bank statment \n3. deposit Amount \n4. withdraw Amount")))

#     match(e):
#          case 1:
#            print("Your bank details: ")
#            print(f"your name:{a}")
#            print(f"Your Account no.:{b}")
#            print(f"your Available Balance :{c}")

#          case 2:
#            print("processing...")

#          case 3:
#             r =  int(input("enter your amount : "))
#             print (f'your amount successfully deposited :{r}')
#             print (f'your total amount is :{c + r}')
#          case 4:
#           l = int(input("enter withdrawal Amount: "))
#           print(f'Your amount is sucsessfully withdrawan :{l}')
#           print(f'your available balance: {c-l}')
# else:
#     print("invalid bank account number")

#login

# a = (input("please enter your email id: "))
# b = str(input ("please Enter your Password :"))

# c = str(input("Re-enter your password :"))

# if(b==c):
#     print("your login successfully completed")

#     d = int(input("1. change password \n2. change mobile no."))
        
#     match( d):
#         case 1:
#             e = (input("Enter your current Password :"))
#             f = input("Enter your New Password: ")
#             if(f!=e):
#                 print(f"your password successfully updated {e} to {f}")
#             else:
#                 print("password is same please use another one")
#         case 2:
#             g = input("enter your number : ")
#             h = input("enter your new number: ")
#             if(h!=g):
#                 print(f"your mobile number successfully updated {g} to {h}")
#             else:
#                 print("Number is same please use another one")
# else:
#     print("you entered wrong password")

#num check

# num = int(input("Enter your Amoount: "))

# match num:
#     case num if num>0: 
#         print ("positive Value")
#     case num if num<0:
#         print("Negetive Value")
#     case _:
#         print("Value is Zero")


# fa = int(input("Enter your Value between 1 to 10: "))

# match a:
#     case 1 | 2 :
#         print("your value is 1 or 2")
#     case 3 | 4 :
#         print("Your value is 3 or 4")
#     case 5 | 6 :
#         print("your value is 5 or 6")
#     case 7 | 8 :
#         print("your value is 7 or 8")
#     case 9 | 10 :
#         print("your Value is 9 or 10")
#     case _:
#         print("choose value betweeen 1 to 10")