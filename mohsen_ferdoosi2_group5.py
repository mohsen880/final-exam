def main():
    contacts = [
        ("Ali", "09120000001"),
        ("Sara", "09120000002"),
        ("Reza", "09120000003")
    ]

    try:
        with open("contacts.txt", "w", encoding="utf-8") as file:
            for name, phone in contacts:
                file.write(name + " - " + phone + "\n")

        with open("contacts.txt", "r", encoding="utf-8") as file:
            lines = file.readlines()

        print("Contacts:")
        for line in lines:
            print(line.strip())

        print("Number of contacts:", len(lines))

    except OSError:
        print("An error occurred while working with the file.")


if __name__ == "__main__":
    main()
