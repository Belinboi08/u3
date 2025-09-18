import os 
os.system ("cls")

height = 140

person_height = int(input("Hur lång är du i centimer? ") ) 

if person_height >= height:
    print("Du får åka! ")

else:
    print("Du får inte åka! ")

age = int(input("Hur Gammal är du? "))
namn = input("vad heter du? ")

if age >= 12:
    print(f"Hejsan {namn} ! Du får åka")

else :
    print(f"Hejsan  {namn} ! Dra åt helvte din skit unge du får verkligen inte åka ")


print ("Välkommna till mitt extremt vackra Bmi kalklator")

try : 
    weight = float(input("ange din vikt i kg "))
    Leght = float(input("Ange din längd i meter"))
    bmi = weight / (Leght ** 2)
    print(f"Ditt bmi är: {bmi:.2f}")
except ValueError: 
    print("Du måste skriva in siffror för viktoch längd! ")

try: 
    redius= float(input ("Skriv in radien på din cirkel "))
    area = 3,14 * redius * redius
    print(f"Arean på din cirkel är= {area}")

except:
    print("Du måste skriva en siffra för radien!")



import random 

dice = random.randint(1, 6)
print(f"Du slog en {dice}")

amount = int(input("Hur många tärnigar vill du kasta? "))
for x in range(amount):

    dice = random.randint(1, 6)
    print(f"Tärnigen{x+1}: Du slog en {dice}")
