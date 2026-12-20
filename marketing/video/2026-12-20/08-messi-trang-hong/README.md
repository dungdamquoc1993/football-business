# 08 · XStars Nemeziz Messi 19 TF · Trắng hồng

**Đã giao cả A và B để Dũng chọn khi đăng.** Hai bản cùng hình và nhạc, dài 27,27 giây, khung dọc 1080 × 1920, 30 fps. Câu chốt dành cho bài có giỏ hàng. [Danh sách 8 đôi](../README.md).

| Xem trên máy Dũng | Giọng |
|---|---|
| [A · Tự nhiên](Messi-trang-hong-A.mp4) | Giữ cao độ gốc. |
| [B · Trầm nhẹ](Messi-trang-hong-B.mp4) | Hạ khoảng 0,81 bán âm, giữ nhịp bản A. |

## Lời đã dùng

Mốc tính bằng giây. Thời gian bản dựng bao gồm nhịp nghỉ sau câu.

| Bản dựng | Cảnh | File · giây | Lời Dũng |
|---|---|---|---|
| 0,00–7,87 | Mở | `IMG_3353.MOV` · 31,40–39,25 | Dành cho anh em nào thích sự cá tính và nổi bật ở trên sân bóng thì đây là phối màu mới của mẫu Nemeziz Messi màu hồng vô cùng cá tính và nổi bật. |
| 7,87–13,90 | Da và lưỡi gà | `IMG_3341.MOV` · 4,19–6,69 và `IMG_3343.MOV` · 4,04–7,65 | Phần da microfiber cao cấp, siêu mềm, kết hợp với thiết kế lưỡi gà đặc biệt, vô cùng ôm chân, |
| 13,90–15,87 | Cảm giác bóng | `IMG_3339.MOV` · 11,49–13,22 | giúp cảm giác bóng là rất tốt anh em nhá. |
| 15,87–22,00 | Đế giày | `IMG_3343.MOV` · 22,18–27,96 | Bộ đế cao su đàn hồi tốt, kết hợp với dàn đinh dăm được phân bổ đều, giúp bám sân vô cùng chắc chắn. |
| 22,00–27,27 | Chốt | `IMG_3354.MOV` · 11,00–16,27 | Anh em nhanh tay nhấn ngay vào giỏ hàng để đặt đôi Nemeziz Messi màu hồng đặc biệt này anh em nhá. |

## Dựng với một cảnh cầm giày

Đôi này không có cảnh lên chân. Toàn bộ hình giữa hai cảnh có mặt Dũng lấy từ `IMG_3376.MOV`. Chọn câu về cảm giác bóng ở bản đen vàng thay cho câu nhận xét khi lên chân. Cảm giác bóng và độ bám là lời của Dũng trong bản quay.

- **Mở** giữ trọn lượt cuối 3353. Dũng cầm cả đôi đến hết “ở trên sân bóng”, rồi chuyển sang hông giày bắt sáng. Giữ cả cụm lặp “cá tính và nổi bật” lần hai để nghe hết câu và có thời gian thấy mặt đế hồng khi xoay giày.
- **Thân giày** từ vân trắng hồng chuyển sang cận tay miết mũi. Thấy rõ tay mở lưỡi gà, ôm lấy gót rồi ấn phần mũi khi nói về cảm giác bóng. Chữ “Lưỡi gà ngang” diễn giải thiết kế theo mô tả của Dũng.
- **Đế** nối đoạn gập giày ở giây 41,83 với cú nhả tay ở giây 46,03 trong 3376. Cắt bớt lúc giữ yên, giữ tiếng bật thật. Từ tay chỉ cụm đinh theo đường đen zíc zắc chuyển sang cú lật mặt đế về hông giày để thấy lại cả thân trước câu chốt.
- **Chốt** lấy lượt cuối 3354 vì Dũng chỉ xuống khi nhắc giỏ hàng và đọc rõ màu hồng. Giữ khoảng 0,4 giây sau lời cuối.
- **Âm thanh** nhạc không lời khoảng 104 BPM, hạ dưới câu chốt. Giữ tiếng miết da, bật đế và chạm đinh từ đúng động tác trong 3376, thêm hai tiếng chuyển nhẹ. Không dùng tiếng bước chân. Hai bản đạt −14,9 LUFS. Giảm tốc câu “giúp cảm giác bóng…” khoảng 8% cho khớp nhịp câu trước.

## Dựng lại trên máy Dũng

Chạy `~/.local/share/video-workshop/.venv/bin/python render.py` tại thư mục này để thay hai MP4. Cần sáu MOV trong [mã dựng](render.py), NumPy, SciPy, FFmpeg, ffprobe, Node, Playwright kèm Chromium và `sfx/fit-whoosh.short-bamboo_swish.wav` của video-workshop. [Phụ đề](captions.cjs) · [Mã dùng chung](../studio/). Nguồn và bản xuất nằm ngoài Git.
