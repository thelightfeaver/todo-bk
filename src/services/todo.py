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