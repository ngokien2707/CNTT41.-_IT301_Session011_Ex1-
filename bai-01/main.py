
"""Chương trình menu dòng lệnh soạn tin nhắn Zalo. Chạy: python main.py"""
from soan_tin import Draft, type_word, delete_word, undo, redo


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== ZALO - SOẠN TIN NHẮN =====")
    print("1. Xem tin nhắn")
    print("2. Gõ một từ")
    print("3. Xóa từ cuối")
    print("4. Hoàn tác")
    print("5. Làm lại")
    print("6. Thoát")


def main():
    draft = Draft()
    draft.words = ["Chào", "anh", "Hùng"]

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-6): ")

        try:
            if choice == "1":
                print("Tin nhắn:", draft.text())

            elif choice == "2":
                word = input("Từ: ")
                result = type_word(draft, word)
                print("Tin nhắn:", draft.text())

            elif choice == "3":
                word = delete_word(draft)
                print(f'Đã xóa "{word}". Tin nhắn: {draft.text()}')

            elif choice == "4":
                action = undo(draft)
                operation, word = action
                print(f'Đã hoàn tác ({operation} "{word}"). Tin nhắn: {draft.text()}')

            elif choice == "5":
                action = redo(draft)
                operation, word = action
                print(f'Đã làm lại ({operation} "{word}"). Tin nhắn: {draft.text()}')

            elif choice == "6":
                print("Đã thoát chương trình.")
                break

            else:
                print("Lỗi: Vui lòng chọn chức năng từ 1 đến 6")

        except ValueError as error:
            print(f"Lỗi: {error}")


if __name__ == "__main__":
    main()
