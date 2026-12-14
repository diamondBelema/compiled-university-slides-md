---
title: Compiled University Slides MCP
emoji: 📚
colorFrom: blue
colorTo: green
sdk: gradio
python_version: '3.12'
app_file: app.py
pinned: false
---

# MCP server for compiled-university-slides-md

A token-light [MCP](https://modelcontextprotocol.io) server over the
[lecture-notes corpus](https://github.com/diamondBelema/compiled-university-slides-md)
(anatomy, biochemistry, physiology, community medicine, 100-level basic
sciences, past exam papers — 572 documents, ~17,400 pages and growing;
query `corpus_stats` for live counts).

Instead of an agent cloning the whole repo (~2M tokens, GitHub rate
limits), the server holds one indexed copy (SQLite FTS5) and returns only
relevant snippets and single pages — typically a few hundred tokens per query.

## Tools

| Tool | What it returns |
|---|---|
| `search_notes(query, course?, limit?)` | Ranked snippets with title, path, course, topic path (e.g. `Physiology > Renal Physiology`) and page number |
| `browse_topics(course?, contains?, limit?)` | Course → topic hierarchy with document/page counts per topic |
| `get_page(path, page, kind?)` | Full text of one `## Page N` (or `## Section N`) |
| `list_documents(course?, topic?, limit?)` | Document listing filtered by course/topic |
| `corpus_stats()` | Document/page counts per course |

## Connect Claude to it

**Claude Code**

```bash
claude mcp add --transport http slides-search https://diamondbelema-slides-mcp.hf.space/mcp
```

**claude.ai** — Settings → Connectors → *Add custom connector*, paste the
same `https://…/mcp` URL.

**Any MCP client** — Streamable HTTP endpoint: `https://diamondbelema-slides-mcp.hf.space/mcp`
(no auth; the corpus is public). Health check: `GET /`.

## Deploy on Hugging Face Spaces (free)

1. Create a free account at [huggingface.co](https://huggingface.co).
2. *New Space* → name it (e.g. `slides-mcp`), SDK **Gradio**, blank template.
   (Gradio Spaces are included in HF's free tier — 2 per free account — while
   Docker Spaces now require a paid plan. Our app draws no Gradio UI; it
   serves MCP on the Space port instead.)
3. Push this folder's contents into the Space repo:

   ```bash
   git clone https://huggingface.co/spaces/<username>/<space-name>
   cp -r mcp-server/* <space-name>/
   cd <space-name> && cp server.py app.py && rm server.py  # HF scans app.py
   git add -A && git commit -m "AI MCP server" && git push
   ```

   (Password prompt = an access token from *Settings → Access Tokens*.)
4. Wait for the build; the endpoint is `https://<username>-<space>.hf.space/mcp`.

The server downloads the corpus tarball from GitHub at startup and indexes
it in memory (~seconds). Restart/redeploy the Space to pick up new notes.

## Run locally

```bash
cd mcp-server
uv sync
CORPUS_DIR=.. PORT=8000 uv run python server.py
# endpoint: http://localhost:8000/mcp
```
