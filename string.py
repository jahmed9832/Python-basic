str1 = "hello"
str2 = " world"
print(str1 + str2)#string add
str3 = str1 + str2

print(len(str3))#string length

ch = str1[0] #accessing index
print(ch)

#slicing(substring access)
print(str3[:5])
print(str3[6:])
print(str3[3:8])
print(str3[-5:-1]) #backward index count

#function
str = "i am a coder"

print(str.endswith("er")) #returns true if string ends with substring
print(str.capitalize())#capatilize 1st char
print(str.replace("coder","programmer")) #replace(old with new)
print(str.find("am")) #returns 1st index of 1st occurrer
print(str.count("a")) #counts substring

