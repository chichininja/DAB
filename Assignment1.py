# Task 1: Variable Declaration and Data Types
int_var = 331 # declaration of an integer variable
float_var = 19.89 # declaration of a floating variable
str_var = "Ravens" # declaration of a string with value set to Ravens
bool_var1 = False # declaration of boolean variable with value set to False
bool_var2 = True # declaration of boolean variable with value set to True 
prime_five - {1,2,3,5,7} # declaration of a set
list_var = ["North Bergen", "Dundalk", "Curtis Bay", "Hampton", "Manalapan"] # declaration of cities lived in as a list


print(int_var, type(int_var))
print(float_var, type(float_var))
print(str_var, type(str_var))
print(bool_var1, type(bool_var1))
print(bool_var2, type(bool_var2))
print(prime_five, type(prime_five))
print(list_var, type(list_var))
print(list_var[4]) # printing 5th element from list for current location


# Task 2: String Manipulation

sample_string = "Hello, Python!"
print(sample_string.lower()) # Convert to lowercase
print(sample_string.upper()) # Convert to Uppercase
print(sample_string.title()) # Converts the first character of each word to uppercase
print(sample_string.replace("Hello", "Hi")) # Replace specified part of the string
print(sample_string.split(",")) # Split into a list

# Task 3: Basic Operation
a, b = 15, 4
print(a + b, a - b, a * b, a / b, a % b, a ** b) # Arithmetic
print(a > b, a < b, a == b, a != b, a >= b, a <= b) # Comparison
print(a > 10 and b < 5, a < 10 or b > 5, not (a == b)) # Logical

# Task 4: Data Collections
sample_list1 = [1, 2, 3, 4, 5]
sample_list2 = ["a", "b", "c", "d", "e"]
sample_dict = {"name": "Aaliya", "age": 7}
sample_tuple = (10, 20, 30)

print(sample_list1[2]) # Access 3rd element from list and print
print(sample_list2[0]) # Access 1st element from list and print
print(sample_dict["name"]) # Access name element from dictionary and print
print(sample_dict["age"]) # Access age element from dictionary and print
print(sample_tuple[0]) # Access 1st element from tuple and print
print(sample_tuple[1]) # Access 2nd element from tuple and print
print(sample_tuple[2]) # Access 3rd element from tuple and print

# Task 5: Expression Combination
result = (int_var * float_var) / (a-b) + len(sample_string) # declares result variable and assigns value using expression

print("Final result:", result)
      







       