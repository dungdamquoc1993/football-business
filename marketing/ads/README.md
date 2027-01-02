# Ads — hồ sơ làm việc và lịch sử

Dũng chốt ngày 25/11/2026: giữ lịch sử ads có cấu trúc tại đây, chủ yếu phục vụ
agent tra cứu và tiếp tục công việc. Làm ads trong repo với credentials riêng ở
`.env`; không đưa token vào hồ sơ. Trạng thái trên Meta phải đọc lại trước thao tác.

Khi cập nhật sổ hoặc làm báo cáo, dùng
[quy trình ý định mua và đo quảng cáo](../../.agents/skills/shop-operations/references/purchase-intent.md).
Các mốc bên dưới giữ quyết định và lần kiểm chứng đã ghi.

## Quảng cáo xả hàng dịp Noel — 16/12/2026

Dũng chọn đưa các bài ưu tiên vào cùng một lượt để bán nhanh. Mỗi bài có một
nhóm riêng với ngân sách **60.000đ/ngày**. Bảy nhóm đã chốt ở mức cấu hình:

- Messi 19 TF: trắng hồng, bạc sọc đen, đen vàng sọc cam.
- Winbro Vapor 16: trắng cam đế xanh, trắng móc tím đế xanh.
- Winbro F50 Hyperfast: đỏ hồng sọc đen, xanh lá sọc đen.

Ngân sách bảy nhóm là **420.000đ/ngày**. Dũng đồng ý thêm ba nhóm cho tám màu
còn lại. Mỗi nhóm có một bài gom màu và **60.000đ/ngày** cho cả bài:

- Bata đế bệt: hai màu sọc đỏ và sọc xanh.
- Bata ráp đế TF: ba màu sọc đỏ, sọc xanh ngọc và trắng bạc.
- Messi 19 TF: trắng đỏ, xanh bạc sọc đen và xanh than bạc sọc cam, ghi rõ
  size còn hàng theo từng màu.

Tổng đã chốt cho đợt sale là **10 bài, 10 nhóm, 600.000đ/ngày**. Ngày 16/12,
Dũng duyệt đưa cả 10 nhóm vào một campaign Messenger và bật cùng lượt. Đã bật
campaign `120255256963380057` trên tài khoản chính. [Hồ sơ triển khai và lần đọc Meta](2026-12-16-noel-messenger/README.md).
[Thể lệ và giá sale](../../handbook/thu-hoi-von-2026-12-16.md).

## Dừng camp Messenger Bata ngày 16/12/2026

Dũng xác nhận đã tắt camp thử Bata sọc đỏ và sọc xanh `120255246212420057`.
Đọc lại Meta lúc 08:53 giờ Việt Nam: camp `PAUSED`, cả hai nhóm có trạng thái
phân phối `CAMPAIGN_PAUSED`. Khi tính ngân sách đợt Noel, mức cấu hình
120.000đ/ngày của camp thử không nằm trong ngân sách đang chạy.

## Lịch chạy — Dũng chốt 29/11/2026

Để quảng cáo chạy liên tục, không đặt ngày kết thúc ở campaign hoặc ad set.
Dũng tự tắt ads nếu kết quả không hiệu quả. Mốc ba ngày hoặc các mốc đánh giá
khác là thời điểm đọc kết quả, không phải lịch dừng. Khi tạo, sao chép hoặc
sửa ad set, đọc lại Meta để xác nhận lịch chạy không có ngày kết thúc.

## Nguồn so sánh khi chuẩn bị camp Tiempo 8 — 06/12/2026

Đọc trực tiếp Meta Marketing API khoảng 09:19 giờ Việt Nam ngày 06/12.
Camp ảnh 29/11 `120254996793030057` và camp Reel 02/12
`120255047103160057` đều có trạng thái `PAUSED` ở cấp campaign.

Insights cấp ad của camp ảnh trong kỳ 02–06/12 tới lúc đọc ghi 927.456đ
và 99 lượt bắt đầu hội thoại cho bốn bài ảnh cũ, so với 106.506đ và 3 lượt
cho bốn bài ảnh mới dùng trong **camp ảnh cũ**. Ảnh cũ nhận 89,7% chi tiêu.
Một số bài ảnh mới đã được tạm dừng trong kỳ. Tỷ trọng mô tả phân phối thực
tế, chưa xác định ảnh hưởng riêng của tương tác tích lũy. Bài ảnh mới của đợt
này là bộ v4, có [hồ sơ cùng bốn video unbox](../prompt-library/2026-12-05-tiempo-unboxing.md).
Chi tiêu chưa cộng thuế/phí. Hội thoại lấy theo Meta.

### Phương án Dũng dự định — 06/12/2026

[Bộ tám caption Fanpage Tiempo 8](../fanpage-posts/2026-12-06-tiempo-8/README.md).
[Đã bật camp tương tác với ngân sách 104.000đ trong 24 giờ](2026-12-06-tiempo-8-engagement/README.md).
[Bàn giao bật camp Messenger ngày 07/12](2026-12-06-tiempo-8-engagement/README.md#bật-camp-messenger-tiempo-8--07122026).

- Đăng tám bài mới ngày 06/12, mỗi màu có một bài ảnh v4 và một Reel AI
  unbox làm ngày 05/12.
- Chạy tương tác một ngày với một campaign, bốn ad set theo màu, mỗi nhóm
  gồm đúng hai bài mới và ngân sách 20.000đ/ngày. Tổng 80.000đ/ngày.
- Sau một ngày, chuyển sang camp Messenger 320.000đ/ngày, bốn nhóm theo màu
  với ngân sách 80.000đ/nhóm/ngày theo khung đang bàn. Camp chỉ dùng tám bài
  mới để chúng có cơ hội phân phối khi không có bài ảnh đã chạy lâu trong
  cùng nhóm.

Agent đề xuất dùng lại đúng ID của tám bài Page khi chuyển camp, lấy ngày 3
từ lúc Messenger bắt đầu phân phối làm mốc rà chi tiêu theo ad và ý định mua.
Đây là cấu hình dự kiến. Tình trạng đăng và phân phối cần được đọc lại trên Meta.

## Kết nối API — kiểm chứng 27/11/2026

- Theo yêu cầu Dũng, đã đổi token ads ngắn hạn mới sang token người dùng dài hạn
  và thay trực tiếp `META_ADS_USER_ACCESS_TOKEN` trong `.env`; các biến khác giữ nguyên.
- Meta Debug Token xác nhận token mới hợp lệ, cùng app/người dùng với token nguồn,
  có `ads_read` và `ads_management`; hạn token là 15:30:49 ngày 25/01/2027,
  giờ Việt Nam. Đây là hạn trả về lúc kiểm chứng, không bảo đảm token không bị thu hồi sớm.
- Đọc trực tiếp cả hai tài khoản `814094494973387` và `1554033896044468` bằng
  token mới, xác nhận tác vụ `ADVERTISE` và `MANAGE`. Không thay đổi quảng cáo.
- Chỉ token trong file local đã được thay; chưa thiết lập tự gia hạn hoặc cập nhật
  credentials của dịch vụ/server. Hồ sơ không chứa giá trị token.

## Đo hiệu quả — Dũng chốt và sửa phạm vi27/11/2026

Đơn vị kết quả chung là **intent mua hàng rõ ràng theo số đôi**, dùng cho nhập
hàng và đo ads từ ad lên ad set, campaign, tài khoản, kể cả nhiều tài khoản chạy
cùng bài. q đôi có intent thật đóng góp q; khách mua thêm chỉ cộng lượng mới,
nhắc lại không đếm thêm. Thiếu hàng/hủy không xóa intent có thật. Bảo hành,
đổi size và gửi lại thuộc hậu mãi không tạo intent mới. Chuyển mẫu/màu do thiếu
hàng và khách đồng ý mua thay thế giữ0,7q gốc/0,3q cuối, tổngq; không có thay thế
thì giữ nhu cầu gốc=q. Quy tắc7/3 phân bổ sản phẩm, không chia credit giữa ads.
Không dùng đơn chốt/giao thành công làm thang kết quả riêng của phép đo đã chọn.

Sổ intent và cấu hình thuộc Admin MCP. Đã lưu
rule clear-purchase-intent-v1 và clear_intent_weight=1 tại settings version2
ngày27/11; không coi ledger cũ đã được rà lại hoặc tự sửa kế hoạch nhập cũ.
SaleNote vẫn là sổ xử lý công việc độc lập, không là nguồn dữ liệu hoặc nơi ghi
attribution mới cho phép đo này. Ghi chú nguồn cũ trong SaleNote giữ làm lịch sử.

Khi Dũng giao lượt quét Messenger/SuperAI hằng ngày, dùng cùng phần Messenger
đã thực sự đọc để cập nhật intent; mỗi nghiệp vụ giữ checkpoint riêng. Nhập hàng
tiếp tục theo tuần. Đây không phải yêu cầu tạo lịch tự động hoặc sửa ngân sách.

Facebook MCP đã kiểm tra có source_ad_ids ở facebook_browse(view=detail) từ
explicit referrals, không cần token ads local. Lần kiểm tra facebook_read không
trả referral trên từng tin; chưa có bằng chứng timestamp referral gắn từng lần
mua. Thiếu nguồn giữ unknown, không suy từ mẫu giày/post. Theo correction tiếp
theo27/11, dùng thống kê liên quan: mỗi cặp intent–ad chỉ ghi một lần; cùng intent
có thể xuất hiện đầy đủ ở nhiều dòng ad. Khi gom lên một nhóm phải lấy tập intent
duy nhất trong nhóm, không cộng các dòng ad để làm tổng. Thêm hierarchy account/campaign/adset/ad
bằng mapping được xác minh qua Meta khi gặp ID mới; giữ lại để tra dùng tiếp.
Quy ước trường nguồn và phép tổng hợp chưa được kiểm chứng ghi/đọc trên intent.

Dũng ưu tiên chỉ bổ sung ghi chép nguồn, không xây flow lấy chi tiêu thường trực
trong app. Chi tiêu đọc từ Meta bằng token ads hoặc UI theo kỳ khi cần tính.
Mục tiêu chi phí/intent gồm cả thuế và phí thẻ. Dũng ước tính phí khoảng9.900đ
mỗi lần charge; chưa kiểm chứng mức phí/số lần charge. Đối chiếu thuế theo từng
tài khoản/hóa đơn và tránh cộng lại nếu số đầu vào đã gồm thuế. Phân bổ thuế/phí
xuống ad theo tỷ trọng chi tiêu cùng tài khoản và cùng kỳ là đề xuất, chưa chốt.

### Các góc nhìn Dũng yêu cầu — tiếp tục trao đổi27/11

Dũng muốn xem theo mẫu giày, creative/nội dung, tài khoản, campaign, ad set và ad;
lọc chéo, so chi tiêu với intent và giá trị quy đổi từ intent×giá tham chiếu. Giá trị
này không phải doanh thu thực nhận. Cần giữ giá và thời điểm/cơ sở giá khi quy đổi.
Chỉ danh sách ad liên quan chưa đủ để chia kết quả cộng khớp giữa các nguồn.

Correction sau đó của Dũng: chọn bản đầu đơn giản, chấp nhận thống kê liên quan
chưa phản ánh nguồn gây mua chính xác. Nguồn là bảng nối nhiều–nhiều intent–ad;
ghi trung thực sản phẩm của intent và các ad quan sát được, không ép chia credit.
Không làm nổi bật phân tích quảng cáo mẫu này nhưng mua mẫu khác. Giữ phân bổ7/3
đã chốt; creative dùng để nhóm ads, chưa dựng mô hình đo creative phức tạp. Không
tự coi toàn bộ chi tiêu của một ad là chi tiêu riêng cho từng mẫu/intent liên quan.

Dũng yêu cầu dừng trước khi dựng UI/code để chốt kế hoạch. Chưa tạo bản UI hoặc
sửa source app trong lượt này. Đề xuất triển khai: sửa backend/Admin của ứng dụng;
mở rộng record_review/opportunities và dữ liệu nguồn Facebook, thêm tool lưu
danh mục ads, lưu chi phí theo kỳ và đọc báo cáo trên Admin MCP hiện có. Không
thêm MCP server/URL, không đồng bộ chi tiêu thường trực. Bổ sung skills hiện có;
SaleNote vẫn độc lập. Tên/schema tool cuối cùng chốt khi triển khai.

### Đã làm local, chờ Dũng xem UI — 27/11/2026

Dũng giao lấy backup từ `sale_ai`, triển khai/chạy thử local trước, chỉ deploy
sau khi Dũng xem UI và đồng ý. Đã tạo backup DB mới trên server, kiểm tra dump
và checksum khi tải về, restore vào DB review riêng trên Mac. Backup/runtime
và dữ liệu khách chỉ giữ private, không đưa vào Git. Không migrate/deploy production.

Bản local có bốn bảng ads/links/chi phí, mở rộng journal receipt để giữ retry;
ba tool mới `admin_ads_save_catalog`, `admin_ads_save_costs`, `admin_intent_report`
và mở rộng tool intent/Facebook. UI Admin có báo cáo, sổ intent và danh mục ads;
mặc định bảy ngày đã kết thúc. Skills đã bổ sung theo capability, không coi tool
local là production đã có. Khi xem bản thử: nguồn hồi cứu mới chắc ở cấp hội
thoại; chi tiêu lấy thật20–26/11, chưa đối chiếu thuế/phí thẻ. Bản chạy local bỏ
credentials provider và không bật worker. Không dùng số thử để quyết định ads
hoặc ghi ngược bản DB review lên production.

### Đã duyệt UI và push, chờ agent server deploy — 27/11/2026

Dũng đồng ý bản UI hiện tại, chỉnh nhỏ để sau; giao push mã nguồn và bàn giao
agent server migrate/deploy. Commit `e72c16e` đã push `main` repo ứng dụng.
Chưa xác nhận production đã nâng cấp. Sau khi deploy và kiểm tra MCP/UI,
rà một vòng dữ liệu intent và ads trên nguồn live; không restore DB review lên
production hoặc coi dữ liệu thử local là dữ liệu đã nhập server.

Ngày27/11 Dũng chuyển báo cáo agent server đã deploy `e72c16e`, migrations và
health đạt; sau đó phiên này kiểm chứng tools/list, đọc/ghi qua MCP HTTPS thành
công. Đã hoàn tất lượt rà21–26/11 và lưu nguồn live, checkpoint cùng giới hạn
thuế/phí/coverage trong [hồ sơ tài khoản](2026-11-21-chuyen-tai-khoan/README.md).
Giao diện sau đăng nhập chưa được kiểm chứng lại ở production trong lượt này.

## Mở đúng hồ sơ

- [15/12 — Messenger Bata sọc đỏ và sọc xanh, 120.000đ/ngày](2026-12-15-bata-messenger/README.md).

- [04/12 — kế hoạch 15 nhóm, 900k/ngày, rà tài khoản và độ tuổi](2026-12-04-900k-ngoai-tiempo/README.md).

- [Thử sáu Reel Tiempo, 02/12](2026-12-02-tiempo-video/README.md): campaign
  Messenger riêng với bốn nhóm màu, 60k/ngày mỗi nhóm.

- [Chuyển sang tài khoản phụ, 21–25/11](2026-11-21-chuyen-tai-khoan/README.md):
  kế hoạch chuyển, Messenger Messi/Vapor, tương tác và Tiempo mới; giữ các quyết
  định và việc còn chờ theo từng thời điểm.
- [Bổ sung Vapor và Messi, 15/11](2026-11-15-bo-sung/README.md).
- [Đợt 08/11](2026-11-08-dot-moi/README.md): cấu hình, các lần chỉnh và ID đối tượng.
- [Đợt 29/10](2026-10-29/README.md): ID, kết quả và giới hạn số liệu của đợt đầu.
- [Mẫu hội thoại](templates/MAU-HOI-THOAI.md): các phiên bản đã dùng; không mặc định
  mẫu cũ là mẫu đang chạy. Bài, caption và kết quả đăng thuộc [bài đăng](../fanpage-posts/README.md).

## Đối chiếu chi tiêu 21/10–28/11/2026

- Meta Insights v24.0, đọc lúc 17:27 ngày 28/11 theo giờ Việt Nam. Tổng chi tiêu
  đã phân phối của hai tài khoản là 11.485.167đ, gồm 10.194.993đ trên
  `814094494973387` và 1.290.174đ trên `1554033896044468`. Tổng từ ad/ngày
  khớp tổng từ tài khoản/ngày. Ngày đầu có chi tiêu trả về là 29/10. Số ngày
  28/11 là ảnh chụp giữa ngày.
- Admin MCP đã lưu 357 dòng mới và cập nhật 8 dòng Meta thay đổi. Đọc lại
  toàn bộ 532 dòng ad/ngày khớp nguồn. Cả 105 mã ads của Page đã có ánh xạ
  đúng tài khoản, campaign, ad set, creative và bài theo dữ liệu Meta. Có
  20 mã được liên kết từ sổ intent và đều tìm thấy trong danh mục.
- Báo cáo Admin cùng kỳ có 181 lượt intent, 178 đôi đã biết số lượng và
  97 hồ sơ SaleNote đã khớp lượt mua. Số đơn của từng tài khoản còn
  chưa đối soát. Thuế/phí thẻ chưa có chứng từ đối chiếu, giữ riêng ngoài
  chi tiêu phân phối. Không ghi điều chỉnh ước tính vào sổ.

## Cách lưu sau mỗi lượt làm ads

Mỗi đợt hoặc mục tiêu có một thư mục `YYYY-MM-DD-ten-dot/`, dùng ngày bắt đầu.
Tiếp tục hồ sơ đó khi chỉnh ngân sách, thay ads hoặc kiểm tra kết quả; không mở
một thư mục mới cho mỗi phiên agent.

`README.md` của hồ sơ giữ các mục rõ ràng:

- Mục tiêu và phạm vi: tài khoản/Page, yêu cầu và quyết định của Dũng; tách đề xuất
  chưa chốt khỏi việc được giao.
- Đối tượng: `account_id`, `campaign_id`, `adset_id`, `ad_id`, `post_id` có liên quan.
- Diễn biến theo ngày: điều đã làm, lý do và kết quả; không viết lại lịch sử cũ
  theo kết quả mới. Quyết định mới cần nói rõ phần nào được thay thế.
- Kiểm chứng: `verified_at` kèm múi giờ, nguồn đọc, trạng thái đã quan sát và giới
  hạn. Bật cấu hình, được duyệt và đã phân phối là các kết quả riêng.
- Việc còn chờ: điều kiện tiếp tục, ID cần tra và hành động chưa được thực hiện.

Chỉ thêm JSON khi cần danh sách ID hoặc dữ liệu có cấu trúc để dùng lại; JSON là
snapshot có thời điểm, không thay trạng thái live. Tránh chép lại cùng kết luận
ở nhiều file. Payload, script, log và bản đọc trung gian dùng `.work/<việc>/`;
lưu outcome/ID cần thiết vào hồ sơ rồi dọn file tạm theo quy ước chung.

## Rà Tiempo 8 ngày 22/12/2026 khoảng 17h03 VN

Meta v24.0 camp 120255133406070057 ACTIVE, cả bốn nhóm PAUSED. Messenger
còn Noel Bata ráp TF 60k/ngày. Insights 08–22/12 đến lúc đọc, chi trước
phí / hội thoại / omni_purchase, không phải tiền về.

| Màu | Ảnh V4 | Reel AI |
|---|---|---|
| Đỏ đen |689899/75/17|350327/17/5|
| Trắng vàng |369223/26/5|682873/49/7|
| Xanh bạc |308994/13/2|588921/33/3|
| Xanh chanh |95705/7/0|1020259/133/11|

17–22/12 xanh chanh 396222/47/0. Admin chỉ khớp 2 đơn toàn kỳ,
chi lưu thiếu. Dũng muốn chậm lại để thu vốn, nghiêng về TikTok 300k/ngày
và hỏi về FB 300k. Đề xuất thử Tiempo 120k/ngày gồm ảnh đỏ đen 60k
và nhóm video Hồ Thành Công 60k. Chưa chốt, chưa đăng hoặc sửa ads.

## Campaign Messenger Tiempo 8 và Bata ngày 22/12/2026

Dũng chốt chuyển sang campaign mới 180.000đ/ngày với ba nhóm 60.000đ,
gồm một ảnh Tiempo đỏ đen, bốn Reel Hồ Thành Công và một quảng cáo gom
bốn mẫu Bata còn hàng. [Hồ sơ triển khai](2026-12-22-tiempo-bata-messenger/README.md).

## Campaign Messenger Messi 152k ngày 23/12/2026

Dũng duyệt camp mới 120.000đ/ngày, nhóm A 90.000đ và nhóm B 30.000đ, mỗi màu
một quảng cáo. [Hồ sơ, ID và mốc tắt](2026-12-23-messi-152k-messenger/README.md).

**24/12:** Dũng tắt camp và xoá sáu bài trên Page.

## Hai campaign Messenger xả kho 168k ngày 25/12/2026

Vapor 17 bật 09:17, Messi 19 bật 16:13, mỗi camp 100.000đ/ngày. Hồ sơ, ID và mốc xử lý:
[Vapor](2026-12-25-vapor17-168k-messenger/README.md),
[Messi](2026-12-25-messi-168k-messenger/README.md).

**26/12:** Messi thêm nhóm 2 gồm ba màu ít hàng, 50.000đ/ngày, trong cùng campaign.

**27/12:** Tắt Vapor 17 khoảng 16:36, Messi giữ nguyên.

**28/12:** Tắt bài Messi bạc và trắng đỏ vì gần hết hàng, giữ ngân sách cả hai nhóm.

**29/12:** Tắt nhóm 2 của Messi lúc 09:26, còn nhóm 1 100.000đ/ngày. Tổng đang chạy 450.000đ/ngày.

## Campaign Messenger Tiempo 248k ngày 27/12/2026

Bốn bài ảnh chung một nhóm 150.000đ/ngày, bật khoảng 16:36. Cùng Messi, tổng
đang chạy là 300.000đ/ngày. [Hồ sơ, ID và mốc xử lý](2026-12-27-tiempo-248k-messenger/README.md).

## Campaign Messenger Winbro Vapor 16 248k ngày 28/12/2026

Hai bài chung một nhóm 100.000đ/ngày, bật 11:35. Tổng đang chạy là 400.000đ/ngày.
[Hồ sơ, ID và mốc xử lý](2026-12-28-vapor16-248k-messenger/README.md).

## Campaign Messenger Winbro F50 168k ngày 29/12/2026

Hai bài chung một nhóm 100.000đ/ngày, bật 08:54. Messi giữ cả hai nhóm, tổng đang chạy là
500.000đ/ngày. [Hồ sơ, ID và mốc xử lý](2026-12-29-f50-168k-messenger/README.md).

## Campaign Messenger Bata 100k và 80k ngày 30/12/2026

Một bài, một nhóm 30.000đ/ngày, bật lúc 08:45 theo giờ Việt Nam.
[Hồ sơ triển khai](2026-12-30-bata-100k-80k-messenger/README.md).

## Thu gọn còn ba camp ngày 31/12/2026

Dũng tắt camp Vapor 16, camp F50 và bài Tiempo đỏ đen vì sắp hết hàng. Đọc lại Meta 10:31, còn chạy
Tiempo 150.000đ, Messi 100.000đ, Bata 30.000đ, tổng 280.000đ/ngày. Dũng dự định khoảng 02/01 xem lại
rồi mới tính chỉnh camp hoặc đăng bài mới.

## Campaign Messenger xả size lẻ ngày 31/12/2026

Dũng tắt Messi. Ba bài F50, Vapor 17, Vapor 16 chung một nhóm 80.000đ/ngày, bật 11:01. Cùng Tiempo
150.000đ và Bata 30.000đ, tổng đang chạy là 260.000đ/ngày.
[Hồ sơ, ID và mốc xử lý](2026-12-31-xa-size-le-messenger/README.md).

## Camp F50 tách màu, 01/01/2027

Dũng duyệt 80.000đ/ngày: đỏ hồng 50.000đ, xanh lá 30.000đ, mỗi bài một
nhóm. Bật 14:10. [Hồ sơ, ID và mốc xử lý](2027-01-01-f50-tach-mau-messenger/README.md).

## Camp Vapor tách mẫu, 01/01/2027

Dũng chốt thay camp xả size lẻ bằng camp 80.000đ/ngày, Vapor 16 một nhóm 40.000đ, hai bài Vapor 17 chung một
nhóm 40.000đ. Bật 14:23, camp xả size lẻ PAUSED. Cùng F50 80.000đ và Tiempo 150.000đ, các nhóm đang chạy có
ngân sách ngày tổng 310.000đ. [Hồ sơ, ID và mốc xử lý](2027-01-01-vapor-tach-mau-messenger/README.md).

## Camp Messi 148k và Tiempo đỏ, 01/01/2027

Dũng duyệt 180.000đ/ngày: Messi đen vàng 80.000đ, trắng hồng 35.000đ, xanh than 35.000đ, Tiempo đỏ 30.000đ, mỗi bài một
nhóm. Bật 22:35. Đọc Meta cùng lúc: nhóm Vapor 16 đã PAUSED, còn Vapor 17 40.000đ, F50 80.000đ và Tiempo 150.000đ đang
chạy, cộng camp mới là 450.000đ/ngày. [Hồ sơ, ID và mốc xử lý](2027-01-01-messi-148k-tiempo-do-messenger/README.md).

## Camp Tiempo 248k ba màu, 02/01/2027

Dũng duyệt thay camp Tiempo 27/12 bằng camp 150.000đ/ngày: xanh dương 60.000đ, xanh nhạt 50.000đ, trắng vàng 40.000đ,
mỗi bài một nhóm. Bật 14:26, camp cũ PAUSED. Đọc Meta 14:24: các nhóm F50, Vapor và Tiempo đỏ không còn chạy, chỉ còn ba
nhóm Messi 150.000đ, cộng camp mới là 300.000đ/ngày. [Hồ sơ, ID và mốc xử lý](2027-01-02-tiempo-248k-ba-mau-messenger/README.md).
