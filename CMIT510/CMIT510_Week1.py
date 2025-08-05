############################
# Ryan P. Gingery
# Dr. Kimberly Ford
# 06 July 2025
#
# Course: Week 1 Assignment - CMIT-510
#
# This program shows the basics for week 1.
# You will Create a number, string, and list variable.
# Then print all.
# Finally, loop through the list. The last loop matches.
#
#
############################
print("Welcome to the first program for the course.\n")
print("Create a list of names then search for a name to verify it is in the list.")

# Create a list to store the names
list_of_names = []

# Request user to input 5 names. Set limit to 5 so no more than 5 names can be added to the list
for i in range(5):
    name = input(f"Enter a name {i + 1}: ").title()
    list_of_names.append(name)

# Ask user for a name to search
search_name = input("What name do you want to search?\n").title()

#Set boolean to determine if value was found
found = False

# Loop through the list to find the name
#Find the name in the list
for name in list_of_names:
    if name == search_name:
        #Print message about finding
        print("Name Found!")
        #Set the boolean value to true since found
        found = True
        # Break out of loop once the name has been found
        break

#If found is never changed to true, the value was not found
#If name is not found in list when searched.
if not found:
    print("Name not found!")
