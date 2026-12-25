# Claude Streamlit Chat

A web-based chat interface for the Anthropic Claude API, built as 
Project 2 in my AI engineering journey.

Live demo: https://claude-streamlit-chat-ben.streamlit.app *(coming after deployment)*

## What it does

A browser chat interface where you type questions and Claude responds. 
Unlike my first project (a one-off command-line chat), this one:

- Remembers the full conversation in the session
- Has a proper chat UI with message history
- Includes a "Clear chat" button to reset
- Can be deployed to the public web via Streamlit Community Cloud
- Handles both local `.env` secrets and Streamlit production secrets

## Tech stack

- Python 3.14
- `streamlit` for the web interface
- `anthropic` SDK for the Claude API
- `python-dotenv` for local secrets
- Streamlit Community Cloud for deployment

## Setup (to run locally)

1. Clone the repo
   ```bash
   git clone https://github.com/benjaminmatthews890-lgtm/claude-streamlit-chat.git
   cd claude-streamlit-chat
   ```

2. Create a virtual environment and activate it
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

3. Install dependencies
   ```bash
   pip install streamlit anthropic python-dotenv
   ```

4. Add your Anthropic API key
   ```bash
   cp .env.example .env
   ```
   Edit `.env` and replace `your-key-here` with your real API key from 
   [console.anthropic.com](https://console.anthropic.com).

5. Run
   ```bash
   streamlit run app.py
   ```

The app opens at http://localhost:8501.

## What I learned

### Technical
- Streamlit's `session_state` for persisting data across reruns
- `st.chat_message` and `st.chat_input` for proper chat interfaces
- Sending full conversation history to the API for multi-turn memory
- Handling secrets in two different environments (local `.env` vs Streamlit Cloud secrets)
- The difference between a script that runs once and a web app that handles multiple user interactions

### Process
- Building on top of an existing project rather than starting from scratch
- Splitting Project 2 from Project 1 by creating a separate repo rather than nesting
- Keeping `.gitignore` configured before writing any code that touches secrets

## What's next

Project 3 will apply this stack to a specific real-world problem — likely 
in the Australian construction and property space, since that's the niche 
I'm building toward.