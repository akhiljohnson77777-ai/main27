def check_age():
    try:
        age_input = input("Enter your age: ")
        age = int(age_input)
        
        if age % 2 == 0:
            print(f"Age {age} is even.")
        else:
            print(f"Age {age} is odd.")
            
    except ValueError:
        print("Value Error: Please enter a valid integer age.")

check_age()