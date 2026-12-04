# Thử video Tiempo — 02/12/2026

Dũng chọn đăng riêng sáu Reel trên Page Yêu Bóng Đá Shop, sau đó tự tạo một
campaign Messenger mới. Mỗi màu là một ad set có ngân sách 60.000đ/ngày,
tổng 240.000đ/ngày. Trắng–vàng và xanh nhạt–chanh có hai video mỗi nhóm.
Đỏ–đen và xanh dương–bạc có một video mỗi nhóm. Khi dùng hai video trong một
nhóm, 60.000đ là ngân sách của cả nhóm. Theo lịch chạy Dũng đã chốt, mốc rà
kết quả là thời điểm kiểm tra, không đặt ngày kết thúc.

| Ad set | Reel dự kiến |
| --- | --- |
| Trắng–vàng | `tiempo-trang-gold-seedance2.5.mp4` (19 giây), `tiempo-trang-gold-unbox.mp4` (12 giây) |
| Xanh nhạt–chanh | `tiempo-xanh-nhat-seedance2.5.mp4` (20 giây), `timepo-xanh-nhat-magi.mp4` (30 giây) |
| Đỏ–đen | `tiempo-do-seedance2.5.mov` (17 giây) |
| Xanh dương–bạc | `tiempo-xanh-bac-seedance-2.5.mp4` (20 giây) |

Đã kiểm định dạng dọc 9:16 và xem khung hình mẫu của cả sáu tệp nguồn. Đề xuất
cắt cảnh hộp AI ở đầu clip trắng–vàng 12 giây để tránh nhầm với bao bì giao
thực tế.

## Bài Page đã sẵn sàng ngày 02/12

Đã đối chiếu hai bài Dũng đăng và đăng bốn bài còn thiếu qua Page token
sau khi Dũng đồng ý khai báo AI. Cả sáu bài đã được Meta xác nhận công khai
lúc 17:48:27 giờ Việt Nam. Bản trắng–vàng cận cảnh còn khoảng 9 giây sau khi
cắt cảnh hộp. [Hồ sơ sáu Reel và link để gắn quảng cáo](../../fanpage-posts/2026-12-02/README.md).
Dũng dự định tự tạo campaign ở thời điểm đăng Reel.

## Dựng và bật campaign Messenger — 02/12

Dũng giao agent dựng camp theo cấu hình đã chốt. Điều kiện bật là đủ nút Gửi
tin nhắn về Messenger, nếu thiếu thì giữ nháp để Dũng xử lý.

- Campaign `120255047103160057` trên tài khoản chính `814094494973387`.
  Bốn ad set 60.000đ/ngày, tổng 240.000đ/ngày, tắt chia sẻ ngân sách giữa
  nhóm và không đặt ngày kết thúc. Giữ tệp, vị trí hiển thị, cửa sổ một ngày
  sau nhấp, cách tối ưu hội thoại và mẫu mở Messenger từ campaign ảnh 29/11.
- Sáu quảng cáo dùng lại đúng bài Reel công khai. Đọc lại nút `MESSAGE_PAGE`,
  đích `MESSENGER`, Page `693218564214489` và mẫu mở chat. Meta trả đủ 12
  bản xem trước cho Facebook Feed và Reels. Đã lưu và đọc lại đủ sáu ánh xạ
  ad–bài trong danh mục Admin để quy chiếu khi đo ý định mua.
- Bật camp sau khi mọi kiểm tra đạt. Đọc lại Meta lúc 17:55:52 giờ Việt Nam:
  campaign, bốn ad set và sáu ads đều bật cấu hình. T01 đang chờ duyệt, năm
  ads còn lại đang xử lý. Chưa xác nhận phân phối tại thời điểm đọc.
  [Snapshot và ID của từng đối tượng](deployment.json).

Campaign ảnh 29/11 nằm ngoài phạm vi thay đổi.

## Tìm đơn vị làm video bán hàng — 03/12

Dũng báo các video AI chạy từ hôm trước đã có tin nhắn. Chưa đối soát chất
lượng tin nhắn hoặc số đơn. Dũng chọn dành thêm thời gian thử thuê ngoài làm
video Tiempo. Mục tiêu là tạo ý muốn mua và kéo khách hỏi mua hoặc đặt hàng.
Người làm tự đề xuất cách thể hiện và có thể dùng CTA nếu phù hợp với ý tưởng.

1. Sàng lọc nhẹ qua kinh nghiệm làm video quảng cáo bán hàng và demo. Ưu tiên
   người có nền quay dựng hoặc hậu kỳ bên cạnh khả năng làm video AI.
2. Trao đổi điều kiện làm một video thử. Ưu tiên bên có thể làm miễn phí.
   Dũng chấp nhận trả phí cho video đầu nếu bên làm viết kịch bản để Dũng
   duyệt trước khi đặt cọc. Sau khi hai bên thống nhất cách làm mới gửi đầu vào.

Dũng chọn đưa cả bốn đầu vào lên Google Drive: ảnh tất cả màu Tiempo, các video
AI Tiempo Dũng đã làm, [mô tả sản phẩm dùng khi tư vấn](../../meta-agent/product-descriptions.md#xstars-tiempo-legend-8-pro-tf)
và [chính sách bán hàng](../../../handbook/chinh_sach_ban_hang.md). Dũng tự tải
lên rồi gửi link Drive và yêu cầu video qua Zalo. Đơn vị nhận việc chịu trách
nhiệm đề xuất kịch bản và sản xuất video theo kịch bản duyệt.

## Đo lần đầu — 04/12/2026

Meta Marketing API v24.0, đọc khoảng 10:15 giờ Việt Nam. Kỳ từ lúc
bắt đầu chạy 02/12 đến thời điểm đọc 04/12. Tổng campaign là **282.689đ**
chi tiêu phân phối, **19 lượt bắt đầu hội thoại** (14.878đ/lượt) và
**5 sự kiện tạo đơn Messenger** theo Meta. Chi tiêu theo ngày lần lượt là
38.599đ, 199.739đ và 44.351đ. Ngày 04/12 đang chạy dở. Chi tiêu chưa cộng
thuế và phí thẻ.

| Reel | Chi tiêu | Hội thoại Meta | Sự kiện tạo đơn Meta | Đơn thấy trong Messenger | Trạng thái Meta |
| --- | ---: | ---: | ---: | ---: | --- |
| T01 Trắng vàng trên sân | 10.563đ | 2 | 0 | 0 | ACTIVE |
| T02 Trắng vàng cận cảnh | 65.587đ | 7 | 3 | 2 | ACTIVE |
| T03 Xanh nhạt móc chanh trên sân | 7.043đ | 1 | 0 | 0 | ACTIVE |
| T04 Xanh nhạt móc chanh cận cảnh | 57.288đ | 2 | 0 | 0 | PAUSED |
| T05 Đỏ móc đen | 80.377đ | 7 | 2 | 1 | ACTIVE |
| T06 Xanh dương móc bạc | 61.831đ | 0 | 0 | 0 | PAUSED |

Đã đọc tin trong kỳ của 20 hội thoại duy nhất có referral tới sáu ad.
Thấy **3 lượt khách chốt và có thông báo shop tạo đơn trong Messenger**.
Trong ba lượt này, một đơn T02 khớp hồ sơ xác nhận SaleNote ở thời điểm rà.
Admin trả ba intent liên quan T02 và chưa có số đơn đã đối soát cho campaign.
Hai sự kiện tạo đơn còn lại trên Meta chưa ghép được với đơn riêng trong
nguồn Messenger đã đồng bộ. Số hội thoại của Meta và số inbox có referral
là hai chỉ số theo phạm vi khác nhau. Dùng 19 lượt Meta chia cho 3 đơn
thấy được thì khoảng 6,3 hội thoại/đơn và 94.230đ tiền ads/đơn. Phép
tính theo 5 sự kiện Meta là 3,8 hội thoại/sự kiện và 56.538đ/sự kiện.
Chưa đối soát giao thành công. Lượt này chỉ đọc và ghi kết quả kiểm tra.

## Ngân sách sau khi Dũng giảm — 04/12/2026

Dũng báo đã giảm một nửa ngân sách hoạt động của camp video. Đọc lại
Meta khoảng 10:24 giờ Việt Nam xác nhận còn hai nhóm đỏ–đen và trắng–vàng
ACTIVE, 60.000đ/ngày mỗi nhóm, tổng 120.000đ/ngày. Nhóm xanh nhạt–chanh và
xanh dương–bạc đã tạm dừng. Trắng–vàng còn cả T01 và T02, đỏ–đen còn T05.
[Kết quả camp ảnh 480k/ngày cùng lượt rà](../2026-11-21-chuyen-tai-khoan/README.md#kết-quả-camp-ảnh-tiempo-480kngày--04122026).
