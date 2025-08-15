<<<<<<< HEAD
import requests
import time
import json

# Your Telegram bot token from BotFather
BOT_TOKEN = "7691572338:AAH_OYZ5Y8E09VqkLIAeMWz67LTjDnPUckc"
TELEGRAM_API = f"https://api.telegram.org/bot{BOT_TOKEN}"

# Your AWS API Gateway endpoint (the Lambda FAQ API)
FAQ_API_URL = "https://7qskznmxa5.execute-api.ap-south-1.amazonaws.com/prod/FAQ"

# Keep track of the last update to avoid duplicate messages
LAST_UPDATE_ID = None

def get_updates():
    """Fetch new messages from Telegram."""
    global LAST_UPDATE_ID
    params = {"timeout": 100, "offset": LAST_UPDATE_ID}
    resp = requests.get(f"{TELEGRAM_API}/getUpdates", params=params)
    return resp.json()

def send_message(chat_id, text):
    """Send message to Telegram chat."""
    payload = {"chat_id": chat_id, "text": text}
    requests.post(f"{TELEGRAM_API}/sendMessage", json=payload)

def ask_faq(question):
    """Send question to AWS API Gateway and get answer."""
    try:
        resp = requests.post(FAQ_API_URL, json={"question": question})
        if resp.status_code == 200:
            data = resp.json()

            # API Gateway returns {"statusCode":200, "body":"{\"answer\":\"...\"}"}
            if "body" in data:
                body = json.loads(data["body"])  # Parse the string inside "body"
                return body.get("answer", "Error getting answer.")
            
            # If Lambda was called directly without API Gateway wrapping
            return data.get("answer", "Error getting answer.")
        else:
            return f"Error contacting FAQ service: {resp.status_code}"
    except Exception as e:
        return f"Error: {str(e)}"

def main():
    global LAST_UPDATE_ID
    print("Bot is running...")
    while True:
        updates = get_updates()
        if "result" in updates:
            for update in updates["result"]:
                LAST_UPDATE_ID = update["update_id"] + 1
                message = update.get("message")
                if message and "text" in message:
                    chat_id = message["chat"]["id"]
                    question = message["text"]
                    print(f"User asked: {question}")
                    answer = ask_faq(question)
                    send_message(chat_id, answer)
        time.sleep(1)

if __name__ == "__main__":
    main()
=======
import requests
import time
import json

# Your Telegram bot token from BotFather
BOT_TOKEN = "7691572338:AAH_OYZ5Y8E09VqkLIAeMWz67LTjDnPUckc"
TELEGRAM_API = f"https://api.telegram.org/bot{BOT_TOKEN}"

# Your AWS API Gateway endpoint (the Lambda FAQ API)
FAQ_API_URL = "https://7qskznmxa5.execute-api.ap-south-1.amazonaws.com/prod/FAQ"

# Keep track of the last update to avoid duplicate messages
LAST_UPDATE_ID = None

def get_updates():
    """Fetch new messages from Telegram."""
    global LAST_UPDATE_ID
    params = {"timeout": 100, "offset": LAST_UPDATE_ID}
    resp = requests.get(f"{TELEGRAM_API}/getUpdates", params=params)
    return resp.json()

def send_message(chat_id, text):
    """Send message to Telegram chat."""
    payload = {"chat_id": chat_id, "text": text}
    requests.post(f"{TELEGRAM_API}/sendMessage", json=payload)

def ask_faq(question):
    """Send question to AWS API Gateway and get answer."""
    try:
        resp = requests.post(FAQ_API_URL, json={"question": question})
        if resp.status_code == 200:
            data = resp.json()

            # API Gateway returns {"statusCode":200, "body":"{\"answer\":\"...\"}"}
            if "body" in data:
                body = json.loads(data["body"])  # Parse the string inside "body"
                return body.get("answer", "Error getting answer.")
            
            # If Lambda was called directly without API Gateway wrapping
            return data.get("answer", "Error getting answer.")
        else:
            return f"Error contacting FAQ service: {resp.status_code}"
    except Exception as e:
        return f"Error: {str(e)}"

def main():
    global LAST_UPDATE_ID
    print("Bot is running...")
    while True:
        updates = get_updates()
        if "result" in updates:
            for update in updates["result"]:
                LAST_UPDATE_ID = update["update_id"] + 1
                message = update.get("message")
                if message and "text" in message:
                    chat_id = message["chat"]["id"]
                    question = message["text"]
                    print(f"User asked: {question}")
                    answer = ask_faq(question)
                    send_message(chat_id, answer)
        time.sleep(1)

if __name__ == "__main__":
    main()
>>>>>>> 2dff53d (v1)
