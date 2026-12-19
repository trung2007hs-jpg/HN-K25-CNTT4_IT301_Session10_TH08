# Phân tích và thiết kế: công thức khuyến mãi Haravan

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Xem giá khuyến mãi | Không cần nhập dữ liệu; đọc công thức và danh sách sản phẩm | In công thức, sau đó mã/tên/giá gốc/giá mới cho từng sản phẩm | Công thức cũ luôn hợp lệ; nếu công thức bị lỗi thì không áp dụng công thức mới |
| Đổi công thức | Chuỗi công thức `str`, ví dụ `" gia  90 * 100 / "` | Chuẩn hóa khoảng trắng và in `Đã áp dụng: gia 90 * 100 /` | Công thức sai: `Biểu thức không hợp lệ`; chia cho 0: `Không chia được cho 0`; giá âm: `Giá sau khuyến mãi của <mã> bị âm`; các lỗi đều giữ công thức cũ |
| Thử công thức | Chọn giải pháp `1` hoặc `2`; công thức `str`; giá gốc `int` không âm | In `Kết quả: <giá>đ` | Menu phụ sai: `Lựa chọn không hợp lệ.`; giá gốc âm hoặc không phải số: `Lỗi: Giá gốc phải là số nguyên không âm`; công thức sai theo hai thông báo nghiệp vụ |
| Đo hai giải pháp | Bộ kích thước `n`, mặc định 1.000, 2.000, 4.000 | In bảng `n | giải pháp 1 (ms) | giải pháp 2 (ms)` | Không đổi dữ liệu hay công thức đang áp dụng |
| Thoát | Chọn `"5"` | In `Đã lưu công thức. Tạm biệt!` và kết thúc | Menu chính sai: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

1. Tạo `Shop` với công thức ban đầu `gia`.
2. Vòng lặp in menu chính và đọc lựa chọn.
3. Chọn 1: tính giá bằng công thức đang dùng và in từng sản phẩm.
4. Chọn 2: chuẩn hóa công thức, thử tính cho 3 sản phẩm bằng `eval_v2`, rồi mới cập nhật công thức.
5. Chọn 3: chọn giải pháp, đọc công thức và giá gốc, gọi `eval_v1` hoặc `eval_v2`, bắt `ValueError` để in lỗi.
6. Chọn 4: tạo công thức benchmark và đo hai hàm.
7. Chọn 5: in lời chào và thoát.

## 3. Hai giải pháp

### Giải pháp 1
Dùng danh sách làm việc. Duyệt tìm toán tử đầu tiên, kiểm tra hai phần đứng trước, tính rồi thay ba phần bằng một kết quả. Lặp lại cho đến khi còn một giá trị.

Chạy tay công thức `gia 3 + 2 * 1 - 4 /`, `gia = 1000`:
```text
[1000,3,+,2,*,1,-,4,/]
→ [1003,2,*,1,-,4,/]
→ [2006,1,-,4,/]
→ [2005,4,/]
→ [501]
```

### Giải pháp 2
Dùng stack. Gặp số thì đưa lên stack; gặp toán tử thì lấy hai giá trị trên cùng, đặt toán hạng phải là giá trị lấy ra sau, toán hạng trái là giá trị lấy ra trước, rồi đưa kết quả trở lại stack.

Chạy tay cùng ví dụ:
```text
1000; 3; +  → 1003
2; *        → 2006
1; -        → 2005
4; /        → 501
```

Mã giả chung:
```text
to_tokens(text, price) -> danh sách token
nếu token là số: đưa vào stack
nếu token là toán tử:
    nếu stack chưa đủ 2: báo biểu thức không hợp lệ
    b = lấy phần tử trên cùng
    a = lấy phần tử kế trên
    stack.append(apply(op, a, b))
cuối: stack chỉ được còn đúng một số
```

## 4. So sánh

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Tốc độ (Big-O, số đo) | Đối với n toán tử, mỗi vòng phải tìm và chép lại phần còn của danh sách; thời gian xấu nhất O(n²) | Duyệt token một lần, tính từng toán tử trên stack; thời gian O(n) |
| Bộ nhớ phụ | Có danh sách làm việc; mỗi lần thay bằng danh sách mới, bộ nhớ phụ phụ thuộc n | O(n) cho stack trong trường hợp công thức dùng nhiều toán hạng |
| Độ dễ đọc | Dễ hình dung vì mô phỏng cách thay từng cụm toán hạng | Ngắn gọn, đọc từ trái sang phải và tự nhiên cho hậu tố |
| Dễ bảo trì | Phải luôn giữ đúng vị trí toán tử và hai toán hạng | Việc thêm kiểm tra stack/toán tử tập trung ở một vòng duyệt |
| Phù hợp công thức dài | Chậm khi n tăng | Phù hợp công thức 200.001 phần trong giới hạn 1 giây |

Phiên bản Python, máy đo: Python 3.12.10 trên Windows 10.

| n | Giải pháp 1 (ms) | Giải pháp 2 (ms) |
|---|---|---|
| 1.000 | 7.028 | 0.579 |
| 2.000 | 15.699 | 1.204 |
| 4.000 | 51.128 | 2.654 |

Lựa chọn và lý do:
Dùng giải pháp 2 làm giải pháp chính. Nó chạy gần tuyến tính, xử lý công thức dài nhanh và cùng một cách kiểm tra giúp kết quả/lỗi giống giải pháp 1. Giải pháp 1 vẫn cần giữ lại để đối chiếu kết quả.
