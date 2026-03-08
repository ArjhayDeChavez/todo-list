import json
import os

FILE_NAME = "todos.json"

def load_todos():
    if not os.path.exists(FILE_NAME):
        return []
    with open(FILE_NAME, "r") as file:
        return json.load(file)
    
def save_todos(todos):
    with open(FILE_NAME, "w") as file:
        json.dump(todos, file, indent=4)



def show_menu():
    print("\nTodo List Application")
    print("1. View Todos")
    print("2. Add Todo")
    print("3. Mark Todo as Completed")
    print("4. Remove Todo")
    print("5. Exit")

def main():
    todos = load_todos()
    
    while True:
        show_menu()
        choice = input("Enter your choice: ")
        
        if choice == "1":
            if not todos:
                print("No todos found.")
            else:
                for idx, todo in enumerate(todos, start=1):
                    status = "Done" if todo["completed"] else "Pending"
                    print(f"{idx}. {todo['task']} - {status}")
        
        elif choice == "2":
            task = input("Enter the task: ")
            todos.append({"task": task, "completed": False})
            save_todos(todos)
            print("Todo added successfully.")
        
        elif choice == "3":
            index = int(input("Enter the todo number to mark as completed: ")) - 1
            if 0 <= index < len(todos):
                todos[index]["completed"] = True
                save_todos(todos)
                print("Todo marked as completed.")
            else:
                print("Invalid todo number.")
        
        elif choice == "4":
            index = int(input("Enter the todo number to remove: ")) - 1
            if 0 <= index < len(todos):
                del todos[index]
                save_todos(todos)
                print("Todo removed successfully.")
            else:
                print("Invalid todo number.")
        
        elif choice == "5":
            print("Exiting the application. Goodbye!")
            break
        
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()