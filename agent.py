from typing import Annotated, TypedDict
from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages
from langchain_groq import ChatGroq
from langgraph.prebuilt import ToolNode, tools_condition
from langgraph.checkpoint.memory import MemorySaver
from langchain_core.messages import SystemMessage
from tools import basic_tools, assistant_tools
from modes import get_mode


# 1. Define the State (The Agent's Memory)
class State(TypedDict):
    messages: Annotated[list, add_messages]


# Store current mode globally
current_mode = "default"
current_graph = None


def set_mode(mode_name: str):
    """Set the current agent mode and rebuild graph with appropriate tools."""
    global current_mode, current_graph
    current_mode = mode_name
    current_graph = _build_graph(mode_name)


def get_current_mode():
    """Get the current mode name."""
    return current_mode


def _build_graph(mode_name: str):
    """Build a graph with the appropriate tools for the given mode."""
    # Choose tools based on mode
    if mode_name == "default":
        tools = assistant_tools  # Full tools for Assistant
    else:
        tools = basic_tools  # Basic tools for Aria/Blaze
    
    # Initialize LLM with tools
    llm = ChatGroq(model="llama-3.3-70b-versatile").bind_tools(tools)
    
    # Define chatbot node
    def chatbot(state: State):
        mode_config = get_mode(current_mode)
        system_prompt = mode_config["system_prompt"]
        
        messages = state["messages"]
        if not messages or not isinstance(messages[0], SystemMessage):
            messages = [SystemMessage(content=system_prompt)] + list(messages)
        
        return {"messages": [llm.invoke(messages)]}
    
    # Build graph
    graph_builder = StateGraph(State)
    graph_builder.add_node("chatbot", chatbot)
    tool_node = ToolNode(tools=tools)
    graph_builder.add_node("tools", tool_node)
    
    graph_builder.add_edge(START, "chatbot")
    graph_builder.add_conditional_edges("chatbot", tools_condition)
    graph_builder.add_edge("tools", "chatbot")
    
    # Add memory
    memory = MemorySaver()
    return graph_builder.compile(checkpointer=memory)


# Build default graph on import
graph = _build_graph("default")