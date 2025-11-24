def add_task(name,description,tasks):
    new_task = {"name":name, "description":description, "done":False}
    tasks.append(new_task)
    return tasks

def delete_task(tasks, task_id):
    return [t for t in tasks if t["id"] != task_id]