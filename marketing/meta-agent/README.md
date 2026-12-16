# Meta Agent — hướng dẫn và nội dung sản phẩm

- [Instructions](instructions.md): tám mục Custom Instructions cho AI Meta,
  ưu tiên gửi ảnh, sau đó đến tư vấn, nhận đặt và chuyển việc cho Dũng.
  Dán nội dung từng mục vào thẻ tương ứng trong Meta, thay nội dung cũ của thẻ.
- [Products](product-descriptions.md): nội dung đồng bộ **Name**, **Price** và
  **Description**. Bảng Name có một dòng mỗi màu. Khối Price áp dụng cho mọi
  màu của mẫu. Các màu dùng chung Description khi có cùng size còn, size đã
  hết, cách nhận đặt và đặc điểm tư vấn.

Giữ nội dung dán vào ô mô tả dưới 1.000 ký tự, tính cả khoảng trắng và xuống dòng,
để sửa được trên điện thoại. Đặt “Size còn hàng” và “Size đã hết” ở đầu,
rồi đến các đặc điểm giúp khách chọn giày và yêu cầu kiểm riêng của màu nếu có.
Quy tắc trả lời khách nằm trong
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

## Kiểm tra gửi ảnh

Lượt Messenger ngày 16/12/2026 ghi nhận hai câu AI báo gửi ảnh Tiempo nhưng
trong các tin đó không có tệp đính kèm. Ảnh chụp hộp thư cũng có thông báo
lỗi. Chưa có dữ liệu xác định nguyên nhân của lỗi gửi.

Sau khi cập nhật Instructions, dùng
[Test chat của Meta](https://business.facebook.com/business/learn/messenger-ai-agents)
để hỏi lần lượt ảnh Tiempo đỏ trắng và ảnh cả 4 màu. Kiểm thẻ có ảnh thực sự
hiện đúng phối. Khi ảnh chưa hiện, thử câu “Tôi chưa thấy ảnh” để kiểm lời
chuyển shop. Nếu một ảnh vẫn lỗi, kiểm khả năng gửi thẻ hoặc ảnh của Meta.
Nếu Test chat hiện ảnh, xác minh tiếp trên lượt Messenger do Dũng tự thử.

## Cập nhật Products hàng loạt

Sau mỗi lần sửa file Products để dán vào Meta, agent chạy lệnh dưới đây và
gửi Dũng đường dẫn bản dán mới.

```sh
node marketing/meta-agent/build-products-console.mjs
```

1. Mở **Products** của Yêu Bóng Đá Shop. Nếu bảng đồng bộ cũ còn mở, bấm **Đóng**.
2. Dán file `sync-products.ready.js` vừa tạo vào Console. Script tự xem trước
   chênh lệch của 23 thẻ.
3. Bấm **Lưu thay đổi**. Script điền các ô có thay đổi và đọc lại từng thẻ.

Đổi tên trong cột **Name** và giữ khóa mẫu, màu của file. Trình duyệt nhớ tên
đã đối chiếu để tìm đúng thẻ khi đổi tên ở lượt sau. Nếu tên trên Meta đã đổi
ở máy khác và chưa nhận diện được, thêm cột thứ ba **Tên đang hiển thị** trong
bảng Name và ghi tên chính xác của thẻ đó. Nếu script báo dừng, kiểm tra thẻ
được nêu, đóng Edit product nếu đang mở rồi xem trước lại. Các thẻ đã khớp
sẽ được tự bỏ qua.
