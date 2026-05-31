#string
email = "jahmed9832@gmail.com"
print("My email is=",email)
#integers
age = 22
print(f"My age is {age}")
#float
cgpa = 3.69
print(f"my CGPA is {cgpa:.1f}")
#bool 
is_student = False
if is_student:
    print("You are a student")
else:
    print("You are not a student")

#type conversion
a = 2
b = 2.153
sum = a + b #automatically converts a into float value
print(type(sum)) # type becomes float
print(f"{sum:.3f}")

#type casting 
a = "2"
b = 3
sum = int(a) + b
print(f"{sum:.1f}")

a = 3.14 
a = str(a)
print(type(a)) #string