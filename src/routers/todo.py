from fastapi import APIRouter, HTTPException
from ..services import todo
from ..schema.todo import TodoBaseIn

router = APIRouter(prefix="/todo")


@router.get("/")
def read_todo_items():
    return { "data": todo.get_all_todo_items() }


@router.post("/")
def create_todo_item(todo_item: TodoBaseIn):
    try:
        new_item = todo.create_todo_item(todo_item)
        return { "data": new_item }
    except Exception:
        raise HTTPException(status_code=400, detail="Failed to create todo item") 


@router.get("/{item_id}")
def read_todo_item(item_id: int):
    return {"message": f"Details of todo item {item_id}"}

@router.put("/{item_id}")
def update_todo_item(item_id: int):
    return {"message": f"Update todo item {item_id}"}

@router.delete("/{item_id}")
def delete_todo_item(item_id: int):
    return {"message": f"Delete todo item {item_id}"}

@router.patch("/{item_id}/complete")
def complete_todo_item(item_id: int):
    return {"message": f"Mark todo item {item_id} as complete"}

