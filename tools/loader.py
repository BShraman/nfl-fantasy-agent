from langchain_core.tools import tool
import polars as pl

@tool
def load_players(file_path: str = "data/players.csv") -> str:
    """
    Loads DraftKings player data from a CSV file, normalizes column names for optimizer compatibility,
    casts salary and projection columns to float, and returns the data as a JSON string in row-oriented format.

    Args:
        file_path (str): Path to the CSV file containing player data. Defaults to "data/players.csv".

    Returns:
        str: JSON string of the player data with normalized columns and numeric salary/projection fields.
    """

    df = pl.read_csv(file_path)

    # Normalize column names for optimizer compatibility
    df = df.rename({
        "Position": "position",
        "Name": "name",
        "Roster Position": "roster_position",
        "Salary": "salary",
        "TeamAbbrev": "team",
        "AvgPointsPerGame": "projection",
        "OppenantTeamRank": "opponent_rank"
    })

    # Convert salary to integer and projection to float
    df = df.with_columns([
        pl.col("salary").cast(pl.Int64, strict=False),
        pl.col("projection").cast(pl.Float64, strict=False)
    ])

    json_data = df.write_json()  # returns string of JSON array of row objects
    return json_data
