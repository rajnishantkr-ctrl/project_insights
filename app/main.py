from fastapi import FastAPI
from app.parser import ChessParser
import requests

app = FastAPI()
parser = ChessParser()

@app.get("/analyze/{username}")
def analyze_user(username: str):
    # Professional Practice: Always include a User-Agent for public APIs
    headers = {
        "User-Agent": f"ChessInsightEngine/1.0 (Contact: {username}@example.com)"
    }
    
    url = f"https://api.chess.com/pub/player/{username}/games/archives"
    
    # 1. Fetch Archives with headers
    response = requests.get(url, headers=headers)
    
    # Logic-First: Check if the request actually worked before parsing JSON
    if response.status_code != 200:
        return {"error": f"Failed to fetch data from Chess.com. Status: {response.status_code}"}
        
    archives = response.json().get("archives", [])
    
    if not archives:
        return {"error": "No game archives found for this user."}
        
    # 2. Fetch the latest month of games
    latest_month_url = archives[-1]
    games_response = requests.get(latest_month_url, headers=headers)
    
    if games_response.status_code != 200:
        return {"error": "Could not retrieve the latest games."}
        
    games = games_response.json().get("games", [])
    
    if not games:
        return {"error": "Archive is empty."}

    last_game_pgn = games[-1].get("pgn", "")
    
    # 3. Proceed with your logic-first parser
    time_analysis = parser.get_time_spent(last_game_pgn)
    
    return {
        "username": username,
        "total_moves": len(time_analysis),
        "avg_move_time": sum(time_analysis) / len(time_analysis) if time_analysis else 0,
        "time_pressure_moves": len([t for t in time_analysis if t < 2.0])
    }