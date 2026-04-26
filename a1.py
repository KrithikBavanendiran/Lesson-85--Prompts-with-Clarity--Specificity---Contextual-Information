from groq import generate_response

def prompt_engineering_activity():
    print("Welcome to the Prompt Engineering Tutorial!")

    vague=input("Enter a vague prompt: ")
    print("\nAI's response to the vague prompt:")
    print(generate_response(vague))

    specific=input("\nNow, enter a more specific prompt: ")
    print("\nAI's response to the specific prompt:")
    print(generate_response(specific))

    context=input("\nFinally, enter a prompt with additional context: ")
    print("\nAI's response to the prompt with context:")
    print(generate_response(context))

    print('\n--- Reflection ---')
    print("1. How did the Ai's response change when the prompt was made more specific?")
    print("2. How did adding context affect the Ai's response?")
    print("3. Which prompt produced the most relevant and tailored respoinse? Why do you think that is?")

if __name__ == "__main__":
    prompt_engineering_activity()