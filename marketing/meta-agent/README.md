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
lỗi. Ở lượt thử lại lúc 13:40, AI dán URL ảnh `scontent` và xin thông tin
giao hàng khi Dũng đang yêu cầu xem ảnh. Chưa xác định được nguyên nhân lỗi
đính kèm.

Sau khi cập nhật Instructions, dùng
[Test chat của Meta](https://business.facebook.com/business/learn/messenger-ai-agents)
để hỏi lần lượt “Cho xem ảnh Tiempo đỏ trắng size 43” và “Cho xem đủ 4 màu
Tiempo”. Kiểm thẻ có ảnh thực sự hiện đúng phối, một thẻ mỗi màu. Với câu
“Tôi chưa thấy ảnh, gửi lại giúp tôi”, kiểm AI chuyển shop khi ảnh lỗi và
giữ cuộc trò chuyện ở bước xem ảnh, không dán URL hay xin thông tin giao hàng.
Nếu AI vẫn trả lời sai trong Test chat, dùng **Improve agent response** ở
chính lượt đó. Xác minh tiếp trong Messenger sau khi Test chat đạt.

## File danh mục Commerce Manager

[File CSV ở thư mục gốc](../../meta-catalog-yeu-bong-da.csv) dùng để khách xem
ảnh và giá theo phối màu rồi trao đổi size qua Messenger. Mỗi phối có một
thẻ, size ghi trong mô tả. Khi làm mới, đối chiếu kho Admin và hàng đã hẹn
chưa xuất theo quy trình rà size ở trên.

Ảnh chụp lượt nhập ngày 16/12 lúc 13:40 cho thấy nguồn dữ liệu
`29080327821649005` nhận 145 dòng theo SKU, 0 dòng lỗi nhập và 13 dòng được
đánh dấu hết hàng. Meta Agent hiển thị tổng 202 sản phẩm ở ảnh khác cùng lượt;
chưa xác định được toàn bộ nguồn góp vào tổng đó.

Bản gọn có 23 dòng. Tải lại vào nguồn dữ liệu trên và chọn **Replace** nếu
Meta hỏi cách cập nhật. Kiểm mục **Removed** và số sản phẩm của đúng nguồn
sau khi Meta xử lý. Các SKU cũ cần được bỏ khỏi nguồn để thẻ theo size không
xuất hiện cạnh thẻ theo màu. Mục Add top products của Meta Agent có thể còn
hiển thị sản phẩm từ các nguồn khác. Kiểm tra nguồn của thẻ trùng trước khi
chỉnh trong Meta Agent.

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
