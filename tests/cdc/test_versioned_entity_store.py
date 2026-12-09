# tests/cdc/test_versioned_entity_store.py

from data_platform.cdc.versioned_entity_store import process_events

def test_newer_event_replaces_older_state():
    mock_data = [
        {
            "entity_id": "A",
            "version": 1,
            "action": "created",
        },
        {
            "entity_id": "B",
            "version": 1,
            "action": "created",
        },
        {
            "entity_id": "A",
            "version": 3,
            "action": "updated",
        },
        {
            "entity_id": "B",
            "version": 2,
            "action": "updated",
        },

    ]
    curr_state = {}
    process_events(curr_state, mock_data)

    assert len(curr_state) == 2
    assert curr_state["A"]["version"] == 3
    assert curr_state["A"]["action"] == "updated"

    assert curr_state["B"]["version"] == 2
    assert curr_state["B"]["action"] == "updated"


def test_duplicate_ignored():
    mock_data = [
        {
            "entity_id": "A",
            "version": 1,
            "action": "created",
        },
        {
            "entity_id": "B",
            "version": 1,
            "action": "created",
        },
        {
            "entity_id": "A",
            "version": 1,
            "action": "created",
        },
        {
            "entity_id": "B",
            "version": 2,
            "action": "updated",
        },
        {
            "entity_id": "B",
            "version": 2,
            "action": "modified",
        }
    ]
    curr_state = {}

    process_events(curr_state, mock_data)

    assert len(curr_state) == 2
    assert curr_state["A"]["version"] == 1
    assert curr_state["A"]["action"] == "created"
    
    assert curr_state["B"]["version"] == 2
    assert curr_state["B"]["action"] == "updated"

def test_stale_event_ignored():
    mock_data = [
        {
            "entity_id": "A",
            "version": 1,
            "action": "created",
        },
        {
            "entity_id": "B",
            "version": 1,
            "action": "created",
        },
        {
            "entity_id": "A",
            "version": 3,
            "action": "updated",
        },
        {
            "entity_id": "B",
            "version": 2,
            "action": "updated",
        },
        {
            "entity_id": "A",
            "version": 2,
            "action": "updated",
        },
        {
            "entity_id": "B",
            "version": 4,
            "action": "updated",
        },
        {
            "entity_id": "B",
            "version": 3,
            "action": "modified",
        },

    ]
    curr_state = {}
    process_events(curr_state, mock_data)


    assert len(curr_state) == 2
    assert curr_state["A"]["version"] == 3
    assert curr_state["A"]["action"] == "updated"

    assert curr_state["B"]["version"] == 4
    assert curr_state["B"]["action"] == "updated"


def test_entities_are_independent():
    mock_data = [
        {
            "entity_id": "A",
            "version": 1,
            "action": "created",
        },
        {
            "entity_id": "B",
            "version": 1,
            "action": "created",
        },
        {
            "entity_id": "A",
            "version": 3,
            "action": "updated",
        },
        {
            "entity_id": "B",
            "version": 2,
            "action": "updated",
        },
        {
            "entity_id": "A",
            "version": 2,
            "action": "updated",
        },
        {
            "entity_id": "B",
            "version": 4,
            "action": "updated",
        },
        {
            "entity_id": "B",
            "version": 3,
            "action": "modified",
        },

    ]
    curr_state = {}
    process_events(curr_state, mock_data)


    assert len(curr_state) == 2
    assert curr_state["A"]["version"] == 3
    assert curr_state["A"]["action"] == "updated"

    assert curr_state["B"]["version"] == 4
    assert curr_state["B"]["action"] == "updated"
    