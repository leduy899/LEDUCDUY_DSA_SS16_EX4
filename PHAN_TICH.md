# Phân tích và thiết kế: soát vé Lotte Cinema

## 1. Input / Output

| Chức năng                           | Input                                                          | Output khi hợp lệ                                                         | Trường hợp thường / bẫy                                                                                                                                                               |
| ----------------------------------- | -------------------------------------------------------------- | ------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Quét vé (`scan`)                    | `tickets` (dict mã->ghế), `scanned` (set), `code_text` (chuỗi) | Trả về ghế, thêm mã vào `scanned`, in `Mời vào, ghế ...`                  | Thường: vé có trong suất và chưa quét. Bẫy 1: quét lại -> `Lỗi: Vé <MÃ> đã quét, ghế <ghế>`, không đổi `scanned`. Bẫy 2: vé lạ/đã hoàn -> `Lỗi: Vé không thuộc suất chiếu này: <MÃ>`. |
| Hoàn vé (`refund`)                  | `tickets`, `scanned`, `code_text`                              | Xóa vé khỏi `tickets`, trả ghế, in `Đã hoàn vé, ghế ... được mở bán lại.` | Thường: vé còn trong suất và chưa quét. Bẫy 3: vé đã quét -> `Lỗi: Vé đã quét, không hoàn được`. Bẫy 2: vé lạ/đã hoàn -> `Lỗi: Vé không thuộc suất chiếu này: <MÃ>`.                  |
| Thống kê - đã vào (`arrived_line`)  | `tickets`, `scanned`                                           | Chuỗi `Đã vào k/n khách`                                                  | Thường: in số khách đã vào trên tổng vé hiện tại. Bẫy 4: sau khi hoàn vé, tổng `n` giảm vì vé đã bị xóa khỏi `tickets`.                                                               |
| Thống kê - chưa vào (`not_arrived`) | `tickets`, `scanned`                                           | List `mã (ghế)` hoặc in `Chưa vào: không có.`                             | Thường: liệt kê vé chưa quét. Bẫy 4: giữ đúng thứ tự bán (duyệt theo `tickets`), vé đã hoàn không còn xuất hiện; nếu tất cả đã vào thì rỗng.                                          |
| Thoát                               | Lựa chọn menu `4`                                              | In `Đã vào k/n khách. Đóng cửa phòng chiếu!` và kết thúc                  | Kết thúc chương trình, không làm hỏng dữ liệu đã xử lý.                                                                                                                               |

Ghi chú: mã vé được chuẩn hóa bằng `strip().upper()` nên `lt1001` và `LT1001` được hiểu là `LT1001`.

## 2. Luồng chương trình

1. Tạo `tickets = make_show()`, `scanned = set()`.
2. Lặp:
   - In menu chính, đọc lựa chọn.
   - Nếu chọn `1`: nhập mã vé, gọi `scan`; thành công thì in ghế mời vào, lỗi `ValueError` thì in `Lỗi: ...`
   - Nếu chọn `2`: nhập mã vé, gọi `refund`; thành công thì in ghế mở bán lại, lỗi thì in `Lỗi: ...`
   - Nếu chọn `3`: in menu phụ, đọc `1/2`; `1` in `arrived_line`, `2` in danh sách `not_arrived` (nối bằng `, `) hoặc `không có`; lựa chọn khác in `Lựa chọn không hợp lệ.`
   - Nếu chọn `4`: in dòng tổng kết và `break`.
   - Còn lại: in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.`
3. Mọi lỗi dữ liệu chỉ báo ra màn hình, chương trình tiếp tục vòng lặp.

Mã giả `scan`:

```text
code = chuẩn_hóa(code_text)
nếu code có trong scanned: báo "Vé <code> đã quét, ghế <ghế>"
nếu code không có trong tickets: báo "Vé không thuộc suất chiếu này: <code>"
thêm code vào scanned
trả về tickets[code]
```

## 3. Sau từng thao tác (theo màn hình mẫu)

| Thao tác      | `scanned`          | Số vé của suất | Kết quả                                          |
| ------------- | ------------------ | -------------: | ------------------------------------------------ |
| Quét `LT1001` | `{LT1001}`         |              8 | Mời vào, ghế F07                                 |
| Quét `lt1001` | `{LT1001}`         |              8 | Lỗi: vé đã quét, ghế F07                         |
| Quét `LT2001` | `{LT1001}`         |              8 | Lỗi: vé không thuộc suất chiếu này               |
| Quét `lt1003` | `{LT1001, LT1003}` |              8 | Mời vào, ghế G01                                 |
| Hoàn `LT1005` | `{LT1001, LT1003}` |              7 | Đã hoàn vé, ghế H10 mở bán lại                   |
| Hoàn `LT1003` | `{LT1001, LT1003}` |              7 | Lỗi: vé đã quét, không hoàn được                 |
| Thống kê `1`  | `{LT1001, LT1003}` |              7 | Đã vào 2/7 khách                                 |
| Thống kê `2`  | `{LT1001, LT1003}` |              7 | Chưa vào: LT1002, LT1004, LT1006, LT1007, LT1008 |
| Thống kê `9`  | `{LT1001, LT1003}` |              7 | Lựa chọn không hợp lệ                            |
| Quét `LT1005` | `{LT1001, LT1003}` |              7 | Lỗi: vé không thuộc suất chiếu này (đã hoàn)     |
| Menu `8`      | `{LT1001, LT1003}` |              7 | Lựa chọn menu không hợp lệ                       |
| Thoát `4`     | `{LT1001, LT1003}` |              7 | Đã vào 2/7 khách. Đóng cửa phòng chiếu!          |

## 4. Dict, set và Big-O

- `scanned` dùng `set` vì cần kiểm tra "đã quét chưa" rất nhanh và không cần lưu trùng. Phép `in`/`add` trên set trung bình O(1).
- `tickets` dùng `dict` (mã vé -> ghế) vì cần tra ghế theo mã vé đúng O(1) trung bình, đồng thời giữ được thứ tự bán (Python dict giữ thứ tự chèn) để thống kê "chưa vào" đúng thứ tự.
- `scan`: kiểm tra set + tra dict + thêm set nên O(1) trung bình, không duyệt danh sách vé.
- `refund`: kiểm tra set/dict và `pop` dict nên O(1) trung bình.
- `not_arrived`: phải duyệt qua các vé còn trong `tickets` để giữ thứ tự bán, nên O(m) với `m` là số vé hiện còn trong suất.

Với suất 100.000 vé, `scan` O(1) giúp quét hàng loạt nhanh; nếu dùng list và `in` thì mỗi lần quét có thể phải duyệt nhiều phần tử nên chậm hơn.
