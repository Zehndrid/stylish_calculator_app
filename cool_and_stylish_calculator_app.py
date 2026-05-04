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

             # Execute the math operation using Exception Handling
            try:
                # Simulate processing time for a cool UX effect
                print("Calculating...")
                time.sleep(0.5) 
                
                if operation_choice == '1':
                    result = self.add(first_num, second_num)
                    print(f"Result: {first_num} + {second_num} = {result}")
                    
                elif operation_choice == '2':
                    result = self.subtract(first_num, second_num)
                    print(f"Result: {first_num} - {second_num} = {result}")
                    
                elif operation_choice == '3':
                    result = self.multiply(first_num, second_num)
                    print(f"Result: {first_num} * {second_num} = {result}")
                    
                elif operation_choice == '4':
                    # This might trigger the ZeroDivisionError from the parent class
                    result = self.divide(first_num, second_num)
                    print(f"Result: {first_num} / {second_num} = {result}")

            except ZeroDivisionError as error_message:
                # Catch the divide-by-zero error gracefully
                print(f"[!] {error_message}")
            except Exception as e:
                # Catch any other unexpected system errors
                print(f"[!] An unexpected error occurred: {e}")
                
            print("-" * 39)

             # Ask if the user wants to try again
            retry = input("Do you want to calculate again? (yes/no): ").strip().lower()
            
            if retry != 'yes' and retry != 'y':
                print("\nThank you!")
                print("Shutting down...")
                time.sleep(1)
                break
# Execute the program
if __name__ == "__main__":
    try:
        # Instantiate the child class and start the app
        app = TerminalCalculator()
        app.run_app()
    except KeyboardInterrupt:
        # Maangas na feature: Safely catch if the user presses Ctrl+C to force quit
        print("\n\n[!] Force quit detected. Thank you!")








        







        



    

