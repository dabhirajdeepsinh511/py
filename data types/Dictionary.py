# a = {
#     "id" : 1,
#     "name "  : "Rajdeepsinh",
#     "email " : "abc@gmail.com",
#     "age " : 24
# }

# print(a)

#condition check

# print   (a["email "],"",a["name "])

#Length

# print(len(a))



#nested dictionary 

# a = {
#     "id" : 1,
#     "name"  : "Rajdeepsinh",
#     "email" : "abc@gmail.com",
#     "age" : 24
#     # 'r'  : [1,2,3,4,5,6],
#     # 'b' : (2.5,6.5,7.8,9.5),
#     # 'c' : False
# }

# print(a)

# print(a.get("name"))

# print(a.keys())

# print(a.values())



#change values

# a["age"] = 28
# print(a)

#update values

# a.update({"gender": "male"})
# print(a)

# print(a)
# print(type(a))
# print(a["name"])


# a.clear()
# print(a)




#joint ddictionary


# dict1 = {1:10,2:20}
# dict2 = {3:30,4:40}
# dict3 = {5:50,6:60}
# dict4 ={}
# for d in (dict1,dict2,dict3) : dict4.update(d)

# print(dict4)


#sqrt

# d={}
# for x in range(1,16):
#     d[x] = x**2
#     print(d)



# a = {
#     "id" : 1,
#     "name"  : "Rajdeepsinh",
#     "email" : "abc@gmail.com",
#     "age" : 24
# }



# for value extrection

# for x in a:
#     print(a[x])



#for variable extrection

# for x in a:
#     print(x)



#for value and variable extrection

# for x,y in a.items():
#     print(x,y)


#Check Whether a given key already exists in a  dictionary

# dict = {1:10,2:20,3:30,4:40,5:50}

# def is_key_present (x):
#     if x in dict:
#         print("present")
#     else:
#         print("not present")
# is_key_present(45)
# is_key_present(5)


#sort


# d = {1:"raj", 5:"deep",3: "mihir",6:"jeet",2:"kishan", 4:"avinash"}
# a = sorted(d.values())
# print(a)


