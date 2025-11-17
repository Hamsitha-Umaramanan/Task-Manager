import datetime

# Function to validate the due date
def is_valid_date(due_date_str):
    try:
        # Try to convert the string into a datetime object
        datetime.datetime.strptime(due_date_str, "%Y-%m-%d")
        return True
    except ValueError:
        return False

# list to store tasks
tasks = []

def add_task():
    task_name = input("Enter the task name: ")
    task_description = input("Enter the task description: ")
    task_priority = input("Enter the task priority (low, medium, high): ")
    while True:
        task_due_date = input("Enter the due date (YYYY-MM-DD): ")
        if is_valid_date(task_due_date):
            break
        else:
            print("Invalid date format! Please enter the date in YYYY-MM-DD format.")
    task_due_date_obj = datetime.datetime.strptime(task_due_date, "%Y-%m-%d")
    
   

    task = {
        'name': task_name,
        'description': task_description,
        'priority': task_priority,
        'due_date': task_due_date
    }

    tasks.append(task)
    print(f"Task {task_name} added successfully!")



    
# view the task
def view_task():
    if not tasks:
        print("No tasks available!")
    else:
        for i, task in enumerate(tasks, 1):
            print(f"Task {i}")
            print(f"Name: {task['name']}")
            print(f"Description: {task['description']}")
            print(f"Priority: {task['priority']}")
            print(f"Due Date: {task['due_date']}")
            print()



def update_task():
    task_name = input("Enter the task name to update : ")
    
    task_found = False  # Flag to check if the task is found
    
    for task in tasks:
        if task['name'] == task_name:
            task_found = True  # Set the flag to True if task is found
            new_task = input("Enter new name for the task : ")
            task['name'] = new_task
            task['description'] = input("Enter the new description:")
            task['priority'] = input("Enter the new priority:")
            while True:
                new_due_date = input("Enter the new due date (YYYY-MM-DD): ")
                if is_valid_date(new_due_date):
                    task['due_date'] = datetime.datetime.strptime(new_due_date, "%Y-%m-%d")
                    break
                else:
                    print("Invalid date format! Please enter the date in YYYY-MM-DD format.")
            print(f"Task {task_name} updated successfully!")
            return

    if not task_found:
        print(f"Task {task_name} is not found.")

          

# delete the task
def delete_task():
    task_name = input("Enter the task name to delete: ")

    for task in tasks:
        if task['name'] == task_name:
            tasks.remove(task)
            print(f"Task {task_name} deleted successfully!")
            return

    print(f"Task {task_name} is not found!")

# File handling functions
def load_tasks_from_file():
    try:
        with open("tasks.txt", "r") as file:
            lines = file.readlines()
            for line in lines:
                task_data = line.strip().split(",")
                tasks.append({
                    'name': task_data[0],
                    'description': task_data[1],
                    'priority': task_data[2],
                    'due_date': task_data[3]
                })
    except FileNotFoundError:
        print("No previous tasks found. Starting fresh.")

def save_tasks_to_file():
    with open("tasks.txt", "w") as file:
        for task in tasks:
            file.write(f"{task['name']},{task['description']},{task['priority']},{task['due_date']}\n")

# Main function
if __name__ == "__main__": 
    while True:
        print("Task manager")
        print("1. Add task")
        print("2. View task")
        print("3. Update task")
        print("4. Delete task")

        choice = input("Enter the choice: ")

        if choice == "1":
            add_task()
        elif choice == "2":
            view_task()
        elif choice == "3":
            update_task()
        elif choice == "4":
            delete_task()
        else:
            print("Invalid choice. Please try again.")

