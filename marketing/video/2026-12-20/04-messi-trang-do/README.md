# 04 · XStars Nemeziz Messi 19 TF · Trắng đỏ

**Dũng đã đồng ý chuyển sang đôi tiếp theo.** Hai bản cùng hình, lời và nhạc, dài 26,63 giây, 799 khung hình, dọc 1080 × 1920, 30 fps. Chốt cho bài có giỏ hàng. [Danh sách 8 đôi](../README.md).

| Xem tại máy | Giọng Dũng |
|---|---|
| [B · Trầm nhẹ](Messi-trang-do-B.mp4) | Hạ riêng giọng khoảng 0,81 bán âm, giữ nhịp nói. |
| [A · Tự nhiên](Messi-trang-do-A.mp4) | Giữ cao độ gốc. |

## Lời đã dùng

Giữ cả hai đoạn giới thiệu sản phẩm theo [Messi bạc V2](../03-messi-bac/README.md#thoại-v2), thêm lời cảm nhận khi lên chân. Mốc tính bằng giây. Cột đầu tính cả khoảng nghỉ giữa các ý.

| Bản dựng | Cảnh | File · giây | Lời Dũng |
|---|---|---|---|
| 0,00–5,67 | Mở | `IMG_3358.MOV` · 18,40–24,00 | Anh em nào mà thích những thiết kế đặc biệt thì không thể nào mà bỏ qua mẫu Nemeziz Messi này được đâu anh em nhá. |
| 5,67–12,00 | Thân giày | `IMG_3341.MOV` · 4,19–6,69 và `IMG_3343.MOV` · 4,04–7,65 | Phần da microfiber cao cấp, siêu mềm, kết hợp với thiết kế lưỡi gà đặc biệt, vô cùng ôm chân. |
| 12,00–18,07 | Đế giày | `IMG_3343.MOV` · 22,18–27,96 | Bộ đế cao su đàn hồi tốt, kết hợp với dàn đinh dăm được phân bổ đều, giúp bám sân vô cùng chắc chắn. |
| 18,07–21,93 | Lên chân | `IMG_3339.MOV` · 54,64–58,18 | Khi mà lên chân thì thật sự là vô cùng ấn tượng với phối màu này luôn anh em ơi. |
| 21,93–26,63 | Chốt | `IMG_3359.MOV` · 1,07–5,75 | Anh em nhanh tay nhấn ngay vào giỏ hàng để đặt cho mình đôi Nemeziz Messi này anh em nhá. |

## Nhịp dựng

- **Mở** bằng lượt cuối 3358 vì Dũng gọi đủ tên mẫu. Khi đôi giày tiến đến gần máy, chuyển sang chân xoay ngang rồi cận sọc đen. Tên “Trắng đỏ” xuất hiện trên hình vì lời mở không gọi màu.
- **Thân giày** lấy góc trắng có vân đỏ của 3377, rồi cận ngón tay ấn mũi và mở lưỡi gà. Nối hai lần thu ở khoảng nghỉ sau “siêu mềm”. Chữ “Lưỡi gà ngang” diễn giải phần Dũng gọi là “thiết kế lưỡi gà đặc biệt”.
- **Đế và lên chân** giữ trọn câu đế trong 3343. Cắt từ tay gập giày sang đế đỏ, nối sang 3388 khi nhấc gót, đổi hướng rồi nhún chính diện. Lời về độ bám là cảm nhận trong bản quay, còn tùy mặt sân.
- **Chốt** trở về 3359 khi Dũng chỉ xuống giỏ. Hạ nhạc và giữ nụ cười sau câu đặt hàng.
- **Âm thanh** nhạc không lời khoảng 106 BPM. Cân các take cận mic với hai đầu, chỉ lấy tiếng chạm sàn ngắn đã lọc của 3388 để tránh lẫn hội thoại.

## Dựng lại trên máy Dũng

Chạy `~/.local/share/video-workshop/.venv/bin/python render.py` tại thư mục này để thay hai bản MP4. Cần bảy MOV trong `source/`, NumPy, SciPy, FFmpeg, ffprobe, Node, Playwright kèm Chromium và `sfx/fit-whoosh.short-bamboo_swish.wav` của video-workshop. [Điểm cắt và âm thanh](render.py) · [Phụ đề](captions.cjs) · [Mã dùng chung](../studio/). Nguồn và bản xuất nằm ngoài Git.
