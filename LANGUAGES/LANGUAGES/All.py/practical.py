print("Manya")#it prints the name

#name = "manya"
#inte9ger = 34
#deci_mal = 46.9
#condition = True
#convex = 8j
#print(name)
#print(type(name))
#print(type(inte9ger))
#print(type(deci_mal))
#print(type(condition))
#print(type(convex))



#import keyword
#keyword.kwlist
#print(keyword.kwlist)

#_1 = 12
#print(_1)
# print(float(_1))
#y = float(_1)
#print(type(y))#typecasting
#z = str(_1)
#print(type(z))
#r =bool(_1)
#print(type(r))
#k = complex(_1)
#print(type(k))
#print(complex(_1))

#h = 12+8j
#print(int(h))
#u = "hello"
#print(int(u))




#hello function
def hello():
    print('hello')

# hello()
# name11 = input("enter your name\n")
# print(name11)


a = ('hello my name is manya')
b = ("i love cats")
c = ('''i love cats
and dogs ''')
print(a)
print(b)
print(c)




#string is immutable but if still we want to change or edit it this is the way------
a = "python"
print(a.upper())
print(a.capitalize())
print(a.casefold())
b = "heLlo World"
print(b.title())#it makes both the h and w capital
print(b.capitalize())#it capitalizes only the first letter of complete word
c ="PyThon"
print(c.casefold())
print(c.lower())
print(b.split())
x = '         hello                 '
print(x.split())#split will form a list of the string
print(x.lstrip())#lstrip will remove the left side space only
print(x.rstrip())#rstrip will remove the right side space only
y = "I have a tea"
print(y.replace("tea","coffee"))
z = ['hello','world']
print(' '.join(z))
w = "hello kitty"
print(' '.join(w))
a = ["pyt" , "hon"]
print(a[0].capitalize()+a[1].capitalize())


word = "Hello"
new_word = "Y"+ word[1:]
print(new_word)

word = "Python"#+ve indexing is from  left to right
print(word[0])
print(word[2])
print(word[1])
word = "Python"#-ve indexing is from right to left
print(word[-1])
print(word[-2])
print(word[-3])

#slicing allows us to access a part substring of a string by specifying a start and end index
#syntax = string[start:end]
#start = included
#end = excluded
#EXAMPLE-------
word = "Python"
print(word[1:].capitalize())
print(word[2:].upper())
print(word[1:3].casefold())
print(word[:4])

#negative slicing
#EXAMPLE-------
word = "LearnPython"
print(word[:-1])
print(word[-10:-4])
print(word[-7:-1])
print(word[:-7])
print(word[-9:-5])
#start value left to right hi rakhna hai syntax same rahega 
print(word[:])

#slicing with step
word = "python programming"
print(word[2:14:3])
# syntax = word[start:end:steps]

print(word[-1:-12:-1])
#negative indexing ke karan slicing ke waqt word will traverse backword
print(word[-13:-19:-1])
print(len(word))
print(word.find('python'))
print(word.find('p'))
a = (word.find('p'))

print(word.find("p" , a+1))

#CONCATENATION-------
a = "Manya"
b = "Dubey"
print(a + " " + b)

#REPETITION----------
t = "hi"
print(t * 3)

text = "banana"
print(text.count(text))

a = "Hello world"
print(a.startswith("Hello"))
print(a.endswith("world"))
b = "abs89"
print(a.isalpha())
print(b.isalnum())

x = "5678433"
print(x.isdigit())




def greet():
    print("hello")
    greet()
    greet()
    
#function is a reusable block of code that performs a specific task

name = "manya"
def greet(name):
    print("Welcome", name)
    greet("Manan")
    greet("ali")


company = "Global tech"
def show_company():
    company = "Local tech"
    print(company)

print(company)




