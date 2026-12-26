from collections import defaultdict, deque
from itertools import combinations


def build_relationship_graph(
    relationships: list[dict]
) -> dict:

    graph = defaultdict(set)

    for relation in relationships:

        source = relation["source_table"]
        target = relation["target_table"]

        graph[source].add(target)
        graph[target].add(source)

    return dict(graph)

def find_shortest_path(
    graph: dict,
    source: str,
    target: str
) -> list[str]:

    queue = deque([[source]])

    visited = {source}

    while queue:

        path = queue.popleft()

        current = path[-1]

        if current == target:
            return path

        for neighbor in sorted(
            graph.get(current, set())
        ):

            if neighbor not in visited:

                visited.add(neighbor)

                queue.append(
                    path + [neighbor]
                )

    return []


def expand_relationships(
    retrieved_docs: list[dict],
    all_documents: list[dict],
    relationships: list[dict]
) -> list[dict]:

    document_map = {
        doc["table_name"]: doc
        for doc in all_documents
    }

    allowed_tables = set(document_map)

    safe_relationships = [
        relation for relation in relationships
        if relation["source_table"] in allowed_tables
        and relation["target_table"] in allowed_tables
    ]

    graph = build_relationship_graph(
        safe_relationships
    )

    expanded_docs = list(retrieved_docs)

    selected_tables = {
        doc["table_name"]
        for doc in retrieved_docs
    }

    original_tables = sorted(selected_tables)

    for source, target in combinations(
        original_tables, 2
    ):

        path = find_shortest_path(
            graph,
            source,
            target
        )

        for table in path:

            if table not in selected_tables:

                expanded_docs.append({
                    **document_map[table],
                    "rrf_score": None,
                    "retrieval_reason": "relationship_expansion"
                })

                selected_tables.add(table)

    return expanded_docs