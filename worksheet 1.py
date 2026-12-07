a = 15 
b = 12 
  #c = 23.87
type(a)
type(b)
  #type(c)
print(type(a))
print(type(b))
  #print(type(c))
print(a + b)
#addition
print(a - b)
#sub
print(a * b)
#multiplication
print(a / b)
#division produces a float 
  #print (a / c)

 # type casting means converting a value from one dat atype to another 

# now to add new integer we want to use the value of the existing values
c = int(a/b)
print("c=",c)
print("type of c:",type(c))
# type casting 
c = float(c)

print("new value of c:", c, "\nnew type of c:", type(c))


# string is the value in () it ia text but call it string in our  world 
message = "The result of a divided by b is?"
#the text in "   " tells python the message is text  '''
print(message + " " + str(c)) # "" add a space between the text and value ;;; str(c) means putting integer c in ()to make it string 
#print(f" ")
c = int(c) 
print(c)

# using comparison operators  in this we compare the values and return true or flase and they are called Boolean  #
# 1. Check whether a is greater than b

# Compare whether a is greater than b.
print("Is a greater than b?", a > b)
# Expected output: Is a greater than b? True

# Compare whether a equals b.
print("Is a equal to b?", a == b)
# Expected output: Is a equal to b? False