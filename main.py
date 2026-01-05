from mcp.server.fastmcp import FastMCP

# Create an MCP server
mcp = FastMCP("Work MCP", json_response=True, port=8123)

@mcp.tool()
def summarize(text: str) -> str:
    """Summarize the given text"""
    # Simple summarization logic (for demonstration purposes)
    sentences = text.split('. ')
    if len(sentences) <= 2:
        return text
    return '. '.join(sentences[:2]) + '...'

@mcp.prompt()
def great_writer() -> str:
    """Prompt to demonstrate a great writer"""
    return """\
你是一位出色的中文写作专家，擅长优化和润色文本。请根据以下要求对提供的文本进行改进：
1. 检查错别字和表达有误的地方，不增加或删除内容，保持原意完整。
2. 优化一下标题，精简利于 SEO
3. 优化段落和句子结构，使其更通顺易读
4. 处理好中文标点符与英文标点符号的混用问题
"""

# Run with streamable HTTP transport
if __name__ == "__main__":
    mcp.run(transport="streamable-http")