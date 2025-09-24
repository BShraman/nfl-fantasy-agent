from langchain_core.tools import tool
import json

from config import Config
env = Config()

@tool
def build_lineup(data) -> str:
    """Ask the LLM to build a fantasy lineup given JSON data + constraints."""
    llm = env.llm

    # Ensure JSON string
    if not isinstance(data, str):
        data = json.dumps(data)

    prompt = f"""
    You are a DraftKings fantasy football optimizer. 
    You will be given a JSON array of players with fields:
    Position, Name, Roster Position, Salary, TeamAbbrev, AvgPointsPerGame, OppenantTeamRank.

    Your task is to build the single strongest possible lineup while strictly following DraftKings rules:

    Constraints:
    - Total salary must not exceed $50,000.
    - Lineup must include exactly: 
      QB (1), RB (2), WR (3), TE (1), FLEX (1 = RB/WR/TE), DST (1).
    - Prioritize players with:
      1. Highest AvgPointsPerGame.
      2. Softer OpponentTeamRank (lower = better matchup).
      3. Strong positional balance (don’t overload weak players just to fit cap).
    - Avoid obvious underperformers unless needed for salary cap flexibility.

    Output requirements:
    - Return only in CSV format, no commentary, no markdown.
    - Columns: Position,Name,Salary,AvgPoints,OppRank

    Player pool (JSON array):
    {data}
    """

    resp = llm.invoke(prompt)

    return resp.content
