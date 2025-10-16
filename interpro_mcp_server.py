#!/usr/bin/env python3
"""
InterPro MCP Server
Model Context Protocol server that exposes InterPro API functions as tools
"""

import logging
from contextlib import asynccontextmanager
from typing import AsyncIterator, Optional

from mcp.server.fastmcp import FastMCP
from interpro_api import (
    get_entry,
    get_protein,
    get_structure,
    get_set,
    get_taxonomy,
    get_proteome
)

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("InterProMCPServer")


@asynccontextmanager
async def server_lifespan(server: FastMCP) -> AsyncIterator[dict]:
    """Server lifespan manager"""
    try:
        logger.info("Starting InterPro MCP server")
        yield {}
    finally:
        logger.info("InterPro MCP server shut down")


# Initialize FastMCP server
mcp = FastMCP(
    "InterProMCPServer",
    instructions="InterPro API integration for retrieving protein domain, structure, and taxonomy data",
    lifespan=server_lifespan
)


@mcp.tool()
def interpro_get_entry(
    source: Optional[str] = None,
    accession: Optional[str] = None,
    page_size: int = 20,
    extra_fields: Optional[str] = None
) -> str:
    """
    Retrieve entry data from InterPro API.

    Entries represent predicted functional and structural domains on proteins from
    databases like InterPro, Pfam, CDD, CATH-Gene3D, HAMAP, PANTHER, etc.

    Args:
        source: Database source (e.g., 'interpro', 'pfam', 'cdd', 'cathgene3d', 'hamap',
                'panther', 'prints', 'prosite', 'smart', 'ssf'). If None, returns counts.
        accession: Specific entry accession (e.g., 'IPR000001', 'PF00001').
        page_size: Number of results per page (default: 20, max: 200).
        extra_fields: Comma-separated list of additional fields.

    Returns:
        JSON string containing the API response
    """
    import json
    result = get_entry(source=source, accession=accession, page_size=page_size, extra_fields=extra_fields)
    return json.dumps(result, indent=2)


@mcp.tool()
def interpro_get_protein(
    source: Optional[str] = None,
    accession: Optional[str] = None,
    page_size: int = 20,
    extra_fields: Optional[str] = None
) -> str:
    """
    Retrieve protein data from InterPro API.

    Proteins represent protein sequences from UniProtKB (reviewed and unreviewed).

    Args:
        source: Database source ('uniprot', 'reviewed', or 'unreviewed'). If None, returns counts.
        accession: Specific protein accession (e.g., 'P04637' for p53).
        page_size: Number of results per page (default: 20, max: 200).
        extra_fields: Comma-separated list of additional fields.

    Returns:
        JSON string containing the API response
    """
    import json
    result = get_protein(source=source, accession=accession, page_size=page_size, extra_fields=extra_fields)
    return json.dumps(result, indent=2)


@mcp.tool()
def interpro_get_structure(
    source: Optional[str] = None,
    accession: Optional[str] = None,
    page_size: int = 20,
    extra_fields: Optional[str] = None
) -> str:
    """
    Retrieve structure data from InterPro API.

    Structures represent macromolecular structures from PDB involving proteins.

    Args:
        source: Database source ('pdb' for Protein Data Bank). If None, returns counts.
        accession: Specific PDB ID (e.g., '1UBQ' for ubiquitin).
        page_size: Number of results per page (default: 20, max: 200).
        extra_fields: Comma-separated list of additional fields.

    Returns:
        JSON string containing the API response
    """
    import json
    result = get_structure(source=source, accession=accession, page_size=page_size, extra_fields=extra_fields)
    return json.dumps(result, indent=2)


@mcp.tool()
def interpro_get_set(
    source: Optional[str] = None,
    accession: Optional[str] = None,
    page_size: int = 20,
    extra_fields: Optional[str] = None
) -> str:
    """
    Retrieve set data from InterPro API.

    Sets describe relationships between entries (e.g., Pfam clans, CDD families).

    Args:
        source: Database source (e.g., 'pfam', 'cdd', 'pirsf'). If None, returns counts.
        accession: Specific set accession (e.g., 'CL0001' for Pfam clans).
        page_size: Number of results per page (default: 20, max: 200).
        extra_fields: Comma-separated list of additional fields.

    Returns:
        JSON string containing the API response
    """
    import json
    result = get_set(source=source, accession=accession, page_size=page_size, extra_fields=extra_fields)
    return json.dumps(result, indent=2)


@mcp.tool()
def interpro_get_taxonomy(
    source: Optional[str] = None,
    accession: Optional[str] = None,
    page_size: int = 20,
    extra_fields: Optional[str] = None
) -> str:
    """
    Retrieve taxonomy data from InterPro API.

    Taxonomy provides taxonomic information about proteins from UniProtKB.

    Args:
        source: Database source ('uniprot' for UniProtKB taxonomy). If None, returns counts.
        accession: Specific taxonomy ID (e.g., '9606' for Homo sapiens).
        page_size: Number of results per page (default: 20, max: 200).
        extra_fields: Comma-separated list of additional fields.

    Returns:
        JSON string containing the API response
    """
    import json
    result = get_taxonomy(source=source, accession=accession, page_size=page_size, extra_fields=extra_fields)
    return json.dumps(result, indent=2)


@mcp.tool()
def interpro_get_proteome(
    source: Optional[str] = None,
    accession: Optional[str] = None,
    page_size: int = 20,
    extra_fields: Optional[str] = None
) -> str:
    """
    Retrieve proteome data from InterPro API.

    Proteomes represent collections of proteins from whole genome sequencing.

    Args:
        source: Database source ('uniprot' for UniProtKB proteomes). If None, returns counts.
        accession: Specific proteome accession (e.g., 'UP000005640' for human reference).
        page_size: Number of results per page (default: 20, max: 200).
        extra_fields: Comma-separated list of additional fields.

    Returns:
        JSON string containing the API response
    """
    import json
    result = get_proteome(source=source, accession=accession, page_size=page_size, extra_fields=extra_fields)
    return json.dumps(result, indent=2)


def main():
    """Run the MCP server"""
    mcp.run()


if __name__ == "__main__":
    main()
