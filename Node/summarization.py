from langchain.text_splitter import RecursiveCharacterTextSplitter
from LLM.groq import get_llm
from state.state import AgentState

def summarize_node(state: AgentState) -> AgentState:
    llm = get_llm()
    print(state.pdf_text)
    result = llm.invoke(f"Summarize the following text:\n\n{state.pdf_text}")
    state.summary = result.content
    return state


def end_node(state: AgentState) -> AgentState:
    print("Summary:")
    print(state.summary)
    return state
