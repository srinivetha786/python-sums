birth_year=int(input("enter the last two digits of the birth year: "))
current_year=int(input("Enter the last two digits of the current year: "))

if birth_year>current_year:
    age=(current_year+100)-birth_year #(100-b)-c
else:
    age=current_year-birth_year
print(age)