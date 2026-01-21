task_list = {}
task_id = 1

def add_task(task):
    global task_id
    task_list[task_id] = task
    task_id += 1
    return task_list

def remove_task():
    if task_id in task_list:
        del task_list[task_id]
        return True
    return False

def show_task():
    return task_list