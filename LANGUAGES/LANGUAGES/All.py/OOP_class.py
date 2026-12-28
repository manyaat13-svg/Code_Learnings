class person:
    name = "manya"#|----------------|
    occupation = "student"#|--------|Default values
    networth = 40#|-----------------|
    def info(self):
        print(f"{self.name} is a {self.occupation}")
        print(f"{self.name} worth is {self.networth}")

a = person()#|-------|
b = person()#|-------|2 different objects
c = person()

print(a.name, a.occupation)
a.name = "Amaan"
a.occupation = "software developer"
b.name = "manya"
b.occupation = "HR"

a.info()#method jisper self call kiya jaa raha
b.info()#---------|||||||---------------------
c.info()#it will print the default values

# self mtlb voh obsject jisper yeh method call kiya ja raha hai
print()


# hands on
 
class laptop:
    brand = "Dell"
    ram = "8GB"
    color = "Black"
    price = "1 lakh"
    def info(self):
        print(f"{self.brand} consist of {self.ram} available in {self.color} and costs{self.price}")
             

HP = laptop()
Lenovo = laptop()
dell = laptop()

HP.brand = "HP"
HP.ram = "16GB"
HP.color = "silver"

Lenovo.brand = "Lenovo"
Lenovo.ram = "32GB"
Lenovo.color = "sky blue"

print(HP.brand,HP.ram,HP.color)
print(Lenovo.brand,Lenovo.ram,Lenovo.color)
print(dell.brand,dell.ram,dell.color,dell.price)

HP.info()
Lenovo.info()
dell.info()








