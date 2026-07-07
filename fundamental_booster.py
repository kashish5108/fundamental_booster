print("welcome to the interactive personal data collector")
print("this program collects your personal information")

name=input("enter name:")
age=int(input("enter age:"))
height=float(input("enter height:"))
fav=int(input("enter favorite number:"))

birth_year = 2026-age

print("\n-------user information------")
print("Name:",name,"(type:",type(name),",Memory address",id(name),")")
print("Age:",age,"(type:",type(age),",Memory address",id(age),")")
print("Height:",height,"(type:",type(height),",Memory address",id(height),")")
print("Favorite Number:",fav,"(type:",type(fav),",Memory address",id(fav),")")

print("\n your birth is approxmaitely :")
print(birth_year,"(based on your age of",age,")")

print("\nthankyou for using the personal data collector")