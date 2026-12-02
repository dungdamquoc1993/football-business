# Bảng duyệt đơn nhập

Dựng từ mục tiêu, tồn thực tế và số đặt của lượt hiện tại. Dùng ảnh đúng
mẫu–màu từ URL/ID catalog Admin, nhúng vào Excel để xem được khi mở file
trên máy khác. Nếu thiếu ảnh đúng, hiện tên mẫu–màu và báo rõ mục thiếu ảnh.

```text
Ảnh           Chỉ tiêu         38   39  …  44  [45]   Tổng
Ảnh màu A     Tồn mục tiêu      3    4  …   2          31
              Tồn hiện tại      4    2  …   1          20
              Đặt xưởng         0    2  …   1           12
```

- Dùng một ảnh cho cả khối ba dòng. Phân cách các khối và tô nền nhẹ,
  in đậm dòng **Đặt xưởng**. Tô cam ô **Tồn hiện tại** khi số của đúng
  màu–size đó vượt mục tiêu. Giữ ba dòng trong bảng duyệt chính. Cam kết
  chưa xuất vẫn thuộc đầu vào tính đơn và hồ sơ đối chiếu.
- Hiện các size thuộc đợt đặt và thêm cột cho size Dũng chọn ngoài cơ cấu.
  Để trống mục tiêu hoặc tồn nếu nguồn chưa có số. Chỉ ghi 0 khi nguồn
  xác nhận bằng 0. Ghi thời điểm đọc tồn và cơ sở mục tiêu ở đầu bảng.
- Khi Dũng sửa số đặt, giữ nguyên đầu vào đã đối chiếu và lưu số chốt
  theo từng ô. Tính lại tổng theo màu, theo size và tổng chung cả ba chỉ
  tiêu. Kiểm tra lại sau mỗi lần thêm hoặc di chuyển cột size, kể cả
  khi cột mới chỉ có số đặt.
- Bản gửi xưởng dùng một dòng mỗi mẫu–màu có số đặt dương, theo thứ tự
  **Ảnh → các size → Tổng**. Kiểm tổng hai bản khớp với số đã chốt.
  Kết xuất ảnh để rà đúng mẫu–màu, ô tô cam, số hiển thị và bố cục
  trước khi giao.
