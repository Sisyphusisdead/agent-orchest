# 🤖 AI Agent Orchestrator

A multi-personality AI agent with voice, tools, and real-time capabilities.

## Features

- 🎭 **Multiple Personalities**: Assistant, Aria (Companion), Blaze (Roaster)
- 🔍 **Web Search**: Real-time search using Tavily
- 🧮 **Calculator**: Math calculations
- 📄 **File Operations**: Read and write files
- 📧 **Email**: Send emails via Gmail
- 🎨 **Image Generation**: Create images from text prompts
- 🎙️ **Voice Output**: Text-to-speech with Kokoro TTS

## Setup

1. **Clone the repo**

   ```bash
   git clone https://github.com/yourusername/agent-orchest.git
   cd agent-orchest
   ```

2. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

3. **Configure API keys**

   ```bash
   cp .env.example .env
   # Edit .env with your API keys
   ```

4. **Get your API keys**
   - [Groq](https://console.groq.com) - Free LLM API
   - [Tavily](https://app.tavily.com) - Free search API
   - Gmail App Password (optional, for email)

5. **Run**
   ```bash
   python main.py
   ```

## Usage

Select a mode at startup:

- **1. Assistant** - Professional helper with all tools
- **2. Aria (Companion)** - Friendly AI companion with voice
- **3. Blaze (Roaster)** - Sarcastic roaster (for fun!)

### Commands

- `quit` - Exit
- `switch` - Change personality mode
- `voice` - Toggle voice on/off

## License

MIT
