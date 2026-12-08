#  Task 1-2 Create a list of the courses

# so now courses is a lis storing various names in one variable
courses = [
    "Introduction to Programming",
    "Calculus I",
    "Data Structures and Algorithms",
    "Linear Algebra",
    "Physics I",
    "Cyber security",
    "Marketing principals",
    "Data stucture and algo",
    "Ict practicum"
]

# Printing the list.
print("Original list:")
print(courses) # will display the list i made no changes the raw list 

'''for course in courses:
    print(course) # this is for the displaying the list in which every course name start in new line '''

# task 3-4 use sorted() to alphabetically 

print("\nAlphabetical order using sorted:")
print(sorted(courses)) # sorted creates new list 

print("\nOriginal list is still:") #\n to break the line remember this mate 
print(courses)     # checking if the original list is still the same 

# task 5-6 use sorted() in reverse alphabetical order


print("\nReverse alphabetical order using sorted:")
print(sorted(courses, reverse=True))  # displays in reverse order by asking reverse=True


print("Original list is still:")
print(courses)   # checking the list

# tasks 7-8 in this we need to revese the original list 


courses.reverse()  # reserve the current order of the og list 

print("\nAfter the first reverse:")
print(courses)

# tasks 9-10 in this we need to reverse the list again 


courses.reverse()  # reverse the new alreay resevred list again to bring it back to original list 

print("\nAfter the second reverse to make it original list:")
print(courses)

# tasks 11-12 using the sort() alphabetically 

# Change the original list into alphabetical order.
courses.sort()    # unlike the sorted() we used sort() here which means sort() chnages the original list

print("\nAlphabetical order using sort:")
print(courses)   # so after this the og list will change and list will be sorted and stored in A to Z

# tasks 13-14 using same sort() to reverse alphabeticaly 
