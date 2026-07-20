from utilities.calculator import add as add_def, subtract as subtract_def, multiply as multiply_def, divide as divide_def
from utilities.stringops import reverse_string, capitalize_string, lowercase_string, uppercase_string

print("\nUsing calculator.py functions:")
print("Addition:", add_def(9, 7))
print("Subtraction:", subtract_def(9, 7))
print("Multiplication:", multiply_def(9, 7))
print("Division:", divide_def(9, 7))


sample_string = "Hello, World!"
print("\nUsing string_ops.py functions:")
print("Original:", sample_string)
print("Reversed:", reverse_string(sample_string))
print("Capitalized:", capitalize_string(sample_string))
print("Lowercase:", lowercase_string(sample_string))
print("Uppercase:", uppercase_string(sample_string))