print("Shape Creator")

print("1. Half Pyramid \n2. Floyd's Triangle \n3. Diamond \n4. Mirrored Half Pyramid")
choose = int(input("Please choose a shape: "))

if(choose == 1):
    print("Creating a half pyramid with stars(*)")
    row = int(input("\nEnter in number of rows: "))

    for rowed in range(row):
        for columned in range(rowed+1):
            print("*", end="")
        print()

elif(choose == 2):
    print("Creating Floyd's Triangle with numbers")
    rowing = int(input("\nEnter in number of rows: "))
    added = int(input("Enter in numbers to add (Default is 1): "))
    numbers = 1

    for rowed in range(1, rowing + 1):
        for columned in range(1, rowed + 1):
            print(numbers, end=" ")
            numbers += added
        print()

elif(choose == 3):
    print("Creating a diamond with stars(*)")
    numrow = 5
    spaces = numrow-1

    for rowed in range(1, numrow + 1):
        for columned in range(1, spaces + 1):
            print(end=" ")
        spaces -= 1
        
        for columned in range(2 * rowed + 1):
            print(end="*")
        print()
    spaces = 1

    for rowed in range(1, numrow):
        for columned in range(1, spaces + 1):
            print(end=" ")
        spaces += 1
        for columned in range(1, 2 * (numrow - rowed)):
            print(end="*")
        print()

elif(choose == 4):
    print("Creating a half pyramid with stars(*)")
    row = int(input("\nEnter in number of rows: "))

    for rowed in range(1, row + 1):
        for columned in range(1, row+1):
            if(columned <= row - rowed):
             print("*", end="")
        print()

else:
    print("What??")