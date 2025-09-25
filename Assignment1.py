# Task 1: Variable Declaration and Data Types
int_var = 331
float_var = 19.89
str_var = "Ravens"
bool_var = False

print(int_var, type(int_var))
print(float_var, type(float_var))
print(str_var, type(str_var))
print(bool_var, type(bool_var))

# Task 2: String Manipulation

sample_string = "Hello, Python!"
print(sample_string.lower()) # Convert to lowercase
print(sample_string.replace("Hello", "Hi")) # Replace part of the string
print(sample_string.split(",")) # Split into a list

# Task 3: Basic Operation
a, b = 15, 4
print(a + b, a - b, a * b, a / b, a % b, a ** b) # Arithmetic
print(a > b, a < b, a == b, a != b, a >= b, a <= b) # Comparison
print(a > 10 and b < 5, a < 10 or b > 5, not (a == b)) # Logical

# Task 4: Data Collections
my_list = [1, 2, 3, 4, 5]
my_dict = {"name": "Alice", "age": 25}
my_tuple = (10, 20, 30)

print(my_list[2]) # Access element from list
print(my_dict["name"]) # Access element from dictionary
print(my_tuple[1]) # Access element from tuple

# Task 5: Expression Combination
result = (int_var * float_var) / (a-b) + len(sample_string)
      print("Final result:", result)
      







       