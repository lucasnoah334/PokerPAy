import sqlite3
from datetime import datetime
def create_database():
    connection = sqlite3.connect('pokerpay.db')
    cursor = connection.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS games (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            game_id INTEGER,
            player_name TEXT,
            buy_in REAL,
            cash_out REAL,
            game_date TEXT
        )
    ''')
    connection.commit()
    connection.close()
create_database()

def save_game(game_id, player_name, buy_in, cash_out, game_date):
    connection = sqlite3.connect('pokerpay.db')
    cursor = connection.cursor()
    cursor.execute('''
        INSERT INTO games (game_id, player_name, buy_in, cash_out, game_date)
        VALUES (?, ?, ?, ?, ?)
    ''', (game_id, player_name, buy_in, cash_out, game_date))
    connection.commit()
    connection.close()

def view_game_history():
    connection = sqlite3.connect('pokerpay.db')
    cursor = connection.cursor()
    cursor.execute('SELECT game_id, player_name, buy_in, cash_out, game_date FROM games ORDER BY game_id')
    games = cursor.fetchall()
    connection.close()
    return games

def get_next_game_id():
    connection = sqlite3.connect('pokerpay.db')
    cursor = connection.cursor()
    cursor.execute('SELECT MAX(game_id) FROM games')
    result = cursor.fetchone()
    connection.close()
    if result[0] is None:
        return 1
    else:
        return result[0] + 1
def get_player_history(player_name):
    connection = sqlite3.connect('pokerpay.db')
    cursor = connection.cursor()
    cursor.execute('SELECT game_id, player_name, buy_in, cash_out, game_date FROM games WHERE LOWER(player_name) = LOWER(?) ORDER BY game_id', (player_name,))
    games = cursor.fetchall()
    connection.close()
    return games
