import time

# Parent Class: Handles the raw mathematical operations
class BaseMathOperations:

    # Add numbers
    def add(self, num1, num2):
        return num1 + num2
    
    # Subtract numbers
    def subtract(self, num1, num2):
        return num1 - num2
    
    # Multiply numbers
    def multiply(self, num1, num2):
        return num1 * num2
    
    # Divide numbers
    def divide(self, num1, num2):
        if num2 == 0:
            # Manually trigger a ZeroDivisionError if the user tries to divide by zero
            raise ZeroDivisionError("System Error: Dividing by zero destroys the universe.")
        return num1 / num2

# Child Class: Inherits from BaseMathOperations and handles the App UI/Exceptions
class TerminalCalculator(BaseMathOperations):

    # Display a cool ASCII banner for the "maangas" factor
    def display_banner(self):
        print("=======================================")
        print("      /// TERMINAL CALCULATOR ///      ")
        print("=======================================")

    # Safely ask the user for a number and handle invalid text input
    def get_valid_number(self, prompt):
        while True:
            try:
                # Attempt to convert user input to a float
                user_input = float(input(prompt))
                return user_input
            except ValueError:
                # Catch the error if they type letters or symbols instead of a number
                print("[!] Invalid input. Please enter a real number.\n")

    # The main loop that runs the application
    def run_app(self):
        self.display_banner()

        while True:
            print("\n[Available Operations]")
            print("[1] Addition (+)")
            print("[2] Subtraction (-)")
            print("[3] Multiplication (*)")
            print("[4] Division (/)")
            
            operation_choice = input("\nSelect operation (1/2/3/4): ").strip()
            
            # Check if the user chose a valid menu option
            if operation_choice not in ['1', '2', '3', '4']:
                print("[!] Invalid choice. Please select 1, 2, 3, or 4.")
                continue
                
            print("-" * 39)

             # Use our custom method to safely get two numbers
            first_num = self.get_valid_number("Enter the first number: ")
            second_num = self.get_valid_number("Enter the second number: ")
            
            print("-" * 39)



        







        



    

