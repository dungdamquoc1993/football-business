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
rồi đến các đặc điểm giúp khách chọn giày và mặt sân phù hợp.
Quy tắc trả lời khách nằm trong
[Custom Instructions](instructions.md).

Mức giảm trên từng mẫu nằm trong Price. Bậc giảm theo số đôi nằm ở mục 8
của Instructions, áp dụng chung khi tính các đơn giày xả kho. Đối chiếu
[chính sách giá](../../handbook/chinh_sach_gia.md#xả-kho-đóng-cửa--dũng-chốt-25122026-đơn-messenger)
khi sửa ưu đãi. Hết đợt, thay lại các ô Price có giá xả kho và gỡ mục 8 cùng
tham chiếu ở phần báo giá. Dùng giá và ưu đãi đã xác nhận tại thời điểm đó.

Chỉnh file không tự cập nhật Meta. Chỉ ghi đã áp dụng khi thực sự lưu trên Meta
và có kết quả xác minh. Lịch sử phiên bản dùng Git. Bản tách theo ngày/màu để
thao tác chỉ là file tạm, dọn sau khi dùng.

## Rà size mỗi ngày

Đọc tồn Admin theo mẫu–màu–size trong lượt rà shop hằng ngày và sau khi chốt
đợt gửi. Tính số còn bán được bằng tồn Admin trừ hàng đã chốt còn nằm trong
kho, gồm đơn đã xác nhận trong SaleNote và vận đơn SuperAI chờ lấy hàng.
Đối chiếu cùng hồ sơ/chặng để tính mỗi cam kết một lần. Kiện đã có phiếu
xuất đã giảm tồn Admin. Hàng hoàn chỉ bán lại sau khi shop kiểm và nhập kho.

Đưa size còn bán được vào “Size còn hàng” và size đã hết để nhận đơn mới
vào “Size đã hết”. Dũng chốt 28/12: size còn đủ hàng thì để AI chốt luôn, không
báo khách chờ kiểm kho. Bản hiện tại áp dụng cả cho size còn một đôi, phần này
là đề xuất của agent, Dũng có thể đổi lại. Mô tả không còn câu
“Shop kiểm lại size …”. Size tồn chưa rõ thì để vào “Size đã hết” cho
đến khi rõ. AI vẫn chuyển shop khi khách muốn từ 2 đôi
cùng màu và cùng size. Tách mô tả nếu danh sách size khác giữa hai phối.

Khách mới hẹn qua shop xem hoặc lấy thì chưa trừ, kể cả khi shop đã nhắn giữ
đôi đó. Size vẫn để “Size còn hàng” cho tới khi khách mua hoặc chốt đơn
(Dũng chốt 30/12). Đôi đang mời khách đổi mẫu, hoặc của khách còn thiếu địa
chỉ hay chưa chọn xong, cũng để “Size còn hàng”. Chỉ trừ đôi đã xác định
đóng cho một đơn cụ thể (Dũng chốt 30/12).

AI chỉ biết tồn theo bản CSV gần nhất. Size một đôi vừa có người chốt thì
cập nhật và re-upload CSV sớm để tránh hai khách cùng chốt một đôi. Nếu bị
trùng, ưu tiên khách chốt trước và mời khách sau đổi màu hoặc mẫu còn size.

Tách trạng thái bật bán web khỏi tồn thực. Bata ráp đế sọc đỏ và trắng bạc
có bài bán qua Messenger và đang tắt bán web ở lượt rà 16/12, vẫn nhận đặt
qua Messenger theo danh sách size còn hàng. Dũng xác nhận nhận đặt XStars Vapor Elite 17 xanh ngọc size 44
qua Messenger khi còn tồn. SKU này đang tắt bán trên web ở lượt rà 16/12.

Đối chiếu danh sách size mới với Description đã xác nhận trên Meta. Cập nhật
các dòng size trong [Products](product-descriptions.md) rồi báo
Dũng tên mẫu, màu và size đổi trạng thái, kèm nguyên khối size mới để dán.
Lượng tồn đổi thì cập nhật Description khi thay đổi danh sách size còn
hoặc size đã hết. Nếu các danh sách vẫn khớp, báo hôm đó không
có mục cần sửa.

Khi Agent dùng danh mục quản lý bằng CSV, đưa các dòng size đã đối chiếu vào
`description` của thẻ đúng mẫu và màu trong CSV, rồi cập nhật lại đúng feed
đang cấp danh mục cho Agent. Giữ ID theo phối màu qua các lần cập nhật.
`availability` là trạng thái của cả phối. AI đọc danh sách size trong mô tả.
Re-upload cập nhật danh sách tại thời điểm đối chiếu. Để giữ hàng ngay khi
khách chốt trên Messenger cần kết nối luồng đơn với kho theo SKU. Nếu về sau
dùng feed tải theo lịch, danh sách chỉ mới đến lần đồng bộ gần nhất.

Dũng lưu các mục cần sửa trong Meta Agent. Giữ các mục đã báo mà chưa có xác
nhận lưu để tiếp tục đối chiếu ở lượt sau. Nếu đơn chốt lấy hết một size của
màu đang chạy quảng cáo, báo Dũng ngay khi phát hiện.

## Kiểm tra gửi ảnh

Lượt Messenger ngày 16/12/2026 ghi nhận hai câu AI báo gửi ảnh Tiempo nhưng
trong các tin đó không có tệp đính kèm. Ảnh chụp hộp thư cũng có thông báo
lỗi. Ở lượt thử lại lúc 13:40, AI dán URL ảnh `scontent` và xin thông tin
giao hàng khi Dũng đang yêu cầu xem ảnh. Chưa xác định được nguyên nhân lỗi
đính kèm.

Ở lượt xem Winbro Mercurial Vapor 16 TF lúc 14:07, hai phối hiện trong
Messenger với biểu tượng phát và `0:00`. Bản đồng bộ ghi hai tệp `video/mp4`.
Hai URL `image_link` trong CSV trả ảnh PNG. Chưa đo được thời lượng tệp MP4
hoặc xác định nguồn Meta dùng để tạo tệp. Tin chữ sau đó vẫn xin thông tin
giao hàng khi khách đang chọn màu. Chưa có xác nhận bản Instructions mới đã
được lưu trên Meta ở thời điểm lượt thử này.

Ngày 19/12/2026, Dũng xác nhận đã bổ sung Custom Instruction hướng dẫn khách
xem ảnh trên Fanpage khi gửi ảnh lỗi, thiếu ảnh hoặc khách báo chưa thấy ảnh.
Nội dung bổ sung được lưu tại mục 1 của [Instructions](instructions.md).
Chưa có kết quả thử lại sau lần bổ sung này.

Sau khi cập nhật Instructions, dùng
[Test chat của Meta](https://business.facebook.com/business/learn/messenger-ai-agents)
để hỏi lần lượt “Cho xem ảnh Tiempo đỏ trắng size 43” và “Cho xem đủ 4 màu
Tiempo”. Kiểm thẻ có ảnh thực sự hiện đúng phối, một thẻ mỗi màu. Với câu
“Tôi chưa thấy ảnh, gửi lại giúp tôi”, kiểm AI báo lỗi hiển thị ảnh, hướng
dẫn xem ảnh trên Fanpage, chuyển shop hỗ trợ gửi ảnh và giữ cuộc trò chuyện
ở bước xem ảnh, không dán URL hay xin thông tin giao hàng.
Nếu AI vẫn trả lời sai trong Test chat, dùng **Improve agent response** ở
chính lượt đó. Xác minh tiếp trong Messenger sau khi Test chat đạt.

## File danh mục Commerce Manager

[File CSV ở thư mục gốc](../../meta-catalog-yeu-bong-da.csv) dùng để khách xem
ảnh và giá theo phối màu rồi trao đổi size qua Messenger. Mỗi phối có một
thẻ, size ghi trong mô tả. Khi làm mới, đối chiếu kho Admin và hàng đã hẹn
chưa xuất theo quy trình rà size ở trên.

Ngày 16/12, Commerce Manager hiển thị hai feed Primary trong catalogue
`3385662314933285`. Nguồn `29080327821649005` nhập 145 SKU lúc 13:40, với
0 dòng lỗi nhập và 13 dòng hết hàng. Sau lần nhập bản gọn, nguồn này hiển thị
168 mục. Nguồn `1905440760904740` hiển thị 23 mục. Màn **Products** lọc theo
nguồn thứ hai hiện đúng 23 thẻ, và các thẻ kiểm tra có cả hai nguồn. **Social
assets** từ Page có 57 mục. Popup **Products** của AI hiển thị 225 mục và
cho chọn theo catalogue qua **Change catalogue**. Lượt kiểm chỉ đọc, chưa đổi
kết nối. Thẻ Winbro F50 đã hiện ảnh và nút **View listing** trong lượt Dũng thử.
CSV cấp ảnh từ `image_link` và trang đích của nút từ `link`.

Khi cập nhật một danh mục đang dùng CSV, sửa các dòng liên quan trong
[file danh mục theo phối](../../meta-catalog-yeu-bong-da.csv) và giữ `id` cũ. Đưa size
còn bán được và size đã hết vào `description`. Chỉ chuyển `availability`
sang `out of stock` khi hết toàn bộ size của phối. Dùng `price` cho giá gốc
đã chốt và `sale_price` cho giá giảm trực tiếp đang áp dụng, ghi dạng
`452088 VND`. Khi hết ưu đãi, để trống `sale_price` và bỏ câu mô tả ưu đãi.
Ưu đãi tính theo số đôi cùng đơn nằm trong Instructions.

Ảnh chụp ngày 16/12 lúc 14:24 xác nhận Dũng đã tạo **Catalogue_Products**
(`1476571854629825`). Catalogue có 23 sản phẩm và một nguồn Primary duy nhất
tên **New data feed for Catalogue_Products**. Ảnh popup **Change catalogue**
đã có lựa chọn **Catalogue_Products · 23 items**, còn dấu chọn đang ở
catalogue cũ 225 mục. Chọn **Catalogue_Products**, bấm **Finished** rồi mở
lại Products để xác nhận đang nối 23 mục. Trước khi chỉnh nguồn cũ, kiểm nó
đang được Shop hoặc ads nào sử dụng.

Ngày 19/12, ảnh Dũng cung cấp cho thấy nguồn **New data feed for
Catalogue_Products** đang có 23 sản phẩm, lần tải lên cuối ngày 17/12 lúc 17:13.
Đã chuẩn bị CSV mới gồm 24 phối, giữ 23 ID cũ và thêm
`XS-BATA-RAP-DE-TRANG-SOC-DO-DE-TRANG` với ảnh đế trắng riêng. Lượt rà khoảng
12:13 có 224 đôi tồn thực và 3 đôi đã chốt chưa xuất, còn 221 đôi có thể nhận
đơn mới theo nguồn đã biết. Ba đôi giữ gồm Messi xanh bạc sọc đen size 43,
Bata ráp đế sọc đỏ đế đỏ size 41 và Bata đế bệt sọc xanh size 43. 21 kiện đang
vận chuyển đã xuất kho; tám create cũ còn unknown có vận đơn tiếp theo cùng
liên hệ, SKU, số lượng và đã xuất kho, nên không trừ lại tồn cho các lượt này.
Đã kiểm 24 ID, size, giá gốc, giá Noel và ảnh theo nguồn Admin và chính sách.
Dũng xác nhận lúc 12:25 cùng ngày đôi Bata size 41 đã đặt là đế trắng. Đã sửa SKU trong SaleNote và CSV: đế đỏ còn 39, 41, 42, 43 (mỗi size một đôi); đế trắng còn 40 × 3, 41 × 1, 42 × 1 sau khi trừ đơn giữ. Tổng 221 đôi theo lượt rà không đổi.
Chưa có xác nhận Dũng đã re-upload CSV 24 phối.

Lượt rà 19/12 khoảng 17:28 sau khi tạo năm vận đơn J&T: 225 đôi tồn thực,
6 đôi đã chốt chưa xuất (5 kiện chờ lấy và 1 đôi giữ theo hẹn), còn 219 đôi
có thể nhận đơn mới theo các nguồn đã biết. CSV 24 phối cập nhật Bata đế bệt
trắng sọc đỏ hết size 41; Messi bạc sọc đen size 39 còn một đôi cần kiểm;
Messi trắng đỏ size 43 còn hai đôi. Chưa có xác nhận re-upload bản này.

Lượt rà 22/12 khoảng 08:43 sau khi ghi hàng hoàn và xuất TikTok: 208 đôi
tồn thực, 1 đôi Messi xanh bạc sọc đen size 43 giữ theo hẹn, còn 207 đôi
có thể nhận đơn mới theo các nguồn đã biết. SuperAI có 11 kiện đang vận
chuyển đều đã xuất kho, không có kiện chờ lấy hàng hoặc create đang xếp hàng.
Tám create cũ còn unknown đã đối chiếu ở lượt 19/12. CSV cập nhật 10 phối,
gồm Tiempo xanh nhạt trắng móc chanh hết 45; Messi xanh than bạc sọc cam hết
40; Bata ráp đế sọc đỏ đế đỏ hết 41 và 42; Bata đế bệt sọc xanh hết 40,
sọc đỏ có lại 40 và hết 42. Các size chỉ còn một đôi cần shop kiểm trước
khi nhận đặt. Giữ 24 ID và giá đã chốt. Chờ Dũng re-upload CSV và xác nhận.

Lượt rà 24/12 khoảng 16:17 sau khi nhập 1 đôi XStars Vapor 17 đỏ size 43 và
2 đôi hàng thử Winbro size 43: 203 đôi tồn thực, 1 đôi Messi xanh bạc sọc đen
size 43 giữ theo hẹn, còn 202 đôi có thể nhận đơn mới theo các nguồn đã biết.
Không có kiện chờ lấy hàng. CSV có 26 phối, giữ 24 ID cũ và thêm
`WINBRO-VAPOR16-XANH-COBAN-SOC-HONG` cùng `WINBRO-F50-HYPERFAST-TRANG-DO-SOC-XANH`,
giá gốc và giá Noel theo dòng. Size hết thêm: Tiempo đỏ trắng 43, 45; Tiempo
trắng móc vàng 44; Bata ráp đế sọc đỏ đế đỏ 43; Bata trắng bạc 43; Vapor 16
trắng cam 39. Chờ Dũng re-upload CSV và xác nhận.

Lượt rà sáng 25/12 theo tồn Admin, không có kiện chờ lấy hàng: size còn và hết của
26 phối không đổi, Tiempo trắng móc vàng size 41 có 2 đôi nên bỏ khỏi câu cần kiểm.
Messi xanh bạc sọc đen 43 vẫn để hết vì còn một đôi từng hẹn giữ, dù hồ sơ đã đóng.
Đã đổi sang giá xả kho. Chờ Dũng re-upload CSV, dán mục 8 và xác nhận.

Lượt rà chiều 25/12 khoảng 16:30: 206 đôi tồn thực, trừ 6 đôi đã lên vận đơn J&T
chờ lấy, còn 200 đôi có thể nhận đơn mới theo các nguồn đã biết. Đổi bốn phối:
Vapor 17 trắng vàng hết 42, đỏ hết 40 và size 41 còn một đôi, xanh ngọc hết 41;
Messi trắng hồng size 39 còn một đôi cần kiểm. 22 phối còn lại giữ nguyên. Lúc
16:02 AI vẫn báo khách Vapor trắng vàng còn 38 đến 43. Chờ Dũng re-upload CSV.

Lượt rà sáng 26/12 khoảng 10:05, sau khi xuất 7 đôi TikTok và nhập hàng hoàn:
194 đôi tồn thực, trừ 4 đôi đã lên vận đơn J&T chờ lấy, còn 190 đôi có thể nhận
đơn mới theo các nguồn đã biết. Size đổi ở bốn phối: Vapor 17 đỏ hết 39; Bata ráp
đế trắng bạc hết 42; F50 đỏ hồng sọc đen hết 38; Bata đế bệt sọc đỏ có lại 41.
Bốn phối khác chỉ thêm size cần kiểm. Vapor 17 đỏ 43 cần kiểm vì một trong hai
đôi đang chờ khách chốt. Chờ Dũng re-upload CSV.

Lượt rà chiều 26/12 khoảng 17:00: 190 đôi tồn thực, trừ 6 đôi đã lên vận đơn J&T
chờ lấy và 1 đôi Bata ráp đế sọc đỏ đế trắng size 40 Dũng bán ngoài (Admin chưa ghi
xuất), còn 183 đôi có thể nhận đơn mới theo các nguồn đã biết. Size đổi ở ba phối
Vapor 17: hồng hết 42; trắng vàng hết 40, 41; xanh ngọc hết 39. Messi đen vàng sọc
cam 41, Bata đế trắng 40 và Vapor trắng vàng 43 còn một đôi, thêm vào câu cần kiểm.
Vapor 17 đỏ 43 vẫn cần kiểm vì một trong hai đôi đang chờ khách chốt. Chờ Dũng
re-upload CSV.

Lượt rà chiều 27/12 khoảng 15:57, sau khi xuất 2 đôi TikTok: 182 đôi tồn thực, trừ
16 đôi đã đóng và lên vận đơn J&T chờ lấy cùng 1 đôi Bata ráp đế sọc đỏ đế trắng
size 40 bán ngoài ngày 26/12 (Admin vẫn chưa ghi xuất), còn 165 đôi có thể nhận đơn
mới theo các nguồn đã biết. Size hết thêm ở chín phối: Messi bạc sọc đen 38, 39, 40,
42; Messi trắng đỏ 38, 39, 42; Messi xanh bạc sọc đen 39; Messi xanh than bạc sọc cam
39; Messi đen vàng sọc cam 41; Vapor 17 đỏ 41; Vapor 17 xanh ngọc 38, 40; Tiempo xanh
dương móc bạc 45; F50 đỏ hồng sọc đen 43. Vapor 17 hồng 41 còn một đôi, thêm vào câu
cần kiểm. Vapor 17 đỏ 43 vẫn cần kiểm vì một trong hai đôi đang chờ khách chốt. Chờ
Dũng re-upload CSV.

Cập nhật 27/12 khoảng 16:04: thêm một vận đơn J&T lấy đôi Vapor 17 hồng 41 cuối cùng.
Vapor 17 hồng chuyển 41 sang hết, còn 40 và 43, mỗi size một đôi. Còn 164 đôi có thể
nhận đơn mới, 25 phối còn lại giữ nguyên. Bản CSV này thay bản 15:57. Chờ Dũng
re-upload CSV.

Cập nhật 27/12 khoảng 16:39: thêm hai đơn lấy đôi Messi xanh bạc sọc đen 40 và Vapor 16
trắng móc tím 39 cuối cùng, cả hai size chuyển sang hết. Còn 162 đôi có thể nhận đơn mới,
24 phối còn lại giữ nguyên. Bản CSV này thay bản 16:04. Chờ Dũng re-upload CSV.

Cập nhật 27/12 khoảng 16:47: thêm một đơn lấy đôi Messi xanh bạc sọc đen 41 cuối cùng,
phối này chỉ còn size 38 một đôi. Còn 161 đôi có thể nhận đơn mới, 25 phối còn lại giữ
nguyên. Bản CSV này thay bản 16:39. Chờ Dũng re-upload CSV.

Lượt rà 28/12 khoảng 13:50: 163 đôi tồn thực, trừ 15 đôi của 12 đơn đã chốt chưa có
vận đơn và 1 đôi Bata ráp đế sọc đỏ đế trắng size 40 bán ngoài ngày 26/12 (Admin vẫn
chưa ghi xuất), còn 147 đôi có thể nhận đơn mới theo các nguồn đã biết. Size đổi ở ba
phối: Tiempo trắng móc vàng hết 41; Vapor 17 hồng hết 40; Vapor 17 đỏ có lại 42 do nhận
hàng hoàn. Bỏ câu “Shop kiểm lại size …” ở mọi phối và sửa mục 2, mục 3 của Instructions,
vì AI báo khách chờ kiểm kho cả với size còn nhiều đôi. Bản CSV này thay bản 27/12 16:47.
Dũng báo đã dán mục 2 và mục 3 lên Meta chiều 28/12.

Cập nhật 28/12 khoảng 14:00: thêm hai đơn, gồm Winbro Vapor 16 trắng cam 41 (còn một đôi)
và đôi Vapor 17 xanh ngọc 44 cuối cùng. Vapor 17 xanh ngọc hết toàn bộ size, chuyển
`out of stock`. Còn 145 đôi có thể nhận đơn mới, 25 phối còn lại giữ nguyên. Bản CSV này
thay bản 13:50. Chờ Dũng re-upload CSV.

Lúc 14:08 ngày 28/12 đã ghi phiếu xuất Admin `BAN-20261226-8B1B148D` cho đôi Bata ráp đế
sọc đỏ đế trắng size 40 bán ngoài ngày 26/12. Tồn Admin còn 162 đôi và đã gồm lần xuất này,
các lượt rà sau không trừ riêng nữa. Số bán được vẫn là 145 đôi, CSV không đổi.

Lượt rà 28/12 khoảng 15:30: thêm ba đơn, bốn đôi Tiempo size 41 (đỏ 1, xanh nhạt 2, xanh dương 1).
162 đôi tồn thực, trừ 21 đôi của 17 đơn đã chốt chưa có vận đơn, còn 141 đôi có thể nhận đơn mới.
Size 41 còn đỏ 1, xanh nhạt 4, xanh dương 2 nên không phối nào hết thêm size, CSV giữ nguyên bản
14:00. Lúc 14:28 AI đã báo Tiempo trắng vàng không còn 41, khớp size mới trong CSV.

Lượt rà 28/12 khoảng 17:30: 21 đôi của 17 đơn trên đã xuất kho, Admin còn 141 đôi. Thêm một đơn
lấy đôi Messi xanh bạc sọc đen 38 cuối cùng, còn 140 đôi có thể nhận đơn mới. Phối này hết toàn bộ
size nên CSV chuyển sang `out of stock`; 25 dòng còn lại không đổi. Chờ Dũng tải CSV lên Meta.

Cập nhật 29/12 khoảng 08:45 sau khi xuất 5 đôi TikTok (phiếu `TIKTOK-20261229-A4D1F6C2`): Admin còn
135 đôi giày. Bata đế bệt trắng sọc đỏ hết size 40, còn 41 và 43; 25 dòng CSV còn lại khớp tồn Admin.
Lượt này chỉ đối chiếu Admin, chưa quét đơn Messenger và vận đơn mới từ sau 17:30 ngày 28/12.
Dũng báo đã tải bản CSV này lên Meta sáng 29/12; chưa kiểm lại thẻ trong Products.

Lượt rà 29/12 khoảng 09:27: 135 đôi tồn thực, trừ 6 đôi của 5 đơn đã chốt chưa có vận đơn, còn
129 đôi có thể nhận đơn mới. Ba phối đổi: Tiempo đỏ trắng móc đen hết 41; Messi trắng hồng hết 40;
Messi trắng đỏ hết toàn bộ size, chuyển `out of stock`. 23 dòng còn lại giữ nguyên. Bản CSV này thay
bản 08:45. Chờ Dũng tải CSV lên Meta.

Lượt rà 29/12 khoảng 11:31: tồn thực vẫn 135 đôi, chưa có phiếu xuất mới từ lượt 09:27. Trừ một lần
14 đôi của 13 đơn đã chốt chưa có vận đơn (6 đôi của 5 đơn đã tính lúc 09:27 và 8 đôi của 8 đơn mới),
còn 121 đôi có thể nhận đơn mới. Hai phối đổi: F50 xanh lá sọc đen hết 43, 44; Vapor 16 trắng móc tím
đế xanh hết 38. 24 dòng còn lại giữ nguyên. Bản CSV này thay bản 09:27. Chờ Dũng tải CSV lên Meta.

Lượt rà 29/12 khoảng 14:07: tồn thực 134 đôi sau phiếu xuất 1 đôi TikTok. Trừ một lần 19 đôi của 18
đơn đã chốt chưa có vận đơn (14 đôi của 13 đơn đã tính lúc 11:31 và 5 đôi của 5 đơn mới), còn 115 đôi
có thể nhận đơn mới. Một phối đổi: F50 xanh lá sọc đen hết thêm 38, còn 39, 40, 41, 42. 25 dòng còn
lại giữ nguyên. Bản CSV này thay bản 11:31. Chờ Dũng tải CSV lên Meta.

Lượt rà 29/12 khoảng 16:41: tồn thực vẫn 134 đôi. Thêm 2 đơn F50 xanh lá sọc đen 39 trong khi size này
chỉ còn 1 đôi chưa có người chốt, nên thiếu 1 đôi. Tổng 20 đơn 21 đôi chưa có vận đơn, còn 114 đôi có
thể nhận đơn mới. Một phối đổi: F50 xanh lá sọc đen hết thêm 39, còn 40, 41, 42. 25 dòng còn lại giữ
nguyên. Bản CSV này thay bản 14:07. Chờ Dũng tải CSV lên Meta.

Lượt rà 30/12 khoảng 09:05: tồn thực 117 đôi sau khi xuất các đơn gửi 29/12, nhập hàng hoàn và kiểm kho.
Tính thêm 2 đôi F50 xanh lá sọc đen 40 Dũng báo hoàn về trong ngày; 2 đôi này chưa nhập kho Admin. Trừ
9 đôi giữ cho đơn đã chốt, đơn chờ khách trả lời và một khách hẹn qua shop, còn 110 đôi có thể nhận đơn
mới. Tiempo đỏ trắng móc đen 44 có 2 khách chốt nhưng chỉ còn 1 đôi, thiếu 1 đôi. Bảy phối đổi:

- Tiempo đỏ trắng móc đen hết 44. Tiempo trắng móc vàng có lại 44.
- Messi bạc sọc đen có lại 38, 40.
- F50 xanh lá sọc đen có lại 38, vẫn nhận 40. F50 trắng đỏ sọc xanh hết 43, chuyển `out of stock`.
- Vapor 16 trắng cam đế xanh hết 41.
- Vapor 17 hồng chuyển `out of stock` vì đôi 43 cuối giữ cho khách hẹn trưa 30/12. Trừ như vậy là
  sớm theo quy tắc Dũng chốt sau đó. Đôi này đã bán ngoài cùng ngày, phiếu xuất Admin
  `BAN-20261230-A987B260`, nên dòng CSV giữ nguyên.

19 dòng còn lại giữ nguyên. Bản CSV này thay bản 29/12 16:41. Chờ Dũng tải CSV lên Meta.

Lượt rà 30/12 khoảng 14:03: tồn thực 115 đôi, cộng 2 đôi F50 xanh lá sọc đen 40 đang hoàn về trong ngày.
Trừ 21 đôi của các đơn đã chốt và 3 đôi để dành mời khách bị thiếu hàng đổi mẫu, còn 93 đôi có thể nhận
đơn mới. Mười phối đổi:

- Tiempo trắng móc vàng hết 45. Tiempo xanh dương móc bạc hết 44.
- Messi bạc sọc đen hết 43.
- Bata ráp đế: sọc xanh ngọc hết 40, sọc đỏ đế trắng hết 41. Trắng bạc và sọc đỏ đế đỏ hết 39, chuyển
  `out of stock`; đôi sọc đỏ đế đỏ 39 đang để dành mời khách đổi.
- F50 xanh lá sọc đen hết 38, 40, 42, chỉ còn 41. F50 đỏ hồng sọc đen hết 41 và 42; đôi 42 đang để dành
  mời khách đổi.
- Vapor 16 trắng móc tím đế xanh hết 41, đôi này đang để dành mời khách đổi.

16 dòng còn lại giữ nguyên. Bản CSV này thay bản 09:05. Chờ Dũng tải CSV lên Meta. Khách từ chối đôi
để dành thì mở lại size đó.

Lúc 14:09 ngày 30/12 đã nhập kho 2 đôi F50 xanh lá sọc đen 40 hoàn về, phiếu `TIKTOK-HOAN-20261230-F50XANH-40`.
Tồn Admin thành 117 đôi và đã gồm 2 đôi này, các lượt rà sau không cộng riêng nữa. Cả 3 đôi size 40 đã có
khách chốt nên CSV không đổi.

Cập nhật 30/12 khoảng 14:12: khách được mời đổi sang F50 đỏ hồng sọc đen 42 đã từ chối, nên mở lại size 42.
Phối này còn 39, 40, 42; 25 dòng còn lại giữ nguyên, còn 94 đôi có thể nhận đơn mới. Bản CSV này thay bản
14:03. Chờ Dũng tải CSV lên Meta.

Cập nhật 30/12 khoảng 14:28: để dành đôi F50 đỏ hồng sọc đen 40 cuối cùng cho đơn mới, nên đỏ hồng còn 39, 42.
F50 xanh lá sọc đen 38 đã hết suất từ trước. 25 dòng còn lại giữ nguyên, còn 93 đôi có thể nhận đơn mới. Bản này thay
bản 14:12. Chờ Dũng tải CSV lên Meta.

Lúc 14:50 30/12: có thêm đơn lấy 1 đôi Vapor 16 trắng móc tím 42, size này còn 1 đôi nên CSV không đổi, còn 92 đôi
có thể nhận đơn mới. 14:46 AI vẫn báo còn F50 xanh lá sọc đen 42 dù CSV từ 14:03 đã ghi hết.

Lúc 15:00 30/12: có đơn lấy 1 đôi Tiempo xanh nhạt trắng móc chanh 40, size này còn 2 đôi. Khách này bỏ đôi F50 đỏ
hồng sọc đen 40, đôi đó để dành mời khách đang thiếu xanh lá 40 nên CSV vẫn ghi hết. Đôi Bata trắng sọc đỏ đế đỏ 39
để dành đã có khách nhận. CSV không đổi, còn 91 đôi có thể nhận đơn mới.

Cập nhật 30/12 khoảng 15:18: theo quy tắc Dũng chốt, mở lại 3 đôi trước đó để dành cho khách chưa chốt xong. F50 đỏ
hồng sọc đen còn 39, 40, 41, 42; Vapor 16 trắng móc tím đế xanh còn 40, 41, 42, 43. 24 dòng còn lại giữ nguyên. Tồn
Admin 116 đôi, trừ 22 đôi của 17 đơn chờ hãng lấy, còn 94 đôi có thể nhận đơn mới. Bản này thay bản 14:28. Dũng
báo đã tải CSV lên Meta khoảng 15:20.

Lượt rà khoảng 17:08 ngày 30/12, sau khi J&T lấy đợt trước: đã ghi SaleNote 3 đơn mới, mỗi đơn một đôi.
Theo tồn Admin và các đơn vừa chốt, CSV chuyển sang hết size với Messi bạc sọc đen 38,
Messi đen vàng sọc cam 43 và Vapor 16 trắng móc tím đế xanh 42. Cả ba phối vẫn còn size khác.
Bản này thay bản 15:18. Chờ tải CSV lên Meta.

Cập nhật khoảng 17:15 ngày 30/12: thêm hai đơn đã chốt vào SaleNote, tổng ba đôi.
Sau khi dành đúng ba đôi cuối cho hai đơn, CSV chuyển sang hết Tiempo đỏ trắng móc đen 38,
Tiempo xanh nhạt trắng móc chanh 43 và Bata đế bệt trắng sọc xanh 42. Cả ba phối vẫn còn size khác.
Bản này thay bản 17:08. Chờ tải CSV lên Meta.

Cập nhật khoảng 17:28 ngày 30/12: Dũng dành đôi Bata đế bệt trắng sọc đỏ 41 cuối cùng cho đơn TikTok sẽ gửi.
CSV chuyển size 41 sang hết hàng, phối này còn size 43. Đôi size 41 chờ bàn giao và vẫn nằm trong tồn Admin.
Theo lượt rà 17:27, sau khi dành thêm đôi TikTok thì còn 87 đôi có thể nhận đơn mới. Chờ tải CSV lên Meta.

Cập nhật khoảng 09:45 ngày 31/12: thêm 8 đơn chốt, mỗi đơn một đôi, đã ghi SaleNote và chưa có vận đơn.
CSV chuyển sang hết: Tiempo đỏ trắng móc đen 40, Messi bạc sọc đen 40, Bata ráp trắng sọc đỏ đế trắng 40
và Vapor 16 trắng cam đế xanh 43. Vapor 16 trắng cam đế xanh hết toàn bộ size nên chuyển `out of stock`.
Tồn Admin 89 đôi giày, trừ 8 đơn này và đôi Bata đế bệt 41 dành cho TikTok thì còn 80 đôi có thể nhận đơn mới,
đã gồm 1 đôi Tiempo xanh dương móc bạc 41 hoàn về nhập kho sáng 31/12. Bản này thay bản 17:28. Chờ tải CSV lên Meta.

Khoảng 10:20 ngày 31/12: Dũng báo đã tải CSV 09:45 lên Meta và đôi Bata đế bệt trắng sọc đỏ 41 đã gửi cho đơn TikTok
ngày 30/12. Đã xuất kho phiếu `TIKTOK-20261230-B5254A10`, Admin còn 88 đôi, các lượt rà sau không trừ riêng đôi này nữa.
Trừ 8 đơn chốt sáng nay và 1 đôi Tiempo 41 khách đã đồng ý đổi (chờ rõ màu) thì còn 79 đôi có thể nhận đơn mới. CSV không đổi.

Khoảng 15:45 ngày 31/12: rà lại sau thêm 1 đơn chốt Tiempo xanh nhạt trắng móc chanh 41 (Admin 3 đôi, trừ đơn này còn 2).
Không size nào chuyển sang hết nên CSV không đổi, không cần tải lại lên Meta. Còn 78 đôi có thể nhận đơn mới.
Trong ngày AI vẫn nhận nhầm Vapor 16 trắng móc tím 42 và báo nhầm Tiempo đỏ trắng móc đen 44 còn hàng, dù CSV đã ghi hết.

Khoảng 16:40 ngày 31/12: rà lại sau thêm 1 đơn chốt Tiempo trắng móc vàng 40 (Admin 4 đôi, trừ đơn này còn 3).
Không size nào chuyển sang hết nên CSV không đổi, không cần tải lại lên Meta. Còn 77 đôi có thể nhận đơn mới.

Khoảng 16:42 ngày 31/12: thêm 1 đơn chốt Messi 19 trắng hồng 42 (Admin 2 đôi, trừ đơn này còn 1).
CSV vẫn không đổi. Còn 76 đôi có thể nhận đơn mới. Trong hội thoại này AI báo nhầm giá 248k của Tiempo đỏ cho đôi Messi 168k khách đang hỏi.

Khoảng 17:00 ngày 31/12: thêm 1 đơn chốt Vapor 16 xanh coban sọc hồng 43, đôi cuối cùng, shop bớt còn 200.000đ cho khách này.
CSV chuyển màu xanh coban sang hết hàng. Giá niêm yết các đôi Vapor 16 còn lại giữ 248k. Còn 75 đôi có thể nhận đơn mới. Chờ tải CSV lên Meta.

Khoảng 17:40 ngày 31/12: thêm 1 đơn chốt Tiempo trắng móc vàng 42, đôi cuối cùng (Admin 2 đôi, dành cho hai đơn).
CSV chuyển size 42 của màu này sang hết. Còn 74 đôi có thể nhận đơn mới. Bản này thay bản 17:00, chờ tải lên Meta.

Khoảng 09:15 ngày 01/01/2027: nhập kho 2 đôi hoàn, phiếu `TIKTOK-HOAN-20270101-32B3E9D2`. CSV mở lại F50 đỏ hồng
sọc đen 43 và Bata ráp đế trắng sọc xanh ngọc 40. Đối chiếu đủ 26 phối với Admin: khớp, 76 đôi giày. Chưa quét đơn
chốt mới trên Messenger sau 17:40 ngày 31/12. Bản này thay bản 17:40, chờ tải lên Meta. Cùng lượt, sửa đoạn đầu mục 3
của Instructions: bài đăng khác Products thì AI luôn theo Products và trả lời luôn. Chờ Dũng dán lên Meta.

Khoảng 10:00 ngày 01/01/2027: quét Messenger tới 09:58, thêm 8 đơn chốt từ tối 31/12. CSV chuyển sang hết: Tiempo xanh nhạt
móc chanh 41, Messi xanh than bạc sọc cam 43, Vapor 17 đỏ 42, Vapor 17 trắng vàng 43. Bata đế bệt sọc xanh và sọc đỏ
hết toàn bộ size nên chuyển `out of stock`. Bata ráp đế trắng sọc đỏ đế trắng cũng chuyển `out of stock`: sáng 01/01 Dũng
báo khách mẫu này hết, trong khi Admin còn ghi 1 đôi size 42, chờ Dũng kiểm. Tồn Admin 76 đôi giày, trừ 8 đơn và
đôi này thì còn 67 đôi có thể nhận đơn mới. Bản này thay bản 09:15, chờ tải lên Meta. Cùng lượt, đồng bộ lại toàn bộ
dòng size trong product-descriptions.md theo CSV.

Khoảng 11:40 ngày 01/01/2027: quét Messenger tới 11:39, thêm 1 đơn chốt và 1 khách đổi mẫu. CSV chuyển sang hết: Bata ráp
đế trắng sọc xanh ngọc 42, F50 đỏ hồng sọc đen 43. Mở lại Messi xanh than bạc sọc cam 43 vì khách đổi sang F50. Đối chiếu
đủ 26 phối với Admin: 76 đôi giày, trừ 9 đơn chờ gửi và đôi Bata ráp sọc đỏ đế trắng 42 còn chờ kiểm, còn 66 đôi có thể
nhận đơn mới. Bản này thay bản 10:00, chờ tải lên Meta. Cùng lượt thấy mô tả Messi 19 ghi “đã khâu đế” trong khi Dũng
báo khách mẫu xanh than chỉ khâu mũi, chờ Dũng xác nhận để sửa câu này.

Trưa 01/01/2027: Dũng chốt Messi 19 còn 148.000đ cho khách hỏi mới, chưa chạy ads. Đổi giá cả 6 màu trong CSV,
product-descriptions.md và mục 8 của Instructions. Bản này gồm cả tồn 11:40, chờ tải CSV và dán mục 8 lên Meta.

Khoảng 15:10 ngày 01/01/2027: quét Messenger tới 15:01, thêm 2 đơn chốt. CSV chuyển F50 đỏ hồng sọc đen 42 sang hết, còn
39, 40, 41. Đơn còn lại lấy Tiempo xanh dương móc bạc 39, size này còn 2 đôi nên giữ còn hàng. Đối chiếu đủ 26 phối với
Admin: 76 đôi giày, trừ 11 đơn chờ gửi và đôi Bata ráp sọc đỏ đế trắng 42 còn chờ kiểm, còn 64 đôi có thể nhận đơn mới.
Bản này thay bản trưa 01/01, chờ tải lên Meta.

Khoảng 17:15 ngày 01/01/2027: quét Messenger tới 17:13, thêm 2 đơn chốt. CSV chuyển F50 đỏ hồng sọc đen 41 sang hết, còn
39, 40. Đơn còn lại lấy Tiempo trắng móc vàng 40, size này còn 2 đôi nên giữ còn hàng. Trừ tiếp 2 đơn này khỏi mức 15:10
thì còn 62 đôi có thể nhận đơn mới. Bản này thay bản 15:10, chờ tải lên Meta.

Khoảng 17:40 ngày 01/01/2027: quét Messenger tới 17:38, thêm 1 đơn chốt Vapor 16 trắng móc tím 40, đôi cuối của size này.
CSV chuyển size 40 sang hết, còn 41, 43. Còn 61 đôi có thể nhận đơn mới. Bản này thay bản 17:15, chờ tải lên Meta.

Khoảng 22:20 ngày 01/01/2027: Dũng bán ngoài 1 đôi Vapor 16 trắng móc tím 41, phiếu xuất `BAN-20270101-5F19A024`. CSV chuyển
size 41 sang hết, chỉ còn 43. Còn 60 đôi có thể nhận đơn mới, chưa quét Messenger sau 17:38. Bản này thay bản 17:40, chờ tải
lên Meta.

Khoảng 22:50 ngày 01/01/2027: Dũng xác nhận Bata ráp sọc đỏ đế trắng đã gửi đi hết, Admin sửa size 42 từ 1 về 0, phiếu kiểm
`KIEM-20270101-06830ED6`. Một đôi F50 xanh lá 41 dành cho đơn TikTok đóng ngày 02/01, chưa xuất kho, size này còn 3 đôi.
Admin 60 đôi giày, trừ đôi TikTok còn 59 đôi có thể nhận đơn mới. CSV không đổi.

Khoảng 13:10 ngày 02/01/2027: quét Messenger tới 13:09, thêm 8 đơn chốt đủ hàng, tổng 9 đôi. CSV chuyển hết sạch F50 đỏ
hồng sọc đen và F50 xanh lá sọc đen; chuyển sang hết: Tiempo đỏ trắng móc đen 42, Tiempo xanh dương móc bạc 40, Messi xanh
than 38, Messi đen vàng 42. Admin 58 đôi giày sau khi xuất 2 đôi F50 xanh lá 41 cho TikTok sáng 02/01, trừ 9 đôi còn 49 đôi
có thể nhận đơn mới. Bản này thay bản 22:20 ngày 01/01, chờ tải lên Meta.

Khoảng 13:35 ngày 02/01/2027: quét tiếp Messenger tới 13:30, thêm một đơn Tiempo xanh dương móc bạc 42, size này còn 2 đôi.
Còn 48 đôi có thể nhận đơn mới. Không size nào chuyển sang hết nên CSV giữ nguyên bản 13:10.

Khoảng 13:45 ngày 02/01/2027: thêm một đơn Vapor 17 đỏ 43 chốt 13:36, hai đôi cuối đều đã có khách. CSV chuyển Vapor 17 đỏ
sang hết sạch. Còn 47 đôi có thể nhận đơn mới. Bản này thay bản 13:10, chờ tải lên Meta.

Khoảng 14:55 ngày 02/01/2027: quét tiếp Messenger tới 14:56, thêm một đơn Tiempo xanh dương móc bạc 42 (khách đổi từ đỏ 42 đã
hết), size này còn 1 đôi. Còn 46 đôi có thể nhận đơn mới. Không size nào chuyển sang hết nên CSV giữ nguyên bản 13:45.

Khoảng 15:00 ngày 02/01/2027: thêm một đơn Messi xanh than bạc sọc cam 41 chốt 14:58, đôi cuối của size này. CSV chuyển size 41
sang hết, màu này còn 42, 43. Còn 45 đôi có thể nhận đơn mới. Bản này thay bản 13:45, chờ tải lên Meta.

Khoảng 15:05 ngày 02/01/2027: khách của đơn trên đổi sang size 42. Messi xanh than bạc sọc cam còn 41, 43, hết 42. Vẫn còn 45 đôi.
Bản này thay bản 15:00, chờ tải lên Meta.

Khoảng 15:10 ngày 02/01/2027: nhập lại 1 đôi Tiempo trắng móc vàng 40 hoàn từ TikTok, size này từ 2 lên 3 đôi.
Còn 46 đôi bán được. File danh mục không đổi vì size 40 vốn đang ghi còn hàng.

Khoảng 15:35 ngày 02/01/2027: quét tiếp Messenger tới 15:32, thêm một đơn Tiempo xanh dương móc bạc 41, size này còn 2 đôi.
Còn 45 đôi bán được. Không size nào chuyển sang hết nên CSV giữ nguyên bản 15:05.

Khoảng 17:15 ngày 02/01/2027: quét tiếp Messenger tới 17:09, không có đơn mới, vẫn còn 45 đôi, CSV giữ nguyên bản 15:05.
Lúc 15:47 AI vẫn báo F50 đỏ hồng sọc đen còn 39, 40 theo thẻ sản phẩm dù cả hai đã hết, nên danh mục trên Meta lúc đó chưa theo bản 15:05.

Khoảng 17:35 ngày 02/01/2027: khách đặt Messi xanh than bạc sọc cam 38 chuyển sang hẹn qua xem tận nơi ngày 03/01, chưa xác định
đóng hàng nên size 38 mở lại. Màu này còn 38, 41, 43. Còn 46 đôi bán được. Bản này thay bản 15:05, chờ tải lên Meta.
Lúc 17:18 và 17:25 AI vẫn báo còn Tiempo đỏ trắng móc đen 40, 42 và Vapor 17 đỏ 43 dù đều đã hết.

Từ tối 01/01 đến trưa 02/01 AI báo còn hàng sai: F50 đỏ hồng đủ size 39–42, F50 trắng đỏ 43, Tiempo trắng vàng 41, Vapor 16
trắng móc tím 41. Riêng F50 đỏ hồng nhiều khả năng lấy từ caption quảng cáo còn ghi đủ bốn size. F50 đỏ hồng 40 và Tiempo đỏ
42 chỉ có một đôi nhưng AI nhận nhiều khách.

Trong ngày 30/12 AI nhận nhầm Tiempo đỏ trắng móc đen 41 cho hai khách lúc 11:22 và 12:52, dù CSV đã ghi
hết từ 29/12. Caption bài quảng cáo đỏ vẫn ghi “còn 17 đôi, size 38, 39, 40, 41, 42, 44” theo tồn 27/12,
nhiều khả năng AI lấy size từ đó. Đến 13:21 AI lại báo đúng.

### Cập nhật size hoặc giá trên Meta

1. Sau khi đối chiếu size bán được và giá đã chốt, sửa đúng dòng theo mẫu
   và phối màu trong [CSV ở thư mục gốc](../../meta-catalog-yeu-bong-da.csv).
   Với lượt cập nhật thông thường, giữ đủ 26 dòng cùng các giá trị `id` hiện có.
2. Mở [Data sources của Catalogue_Products](https://business.facebook.com/commerce/1476571854629825/data_sources/?business_id=411925580655960).
   Ở hàng **New data feed for Catalogue_Products**, bấm **Re-upload** và chọn
   CSV vừa sửa. `Re-upload` cập nhật nguồn hiện có. Thêm `id` mới có thể tạo
   sản phẩm mới. **New source** dùng khi cần tạo nguồn khác.
3. Sau khi Meta xử lý, kiểm catalogue có đủ 26 mục và mở thẻ vừa sửa trong
   **Products** để đối chiếu size, giá và ảnh. Mở **Meta Agent → Add top
   products** kiểm đang chọn **Catalogue_Products**, rồi hỏi đúng màu, size
   và giá vừa sửa trong **Test chat**.

Trong Test chat, hỏi Tiempo trắng móc vàng size 43 rồi Tiempo đỏ trắng
móc đen size 43 để kiểm AI phân biệt hai phối. Theo bản CSV ngày 16/12, phối
trắng vàng hết 43 và phối đỏ trắng còn 43. Đối chiếu lại mô tả mới nhất khi
thử. Mở **View listing** trên thẻ để kiểm ảnh và trang sản phẩm tương ứng.
Nếu AI dùng thông tin cũ hoặc không xác định được thẻ đang đọc, chuyển shop
xác nhận và rà lại nguồn kiến thức của Agent.

## Cập nhật Products hàng loạt

Script dưới đây dành cho catalogue cũ khi bảng Products có đúng 23 thẻ được
đối chiếu. Với catalogue quản lý bằng CSV, cập nhật qua feed như hướng dẫn
ở trên. Khi sửa file Products cho luồng dán tay cũ, agent chạy lệnh dưới đây
và gửi Dũng đường dẫn bản dán mới.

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
