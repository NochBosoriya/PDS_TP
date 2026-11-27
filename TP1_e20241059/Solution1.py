name = "Boeuk"
age = 21
major  = "Rapist"
gpa = 2.0
is_scholar = False

print("="*20)

print("Name \t:", name)
print("Age \t:", age)
print("Major \t:", major)
print("Gpa \t:", f"{gpa:.2f}")
print("Scholarship \t:", is_scholar)

print("="*20)

for value in (name,age,major,gpa,is_scholar):

    age = 20
    print("New age type \t:",type(age)) 