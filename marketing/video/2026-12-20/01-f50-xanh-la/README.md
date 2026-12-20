# 01 · Winbro F50 Hyperfast TF · Xanh lá sọc đen

**[Xem bản dựng V1 tại máy](F50-xanh-la-v1.mp4)** · 17,6 giây · dọc 1080 × 1920 · 30 fps. Chờ Dũng xem và góp ý. Câu chốt dành cho bài đăng có giỏ hàng. [Quay lại danh sách 8 đôi](../README.md).

## Thoại đã dùng

Giữ nguyên giọng, tốc độ và thứ tự lời Dũng trong `IMG_3335.MOV`. Mốc dưới đây tính bằng giây. Cột đầu là vị trí trên bản dựng, cột hai là vùng lấy tiếng trong file gốc.

| Bản dựng | Tiếng gốc | Lời Dũng |
|---|---|---|
| 0,00–5,83 | 2,67–8,46 | Anh em nào mà chạy cánh hay là quen với cả lối chơi tốc độ thì nhất định là phải có một đôi F50 Hyperfast này nhá. |
| 5,83–7,87 | 13,965–14,595 và 16,775–18,12 | Phần upper siêu mềm và ôm chân. |
| 7,87–10,83 | 64,65–67,59 | Phần đế cao su đàn hồi tốt, vô cùng dẻo dai. |
| 10,83–13,70 | 102,62–105,10 | Nhìn chung là lên chân rất ấn tượng anh em nhá. |
| 13,70–17,60 | 125,33–129,18 | Anh em ấn ngay vào phần giỏ hàng để đặt đôi F50 Hyperfast này nhá. |

Ở câu thứ hai, nối hai vế của cùng một take. Bỏ “được làm từ da microfiber cao cấp” vì [mô tả F50 của shop](../../../meta-agent/product-descriptions.md) chưa xác nhận chất liệu này. Các nhận xét về cảm giác và độ đàn hồi là lời Dũng trong bản quay.

## Nhịp dựng V1

- **Mở bằng mặt và cả đôi.** Khi Dũng nói đến lối chơi tốc độ, chèn bước vào khung của 3390. Về lại mặt ở “thì nhất định”, sau đó chuyển sang góc nghiêng 3379 khi gọi tên mẫu.
- **Tay thử giày.** 3379 từ 30,70 giây cho thấy hai ngón cái ép mũi. Từ 42,23 giây tăng tốc hình gập đế lên 1,4×. Nối sang 46,33 giây và giữ tốc độ thật lúc nhả tay.
- **Lên chân.** 3390 từ 8,50 giây cho thấy sọc bên hông, rồi từ 13,57 giây để thấy hai chân nhún chính diện. Giữ vài tiếng chạm sàn đã lọc.
- **Chốt.** Trở về 3335 đồng bộ môi, hạ nhạc và giữ nụ cười sau câu đặt hàng. Không chèn giá.
- **Âm thanh và chữ.** Nhạc không lời viết riêng khoảng 104 BPM. Hai tiếng lướt nhẹ từ Earshot. Phụ đề rút gọn, trắng viền tối, nhấn xanh chanh. Giảm sắc đỏ ở nền cảnh tay và chân.

## Dựng lại trên máy Dũng

Từ thư mục này chạy `~/.local/share/video-workshop/.venv/bin/python render.py`. Lệnh thay bản V1 tại máy khi xuất thành công. Cần ba MOV liên kết trong `source/`, Python có NumPy, Node và Playwright kèm Chromium của video-workshop, file `sfx/fit-whoosh.short-bamboo_swish.wav`, FFmpeg và ffprobe. Nhịp nhạc ở [beat.py](beat.py), chữ ở [captions.cjs](captions.cjs), điểm cắt và phối âm ở [render.py](render.py). Video và liên kết nguồn nằm ngoài Git.
