
current_year = 2026   
birth_year = int(input("Enter your birth year: "))
age = current_year - birth_year
months = age * 12
days = age * 365          
hours = days * 24
minutes = hours * 60
years_to_100 = 100 - age

print("Current Age:", age)
print("Age in Months:", months)
print("Age in Days:", days)
print("Age in Hours:", hours)
print("Age in Minutes:", minutes)
print("Years to 100:", years_to_100)