import actions as act

def show_help():
  print("""
Available commands:
  add                   - Adding a new task
  update <id> <task>    - Update an existing task
  delete <id>           - Delete an existing task
  mark-in-progress <id> - Marking a task as in progress
  mark-done <id>        - Marking a task as done
  list [status]         - Show all tasks, or filter by status
  help                  - Show this menu
  quit                  - Exit 
  """)

def main():

  show_help()
  
  while True:

    user_input = input("> ").strip()
    
    if not user_input:
      continue
    
    parts = user_input.split(maxsplit=1)

    func = parts[0].lower()
    text_args = parts[1] if len(parts) > 1 else ""

    if func == "add":
      act.add(text_args)

    elif func == "update":
      sub_parts = text_args.split(maxsplit=1)
      
      if len(sub_parts) < 2:
        print("Both ID and text argument needed in order to update a task!")
      else:
        try:
          item_id = int(sub_parts[0])
          new_task = sub_parts[1]
          act.update(item_id, new_task)
        except ValueError:
          print("ID must be a number!")

    elif func == "delete":
      try:
        item_id = int(text_args)
        act.delete(item_id)
      except ValueError:
        print("ID must be a number!")

    elif func == "mark-in-progress":
      try:
        item_id = int(text_args)
        act.mark_in_progress(item_id)
      except ValueError:
        print("ID must be a number!")

    elif func == "mark-done":
      try:
        item_id = int(text_args)
        act.mark_done(item_id)
      except ValueError:
        print("ID must be a number!")

    elif func == "list":
      act.list(text_args)
      
    elif func == "help":
      show_help()
      
    elif func == "quit":
      break
      
    else:
      print(f"Unknown command: '{func}'. Type 'help' to see available commands.")

if __name__ == "__main__":
  main()