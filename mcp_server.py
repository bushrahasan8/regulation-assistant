
"""MCP server for the Turkish Higher Education Regulation Assistant."""

import json

from mcp.server.mcpserver import MCPServer
from app.retrieval import search_regulations, articles


# Create the MCP server
mcp = MCPServer(
    "Regulation Assistant",
    instructions=(
        "Search Turkish higher education regulations and retrieve "
        "original legal articles. Always identify the source document "
        "and article number."
    ),
    version="1.0.0"
)


# TOOL 1: Search relevant regulation articles
@mcp.tool()
def search_regulation_articles(question: str, top_k: int = 5) -> str:
    """Search the regulation database for articles relevant to a question."""

    if not question.strip():
        return "Please provide a question."

    top_k = max(1, min(top_k, 10))

    results = search_regulations(question, top_k=top_k)

    output = []

    for result in results:
        output.append(
            f"""
Document: {result['document_name']}
Article: {result['article_label']}
Article ID: {result['article_id']}
Pages: {result['start_page']}-{result['end_page']}
Similarity score: {result['score']}

Text:
{result['text']}

--------------------------------
"""
        )

    return "\n".join(output)


# TOOL 2: Retrieve one complete article
@mcp.tool()
def get_article(article_id: str) -> str:
    """Retrieve the complete text of an article using its article ID."""

    for article in articles:
        if str(article["article_id"]) == str(article_id):
            return f"""
Document: {article['document_name']}
Institution: {article['institution']}
Article: {article['article_label']}
Article ID: {article['article_id']}
Pages: {article['start_page']}-{article['end_page']}

Full article text:
{article['text']}
"""

    return f"No article found with ID: {article_id}"


# RESOURCE: List available regulation documents
@mcp.resource("regulations://documents")
def list_regulation_documents() -> str:
    """List all regulation documents available in the database."""

    documents = {}

    for article in articles:
        name = article["document_name"]

        if name not in documents:
            documents[name] = {
                "document_name": name,
                "institution": article["institution"],
                "source_type": article["source_type"]
            }

    return json.dumps(
        list(documents.values()),
        ensure_ascii=False,
        indent=2
    )


# Start the MCP server
if __name__ == "__main__":
    mcp.run()
