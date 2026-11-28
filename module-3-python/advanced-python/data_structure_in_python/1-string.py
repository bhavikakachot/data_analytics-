# String is a part of data structures.
# String is used to store textual data.
# String is stored in single quotes (' ') or double quotes (" ").
# String is also defined using triple quotes (''' ''' or """ """).
# String is defined as str data type.
# String is also defined using str() constructor.
# String can store alphabets, numbers, spaces and special characters.
# String is an immutable data type (cannot be changed directly).
# String supports indexing (positive and negative).
# String supports slicing to access a part of a string.
# String supports duplicate characters.
# String supports concatenation (+) and repetition (*) operators.
# String provides built-in methods like upper(), lower(), title(), strip(), replace(), split() etc.
# String data type can be checked using type() method.


name="bhavika"
city="jnd"
print(name)
print(city)

# single quote and double quote
name='bhavika'
name2="bhavika"
print(name)
print(name2)

#multiline string
message=""" hello
i am 
bhavika"""
print(message)

# string indexing
name="bhavika"
print(name[0])

#negative indexing
print(name[-1])

#string slicing
name="bhavika"
print(name[0:3])

# string negative slicing
name="bhavika"
print(name[-3:])

#string length(len())
name="bhavika"
print(len(name))

#string concatination
fname="bhavika"
lname="kachot"
print(fname+ "" +lname)

#sting repetation
meassage="hi"
print(message*3)

# upper()
name="bhavika"
print(name.upper())

# lower()
name="BHAVIKA"
print(name.lower())

# strip()
name=" bhavika "
print(name.strip())

# left strip()
name=" bhavika "
print(name.strip())

# right strip()
name=" bhavika "
print(name.strip())

# replace()
name="bhavika"
print(name.repalace("bhavika","bhumika"))

# split()
name="bhavika kachot"
print(name.split())
print(name.split("-")) # with separator

# join()
names=["bhavika","bhumika","kajal"]
print("-".join(name))

#find()
name="bhavika"
print(name.find("b"))

#count()
name="bhavika"
print(name.count("a"))

# startswith()
email="bhavika@gmail.com"
print(email.startswith("bhavika"))

# endswith()
email="bhavika@gmail.com"
print(email.endswith("com"))

# in operator
email="bhavika@gmail.com"
print("gmail" in email)

# sring formating
name="bhavika"
print(f"my name is{name}")

# isdigit()
name="123"
print(name.isdigit())

# is alpha()
name="bhavika"
print(name.isalpha())

#is alnum()
name="bhavika123"
print(name.isalnum())

# remove extra spaces from name and covert name into lowercase
name=" bhavika "
name=name.strip().lower()
print(name)

# get username form this email:bhavika@gmail.com
email="bhavika@gmail.com"
username=email.split("@")[0]
print(username)








