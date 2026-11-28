# calculate all arithmetical expression via function

def add(a,b):
    a=int(input("enter a value:"))
    b=int(input("enter b value:"))
    c=a+b
    return c

def sub(a,b):
    a=int(input("enter a value:"))
    b=int(input("enter b value:"))
    c=a-b
    return c

def mul(a,b):
    a=int(input("enter a value:"))
    b=int(input("enter b value:"))
    c=a*b
    return c


def div(a,b):
    a=int(input("enter a value:"))
    b=int(input("enter b value:"))
    c=a/b
    return c

def mod(a,b):
    a=int(input("enter a value:"))
    b=int(input("enter b value:"))
    c=a%b
    return c

def si(p,n,r):
    p=int(input("enter principle amount:"))
    n=int(input("enter number of years:"))
    r=int(input("enter rate of interest:"))
    result=p*n*r
    return result

    
