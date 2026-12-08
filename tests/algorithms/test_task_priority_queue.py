from data_platform.algorithms.task_priority_queue import TaskQueue

def test_priority_and_fifo_order():
    q = TaskQueue()
    q.push("low", 1)
    q.push("high", 5)
    q.push("medium", 3)
    q.push("high-2", 5)

    assert q.pop() == "high"
    assert q.pop() == "high-2"
    assert q.pop() == "medium"
    assert q.pop() == "low"
    assert q.pop() is None