def add_task(tasks, title):
    if not title.strip():
        raise ValueError("Task title cannot be empty")

    tasks.append(title)
    return tasks


def count_tasks(tasks):
    return len(tasks)


def main():
    tasks = []

    add_task(tasks, "Study Python")
    add_task(tasks, "Learn Git")

    print("My Tasks:", tasks)
    print("Total Tasks:", count_tasks(tasks))


if __name__ == "__main__":
    main()