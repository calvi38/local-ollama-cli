import requests

# Direct connection to local Ollama API (fully offline)
API_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "llama3.2"  # Change this to whatever model you pulled (e.g., llama3.1:8b)

def main():
    print(f"--- Local Ollama CLI (Model: {MODEL_NAME}) ---")
    print("Type 'quit' or 'exit' to close.\n")

    while True:
        try:
            user_input = input("You: ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\nGoodbye!")
            break

        if not user_input:
            continue
        if user_input.lower() in ["quit", "exit"]:
            print("Goodbye!")
            break

        payload = {
            "model": MODEL_NAME,
            "prompt": user_input,
            "stream": False
        }

        try:
            print("\nThinking...", end="\r")
            response = requests.post(API_URL, json=payload)
            if response.status_code == 200:
                data = response.json()
                reply = data.get("response", "No response generated.")
                print(f"\nOllama: {reply}\n")
            else:
                print(f"\n[Error] Ollama returned status {response.status_code}: {response.text}\n")
        except requests.exceptions.ConnectionError:
            print("\n[Error] Could not connect to Ollama. Make sure Ollama is running in the background!\n")

if __name__ == "__main__":
    main()
