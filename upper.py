# Create class
class IOString():

    # Constructor to set default value
    def __init__(self):
        self.str1 = ""

    # Function to get input from the user
    def get_String(self):
        self.str1 = input("Enter any String: ")

    # Fiunction to print the value in upper case
    def print_String(self):
        print("Resukt of this in capital letters is: ", self.str1.upper())

# Object creation
str1 = IOString()

# Call functions
str1.get_String()
str1.print_String()