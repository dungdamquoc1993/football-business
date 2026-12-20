# 02 · Winbro F50 Hyperfast TF · Đỏ hồng sọc đen

**Dũng đã duyệt để chuyển sang Messi.** Chưa chốt riêng A hay B. Hai bản dùng cùng hình và lời, dài 19 giây, dọc 1080 × 1920, 30 fps. Câu chốt dành cho bài TikTok có gắn giỏ hàng. [Quay lại danh sách 8 đôi](../README.md).

| Video tại máy | Giọng Dũng |
|---|---|
| [B · Trầm nhẹ](F50-do-hong-B.mp4) | Giảm cao độ khoảng 0,81 bán âm như V2B xanh lá, giữ tốc độ nói. |
| [A · Tự nhiên](F50-do-hong-A.mp4) | Giữ cao độ gốc như V2A xanh lá. |

## Lời Dũng và hình đi kèm

Giữ cả năm câu đã đề xuất. Toàn bộ lời lấy từ `IMG_3336.MOV`, không ghép giữa câu. Các mốc tính bằng giây, làm tròn đến 0,01 giây.

| Bản dựng | Tiếng gốc | Thoại | Hình |
|---|---|---|---|
| 0,00–5,30 | 20,40–25,70 | Anh em nào đá tiền vệ cánh hay quen với lối chơi tốc độ thì đừng bỏ qua đôi F50 Hyperfast này nhá. | Dũng cầm cả đôi, chèn bước vào khung, về mặt ở “đừng bỏ qua”, chuyển sang góc nghiêng khi gọi tên. |
| 5,30–8,00 | 49,26–51,94 | Phần gót giày được may chắc chắn và bên trong có một lớp mút. | Cận đường may gót trắng, tay mở cổ giày. |
| 8,00–10,70 | 69,36–72,02 | Phần đế cao su đàn hồi tốt, vô cùng dẻo dai. | Gập đế rồi nhả. Lược lúc giày văng sang phải. |
| 10,70–15,00 | 118,02–122,28 | Và đặc biệt đối với phối màu đỏ này thì khi lên chân nó rất là ấn tượng anh em nhá. | Tay nghiêng giày, chuyển sang sọc đen trên chân, xoay và nhún chính diện. |
| 15,00–19,00 | 145,20–149,20 | Anh em hãy ấn ngay vào phần giỏ hàng để đặt đôi F50 Hyperfast này nhá. | Trở về mặt, giữ nụ cười cuối câu. |

Lần mở thứ hai gọn và trọn ý. Lấy câu gót tự dừng ở “mút” để tránh hứa người nào đi cũng không xước gót. Giữ “đỏ” trong lời nói và “Đỏ hồng” ở tiêu đề theo [tên phối màu của shop](../../../meta-agent/product-descriptions.md). Các nhận xét về gót và độ đàn hồi là lời trong bản quay.

## Hình và âm thanh

- Cảnh tay từ `IMG_3380.MOV`, cảnh chân từ `IMG_3389.MOV`. Giữ sắc đỏ hồng, nhấn chữ vàng theo viền giày. Chuyển chữ lên trên khi thử gót và gập đế.
- Giảm vang phòng, làm ấm giọng, cân riêng chữ “tốt” và đuôi “anh em nhá”. Nhạc không lời khoảng 111 BPM, giảm khi trở về mặt. Giữ tiếng chân từ 3389 đã lọc và hai tiếng lướt nhẹ từ Earshot.
- [Điểm cắt và phối âm](render.py) · [Phụ đề](captions.cjs) · [Mã xử lý dùng chung](../studio/).

## Dựng lại trên máy Dũng

Tại thư mục này chạy `~/.local/share/video-workshop/.venv/bin/python render.py` để xuất lại và thay cả hai MP4. Cần ba MOV trong `source/`, NumPy, SciPy, FFmpeg, ffprobe, Node, Playwright với Chromium và `sfx/fit-whoosh.short-bamboo_swish.wav` của video-workshop. Video và các liên kết nguồn nằm ngoài Git.
