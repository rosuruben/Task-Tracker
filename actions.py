from datetime import datetime

def get_now():
  return datetime.now().strftime("%Y-%m-%d %H-%M-%S")

def add():
  now = get_now()
  
  task = {
    "id" : 1,
    "description" : "wash dishes",
    "status" : "todo",
    "createdAt" : now,
    "updatedAt" : now,
  }
  print(task)