from SPARQLWrapper import SPARQLWrapper, JSON

sparql = SPARQLWrapper("https://query.wikidata.org/sparql")

def verify_claim(entity):
    query = f"""
    SELECT ?item WHERE {{
      ?item rdfs:label "{entity}"@en .
    }} LIMIT 1
    """

    sparql.setQuery(query)
    sparql.setReturnFormat(JSON)

    try:
        results = sparql.query().convert()
        return len(results["results"]["bindings"]) > 0
    except:
        return False


def verify_triple(triple):
    try:
        triple = triple.strip("()")
        parts = [p.strip() for p in triple.split(",")]

        if len(parts) != 3:
            return False

        subject, relation, obj = parts

        # Reject vague relations
        vague_relations = ["is", "was", "has", "had"]
        if relation.lower() in vague_relations:
            return False

        return verify_claim(subject) and verify_claim(obj)

    except:
        return False
