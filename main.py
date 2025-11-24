from tasks import add_task
from Storage import load_tasks, save_tasks

def list_tasks(tasks):
    for t in tasks:
        status = "✔" if t["done"] else "✘"
        print(f"{t['id']}. {status} {t['description']}")

def mark_done(tasks, task_id):
    for t in tasks:
        if t["id"] == task_id:
            t["done"] = True
    return tasks

def main():
    tasks = load_tasks()

    while True:
        print("\nCommands: add, list, done, quit")
        cmd = input("> ").strip().lower()

        if cmd == "add":
            desc = input("Description: ")
            tasks = add_task(tasks, desc)
            save_tasks(tasks)

        elif cmd == "list":
            list_tasks(tasks)

        elif cmd == "done":
            tid = int(input("Task ID: "))
            tasks = mark_done(tasks, tid)
            save_tasks(tasks)

        elif cmd == "quit":
            break

if __name__ == "__main__":
    main()