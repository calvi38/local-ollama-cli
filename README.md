# Local Ollama CLI

A small Python terminal client for a locally running Ollama model. It sends a single prompt to Ollama's generation endpoint and prints the response. Each request is independent.

## Run locally

Install and start Ollama, then run:

```text
ollama pull llama3.2
python -m pip install -r requirements.txt
python cli.py
```

The default endpoint is `http://localhost:11434/api/generate`. Use `python cli.py --model YOUR_MODEL` to select another installed model. Enter `exit` or `quit` to close the session.
