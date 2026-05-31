print("--Welcome to Grading system Programme--")

marks = int(input("Enter your marks: "))

#tricks 1
if(marks >= 90 and marks <= 100):
    print("A+")
elif(marks >= 80 and marks < 90):
    print("A")
elif(marks >= 70 and marks < 80):
    print("B")
elif(marks >= 40 and marks <70):
    print("Passed")
else:
    print("Fail")

#Tricks 2
if(90 <= marks <= 100):
    print("Brilliat! ")
elif(80 <= marks < 90):
    print("Good! ")
elif(70 >= marks <80):
    print("Not bad! ")
elif(40 >= marks < 70):
    print("Not bad! ")
else:
    print("Bad! ")

#nesting
if (marks > 80):
    if(marks >90):
        print("1st rank")
    else:
        print("2nd rank")
