from langchain_openai import ChatOpenAI
from langgraph.graph import StateGraph, END
from tools.loader import load_players
from tools.lineup import build_lineup
from tools.validate_lineup import validate_lineup

from typing import TypedDict, List, Any

import os
from dotenv import load_dotenv
load_dotenv()

# Define state for LangGraph
class AgentState(TypedDict):
    messages: List[Any]
    result: str
    data_file: str
    players: dict
    players_lineup: dict
    validated_lineup: dict
    # prompt: str

#nodes
def load_players_node(state: AgentState):
    print("#-------- Load Players Node --------#")
    players = load_players.invoke(
        {
            "file_path": state.get("data_file")
        }
    )
    state["players"] = players

    return state

def build_lineup_node(state: AgentState):
    print("#-------- Build Lineup Node --------#")
    lineup = build_lineup.invoke(
        {
            "data": state.get("players")
        }
    )
    state["players_lineup"] = lineup
    return state

def validate_lineup_node(state: AgentState):
    print("#-------- Validate Lineup Node --------#")
    lineup = validate_lineup.invoke(
        {
            "csv_str": state.get("players_lineup")
        }
    )
    state["validated_lineup"] = lineup
    print(state.get("validated_lineup"))
    return state

# --- Build the workflow ---
def build_agent():

    graph = StateGraph(AgentState)

    graph.add_node("load", load_players_node)
    graph.add_node("lineup", build_lineup_node)
    graph.add_node("validate", validate_lineup_node)

    # Flow: load → optimize → format → END
    graph.set_entry_point("load")
    graph.add_edge("load", "lineup")
    graph.add_edge("lineup", "validate")
    graph.add_edge("lineup", END)

    return graph.compile()