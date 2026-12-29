# Phân tích và thiết kế: lịch suất chiếu Galaxy

## 1. Input / Output

| Chức năng | Dữ liệu nhập | Kết quả khi bình thường | Các bẫy dữ liệu |
|---|---|---|---|
| Xem suất chiếu | Chọn 1 ở menu; chọn 1 (theo giờ) hoặc 2 (theo ghế) ở menu phụ | In bảng suất đã xếp và dòng `(xếp xong sau N lượt)`. Lịch gốc không đổi. | Menu phụ nhập 1 hoặc 2. Nếu nhập sai: `Lựa chọn không hợp lệ, vui lòng nhập 1 hoặc 2.` |
| Thêm suất chiếu | Mã suất, tên phim, giờ `HH:MM`, số ghế (0 đến 200) | Thêm một suất mới và in `Đã thêm suất <MÃ>` | Trùng khóa: `Mã suất trống hoặc đã có: S1`. Giờ sai: `Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59`. Ghế sai: `Số ghế phải là số nguyên từ 0 đến 200`. Mã được viết hoa và tên phim bỏ khoảng trắng đầu/cuối. |
| Đặt vé | Mã suất và số vé (1 đến 10) | Trừ ghế và in `Đặt vé thành công. Còn N ghế` | Mã không có: `Không có suất S9`. Số vé sai 0, 11 hoặc không phải số: `Số vé phải từ 1 đến 10`. Đặt quá ghế hoặc suất hết vé: `Suất S3 chỉ còn 0 ghế` hoặc câu tương ứng với số ghế còn lại. |
| Thoát | Chọn 4 ở menu chính | In `Tạm biệt!` rồi kết thúc chương trình | Nhập khác 1 đến 4: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.` |

## 1.1 Năm bẫy dữ liệu cần lưu ý

- **Cùng khóa:** Mã suất không phân biệt hoa thường. Mã `s1` và `S1` là trùng.
- **Dừng sớm:** Bubble sort dùng cờ. Nếu một lượt không đổi chỗ nào thì lịch đã xếp và chương trình dừng.
- **Giờ sai:** Giờ phải đúng 5 ký tự dạng `HH:MM`, từ `08:00` đến `23:59`.
- **Đặt quá số ghế:** Không được làm số ghế âm; nếu vé yêu cầu nhiều hơn ghế còn lại thì báo lỗi.
- **Không sửa lịch gốc:** Khi xem theo giờ hoặc ghế, tạo list mới. Hai cách xem liên tiếp không làm thay đổi thứ tự trong `shows`.

## 2. Luồng chương trình (cả menu phụ)

1. Tạo danh sách suất ban đầu bằng `make_shows()`.
2. In menu chính.
3. Đọc lựa chọn.
4. Nếu chọn 1, in menu phụ và đọc cách xem.
5. Nếu cách xem hợp lệ, sao chép danh sách, xếp bản chép rồi in từng suất.
6. Nếu chọn 2, đọc mã, tên phim, giờ và số ghế; gọi `add_show()` và xử lý lỗi bằng `Lỗi: ...`.
7. Nếu chọn 3, đọc mã và số vé; gọi `book()` và xử lý lỗi bằng `Lỗi: ...`.
8. Nếu chọn 4, in `Tạm biệt!` và thoát.
9. Nếu nhập khác, in thông báo chính hoặc thông báo menu phụ rồi quay lại menu.

Mã giả:

```text
shows = make_shows()
lap lai:
    in menu
    lua_chon = doc nhap
    neu lua_chon == 1:
        in menu phu
        cach_xem = doc nhap
        neu cach_xem sai:
            in loi menu phu
        neu khac:
            rows, so_luot = sort_shows(shows, cach_xem)
            in rows
    neu lua_chon == 2:
        thu add_show(shows, cac_du_lieu_nhap)
        neu loi: in Loi
    neu lua_chon == 3:
        thu book(shows, cac_du_lieu_nhap)
        neu loi: in Loi
    neu lua_chon == 4:
        in Tam biet
        dung
    neu khac:
        in loi menu
```

## 3. Hàm so sánh cho hai cách xếp

Suất `a` đứng trước suất `b` khi:

- **Theo giờ tăng dần:** giờ của `a` nhỏ hơn giờ của `b`; nếu hai giờ bằng nhau thì mã của `a` đứng trước theo thứ tự mã.
- **Theo ghế trống giảm dần:** ghế trống của `a` lớn hơn ghế trống của `b`; nếu ghế bằng nhau thì mã của `a` đứng trước theo thứ tự mã.

So sánh mã không phân biệt hoa thường, ví dụ `S1` đứng trước `S2`.

## 4. Bubble sort có cờ: giải thuật, lưu đồ, chạy tay

### Ý tưởng từng bước

1. Sao chép danh sách để không làm đổi lịch gốc.
2. Bắt đầu một lượt sắp xếp, đặt cờ `swapped = False`.
3. Duyệt từng cặp suất đứng cạnh nhau.
4. Nếu suất trước không đứng trước suất sau theo cách xếp đang chọn, đổi chỗ hai suất.
5. Nếu đổi chỗ thì đặt `swapped = True`.
6. Hết lượt, nếu `swapped = False` thì dừng và trả số lượt đã chạy.
7. Nếu `swapped = True` thì chạy lượt tiếp theo.

Mã giả:

```text
copied = danh sach moi
pass_count = 0
lap lai:
    pass_count = pass_count + 1
    swapped = False
    for i tu 0 den do dai - 2:
        if "suat i khong duoc truoc suat i+1":
            doi cho copied[i] va copied[i+1]
            swapped = True
    if swapped == False:
        dung lap
tra copied, pass_count
```

### Lưu đồ đơn giản

```mermaid
flowchart TD
    A[Bat dau] --> B[Sao chep lich]
    B --> C[pass_count = 0]
    C --> D[pass_count tang len va swapped = False]
    D --> E{Con cap ke nhau?}
    E -->|Co| F[So sanh hai suat]
    F --> G{Can doi cho?}
    G -->|Co| H[Doi cho va swapped = True]
    G -->|Khong| E
    H --> E
    E -->|Khong| I{swapped = False?}
    I -->|Co| J[Tra danh sach va pass_count]
    I -->|Khong| D
```

### Chạy tay theo giờ

Dữ liệu đầu: `S1(19:30), S2(09:15), S3(14:00), S4(10:45), S5(21:50)`.

| Lượt | Trạng thái list sau lượt | Cờ `swapped` | Giải thích ngắn |
|---|---|---|---|
| Đầu | S1, S2, S3, S4, S5 | - | Lịch ban đầu, chưa xếp |
| 1 | S2, S3, S4, S1, S5 | True | Các suất đứng sau được nổi dần lên trước khi gặp S1 |
| 2 | S2, S4, S3, S1, S5 | True | Đổi S3 và S4 để 10:45 đứng trước 14:00 |
| 3 | S2, S4, S3, S1, S5 | False | Không đổi chỗ nào; lần cuối vẫn được chạy để xác nhận lịch đã xếp |
| Cuối | S2, S4, S3, S1, S5 | - | Kết quả đúng giờ tăng dần |

Lượt cuối không đổi chỗ nhưng vẫn phải chạy vì chương trình không biết trước rằng list đã xếp xong. Cờ `swapped = False` ở lượt cuối là dấu hiệu để dừng sau lượt đó.
