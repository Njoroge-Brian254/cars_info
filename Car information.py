class Car:
    def __init__(self, brand, model, year):
        self.brand = brand
        self.model = model
        self.year = year

    def display_info(self):
        print(f"Car Brand: {self.brand}")
        print(f"Car Model: {self.model}")
        print(f"Car Year: {self.year}")


cars = []

while True:
    print("\n1. Add Car")
    print("2. Display All Cars")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        brand = input("Enter car brand: ")
        model = input("Enter car model: ")
        year = input("Enter car year: ")

        cars.append(Car(brand, model, year))

    elif choice == "2":
        if not cars:
            print("No cars to display.")
        else:
            for c in cars:
                c.display_info()
                print("_" * 20)

    elif choice == "3":
        print("Goodbye!")
        break

    else:
        print("Invalid choice. Please try again.")
