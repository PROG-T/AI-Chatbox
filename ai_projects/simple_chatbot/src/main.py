import openai
import os
from dotenv import load_dotenv

class Chatbox:

    def __init__(self):
        load_dotenv("secrets.env")
        api_key = os.getenv("OPENAI_API_KEY2")
        if not api_key:
            print("openai api key not found, pls check .env file")
        else:
            self.client = openai.OpenAI(api_key = api_key)
            print("open ai client initialized successfully")
            self.conversation_history = \
                [
                {"role":"system","content":"you are a good assistant"}
                ]

    def have_conversation(self, user_input : str):
        self.conversation_history.append({"role":"user", "content":user_input})
        try:
            response = self.client.chat.completions.create(model="gpt-4o-mini", messages= self.conversation_history)
            client_response  = response.choices[0].message.content
            self.conversation_history.append({"role":"assistant","content":client_response})
            return client_response

        except Exception as e:
            print(f"an error occurred:{e}")

    def start(self):
        while True:
            try:
                user_message = input()
                if user_message.lower() in ["exit","quit"]:
                    print("Goodbye!")
                    break

                ai_response = self.have_conversation(user_message)
                print(f"AI: {ai_response}")


            except KeyboardInterrupt:
                print("\n Goodbye!")
                break
if __name__ == "__main__":
    try:
        bot = Chatbox()
        bot.start()

    except ValueError as e:
        print(f"Error: {e}")

