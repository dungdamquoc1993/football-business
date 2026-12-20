# 05 · XStars Nemeziz Messi 19 TF · Đen vàng sọc cam

**Dũng đã duyệt V2.** Hai bản dài 24,77 giây, cùng 743 khung hình dọc 1080 × 1920, 30 fps, cùng nhạc và lời. Câu chốt dùng cho bài có giỏ hàng. [Danh sách 8 đôi](../README.md).

| Xem trên máy Dũng | Giọng |
|---|---|
| [V2A · Tự nhiên](Messi-den-vang-V2A.mp4) | Giữ cao độ gốc. |
| [V2B · Trầm nhẹ](Messi-den-vang-V2B.mp4) | Hạ giọng khoảng 0,81 bán âm, giữ nguyên nhịp bản V2A. |

## Lời đã dùng

Mốc tính bằng giây. Cột đầu gồm cả nhịp nghỉ trước câu kế tiếp.

| Bản dựng | Cảnh | File · giây | Lời Dũng |
|---|---|---|---|
| 0,00–6,03 | Mở | `IMG_3364.MOV` · 16,10–22,12 | Nemeziz Messi màu đen đồng này là một mẫu giày vô cùng ấn tượng trong phân khúc giá bình dân anh em nhá. |
| 6,03–12,07 | Thân giày | `IMG_3341.MOV` · 4,19–6,69 và `IMG_3343.MOV` · 4,04–7,65 | Phần da microfiber cao cấp, siêu mềm, kết hợp với thiết kế lưỡi gà đặc biệt, vô cùng ôm chân, |
| 12,07–14,03 | Lên chân | `IMG_3339.MOV` · 11,49–13,22 | giúp cảm giác bóng là rất tốt anh em nhá. |
| 14,03–20,27 | Đế giày | `IMG_3343.MOV` · 22,18–27,96 | Bộ đế cao su đàn hồi tốt, kết hợp với dàn đinh dăm được phân bổ đều, giúp bám sân vô cùng chắc chắn. |
| 20,27–24,77 | Chốt | `IMG_3365.MOV` · 1,30–5,80 | Anh em nhanh tay ấn ngay vào phần giỏ hàng để đặt đôi Nemeziz Messi này anh em nhá. |

## Nhịp dựng

- **Mở V2** dùng một lượt nói liền mạch trong 3364. Dũng thấy câu mở V1 bị cụt. V2 giữ hình Dũng cầm giày 2,13 giây đến hết “màu đen đồng này”, giữ tiếng đến hết “anh em nhá” rồi nghỉ một nhịp trước phần da. Tiêu đề chỉ ghi mẫu giày. “Đen đồng” là cách Dũng gọi phối màu “Đen vàng sọc cam” trong bản quay. Khi giao bộ TikTok ngày 20/12, thư mục này chỉ còn V2A và V2B.
- **Thân giày** giữ đủ ý như [bản bạc V2](../03-messi-bac/README.md#thoại-v2). Cận tay ấn da rồi mở lưỡi gà trong 3375. Chữ “Lưỡi gà ngang” diễn giải “lưỡi gà đặc biệt” trong tiếng gốc. Nối phần cảm giác bóng của 3339 khi Dũng xoay chân trong 3387. Giảm tốc độ riêng đoạn thoại này khoảng 8% để khớp nhịp với câu trước.
- **Đế giày** từ tay gập và thả đế sang ngón tay chỉ dọc dàn đinh, rồi nối màu vàng với cảnh nhấc gót và tiếp đất. Cảm giác bóng và độ bám là nhận xét của Dũng trong bản quay.
- **Chốt** trở lại đúng take 3365 khi Dũng xoay hông giày và mời đặt. Hạ nhạc, giữ nụ cười sau câu cuối.
- **Âm thanh** dùng nhạc không lời khoảng 104 BPM, hai tiếng chuyển cảnh nhẹ và một số tiếng chạm sàn đã lọc từ 3387. Cân giọng giữa các take rồi chuẩn hóa hai bản về −15 LUFS.

## Dựng lại trên máy Dũng

Chạy `~/.local/share/video-workshop/.venv/bin/python render.py` tại thư mục này để thay hai bản MP4 V2. Cần bảy MOV trong `source/`, NumPy, SciPy, FFmpeg, ffprobe, Node, Playwright kèm Chromium và `sfx/fit-whoosh.short-bamboo_swish.wav` của video-workshop. [Điểm cắt và âm thanh](render.py) · [Phụ đề](captions.cjs) · [Mã dùng chung](../studio/). Nguồn và bản xuất nằm ngoài Git.
