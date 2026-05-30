from mcp.server.fastmcp import FastMCP
from pydantic import Field

# =====================================================
# CREATE MCP SERVER
# =====================================================

mcp = FastMCP("DocumentMCP")

# =====================================================
# SAMPLE DOCUMENTS
# =====================================================

docs = {
    "deposition.md": "This deposition covers the testimony of Angela Smith, P.E.",
    "report.pdf": "The report details the state of a 20m condenser tower.",
    "financials.docx": "These financials outline the project's budget and expenditures.",
    "outlook.pdf": "This document presents the projected future performance of the system.",
    "plan.md": "The plan outlines the steps for the project's implementation.",
    "spec.txt": "These specifications define the technical requirements for the equipment.",
}

# =====================================================
# TOOLS
# =====================================================

@mcp.tool()
def read_document(
    doc_id: str = Field(description="ID of the document to read")
) -> str:
    """Read the contents of a document."""

    if doc_id not in docs:
        raise ValueError(f"Document '{doc_id}' not found")

    return docs[doc_id]


@mcp.tool()
def edit_document(
    doc_id: str = Field(description="ID of the document"),
    old_str: str = Field(description="Text to replace"),
    new_str: str = Field(description="Replacement text")
) -> str:
    """Replace text inside a document."""

    if doc_id not in docs:
        raise ValueError(f"Document '{doc_id}' not found")

    docs[doc_id] = docs[doc_id].replace(old_str, new_str)

    return f"{doc_id} updated successfully."


# =====================================================
# RESOURCES
# =====================================================

@mcp.resource("docs://documents")
def list_documents() -> str:
    return "\n".join(docs.keys())


@mcp.resource("docs://documents/{doc_id}")
def get_document(doc_id: str) -> str:
    if doc_id not in docs:
        raise ValueError(f"Document '{doc_id}' not found")

    return docs[doc_id]


# =====================================================
# MAIN
# =====================================================
@mcp.prompt()
def summarize_document(doc_id: str) -> str:
    """Summarize a document."""

    return f"""
Please summarize the document with ID: {doc_id}.

Include:
- Main purpose
- Key points
- Important details
"""

if __name__ == "__main__":
    mcp.run()