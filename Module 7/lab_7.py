''' Write a Python program to update a value in a dictionary.'''
# Creating a dictionary
student = {
    "name": "Aryan",
    "age": 20,
    "course": "BBA",
    "marks": 85,
    "city": "Banglore"
}

print("Original Dictionary:")
print(student)

student["marks"] = 90
student["city"] = "Surat"

print("\nUpdated Dictionary:")
print(student)


''' Write a Python program to merge two lists into one dictionary using a loop'''

# Creating two lists
keys = ["name", "age", "city", "course"]
values = ["Aryan", 20, "Banglore", "BBA"]

my_dict = {}

for i in range(len(keys)):
    my_dict[keys[i]] = values[i]

print("Dictionary after merging lists:")
print(my_dict)