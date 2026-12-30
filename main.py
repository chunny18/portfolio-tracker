while True: 
    user_input = input("1. Add stock\n2. Edit stock\n3. Delete stock\n4. View portfolio\n5. Exit\n")
    if user_input.lower().strip() == '5':
        print("Exiting the program.\n")
        break
    elif user_input.strip() == '1':
        print("Coming soon...\n")
    elif user_input.strip() == '2':
        print("Coming soon...\n")
    elif user_input.strip() == '3':
        print("Coming soon...\n")
    elif user_input.strip() == '4':
        print("Coming soon...\n")
    else:
        print(f"Invalid option: {user_input}. Please choose a valid option.\n")