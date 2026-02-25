height=float(input("enter your height"))
weight=float(input("enter your weight"))
BMI=weight/height
if BMI <=30:
    print("obese")
elif BMI >=25.0:
    print("overweight")
elif BMI>=18.5:
    print("Normal")
else:
    print("underweight")