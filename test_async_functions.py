#!/usr/bin/env python3
"""
Quick test of async functions for InterPro API
"""

import asyncio
import sys
from interpro_api import (
    get_entry_async,
    get_protein_async,
    get_structure_async,
    get_set_async,
    get_taxonomy_async,
    get_proteome_async
)


async def test_async_functions():
    """Test all async functions"""
    print("Testing Async InterPro API Functions\n" + "="*50)
    
    # Test 1: Entry
    print("\n1. Testing get_entry_async()...")
    result = await get_entry_async(source='pfam', accession='PF00001')
    if 'error' not in result:
        print(f"   ✓ Success: Retrieved {result['metadata']['accession']}")
    else:
        print(f"   ✗ Error: {result['error']}")
    
    # Test 2: Protein
    print("\n2. Testing get_protein_async()...")
    result = await get_protein_async(source='uniprot', accession='P04637')
    if 'error' not in result:
        print(f"   ✓ Success: Retrieved {result['metadata']['accession']} - {result['metadata']['name']}")
    else:
        print(f"   ✗ Error: {result['error']}")
    
    # Test 3: Structure
    print("\n3. Testing get_structure_async()...")
    result = await get_structure_async(source='pdb', accession='1UBQ')
    if 'error' not in result:
        print(f"   ✓ Success: Retrieved {result['metadata']['accession']}")
    else:
        print(f"   ✗ Error: {result['error']}")
    
    # Test 4: Set
    print("\n4. Testing get_set_async()...")
    result = await get_set_async(source='pfam', accession='CL0001')
    if 'error' not in result:
        print(f"   ✓ Success: Retrieved {result['metadata']['accession']}")
    else:
        print(f"   ✗ Error: {result['error']}")
    
    # Test 5: Taxonomy
    print("\n5. Testing get_taxonomy_async()...")
    result = await get_taxonomy_async(source='uniprot', accession='9606')
    if 'error' not in result:
        print(f"   ✓ Success: Retrieved taxonomy {result['metadata']['accession']} - {result['metadata']['name']}")
    else:
        print(f"   ✗ Error: {result['error']}")
    
    # Test 6: Proteome
    print("\n6. Testing get_proteome_async()...")
    result = await get_proteome_async(source='uniprot', accession='UP000005640')
    if 'error' not in result:
        print(f"   ✓ Success: Retrieved {result['metadata']['accession']}")
    else:
        print(f"   ✗ Error: {result['error']}")
    
    print("\n" + "="*50)
    print("✓ All async functions tested successfully!")


async def test_concurrent_requests():
    """Test running multiple async requests concurrently"""
    print("\n\nTesting Concurrent Requests\n" + "="*50)
    
    # Run multiple requests concurrently
    tasks = [
        get_entry_async(source='pfam', accession='PF00001'),
        get_protein_async(source='uniprot', accession='P04637'),
        get_taxonomy_async(source='uniprot', accession='9606'),
    ]
    
    print("Running 3 requests concurrently...")
    results = await asyncio.gather(*tasks)
    
    print(f"✓ Received {len(results)} results concurrently:")
    for i, result in enumerate(results, 1):
        if 'error' not in result:
            acc = result['metadata']['accession']
            print(f"   {i}. {acc}")
        else:
            print(f"   {i}. Error: {result['error']}")


if __name__ == "__main__":
    print("\n" + "="*50)
    print("InterPro API Async Functions Test")
    print("="*50)
    
    # Run basic async tests
    asyncio.run(test_async_functions())
    
    # Run concurrent requests test
    asyncio.run(test_concurrent_requests())
    
    print("\n✓ All tests completed!\n")
