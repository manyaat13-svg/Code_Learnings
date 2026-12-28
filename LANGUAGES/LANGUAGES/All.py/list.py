a = [10,20,30,40,50]
print(a[1:4])
print(a[4])
a[1:4]=[7,8,9]
print(a)


a[::2]=7,8,9
print(a)

a.append(6)
print(a)

a.insert(2,60)
print(a)

a.extend([34,56,89])
print(a)

a.pop(4)
print(a)

a.remove(6)
print(a)

a.sort() 
print(a)
print(a.sort(reverse=2))#this is for descending
# list.sort() arranges the elements of list in ascending order

a.reverse()
print(a)

print(a.count(7))


b = [1,"2",3,"4",4]
print(b.count("4"))
print(b.count(4))

#HANDS ONN
s = ["Milk","Bread","Eggs"]
s.append("butter")
s.insert(1,"Rice")
s.extend(["Bread","Biscuits"])
s.remove("Bread")
print(s[:3])
s.sort()
s.reverse()
print(s)

d = ["Alice","Bob","Charlie","David","Alice"]
d[2]="chris"
# d.remove("Charlie")
# d.insert(2,"Chris")
print(d.count("Alice"))
d.pop(4)
print(d)
d.pop(1)
print(d)
del(d[0])
print(d)
d.clear()
print(d)


p=["laptop","mouse","laptop","keyboard"]
p.append("headphones")
p[1]="webcam"
print(p.count("laptop"))
p.remove("laptop")
print(p)
p.pop(3)
p.sort()
p.reverse()
print(p)


# activity
b = ["Book", "Pen", "Bottle"]
print("Initial bag contains :", b)
b.append("Lunch Box")
print("After appending:", b)
b[1] = "Notebook"
print("After inserting at index 1:",b)
b.pop()
print("After popping last element :",b)
print("First item:", b[0])
print("Last item:", b[-1])


l=[]
for i in range(0,10):
    if i%2!=0:
        l.append(i)
print(l)


table=[num for num in range(1,11)]
# newlist = [expression for item in iterable if condition == true]
# syntax for list comprehension
num = [1,2,3,4,5,6,7,8]
even = [x for x in num if x%2==0]
print(even)


marks = [35,78,93,48,65,81]
bonus = [i+5 for i in marks]
print(bonus)
grades = ["A" if i>=80 else "B" for i in marks]
print(grades)
Passed=[i for i in marks if i>=50]
print(Passed)
status=["Pass" if i>=50 else "Fail" for i in marks]
print(status)



list = [120,250,80,450,300]
new_list=[x+20 for x in list]
print(new_list)
status_list=["Expensive" if x>=300 else "Affordable" for x in list]
print(status_list)
prices_list=[i for i in list if i>=200 ]
print(prices_list)


# nested lists
matrix = [[10,20,30],[40,50,60],[70,80,90]]
matrix[2].append(100)
print(matrix)

matrix[1][1]=10
print(matrix)

# hands on
patient = [["rahul","anita"],["kiran","sneha"]]
print(patient[1][1])

patient[0][1]=("priya")
print(patient)


# copying lists
lst=[1,2,3,4]
lit=lst
lit[0]=50
print(lst)
print(lit)

# shalow copy
list_2=lst.copy()
list_2[0]=20
print(lst)
print(list_2)


# deep copy
import copy
list=[[1,2],[3,4]]
list_3=copy.deepcopy(list)
list_3[1][1]=6
print(list)
print(list_3)
list_3[1].append(50)
print(list_3)


# hands on
import copy
l1=[["laptop","monitor"],"available"]
l3=l1
l3[1]="keyboard"
print(l3)

l2=l1.copy()
l2[1] = "mouse"
print(l2)
deep1 = copy.deepcopy(l1)
deep1[1]="monitor"
print(deep1)



import copy
original = [["Apple", "Banana"], "Mango"]
# Assignment
assigned = original
# Shallow Copy
shallow = original.copy()
# Deep Copy
deep = copy.deepcopy(original)
# Make Changes
assigned[0].append("Orange")
assigned[1] = "Grapes"
shallow[0].append("Kiwi")
shallow[1] = "Pineapple"
deep[0].append("Cherry")
deep[1] = "Watermelon"
print("Original :", original)
print("Assigned :", assigned)
print("Shallow :", shallow)
print("Deep :", deep)



h = [n*n for n in [1,2,3,4,5,6,7,8] if n%2==0]
print(h)

