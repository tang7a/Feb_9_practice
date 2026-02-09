def add_task(queue, task):
    queue.append(task)
    print("Added:", task)

def run_task(queue):
    if not queue:
        print("No tasks")
        return
    task = queue.pop(0)
    print("Running:", task)

tasks = []
add_task(tasks, "Math")

run_task(tasks)