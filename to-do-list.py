# Urgent Task Stack Implementation (LIFO)

urgent_tasks = []   # using a list as stack

print("------------------------------")

# i. push(task)
def push(task):
    urgent_tasks.append(task)
    print(f'"{task}" added to the urgent stack.')

# ii. pop()
def pop_task():
    if not urgent_tasks:
        print("------------------------------")
        print("No tasks in the stack! (Stack is empty)")
    else:
        removed = urgent_tasks.pop()
        print("------------------------------")
        print(f'"{removed}" completed/removed from the stack.')

# iii. view_top()
def view_top():
    if not urgent_tasks:
        print("------------------------------")
        print("No tasks to view! The stack is empty.")
    else:
        print("------------------------------")
        print(f"Top (most urgent) task: {urgent_tasks[-1]}")

# iv. display_all()
def display_all():
    if not urgent_tasks:
        print("------------------------------")
        print("Stack is empty! No tasks to show.")
    else:
        print("------------------------------")
        print("All urgent tasks (top → bottom):")
        for task in reversed(urgent_tasks):
            print(f"- {task}")
    print("------------------------------")

# -----------------------------
#      TESTING / OUTPUT
# -----------------------------
push("Task A: Assignment completion")
push("Task B: Friends Get together")
push("Task C: Paying Bills")

pop_task()       # removes Task C
view_top()       # shows Task B
display_all()    # shows remaining tasks
