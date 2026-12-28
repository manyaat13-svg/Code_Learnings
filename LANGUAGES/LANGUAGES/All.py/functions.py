def display_workshop(workshopname , instructor ,venue= "auditorium"):
    print("workshop name: " + workshopname +" instructor name :" + instructor + " " + venue)
    # print(instructor)

display_workshop("python" , "Amaan")

count=0
def increment():
    global count
    count += 1 #modifies global variable

increment()
print(count)



def calculate_area(length,width):
    area = length*width
    return area

l = 12
w = 89
rect_area = calculate_area(l,w)

print(rect_area)



x = 10
def show():
    global x
    x=20
    print("Inside function, x=", x)

show()
print("Outside function,x =",x)


def calculate_distance(speed:float,travelTime:int):
    dist=speed//travelTime
    print(dist)

calculate_distance(72.5,3)



x = 100
def outer():
    x=50
    def inner():
        x=20
        print("value of x:",x)
    inner()
outer()