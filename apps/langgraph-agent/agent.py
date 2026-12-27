"""An agent that answers questions from the text files in notes/, and remembers the conversation."""
import ast
import operator
from pathlib import Path

from langchain_core.messages import SystemMessage
from langchain_core.tools import tool
from langchain_qubrid import ChatQubrid
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.graph import START, MessagesState, StateGraph
from langgraph.prebuilt import ToolNode, tools_condition

NOTES = Path(__file__).parent / "notes"
RULES = SystemMessage(
    "Answer from the notes. Search them before you answer, and name the file you used. "
    "If the notes don't have the answer, say so. Use the calculator for sums."
)


@tool
def search_notes(words: str) -> str:
    """Search the notes. Give a few words; returns the files that contain any of them."""
    wanted = [w.lower() for w in words.split() if len(w) > 2]
    found = []
    for file in sorted(NOTES.glob("*.md")):
        text = file.read_text(encoding="utf-8")
        score = sum(w in text.lower() for w in wanted)
        if score:
            found.append((score, f"{file.name}:\n{text[:4000]}"))
    found.sort(key=lambda item: -item[0])
    return "\n\n".join(text for _, text in found[:3]) or "Nothing found. The files are: " + ", ".join(f.name for f in NOTES.glob("*.md"))


OPERATIONS = {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul, ast.Div: operator.truediv, ast.USub: operator.neg}


@tool
def calculator(expression: str) -> str:
    """Work out a sum with + - * / and parentheses, such as (3 * 24.50) + 6.50."""

    def value(node):
        if isinstance(node, ast.Constant) and type(node.value) in (int, float):
            return node.value
        if isinstance(node, ast.BinOp) and type(node.op) in OPERATIONS:
            return OPERATIONS[type(node.op)](value(node.left), value(node.right))
        if isinstance(node, ast.UnaryOp) and type(node.op) in OPERATIONS:
            return OPERATIONS[type(node.op)](value(node.operand))
        raise ValueError("Only numbers, + - * / and parentheses work.")

    try:
        return str(round(value(ast.parse(expression, mode="eval").body), 6))
    except (SyntaxError, ValueError, ZeroDivisionError, OverflowError) as e:
        return f"That didn't work: {e}"


TOOLS = [search_notes, calculator]
model = ChatQubrid(model="openai/gpt-oss-120b", max_tokens=4000).bind_tools(TOOLS)


def think(state: MessagesState) -> dict:
    return {"messages": [model.invoke([RULES, *state["messages"]])]}


graph = StateGraph(MessagesState)
graph.add_node("think", think)
graph.add_node("tools", ToolNode(TOOLS))
graph.add_edge(START, "think")
graph.add_conditional_edges("think", tools_condition)
graph.add_edge("tools", "think")
agent = graph.compile(checkpointer=InMemorySaver())


def ask(question: str, conversation: str = "1") -> str:
    """One question. The same conversation name keeps the earlier questions in mind."""
    config = {"configurable": {"thread_id": conversation}, "recursion_limit": 20}
    return agent.invoke({"messages": [("user", question)]}, config)["messages"][-1].text


if __name__ == "__main__":
    print("Ask about refunds or shipping. Press Enter on an empty line to stop.")
    while question := input("\nYou: ").strip():
        print("\nAgent:", ask(question))
