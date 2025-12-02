```python
# Import the sys module for system-specific parameters and functions
import sys

# Continuously run the program until it is manually stopped
while True:
    # Prompt the user to type something
    print('Type exit to exit.')  # Display a message to the user
    response = input()  # Get user input

    # Check if the user wants to exit the program
    if response == 'exit':
        # Exit the program
        sys.exit()

    # Display the user's input back to them
    print('You typed ' + response + '.')
```