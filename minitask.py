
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

def main():
    tasks = []

    add_task(tasks, "Study Python")
    add_task(tasks, "Learn Git")

    print("My Tasks (Main):", tasks)
    print("Total Tasks:", count_tasks(tasks))
    print(get_task_summary(tasks))


if __name__ == "__main__":
    main()
