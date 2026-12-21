
"""Nghiệp vụ soạn tin nhắn có hoàn tác, làm lại trên ứng dụng Zalo.

Tin nhắn nháp là list các từ. Mỗi thao tác ("gõ", từ) hoặc ("xóa", từ) được đẩy vào ngăn xếp hoàn tác;
hoàn tác chuyển thao tác sang ngăn xếp làm lại. Ngăn xếp cài bằng list (ArrayStack), thêm, lấy ở cuối list.
"""


class ArrayStack:
    """Ngăn xếp cài bằng list _items: đỉnh là phần tử cuối list."""

    def __init__(self):
        self._items = []

    def push(self, value):
        self._items.append(value)

    def pop(self):
        if self.is_empty():
            raise IndexError("ngăn xếp rỗng")
        return self._items.pop()

    def peek(self):
        if self.is_empty():
            raise IndexError("ngăn xếp rỗng")
        return self._items[-1]

    def is_empty(self):
        return len(self._items) == 0

    def size(self):
        return len(self._items)


class Draft:
    """Tin nhắn nháp và hai ngăn xếp hoàn tác, làm lại."""

    def __init__(self):
        self.words = []
        self.undo_stack = ArrayStack()
        self.redo_stack = ArrayStack()

    def text(self):
        return " ".join(self.words) if self.words else "(trống)"


def type_word(draft, text):
    text = text.strip()

    if len(text) < 1 or len(text) > 20 or any(char.isspace() for char in text):
        raise ValueError("Mỗi lần gõ một từ, 1 đến 20 ký tự")

    draft.words.append(text)
    draft.undo_stack.push(("gõ", text))

    while not draft.redo_stack.is_empty():
        draft.redo_stack.pop()

    return text


def delete_word(draft):
    if not draft.words:
        raise ValueError("Tin nhắn đang trống")

    word = draft.words.pop()

    draft.undo_stack.push(("xóa", word))

    while not draft.redo_stack.is_empty():
        draft.redo_stack.pop()

    return word


def undo(draft):
    if draft.undo_stack.is_empty():
        raise ValueError("Không có thao tác để hoàn tác")

    action = draft.undo_stack.pop()
    operation, word = action

    if operation == "gõ":
        draft.words.pop()
    elif operation == "xóa":
        draft.words.append(word)

    draft.redo_stack.push(action)

    return action


def redo(draft):
    if draft.redo_stack.is_empty():
        raise ValueError("Không có thao tác để làm lại")

    action = draft.redo_stack.pop()
    operation, word = action

    if operation == "gõ":
        draft.words.append(word)
    elif operation == "xóa":
        draft.words.pop()

    draft.undo_stack.push(action)

    return action
