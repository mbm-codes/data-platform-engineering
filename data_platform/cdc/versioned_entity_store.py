# versioned_entity_store.py

def process_events(current_state: dict, incoming_events: list):
    for event in incoming_events:
        curr_state_for_entity = get_latest_state_for_entity(current_state, event["entity_id"])
        if curr_state_for_entity is None:
            current_state[event["entity_id"]] = event
        else:
            curr_state_entity = current_state[event["entity_id"]]
            if curr_state_entity["version"] < event["version"]:
                current_state[event["entity_id"]] = event

def get_latest_state_for_entity(current_state: dict, entity_id: str) -> dict | None:
    if entity_id not in current_state:
        return None
    
    return current_state[entity_id]
    
