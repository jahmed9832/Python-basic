#using list(array)
marks = [94.4,87.6,95.9,66.5,45.3]
print(marks)
print(len(marks)) #lentgth 
print(marks[0])
print(marks[1]) #accessing element

#slicing(sublist)
print(marks[1:3])
print(marks[-4:-1])
#string with int possible
student = ["junayed", 22,"chandpur",3.56]
print(student)
student[2] = "Chandpur Sadar" #changing value possible
print(student)

#Function of list
list = [2,3,1,4,5]
list.append(6)#add element in the last
print(list) 
list.reverse() #reverse list
print(list)
list.insert(3,7) #insert(index,value) at index
print(list)
list.sort() #sort in ascending order
print(list)
list.sort(reverse = True) #sort in descending order
print(list)
list.remove(4) #remove first occurance of element
print(list)
list.pop(3) #removes elemnt at index
print(list)
print(list.count(2)) #count frequency
list1 = list.copy() #copy list
print(list1)

#input 3 element and print their name
movies = []
movies.append(input("Enter 1st element: "))
movies.append(input("Enter 2nd elemnt: "))
movies.append(input("enter 3rd movie: "))
print(movies)

#check palindrome of elements
str = [1,2,5,7,4]
strrev = str.copy()
strrev.reverse()
if( str == strrev):
    print("Palindrome!!")
else:
    print("Not palindrome!!")

