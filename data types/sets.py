# days = {"monday","tuesday","wednesday","thursday","friday","saturday","sunday"}
# print(days) 

#loop

# for i in days:
#     print(i)

#add data

# months = set(["jan","feb","mar","apr"])
# print("\n origional set....")
# print(months)

# print( "\n adding the new months to the sets...." )

# months.add("may")
# months.add ("june")

# print("\n after the update...")

# print(months)


#update the sets

# months = set(["jan","feb","mar","apr"])
# print("\n origional set....")
# print(months)

# print( "\n adding the new months to the sets...." )
# months.update(["may","jun","jul","aug"])
# print("\n modified set...")

# print(months)


#discard / remove

# months = set(["jan","feb","mar","apr"])
# print("\n origional set....")
# print(months)

# print( "\n adding the new months to the sets...." )
# months.remove("jan")
# print("\n moddified set....")
# print(months)






#### set operation ####



set1  = {"jan","feb","mar","apr"}
set2 = {"may","jun","jul","jan"}


# #union
# print(set1|set2)
# print(type(set1))

# print(set1.union(set2))



#intersection (common
# print(set1 & set2)

#only set1 data 
# print (set1 - set2)


#only set1 and set2 data (common not included)

# c= set1^set2
# print(c)

# c = set1.symmetric_difference(set2)
# print(c)


#condition check
# print(set1<set2)

# print("origional set...")
# print(set1)
# print(set2)

# print("\n maximum val")
# print(max(set1))
# print(max(set2))

# print("\nmin val...")
# print(min(set1))
# print(min(set2))


