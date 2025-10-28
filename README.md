# T3 Python Client

A Python client for interacting with [t3.chat](https://t3.chat) API, providing access to 50+ AI models including Claude, GPT-4, Gemini, DeepSeek, and more through a single subscription.

This is a derivative work of [t3router](https://github.com/vibheksoni/t3router) (original Rust implementation by [@vibheksoni](https://github.com/vibheksoni)), ported to Python with additional features.

## Features

- ✅ **50+ AI Models** - Access Claude, GPT-4, Gemini, DeepSeek, and more
- ✅ **Image Support** - Send images along with your queries
- ✅ **Multi-turn Conversations** - Maintain context across messages
- ✅ **Easy Credential Extraction** - Bookmarklet to extract credentials with one click
- ✅ **Simple API** - Intuitive Python interface
- ✅ **Cost Effective** - One subscription for all models

## Requirements

- Python 3.8+
- `requests` library
- A paid [t3.chat](https://t3.chat) subscription

## Installation

### From PyPI (Recommended - Coming Soon)

```bash
pip install t3-python-client
```

### From Source

```bash
git clone https://github.com/yourusername/t3-python-client.git
cd t3-python-client
pip install -e .
```

### Direct Installation from GitHub

```bash
pip install git+https://github.com/yourusername/t3-python-client.git
```

## Getting Your Credentials

### Option 1: Use the Bookmarklet (Easiest)

1. Download the credential extraction tool:
   ```bash
   python -c "import t3_python_client; import shutil; shutil.copy(t3_python_client.__path__[0] + '/extract_credentials.html', '.')"
   ```
   Or find `extract_credentials.html` in the package installation directory, then open it in your browser
2. Drag the blue "Extract T3 Credentials" button to your bookmarks bar
3. Go to [t3.chat](https://t3.chat) (make sure you're logged in)
4. Click the bookmark
5. Copy both values that appear

### Option 2: Manual Extraction

1. Go to [t3.chat](https://t3.chat) in your browser
2. Open Developer Tools (F12)
3. **For Cookies**: Go to Application → Cookies → https://t3.chat, copy the entire cookie string
4. **For Session ID**: Go to Application → Local Storage → https://t3.chat, find the convex session ID

## Setup

Set environment variables:

```bash
export T3_COOKIES="your_cookies_here"
export T3_SESSION_ID="your_session_id_here"
```

Or create a `.env` file (not included in repo):

```env
T3_COOKIES="your_cookies_here"
T3_SESSION_ID="your_session_id_here"
```

## Quick Start

```python
from t3_python_client import T3Client

# Initialize from environment variables
client = T3Client.from_env()
client.init()

# Send a query
response = client.query("What is the capital of France?")
print(response)
```

## Usage Examples

### Basic Query

```python
from t3_python_client import T3Client

client = T3Client.from_env()
client.init()

response = client.query("Tell me a joke")
print(response)
```

### Query with Image

```python
response = client.query(
    "What's in this image?",
    image_path="photo.png"
)
print(response)
```

### Multi-turn Conversation

```python
# Start new conversation
response1 = client.query(
    "Let's discuss Python programming",
    new_conversation=True
)

# Continue conversation (maintains context)
response2 = client.query("What are some best practices?")
```

### Different Models

```python
# Use Claude
response = client.query("Hello!", model="claude-3.7")

# Use GPT-4
response = client.query("Hello!", model="gpt-4o")

# Use Gemini
response = client.query("Hello!", model="gemini-2.0-flash")

# Set default model
client.set_model("claude-4-opus")
response = client.query("Hello!")  # Uses claude-4-opus
```

### Advanced Configuration

```python
from t3_python_client import Config, ReasoningEffort

config = Config(
    reasoning_effort=ReasoningEffort.HIGH,
    include_search=True
)

response = client.query(
    "What are the latest developments in AI?",
    config=config
)
```

## Available Models

### Language Models
- **Claude**: `claude-3.5`, `claude-3.7`, `claude-4-opus`, `claude-4-sonnet`
- **GPT**: `gpt-4o`, `gpt-4o-mini`, `gpt-o3-mini`, `o3-full`, `o3-pro`
- **Gemini**: `gemini-2.0-flash`, `gemini-2.5-pro`, `gemini-2.5-flash-lite`
- **DeepSeek**: `deepseek-v3`, `deepseek-r1`
- **Open Models**: `llama-3.3-70b`, `qwen3-32b`, `grok-v3`, `grok-v4`
- And 40+ more!

### Image Generation
- **gpt-image-1**: OpenAI's DALL-E for image generation

## API Reference

### T3Client

#### `__init__(cookies: str = None, convex_session_id: str = None)`
Initialize the client with credentials.

#### `from_env() -> T3Client`
Create a client from environment variables `T3_COOKIES` and `T3_SESSION_ID`.

#### `init() -> bool`
Initialize the connection to t3.chat. Returns `True` if successful.

#### `query(prompt: str, model: str = None, image_path: str = None, config: Config = None, new_conversation: bool = False) -> str`
Send a query to an AI model.

**Parameters:**
- `prompt`: The text prompt to send
- `model`: Model to use (defaults to "claude-3.7")
- `image_path`: Optional path to image file to attach
- `config`: Optional configuration for reasoning and search
- `new_conversation`: Whether to start a new conversation

**Returns:** String response from the AI

#### `set_credentials(cookies: str, convex_session_id: str)`
Set authentication credentials.

#### `set_model(model: str)`
Set the default model to use.

#### `new_conversation()`
Start a new conversation thread.

#### `get_messages() -> List[Message]`
Get all messages in the current conversation.

#### `clear_messages()`
Clear conversation history.

### Config

Configuration for AI requests.

**Attributes:**
- `include_search: bool` - Enable web search (default: False)
- `reasoning_effort: ReasoningEffort` - Reasoning level (default: LOW)

### ReasoningEffort

Enum for reasoning effort levels:
- `ReasoningEffort.LOW`
- `ReasoningEffort.MEDIUM`
- `ReasoningEffort.HIGH`

## Examples

See `example.py` for complete examples including:
- Basic queries
- Multi-turn conversations
- Different models
- Advanced configuration
- Image attachments

Run the examples:

```bash
python example.py
```

## Important Notes

- ⚠️ **Paid subscription required** - Only works with paid t3.chat accounts
- ⚠️ **Cookies expire** - You'll need to refresh them periodically
- ⚠️ **Rate limits** - Respect t3.chat's usage limits
- ⚠️ **Keep secure** - Don't commit credentials to git or share them publicly

## Project Structure

```
t3-python-client/
├── t3_client.py              # Main client implementation
├── extract_credentials.html   # Bookmarklet for credential extraction
├── example.py                 # Usage examples
├── README.md                  # This file
├── LICENSE                    # MIT License
└── .gitignore                # Git ignore file
```

## Troubleshooting

### "Credentials not set" Error
Make sure you've set the environment variables or called `set_credentials()`:
```python
client.set_credentials(cookies, session_id)
```

### "Connection failed"
- Verify you have a paid t3.chat subscription
- Check that your cookies and session ID are current
- Try refreshing your credentials

### Empty Response
- The credentials may have expired - extract new ones
- The model may be temporarily unavailable - try a different one

## Attribution

This project is a derivative work based on [t3router](https://github.com/vibheksoni/t3router) by [@vibheksoni](https://github.com/vibheksoni).

- **Original Work**: [t3router](https://github.com/vibheksoni/t3router) (Rust implementation)
- **Original Author**: [@vibheksoni](https://github.com/vibheksoni)
- **This Work**: Python port with additional features

## License

MIT License - see [LICENSE](LICENSE) file for details.

This project maintains the same MIT license as the original t3router project.

## Disclaimer

This project is not affiliated with or endorsed by t3.chat. It is an independent client implementation for educational and personal use.

Use this tool responsibly and in accordance with t3.chat's terms of service. The authors take no responsibility for any actions taken against your account.

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## Support

For issues or questions:
1. Check the troubleshooting section above
2. Review the example code in `example.py`
3. Open an issue on GitHub

## Acknowledgments

- Thanks to [@vibheksoni](https://github.com/vibheksoni) for the original [t3router](https://github.com/vibheksoni/t3router) implementation
- Thanks to the t3.chat team for providing access to multiple AI models

---

**Ready to get started?**

1. ✅ Extract credentials with the bookmarklet (`extract_credentials.html`)
2. ✅ Set environment variables
3. ✅ Run `python example.py`
4. ✅ Start using 50+ AI models!
