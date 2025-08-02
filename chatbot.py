import re
import random
from datetime import datetime

class SimpleChatbot:
    def __init__(self):
        self.name = "ChatBot"
        self.responses = {
            'greeting': [
                "Hello! How can I help you today?",
                "Hi there! What's on your mind?",
                "Hey! Nice to meet you!",
                "Greetings! How are you doing?"
            ],
            'goodbye': [
                "Goodbye! Have a great day!",
                "See you later!",
                "Take care!",
                "Until next time!"
            ],
            'thanks': [
                "You're welcome!",
                "Happy to help!",
                "No problem at all!",
                "Glad I could assist!"
            ],
            'how_are_you': [
                "I'm doing well, thank you for asking!",
                "I'm great! How about you?",
                "I'm functioning perfectly!",
                "All systems running smoothly!"
            ],
            'name': [
                f"My name is {self.name}. What's yours?",
                f"I'm {self.name}! Nice to meet you!",
                f"You can call me {self.name}."
            ],
            'time': [
                f"The current time is {datetime.now().strftime('%I:%M %p')}",
                f"It's {datetime.now().strftime('%H:%M')} right now"
            ],
            'weather': [
                "I don't have access to weather data, but you can check your local weather app!",
                "Sorry, I can't check the weather, but I hope it's nice where you are!"
            ],
            'default': [
                "That's interesting! Tell me more.",
                "I see. Can you elaborate on that?",
                "Hmm, I'm not sure I understand. Could you rephrase that?",
                "That's a good point. What else would you like to talk about?",
                "I'm still learning! Can you help me understand better?"
            ]
        }
        
        self.patterns = {
            'greeting': r'\b(hello|hi|hey|greetings|good morning|good afternoon|good evening)\b',
            'goodbye': r'\b(bye|goodbye|see you|farewell|exit|quit)\b',
            'thanks': r'\b(thank you|thanks|thank|appreciate)\b',
            'how_are_you': r'\b(how are you|how\'re you|how do you do|how are things)\b',
            'name': r'\b(what\'s your name|your name|who are you|what are you called)\b',
            'time': r'\b(what time|current time|time is it|what\'s the time)\b',
            'weather': r'\b(weather|temperature|rain|sunny|cloudy|forecast)\b'
        }
    
    def get_response(self, user_input):
        user_input = user_input.lower().strip()
        
        if re.search(self.patterns['goodbye'], user_input):
            return random.choice(self.responses['goodbye']), True
        
        for intent, pattern in self.patterns.items():
            if re.search(pattern, user_input):
                return random.choice(self.responses[intent]), False
        
        return random.choice(self.responses['default']), False
    
    def chat(self):
        print(f" {self.name}: Hello! I'm your friendly chatbot. Type 'quit' or 'bye' to exit.")
        print("=" * 50)
        
        while True:
            try:
                user_input = input("You: ").strip()
                
                if not user_input:
                    continue
                
                response, should_exit = self.get_response(user_input)
                print(f" {self.name}: {response}")
                
                if should_exit:
                    break
                    
            except KeyboardInterrupt:
                print(f"\n {self.name}: Goodbye!")
                break
            except Exception as e:
                print(f" {self.name}: Sorry, I encountered an error: {e}")

class AdvancedChatbot(SimpleChatbot):
    def __init__(self):
        super().__init__()
        self.conversation_history = []
        self.user_name = None
        self.context = {}
        
    def remember_conversation(self, user_input, bot_response):
        self.conversation_history.append({
            'timestamp': datetime.now(),
            'user': user_input,
            'bot': bot_response
        })
        
        if len(self.conversation_history) > 10:
            self.conversation_history.pop(0)
    
    def extract_name(self, user_input):
        name_patterns = [
            r"my name is (\w+)",
            r"i'm (\w+)",
            r"i am (\w+)",
            r"call me (\w+)"
        ]
        
        for pattern in name_patterns:
            match = re.search(pattern, user_input.lower())
            if match:
                return match.group(1).capitalize()
        return None
    
    def get_response(self, user_input):
        user_input_clean = user_input.lower().strip()
        
        extracted_name = self.extract_name(user_input)
        if extracted_name:
            self.user_name = extracted_name
            response = f"Nice to meet you, {self.user_name}! How can I help you today?"
            self.remember_conversation(user_input, response)
            return response, False
        
        if self.user_name and 'greeting' in user_input_clean:
            response = f"Hello again, {self.user_name}! How are you doing?"
            self.remember_conversation(user_input, response)
            return response, False
        
        response, should_exit = super().get_response(user_input)
        self.remember_conversation(user_input, response)
        return response, should_exit
    
    def show_conversation_summary(self):
        if not self.conversation_history:
            print("No conversation history yet.")
            return
        
        print("\n Conversation Summary (last few exchanges):")
        print("-" * 40)
        for exchange in self.conversation_history[-3:]:
            time_str = exchange['timestamp'].strftime('%H:%M')
            print(f"[{time_str}] You: {exchange['user']}")
            print(f"[{time_str}] Bot: {exchange['bot']}")
            print()

class InteractiveChatbot(AdvancedChatbot):
    def __init__(self):
        super().__init__()
        self.commands = {
            '/help': self.show_help,
            '/history': self.show_conversation_summary,
            '/clear': self.clear_history,
            '/name': self.change_bot_name
        }
    
    def show_help(self):
        help_text = """
 Available Commands:
/help - Show this help message
/history - Show recent conversation history
/clear - Clear conversation history
/name - Change my name
        
 I can chat about various topics and respond to:
- Greetings and goodbyes
- Questions about time
- Weather (limited)
- General conversation
        """
        print(help_text)
    
    def clear_history(self):
        self.conversation_history.clear()
        print(" Conversation history cleared!")
    
    def change_bot_name(self):
        new_name = input("What would you like to call me? ").strip()
        if new_name:
            self.name = new_name
            print(f"Great! You can now call me {self.name}!")
        else:
            print("Name unchanged.")
    
    def handle_command(self, user_input):
        command = user_input.lower().strip()
        if command in self.commands:
            self.commands[command]()
            return True
        return False
    
    def chat(self):
        print(f" {self.name}: Hello! I'm your interactive chatbot.")
        print("Type '/help' for commands or just start chatting!")
        print("=" * 50)
        
        while True:
            try:
                user_input = input("You: ").strip()
                
                if not user_input:
                    continue
                
                if user_input.startswith('/'):
                    if self.handle_command(user_input):
                        continue
                    else:
                        print(f"Unknown command. Type '/help' for available commands.")
                        continue
                
                response, should_exit = self.get_response(user_input)
                print(f" {self.name}: {response}")
                
                if should_exit:
                    break
                    
            except KeyboardInterrupt:
                print(f"\n {self.name}: Goodbye!")
                break
            except Exception as e:
                print(f" {self.name}: Sorry, I encountered an error: {e}")

if __name__ == "__main__":
    print("Choose your chatbot version:")
    print("1. Simple Chatbot")
    print("2. Advanced Chatbot (with memory)")
    print("3. Interactive Chatbot (with commands)")
    
    choice = input("Enter your choice (1-3): ").strip()
    
    if choice == "1":
        bot = SimpleChatbot()
    elif choice == "2":
        bot = AdvancedChatbot()
    elif choice == "3":
        bot = InteractiveChatbot()
    else:
        print("Invalid choice. Starting with Interactive Chatbot...")
        bot = InteractiveChatbot()
    
    bot.chat()