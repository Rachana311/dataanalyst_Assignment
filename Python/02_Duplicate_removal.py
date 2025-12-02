string_s=input("Enter a string with duplicate characters: ")
unique_string=""

for i in string_s:
    if i not in unique_string:
        unique_string+=i 
print("unique characters string: ",unique_string)