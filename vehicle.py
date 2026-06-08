print("Select your ride: ")
print("1. Bike")
print("2. Car")
choice = int(input("Enter your choice: "))
if choice == 1:
    print("What type of bike?")
    print("1. Yamaha YZF-R1")
    print("2. Honda CRF1100L Africa Twin")
    choice2 = int(input("Enter your choice 2: "))
    if choice2 == 1:
        print("You have selected the Yamaha YZF-R1")
    else:
        print("You have selected the Honda CRF1100L Africa Twin")
elif choice == 2:
    print("What type of car?")
    print("1. Porsche 911 GT3 RS")
    print("2. Lamborghini Urus")
    choice3 = int(input("Enter your choice 3: "))
    if choice3 == 1:
        print("You have selected the Porsche 911 GT3 RS")
    else:
        print("You have selected the Lamborghini Urus")
else:
    print("Wrong choice!")