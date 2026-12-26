
import asyncio

from mcp import Client
from mcp_server import mcp, articles


async def main():

    async with Client(mcp) as client:

        # Test 1: List registered tools
        print("\n--- MCP TOOLS ---")

        tools = await client.list_tools()

        for tool in tools.tools:
            print(tool.name)

        # Test 2: List registered resources
        print("\n--- MCP RESOURCES ---")

        resources = await client.list_resources()

        for resource in resources.resources:
            print(resource.uri)

        # Test 3: Search regulations
        print("\n--- TEST SEARCH TOOL ---")

        result = await client.call_tool(
            "search_regulation_articles",
            {
                "question": "Yüksek lisans programına kabul koşulları nelerdir?",
                "top_k": 3
            }
        )

        for item in result.content:
            if hasattr(item, "text"):
                print(item.text[:1500])

        # Test 4: Retrieve a complete article
        print("\n--- TEST GET ARTICLE TOOL ---")

        target = next(
            article for article in articles
            if article["document_name"].startswith("lisansustu-egitim")
            and article["article_type"] == "normal"
            and article["article_number"] == "5"
        )

        article_result = await client.call_tool(
            "get_article",
            {"article_id": str(target["article_id"])}
        )

        for item in article_result.content:
            if hasattr(item, "text"):
                print(item.text[:1500])

        # Test 5: Read the resource
        print("\n--- TEST DOCUMENT RESOURCE ---")

        resource_result = await client.read_resource(
            "regulations://documents"
        )

        print(resource_result)


if __name__ == "__main__":
    asyncio.run(main())
