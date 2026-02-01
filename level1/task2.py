#Task: Temperature Conversion

def fahrenheit_to_celcius(t):
    c=(t-32)*5/9
    print("Temperature in celsius:",c)  

def celcius_to_fahrenheit(t):
    f= (t*9/5)+32
    print("Temperature in fahrenheit:",f)    
    


temp = float(input("enter the temperature:"))
unit=input("enter the unit c/f:")

if unit=='c' or unit=='C':

   celcius_to_fahrenheit(temp)

else:
    fahrenheit_to_celcius(temp)
   