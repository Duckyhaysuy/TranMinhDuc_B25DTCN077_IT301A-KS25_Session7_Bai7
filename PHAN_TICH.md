 1. Input / Output

Dữ liệu chung: `turns` là list mã người dùng (int, 0 đến 999999), theo thứ tự thời gian.

| Chức năng | Input | Output (trường hợp thường) |
|---|---|---|
| 1. Ghi lượt | chuỗi mã người dùng | thêm vào cuối `turns`, in `Đã ghi lượt của <mã>. Tổng <t> lượt.` |
| 2. Danh sách người chơi | chọn giải pháp 1 hoặc 2 | `<k> người chơi: ...` (10 mã đầu, đủ 6 chữ số) |
| 3. Số lượt của một người | chuỗi mã người dùng | `Người dùng <mã> có <c> lượt.` |
| 4. Đo so sánh | không có (n = 2.000, 4.000, 8.000) | bảng thời gian của hai giải pháp (ms) |
| 5. Thoát | không có | `Tạm biệt!` |

 Các bẫy

| Bẫy | Input | Output |
|---|---|---|
| 1. Giữ thứ tự lượt đầu | 100245 lắc ở lượt 1, 3, 6 | 100245 đứng đầu, chỉ xuất hiện một lần |
| 2. Mã ở biên | `0`, `999999`, `000003` | hợp lệ; `000003` là số 3, in ra `000003` |
| 3. Danh sách rỗng | `[]` | `[]` (chức năng 2 in `0 người chơi: `) |
| 4. Dữ liệu lớn | 300.000 lượt | giải pháp 2 chạy dưới 1 giây |
| 5a. Mã sai | `1000000`, `abc`, `-1`, để trống | `Mã người dùng không hợp lệ (0-999999).`, không ghi lượt |
| 5b. Menu sai | menu chính hoặc menu phụ nhập `9`, chữ, trống | `Lựa chọn không hợp lệ.`, quay về menu chính |

 2. Luồng chương trình

```
turns = make_turns()
lặp:
    in menu chính, đọc lựa chọn
    1: đọc mã -> nếu sai: báo lỗi; nếu đúng: add_turn, in tổng số lượt
    2: đọc giải pháp -> nếu sai: báo lỗi; nếu đúng: gọi unique_v1 / unique_v2, in kết quả
    3: đọc mã -> nếu sai: báo lỗi; nếu đúng: count_turns, in số lượt
    4: với n = 2000, 4000, 8000: tạo dữ liệu thử, đo hai giải pháp, in một dòng
    5: thoát
    khác: báo lỗi
```

Hàm nghiệp vụ nằm trong `lac_xu.py` (không `input()`, `print()`), phần nhập xuất nằm trong `main.py`.

 3. Hai giải pháp

 Giải pháp 1: dò danh sách kết quả

**Ý tưởng:** với mỗi lượt, dò từ đầu danh sách kết quả; chưa có mã này thì thêm vào cuối.

```
lượt  mã      số phần tử phải xét  players sau lượt
1     100245  0                    [100245]                      thêm
2     532001  1                    [100245, 532001]              thêm
3     100245  1                    [100245, 532001]              đã có
4     777777  2                    [100245, 532001, 777777]      thêm
5     000003  3                    [..., 777777, 000003]         thêm
6     100245  1                    không đổi                     đã có
7     888120  4                    [..., 000003, 888120]         thêm
8     532001  2                    không đổi                     đã có
```

```
players = []
với mỗi code trong turns:
    nếu code không có trong players:
        thêm code vào players
trả về players
```

**Trường hợp xấu nhất:** mọi lượt là một người khác nhau. Lượt thứ i phải xét i - 1 phần tử, tổng cộng:

```
0 + 1 + 2 + ... + (n - 1) = n(n - 1) / 2
```

| n | số phần tử phải xét |
|---|---|
| 8.000 | 31.996.000 |
| 300.000 | 44.999.850.000 (khoảng 45 tỷ) |

Độ phức tạp O(n²): n gấp đôi thì thời gian gấp khoảng 4 lần.

 Giải pháp 2: bảng đánh dấu (list True/False)

**Giải pháp dựa vào điều gì của mã người dùng?** Mã là **số nguyên không âm, có giới hạn trên là 999999**. Vì vậy có thể dùng chính mã làm **vị trí (chỉ số)** trong một list 1.000.000 phần tử. `seen[code]` trả lời ngay "đã gặp chưa" mà không phải dò.

```
chỉ số:   0      ...  3     ...  100245  ...  532001  ...  777777  ...  888120  ...  999999
seen:     False       True       True         True         True         True         False
```

```
lượt  mã      seen[mã] trước đó  việc làm
1     100245  False              đánh dấu True, thêm
2     532001  False              đánh dấu True, thêm
3     100245  True               bỏ qua
4     777777  False              đánh dấu True, thêm
5     000003  False              đánh dấu True, thêm
6     100245  True               bỏ qua
7     888120  False              đánh dấu True, thêm
8     532001  True               bỏ qua
=> [100245, 532001, 777777, 000003, 888120]
```

```
seen = list 1.000.000 phần tử False
players = []
với mỗi code trong turns:
    nếu seen[code] là False:
        seen[code] = True
        thêm code vào players
trả về players
```

Mỗi lượt tốn O(1), cả danh sách O(n), cộng thêm một lần tạo bảng cố định 1.000.000 ô.

Cả hai giải pháp chỉ dùng list, không dùng `dict`, `set`, và chỉ đọc `turns` nên không làm đổi danh sách lượt.

 4. So sánh

 Số đo chức năng 4 (Python 3.13.18)

> Số đo lấy trên máy chạy thử. **Khi nộp bài, chạy chức năng 4 trên máy của bạn và thay số vào bảng này.**

| n | giải pháp 1 (ms) | giải pháp 2 (ms) |
|---|---|---|
| 2000 | 7.8 | 3.2 |
| 4000 | 33.1 | 2.1 |
| 8000 | 137.8 | 2.9 |

Dữ liệu đo gồm các mã không trùng nhau (trường hợp xấu nhất của giải pháp 1).

- Giải pháp 1: n gấp đôi thì thời gian tăng khoảng 4 lần, đúng với O(n²).
- Giải pháp 2: gần như không đổi ở các n nhỏ này, vì phần lớn thời gian là tạo bảng 1.000.000 ô.
- Với 300.000 lượt: giải pháp 2 đo được khoảng 32 ms. Giải pháp 1 **ước tính** khoảng 3 phút trở lên (ngoại suy theo n² từ n = 8.000, không đo trực tiếp).

 Bộ nhớ của giải pháp 2 (`sys.getsizeof`)

| Thành phần | Kích thước |
|---|---|
| Bảng `seen` (1.000.000 ô) | 8.000.056 byte, khoảng 8 MB |
| List kết quả khi có 300.000 người | 2.601.560 byte, khoảng 2,6 MB |

Mỗi ô của list là một tham chiếu 8 byte. `True` và `False` là hai đối tượng dùng chung nên không tốn thêm theo số ô. `getsizeof` chỉ tính bản thân list, không tính các số nguyên bên trong. Bảng 8 MB được giải phóng khi hàm chạy xong.

 Bảng 5 tiêu chí

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Tốc độ | O(n²), rất chậm khi nhiều người chơi | O(n), 300.000 lượt khoảng 32 ms |
| Bộ nhớ phụ | gần như không, chỉ có list kết quả | thêm khoảng 8 MB, kể cả khi có ít lượt |
| Độ dễ đọc | rất dễ | dễ, cần hiểu ý "mã là chỉ số" |
| Dễ bảo trì | không phụ thuộc kiểu của mã | phải sửa nếu mã đổi thành chữ, số âm hoặc dải số lớn hơn |
| Phù hợp bối cảnh 12.12 | không đạt | đạt |

## 5. Chọn giải pháp

**Chọn giải pháp 2.**

- Đợt 12.12 có hàng trăm nghìn lượt, giải pháp 1 không đáp ứng được yêu cầu 1 giây.
- Đổi khoảng 8 MB bộ nhớ lấy tốc độ là hợp lý.
- Chỉ dùng list, đúng ràng buộc của hệ thống.

