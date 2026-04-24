from typing import TypedDict, Annotated, List, Union
from langgraph.graph import StateGraph, END, MessagesState
from langgraph.prebuilt import ToolNode, tools_condition
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage, BaseMessage
from langchain_openai import ChatOpenAI
from .tools import tools
import os
from .prompt import SYSTEM_MESSAGE

# Define Agent
llm = ChatOpenAI(model = "gpt-4o", temperature = 0.2)
llm_with_tools = llm.bind_tools(tools)

def run_agent_reasoning(state: MessagesState):
    messages = state['messages']
    response = llm_with_tools.invoke(messages)
    return {"messages": [response]}

# Build Graph
workflow = StateGraph(MessagesState)

workflow.add_node("agent", run_agent_reasoning)
workflow.add_node("tools", ToolNode(tools))

workflow.set_entry_point("agent")
workflow.add_conditional_edges(
    "agent",
    tools_condition
)
workflow.add_edge("tools", "agent")

app = workflow.compile()

def run_agent(user_input: str, chat_history: List[BaseMessage] = []):
    """
    Runs the agent with the given user input and chat history.
    """

    formatted_history = [SystemMessage(content = SYSTEM_MESSAGE)]
    for msg in chat_history:
        if isinstance(msg, dict):
            if msg.get('role') == 'user':
                formatted_history.append(HumanMessage(content = msg.get('content')))
            elif msg.get('role') == 'assistant':
                formatted_history.append(AIMessage(content = msg.get('content')))
        elif isinstance(msg, BaseMessage):
            formatted_history.append(msg)

    inputs = {"messages": formatted_history + [HumanMessage(content = user_input)]}
    result = app.invoke(inputs)
    return result['messages'][-1].content
