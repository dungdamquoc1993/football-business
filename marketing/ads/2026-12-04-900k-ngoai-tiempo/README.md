# Kế hoạch camp 900k ngoài Tiempo — 04/12/2026

Dũng duyệt [danh sách 15 nhóm và 27 bài Page](../../fanpage-posts/2026-12-04-ads-900k/README.md).
Phương án ngân sách là 60.000đ/ngày mỗi nhóm, ba màu Bata chung một nhóm.
Sau khi cân nhắc, Dũng chọn phương án an toàn cho lần lên đầu: tài khoản
chính, nam 18–44 ở Việt Nam, 60.000đ/ngày mỗi nhóm. Chưa dựng camp.

Dũng chọn `Recommended template ✨AI` để Meta gợi ý phần mở hội thoại cho
đợt này, thay mẫu bốn câu đã lưu. Đây là thiết lập ở cấp quảng cáo, tách
khỏi Meta Agent của Page. Marketing API có `page_welcome_message` để gửi
nội dung tùy chỉnh, chưa thấy tùy chọn công khai xác nhận chế độ gợi ý AI
này. Lần 08/11 từng quan sát gợi ý Meta khi dựng nháp trong Ads Manager.
Khi được giao dựng, kiểm tra lựa chọn ở cấp ad trong Ads Manager và đọc
lại preview trước khi bật. Không coi bỏ trống trường API là đã chọn AI.

Dũng cân nhắc tài khoản phụ vì chênh khoảng 10% VAT theo quan sát của
Dũng, nhưng đợt chuyển trước có lead yếu. Hóa đơn hai tài khoản vẫn chưa
đối chiếu. Dũng nhớ trước đây phần lớn khách mình phục vụ dưới 30–32 và
quan sát đợt hiện tại khách lớn tuổi dễ đổi ý hoặc hoàn hơn. Chưa có dữ
liệu tuổi nối với tỷ lệ gửi, giao hoặc hoàn để kiểm chứng nhận định này.

Đọc Meta khoảng 11:53 ngày 04/12. Hai camp Tiempo ảnh và video đặt nam
18–44 tại Việt Nam, tắt Advantage+ Audience và tối ưu hội thoại. Camp ảnh
29/11–04/12: 18–24 tiêu 483.206đ, 49 lượt bắt đầu hội thoại; 25–34 tiêu
776.652đ, 96 lượt; 35–44 tiêu 1.196.720đ, 119 lượt. Camp video 02–04/12:
ba nhóm tuổi tương ứng tiêu 20.868đ, 82.687đ, 195.524đ và có 1, 5, 13 lượt.
Ngày cuối chưa trọn ngày. Breakdown 25–34 gộp cả 25–30 lẫn 31–34. Chỉ số
hội thoại của Meta chưa đủ để kết luận tuổi nào có chi phí trên đơn thấp hơn.

Đề xuất của agent: giữ tài khoản chính, target 18–44 và 60k/nhóm cho lần lên
đầu để lấy mốc theo mẫu. Ưu tiên thử tuổi trước tài khoản sau khi có mốc.
Nếu thử tuổi, dùng một mẫu có đủ hàng, cùng bài và mẫu chat, so 18–44 với
18–30 ở 60k/nhánh bằng A/B của Meta nếu khả dụng. Theo dõi chi phí/đơn đã
gửi và tỷ lệ hủy/hoàn theo cùng tuổi của cohort thử khi đơn đủ thời gian
đi hết vòng giao. Mốc thử và mức chi là đề xuất, chưa phải quyết định.

## Dừng lượt dựng trước giờ nghỉ trưa

Dũng yêu cầu lần tiếp theo dùng token Meta Ads, rồi yêu cầu tạm dừng và
gỡ phần vừa tạo. Một camp, một ad set Bata và một ad Bata từng được tạo
bằng token trong trạng thái PAUSED. Khi bỏ trường mẫu hội thoại, API trả
mẫu mặc định tiếng Anh và `has_ai_generated_welcome_message=false`. Kết
quả này chưa xác nhận được chế độ Recommended template ✨AI qua token.

Đã gỡ camp `120255077439920057`, ad set `120255077440430057`, ad
`120255077442370057` và creative `1461851002146471`. Đọc lại Meta lúc
12:03 ngày 04/12, giờ Việt Nam: cả bốn ở trạng thái DELETED, camp chưa
có lượt hiển thị hoặc chi tiêu. Chờ Dũng quay lại trước khi dựng tiếp.

## Đã dựng lại bằng token, camp tạm dừng

Sau khi Dũng quay lại, đã tạo camp `120255078256230057` trên tài khoản
chính `814094494973387` bằng Marketing API. Đọc lại lúc 13:53 ngày
04/12, giờ Việt Nam: đủ 15 ad set × 60.000đ/ngày, 27 ads, nam 18–44 ở
Việt Nam, tối ưu hội thoại và không đặt ngày kết thúc. Cả camp, ad set
và ad đều PAUSED. Chi tiêu và hiển thị bằng 0. Đã đối chiếu 27 ID bài,
27 nút `MESSAGE_PAGE` và 54 preview Feed/Reels.

Meta nhận cờ AI cho cả 27 creative. API trả `ice_breakers: []`, không có
câu chào hay câu hỏi được sinh trong kết quả đọc lại. Preview vị trí hiển
thị chưa xác minh được trải nghiệm chat Recommended template ✨AI.
Mẫu 4 câu cũ không được gắn. Giữ camp PAUSED đến khi xác minh đúng mẫu
hoặc Dũng chốt một phương án mở chat khác. Không dùng computer use trong
lượt dựng lại. [Danh sách ID và kết quả đọc lại](deployment.json).

## Kiểm tra phân phối lúc 15:12 ngày 04/12

Marketing API xác nhận camp và cả 15 ad set đều ACTIVE. Ngân sách đặt
ở cấp ad set, 60.000đ/ngày mỗi nhóm. Insights ghi 41.761đ chi tiêu phân
phối và 1.608 lượt hiển thị trong ngày 04/12 tính đến thời điểm đọc.
