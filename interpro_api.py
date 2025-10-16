"""
InterPro API Functions
Provides functions to retrieve data from the InterPro API for all six main data types:
Entry, Protein, Structure, Set, Taxonomy, and Proteome
"""

import os
from dotenv import load_dotenv
import requests
import asyncio
import aiohttp
from typing import Dict, Optional, Any
import logging

load_dotenv()

logger = logging.getLogger(__name__)

# Base URL for InterPro REST API
INTERPRO_API_URL = "https://www.ebi.ac.uk/interpro/api"
BASE_URL = INTERPRO_API_URL

# Timeout for API requests (in seconds)
REQUEST_TIMEOUT = 30.0


def get_entry(
    source: Optional[str] = None,
    accession: Optional[str] = None,
    page_size: int = 20,
    extra_fields: Optional[str] = None
) -> Dict[str, Any]:
    """
    Retrieve entry data from InterPro API.

    Entries represent predicted functional and structural domains on proteins.

    Args:
        source: Database source (e.g., 'interpro', 'pfam', 'cdd', 'cathgene3d', 'hamap',
                'panther', 'prints', 'prosite', 'smart', 'ssf'). If None, returns counts.
        accession: Specific entry accession (e.g., 'IPR000001', 'PF00001').
                   Requires source to be specified.
        page_size: Number of results per page (default: 20, max: 200)
        extra_fields: Comma-separated list of additional fields to include
                      (e.g., 'description', 'counters', 'cross_references')

    Returns:
        Dictionary containing the API response with entry data

    Example:
        # Get all InterPro entries
        get_entry(source='interpro')

        # Get specific Pfam entry
        get_entry(source='pfam', accession='PF00001')

        # Get entry counts by database
        get_entry()
    """
    url_parts = [BASE_URL, "entry"]

    if source:
        url_parts.append(source.lower())
        if accession:
            url_parts.append(accession.upper())

    url = "/".join(url_parts)

    params = {"page_size": min(page_size, 200)}
    if extra_fields:
        params["extra_fields"] = extra_fields

    try:
        response = requests.get(url, params=params, timeout=REQUEST_TIMEOUT)
        response.raise_for_status()
        return response.json()
    except requests.HTTPError as e:
        logger.error(f"HTTP error retrieving entry: {e}")
        return {"error": f"HTTP {e.response.status_code}: {e.response.text}"}
    except Exception as e:
        logger.error(f"Error retrieving entry: {e}")
        return {"error": str(e)}


def get_protein(
    source: Optional[str] = None,
    accession: Optional[str] = None,
    page_size: int = 20,
    extra_fields: Optional[str] = None
) -> Dict[str, Any]:
    """
    Retrieve protein data from InterPro API.

    Proteins represent protein sequences from UniProtKB.

    Args:
        source: Database source ('uniprot' for UniProtKB, or 'reviewed'/'unreviewed').
                If None, returns counts.
        accession: Specific protein accession (e.g., 'P12345', 'A0A024R1R8').
                   Requires source to be specified.
        page_size: Number of results per page (default: 20, max: 200)
        extra_fields: Comma-separated list of additional fields to include
                      (e.g., 'description', 'sequence', 'proteome', 'go_terms')

    Returns:
        Dictionary containing the API response with protein data

    Example:
        # Get specific protein (p53)
        get_protein(source='uniprot', accession='P04637')

        # Get reviewed proteins
        get_protein(source='reviewed', page_size=50)

        # Get protein counts
        get_protein()
    """
    url_parts = [BASE_URL, "protein"]

    if source:
        url_parts.append(source.lower())
        if accession:
            url_parts.append(accession.upper())

    url = "/".join(url_parts)

    params = {"page_size": min(page_size, 200)}
    if extra_fields:
        params["extra_fields"] = extra_fields

    try:
        response = requests.get(url, params=params, timeout=REQUEST_TIMEOUT)
        response.raise_for_status()
        return response.json()
    except requests.HTTPError as e:
        logger.error(f"HTTP error retrieving protein: {e}")
        return {"error": f"HTTP {e.response.status_code}: {e.response.text}"}
    except Exception as e:
        logger.error(f"Error retrieving protein: {e}")
        return {"error": str(e)}


def get_structure(
    source: Optional[str] = None,
    accession: Optional[str] = None,
    page_size: int = 20,
    extra_fields: Optional[str] = None
) -> Dict[str, Any]:
    """
    Retrieve structure data from InterPro API.

    Structures represent macromolecular structures from PDB involving proteins.

    Args:
        source: Database source ('pdb' for Protein Data Bank). If None, returns counts.
        accession: Specific PDB ID (e.g., '1UBQ', '3NIR').
                   Requires source to be specified.
        page_size: Number of results per page (default: 20, max: 200)
        extra_fields: Comma-separated list of additional fields to include
                      (e.g., 'experiment_type', 'resolution', 'chains')

    Returns:
        Dictionary containing the API response with structure data

    Example:
        # Get specific structure (ubiquitin)
        get_structure(source='pdb', accession='1UBQ')

        # Get list of PDB structures
        get_structure(source='pdb', page_size=50)

        # Get structure counts
        get_structure()
    """
    url_parts = [BASE_URL, "structure"]

    if source:
        url_parts.append(source.lower())
        if accession:
            url_parts.append(accession.upper())

    url = "/".join(url_parts)

    params = {"page_size": min(page_size, 200)}
    if extra_fields:
        params["extra_fields"] = extra_fields

    try:
        response = requests.get(url, params=params, timeout=REQUEST_TIMEOUT)
        response.raise_for_status()
        return response.json()
    except requests.HTTPError as e:
        logger.error(f"HTTP error retrieving structure: {e}")
        return {"error": f"HTTP {e.response.status_code}: {e.response.text}"}
    except Exception as e:
        logger.error(f"Error retrieving structure: {e}")
        return {"error": str(e)}


def get_set(
    source: Optional[str] = None,
    accession: Optional[str] = None,
    page_size: int = 20,
    extra_fields: Optional[str] = None
) -> Dict[str, Any]:
    """
    Retrieve set data from InterPro API.

    Sets describe relationships between entries (e.g., clans, families).

    Args:
        source: Database source (e.g., 'pfam', 'cdd', 'pirsf'). If None, returns counts.
        accession: Specific set accession (e.g., 'CL0001' for Pfam clans).
                   Requires source to be specified.
        page_size: Number of results per page (default: 20, max: 200)
        extra_fields: Comma-separated list of additional fields to include
                      (e.g., 'description', 'relationships', 'members')

    Returns:
        Dictionary containing the API response with set data

    Example:
        # Get Pfam clans
        get_set(source='pfam', page_size=50)

        # Get specific Pfam clan
        get_set(source='pfam', accession='CL0001')

        # Get set counts
        get_set()
    """
    url_parts = [BASE_URL, "set"]

    if source:
        url_parts.append(source.lower())
        if accession:
            url_parts.append(accession.upper())

    url = "/".join(url_parts)

    params = {"page_size": min(page_size, 200)}
    if extra_fields:
        params["extra_fields"] = extra_fields

    try:
        response = requests.get(url, params=params, timeout=REQUEST_TIMEOUT)
        response.raise_for_status()
        return response.json()
    except requests.HTTPError as e:
        logger.error(f"HTTP error retrieving set: {e}")
        return {"error": f"HTTP {e.response.status_code}: {e.response.text}"}
    except Exception as e:
        logger.error(f"Error retrieving set: {e}")
        return {"error": str(e)}


def get_taxonomy(
    source: Optional[str] = None,
    accession: Optional[str] = None,
    page_size: int = 20,
    extra_fields: Optional[str] = None
) -> Dict[str, Any]:
    """
    Retrieve taxonomy data from InterPro API.

    Taxonomy provides taxonomic information about proteins from UniProtKB.

    Args:
        source: Database source ('uniprot' for UniProtKB taxonomy). If None, returns counts.
        accession: Specific taxonomy ID (e.g., '9606' for Homo sapiens, '562' for E. coli).
                   Requires source to be specified.
        page_size: Number of results per page (default: 20, max: 200)
        extra_fields: Comma-separated list of additional fields to include
                      (e.g., 'lineage', 'children', 'proteins')

    Returns:
        Dictionary containing the API response with taxonomy data

    Example:
        # Get human taxonomy info
        get_taxonomy(source='uniprot', accession='9606')

        # Get taxonomy list
        get_taxonomy(source='uniprot', page_size=50)

        # Get taxonomy counts
        get_taxonomy()
    """
    url_parts = [BASE_URL, "taxonomy"]

    if source:
        url_parts.append(source.lower())
        if accession:
            url_parts.append(str(accession))

    url = "/".join(url_parts)

    params = {"page_size": min(page_size, 200)}
    if extra_fields:
        params["extra_fields"] = extra_fields

    try:
        response = requests.get(url, params=params, timeout=REQUEST_TIMEOUT)
        response.raise_for_status()
        return response.json()
    except requests.HTTPError as e:
        logger.error(f"HTTP error retrieving taxonomy: {e}")
        return {"error": f"HTTP {e.response.status_code}: {e.response.text}"}
    except Exception as e:
        logger.error(f"Error retrieving taxonomy: {e}")
        return {"error": str(e)}


def get_proteome(
    source: Optional[str] = None,
    accession: Optional[str] = None,
    page_size: int = 20,
    extra_fields: Optional[str] = None
) -> Dict[str, Any]:
    """
    Retrieve proteome data from InterPro API.

    Proteomes represent collections of proteins from whole genome sequencing.

    Args:
        source: Database source ('uniprot' for UniProtKB proteomes). If None, returns counts.
        accession: Specific proteome accession (e.g., 'UP000005640' for Homo sapiens reference).
                   Requires source to be specified.
        page_size: Number of results per page (default: 20, max: 200)
        extra_fields: Comma-separated list of additional fields to include
                      (e.g., 'is_reference', 'strain', 'assembly')

    Returns:
        Dictionary containing the API response with proteome data

    Example:
        # Get human reference proteome
        get_proteome(source='uniprot', accession='UP000005640')

        # Get list of proteomes
        get_proteome(source='uniprot', page_size=50)

        # Get proteome counts
        get_proteome()
    """
    url_parts = [BASE_URL, "proteome"]

    if source:
        url_parts.append(source.lower())
        if accession:
            url_parts.append(accession.upper())

    url = "/".join(url_parts)

    params = {"page_size": min(page_size, 200)}
    if extra_fields:
        params["extra_fields"] = extra_fields

    try:
        response = requests.get(url, params=params, timeout=REQUEST_TIMEOUT)
        response.raise_for_status()
        return response.json()
    except requests.HTTPError as e:
        logger.error(f"HTTP error retrieving proteome: {e}")
        return {"error": f"HTTP {e.response.status_code}: {e.response.text}"}
    except Exception as e:
        logger.error(f"Error retrieving proteome: {e}")
        return {"error": str(e)}


# ============================================================================
# ASYNC VERSIONS OF ALL FUNCTIONS
# ============================================================================


async def get_entry_async(
    source: Optional[str] = None,
    accession: Optional[str] = None,
    page_size: int = 20,
    extra_fields: Optional[str] = None
) -> Dict[str, Any]:
    """
    Async version: Retrieve entry data from InterPro API.

    Entries represent predicted functional and structural domains on proteins.

    Args:
        source: Database source (e.g., 'interpro', 'pfam', 'cdd', 'cathgene3d', 'hamap',
                'panther', 'prints', 'prosite', 'smart', 'ssf'). If None, returns counts.
        accession: Specific entry accession (e.g., 'IPR000001', 'PF00001').
                   Requires source to be specified.
        page_size: Number of results per page (default: 20, max: 200)
        extra_fields: Comma-separated list of additional fields to include

    Returns:
        Dictionary containing the API response with entry data

    Example:
        # Get specific Pfam entry
        result = await get_entry_async(source='pfam', accession='PF00001')
    """
    url_parts = [BASE_URL, "entry"]

    if source:
        url_parts.append(source.lower())
        if accession:
            url_parts.append(accession.upper())

    url = "/".join(url_parts)

    params = {"page_size": min(page_size, 200)}
    if extra_fields:
        params["extra_fields"] = extra_fields

    try:
        timeout = aiohttp.ClientTimeout(total=REQUEST_TIMEOUT)
        async with aiohttp.ClientSession(timeout=timeout) as session:
            async with session.get(url, params=params) as response:
                response.raise_for_status()
                return await response.json()
    except aiohttp.ClientResponseError as e:
        logger.error(f"HTTP error retrieving entry: {e}")
        return {"error": f"HTTP {e.status}: {e.message}"}
    except Exception as e:
        logger.error(f"Error retrieving entry: {e}")
        return {"error": str(e)}


async def get_protein_async(
    source: Optional[str] = None,
    accession: Optional[str] = None,
    page_size: int = 20,
    extra_fields: Optional[str] = None
) -> Dict[str, Any]:
    """
    Async version: Retrieve protein data from InterPro API.

    Proteins represent protein sequences from UniProtKB.

    Args:
        source: Database source ('uniprot' for UniProtKB, or 'reviewed'/'unreviewed').
                If None, returns counts.
        accession: Specific protein accession (e.g., 'P12345', 'A0A024R1R8').
                   Requires source to be specified.
        page_size: Number of results per page (default: 20, max: 200)
        extra_fields: Comma-separated list of additional fields to include

    Returns:
        Dictionary containing the API response with protein data

    Example:
        # Get specific protein (p53)
        result = await get_protein_async(source='uniprot', accession='P04637')
    """
    url_parts = [BASE_URL, "protein"]

    if source:
        url_parts.append(source.lower())
        if accession:
            url_parts.append(accession.upper())

    url = "/".join(url_parts)

    params = {"page_size": min(page_size, 200)}
    if extra_fields:
        params["extra_fields"] = extra_fields

    try:
        timeout = aiohttp.ClientTimeout(total=REQUEST_TIMEOUT)
        async with aiohttp.ClientSession(timeout=timeout) as session:
            async with session.get(url, params=params) as response:
                response.raise_for_status()
                return await response.json()
    except aiohttp.ClientResponseError as e:
        logger.error(f"HTTP error retrieving protein: {e}")
        return {"error": f"HTTP {e.status}: {e.message}"}
    except Exception as e:
        logger.error(f"Error retrieving protein: {e}")
        return {"error": str(e)}


async def get_structure_async(
    source: Optional[str] = None,
    accession: Optional[str] = None,
    page_size: int = 20,
    extra_fields: Optional[str] = None
) -> Dict[str, Any]:
    """
    Async version: Retrieve structure data from InterPro API.

    Structures represent macromolecular structures from PDB involving proteins.

    Args:
        source: Database source ('pdb' for Protein Data Bank). If None, returns counts.
        accession: Specific PDB ID (e.g., '1UBQ', '3NIR').
                   Requires source to be specified.
        page_size: Number of results per page (default: 20, max: 200)
        extra_fields: Comma-separated list of additional fields to include

    Returns:
        Dictionary containing the API response with structure data

    Example:
        # Get specific structure (ubiquitin)
        result = await get_structure_async(source='pdb', accession='1UBQ')
    """
    url_parts = [BASE_URL, "structure"]

    if source:
        url_parts.append(source.lower())
        if accession:
            url_parts.append(accession.upper())

    url = "/".join(url_parts)

    params = {"page_size": min(page_size, 200)}
    if extra_fields:
        params["extra_fields"] = extra_fields

    try:
        timeout = aiohttp.ClientTimeout(total=REQUEST_TIMEOUT)
        async with aiohttp.ClientSession(timeout=timeout) as session:
            async with session.get(url, params=params) as response:
                response.raise_for_status()
                return await response.json()
    except aiohttp.ClientResponseError as e:
        logger.error(f"HTTP error retrieving structure: {e}")
        return {"error": f"HTTP {e.status}: {e.message}"}
    except Exception as e:
        logger.error(f"Error retrieving structure: {e}")
        return {"error": str(e)}


async def get_set_async(
    source: Optional[str] = None,
    accession: Optional[str] = None,
    page_size: int = 20,
    extra_fields: Optional[str] = None
) -> Dict[str, Any]:
    """
    Async version: Retrieve set data from InterPro API.

    Sets describe relationships between entries (e.g., clans, families).

    Args:
        source: Database source (e.g., 'pfam', 'cdd', 'pirsf'). If None, returns counts.
        accession: Specific set accession (e.g., 'CL0001' for Pfam clans).
                   Requires source to be specified.
        page_size: Number of results per page (default: 20, max: 200)
        extra_fields: Comma-separated list of additional fields to include

    Returns:
        Dictionary containing the API response with set data

    Example:
        # Get specific Pfam clan
        result = await get_set_async(source='pfam', accession='CL0001')
    """
    url_parts = [BASE_URL, "set"]

    if source:
        url_parts.append(source.lower())
        if accession:
            url_parts.append(accession.upper())

    url = "/".join(url_parts)

    params = {"page_size": min(page_size, 200)}
    if extra_fields:
        params["extra_fields"] = extra_fields

    try:
        timeout = aiohttp.ClientTimeout(total=REQUEST_TIMEOUT)
        async with aiohttp.ClientSession(timeout=timeout) as session:
            async with session.get(url, params=params) as response:
                response.raise_for_status()
                return await response.json()
    except aiohttp.ClientResponseError as e:
        logger.error(f"HTTP error retrieving set: {e}")
        return {"error": f"HTTP {e.status}: {e.message}"}
    except Exception as e:
        logger.error(f"Error retrieving set: {e}")
        return {"error": str(e)}


async def get_taxonomy_async(
    source: Optional[str] = None,
    accession: Optional[str] = None,
    page_size: int = 20,
    extra_fields: Optional[str] = None
) -> Dict[str, Any]:
    """
    Async version: Retrieve taxonomy data from InterPro API.

    Taxonomy provides taxonomic information about proteins from UniProtKB.

    Args:
        source: Database source ('uniprot' for UniProtKB taxonomy). If None, returns counts.
        accession: Specific taxonomy ID (e.g., '9606' for Homo sapiens, '562' for E. coli).
                   Requires source to be specified.
        page_size: Number of results per page (default: 20, max: 200)
        extra_fields: Comma-separated list of additional fields to include

    Returns:
        Dictionary containing the API response with taxonomy data

    Example:
        # Get human taxonomy info
        result = await get_taxonomy_async(source='uniprot', accession='9606')
    """
    url_parts = [BASE_URL, "taxonomy"]

    if source:
        url_parts.append(source.lower())
        if accession:
            url_parts.append(str(accession))

    url = "/".join(url_parts)

    params = {"page_size": min(page_size, 200)}
    if extra_fields:
        params["extra_fields"] = extra_fields

    try:
        timeout = aiohttp.ClientTimeout(total=REQUEST_TIMEOUT)
        async with aiohttp.ClientSession(timeout=timeout) as session:
            async with session.get(url, params=params) as response:
                response.raise_for_status()
                return await response.json()
    except aiohttp.ClientResponseError as e:
        logger.error(f"HTTP error retrieving taxonomy: {e}")
        return {"error": f"HTTP {e.status}: {e.message}"}
    except Exception as e:
        logger.error(f"Error retrieving taxonomy: {e}")
        return {"error": str(e)}


async def get_proteome_async(
    source: Optional[str] = None,
    accession: Optional[str] = None,
    page_size: int = 20,
    extra_fields: Optional[str] = None
) -> Dict[str, Any]:
    """
    Async version: Retrieve proteome data from InterPro API.

    Proteomes represent collections of proteins from whole genome sequencing.

    Args:
        source: Database source ('uniprot' for UniProtKB proteomes). If None, returns counts.
        accession: Specific proteome accession (e.g., 'UP000005640' for Homo sapiens reference).
                   Requires source to be specified.
        page_size: Number of results per page (default: 20, max: 200)
        extra_fields: Comma-separated list of additional fields to include

    Returns:
        Dictionary containing the API response with proteome data

    Example:
        # Get human reference proteome
        result = await get_proteome_async(source='uniprot', accession='UP000005640')
    """
    url_parts = [BASE_URL, "proteome"]

    if source:
        url_parts.append(source.lower())
        if accession:
            url_parts.append(accession.upper())

    url = "/".join(url_parts)

    params = {"page_size": min(page_size, 200)}
    if extra_fields:
        params["extra_fields"] = extra_fields

    try:
        timeout = aiohttp.ClientTimeout(total=REQUEST_TIMEOUT)
        async with aiohttp.ClientSession(timeout=timeout) as session:
            async with session.get(url, params=params) as response:
                response.raise_for_status()
                return await response.json()
    except aiohttp.ClientResponseError as e:
        logger.error(f"HTTP error retrieving proteome: {e}")
        return {"error": f"HTTP {e.status}: {e.message}"}
    except Exception as e:
        logger.error(f"Error retrieving proteome: {e}")
        return {"error": str(e)}


