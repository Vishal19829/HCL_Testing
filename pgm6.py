undo_stack=[]
redo_stack=[]
text=""
def write(new_text):
    global text
    undo_stack.append(text)
    text += new_text
    redo_stack.clear()
def undo():
    global text
    if undo_stack:
        redo_stack.append(text)
        text=undo_stack.pop()
def redo():
    global text
    if redo_stack:
        undo_stack.append(text)
        text=redo_stack.pop()
write("Hello")
write("World")
print("Current:",text)
undo()
print("After Undo",text)
redo()
print("After redo:",text)