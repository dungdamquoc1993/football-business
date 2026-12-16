# Meta Agent — hướng dẫn và nội dung sản phẩm

- [Instructions](instructions.md): bản Custom Instructions cho AI Meta, gồm cách
  trò chuyện, tư vấn, nhận đặt và chuyển việc cho Dũng. Giữ trong một file để
  đọc và dán trọn bộ.
- [Products](product-descriptions.md): bản dán vào **Price** và **Description**.
  Dán khối Price cho từng màu của mẫu. Dán riêng đoạn Description đúng tiêu đề
  màu. Các màu dùng chung đoạn khi có cùng size còn, size đã hết, cách nhận
  đặt và đặc điểm tư vấn.

Giữ nội dung dán vào ô mô tả dưới 1.000 ký tự, tính cả khoảng trắng và xuống dòng,
để sửa được trên điện thoại. Đặt “Size còn hàng” và “Size đã hết” ở đầu,
rồi đến các đặc điểm giúp khách chọn giày. Quy tắc tư vấn chung nằm trong
[Custom Instructions](instructions.md).

Mức giảm trên từng mẫu nằm trong Price. Bậc giảm theo số đôi nằm ở mục 8
của Instructions, áp dụng chung khi tính các đơn giày Noel. Đối chiếu
[chính sách giá](../../handbook/chinh_sach_gia.md#noel-và-cuối-năm-2026--đơn-messenger)
khi sửa ưu đãi. Hết đợt, thay lại các ô Price có giá Noel và gỡ mục 8 cùng
tham chiếu ở phần báo giá. Dùng giá và ưu đãi đã xác nhận tại thời điểm đó.

Chỉnh file không tự cập nhật Meta. Chỉ ghi đã áp dụng khi thực sự lưu trên Meta
và có kết quả xác minh. Lịch sử phiên bản dùng Git. Bản tách theo ngày/màu để
thao tác chỉ là file tạm, dọn sau khi dùng.

## Rà size mỗi ngày

Trong lượt rà shop hằng ngày, đọc tồn Admin theo mẫu–màu–size rồi đối chiếu
hàng đã hẹn chưa xuất. Tách hai dòng trong Description. Đưa size còn bán được
vào “Size còn hàng” và size đã xác minh hết vào “Size đã hết”. Size chưa
từng có trong danh mục hoặc tồn chưa rõ cần được xử lý theo hướng dẫn tư vấn
size. Chỉ trừ lượng đã hẹn còn nằm trong số tồn, tránh trừ lần hai khi đã có
phiếu xuất. Tách mô tả khi hai màu có danh sách size còn hoặc đã hết khác nhau.

Tách trạng thái bật bán web khỏi tồn thực. Bata ráp đế sọc đỏ và trắng bạc
có bài bán qua Messenger và đang tắt bán web ở lượt rà 16/12. Danh sách
size của hai màu này để tư vấn sơ bộ, shop kiểm màu, size và lượng trước
khi nhận đặt. Dũng xác nhận nhận đặt XStars Vapor Elite 17 xanh ngọc size 44
qua Messenger khi còn tồn. SKU này đang tắt bán trên web ở lượt rà 16/12.

Đối chiếu danh sách size mới với Description đã xác nhận trên Meta. Cập nhật
các dòng size và mốc kiểm kho trong [Products](product-descriptions.md) rồi báo
Dũng tên mẫu, màu và size đổi trạng thái, kèm nguyên khối size mới để dán.
Lượng tồn thay đổi mà danh sách size còn và đã hết vẫn như cũ thì không cần
sửa Description. Nếu mọi danh sách vẫn khớp, báo hôm đó không có mục cần sửa.

Dũng lưu các mục cần sửa trong Meta Agent. Giữ các mục đã báo mà chưa có xác
nhận lưu để tiếp tục đối chiếu ở lượt sau. Nếu đơn chốt lấy hết một size của
màu đang chạy quảng cáo, báo Dũng ngay khi phát hiện.

## Cập nhật Description hàng loạt

1. Mở bảng **Products** của Yêu Bóng Đá Shop và bỏ bộ lọc tìm kiếm.
2. Dán toàn bộ [script](sync-descriptions.console.js) vào Console của chính tab
   đó. Trong bảng **Đồng bộ Description**, dán toàn bộ nội dung
   [Products](product-descriptions.md) rồi bấm **Xem trước**.
3. Đọc danh sách chênh lệch ở Console. Bấm **Lưu Description** để lưu các thẻ
   có thay đổi. Script đối chiếu tên của 23 thẻ, chỉ điền ô Description rồi
   đọc lại bảng sau từng lượt Save. Price và các trường khác giữ nguyên.

Khi cần cập nhật lần sau, dùng file Products vừa rà kho. Nếu script báo dừng,
kiểm thẻ được nêu, đóng Edit product nếu đang mở và bấm **Xem trước** lại.
Các Description đã khớp sẽ tự bỏ qua.
