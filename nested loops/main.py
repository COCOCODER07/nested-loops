# Take input from user
string = input("Please enter a word of your choice:")

# Take input of a character
char = input("Please enter any letter mentioned in the word you typed:")
i = 0
count = 0

# While loop to find the occurence of the character
while (i < len(string)):
   if (string[i] == char):
      count = count + 1
   i = i + 1

# Display the result
print("The total number of times", char ,"has occure is ", count)

# Program to check prime number
lower = int(input("Please enter a lower range:"))
upper = int(input("Please enter an upper range:"))
print("Prime numbers between", lower ,"and", upper ,"are:")

# Iterate loop from lower to upper limit
for num in range(lower, upper + 1):
   # All prime numbers are greater than 1
   if num > 1:
      for i in range(2, num):
         if (num % i) == 0:
            break
      else:
         print(num)
    
    
