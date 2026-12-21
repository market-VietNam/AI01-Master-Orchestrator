import argparse
import json
import sqlite3
from typing import TypedDict
from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.sqlite import SqliteSaver

class State(TypedDict, total=False):
    task: str
    research: dict
    approved: bool

def research(state: State):
    return {"research": {"task": state["task"], "source": "mock", "verified": False}}

def quality(state: State):
    return {"approved": False}

def build(checkpointer):
    graph = StateGraph(State)
    graph.add_node("research", research)
    graph.add_node("quality", quality)
    graph.add_edge(START, "research")
    graph.add_edge("research", "quality")
    graph.add_edge("quality", END)
    return graph.compile(checkpointer=checkpointer)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--task", default="Mock product research")
    parser.add_argument("--id", required=True)
    args = parser.parse_args()
    with sqlite3.connect("state.sqlite", check_same_thread=False) as conn:
        graph = build(SqliteSaver(conn))
        result = graph.invoke({"task": args.task}, {"configurable": {"thread_id": args.id}})
        print(json.dumps(result, ensure_ascii=False))

if __name__ == "__main__":
    main()
