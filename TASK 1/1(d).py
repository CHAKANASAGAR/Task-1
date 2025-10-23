import math
def calculate_distance( x1,y1,x2,y2 ):
    distance = math.sqrt((x2-x1)**2+(y2-y1)**2)
    return distance
x_ram = float(input("Enter the x coordinate of ram:"))
y_ram = float(input("Enter the y coordinate of ram:"))
x_sita = float(input("Enter the x coordinate of sita"))
y_sita = float(input("Enter the y coordinate of sita:"))
distance_between_them = calculate_distance(x_ram,y_ram, x_sita,y_sita )
print(f"The distance between ram and sita is :{distance_between_them:2f}")
