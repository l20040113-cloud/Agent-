from concurrent.futures import ThreadPoolExecutor

class Dispatcher:
    def __init__(self, agents):
        self.agents = agents

    def run(self, context):
        results = {}

        with ThreadPoolExecutor(max_workers=len(self.agents)) as executor:
            futures = {
                executor.submit(agent.run, context): agent.name
                for agent in self.agents
            }

            for future in futures:
                results[futures[future]] = future.result()

        return results
