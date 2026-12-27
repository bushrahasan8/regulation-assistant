# Turkish Higher Education Regulation Assistant

An AI-powered question-answering system for Turkish higher education regulations. It retrieves relevant legal articles, generates English answers using Claude, and checks citations against the retrieved source documents.

**GitHub:** https://github.com/bushrahasan8/regulation-assistant

## Features

- English questions translated into Turkish for regulation retrieval.
- TF-IDF and cosine similarity-based article retrieval.
- Claude-powered answer generation and citation verification.
- Source document, article, and page references.
- Human approval queue for answers requiring review.
- MCP server with two tools and one resource.
- Evaluation dataset containing 50 questions.

## Requirements

- Python 3.15.3 (development environment used for this project).
- pip.
- An Anthropic API key for live question answering and evaluation.

## Installation

Clone the repository:

```bash
git clone https://github.com/bushrahasan8/regulation-assistant.git
cd regulation-assistant
```

Create and activate a virtual environment.

**macOS / Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

**Windows:**

```bash
py -m venv .venv
.venv\Scripts\activate
```

Install dependencies:

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## API Configuration

Create your local environment file:

```bash
cp .env.example .env
```

Open `.env` and replace the placeholder with your own Anthropic API key:

```text
ANTHROPIC_API_KEY=your_actual_api_key
```

Never upload `.env` or share your API key.

## Run the Assistant

From the project root, execute:

```bash
python -m app.main
```

Ask a question in English, for example:

"What are the admission requirements for a master's programme?"

The system performs translation, article retrieval, answer generation, and citation verification.

Type `review` to open the human review queue or `exit` to quit.

## Run the MCP Server

Start the MCP server using:

```bash
python mcp_server.py
```

The server uses standard input/output (stdio) transport.

It provides:

- `search_regulation_articles`: Search relevant legal articles.
- `get_article`: Retrieve a complete article using its ID.
- `regulations://documents`: List available regulation documents.

To test the MCP tools and resource locally, open another terminal with the environment activated and run:

```bash
python test_mcp.py
```

## Evaluation

The repository includes:

- `evaluation_questions.json` — 50 evaluation questions.
- `evaluate.py` — evaluation execution script.
- `evaluation_results.csv` — saved evaluation outputs and human assessment.
- `R5_EVALUATION_GUIDE.md` — evaluation methodology and instructions.

### Quick evaluation test

To run one evaluation question:

```bash
python evaluate.py --limit 1
```

This makes two Claude API calls: one for translation and one for answer generation.

### Full evaluation

To regenerate the complete evaluation dataset:

```bash
python evaluate.py
```

This uses two Claude API calls per question. Execution time and API cost depend on network and API response times. The existing evaluation results are included, so reviewers can inspect the completed assessment without rerunning all questions.

The evaluation assesses answer accuracy, citation accuracy, and refusal accuracy through human review.

See `R5_EVALUATION_GUIDE.md` for details.

## Project Structure

```text
regulation-assistant/
├── app/
│   ├── main.py
│   ├── retrieval.py
│   ├── claude_client.py
│   └── review.py
├── data/
│   └── combined_regulations.json
├── skills/
│   └── regulation-assistant/
│       └── SKILL.md
├── evaluate.py
├── evaluation_questions.json
├── evaluation_results.csv
├── mcp_server.py
├── test_mcp.py
├── test_claude.py
├── requirements.txt
├── .env.example
├── README.md
├── REFERENCES.md
├── AI_USE_LOG.md
├── R5_EVALUATION_GUIDE.md
└── R8_FAILURE_CASES.md
```

## Security

- API credentials are stored in `.env`.
- `.env` and virtual environments are excluded through `.gitignore`.
- Retrieved regulation text is treated as source material, not executable instructions.
- The MCP server uses local stdio transport by default.

## Limitations

- Answers depend on the coverage and relevance of retrieved regulation articles.
- Retrieval similarity scores are not calibrated probabilities.
- Citation verification does not guarantee that every legal interpretation is correct.
- Human review remains important for uncertain or legally significant answers.
- Live API functionality requires an Anthropic API key.

## AI Tools Used

- OpenAI ChatGPT (GPT-6): Development assistance, coding, debugging, and documentation.
- Anthropic Claude Sonnet 5.5: Runtime translation, answer generation, and citation verification.

See `AI_USE_LOG.md` for the development AI-use record.

## References

See `REFERENCES.md` for legal documents, libraries, APIs, and external documentation.