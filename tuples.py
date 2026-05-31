tup = (2,1,3,5,1)
print(tup)
print(tup[1])

#tup[0] = 10 (assign new value is not valid for tuple)

tup1 = () #valid
tup2 = (1,) #comma is must for single element

a = tup.index(3) #return index of element
print(a)
b = tup.count(1) #retrun frequencies of element
print(b)
