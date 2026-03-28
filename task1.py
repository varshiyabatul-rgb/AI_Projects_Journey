# Task 1: Karachi Darbar Chatbot
def karachi_darbar_bot():
    print("Welcome to Karachi Darbar! I can help you with menu, bookings, and timings.")
    
    while True:
        user_input = input("You: ").lower()
        
        if "menu" in user_input or "price" in user_input:
            print("Bot: Biryani = 500 Rs, Nihari = 400 Rs, Karahi = 800 Rs, Naan = 50 Rs")
        elif "timing" in user_input:
            print("Bot: We are open from 12pm to 12am.")
        elif "location" in user_input or "kahan" in user_input:
            print("Bot: We are located in Karachi, Saddar.")
        elif "booking" in user_input:
            print("Bot: You can book a table by calling 021-1234567.")
        elif "exit" in user_input:
            print("Bot: Goodbye!")
            break
        else:
            print("Bot: I can only help you with Karachi Darbar related queries!")

karachi_darbar_bot()