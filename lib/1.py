import google.generativeai as genai

# Replace with your Gemini API key
genai.configure(api_key="AIzaSyBdL8PTUvSFTQKdexhUzAbB9jwBPaQVd7Y")

# Initialize Gemini model (chat model)
model = genai.GenerativeModel("gemini-pro")
chat = model.start_chat()

def chat_with_gemini():
    print("Gemini Chat (type 'exit' to quit):")
    
    while True:
        user_input = input("You: ")
        if user_input.lower() == "exit":
            break
        
        try:
            response = chat.send_message(user_input)
            print("Gemini:", response.text)
        except Exception as e:
            print("Error:", e)

if __name__ == "__main__":
    chat_with_gemini()
