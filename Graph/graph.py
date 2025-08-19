from langgraph.graph import StateGraph,START, END
from state.state import AgentState
from Node.File_loader import read_pdf_node
from Node.summarization import summarize_node, end_node

def build_graph():
    sg = StateGraph(AgentState)
    sg.add_node("pdfExtraction", read_pdf_node)
    sg.add_node("summarization", summarize_node)
    sg.add_node("end", end_node)

    #sg.set_entry_point("pdfExtraction")
    sg.add_edge(START, "pdfExtraction")
    sg.add_edge("pdfExtraction", "summarization")
    sg.add_edge ("summarization", "end")
    #sg.add_edge("E", END)

    return sg.compile()
