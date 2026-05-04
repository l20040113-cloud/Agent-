def retrieve_context(graph, changed_files):
    context = []

    for f in changed_files:
        context += graph.get_related(f)

    return list(set(context))
