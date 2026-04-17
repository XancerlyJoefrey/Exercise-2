try:
    note = input("Enter a short note/message: ")
    with open("notes.txt", "w") as file:
        file.write(note + "\n")

    print("\nThe file content/s: ")
    with open("notes.txt", "r") as file:
        content = file.read()
        print(content)

    more_note = input("Please enter another short note/message: ")
    with open("notes.txt", "a") as file:
        file.write(more_note + "\n")

    print("\nUpdated file contents:\n")
    with open("notes.txt", "r") as file:
        new_content = file.read()
        print(new_content)

except FileNotFoundError:
    print("Error: The file does not exist.")
except PermissionError:
    print("Error: You don't have permission to access the file.")
except Exception as e:
    print("Error: Something went wrong.", e)
