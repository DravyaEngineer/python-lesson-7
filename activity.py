print("=== Welcome to Ride Builder! ===")
print("1: Bike, 2: Car")
choice=int(input("Pick on of the above "))
if choice==1:
    bike_type=int(input("1: Scooty, 2: Mountain Bike "))
    if bike_type== 1:
        print("You picked Scooty, Top speed : 80km/h, Best for city roads")
    else:
        print("You picked Mountain Bike, Top speed: 40km/h, Best for off-road ") 

elif choice==2:
    car_type=int(input("1: Sedan, 2: SUV "))
    if car_type==1:
        print("You picked Sedan, 5 passenger seats, best for family trips ")
    else:
        print("You picked SUV, 7 passenger seats, best for off-road adventure ")  

print("=== Your Costom Ride is Ready! ===")                  