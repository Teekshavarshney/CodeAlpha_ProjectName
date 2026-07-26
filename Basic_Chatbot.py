# Display Welcome Message
print("Welcome to Basic Chatbot")
print("\n")

# Function sections
def hello():
    print("Bot: Hi!")
    print("\n")

def how_are_you():
    print("Bot: I'm fine, thanks!")
    print("\n")

def bye():
    print("Bot: Goodbye!")


# Main program starts here

while True:
    # User input
    user=input("You: ").lower()

    # Check user responses
    if user=='hello':
        hello()           

    elif user=='how are you':
        how_are_you()

    elif user=='bye':
        bye()
        break           # Exit the loop

    #  Handle other Responses
    else:
        print("Bot: Sorry, I only answer predefined questions.")
        print("\n")