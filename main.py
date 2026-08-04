def agent(obs, config):
    actions = []
    player_id = obs.player
    private_data = obs.private
    farmer_pos = private_data.get("farmer", [0, 0])
    seeds = private_data.get("seeds", {})
    
    # Task Scheduler: Check for planting, watering, and harvesting actions
    return actions
