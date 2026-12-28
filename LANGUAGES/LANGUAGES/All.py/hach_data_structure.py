# DICTIONARY


student={
    101:"alice",
    102:"bob",
    103:"charlie"}

print(student[101])
print(student[102])
print(student[103])




# insert
# add new key-value pair 
d = {}
d["name"]="rahul"
d["age"]=22
d["course"]="B-tech"
print(d)


# update
# modify the value of an existing key
d={"name":"rahul","age":22}
d["age"]=67
print(d)


# delete
# remove the key value pair
d={"name":"rahul","age":23,"course":"Btech"}
del d["age"]
print(d)


# search
print(d.get("course"))



print(d.keys())
print(d.values())
print(d.items())
print(d.pop("name"))
print(d.clear())




# example
student={
    "name":"Manya",
    "age":18,
    "course":"computer science",
    "grade":"A"
}

print(student["name"])
print(student.get("age"))


student["favourite_sub"]="Python"
print(student)

student["age"]=69
print(student)

print(student.keys())
print(student.values())
print(student.items())
print(len(student))

removed = student.pop("course")
print(removed)






# SETS

s={1,2,3,4}
k=set([1,2,3,4,5])
j=set()
# creates empty dictionary
a=set("helllo")
print(s)
print(k)
print(j)
print(a)






A={1,2,3}
B={3,4,5}

# union
print(A|B) # or A.union(B)
# intersection
print(A&B) # or A.intersection(B)
# difference
print(A-B) # or A.difference(B)
# symmetric difference
print(A^B) # or A.symmetric_difference(B)






# Hands-on

student = {"alice","bob","charlie","diana"}
new_student={"charlie","eve","frank"}
print(student)
print(new_student)


print(student.add("Eve"))
print(student.update(["grace","heidi"]))
print(student.remove("bob"))
print(student.discard("zoe"))



union_set = student|new_student
intersec_set = student&new_student
diff_set = student-new_student
symm_diff_set = student^new_student


print(union_set)
print(intersec_set)
print(diff_set)
print(symm_diff_set)