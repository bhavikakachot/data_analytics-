print("write a program to calculate compund interest")
import math
p=int(input("enter principal amount:"))
n=int(input("enter number of years:"))
r=int(input("enter rate of interest:"))

simple_interest=p*n*r/100
print("paid a simple interest",simple_interest)

ci=p*math.pow((1+r/100),n)
print("paid a compound interest is:",ci)






