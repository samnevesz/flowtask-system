tasks = []


def create_task(task):
    if task != "":
        tasks.append(task)
        return True
    return False


def show_tasks():
    return tasks


def delete_task(task):
    if task in tasks:
        tasks.remove(task)
        return True
    return False
