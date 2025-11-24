def add_task(name,description,tasks,due_date):
    new_task = {"name":name, "description":description, "due date": due_date, "done":False}
    tasks.append(new_task)
    return tasks

def delete_task(tasks, task_id):
    return [t for t in tasks if t["id"] != task_id]