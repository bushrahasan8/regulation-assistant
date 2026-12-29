# Course-to-Project Mapping

| No. | Course | Course Part | How I applied it in my project | Evidence |
|---|---|---|---|---|
| 1 | Claude 101 | AI Foundations | Learned the basic capabilities of Claude and used Claude in the regulation question-answering project. | `app/claude_client.py` |
| 2 | AI Fluency: Framework & Foundations | AI Foundations | Used AI responsibly and checked generated answers against the original regulation documents. | `skills/regulation-assistant/SKILL.md` |
| 3 | AI Capabilities and Limitations | AI Foundations | Identified problems such as incorrect retrieval, incomplete answers and citation errors. | `R8_FAILURE_CASES.md` |
| 4 | Introduction to Claude Cowork | Productivity & Building | Learned how AI can support productivity and project-related tasks. | `AI_USE_LOG.md` |
| 5 | Claude Code 101 | Productivity & Building | Learned about AI-assisted coding and applied coding assistance during project development. | `AI_USE_LOG.md` |
| 6 | Claude Code in Action | Productivity & Building | Applied iterative coding and debugging practices while developing the project. | `AI_USE_LOG.md` |
| 7 | Building with the Claude API | Productivity & Building | Connected the Claude API to translate questions, generate answers and verify citations. | `app/claude_client.py` |
| 8 | Introduction to Agent Skills | Agentic AI | Created a Skill file containing instructions for answering questions about higher-education regulations. | `skills/regulation-assistant/SKILL.md` |
| 9 | Introduction to Subagents | Agentic AI | Divided the question-answering process into translation, retrieval, answer generation and citation verification stages. | `app/main.py` |
| 10 | Introduction to Model Context Protocol (MCP) | Agentic AI | Created an MCP server with tools for searching regulations and retrieving individual articles, along with a resource. | MCP server source code |
| 11 | Model Context Protocol: Advanced Topics | Agentic AI | Applied MCP concepts when structuring and exposing regulation information through the server's tools and resource. | MCP server source code |
| 12 | Introduction to Evals | Enterprise & Production | Created an evaluation dataset and script to assess answer accuracy, citation accuracy and refusal accuracy. | `evaluation_questions.json`, evaluation script, `evaluation_results.csv` |
| 13 | Building Effective Human-Agent Teams (Beta) | Enterprise & Production | Implemented a human review queue where uncertain answers can be reviewed, approved or rejected. | `app/main.py` |
| 14 | Deploying Claude Enterprise with Confidence | Enterprise & Production | Applied basic security practices, including environment-based API-key configuration and excluding secrets from GitHub. | `.env.example`, `.gitignore`, `README.md` |