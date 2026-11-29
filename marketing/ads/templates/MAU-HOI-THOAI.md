# Mẫu hội thoại quảng cáo Messenger

## Bốn câu hỏi cho Tiempo — chốt 29/11/2026

Dũng đổi câu mở về size sang hỏi quyền đổi khi mang không vừa. Giữ lời chào
và ba câu còn lại từ mẫu 08/11.

> Chào bạn! Đang ngắm một đôi hay chưa biết chọn mẫu nào thì cứ nhắn shop nhé. Kể một chút về bạn, shop cùng chọn cho dễ ⚽

1. Có được đổi nếu đi không vừa không?
2. Mình có được kiểm tra hàng khi nhận không?
3. Giày có được bảo hành không nhỉ?
4. Ship về chỗ mình có được freeship không?

Bốn câu gợi ý để khách gửi tin, không gắn câu trả lời tự động cho từng câu.
Khi khách hỏi thêm, dùng [chính sách bán hàng](../../../handbook/chinh_sach_ban_hang.md)
và [hướng dẫn trả lời Messenger](../../meta-agent/instructions.md). Mẫu này
dùng cho [campaign Tiempo tách bốn màu](../2026-11-21-chuyen-tai-khoan/README.md).

## Lịch sử mẫu bốn câu hỏi — chốt 08/11/2026

Áp dụng cho 11 ads Messenger bản nháp đợt 08/11 trên Page chính, chưa xuất bản/bật. Mẫu đã lưu: YBDS | 4 cau hoi | 08-11-2026. Quyết định này thay hướng giữ câu hỏi AI vừa bàn trước đó.

### Lời chào

Chào bạn! Đang ngắm một đôi hay chưa biết chọn mẫu nào thì cứ nhắn shop nhé. Kể một chút về bạn, shop cùng chọn cho dễ ⚽

### Câu hỏi theo thứ tự

1. Tư vấn chọn size giúp mình với nhé?
2. Mình có được kiểm tra hàng khi nhận không?
3. Giày có được bảo hành không nhỉ?
4. Ship về chỗ mình có được freeship không?

Không gắn trả lời tự động. Tắt follow-up và lời mời gọi tự động. Tư vấn trực tiếp theo chính sách thực tế; không tự hứa freeship, bảo hành hoặc thử hàng.

Hồ sơ cấu hình và kiểm chứng: 2026-11-08-dot-moi/ads-draft-state.json.

---

## Lịch sử mẫu 29/10 — đã thay cho đợt mới

# Mẫu hội thoại — Tư vấn cởi mở

Đã áp dụng cùng một mẫu cho 12 quảng cáo Messenger ngày 29/10/2026. Mọi quảng cáo PAUSED; 12 quảng cáo tương tác bài không thay đổi. Lượt đầu giữ mẫu chung để hạn chế thêm biến khi so hai nhóm media; chưa thử nghiệm nhiều lời chào.

## Lời chào

Chào bạn! Đang ngắm một đôi hay chưa biết chọn mẫu nào thì cứ nhắn shop nhé. Kể một chút về bạn, shop cùng chọn cho dễ ⚽

## Câu hỏi theo thứ tự

1. Shop tư vấn giúp mình một đôi phù hợp nhé?
2. Ship về chỗ mình có được miễn phí không?
3. Shop có tư vấn thật lòng, kể cả khi tôi không mua không?

Các câu trả lời tự động để trống. Tắt tự tạo câu hỏi AI và hai mục auto follow-up/reengagement mặc định tiếng Anh trong cấu hình quảng cáo. Đây là cấu hình mở hội thoại của quảng cáo, không thay hệ thống trả lời chung của Page.

## Trực hội thoại

Trả lời đúng câu khách hỏi rồi hỏi tiếp một câu theo điều họ kể. Khi kiểm tra phí ship chỉ cần hỏi khu vực phường/xã, tỉnh/thành; địa chỉ chi tiết lúc đặt hàng. Không tự hứa freeship.

## Lưu và kiểm chứng

Mẫu tái sử dụng ở messenger-template.json; log trước/sau và ID creative ở messenger-template-application.json. Đã GET xác nhận cả 12 đúng lời chào/câu hỏi, giữ effective story ID và PAUSED. Cấu hình được gắn trực tiếp qua API; chưa tạo mục có tên trong tab Saved templates của giao diện Meta do điều khiển Chrome đang bị thao tác người dùng ngắt.
