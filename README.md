# LangChain + Ollama + Llama 3.1 Tool Calling Example

This project demonstrates how to use LangChain with Ollama and Llama 3.1 to create an AI agent that can call custom tools.

## Features

- **Calculator Tool**: Performs mathematical calculations
- **Weather Tool**: Provides mock weather information for various cities
- **Text Length Tool**: Counts characters and words in text
- **Interactive Chat**: Chat with the AI agent that can use these tools
- **Example Mode**: Run predefined example queries

## Prerequisites

1. **Install Ollama**: Download and install from [https://ollama.ai](https://ollama.ai)

2. **Pull Llama 3.1 Model**:
   ```bash
   ollama pull llama3.1
   ```

3. **Start Ollama Service**:
   ```bash
   ollama serve
   ```

## Installation

1. **Clone or download this project**

2. **Install Python dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

### Interactive Mode

Run the interactive chat interface:

```bash
python main.py
```

This will start an interactive session where you can ask questions and the AI will use the appropriate tools to answer them.

Example interactions:
- "What is 15 * 8 + 42?"
- "What's the weather like in Tokyo?"
- "How many characters are in 'Hello, world!'?"
- "Calculate 100 divided by 7 and tell me the weather in Paris"

### Example Mode

Run predefined example queries:

```bash
python main.py --examples
```

This will execute several example queries to demonstrate the tool calling capabilities.

## Project Structure

```
├── main.py              # Main application with interactive chat
├── tools.py             # Custom tool definitions
├── requirements.txt     # Python dependencies
└── README.md           # This file
```

## Available Tools

### 1. Calculator Tool
- **Name**: `calculator`
- **Description**: Performs mathematical calculations
- **Input**: Mathematical expression (e.g., "2 + 2", "10 * 5")
- **Example**: "What is 15 * 8 + 42?"

### 2. Weather Tool
- **Name**: `weather`
- **Description**: Provides weather information for cities
- **Input**: City name
- **Example**: "What's the weather like in Tokyo?"
- **Note**: Uses mock data for demonstration

### 3. Text Length Tool
- **Name**: `text_length`
- **Description**: Counts characters and words in text
- **Input**: Text to analyze
- **Example**: "How many characters are in 'Hello, world!'?"

## Customization

### Adding New Tools

To add a new tool, create a new class in `tools.py` that inherits from `BaseTool`:

```python
class MyCustomTool(BaseTool):
    name = "my_tool"
    description = "Description of what this tool does"
    args_schema: Type[BaseModel] = MyCustomInput

    def _run(self, input_param: str) -> str:
        # Tool implementation
        return "Tool result"
```

Then add it to the `AVAILABLE_TOOLS` list in `tools.py`.

### Modifying the Model

To use a different Ollama model, change the model name in `main.py`:

```python
llm = Ollama(
    model="your-model-name",  # Change this
    temperature=0.1,
)
```

## Troubleshooting

### Common Issues

1. **"Connection refused" error**:
   - Make sure Ollama is running: `ollama serve`
   - Check if the model is installed: `ollama list`

2. **"Model not found" error**:
   - Pull the Llama 3.1 model: `ollama pull llama3.1`

3. **Tool calling not working**:
   - Ensure you're using a model that supports function calling
   - Try reducing the temperature parameter

### Ollama Configuration

If Ollama is running on a different host or port, modify the `base_url` in `main.py`:

```python
llm = Ollama(
    model="llama3.1",
    temperature=0.1,
    base_url="http://your-host:your-port"  # Uncomment and modify
)
```

## License

This project is for educational purposes. Feel free to modify and use as needed.