def identify_gender():
    gender = input("Please enter your gender (M for Male, F for Female): ").strip().upper()

    if gender == 'M':
        print("You are male.")
    elif gender == 'F':
        print("You are female.")
    else:
        print("Invalid input. Please enter 'M' for Male or 'F' for Female.")

# Call the function
identify_gender()
