import argparse

import requests

# Direct connection to local Ollama API (fully offline)
API_URL = "http://localhost:11434/api/generate"
DEFAULT_MODEL = "llama3.2"

def main(model):
    print(f"--- Local Ollama CLI (Model: {model}) ---")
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
            "model": model,
            "prompt": user_input,
            "stream": False
        }

        try:
            print("\nThinking...", end="\r")
            response = requests.post(API_URL, json=payload, timeout=(5, 120))
            if response.status_code == 200:
                data = response.json()
                reply = data.get("response", "No response generated.")
                print(f"\nOllama: {reply}\n")
            else:
                print(f"\n[Error] Ollama returned status {response.status_code}: {response.text}\n")
        except requests.exceptions.Timeout:
            print("\n[Error] Ollama timed out. Try again or select a smaller model.\n")
        except requests.exceptions.ConnectionError:
            print("\n[Error] Could not connect to Ollama. Make sure Ollama is running in the background!\n")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Prompt a locally running Ollama model.")
    parser.add_argument("--model", default=DEFAULT_MODEL, help="installed Ollama model name")
    main(parser.parse_args().model)
