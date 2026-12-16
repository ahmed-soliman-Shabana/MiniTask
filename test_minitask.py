def add_task(tasks, title):
    if not title.strip():
        raise ValueError("Task title cannot be empty")

    tasks.append(title)
    return tasks


def count_tasks(tasks):
    return len(tasks)


def get_task_summary(tasks):
    total = count_tasks(tasks)
    return f"You have {total} tasks"


def get_pending_tasks(tasks):
    return tasks.copy()


def complete_task(tasks, completed_tasks, title):
    if title not in tasks:
        raise ValueError("Task not found")

    tasks.remove(title)
    completed_tasks.append(title)

    return completed_tasks


def main():
    tasks = []
    completed_tasks = []

    add_task(tasks, "Study Python")
    add_task(tasks, "Learn Git")

    print("My Pending Tasks:", tasks)
    print("Total Tasks:", count_tasks(tasks))
    print(get_task_summary(tasks))

    complete_task(tasks, completed_tasks, "Study Python")

    print("Pending Tasks:", tasks)
    print("Completed Tasks:", completed_tasks)


if __name__ == "__main__":
    main()
import pytest

from minitask import (
    add_task,
    count_tasks,
    get_task_summary,
    get_pending_tasks,
    complete_task,
)


# Fixture

@pytest.fixture
def sample_tasks():
    return ["Study Python", "Learn Git"]


# Normal Tests

def test_add_task():
    tasks = []
    result = add_task(tasks, "Study Python")
    assert result == ["Study Python"]


def test_count_tasks():
    tasks = ["Study Python", "Learn Git"]
    result = count_tasks(tasks)
    assert result == 2


def test_get_task_summary():
    tasks = ["Study Python", "Learn Git"]
    result = get_task_summary(tasks)
    assert result == "You have 2 tasks"


# Edge Case Tests

def test_add_task_to_empty_list():
    tasks = []
    result = add_task(tasks, "Learn Testing")
    assert len(result) == 1


def test_count_empty_list():
    tasks = []
    result = count_tasks(tasks)
    assert result == 0


def test_empty_task_summary():
    tasks = []
    result = get_task_summary(tasks)
    assert result == "You have 0 tasks"


# Exception Tests

def test_add_empty_task():
    tasks = []

    with pytest.raises(ValueError):
        add_task(tasks, "")


def test_add_task_with_spaces():
    tasks = []

    with pytest.raises(ValueError):
        add_task(tasks, "   ")


# Parametrized Tests

@pytest.mark.parametrize(
    "tasks, expected",
    [
        ([], 0),
        (["Study Python"], 1),
        (["Study Python", "Learn Git"], 2),
        (["A", "B", "C"], 3),
    ]
)
def test_count_tasks_parametrized(tasks, expected):
    assert count_tasks(tasks) == expected


# Fixture Tests

def test_count_tasks_with_fixture(sample_tasks):
    assert count_tasks(sample_tasks) == 2


def test_summary_with_fixture(sample_tasks):
    assert get_task_summary(sample_tasks) == "You have 2 tasks"


# Pending Tasks Test

def test_get_pending_tasks():
    tasks = ["Study Python", "Learn Git"]

    result = get_pending_tasks(tasks)

    assert result == ["Study Python", "Learn Git"]
    assert result is not tasks


# Task Completion Tests

def test_complete_task():
    tasks = ["Study Python", "Learn Git"]
    completed_tasks = []

    result = complete_task(tasks, completed_tasks, "Study Python")

    assert result == ["Study Python"]
    assert tasks == ["Learn Git"]
    assert completed_tasks == ["Study Python"]


def test_complete_task_not_found():
    tasks = ["Study Python"]
    completed_tasks = []

    with pytest.raises(ValueError):
        complete_task(tasks, completed_tasks, "Learn Git")


def test_complete_task_empty_list():
    tasks = []
    completed_tasks = []

    with pytest.raises(ValueError):
        complete_task(tasks, completed_tasks, "Study Python")
