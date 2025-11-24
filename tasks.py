def add_task(name,description,tasks):
    new_task = {"name":name, "description":description, "status":False}
    tasks.append(new_task)
    return tasks