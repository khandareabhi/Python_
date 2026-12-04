set={2,3,4,5,6,,89,7,8,9}

print(type(set)) # return type

print(set)

set.add(20)
set.add(100)
set.add(10)
set.add(90)
set.add(80)

set.remove(4)

print(set)   # cannot be accessed by index convert into the list then access by index

list=list(set)
print(list[2])
