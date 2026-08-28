from fastapi import FastAPI,HTTPException,Depends
from pydantic import BaseModel

app=FastAPI()

todos=[]
class Todo(BaseModel):
    id:int
    name:str
    age:int
    address:str
    password:int
    
class ResponseModel(BaseModel):
    id:int
    name:str
    age:int
    address:str
    
@app.post('/todos')
def create_todo(todo:Todo):
    todos.append(todo)
    return todos

@app.get('/todos',response_model=ResponseModel)
def get_todo():
    return todos


@app.get('/todos/{todo_id}',response_model=ResponseModel)
def get_todo(todo_id:int):
    for todo in todos:
        if todo.id==todo_id:
            return todo
    raise HTTPException(status_code=404,detail="todo not found")

@app.put('/todos/{todo_id}')
def update_todo(todo_id:int, updated_todo: Todo):
    for index,todo in enumerate(todos):
        if todo.id==todo_id:
            todos[index]=updated_todo
            return {
                "message": 'todo updated',
                'data':update_todo
            }
    raise HTTPException(status_code=404,detail="todo not found")

@app.delete('/todos/{todo_id}')
def delete_todo(todo_id:int):
    for index,todo in enumerate(todos):
        if todo.id==todo_id:
            todos.pop(index)
            return {"messsage":"todo deleted"}
    raise HTTPException(status_code=404,detail="todo not found")