# 03 · XStars Nemeziz Messi 19 TF · Bạc sọc đen

**V2 chờ Dũng duyệt.** Hai bản cùng hình, nhạc và lời. Mỗi bản dài 21,67 giây, 650 khung hình, dọc 1080 × 1920, 30 fps. Câu chốt dành cho bài có giỏ hàng. [Danh sách 8 đôi](../README.md).

| Xem tại máy | Giọng Dũng |
|---|---|
| [V2B · Trầm nhẹ](Messi-bac-V2B.mp4) | Hạ riêng giọng khoảng 0,81 bán âm, giữ nhịp nói. |
| [V2A · Tự nhiên](Messi-bac-V2A.mp4) | Giữ cao độ gốc. |

Bản đầu 16,67 giây dùng câu ngắn về da và dừng câu đế ở “phân bổ đều”. Dũng muốn nghe đủ thiết kế, tác dụng và cách giày ôm chân. V2 dành thêm 5 giây cho hai ý này và các khoảng nghỉ. Các bản đầu [A](Messi-bac-A.mp4) và [B](Messi-bac-B.mp4) vẫn còn để đối chiếu.

## Thoại V2

Mốc tính bằng giây, làm tròn đến 0,01 giây. Cột đầu gồm cả thời gian nghỉ trước khi chuyển ý.

| Bản dựng | Nguồn và vùng lấy tiếng | Lời Dũng |
|---|---|---|
| 0,00–5,13 | `IMG_3345.MOV` · 30,67–35,64 | Giới thiệu với anh em một mẫu giày mới, đó là Nemeziz Messi với phối màu bạc vô cùng ấn tượng này anh em nhá. |
| 5,13–11,47 | `IMG_3341.MOV` · 4,19–6,69 rồi `IMG_3343.MOV` · 4,04–7,65 | Phần da microfiber cao cấp, siêu mềm, kết hợp với thiết kế lưỡi gà đặc biệt, vô cùng ôm chân. |
| 11,47–17,67 | `IMG_3343.MOV` · 22,18–27,96 | Bộ đế cao su đàn hồi tốt, kết hợp với dàn đinh dăm được phân bổ đều, giúp bám sân vô cùng chắc chắn. |
| 17,67–21,67 | `IMG_3350.MOV` · 6,00–9,99 | Anh em nhanh tay nhấn ngay vào giỏ hàng để đặt đôi Nemeziz Messi này anh em nhá. |

- Nối 3341 với 3343 trong khoảng nghỉ sau “siêu mềm” để giữ cả “cao cấp” và phần giải thích lưỡi gà. Dũng nói “lưỡi gà đặc biệt”. Chữ “Lưỡi gà ngang” trên hình diễn giải theo mô tả của Dũng.
- Giữ liền câu đế ở lần đọc sau của 3343, kể cả nhịp ngắt trước “giúp bám sân”. Đây là nhận xét trong bản quay. [Mô tả sản phẩm của shop](../../../meta-agent/product-descriptions.md) lưu ý độ bám tùy tình trạng mặt sân.
- Mở bằng 3345 vì Dũng đưa cả đôi lên sát máy. 3350 có nụ cười sau câu đặt hàng, không kèm lời ưu đãi ở 3348–3349.

## Nhịp dựng

- 3374 quay cận vân bạc, ngón tay ép mũi rồi mở hai bên lưỡi gà. Khi nghe “ôm chân”, chuyển sang chính diện cả đôi trong 3385.
- 3374 gập đế, xoay để lộ đinh dăm. Cắt sang 3385 lúc nhấc gót, tiếp đến góc ngang đặt chân và chuyển hướng ở câu “giúp bám sân”. Giữ khoảng nửa giây sau “chắc chắn” trước khi trở về mặt.
- Nhạc không lời khoảng 108 BPM. Cân riêng âm lượng các take, giữ tiếng chân đã lọc, hạ nhạc khi chốt. Phụ đề trắng nhấn xanh băng.

## Dựng lại trên máy Dũng

Chạy `~/.local/share/video-workshop/.venv/bin/python render.py` tại thư mục này để thay hai bản V2. Cần sáu MOV trong `source/`, NumPy, SciPy, FFmpeg, ffprobe, Node, Playwright kèm Chromium và `sfx/fit-whoosh.short-bamboo_swish.wav` của video-workshop. [Điểm cắt, nhạc và phối âm](render.py) · [Phụ đề](captions.cjs) · [Mã xử lý dùng chung](../studio/). Nguồn và MP4 nằm ngoài Git.
