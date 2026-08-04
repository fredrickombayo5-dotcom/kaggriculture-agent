def agent(obs, config):
    actions = []
    player_id = obs.player
    private_data = obs.private
    farmer_pos = private_data.get("farmer", [0, 0])
    seeds = private_data.get("seeds", {})
    
    # Phase 2 & 3: Rule-based task scheduler for planting, watering, and harvesting
    board = getattr(obs, "board", None)
    if board and farmer_pos:
        fx, fy = farmer_pos
        # Check current tile state for harvesting or watering
        tile = board[fx][fy] if fx < len(board) and fy < len(board[0]) else None
        if tile:
            if tile.get("crop") and tile["crop"].get("stage") == "mature":
                actions.append("harvest")
            elif tile.get("crop") and tile["crop"].get("moisture", 10) < 3:
                actions.append("water")
            elif not tile.get("crop") and seeds:
                seed_type = list(seeds.keys())[0]
                actions.append(f"plant_{seed_type}")
                
    return actions
