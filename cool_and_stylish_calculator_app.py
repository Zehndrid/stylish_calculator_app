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







        



    

