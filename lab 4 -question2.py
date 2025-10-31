#James adebayo
#Lab 4
#Question 2

print("Stellar classification unit booting up...")
repetitions = int(input("Enter number of stars to be analysed: "))


for Class in range (repetitions):
    temperature = float(input("Enter temperature for the current star: "))
    if temperature >= 30000:
        print("class 0")
    elif 9700 <= temperature <= 30000:
        print("class B")
    elif 7200 <= temperature < 9700:
        print("class A")
    elif 5700 <= temperature < 7200:
        print("class F")
    elif 4900 <= temperature < 5700:
        print("class G")
    elif 3400 <= temperature < 4900:
        print("class k")
    elif 2100 <= temperature < 3400:
        print("class M")
    else:
        print("Unclassified")

    total_temp = sum(temperature)
    ave_temp = sum(temperature)/len(temperature)

print(f"Total temperature: {total_temp:.1f} C")