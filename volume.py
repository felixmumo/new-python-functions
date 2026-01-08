# volume of a cylinder via a function
def calculate_volume(radius, height):
    pi = 3.14159
    return pi * (radius ** 2) * height  
# capture user input
radius = float(input("Enter the radius of the cylinder: "))
height = float(input("Enter the height of the cylinder: "))
# call the function
volume = calculate_volume(radius, height)
print(f"The volume of the cylinder is: {volume}")
