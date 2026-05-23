#list 

# mylist1 = ['apple','banana','orange']
# mylist2 = ['10','20','30','40']
# mylist3 = ['apple','45','banana','50','orange','60']

# print(mylist1)
# print(mylist2)
# print(mylist3)

# print(len(mylist1))

# print(mylist3[5])

#print right to left
# print(mylist3[-2])

#slice

# print (f"slice:",{mylist3[2:]})

#jumping

# print(f"jmping: ", (mylist3[1::2]))

#changing 

# mylist3[2]= '46'
# print(mylist3)

#Changing multiple 

# mylist3[2:5] = "book","pencil","rubber"
# print (mylist3) 

#Add

# mylist3.append(100)
# print(mylist3)


#remove

# mylist3.remove(100)
# print(mylist3)

#reverse

# mylist3.reverse()
# print   (mylist3)

#sum / error

# mylist4 = ['50','60','70','80','90','100']


#multiple

# mylist4 = [50,60,70,80,90,100]

# a=1
# for i in range(6):
#     a =  a* mylist4[i]
#     i = i + 1
# print(a)  








#tuple

# tup = (1,2,3)
# print(type(tup))

#empty tuple

# tup = ()
# print(tup  )
# print(type(tup))

#Nested Tuples

# a = ("data,[1,2,3],(4,5,6)")
# print(a)

# manually change

# a= tuple((10,20,30))
# print(type(a))
# print(a)

#find

# a = (40,50,30,10,20,80,90)
# print(a[5])

#length find

# a = (40,50,30,10,20,80,90)
# print(len(a))

# negative indexing 

# a = (40,50,30,10,20,80,90)
# print(a[-5])

#slicing

# a = (40,50,30,10,20,80,90)
# print(a[2:7])

#Slicing with Jumping

# a = (40,50,30,10,20,80,90)
# print(a[2:7:2])

#Reverse

# a = (40,50,30,10,20,80,90)
# print(a[::-1])

#add

# a =(10,20,30,40,50)
# y= list(a)
# y.append("orange")
# b= tuple(y)

# print(type (b))
# print(b)

#Remove
# a =(10,20,30,40,50)
# y= list(a)
# y.remove(40)
# b = tuple(y)

# print(type (b))
# print(b)

#delete

# a =(10,20,30,40,50)
# del a
# print(a)

#loop

# a = ("a","b","c")
# for x in a:
#     print(x)

#join 2 tuple

# a = ("a","b","c")
# b = ("1","2","3")
# c = a+b
# print(c)

#multiply

# a = ("adf","cdf","aok")
# b =  3*a
# print   (b)

#error

# t=()
# i = 0
# while i<5:
#     a = int (input("Enter your value :"))
#     t = t+(a,)
#     i = i+1
#     print(t)