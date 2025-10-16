#!/usr/bin/env python3
"""
Test script for InterPro API functions
Tests all six data type retrieval functions
"""

import sys
import json
from interpro_api import (
    get_entry,
    get_protein,
    get_structure,
    get_set,
    get_taxonomy,
    get_proteome
)


def print_test_header(test_name: str):
    """Print a formatted test header"""
    print(f"\n{'='*70}")
    print(f"TEST: {test_name}")
    print(f"{'='*70}")


def print_result(result: dict, max_results: int = 3):
    """Print formatted API result"""
    if "error" in result:
        print(f"❌ ERROR: {result['error']}")
        return False
    
    # Print metadata
    if "count" in result:
        print(f"✓ Total count: {result['count']}")
    
    # Print results preview
    if "results" in result and result["results"]:
        print(f"✓ Showing first {min(len(result['results']), max_results)} result(s):")
        for i, item in enumerate(result["results"][:max_results]):
            print(f"\n  Result {i+1}:")
            # Print key fields only
            for key in ["accession", "name", "id", "type", "source_database"]:
                if key in item["metadata"]:
                    print(f"    {key}: {item['metadata'][key]}")
    elif isinstance(result, dict) and "metadata" in result:
        # Single result (specific accession)
        print("✓ Single result retrieved:")
        metadata = result["metadata"]
        for key in ["accession", "name", "id", "type", "source_database"]:
            if key in metadata:
                print(f"  {key}: {metadata[key]}")
    else:
        print("✓ Data retrieved (counts only):")
        print(json.dumps(result, indent=2)[:500])
    
    return True


def test_entry():
    """Test entry retrieval functions"""
    print_test_header("Entry Data Retrieval")
    
    # Test 1: Get entry counts
    print("\n1. Getting entry counts by database...")
    result = get_entry()
    success = print_result(result)
    
    # Test 2: Get InterPro entries
    print("\n2. Getting InterPro entries (page size 5)...")
    result = get_entry(source="interpro", page_size=5)
    success = success and print_result(result)
    
    # Test 3: Get specific Pfam entry
    print("\n3. Getting specific Pfam entry (PF00001)...")
    result = get_entry(source="pfam", accession="PF00001")
    success = success and print_result(result)
    
    return success


def test_protein():
    """Test protein retrieval functions"""
    print_test_header("Protein Data Retrieval")
    
    # Test 1: Get protein counts
    print("\n1. Getting protein counts...")
    result = get_protein()
    success = print_result(result)
    
    # Test 2: Get specific protein (p53)
    print("\n2. Getting specific protein (P04637 - p53)...")
    result = get_protein(source="uniprot", accession="P04637")
    success = success and print_result(result)
    
    # Test 3: Get reviewed proteins
    print("\n3. Getting reviewed proteins (page size 3)...")
    result = get_protein(source="reviewed", page_size=3)
    success = success and print_result(result)
    
    return success


def test_structure():
    """Test structure retrieval functions"""
    print_test_header("Structure Data Retrieval")
    
    # Test 1: Get structure counts
    print("\n1. Getting structure counts...")
    result = get_structure()
    success = print_result(result)
    
    # Test 2: Get specific structure (ubiquitin)
    print("\n2. Getting specific structure (1UBQ - ubiquitin)...")
    result = get_structure(source="pdb", accession="1UBQ")
    success = success and print_result(result)
    
    # Test 3: Get PDB structures
    print("\n3. Getting PDB structures (page size 5)...")
    result = get_structure(source="pdb", page_size=5)
    success = success and print_result(result)
    
    return success


def test_set():
    """Test set retrieval functions"""
    print_test_header("Set Data Retrieval")
    
    # Test 1: Get set counts
    print("\n1. Getting set counts...")
    result = get_set()
    success = print_result(result)
    
    # Test 2: Get Pfam clans
    print("\n2. Getting Pfam clans (page size 5)...")
    result = get_set(source="pfam", page_size=5)
    success = success and print_result(result)
    
    # Test 3: Get specific Pfam clan
    print("\n3. Getting specific Pfam clan (CL0001)...")
    result = get_set(source="pfam", accession="CL0001")
    success = success and print_result(result)
    
    return success


def test_taxonomy():
    """Test taxonomy retrieval functions"""
    print_test_header("Taxonomy Data Retrieval")
    
    # Test 1: Get taxonomy counts
    print("\n1. Getting taxonomy counts...")
    result = get_taxonomy()
    success = print_result(result)
    
    # Test 2: Get human taxonomy
    print("\n2. Getting human taxonomy (9606)...")
    result = get_taxonomy(source="uniprot", accession="9606")
    success = success and print_result(result)
    
    # Test 3: Get taxonomy list
    print("\n3. Getting taxonomy list (page size 5)...")
    result = get_taxonomy(source="uniprot", page_size=5)
    success = success and print_result(result)
    
    return success


def test_proteome():
    """Test proteome retrieval functions"""
    print_test_header("Proteome Data Retrieval")
    
    # Test 1: Get proteome counts
    print("\n1. Getting proteome counts...")
    result = get_proteome()
    success = print_result(result)
    
    # Test 2: Get human reference proteome
    print("\n2. Getting human reference proteome (UP000005640)...")
    result = get_proteome(source="uniprot", accession="UP000005640")
    success = success and print_result(result)
    
    # Test 3: Get proteome list
    print("\n3. Getting proteome list (page size 5)...")
    result = get_proteome(source="uniprot", page_size=5)
    success = success and print_result(result)
    
    return success


def main():
    """Run all tests"""
    print("\n" + "="*70)
    print("InterPro API Function Tests")
    print("="*70)
    
    results = {
        "Entry": test_entry(),
        "Protein": test_protein(),
        "Structure": test_structure(),
        "Set": test_set(),
        "Taxonomy": test_taxonomy(),
        "Proteome": test_proteome()
    }
    
    # Print summary
    print("\n" + "="*70)
    print("TEST SUMMARY")
    print("="*70)
    
    for test_name, success in results.items():
        status = "✓ PASSED" if success else "✗ FAILED"
        print(f"{test_name:15} {status}")
    
    all_passed = all(results.values())
    print("\n" + "="*70)
    if all_passed:
        print("✓ All tests passed!")
        return 0
    else:
        print("✗ Some tests failed!")
        return 1


if __name__ == "__main__":
    sys.exit(main())
