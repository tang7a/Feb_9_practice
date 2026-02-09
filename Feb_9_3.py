def do_action(action, undo_stack, redo_stack):
    undo_stack.append(action)
    redo_stack.clear()
    print("Did:", action)

def undo(undo_stack, redo_stack):
    if not undo_stack:
        print("Nothing to undo")
        return
    action = undo_stack.pop()
    redo_stack.append(action)
    print("Undid:", action)

def redo(undo_stack, redo_stack):
    if not redo_stack:
        print("Nothing to redo")
        return
    action = redo_stack.pop()
    undo_stack.append(action)
    print("Redid:", action)

undo_stack = []
redo_stack = []

do_action("Type A", undo_stack, redo_stack)
do_action("Type B", undo_stack, redo_stack)
undo(undo_stack, redo_stack)
redo(undo_stack, redo_stack)