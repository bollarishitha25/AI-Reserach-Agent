from ddgs import DDGS

def get_research(topic):
    research_data = []

    with DDGS() as ddgs:
        results = ddgs.text(topic, max_results=5)

        for result in results:
            body = result.get("body")
            if body:
                research_data.append(body)

    return "\n".join(research_data)