
# Phân tích và thiết kế: soạn tin Zalo

## 1. Input / Output

| Chức năng    | Input          | Output                                | Trường hợp lỗi                                  |
| -------------- | -------------- | ------------------------------------- | --------------------------------------------------- |
| Xem tin nhắn  | Không có     | Nội dung tin nhắn                   | Không có                                          |
| Gõ một từ   | Chuỗi ký tự | Tin nhắn mới                        | Từ rỗng, có khoảng trắng, dài hơn 20 ký tự |
| Xóa từ cuối | Không có     | Tin nhắn sau khi xóa                | Tin nhắn trống                                    |
| Hoàn tác     | Không có     | Khôi phục thao tác trước         | Không có thao tác để hoàn tác                |
| Làm lại      | Không có     | Khôi phục thao tác vừa hoàn tác | Không có thao tác để làm lại                 |
| Thoát         | Không có     | Kết thúc chương trình            | Không có                                          |

## 2. Luồng chương trình

1. Khởi tạo tin nhắn ban đầu.
2. Khởi tạo hai ngăn xếp hoàn tác và làm lại.
3. Hiển thị menu.
4. Nhận lựa chọn từ người dùng.
5. Kiểm tra lựa chọn.
6. Thực hiện chức năng tương ứng.
7. Quay lại menu nếu chưa chọn thoát.

## 3. Hai ngăn xếp sau từng thao tác

| Thao tác  | Tin nhắn       | Ngăn xếp hoàn tác (đáy -> đỉnh) | Ngăn xếp làm lại (đáy -> đỉnh) |
| ---------- | --------------- | --------------------------------------- | -------------------------------------- |
| Ban đầu  | Chào anh Hùng |                                         |                                        |
| Xóa Hùng | Chào anh       |                                         |                                        |
| Gõ Lan    | Chào anh Lan   |                                         |                                        |
| Hoàn tác | Chào anh       |                                         |                                        |

## 4. Đỉnh ở cuối hay ở đầu list?

| Thao tác | Đỉnh ở cuối  | Đỉnh ở đầu |
| --------- | ---------------- | --------------- |
| push      | O(1) trung bình | O(n)            |
| pop       | O(1)             | O(n)            |

Đặt đỉnh Stack ở cuối list giúp thao tác thêm và xóa phần tử nhanh hơn vì không cần dịch chuyển các phần tử còn lại.
