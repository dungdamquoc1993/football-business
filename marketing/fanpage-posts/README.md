# Fanpage posts — caption và lịch sử đăng bài

Mỗi đợt có một thư mục theo ngày. Marketing chỉ giữ text và metadata; ảnh nằm
trong `photo-workshop/`, không thêm bản sao ảnh hoặc dữ liệu ảnh base64 vào đây.

Dũng ưu tiên caption bán hàng ngắn. Mở bằng tình huống mua hoặc điều khách
còn lăn tăn, rồi nêu giá, lợi ích khi mua và lời mời nhắn có mục đích. Ảnh
đã cho khách thấy phối màu và chi tiết, nên chỉ nhắc đặc điểm ảnh khi nó
giúp khách chọn đúng mẫu hoặc quyết định mua. Góp ý ngày 04/12/2026.

## Mở bài gần đây

- [02/01 — 3 bài Tiempo 8 248k xanh dương, xanh nhạt, trắng vàng thay bài 27/12, đã đăng, đang chạy ads](2027-01-02-tiempo-248k-ba-mau/README.md).
- [01/01 — 3 bài Messi 148k và 1 bài Tiempo đỏ 2 đôi cuối, đã đăng, đang chạy ads](2027-01-01-messi-148k-tiempo-do/README.md).
- [01/01 — 3 bài Vapor 16 trắng móc tím, Vapor 17 trắng vàng và đỏ, đã đăng, ads đã tắt](2027-01-01-vapor-tach-mau/README.md).
- [01/01 — 2 bài Winbro F50 tách đỏ hồng và xanh lá, đã đăng, ads đã tắt](2027-01-01-f50-tach-mau/README.md).
- [31/12 — 3 bài xả size lẻ F50, Vapor 17, Vapor 16, đã đăng, ads tắt ngày 01/01](2026-12-31-xa-size-le/README.md).
- [Chờ sau F50 — 1 bài gom Bata 100k và 80k, chưa đăng](2026-12-29-bata-xa-kho/README.md).
- [29/12 — 2 bài Winbro F50 168k xả kho đóng cửa, đã đăng, ads tắt ngày 31/12](2026-12-29-f50-168k/README.md).
- [28/12 — 2 bài Winbro Vapor 16 248k xả kho đóng cửa, đã đăng, ads tắt ngày 31/12](2026-12-28-vapor16-248k/README.md).
- [27/12 — 4 bài Tiempo 8 248k xả kho đóng cửa, đã đăng, ads tắt ngày 02/01](2026-12-27-tiempo-248k/README.md).
- [26/12 — 3 bài Messi 168k nhóm 2 (trắng đỏ, xanh bạc, xanh than), đã đăng, đã chạy ads](2026-12-26-messi-168k-nhom-2/README.md).
- [25/12 — 3 bài Messi 168k xả kho đóng cửa, đã đăng, ads tắt ngày 31/12](2026-12-25-messi-168k/README.md).
- [25/12 — 4 bài Vapor Elite 17 168k xả kho đóng cửa, đã đăng, ads tắt ngày 27/12](2026-12-25-vapor17-168k/README.md).
- [23/12 — 6 bài Messi 152k khi mua 2 đôi, đã xoá khỏi Page ngày 24/12](2026-12-23-messi-152k/README.md).
- [16/12 — 10 caption Sale Noel cho bộ ảnh cùng đợt](2026-12-16-noel/README.md).
- [15/12 — 3 bài Bata sọc đỏ, sọc xanh và ghi bạc, đã đối chiếu bài trên Page](2026-12-15-bata/posts.json).
- [06/12 — 4 bài ảnh v4 và 4 Reel unbox Tiempo 8](2026-12-06-tiempo-8/README.md).
- [04/12 — bộ nội dung cho kế hoạch ads 900k, Dũng tự đăng](2026-12-04-ads-900k/README.md).
- [02/12 — 6 Reel Tiempo](2026-12-02/README.md).
- [21/11 — 6 bài Tiempo và Messi](2026-11-21/README.md).
- [15/11 — 6 bài Vapor và Messi trắng–hồng](2026-11-15/README.md).
- [08/11 — 12 bài Tiempo, Messi và Bata](2026-11-08/README.md).
- [29/10 — 12 bài cũ, Dũng báo đã xoá sau đó](2026-10-29/README.md).

## Đọc và dùng lại

- `captions/<mã>.md`: chỉ chứa caption công khai, mở ra có thể sao chép cả file.
- `posts.json`: tiêu đề, file caption, Page/post ID, permalink, nguồn và thời điểm
  kiểm chứng, thứ tự ảnh cùng đường dẫn/SHA-256. Đường dẫn ảnh tính từ gốc repo;
  đường dẫn caption tính từ thư mục đợt.
- `caption-variants/` chỉ có khi bản Desktop hoặc bản chuẩn bị khác bản đã đăng;
  metadata ghi rõ nguồn, không âm thầm ghi đè một bản bằng bản khác.

Caption chính ưu tiên bản Page chính đọc được khi đối chiếu; giữ trạng thái từng
Page riêng. Bản nháp thử, bộ giao để tự đăng và bài công khai là các loại kết quả
khác nhau. Metadata lưu điều đã quan sát tại thời điểm ghi, không thay trạng thái
live trên Meta. Trước khi đăng lại cần kiểm tra giá, phạm vi và quyền đã được giao.

Ảnh của một bài được ghim bằng SHA-256, không thay bằng ảnh mới chỉ vì cùng tên
mẫu/màu. Khi một release chuyển chỗ, cập nhật đường dẫn nhưng giữ hash và lịch sử.
`desktop_handoff` giữ lựa chọn từng thấy trong bộ giao; không tự coi các file
người dùng thêm vào Desktop là ảnh thực sự đã đăng.

Ba bộ Desktop ngày 08, 15 và 21/11 đã được đối chiếu để gom vào đây. Có thể xuất
lại một bộ caption + ảnh từ metadata khi cần; bản giao Desktop chỉ giữ trong lúc
dùng và dọn sau đó. Git giữ text/metadata, thư viện ảnh local tiếp tục thuộc workshop.
