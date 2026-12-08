

def reconstruct_state(events):
    state = {}
    

    for event in events:
        key = event["key"]
        operation = event["op"]
        
        if operation in ("c", "u"):
            state[key] = event["value"]
        elif operation == "d":
            state.pop(key, None)
    
    return state




events = [
    {"key": 101, "op": "c", "value": {"name": "Alex", "city": "Chicago"}},
    {"key": 102, "op": "c", "value": {"name": "Jack", "city": "London"}},
    {"key": 101, "op": "u", "value": {"name": "Alex", "city": "Atlanta"}},
    {"key": 102, "op": "d", "value": None},
]

state = reconstruct_state(events)
print(state)


assert 101 in state
assert state[101]["name"] == "Alex"
assert state[101]["city"] == "Atlanta"
