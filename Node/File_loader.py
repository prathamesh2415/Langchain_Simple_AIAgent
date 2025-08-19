from PyPDF2 import PdfReader
from state.state import AgentState


def read_pdf_node(state: AgentState) -> AgentState:
    pdf_path = r"C:/Users/91007294/PycharmProjects/LoanAgent/soa_report.pdf"
    reader = PdfReader(pdf_path)

    text = ""
    for page in reader.pages:
        text += page.extract_text() or ""

    state.pdf_text = text
    return state
