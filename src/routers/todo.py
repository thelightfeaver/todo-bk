import uuid
from fastapi import APIRouter, HTTPException
from ..services import todo
from ..schema.todo import TodoBaseIn, TodoBaseUpdate

router = APIRouter(prefix="/todo")


@router.get("/")
def read_todo_items():
    return { "data": todo.get_all_todo_items() }


@router.post("/")
def create_todo_item(todo_item: TodoBaseIn):
    
    new_item = todo.create_todo_item(todo_item)
    if not new_item:
        raise HTTPException(status_code=400, detail="Failed to create todo item") 
    
    return { "data": new_item }


@router.get("/{item_id}")
def read_todo_item(item_id: uuid.UUID):
    item = todo.get_todo_item_by_id(item_id)
    if not item:
        raise HTTPException(status_code=404, detail="Todo item not found")
    return { "data": item }

@router.put("/{item_id}")
def update_todo_item(item_id: uuid.UUID, todo_item: TodoBaseIn):
    updated_item = todo.update_todo_item(item_id, todo_item)
    if not updated_item:
        raise HTTPException(status_code=404, detail="Todo item not found")
    return { "data": updated_item }

@router.delete("/{item_id}")
def delete_todo_item(item_id: uuid.UUID):
    success = todo.delete_todo_item(item_id)
    if not success:
        raise HTTPException(status_code=404, detail="Todo item not found")
    return { "message": "Todo item deleted successfully" }

@router.patch("/{item_id}/complete")
def complete_todo_item(item_id: uuid.UUID):
    completed_item = todo.complete_todo_item(item_id)
    if not completed_item:
        raise HTTPException(status_code=404, detail="Todo item not found")
    return { "data": completed_item }

