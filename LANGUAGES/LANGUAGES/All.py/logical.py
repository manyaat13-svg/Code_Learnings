age = int(input("Enter your age:\n "))
status = int(input("Is your fees paid\n if yes enter 1\n if no enter 0:\n "))
if(age>17 and status==1):
    print("Eligible")
else:
    print("Not Eligible")    

