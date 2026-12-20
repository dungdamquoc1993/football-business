# 03 · XStars Nemeziz Messi 19 TF · Bạc sọc đen

**Hai bản xem thử, chờ Dũng duyệt.** Cùng hình, lời và nhạc. Mỗi bản dài 16,67 giây, 500 khung hình, dọc 1080 × 1920, 30 fps. Câu chốt dành cho bài có gắn giỏ hàng. [Danh sách 8 đôi](../README.md).

| Bản xem trên máy | Giọng Dũng |
|---|---|
| [B · Trầm nhẹ](Messi-bac-B.mp4) | Hạ riêng giọng khoảng 0,81 bán âm, giữ nhịp thoại. |
| [A · Tự nhiên](Messi-bac-A.mp4) | Giữ cao độ thu tại máy. |

## Lời và cảnh đã dùng

Giữ bốn câu trong bản nháp. Mốc làm tròn đến 0,01 giây. Mỗi câu lấy liền từ một file, không thay giọng.

| Bản dựng | File và vùng lấy tiếng | Lời Dũng |
|---|---|---|
| 0,00–5,00 | `IMG_3345.MOV` · 30,67–35,64 | Giới thiệu với anh em một mẫu giày mới, đó là Nemeziz Messi với phối màu bạc vô cùng ấn tượng này anh em nhá. |
| 5,00–8,30 | `IMG_3341.MOV` · 4,19–7,42 | Phần da microfiber cao cấp, siêu mềm và ôm chân. |
| 8,30–12,77 | `IMG_3343.MOV` · 22,23–26,25 | Bộ đế cao su đàn hồi tốt, kết hợp với dàn đinh dăm được phân bổ đều. |
| 12,77–16,67 | `IMG_3350.MOV` · 6,00–9,89 | Anh em nhanh tay nhấn ngay vào giỏ hàng để đặt đôi Nemeziz Messi này anh em nhá. |

Chọn 3345 vì câu gọn hơn 3347 và Dũng đưa cả đôi lên sát máy. 3350 có nụ cười sau câu đặt hàng, không kèm lời ưu đãi ở 3348–3349. Tên mẫu và chất liệu đối chiếu với [mô tả của shop](../../../meta-agent/product-descriptions.md). Bỏ vế “giúp bám sân vô cùng chắc chắn” vì độ bám còn phụ thuộc mặt sân.

## Nhịp dựng

- Dũng nâng đôi bạc, cắt trước khi thẻ cam quay ra. Chuyển sang hông giày bắt sáng, rồi bước vào khung khi nói về màu bạc.
- 3374 cho thấy vân trên thân, hai ngón tay ấn mũi, gập đế và xoay mặt đế về máy. Dùng 3385 từ 41,17 giây để nối đường zíc zắc đen vào cảnh nhấc gót, sau đó trả về góc ngang. Giữ một nhịp nhạc trước khi về mặt.
- Nhạc không lời 112,5 BPM, tiếng lướt nhẹ và tiếng chân gốc đã lọc. Cân riêng bốn file thoại, làm dịu dải trung ở câu chốt. Phụ đề trắng nhấn xanh băng, chuyển lên trên ở các cảnh cần thấy thân và đế.

## Dựng lại trên máy Dũng

Chạy `~/.local/share/video-workshop/.venv/bin/python render.py` tại thư mục này để thay cả hai bản MP4. Cần sáu MOV trong `source/`, NumPy, SciPy, FFmpeg, ffprobe, Node, Playwright kèm Chromium và `sfx/fit-whoosh.short-bamboo_swish.wav` của video-workshop. [Điểm cắt, nhạc và phối âm](render.py) · [Phụ đề](captions.cjs) · [Mã xử lý dùng chung](../studio/). Nguồn và MP4 nằm ngoài Git.
