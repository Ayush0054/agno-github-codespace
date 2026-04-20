# agno-github-codespace

A minimal AgentOS app (agent + team + workflow, no database) ready to run on GitHub Codespaces.

## Run on Codespaces

1. Push this repo to GitHub.
2. Click **Code → Create codespace on main**.
3. Once the container finishes building, set your key:
   ```bash
   export OPENAI_API_KEY=sk-...
   ```
   (Or add it as a Codespaces secret named `OPENAI_API_KEY`.)
4. Start the server:
   ```bash
   python main.py
   ```
5. Open the forwarded port **7777** — Codespaces will show a preview URL.

## Run locally

```bash
pip install -r requirements.txt
cp .env.example .env      # then fill in OPENAI_API_KEY
python main.py
```

Visit `http://localhost:7777/config` to see the available agents, teams, and workflows.

## What's inside

- **Research Agent** — web search via DuckDuckGo
- **Writer Agent** — turns research into an article
- **Content Team** — coordinates both agents
- **Content Workflow** — research → write pipeline
