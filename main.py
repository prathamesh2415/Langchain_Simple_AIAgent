from Graph.graph import build_graph
from state.state import AgentState

def run_workflow():
    graph = build_graph()
    initial_state = AgentState()
    graph.invoke(initial_state)

if __name__ == "__main__":
    run_workflow()
