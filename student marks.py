name = input("Enter the name : ")

mark1 = int(input("Enter tamil marks : "))
mark2 = int(input("Enter english marks : "))
mark3 = int(input("Enter maths marks : "))
mark4 = int(input("Enter science marks : "))
mark5 = int(input("Enter social marks : "))

total = mark1 + mark2 + mark3 + mark4 + mark5

average = total / 5

percentage = (total / 500) * 100

print("\n --- Students mark details ---")
print("Student name : ", name)
print("Total marks : ", total)
print("Average marks : ", average)
print("Percentage : ",percentage,"%")

if mark1 >= 35 and mark2 >= 35 and mark3 >=35 and mark4 >= 35 and mark5 >= 35 :
    print("Result : Pass")
else : 
    print("Result : Fail")