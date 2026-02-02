import uuid
from  ..modules.todo import TodoItem
from  ..database import get_session
from ..schema.todo import TodoBaseIn
from sqlmodel import select

def get_all_todo_items():
    with next(get_session()) as session:
        statement = select(TodoItem)
        results = session.exec(statement)
        return results.all()

def create_todo_item(todo_item: TodoBaseIn):
    with next(get_session()) as session:
        todo_item = TodoItem(
            id=uuid.uuid4(),
            **todo_item.model_dump()
        )
        session.add(todo_item)
        session.commit()
        session.refresh(todo_item)
        return todo_item
    
def get_todo_item_by_id(item_id: uuid.UUID):
    with next(get_session()) as session:
        todo_item = session.get(TodoItem, item_id)
        return todo_item
    
def update_todo_item(item_id: uuid.UUID, todo_item: TodoBaseIn):
    with next(get_session()) as session:
        existing_item = session.get(TodoItem, item_id)
        if not existing_item:
            return None
        for key, value in todo_item.model_dump().items():
            setattr(existing_item, key, value)
        session.add(existing_item)
        session.commit()
        session.refresh(existing_item)
        return existing_item
    

def delete_todo_item(item_id: uuid.UUID):
    with next(get_session()) as session:
        todo_item = session.get(TodoItem, item_id)
        if not todo_item:
            return False
        session.delete(todo_item)
        session.commit()
        return True
    
def complete_todo_item(item_id: uuid.UUID):
    with next(get_session()) as session:
        todo_item = session.get(TodoItem, item_id)
        if not todo_item:
            return None
        todo_item.completed = True
        session.add(todo_item)
        session.commit()
        session.refresh(todo_item)
        return todo_item