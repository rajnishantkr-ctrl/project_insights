import re

class ChessParser:
    def __init__(self):
        # Regex to find clock times like [%clk 0:01:54.5]
        self.clock_pattern = re.compile(r"\[%clk (\d+):(\d+):(\d+\.?\d*)\]")

    def get_time_spent(self, pgn_string):
        """Calculates time spent on each move in seconds."""
        times = self.clock_pattern.findall(pgn_string)
        # Convert H:M:S to total seconds
        seconds = [(int(h)*3600 + int(m)*60 + float(s)) for h, m, s in times]
        
        # Logic-first: Calculate difference between consecutive moves
        time_per_move = [seconds[i-1] - seconds[i] for i in range(1, len(seconds))]
        return time_per_move