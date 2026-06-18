print("Welcome to Arthurs GCSE Grade Calculator!")
name= input("What is your name?")
print("Hello", name, "let's calculate your GCSE grade!")
mark=int(input("Enter your mark: "))
if mark>=70:
    print("Grade 7+")
elif mark>=60:
    print("Grade 6")
elif mark>=50:
    print("Grade 5")
else:   print("Grade 4 or below")
print("Want to calculate another grade?")
response= input("Type yes or no:")
if response.lower() == "yes":
    mark=int(input("Enter your mark: "))
    if mark>=70:
        print("Grade 7+")
    elif mark>=60:
        print("Grade 6")
    elif mark>=50:
        print("Grade 5")
    else:   print("Grade 4 or below")
print("Thank you for using Arthurs GCSE Grade Calculator, goodbye!")