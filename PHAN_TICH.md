# Phân tích và thiết kế: Xem tiếp FPT Play

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Xem danh sách | Không | Danh sách, Có N chương trình | Rỗng: None, Có 0 chương trình |
| Mở chương trình | Tên (str) | Đang xem: <tên>., báo tên bị bỏ nếu quá 5 | Lỗi: Tên chương trình phải có từ 1 đến 40 ký tự |
| Xem tiếp | Không | Tiếp tục xem: <tên> | Danh sách xem tiếp đang trống. |
| Xem xong | Tên (str) | Đã xem xong <tên>. | Lỗi: Không có <tên> trong danh sách xem tiếp; tên sai độ dài báo như khi mở |

## 2. Luồng chương trình

![Luồng chương trình](so_do_luong.png)

## 3. Sơ đồ head, tail

![Sơ đồ head, tail](so_do_head_tail.png)

## 4. Trường hợp biên

| Phương thức | Trường hợp | Trước | Sau / kết quả |
|---|---|---|---|
| add_first | Rỗng | None | A -> None, head = tail |
| remove | Xóa head | A -> B -> None | B -> None |
| remove | Xóa tail | A -> B -> None | A -> None, tail = A |
| remove | Node duy nhất | A -> None | head = tail = None |
| watch | Đủ 5, mở tên mới | A -> B -> C -> D -> E -> None | F -> A -> B -> C -> D -> None, bỏ E |

## 5. Big-O

O(1): add_first, add_last, next_show.
O(n): count, find, remove, watch, finish.
