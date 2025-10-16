# InterPro MCP Server

InterPro API integration with Claude AI through the Model Context Protocol (MCP), providing access to protein domain, structure, and taxonomy data.

## Features

- **12 API Functions** - 6 synchronous + 6 async versions
- **6 Data Types**: Entry, Protein, Structure, Set, Taxonomy, Proteome
- **Concurrent Requests** - Async functions support parallel API calls
- **MCP Integration** - Ready to use with Claude Desktop
- **Comprehensive Testing** - Full test suites for both sync and async functions

## Installation

### Prerequisites

- Python 3.10 or newer
- uv package manager

### Setup

1. **Create virtual environment:**
```bash
cd interpro-mcp
uv venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
```

2. **Install dependencies:**
```bash
uv pip install requests aiohttp python-dotenv fastmcp
```

## API Functions

### Synchronous Functions

All functions support the same parameter structure:

- `source`: Database source (optional)
- `accession`: Specific ID/accession (optional)
- `page_size`: Results per page (default: 20, max: 200)
- `extra_fields`: Additional fields to include (optional)

**Available Functions:**

1. **`get_entry()`** - Protein domain entries (InterPro, Pfam, CDD, etc.)
2. **`get_protein()`** - Protein sequences (UniProtKB)
3. **`get_structure()`** - PDB structures
4. **`get_set()`** - Relationship sets (clans, families)
5. **`get_taxonomy()`** - Taxonomic information
6. **`get_proteome()`** - Proteome collections

### Async Functions

Each function has an async version with `_async` suffix:

- `get_entry_async()`
- `get_protein_async()`
- `get_structure_async()`
- `get_set_async()`
- `get_taxonomy_async()`
- `get_proteome_async()`

### Usage Examples

**Synchronous:**
```python
from interpro_api import get_protein, get_entry

# Get specific protein
result = get_protein(source='uniprot', accession='P04637')

# Get Pfam entries
entries = get_entry(source='pfam', page_size=50)
```

**Asynchronous:**
```python
import asyncio
from interpro_api import get_protein_async, get_entry_async

async def fetch_data():
    # Run multiple requests concurrently
    results = await asyncio.gather(
        get_protein_async(source='uniprot', accession='P04637'),
        get_entry_async(source='pfam', accession='PF00001'),
        get_taxonomy_async(source='uniprot', accession='9606')
    )
    return results

# Run async function
asyncio.run(fetch_data())
```

## Testing

### Run Synchronous Tests
```bash
source .venv/bin/activate
python test_interpro_api.py
```

### Run Async Tests
```bash
source .venv/bin/activate
python test_async_functions.py
```

## MCP Server

The MCP server exposes all 6 synchronous functions as tools for Claude Desktop:

- `interpro_get_entry`
- `interpro_get_protein`
- `interpro_get_structure`
- `interpro_get_set`
- `interpro_get_taxonomy`
- `interpro_get_proteome`

### Configure Claude Desktop

Add to `claude_desktop_config.json`:

```json
{
  "mcpServers": {
    "interpro": {
      "command": "/path/to/interpro-mcp/.venv/bin/python",
      "args": ["/path/to/interpro-mcp/interpro_mcp_server.py"]
    }
  }
}
```

### Run Server
```bash
source .venv/bin/activate
python interpro_mcp_server.py
```

## Project Structure

```
interpro-mcp/
├── .venv/                      # Virtual environment (uv)
├── interpro_api.py             # 12 API functions (6 sync + 6 async)
├── interpro_mcp_server.py      # MCP server with 6 tools
├── test_interpro_api.py        # Synchronous function tests
├── test_async_functions.py     # Async function tests
├── pyproject.toml              # Project configuration
└── README.md                   # This file
```

## Data Types

### 1. Entry
Predicted functional and structural domains on proteins
- **Sources**: InterPro, Pfam, CDD, CATH-Gene3D, HAMAP, PANTHER, PRINTS, PROSITE, SMART, Superfamily
- **Example**: `get_entry(source='pfam', accession='PF00001')`

### 2. Protein
Protein sequences from UniProtKB
- **Sources**: reviewed, unreviewed, uniprot
- **Example**: `get_protein(source='uniprot', accession='P04637')`

### 3. Structure
Macromolecular structures from PDB
- **Sources**: pdb
- **Example**: `get_structure(source='pdb', accession='1UBQ')`

### 4. Set
Relationships between entries (clans, families)
- **Sources**: Pfam, CDD, PIRSF
- **Example**: `get_set(source='pfam', accession='CL0001')`

### 5. Taxonomy
Taxonomic information from UniProtKB
- **Sources**: uniprot
- **Example**: `get_taxonomy(source='uniprot', accession='9606')`

### 6. Proteome
Collections of proteins from whole genome sequencing
- **Sources**: uniprot
- **Example**: `get_proteome(source='uniprot', accession='UP000005640')`

## Performance

- **Async Functions**: Support concurrent requests for better performance
- **Timeout**: 30 seconds per request
- **Pagination**: Up to 200 results per page
- **Rate Limiting**: Respects EBI API guidelines

## License

MIT License

## Contributing

Contributions welcome! Please submit a Pull Request.

## Documentation

- [InterPro API Documentation](https://github.com/ProteinsWebTeam/interpro7-api/tree/master/docs)
- [InterPro Website](https://www.ebi.ac.uk/interpro/)
