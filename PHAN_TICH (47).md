# Phân tích và thiết kế: nhập lô mã đơn Ahamove

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
| --- | --- | --- | --- |
| 1\. Xem các mã đã nhập | Không có (đọc stock) | <stt>. <mã> từng dòng, cuối cùng Có <n> mã | Vẫn in Có 0 mã nếu rỗng |
| 2\. Kiểm tra lô | str (cách nhau bởi ,) | Lô <n> mã: không có mã lặp hoặc Lô <n> mã: mã thứ <j> lặp lại mã thứ <i> (<mã>) | Lỗi: Lô không có mã nào (bẫy 4); Lỗi: Mã đơn không hợp lệ: <chuỗi> (bẫy 1, 4) |
| 3\. Nhập lô | str (cách nhau bởi ,) | Đã nhập <a> mã, bỏ <b> mã trùng (+ Mã bị bỏ: <ds> nếu b > 0) | Lỗi: Lô không có mã nào; Lỗi: Mã đơn không hợp lệ: <chuỗi>; không nhập mã nào nếu lỗi |
| 4\. Tra một mã | str | Mã <mã> ở vị trí <i> hoặc Chưa có mã <mã> | Lỗi: Mã đơn không hợp lệ: <chuỗi> (bẫy 1, 4) |
| 5\. Thoát | Không có | Hệ thống có <n> mã. Tạm biệt! | Không có |
| Menu sai | str | In lại menu | Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. |

## 2. Luồng chương trình

1. Khởi tạo stock = make_stock(), known = set(stock), positions = {code: i for i, code in enumerate(stock, 1)}.
2. Lặp vô hạn: gọi show_menu(), đọc lựa chọn (đã strip()).
3. Nếu chọn 1–4: thực thi nghiệp vụ tương ứng, bắt ValueError để in Lỗi: <thông báo> mà không dừng chương trình.
4. Sau chức năng 3 (nếu có mã thêm mới), cập nhật positions cho các mã vừa nối vào cuối stock.
5. Nếu chọn 5: in Hệ thống có <n> mã. Tạm biệt! và thoát vòng lặp.
6. Lựa chọn khác: in Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5..

## 3. Các bước, lưu đồ của first_duplicate; chạy tay

* B1: Khởi tạo từ điển rỗng seen = {} (ánh xạ mã -> vị trí 1-based gặp đầu tiên).
* B2: Duyệt từng cặp (idx, code) với enumerate(codes, 1).
* B3: Nếu code in seen, trả về (seen\[code\], idx) ngay (lần lặp đầu tiên).
* B4: Ngược lại, gán seen\[code\] = idx.
* B5: Hết danh sách mà không trùng, trả về None.

Lưu đồ văn bản: \[Bắt đầu\] -> \[seen = {}\] -> (Còn mã?) --Có--> (code in seen?) --Có--> \[Trả (seen\[code\], idx)\] |                       +--Không--> \[seen\[code\] = idx\] -> (Còn mã?) Không -> \[Trả None\]

Bảng chạy tay với lô 201, 202, 203, 202, 201 (dạng AH000201...):

| Mã thứ | Mã | Đã gặp chưa? | Từ điển sau bước |
| --- | --- | --- | --- |
| 1 | AH000201 | Không | {'AH000201': 1} |
| 2 | AH000202 | Không | {'AH000201': 1, 'AH000202': 2} |
| 3 | AH000203 | Không | {'AH000201': 1, 'AH000202': 2, 'AH000203': 3} |
| 4 | AH000202 | Có (tại 2) -> Dừng, trả (2, 4) | {'AH000201': 1, 'AH000202': 2, 'AH000203': 3} |

## 4. Ba cấu trúc dữ liệu song song

* list (stock): giữ thứ tự nhập thực tế và chỉ số cho chức năng 1 (<stt>. <mã>).
* set (known): trả lời nhanh câu hỏi mã này đã tồn tại trong hệ thống/lô chưa khi kiểm tra/nhập lô.
* dict (positions): trả lời câu hỏi mã này nằm ở vị trí (1-based) nào trong $O(1)$ mà không quét list.
* Thời điểm cập nhật: known và positions phải đồng bộ mỗi khi stock được khởi tạo hoặc được nối thêm mã ở chức năng 3.

## 5. Số phép so và Big-O

* Bản cũ (duyệt cặp (i, j) với $N = 200.000$ mã không lặp): $\frac{N(N-1)}{2} = \frac{200.000 \times 199.999}{2} = 19.999.900.000$ phép so sánh.

| Thao tác | Cách cũ (list / duyệt cặp) | Cách mới (bảng băm set / dict) |
| --- | --- | --- |
| Kiểm tra lô | $O(n^2)$ | $O(n)$ |
| Nhập lô | $O(m \cdot n)$ | $O(m)$ |
| Tra một mã | $O(n)$ | $O(1)$ |
