# Messenger Sale Noel — 16/12/2026

Dũng duyệt một chiến dịch Messenger gồm 10 nhóm, mỗi nhóm dùng một bài đã
đăng trên Page và đặt 60.000đ/ngày. Tổng ngân sách ngày của đợt Noel là
600.000đ. [Bài Page và thứ tự ảnh đã đối chiếu](../../fanpage-posts/2026-12-16-noel/posts.json).

- Bật chiến dịch `120255256963380057` lúc 09:54 giờ Việt Nam trên tài khoản
  chính `814094494973387`. Tắt chia sẻ ngân sách giữa các nhóm. Không đặt
  ngày kết thúc.
- Dùng lại cấu hình từ đợt Messenger Bata 15/12. Tệp nam 18–44 tại Việt Nam,
  vị trí Facebook Feed, tối ưu lượt bắt đầu hội thoại và ghi nhận một ngày sau
  nhấp. Dùng lời chào tiếng Việt từ album Tiempo 8 ngày 08/12.
- Đọc lại đúng 10 nhóm, 10 quảng cáo, nút Gửi tin nhắn, đích Messenger và 10 bài
  Page gốc. So khớp ảnh và thứ tự ảnh trên Page với bản workshop. Cả hai bài
  Vapor dùng bộ bốn ảnh Noel từ ảnh V1. Đã lưu và đọc lại đủ 10 liên kết
  quảng cáo với bài Page trong Admin.
- [Cấu hình, ID và lần kiểm tra phân phối Meta gần nhất](deployment.json).

## Rà nhóm Bata ráp đế TF — 17/12/2026

Meta Marketing API lúc 09:55 giờ Việt Nam trả `ACTIVE` cho nhóm
`120255256973750057` và quảng cáo `120255256974100057`. Nhóm dùng bài gom ba
màu với ngân sách ngày 60.000đ. Meta ghi 52.020đ chi tiêu và 5 lượt bắt đầu
hội thoại từ 16/12 đến lúc đọc. Camp thử Bata ngày 15/12 vẫn `PAUSED`.

Dũng cân nhắc tạm dừng riêng nhóm này khi chờ
[XStars đổi 13 đôi sai màu đế](../../../suppliers/xstars/README.md#đổi-bata-ráp-đế-giao-nhầm-màu-đế--17122026).
Phương án còn đang bàn.

## Rà hiệu quả ra đơn — 18/12/2026

Meta Marketing API v24.0 lúc 16:54:25 giờ Việt Nam. Campaign, 10 nhóm và 10
quảng cáo đều ACTIVE, mỗi nhóm 60.000đ/ngày. Từ 16/12 đến thời điểm đọc,
Insights cấp campaign ghi 1.442.093đ, 111 lượt bắt đầu hội thoại và 15 lượt
mua (omni_purchase). Đã lưu và đối chiếu đủ 30 dòng ad/ngày trong Admin.
Ngày 18/12 mới có một phần ngày. Chưa cộng thuế và phí thẻ.

| Nhóm | Chi tiêu (đ) | Hội thoại | Lượt mua Meta |
| --- | ---: | ---: | ---: |
| 01 Messi trắng hồng | 138.165 | 10 | 0 |
| 02 Messi bạc sọc đen | 141.796 | 12 | 2 |
| 03 Messi đen vàng | 138.831 | 6 | 1 |
| 04 Vapor 16 trắng cam | 154.474 | 23 | 4 |
| 05 Vapor 16 trắng móc tím | 149.201 | 10 | 0 |
| 06 F50 xanh lá | 154.825 | 13 | 1 |
| 07 F50 đỏ hồng | 136.105 | 6 | 0 |
| 08 Bata đế bệt | 147.287 | 16 | 3 |
| 09 Bata ráp đế TF | 143.667 | 8 | 3 |
| 10 Messi ba màu | 137.742 | 7 | 1 |

Admin chưa đối soát được số đơn theo nguồn ở cấp lượt mua. Đối chiếu
Messenger và SaleNote cho thấy có khách đổi màu. Ví dụ, hội thoại từ nhóm
03 chốt xanh than bạc sọc cam. Đã bổ sung nguồn cấp hội thoại và phối gửi
trên lượt mua cũ trong Admin. Lượt mua Meta dùng để so ads, chưa xác nhận
giao thành công hay tiền thu về.

Đề xuất tạm dừng 01, 05, 07, giữ ngân sách từng nhóm còn lại và rà 03, 06,
10 lúc 09:54 ngày 19/12 (72 giờ sau khi bật). Dũng đang cân nhắc giảm sâu
hơn ở đợt xả sau. Chưa thay đổi quảng cáo hay giá.

## Đối chiếu sau 72 giờ — 19/12/2026

[Chi tiêu, hội thoại, đơn, mẫu đã bán và đề xuất cho ba camp](doi-chieu-2026-12-19.md).
Lúc 10h38–10h39 giờ Việt Nam, Meta trả cả 10 nhóm Noel ACTIVE, quảng cáo
01, 05, 07 PAUSED, bảy nhóm còn ad bật có ngân sách 420.000đ/ngày. Cùng
Tiempo và Vapor 17 là 800.000đ/ngày. Đã đối chiếu chi phí ad/ngày trong
Admin. Đề xuất giảm tổng xuống 420.000đ/ngày chưa được áp dụng.

## Đọc lại sau khi Dũng chỉnh — 19/12/2026

Meta trả ba nhóm Noel còn ACTIVE: 04 Vapor 16 trắng cam, 08 Bata đế bệt,
09 Bata ráp TF, tổng 180.000đ/ngày. Các nhóm Messi và hai nhóm F50 đã
PAUSED ở cấp ad set, riêng F50 xanh lá có updated_time 10h48m53s giờ Việt
Nam, ad bên trong vẫn ACTIVE ở cấu hình. Camp Tiempo còn đỏ đen, trắng
vàng, xanh chanh (240.000đ/ngày); camp Vapor 17 còn 60.000đ/ngày. Tổng
ngân sách nhóm đang bật 480.000đ/ngày. Dũng đang cân nhắc bật lại F50 xanh
lá. Nếu bật riêng nhóm này, tổng cấu hình sẽ là 540.000đ/ngày.

[FAQ chính thức của Meta về significant edits](https://www.facebook.com/business/tools/opportunity-score/faq/recommendations)
nêu tạm dừng ad set từ 7 ngày trở lên đưa nhóm vào lại giai đoạn học khi
bật lại. Tạm dừng ngắn không thuộc trường hợp này. Meta API không trả
learning_stage_info cho các nhóm trên. Chưa có thao tác bật lại trong
lượt kiểm tra.

## Thêm bài Bata sọc đỏ, đế đỏ — 19/12/2026

Dũng duyệt chạy thêm bài [sọc đỏ đế đỏ](https://www.facebook.com/1036915915321020/posts/1488708700141737)
trong nhóm 09 Bata ráp đế TF cũ `120255256973750057`, dùng chung 60.000đ/ngày.
Bản đế đỏ có bốn đôi size 39, 41, 42, 43 tại lúc đăng. Dùng lại tệp, vị trí,
đích Messenger và mẫu chào của nhóm hiện có. Quảng cáo bài gom màu cũ tiếp
tục bật. Khi quảng cáo mới chi thêm 60.000đ mà chưa chốt được đơn có hàng,
đánh giá để dừng.

Đã tạo creative `3280097362183335` và bật ad `120255309523380057`.
Kiểm chứng Meta lúc 12:29:49 giờ Việt Nam: cấu hình ad `ACTIVE`, trạng thái
phân phối `PENDING_REVIEW`, chưa có Insights trả về hôm nay. Nhóm
giữ ngân sách 60.000đ/ngày, cả Noel 180.000đ/ngày. Tổng ngân sách ngày đang bật
trên tài khoản chính trước/sau đều 480.000đ. Đã lưu và đọc lại liên kết bài,
creative và ad trong Admin (version 1). [Snapshot triển khai](2026-12-19-bata-de-do.json).

## So với TikTok Shop ngày 20/12/2026

Kiểm tra 15h02–15h05 giờ Việt Nam. Meta Insights v24.0 tài khoản chính,
ngân sách Messenger đang bật 480.000đ/ngày. Theo ngày 16–20/12, chi tiêu
chưa cộng thuế/phí lần lượt 870.431, 1.066.789, 981.107, 442.609, 267.440đ,
hội thoại 80, 87, 68, 44, 24 và omni_purchase 10, 13, 7, 5, 0.
Ngày 20 chưa hết, sổ Admin chưa có dữ liệu ngày này, số Meta có thể cập nhật trễ.

Dũng báo vừa đăng loạt video TikTok. Seller Center > Shop ads, kỳ hiển thị
13–20/12, GMV Max ngày 16/12 đã hết hạn mức, ngừng phân phối. Tổng chi
1.000.000đ, 14 SKU orders, gross revenue 5.381.414đ, ROI hiển thị 5,38.
Chưa tách đơn tự nhiên, hoàn, phí sàn hay hiệu quả video mới. Đề xuất giữ
Tiempo đỏ đen, trắng vàng và Vapor 17 trên Facebook (220.000đ/ngày),
thử thêm tối đa 300.000đ TikTok sau kiểm tra tiền còn lại mỗi đơn.
Chưa có quyết định tăng hạn mức hay sửa ads.

### Rà lại từng nhóm lúc 15h08 ngày 20/12 (giờ Việt Nam)

Dũng cân nhắc tắt Vapor 17. SaleNote thu thập tới 17h22 ngày 19/12,
ba đơn Vapor 17 thấy trong kỳ đều chốt ngày 16. Meta ghi thêm một lượt
mua ngày 18, chưa xác minh sản phẩm. Đề xuất mới giữ hai nhóm Tiempo
đỏ đen và trắng vàng 160.000đ/ngày, tạm dừng Vapor 17, xanh chanh,
04 và 08. Nhóm 09 tách bài đế đỏ đã chi 74.605đ cho 11 hội thoại,
0 lượt mua Meta, khỏi bài gom màu có lượt mua ngày 19. Đề xuất dừng
bài đế đỏ, chỉ giữ bài gom nếu xác nhận có đơn đủ bù chi phí.
Chưa sửa quảng cáo.

### Tiempo xanh chanh, 15h10 ngày 20/12 giờ Việt Nam

Meta Insights nhóm Messenger từ 08–20/12, xanh chanh 980.269đ, 126 hội
thoại, 11 lượt mua Meta. Trắng vàng 988.978đ, 71 và 11. Đỏ đen 976.104đ,
91 và 22. Riêng 17–20/12 xanh chanh 260.527đ, 33 hội thoại, 0 lượt mua.
Đề xuất tạm dừng, xem lại nếu có đơn chốt muộn. Chưa chỉnh ads.

### Chốt Facebook 160.000đ/ngày ngày 20/12

Dũng chọn giảm còn 160.000đ/ngày. Lúc 15h15 giờ Việt Nam Meta tài khoản chính
đã có đúng hai nhóm Messenger ACTIVE, Tiempo đỏ đen và trắng vàng, mỗi nhóm
80.000đ/ngày, không có ngày kết thúc. Các nhóm PPE cũ đã hết lịch 07/12.
Không cần ghi thay đổi. Dũng đang cân nhắc ROI 2,5 cho Product GMV Max và
ngân sách 1 triệu. Chưa chốt hoặc áp dụng. [Điều kiện bảo vệ ROI](https://ads.tiktok.com/resources/help/article/about-roi-protection-for-gmv-max-campaigns?lang=en)
yêu cầu trên 20 đơn SKU hợp lệ/ngày, loại trừ ngày tự tăng ROI, bù bằng
tín dụng quảng cáo. Không tính khoản này vào dự toán.

### Dũng bổ sung về phân phối TikTok chiều 20/12

Dũng cho biết ban đầu đặt ROI 7,2 rồi hạ sau khi được tư vấn mức cao có
thể khó phân phối. Chưa có số chi tách theo từng mức. Dũng đang nghiêng
về khoảng 600.000đ/ngày, lo ROI 3,0 hạn chế phân phối. Phương án thảo luận
là thử ROI 2,5 với 600.000đ/ngày, giữ trần thử thêm 1 triệu đồng. Chưa
chốt trần, chưa đổi cấu hình hay cấp tiền.
