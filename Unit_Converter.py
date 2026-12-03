while True:
    print("This is Unit converter")
    print("Type the number of converter you want to use")
    print("1. MB to GB")
    print("2. Celsious to Fahrenheit")
    print("3. KM to Miles")
    print("4. Inches to Feet")
    print("5. Cms to Feet")
    print("6. Exit")

    Converter = int(input("Enter The Number Of Converter You want to use :"))

    if Converter == 1:
        MB = float(input("Enter amount of MBs :"))
        GBs = MB / 1024 
        print("Amount of MBs Coverted in GBs is :", GBs)
    elif Converter == 2:
        Cel = float(input("Enter The Temprature in Celcius :"))
        Fah = Cel * 9/5 + 32 
        print("Tamprature in Fahrenheit is :", Fah)
    elif Converter == 3:
        KMs = float(input("Enter Distance in KMs :"))
        Miles = KMs*0.621371
        print("Distance in Miles is :", Miles)
    elif Converter == 4:
        Inches = float(input("Enter length in Inches :"))
        Feet = Inches / 12
        print("Length in Feet is :", Feet)
    elif Converter == 5:
        Cms = float(input("Enter length in Cms :"))
        Feet = Cms / 30.48
        print("Length in Feet is :", Feet)
    elif Converter == 5:
        print("Exit")
        break 
    else:
        print("Enter a Valid Number (1-6)")
print(" Thanks For Using Van's Converter")
