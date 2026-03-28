
# Task 2: StyleZone PK Chatbot
def stylezone_bot():
    print("Welcome to StyleZone PK! Ask me about our dresses and delivery.")
    
    while True:
        query = input("Customer: ").lower()
        
        if "available" in query or "dress" in query or "product" in query:
            print("Bot: We have Lawn Suits (2500 Rs), Linen Shirts (1800 Rs), Jeans (3000 Rs), and Kurtas (1500 Rs).")
        elif "delivery" in query:
            print("Bot: Delivery takes 3-5 working days.")
        elif "whatsapp" in query or "contact" in query:
            print("Bot: You can WhatsApp us at 0300-1234567.")
        elif "exit" in query:
            print("Bot: Goodbye!")
            break
        else:
            print("Bot: Sirf shop ke baare mein baat kare!")

stylezone_bot()