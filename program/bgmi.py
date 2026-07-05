print("▄▄▄▄·       ·▄▄▄▄   ▄· ▄▌  • ▌ ▄ ·.  ▄▄▄· .▄▄ · .▄▄ ·   ▪   ▐ ▄ ·▄▄▄▄  ▄▄▄ .▐▄• ▄")
print("▐█ ▀█▪ ▄█▀▄ ██▪ ██ ▐█▪██▌  ·██ ▐███▪▐█ ▀█ ▐█ ▀. ▐█ ▀.   ██ •█▌▐███▪ ██ ▀▄.▀· █▌█▌")
print("▐█▀▀█▄▐█▌.▐▌▐█· ▐█▌▐█▌▐█▪  ▐█ ▌▐▌▐█·▄█▀▀█ ▄▀▀▀█▄▄▀▀▀█▄  ▐█·▐█▐▐▌▐█· ▐█▌▐▀▀▪▄ ·██· ")
print("██▄▪▐█▐█▌.▐▌██. ██  ▐█▀·.  ██ ██▌▐█▌▐█ ▪▐▌▐█▄▪▐█▐█▄▪▐█  ▐█▌██▐█▌██. ██ ▐█▄▄▌▪▐█·█▌")
print("·▀▀▀▀  ▀█▄▀▪▀▀▀▀▀•   ▀ •   ▀▀  █▪▀▀▀ ▀  ▀  ▀▀▀▀  ▀▀▀▀   ▀▀▀▀▀ █▪▀▀▀▀▀•  ▀▀▀ •▀▀ ▀▀")
w = float(input("enter your weight:- "))
h = float(input("enter your height:- "))
bmi= (w/(h*h))
print(f"your body mass index is equal to {bmi}")
if bmi < 18:
    print(f"you are underweight (bellow 18)")
elif 18<bmi<26:
    print(f"you are normal (between 18-26)")
elif 26<bmi<30:
    print(f"you are over weight(between 26-30)")
else: 
    print(f"you are obese (above 30)")
print("this is all about your bmi")

