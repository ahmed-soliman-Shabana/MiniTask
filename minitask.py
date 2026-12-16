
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


def complete_task(tasks, title):
    if title not in tasks:
        raise ValueError("Task not found")

    tasks.remove(title)
    return tasks


def main():
    tasks = []

    add_task(tasks, "Study Python")
    add_task(tasks, "Learn Git")

    print("My Tasks (Main):", tasks)
    print("Total Tasks:", count_tasks(tasks))
    print(get_task_summary(tasks))

    complete_task(tasks, "Study Python")
    print("After completing a task:", tasks)


if __name__ == "__main__":
    main()
