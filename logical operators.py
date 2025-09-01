e=int(input("enter the you number need first: "))
f=int(input("enter the you number need second : "))
if e>f and e>0:
    print("e is greater than f")
else:
    print("f is greater than e")
a=int(input("enter the you number need first: "))
b=int(input("enter the you number need second : "))
c=int(input("enter the you number need third : "))
if a>b and a>c :
    print("a is greater than b and c")
elif b>a and b>c :
    print("b is greater than a and c")
elif c>a and c>b :
    print("c is greater than a and b")
else :
    print("all are equal")

a=int(input("enter the you number need first: "))
b=int(input("enter the you number need second : "))
c=int(input("enter the you number need third : "))
if a>0 or b>0 or c>0 :
    print("one number si greater than zero")
else :
    print("all are negative")
weight=float(input("enter the weight: "))
height=float(input("enter the height: "))
bmi=weight/((height/100)**2)
print("Your BMI is: ",bmi)
if bmi >=18.4:
    print("you are underweight")
elif bmi >= 24.9:
    print("you are healthy")
elif bmi >=29.9:
    print("you are overweight")
else:
    print("you are obese")
    
    
