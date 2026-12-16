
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
