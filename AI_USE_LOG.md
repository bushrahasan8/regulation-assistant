# R9 – AI Use Log

## 1. Purpose

This document records the use of artificial intelligence tools during the development, implementation, testing, and documentation of the Regulation Question-Answering Assistant.

AI tools were used for development assistance and as components of the implemented application. All generated suggestions were reviewed, tested, and adapted before being included in the project.

## 2. AI Tools Used

**ChatGPT**
- Provider: OpenAI
- Model: GPT-6
- Purpose: Project planning, architecture design, Python coding assistance, debugging, evaluation guidance, and documentation.

**Claude API**
- Provider: Anthropic
- Model: Claude Sonnet 5.5
- Model identifier: `claude-sonnet-5-5`
- Purpose: English-to-Turkish question translation, regulation-based answer generation, and citation verification within the application.

**Development period:** 24–26 December 2026.

## 3. AI-Assisted Development Activities

### 3.1 Project Architecture

**Request:** Help design a regulation question-answering assistant based on the project requirements.

**AI assistance:** Suggested a modular architecture containing document retrieval, answer generation, MCP integration, evaluation, and human review components.

**Developer contribution:** Reviewed and adapted the architecture to meet the project requirements.

### 3.2 Data Processing

**Request:** Help extract and organize Turkish higher education regulations from PDF documents.

**AI assistance:** Provided guidance on PDF extraction, article identification, metadata preservation, and JSON organization.

**Developer contribution:** Implemented and tested the extraction process using Google Colab.

### 3.3 Information Retrieval

**Request:** Help implement a local search system for Turkish regulation articles.

**AI assistance:** Provided guidance on TF-IDF vectorization, cosine similarity, and retrieval ranking.

**Developer contribution:** Implemented and tested the retrieval system using the regulation dataset.

### 3.4 Claude API Integration

**Request:** Help connect the Python application to the Claude API.

**AI assistance:** Provided guidance on API integration, environment-variable configuration, and response extraction.

**Developer contribution:** Integrated the Anthropic API and tested the selected model.

### 3.5 MCP Server

**Request:** Help implement an MCP server with at least two tools and one resource.

**AI assistance:** Provided implementation examples and guidance on MCP server structure.

**Developer contribution:** Adapted the implementation to the installed MCP SDK and tested the tools and resource locally.

### 3.6 Agent Skill

**Request:** Help create domain-specific instructions for answering Turkish higher education regulation questions.

**AI assistance:** Suggested instructions covering legal sources, citation requirements, unanswerable questions, conflicting regulations, and prompt-injection protection.

**Developer contribution:** Created and integrated the `SKILL.md` file.

### 3.7 Evaluation System

**Request:** Help prepare an evaluation dataset and evaluation script.

**AI assistance:** Provided guidance on answerable and unanswerable questions, expected answers, citation checking, and evaluation metrics.

**Developer contribution:** Reviewed the evaluation questions, executed the evaluation, and manually graded the recorded results.

### 3.8 Human Approval Checkpoint

**Request:** Help implement a human review queue for uncertain answers.

**AI assistance:** Suggested a review workflow with pending records, approval and rejection decisions, and reviewer notes.

**Developer contribution:** Implemented and tested the review functionality locally.

### 3.9 Security and Privacy

**Request:** Help review API-key protection, Git exclusions, and prompt-injection risks.

**AI assistance:** Suggested security checks and documentation.

**Developer contribution:** Checked the environment-variable configuration, `.gitignore`, MCP transport, and prompt-injection instructions.

### 3.10 Failure Analysis and Documentation

**Request:** Help identify and document observed system failures.

**AI assistance:** Organized development and evaluation problems into structured failure reports.

**Developer contribution:** Reviewed the documented cases and saved them in `R8_FAILURE_CASES.md`.

## 4. AI Use During Application Execution

Claude Sonnet 5.5 is integrated into the application through the Anthropic API.

It performs three main operations:

1. Translates English questions into Turkish for regulation retrieval.
2. Generates English answers using retrieved Turkish regulation articles.
3. Verifies whether generated citations match the supplied documents and articles.

The retrieval system itself uses locally executed TF-IDF and cosine similarity.

## 5. Human Oversight and Responsibility

AI-generated suggestions were not accepted automatically.

The developer reviewed and adapted code, performed local tests, checked MCP functionality, manually evaluated generated answers, investigated failures, and implemented the human approval mechanism.

The developer is responsible for the final implementation, evaluation, and submitted project.

## 6. Limitations of AI Assistance

Some AI-generated suggestions required correction or adaptation during development. Examples included MCP SDK compatibility issues, response-block handling errors, retrieval ranking problems, and incomplete generated answers.

These issues were investigated and documented in `R8_FAILURE_CASES.md`.

## 7. Transparency Statement

AI tools supported the development process and are also part of the implemented application.

Their contributions are disclosed separately to distinguish development assistance from runtime system functionality.

The evaluation results are based on recorded application outputs and manual review.
## 8. Claude app assistance (27-30 December 2026)

Claude Sonnet 5.6 (Claude app) helped revise and simplify the report, prepare its LaTeX source, figures and tables, calculate confidence intervals and retrieval measures, check the report against the code, write `rerun_small.py` and the translation fix, and suggest grades for the five rerun answers. I reviewed this work.
