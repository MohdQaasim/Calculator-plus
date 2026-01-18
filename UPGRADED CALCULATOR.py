class Calculator:
    def __init__(self):
        self.a = 0
        self.b = 0

    def take_input(self):
        self.a = float(input("Enter first number: "))
        self.b = float(input("Enter second number: "))

    def add(self):
        return self.a + self.b

    def subtract(self):
        return self.a - self.b

    def multiply(self):
        return self.a * self.b

    def divide(self):
        if self.b == 0:
            return "Error: Division by zero"
        return self.a / self.b

    def power(self):
        return self.a ** self.b

    def modulus(self):
        if self.b == 0:
            return "Error: Division by zero"
        return self.a % self.b

    def menu(self):
        print("\n Calculator Menu")
        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")
        print("5. Power")
        print("6. Modulus")
        print("7. Exit")

    def run(self):
        while True:
            self.menu()
            choice = input("Choose an operation (1-7): ")

            if choice == "7":
                print("Calculator closed")
                break

            if choice not in ["1","2","3","4","5","6","7"]:
                print("Invalid choice. Try again.")
                continue

            self.take_input()


            if choice == "1":
                print("Result: ", self.add())
            elif choice == "2":
                print("Result:", self.subtract())
            elif choice == "3":
                print("Result:", self.multiply())
            elif choice == "4":
                print("Result:", self.divide())
            elif choice == "5":
                print("Result:", self.power())
            elif choice == "6":
                print("Result:", self.modulus())


#execution

calc = Calculator()
calc.run()