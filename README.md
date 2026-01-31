# KBpedia and Polish Cities
## Linked Open Data and Knowledge Graphs Project

---

## 📋 Project Overview

**Topic:** Exploring KBpedia with Polish Cities Dataset

**Objective:** Demonstrate how Linked Open Data (LOD) principles enable data integration and enrichment using knowledge graphs.

**Dataset:** 16 Polish voivodeship capital cities with Wikidata identifiers

---

## 🎯 What is KBpedia?

KBpedia is a **comprehensive knowledge structure** that:

- Combines **7 major public knowledge bases**:
  - Wikipedia/Wikidata
  - Schema.org  
  - DBpedia
  - GeoNames
  - OpenCyc
  - UMBEL
  - And more...

- Provides **~56,000 reference concepts**
- Uses **RDF/OWL** semantic web standards
- Enables **semantic interoperability** between datasets

---

## 🔗 Linked Open Data Principles

### The 5-Star Model

| Stars | Description |
|-------|-------------|
| ⭐ | Available on the web |
| ⭐⭐ | Machine-readable format |
| ⭐⭐⭐ | Non-proprietary format |
| ⭐⭐⭐⭐ | Uses URIs for identification |
| ⭐⭐⭐⭐⭐ | **Links to other data** |

Our project achieves **5-star** LOD by linking to Wikidata!

---

## 📊 Our Dataset

### Polish Voivodeship Capitals

| City | Polish Name | Voivodeship | Wikidata ID |
|------|-------------|-------------|-------------|
| Warsaw | Warszawa | Mazowieckie | Q270 |
| Krakow | Kraków | Małopolskie | Q72 |
| Wroclaw | Wrocław | Dolnośląskie | Q43448 |
| Gdansk | Gdańsk | Pomorskie | Q262 |
| ... | ... | ... | ... |

**Total: 16 cities** representing all Polish voivodeships

---

## 🏗️ Data Model

```
┌─────────────────────────────────────────────────────┐
│                  Our Dataset (CSV)                   │
├─────────────────────────────────────────────────────┤
│  local_id  │  city_name_en  │  wikidata_id         │
│     1      │    Warsaw      │      Q270            │
└─────────────────────────────────────────────────────┘
                        │
                        │ Links via wikidata_id
                        ▼
┌─────────────────────────────────────────────────────┐
│                    Wikidata                          │
├─────────────────────────────────────────────────────┤
│  Q270 ──► population, area, coordinates, etc.       │
│       ──► twin cities, landmarks, history           │
│       ──► links to DBpedia, GeoNames, etc.          │
└─────────────────────────────────────────────────────┘
                        │
                        │ KBpedia maps concepts
                        ▼
┌─────────────────────────────────────────────────────┐
│                    KBpedia                           │
├─────────────────────────────────────────────────────┤
│  Unified ontology connecting multiple KBs           │
│  Semantic reasoning and inference                   │
└─────────────────────────────────────────────────────┘
```

---

## 🔍 SPARQL Queries Demonstrated

### Query 1: Basic City Information
```sparql
SELECT ?cityLabel ?population ?area
WHERE {
    wd:Q270 rdfs:label ?cityLabel .
    OPTIONAL { wd:Q270 wdt:P1082 ?population }
    OPTIONAL { wd:Q270 wdt:P2046 ?area }
}
```

### Query 2: Twin/Sister Cities
```sparql
SELECT ?twinCity ?twinCityLabel ?countryLabel
WHERE {
    wd:Q72 wdt:P190 ?twinCity .  # Kraków's twins
    ?twinCity wdt:P17 ?country .
    SERVICE wikibase:label { ... }
}
```

### Query 3: Landmarks (Property Paths)
```sparql
SELECT ?place ?placeLabel
WHERE {
    ?place wdt:P131+ wd:Q262 .  # Located in Gdańsk
    ?place wdt:P31 wd:Q33506 .  # Instance of museum
}
```

---

## 💻 Technical Implementation

### Technologies Used

- **Python 3** - Core programming language
- **SPARQL** - Query language for RDF data
- **Wikidata Query Service** - SPARQL endpoint
- **CSV** - Local data storage format

### Key Features

1. ✅ Load local CSV dataset
2. ✅ Query Wikidata SPARQL endpoint
3. ✅ Enrich data with external information
4. ✅ Demonstrate LOD interconnections

---

## 📈 Demo Results

### Data Enrichment Example

| City | Original Data | + Wikidata Enrichment |
|------|--------------|----------------------|
| Warsaw | Name, Voivodeship | + Population: 1,863,056 |
| | | + Area: 517.24 km² |
| | | + Elevation: 100m |
| | | + Twin cities: 28 |

### Twin Cities Network (Kraków)

- 🇫🇷 Bordeaux, France
- 🇩🇪 Nuremberg, Germany  
- 🇮🇹 Florence, Italy
- 🇺🇸 San Francisco, USA
- 🇯🇵 Kyoto, Japan
- ... and more!

---

## 🌐 Knowledge Graph Visualization

```
                    ┌─────────┐
                    │ Poland  │
                    │  (Q36)  │
                    └────┬────┘
                         │ P17 (country)
         ┌───────────────┼───────────────┐
         ▼               ▼               ▼
    ┌─────────┐    ┌─────────┐    ┌─────────┐
    │ Warsaw  │    │ Kraków  │    │ Gdańsk  │
    │ (Q270)  │    │  (Q72)  │    │ (Q262)  │
    └────┬────┘    └────┬────┘    └────┬────┘
         │              │              │
         │ P190         │ P190         │ P131
         ▼              ▼              ▼
    ┌─────────┐    ┌─────────┐    ┌─────────┐
    │ Berlin  │    │Florence │    │ Museum  │
    │ (Q64)   │    │ (Q2044) │    │  etc.   │
    └─────────┘    └─────────┘    └─────────┘
```

---

## 🎓 Key Learnings

### 1. Semantic Web Standards
- RDF triples (Subject - Predicate - Object)
- URIs as universal identifiers
- SPARQL as query language

### 2. Knowledge Integration
- Multiple KBs can be linked via shared identifiers
- KBpedia provides unified conceptual framework
- Wikidata serves as central LOD hub

### 3. Practical Benefits
- Data enrichment without duplication
- Cross-domain queries possible
- Machine-readable, interoperable data

---

## 📚 Resources & References

### KBpedia
- Website: https://kbpedia.org/
- Documentation: https://kbpedia.org/docs/

### Wikidata
- Query Service: https://query.wikidata.org/
- Entity Browser: https://www.wikidata.org/

### SPARQL
- W3C Specification: https://www.w3.org/TR/sparql11-query/

### Linked Open Data
- LOD Cloud: https://lod-cloud.net/

---

### Summary

✅ Explored KBpedia knowledge structure  
✅ Created Polish cities dataset with LOD links  
✅ Demonstrated SPARQL queries  
✅ Showed data enrichment capabilities  
✅ Applied 5-star LOD principles  

---

*"The value of data increases when it is linked to other data."*  
— Tim Berners-Lee
