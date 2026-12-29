# Course-to-Project Mapping

| No. | Course | Course Part | Application in the Regulation Assistant Project | Evidence |
|---|---|---|---|---|
| 1 | Claude 101 | AI Foundations | Applied foundational knowledge of Claude's conversational capabilities and API-based interaction when designing the regulation question-answering workflow. | `app/claude_client.py`; report, System Design |
| 2 | AI Fluency: Framework & Foundations | AI Foundations | Applied AI fluency principles by distinguishing AI-generated answers from verified legal source material and requiring citations for responses. | `skills/regulation-assistant/SKILL.md`; report, Deployment and Safety |
| 3 | AI Capabilities and Limitations | AI Foundations | Identified limitations of retrieval and language-model answers, including irrelevant retrieval, incomplete answers and citation-verification limitations. | `R8_FAILURE_CASES.md`; report, Capabilities and Limitations |
| 4 | Introduction to Claude Cowork | Productivity & Building | Used AI-assisted productivity concepts to organize project tasks, documentation and development activities. | `AI_USE_LOG.md`; project documentation |
| 5 | Claude Code 101 | Productivity & Building | Applied structured AI-assisted coding and project-organization practices when developing and reviewing the Python application. | `AI_USE_LOG.md`; project source code |
| 6 | Claude Code in Action | Productivity & Building | Applied iterative development and debugging practices to improve the application and resolve implementation issues. | `R8_FAILURE_CASES.md`; `app/` |
| 7 | Building with the Claude API | Productivity & Building | Integrated the Claude API for question translation, answer generation and citation verification. | `app/claude_client.py` |
| 8 | Introduction to Agent Skills | Agentic AI | Created a domain-specific Agent Skill defining regulation-answering instructions, source handling, citation rules and refusal behaviour. | `skills/regulation-assistant/SKILL.md` |
| 9 | Introduction to Subagents | Agentic AI | Applied role-based task decomposition through sequential translation, retrieval, answer-generation and citation-verification stages. | `app/main.py`; report, System Design |
| 10 | Introduction to Model Context Protocol (MCP) | Agentic AI | Developed a custom MCP server exposing regulation search and article retrieval tools, together with a regulation-document resource. | MCP server source code |
| 11 | Model Context Protocol: Advanced Topics | Agentic AI | Applied MCP integration concepts by exposing structured regulation information through MCP tools and a resource for use by an MCP client. | MCP server source code; report, System Design |
| 12 | Introduction to Evals | Enterprise & Production | Designed a 50-question evaluation set and evaluation script to assess answer correctness, citation correctness and refusal behaviour. | `evaluation_questions.json`; evaluation script; `evaluation_results.csv` |
| 13 | Building Effective Human-Agent Teams (Beta) | Enterprise & Production | Implemented a human review queue that routes uncertain or unverified answers for human approval, rejection or review. | Human review implementation in `app/main.py`; report, System Design |
| 14 | Deploying Claude Enterprise with Confidence | Enterprise & Production | Applied deployment and safety principles through environment-based API-key configuration, secret exclusion, documented limitations and safety instructions. | `.env.example`; `.gitignore`; `README.md`; report, Deployment and Safety |

**Note:** The project uses sequential role-based stages rather than independently executing autonomous subagents. The mapping describes the application of course concepts, not a claim that every course-specific product was directly used.