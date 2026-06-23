def get_leaderboard_positions(players):
    """Return a list of formatted leaderboard strings using enumerate."""
    positions = []
    for rank, player in enumerate(players, start=1):
        positions.append(f"{rank}. {player}")
    return positions
