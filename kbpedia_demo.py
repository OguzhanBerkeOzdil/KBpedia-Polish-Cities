"""
KBpedia Polish Cities - Linked Open Data Demo
==============================================
This script demonstrates how to work with Linked Open Data
by querying Wikidata SPARQL endpoint to enrich our Polish cities dataset.

Author: Oğuzhan Berke Özdil
Course: Linked Open Data and Knowledge Graphs
"""

import csv
import json
from urllib.request import urlopen, Request
from urllib.parse import quote

# ============================================================
# PART 1: Load Local Dataset
# ============================================================

def load_polish_cities(filepath):
    """Load Polish cities from CSV file."""
    cities = []
    with open(filepath, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f, delimiter=';')
        for row in reader:
            cities.append(row)
    return cities

# ============================================================
# PART 2: SPARQL Query Functions
# ============================================================

WIKIDATA_ENDPOINT = "https://query.wikidata.org/sparql"

def execute_sparql_query(query):
    """Execute a SPARQL query against Wikidata endpoint."""
    url = f"{WIKIDATA_ENDPOINT}?query={quote(query)}&format=json"
    headers = {'User-Agent': 'KBpediaPolishCitiesDemo/1.0'}
    
    try:
        request = Request(url, headers=headers)
        with urlopen(request, timeout=30) as response:
            return json.loads(response.read().decode('utf-8'))
    except Exception as e:
        print(f"Query error: {e}")
        return None

# ============================================================
# PART 3: Demo Queries
# ============================================================

def get_city_details(wikidata_id):
    """
    Query 1: Get detailed information about a city from Wikidata.
    Demonstrates: Basic SPARQL SELECT with OPTIONAL patterns
    """
    query = f"""
    SELECT ?cityLabel ?population ?area ?elevation ?inception
    WHERE {{
        wd:{wikidata_id} rdfs:label ?cityLabel .
        FILTER(LANG(?cityLabel) = "en")
        
        OPTIONAL {{ wd:{wikidata_id} wdt:P1082 ?population . }}
        OPTIONAL {{ wd:{wikidata_id} wdt:P2046 ?area . }}
        OPTIONAL {{ wd:{wikidata_id} wdt:P2044 ?elevation . }}
        OPTIONAL {{ wd:{wikidata_id} wdt:P571 ?inception . }}
    }}
    LIMIT 1
    """
    return execute_sparql_query(query)

def get_all_polish_cities_population():
    """
    Query 2: Get population data for all Polish voivodeship capitals.
    Demonstrates: Federated query concept, aggregation
    """
    query = """
    SELECT ?city ?cityLabel ?population ?voivodeshipLabel
    WHERE {
        ?city wdt:P31 wd:Q515 .           # Instance of city
        ?city wdt:P17 wd:Q36 .            # Country is Poland
        ?city wdt:P1376 ?voivodeship .    # Capital of administrative unit
        ?voivodeship wdt:P31 wd:Q150093 . # Voivodeship of Poland
        
        OPTIONAL { ?city wdt:P1082 ?population . }
        
        SERVICE wikibase:label { bd:serviceParam wikibase:language "en". }
    }
    ORDER BY DESC(?population)
    """
    return execute_sparql_query(query)

def get_city_landmarks(wikidata_id, limit=5):
    """
    Query 3: Find notable landmarks/places in a city.
    Demonstrates: Property paths, filtering
    """
    query = f"""
    SELECT DISTINCT ?place ?placeLabel ?typeLabel
    WHERE {{
        ?place wdt:P131+ wd:{wikidata_id} .  # Located in (transitive)
        ?place wdt:P31 ?type .
        
        # Filter for interesting place types
        VALUES ?type {{ 
            wd:Q33506    # Museum
            wd:Q16970    # Church
            wd:Q483110   # Stadium
            wd:Q24354    # Theater
            wd:Q3947     # House
            wd:Q23413    # Castle
        }}
        
        SERVICE wikibase:label {{ bd:serviceParam wikibase:language "en,pl". }}
    }}
    LIMIT {limit}
    """
    return execute_sparql_query(query)

def get_twin_cities(wikidata_id):
    """
    Query 4: Find twin/sister cities.
    Demonstrates: Linked Data connections between entities
    """
    query = f"""
    SELECT ?twinCity ?twinCityLabel ?countryLabel
    WHERE {{
        wd:{wikidata_id} wdt:P190 ?twinCity .  # Sister city
        ?twinCity wdt:P17 ?country .
        
        SERVICE wikibase:label {{ bd:serviceParam wikibase:language "en". }}
    }}
    LIMIT 10
    """
    return execute_sparql_query(query)

# ============================================================
# PART 4: Data Enrichment
# ============================================================

def enrich_city_data(city):
    """Enrich a single city with Wikidata information."""
    wikidata_id = city['wikidata_id']
    result = get_city_details(wikidata_id)
    
    enriched = city.copy()
    
    if result and result.get('results', {}).get('bindings'):
        data = result['results']['bindings'][0]
        enriched['population'] = data.get('population', {}).get('value', 'N/A')
        enriched['area_km2'] = data.get('area', {}).get('value', 'N/A')
        enriched['elevation_m'] = data.get('elevation', {}).get('value', 'N/A')
    
    return enriched

# ============================================================
# PART 5: Main Demo Execution
# ============================================================

def print_separator(title):
    """Print a formatted section separator."""
    print("\n" + "=" * 60)
    print(f"  {title}")
    print("=" * 60)

def main():
    """Main demonstration function."""
    
    print("""
    ╔═══════════════════════════════════════════════════════════╗
    ║     KBpedia Polish Cities - Linked Open Data Demo         ║
    ║     Course: Linked Open Data and Knowledge Graphs         ║
    ╚═══════════════════════════════════════════════════════════╝
    """)
    
    # Load dataset
    print_separator("STEP 1: Loading Local Dataset")
    try:
        cities = load_polish_cities('kbpedia_polish_cities_dataset(12.12.2025).csv')
        print(f"✓ Loaded {len(cities)} Polish cities from CSV")
        print("\nCities in dataset:")
        for city in cities[:5]:
            print(f"  • {city['city_name_en']} ({city['city_name_pl']}) - {city['voivodeship']}")
        print(f"  ... and {len(cities) - 5} more")
    except FileNotFoundError:
        print("✗ Dataset file not found. Using sample data.")
        cities = [
            {'local_id': '1', 'city_name_en': 'Warsaw', 'city_name_pl': 'Warszawa', 
             'country_code': 'PL', 'voivodeship': 'Mazowieckie', 'wikidata_id': 'Q270'},
            {'local_id': '2', 'city_name_en': 'Krakow', 'city_name_pl': 'Kraków',
             'country_code': 'PL', 'voivodeship': 'Małopolskie', 'wikidata_id': 'Q72'},
        ]
    
    # Demo Query 1: City Details
    print_separator("STEP 2: Query Wikidata - City Details (All Cities)")
    print(f"Querying Wikidata for all {len(cities)} cities...\n")
    
    print(f"{'City':<15} {'Population':>12} {'Area (km²)':>12} {'Elevation (m)':>15}")
    print("─" * 60)
    
    for city in cities:
        result = get_city_details(city['wikidata_id'])
        if result and result.get('results', {}).get('bindings'):
            data = result['results']['bindings'][0]
            pop = data.get('population', {}).get('value', 'N/A')
            area = data.get('area', {}).get('value', 'N/A')
            elev = data.get('elevation', {}).get('value', 'N/A')
            
            # Format population with commas
            if pop != 'N/A':
                pop = f"{int(float(pop)):,}"
            if area != 'N/A':
                area = f"{float(area):.1f}"
            if elev != 'N/A':
                elev = f"{float(elev):.0f}"
            
            print(f"{city['city_name_en']:<15} {pop:>12} {area:>12} {elev:>15}")
        else:
            print(f"{city['city_name_en']:<15} {'N/A':>12} {'N/A':>12} {'N/A':>15}")
    
    # Demo Query 2: Twin Cities
    print_separator("STEP 3: Query - Twin/Sister Cities (All Cities)")
    print(f"Finding international connections for all {len(cities)} cities...\n")
    
    for city in cities:
        result = get_twin_cities(city['wikidata_id'])
        if result and result.get('results', {}).get('bindings'):
            twin_count = len(result['results']['bindings'])
            print(f"\n✓ {city['city_name_en']} ({city['city_name_pl']}) - {twin_count} twin cities:")
            for binding in result['results']['bindings'][:5]:  # Show first 5
                city_name = binding.get('twinCityLabel', {}).get('value', 'Unknown')
                country = binding.get('countryLabel', {}).get('value', 'Unknown')
                print(f"  • {city_name}, {country}")
            if twin_count > 5:
                print(f"  ... and {twin_count - 5} more")
        else:
            print(f"\n✓ {city['city_name_en']} - No twin cities found")
    
    # Demo Query 3: Landmarks
    print_separator("STEP 4: Query - Landmarks (All Cities)")
    print(f"Discovering notable places in all {len(cities)} cities...\n")
    
    for city in cities:
        result = get_city_landmarks(city['wikidata_id'], limit=5)
        if result and result.get('results', {}).get('bindings'):
            landmark_count = len(result['results']['bindings'])
            print(f"\n✓ {city['city_name_en']} ({city['city_name_pl']}) - {landmark_count} landmarks:")
            for binding in result['results']['bindings']:
                place = binding.get('placeLabel', {}).get('value', 'Unknown')
                place_type = binding.get('typeLabel', {}).get('value', 'Unknown')
                print(f"  • {place} ({place_type})")
        else:
            print(f"\n✓ {city['city_name_en']} - No landmarks found in this query")
    
    # Demo: Data Enrichment
    print_separator("STEP 5: Enrich Dataset with Wikidata")
    print(f"Enriching all {len(cities)} cities with population data...\n")
    
    print(f"{'City':<15} {'Voivodeship':<22} {'Population':>12}")
    print("─" * 60)
    
    for city in cities:
        enriched = enrich_city_data(city)
        pop = enriched.get('population', 'N/A')
        if pop != 'N/A':
            pop = f"{int(float(pop)):,}"
        print(f"{city['city_name_en']:<15} {city['voivodeship']:<22} {pop:>12}")
    
    # Summary
    print_separator("DEMO COMPLETE")
    print("""
    Key Concepts Demonstrated:
    ─────────────────────────
    ✓ Loading local knowledge base (CSV dataset)
    ✓ Linking to external LOD source (Wikidata)
    ✓ SPARQL queries with OPTIONAL patterns
    ✓ Property paths for transitive relations
    ✓ Federated queries with SERVICE keyword
    ✓ Data enrichment from Knowledge Graphs
    
    KBpedia Integration:
    ───────────────────
    • Our dataset uses Wikidata IDs as identifiers
    • KBpedia maps to Wikidata entities
    • This enables semantic interoperability
    • Data can be enriched from multiple sources
    """)

if __name__ == "__main__":
    main()
