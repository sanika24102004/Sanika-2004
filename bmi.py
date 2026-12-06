# BMI Calculator

print("=== BMI Calculator ===")
print("Tuza BMI kadhaycha ahe")

weight = float(input("Tuza weight tak (kg madhe): "))
height = float(input("Tuzi height tak (meter madhe, udaharan: 1.60): "))

bmi = weight / (height * height)

print(f"\nTuza BMI ahe: {bmi:.2f}")

if bmi < 18.5:
    print("Result: Tu Underweight ahes")
elif bmi < 25:
    print("Result: Tu Normal ahes. Ekdum perfect!")
elif bmi < 30:
    print("Result: Tu Overweight ahes")
else:
    print("Result: Tu Obese ahes. Doctor la dakhav")
