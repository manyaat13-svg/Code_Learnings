t1=(1,2,3)
t2=('a','b','c')

fruits = ("apple","banana","cherry")
green, yellow, red= fruits
print(green)
print(yellow)
print(red)


fruit = ("apple","banana","cherry","strawberry","raspberry")
(green, yellow, *red)= fruit
print(green)
print(yellow)
print(red)


ticket = ("Avengers","A12",250)
snacks= tuple(["popcorn","coke"])
print(ticket[:2])
print(ticket[-1])
(movie,seat,price)= ticket
print(movie)
print(seat)
print(price)
# ticket[1]="B10"
new_ticket=(ticket[0],"B10",ticket[2])
print(new_ticket)


# hands on

records = ("Riya","Computer Science", 4)
(name,department,semester) = records
print(records[0])
print(records[2])
print(name)
print(department)
print(semester)

new_records = ("Riya","Artificial Intelligence",4)
print(new_records)


# Activity 7

students = [
 ["Alice", 85, 90],
 ["Bob", 78, 82],
 ["Charlie", 92, 88]
]
print(students)
print(students[1][0])
print(students[2][1])
students[0][2]=89
print(students[0])
students[1][1]=85
print(students)


# hands on (Nested Tuple)

courses = (("CS101","Python Programming", 4),("CS205","Data Structures",3))
print(courses)
print(courses[1][1])
(coursecode ,coursename ,coursecredit) = courses[0]
print(coursecode)
print(coursename)
print(coursecredit)



