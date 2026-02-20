# MCP Arena 📚

Welcome to the **MCP Arena** project! This repository hosts a simple Python-based setup for running local Model Context Protocol (MCP) agents and playgrounds. Whether you're exploring MCP tutorials or building your own agents, this README will help you get started.

---

## 🚀 Getting Started

Follow these steps to set up and run the project on your local machine.

### Prerequisites

- Python 3.10 or newer
- `git` (optional, for cloning the repository)
- Virtual environment (recommended)

### Installation

1. **Clone the repository** (if you haven't already):
   ```bash
   git clone https://github.com/yourusername/your-repo.git
   cd Youtube-Videos
   ```

2. **Create and activate a virtual environment** (optional but recommended):
   ```bash
   python -m venv .venv
   # Windows PowerShell
   .\.venv\Scripts\Activate.ps1
   # Windows cmd
   .\.venv\Scripts\activate.bat
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

### Running the Application

There are two primary entry points in the workspace:

- `local-mcp.py` – Starts a local Model Context Protocol server.
- `agent.py` – Launches an example agent that connects to the MCP server.

Run the required script from your activated environment:

```bash
python local-mcp.py
```

In a separate terminal:

```bash
python agent.py
```

The agent should register and begin communicating with the local MCP server.

---

## 📁 Project Structure

```
Youtube-Videos/
├── agent.py            # sample agent implementation
├── local-mcp.py        # local MCP server launcher
├── requirements.txt    # Python dependencies
├── readme.md           # this file
└── project-tutorial/   # virtual environment directory (gitignored)
```

> 🗒️ The `project-tutorial` folder contains a self-contained virtual environment and is generally excluded from source control.

---

## 🤝 Contributing

Contributions are welcome! Feel free to:

- Open issues for bugs or feature requests
- Submit pull requests with improvements or new agents
- Add documentation or examples

Please follow standard Python style guidelines and include tests when appropriate.


Happy hacking and exploring MCP! 🎯

