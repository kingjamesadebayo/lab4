 #James adebayo
#Lab 4
#Question 1

print("Temperature scanner booting up...")
print("Unit type: Imperial...")

def fahrenheit_to_celsius(fahrenheit):
    celsius = (5/9)*(fahrenheit - 32)
    return celsius
def miles_to_kilometers(miles):
    kilometers = miles * 1.60934
    return kilometers

def main():
    print("\n")
    temperature_prompt = int(input("Enter Temperature in Fahrenheit: "))
    distance_prompt = int(input("Enter distance from start in miles: "))

    print("converting unit...")
    print("\n")

    celsius = fahrenheit_to_celsius(temperature_prompt)
    kilometers = miles_to_kilometers(distance_prompt)

    print(f" {temperature_prompt} F is equal to {celsius:.2f} C")
    print(f" {distance_prompt} miles is equal to {kilometers:.2f} Km")

if __name__ == "__main__":
    main()

