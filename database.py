import os
from dotenv import load_dotenv
from supabase import create_client
load_dotenv(override=True)
SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")
supabase = create_client(SUPABASE_URL, SUPABASE_KEY)
def save_game(game_id, player_name, buy_in, cash_out, game_date):
    supabase.table("games").insert({
        "game_id": game_id,
        "player_name": player_name,
        "buy_in": buy_in,
        "cash_out": cash_out,
        "game_date": game_date
    }).execute()
def view_game_history():
    response = (
        supabase
        .table("games")
        .select("game_id, player_name, buy_in, cash_out, game_date")
        .order("game_id")
        .execute()
    )
    return [ 
        (
            row["game_id"],
            row["player_name"],
            row["buy_in"],
            row["cash_out"],
            row["game_date"]
        )
        for row in response.data
    ]
def get_next_game_id():
    response = (
        supabase
        .table("games")
        .select("game_id")
        .order("game_id", desc=True)
        .limit(1)
        .execute()
    )
    if not response.data:
        return 1 
    return response.data[0]["game_id"] + 1
def get_player_history(player_name):
    response = (
        supabase
        .table("games")
        .select("game_id, player_name, buy_in, cash_out, game_date")
        .ilike("player_name", player_name)
        .order("game_id")
        .execute()
    )
    return [ 
        (
            row["game_id"],
            row["player_name"],
            row["buy_in"],
            row["cash_out"],
            row["game_date"]
        )
        for row in response.data
    ]
    