import sys
import os

# Ensure imports work regardless of where the script is run from
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from todo_manager import TodoManager

def display_menu():
    """Displays the main menu as per SPEC-V1 and Task 9."""
    print("\n" + "="*40)
    print("      PHASE I - TODO CONSOLE APP")
    print("="*40)
    print("1. View All Tasks (Task 5)")
    print("2. Add New Task (Task 2/4)")
    print("3. Update Task (Task 6)")
    print("4. Delete Task (Task 7)")
    print("5. Mark Task as Complete (Task 8)")
    print("6. Exit")
    print("="*40)

def main():
    manager = TodoManager()

    print("\n--- Project: AI-Native Spec-Driven Development ---")
    print("--- Status: Phase I - In-Memory Storage ---")

    while True:
        display_menu()
        choice = input("Select an option (1-6): ").strip()

        try:
            if choice == "1":
                # TASK 5: View Tasks
                tasks = manager.get_all_tasks()
                if not tasks:
                    print("\n[!] Notification: Your task list is currently empty.")
                else:
                    print("\n--- CURRENT TASKS ---")
                    for task in tasks:
                        print(task)

            elif choice == "2":
                # TASK 2/4: Add Task
                title = input("\nEnter Task Title (Required): ").strip()
                if not title:
                    print("\n[!] Validation Error: Title is required and cannot be empty.")
                    continue
                description = input("Enter Task Description (Optional): ").strip()
                task = manager.add_task(title, description)
                print(f"\n[OK] Success: Task '{task.title}' created with ID: {task.id}")

            elif choice == "3":
                # TASK 6: Update Task
                task_id_input = input("\nEnter Task ID to update: ").strip()
                if not task_id_input.isdigit():
                    print("\n[!] Error: ID must be a numeric value.")
                    continue

                task_id = int(task_id_input)
                new_title = input("Enter New Title (Press Enter to keep current): ").strip()
                new_desc = input("Enter New Description (Press Enter to keep current): ").strip()

                title_arg = new_title if new_title else None
                desc_arg = new_desc if new_desc else None

                if manager.update_task(task_id, title_arg, desc_arg):
                    print(f"\n[OK] Success: Task {task_id} updated.")
                else:
                    print(f"\n[!] Error: Could not find a task with ID {task_id}.")

            elif choice == "4":
                # TASK 7: Delete Task
                task_id_input = input("\nEnter Task ID to delete: ").strip()
                if not task_id_input.isdigit():
                    print("\n[!] Error: ID must be a numeric value.")
                    continue

                task_id = int(task_id_input)

                # Verification Step (as per Task 7)
                confirm = input(f"Are you sure you want to PERMANENTLY delete task {task_id}? (y/N): ").lower()
                if confirm == 'y':
                    if manager.delete_task(task_id):
                        print(f"\n[OK] Success: Task {task_id} has been removed.")
                    else:
                        print(f"\n[!] Error: Task with ID {task_id} not found.")
                else:
                    print("\n[i] Deletion cancelled.")

            elif choice == "5":
                # TASK 8: Mark Complete
                task_id_input = input("\nEnter Task ID to mark as complete: ").strip()
                if not task_id_input.isdigit():
                    print("\n[!] Error: ID must be a numeric value.")
                    continue

                task_id = int(task_id_input)
                if manager.mark_complete(task_id):
                    print(f"\n[OK] Success: Task {task_id} marked as Complete.")
                else:
                    print(f"\n[!] Error: Task with ID {task_id} not found.")

            elif choice == "6":
                # Exit
                print("\n[i] Shutting down application. Data will be cleared from memory.")
                print("Goodbye!")
                sys.exit(0)

            else:
                print("\n[!] Warning: Invalid choice. Please enter a number between 1 and 6.")

        except ValueError as ve:
            print(f"\n[!] Input Error: {ve}")
        except Exception as e:
            print(f"\n[!] System Error: {e}")

if __name__ == "__main__":
    main()
