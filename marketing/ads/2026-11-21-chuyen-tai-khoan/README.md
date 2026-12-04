# Chuyển sang tài khoản phụ — 21–25/11/2026

## Dũng chốt thử Tiempo tách bốn màu — 29/11/2026

- Dũng giao triển khai campaign mới hoàn toàn trên tài khoản chính
  `814094494973387`. Bốn ad set đỏ–đen, xanh nhạt–chanh, xanh dương–bạc
  và trắng–vàng, mỗi nhóm 120k/ngày và hai bài riêng của màu đó, một bộ
  ảnh cũ và một bộ ảnh mới. Tổng cấu hình 480k/ngày. Mốc ba ngày tương
  đương 360k/màu và 1,44 triệu toàn campaign trước thuế/phí.
- Dùng lại tám bài Page, theo dõi intent theo màu, không có bài gom.
  Câu mở thứ nhất đổi thành “Có được đổi nếu đi không vừa không?” để khách
  yên tâm chọn mua. Giữ lời chào và ba câu hỏi còn lại, không gắn trả
  lời tự động cho bốn câu. [Mẫu hội thoại](../templates/MAU-HOI-THOAI.md).
- Campaign `120254996793030057` dùng ngân sách ad set, tắt chia sẻ.
  Giữ Messenger, mục tiêu hội thoại, targeting và placements của nguồn.
  Cửa sổ quy kết của cả bốn nhóm là một ngày sau nhấp theo nhóm Tiempo mới
  đang chạy trước khi chuyển. Nhóm Tiempo cũ từng dùng bảy ngày sau nhấp
  và một ngày sau xem. Sổ Admin đo intent theo ngày đầu có intent.
- Đã dựng và đọc lại đủ bốn ad set, tám ad và mẫu hội thoại. ID bài gốc
  và ID bài hiển thị khớp nguồn cho cả tám ad. Meta không trả lại cờ
  `media_order` trên ba bài ảnh cũ sau khi sao chép và cờ
  `standard_enhancements` cũ không còn dùng để tạo creative. Chưa kiểm
  tra trực quan thứ tự từng ảnh theo placement. Tám ánh xạ ad đã lưu
  và đọc lại khớp qua Admin MCP.
- Bật campaign mới và tạm dừng hai campaign Tiempo/Messi–Vapor trước đó
  lúc 10:52:30 ngày 29/11, giờ Việt Nam. Kiểm tra lại lúc 10:52:54,
  campaign mới, cả bốn ad set và tám ad đều `ACTIVE`. Hai campaign
  cũ đã `PAUSED`. Cả bốn nhóm mới có lịch kết thúc khoảng 72 giờ sau chuyển,
  lúc 10:50:51 ngày 02/12, giờ Việt Nam. Ngân sách theo ngày là mức cài đặt.
- Ánh xạ ad set, ad, creative, bài Page và mốc kiểm tra phân phối tại
  [snapshot triển khai](tiempo-bon-mau-2026-11-29.json).
- Dũng yêu cầu bỏ lịch kết thúc và tự tắt ads khi kết quả không hiệu quả.
  Đã gỡ end date cả bốn ad set, thay lịch kết thúc 02/12 đã ghi lúc dựng.
  Kiểm chứng Meta lúc 11:00:41 ngày 29/11, giờ Việt Nam: campaign và tám ad
  vẫn ACTIVE, bốn nhóm không có end date và vẫn 120k/ngày mỗi nhóm. Cả bốn
  nhóm có Facebook Feed và Facebook Reels trong vị trí hiệu lực. Meta trả
  bản xem trước cho đủ tám quảng cáo ở cả hai vị trí. Lần kiểm lúc 11:00
  chưa có lượt hiển thị theo vị trí trong Insights.

## Rà lại theo màu và phương án 480k — 29/11/2026

- Dũng nhận xét trước lần chuyển, Tiempo xanh nhạt–chanh bán tốt dù đỏ–đen
  thường dẫn về tương tác. Đang cân nhắc tập trung 480k/ngày vào Tiempo,
  bỏ bài gom bốn màu, tách ngân sách theo màu và chọn phần giữ lại của cấu hình
  cũ. Đây là phương án đang bàn.
- Admin, theo ngày đầu có intent và màu cuối ghi trong sổ: 16–20/11 có 14 đôi
  xanh nhạt–chanh, 5 đỏ–đen, 4 xanh dương–bạc, 4 trắng–vàng và 11 chưa rõ màu.
  Có thêm ba lượt chưa rõ số đôi. Trong 14 đôi xanh có hai lượt đổi từ màu
  khác, gồm một lượt do hết hàng. Nguồn ad chi tiết của kỳ này còn thiếu,
  nên số theo màu thể hiện nhu cầu, chưa dùng để tính chi phí/intent từng bài.
  Trong ad set Tiempo cũ, tiền kỳ này chia khoảng 38% cho bài xanh nhạt và 33%
  cho bài đỏ. Ngày 27–28/11, hai tỷ lệ trong nhóm cũ là 21% và 62%. Sổ theo
  màu cuối ghi 8 đôi đỏ và mỗi màu còn lại 1 đôi. Ad xanh cũ có 2 đôi intent
  liên quan trên 93.424đ, ad xanh mới có 0 trên 81.314đ.
- Admin tại thời điểm rà có 39 đôi xanh nhạt–chanh và 23 đôi xanh dương–bạc
  tồn vật lý. Tồn xanh nhạt size 40–42 lần lượt 7/9/7, xanh dương 5/6/4.
  Meta đọc lại xác nhận tài khoản cũ đang chạy ba nhóm tối ưu hội thoại
  240k/240k/120k. Tài khoản phụ không có ad set active. Chênh VAT 10% là
  giả định từng được nêu cho tài khoản phụ, chưa đối chiếu hóa đơn.
- Đề xuất giữ tài khoản cũ, tạm dừng Messi/Vapor và nhóm Tiempo năm bài mới.
  Giữ nguyên ad set Tiempo cũ 240k làm mốc kiếm đơn, dùng 240k còn lại cho
  hai nhóm thử bài mới tách ngân sách 120k/màu, ưu tiên xanh nhạt và xanh dương.
  Không chia sẻ ngân sách giữa hai nhóm thử. Mốc xem ba ngày và ngưỡng thử
  180k không có intent là giới hạn chi do agent đề xuất. Chưa có quyết định
  của Dũng hoặc thay đổi cấu hình trên Meta.

## Đo lại trước và sau khi chuyển về tài khoản chính — 29/11/2026

- Dũng báo kết quả còn yếu ba ngày sau lần điều chỉnh thứ Năm và giao lấy chi tiêu cùng intent theo tài khoản và ad. Mốc kiểm chứng là 11:24 ngày 26/11. Ngày 26 có chi tiêu của cả hai bên. Dùng 27–28/11 để so hai ngày trọn vẹn sau chuyển.
- Meta Insights v24.0 lúc 10:14 ngày 29/11, giờ Việt Nam. Chi tiêu cấp tài khoản khớp tổng ad/ngày cho cả hai tài khoản trong kỳ 21–29/11. Cập nhật 25 dòng chi phí trong Admin. Đọc lại đủ 40 dòng ad/ngày của 27–28/11, khớp Meta. Ngày 29 lúc đọc tài khoản chính chi 141.026đ và chưa có intent mới trong sổ tới mốc rà nguồn đồng bộ 10:02. Ngày 29 còn diễn ra và chưa nhập chi phí ngày này vào Admin.
- Kỳ 21–22/11 tài khoản chính chi 864.697đ trên 19 đôi liên quan, tài khoản phụ chi 198.866đ trên 3 đôi. Kỳ 23–25/11 chính chi 617.300đ trên 11 đôi và có thêm 1 lượt chưa rõ số đôi. Phụ chi 963.753đ trên 3 đôi, gồm 286.496đ chi cho nhóm tương tác. Cả shop ghi nhận 14 đôi từ 15 lượt trong kỳ 23–25/11.
- Hai ngày 27–28/11 chính chi 1.197.742đ trên 11 đôi liên quan, tương đương 108.886đ/đôi. Shop còn 1 đôi chưa rõ nguồn. Ba ngày lịch 26–28/11 chính chi 1.609.697đ trên 16 đôi, phụ chi 127.555đ trên 1 đôi. Một số intent có liên kết với cả hai tài khoản nên tổng shop lấy trực tiếp từ sổ.
- Hai ngày 27–28/11, Tiempo cũ chi 443.917đ trên 8 đôi, Tiempo 5 bài mới chi 525.044đ trên 3 đôi, Messi/Vapor sao sang chính chi 228.781đ và chưa có intent liên quan. Bài Tiempo đỏ–đen nhóm cũ `120254658415980057` chi 275.047đ trên 6 đôi. Bài đỏ–đen nhóm mới `120254956451290057` chi 343.467đ trên 3 đôi. Meta ghi nhận 108 cuộc trò chuyện bắt đầu của tài khoản chính trong hai ngày này.
- Chi tiêu chưa gồm thuế/phí thẻ. Số đôi phản ánh intent đã ghi, liên kết ads chủ yếu ở cấp hội thoại. Đề xuất giảm Messi/Vapor trước và dùng Tiempo cũ làm mốc so. Chưa có quyết định điều chỉnh ngân sách trong lượt này.

## Rà sổ intent và chi phí production — 27/11/2026

- Dũng chọn kỳ từ khi thử tài khoản mới:21–26/11 giờVN, cả hai tài khoản. Đã rà289hội thoại/3.484tin đồng bộ;204hội thoại cờ lịch sử chưa đủ. Không khẳng định toàn bộ lịch sử Meta đầy đủ. Checkpoint intent riêng đã lưu từng hội thoại, không nâng cursor SaleNote/Facebook hoặc change-feed toàn cục.
- Ghi13intent mới trong kỳ, cập nhật26intent cũ; thêm1intent Bata15/11 qua ngữ cảnh, ngoài kỳ báo cáo. Ledger toàn Page145bản ghi, review_revision4. Kỳ21–26/11 có39lượt mua duy nhất,38đôi rõ và1lượt chưa rõ số đôi/mẫu/giá. Sửa trường hợp đổi màu sau nhận thành hậu mãi, không phân bổ7/3 như thay mẫu trước mua. Hai trường hợp thiếu hàng đổi mẫu trước gửi có phân bổ7/3.
- Lưu105ads của đúng Page, hierarchy/creative/post từ Meta API;175dòng ad/ngày, tổng3.183.522đ trước thuế/phí. Cũ1.893.547đ, mới1.289.975đ. Đọc account/day độc lập:21–25/11 khớp;26/11 account-level cao hơn tổng ad-level9đ ở cũ và145đ ở mới. Giữ số ad-level thật và ghi giới hạn báo cáo/cập nhật trễ, không tự phân bổ chênh lệch vào ads. Chưa đối soát VAT hoặc số lần charge thẻ, chưa nhập adjustment.
- Lưu45liên kết intent–ad cấp hội thoại cho39intent trong kỳ; thời gian referral và quan hệ gây ra mua chưa được chứng minh. Có4intent liên quan cả hai tài khoản nên không cộng dòng tài khoản để suy tổng shop. Không tự gán nguồn hiện tại vào intent trước kỳ. Thiếu SĐT không loại intent đủ bằng chứng; không tạo intent từ hỏi ảnh/giá hoặc lời bot tự chốt.
- Đã đọc lại40intent ghi,289checkpoint và báo cáo đủ6chiều bằng MCP HTTPS production. Key phiên này hoạt động; client cũ có thể cần tải lại tools/list. Dữ liệu riêng/bằng chứng giữ backend; không có thay đổi ads Meta, kho, thu chi, vận đơn hoặc SaleNote trong lượt này.

## Rà đơn theo nguồn tài khoản mới — 26/11/2026

- Rà từ ngày có chi tiêu21/11 đến26/11 khoảng15:47VN: lấy29ads tài khoản mới qua Meta API, phân trang hết referral của từng ad;98hội thoại duy nhất,1.202tin khả dụng.62hội thoại vẫn cờ lịch sử chưa đủ. Đối chiếu ngược hồ sơ SaleNote trong kỳ và vận đơn liên quan; không dùng mẫu giày hoặc post dùng chung làm nguồn tài khoản.
- Có6lần mua đã chốt kèm liên hệ:2ca chỉ thấy referral mới đều đãhủy;4ca có cả referral cũ/mới gồm1đãgiao,1hoãn giao,1chờhàng,1chờtạo vậnđơn. Thêm1yêu cầu lấy giày chưaSĐT, tách khỏi6ca. Đây là cohort có referral được lưu, không phải chứng minh tài khoản mới trực tiếp gây ra6đơn hoặc toàn bộ khách Meta đã được bao phủ.
- Một ca hủy vì thiếu đúng size/không kịp lịch nhận; một ca hủy theo correction điện thoại Dũng rằng khách đặt nhầm. Thiếu hàng cũng xuất hiện ở ca chờ và ca đổi màu. Kết quả hiện chưa chứng minh toàn bộ vấn đề do tài khoản/leads, cũng chưa chứng minh tài khoản mới có doanh số thành công riêng.
- Chi tiêu mới đọc lại1.282.711đ;26/11 còn dở ngày, Insights có thể cập nhật trễ. Không tính CPA/ROAS riêng bằng cách nhận cả4ca hỗn hợp về tài khoản mới. Không xác nhận tiền thựcthu từ trạng thái đối soát hãng.
- Đã bổ sung nguồn/ads→account, thời điểm kiểm chứng và giới hạn vào6hồ sơ SaleNote, giữ correction/trạng thái/lịch hẹn hiện có. Dữ liệu khách và bằng chứng từng ca ở server; Git chỉ giữ [số tổng hợp và phương pháp](order-attribution-audit-2026-11-26.json). Không chỉnh ads, tạo/gửi/hủy vận đơn hoặc nhắn khách trong lượt điều tra.

## Đã chuyển lại tài khoản cũ — 26/11/2026

- Dũng chốt và giao triển khai: tạm dừng toàn bộ campaign tài khoản mới `1554033896044468`; tài khoản cũ `814094494973387` chạy Tiempo cũ240k + Tiempo năm bài mới240k + Messi/Vapor120k, tổng600.000đ/ngày trước thuế. Mức này thay các phương án480k/540k hoặc giữ100k ở tài khoản mới đã bàn trước đó. Dũng xác nhận120k dành Messi/Vapor và yêu cầu sao đúng nhóm tài khoản mới, không dùng lại nhóm Messi cũ.
- Giữ campaign Tiempo cũ `120254658365110057`, đổi tên thành `YBDS | 2026-11-08 | Messenger Tiempo | 480k | chia se`. Ad set cũ `120254658365120057` giữ240k/ngày, cùng IDs/creative/trạng thái các ads cũ và targeting/cấu hình đã đọc trước thao tác. Nhóm Messi cũ trong campaign tiếp tục PAUSED.
- Thêm ad set Tiempo `120254956441770057`,240k/ngày, đủ năm bài Tiempo21/11, mẫu chào/câu hỏi và creative features khớp nguồn mới `120252988885520732`. Bật `is_adset_budget_sharing_enabled=true` trên campaign Tiempo; vẫn đặt ngân sách riêng240k mỗi nhóm, Meta có thể điều chuyển tối đa20% mỗi ngân sách sang nhóm khác đủ điều kiện trong campaign. Không đổi sang ngân sách campaign480k tự phân bổ hoàn toàn.
- Dựng campaign Messi/Vapor `120254956440890057`, ad set `120254956442280057`,120k/ngày, đủ12 ads (7 Messi,5 Vapor), sao từ nhóm mới `120252937281760732`: đúng post ID, targeting, placement, optimization/bid/billing/destination, mẫu hội thoại, Instagram identity và creative features. Dùng lại bài Page, không đăng bài mới. Không đặt ngày kết thúc cho các nhóm mới.
- Meta không cho dùng7 ngày nhấp+1 ngày xem ở ad set mới (100/1885501), nên Tiempo mới và Messi/Vapor dùng1 ngày nhấp đúng cấu hình nguồn bên tài khoản mới. Tiempo cũ giữ cửa sổ quy kết hiện có. Creative ID không dùng chéo tài khoản được (100/1815696), nên tạo creative trong tài khoản cũ từ đúng bài và cấu hình nguồn.
- Đọc lại11:24:18 ngày26/11, giờ Việt Nam: toàn bộ3 campaign tài khoản mới PAUSED; tài khoản cũ chỉ có campaign Tiempo và Messi/Vapor ACTIVE, đúng3 ad set ACTIVE với tổng600k;17 ads mới đều effective_status ACTIVE. Đã đối chiếu toàn bộ17 bài/mẫu hội thoại/creative features trước bật và post ID sau bật; ads Tiempo cũ không đổi. Chưa đọc impressions/spend sau bật nên chưa xác nhận thực sự phân phối hoặc có đơn. Rate limit17/2446079 khi đọc kiểm cuối đã qua sau chờ ngắn; lượt đọc lại thành công.
- [Snapshot triển khai và ánh xạ nguồn → đích](return-to-old-account-2026-11-26.json) giữ ID, receipt thao tác và kết quả kiểm chứng. Khoảng660k/ngày gồm thuế chỉ là phép tính nếu đúng mức10% Dũng nêu, chưa đối soát hóa đơn.
- Dũng gửi lời khuyên Meta Agent về overlap/học lại trong lúc triển khai. Agent giải thích: trùng tệp là rủi ro, chưa đủ kết luận nó gây CPM25/11; thời gian học1–2 ngày không được bảo đảm; thêm bài và tăng mạnh tiền nhóm cũ cũng không bảo đảm tránh học lại. Không có yêu cầu hủy phương án đã giao; tiếp tục cấu trúc tách nhóm và chia sẻ ngân sách như đã chốt.
- Việc cần theo dõi: phân phối thực tế, chất lượng khách và đơn chốt theo nguồn trong2–3 ngày; không dùng số kiện đi cùng ngày hoặc tiền/tin nhắn riêng lẻ để kết luận. Chưa tạo lịch theo dõi tự động hoặc tăng ngân sách tiếp.

## Đối chiếu hàng đi và chi tiêu — 26/11/2026

- Dũng giao rà từ thứ Sáu20/11 đến26/11, đặt số giày đi mỗi ngày cạnh chi tiêu thực tế của cả tài khoản cũ và mới. Chỉ đọc dữ liệu, không thay đổi quảng cáo hoặc nghiệp vụ.
- Kiểm chứng khoảng10:45 ngày26/11, giờ Việt Nam: Meta Insights cấp tài khoản, từng ngày, cả hai tài khoản có múi giờ Asia/Ho_Chi_Minh và tiền VND. Cũ `814094494973387`:1.937.678đ; mới `1554033896044468`:1.257.203đ; tổng3.194.881đ. Tài khoản mới có chi tiêu trong kỳ từ21/11. Đây là chi tiêu phân phối, chưa đối soát hóa đơn/VAT hoặc khoản trừ thẻ.
- Admin MCP ghi nhận43 đôi xuất trong kỳ:39 đôi có phiếu SuperAI khớp vận đơn inventory issued,4 đôi thủ công; trong đó có1 đôi đổi size trực tiếp ngày24/11. Cơ cấu36 Tiempo,2 Messi,5 Vapor;5 đôi tất và1 túi tách khỏi số giày. Chưa trừ hoàn, chưa xác nhận đây là43 đôi bán mới hoặc đã giao thành công.
- Đọc100 phiếu kho gần nhất tới14/11 và chi tiết43 phiếu issue tạo trong kỳ; loại1 phiếu thực giao19/11 dù tạo20/11. Ngày22/11 có1 phiếu thủ công xác nhận đã nhận nhưng chưa rõ ngày gửi. Các ngày khác dùng thời điểm ghi nhận xuất kho. Đọc đủ124 snapshot vận đơn đã biết, không thay cho toàn bộ tài khoản hãng.
- Dữ liệu từng ngày, định nghĩa, giới hạn và tham chiếu đối chiếu nằm ở [snapshot tổng hợp](performance-2026-11-26.json). Ngày26/11 chưa kết thúc. Không lưu danh tính khách hoặc bản xuất vận hành riêng vào Git.
- Quan sát:20–22/11 ghi nhận31 đôi, ads1.519.279đ;23–25/11 ghi nhận12 đôi (gồm1 đôi đổi), ads1.579.827đ. Đây là tín hiệu cần theo dõi, chưa đủ kết luận tài khoản mới kém hơn vì chưa nối nguồn từng đơn và có độ trễ giữa ads/chốt/gửi. Chưa quyết định đổi ngân sách trong lượt rà này.

## Messenger Tiempo tài khoản phụ — 25/11/2026

### Rà chất lượng sau chuyển —26/11/2026

- Dũng báo leads hôm25 và sáng26/11 rất kém, nghi liên quan việc tăng tài khoản mới/giảm tài khoản cũ từ23/11. Đây là quan sát vận hành của Dũng, chưa phải tỷ lệ lead đủ chuẩn đã đo. Dũng cho biết billing tài khoản mới ở Trung Quốc và không bị cộng10% VAT; chưa kiểm chứng hóa đơn/thuế.
- Đọc live Meta API sau bảng tổng hợp sáng26/11: Tiempo cũ effective_status CAMPAIGN_PAUSED; Tiempo mới ACTIVE350k/ngày và Messi/Vapor mới ACTIVE150k/ngày; tương tác mới CAMPAIGN_PAUSED. Nhóm Messenger hai bên đều tối ưu CONVERSATIONS, địa lý VN; cũ attribution7 ngày nhấp+1 ngày xem, mới1 ngày nhấp. Chưa chứng minh khác attribution gây khác chất lượng.
- Breakdown23/11 mới: Messenger Messi/Vapor175.057đ,21 hội thoại; tương tác120.892đ,1 hội thoại.24/11 mới: Messenger167.076đ,16 hội thoại; tương tác108.437đ,không có hội thoại. Tương tác chi229.329/571.462đ hai ngày, khoảng40,1%; tổng chi tài khoản mới tăng không đồng nghĩa tiền tìm hội thoại tăng cùng mức.
-25/11 Tiempo mới171.743đ/10 hội thoại (khoảng17,2k); Messi/Vapor mới162.199đ/17 (khoảng9,5k); tương tác57.167đ. Campaign Messenger cũ129.386đ/10 (khoảng12,9k). Không mặc định campaign cũ chỉ có Tiempo trong toàn ngày nếu chưa đọc breakdown ad set; chỉ số hội thoại dùng onsite_conversion.messaging_conversation_started_7d, theo cấu hình quy kết từng bên.
- Agent nhận định cần ưu tiên khôi phục nguồn khách có khả năng mua, so Tiempo cùng dòng/cùng bài và đánh giá hội thoại đủ chuẩn/đơn chốt mới theo ngày tạo lead; số xuất kho có độ trễ. Đề xuất quay Tiempo cũ về mức240k/ngày làm đối chứng và tạm dừng Tiempo mới, giữ thử Messi/Vapor hữu hạn; chưa được Dũng chọn và chưa thực hiện. Không có thay đổi quảng cáo trong lượt tư vấn này.

- Dũng giao tạo và bật campaign trên tài khoản phụ `1554033896044468`, dùng đúng năm link bài Tiempo ngày 21/11. Tổng ngân sách **350.000đ/ngày** cho một ad set, không đặt ngày kết thúc; mức này thay mức 450k từng dự kiến cho nhóm Tiempo mới.
- Campaign `120252988857160732` — `YBDS | 2026-11-25 | Messenger Tiempo | 350k`; ad set `120252988885520732`. Nguồn cấu hình live: campaign chính `120254658365110057`, ad set Tiempo `120254658365120057`.
- Đã đối chiếu campaign objective `OUTCOME_ENGAGEMENT`, AUCTION, ngân sách ở ad set; giữ nguyên targeting/placement live, tối ưu `CONVERSATIONS`, đích `MESSENGER`, tính phí impressions, lowest cost không cap và mẫu chào/câu hỏi từ từng creative Tiempo nguồn. Target nam 18–44, Việt Nam; Advantage+ audience tắt, không thêm giới hạn placement. Dùng bài có sẵn, không tạo lại bài Page.
- Ngoại lệ Dũng đã đồng ý: Meta từ chối attribution 7 ngày sau nhấp + 1 ngày sau xem (100/1885501), chỉ chấp nhận **1 ngày sau nhấp** cho nhóm mới. Đây là cửa sổ quy kết, không phải thời gian phải đợi để nhận báo cáo.
- Đọc lại 15:34 ngày 25/11, giờ Việt Nam: campaign/ad set ACTIVE, đủ năm ads ACTIVE ở cấp cấu hình; bốn ads PENDING_REVIEW, một IN_PROCESS. Insights hôm nay chưa có dòng chi tiêu; chưa xác nhận đã phân phối.
- Nhóm Tiempo cũ vẫn ACTIVE 240k/ngày; chưa tạm dừng trong lượt này. Theo phương án chuyển cũ, chỉ chuyển nốt sau khi nhóm mới thực sự phân phối. Tại lần đọc này tài khoản phụ còn Messenger Messi/Vapor 150k và tương tác 100k/ngày: tổng cấu hình phụ 600k, cộng Tiempo cũ 240k là 840k/ngày; đây là ngân sách cấu hình, không phải chi tiêu thực tế.

Ads đã xác nhận đúng từng link pfbid Dũng gửi qua Page API:

- Trắng–vàng: post `693218564214489_1458062029873071`, ad `120252988886350732`, creative `983700377723864`. [Link được giao](https://www.facebook.com/yeubongdashop1234/posts/pfbid02F2Hm41gpxkCsD2LnJbbhQZa8E7fFdnJtjjCCJsFVhcDLMRLRXZB5U8ac7as7zAuol).
- Xanh dương–bạc: post `693218564214489_1458063203206287`, ad `120252988886890732`, creative `3319910714859016`. [Link được giao](https://www.facebook.com/yeubongdashop1234/posts/pfbid02PDa922J1E8FpEiqQ9WXhdKxqGzVCTsbfQipA8WMowCKvb7EtkEHtyKjeRxS2HWvpl).
- Đỏ–đen: post `693218564214489_1458064083206199`, ad `120252988887200732`, creative `1728365555467648`. [Link được giao](https://www.facebook.com/yeubongdashop1234/posts/pfbid0ju8uDMCfsY1bWQRaz1A5EgqVdvtag4bAiURvuAuLo5rJorgB9xMqE2DgyN7b2vsrl).
- Xanh da trời–chanh: post `693218564214489_1458064863206121`, ad `120252988888120732`, creative `1439774401559376`. [Link được giao](https://www.facebook.com/yeubongdashop1234/posts/pfbid0tDr2eNmd6uQUY3eR38YMQuNdjEf7teaMYFzqgJDBoosA7BiT5689xSgSoTuPwdprl).
- Tổng hợp bốn màu: post `693218564214489_1458068173205790`, ad `120252988888480732`, creative `1164946439804599`. [Link được giao](https://www.facebook.com/yeubongdashop1234/posts/pfbid02QMKKU2eL7BZ7ttvYTgbSSwAb7KCUmVJnMXEF3d2vW7KcybLZQM7rBBuyg4RouQrJl).

## Điều chỉnh chiến dịch tương tác tài khoản phụ — 22/11/2026

- Dũng chốt đổi nhóm tương tác sáu bài `120252937293610732` trên tài khoản phụ sang 100.000đ/ngày và chạy không ngày kết thúc. Dũng yêu cầu dùng Marketing API qua `META_ADS_USER_ACCESS_TOKEN`.
- Sau khi Dũng thay token, Meta từ chối đổi loại ngân sách trực tiếp (100/1885256). Đã tạo ad set `120252944848170732` trong cùng campaign `120252937293170732`, dùng lại đúng sáu creative và targeting, tạm dừng ad set cũ rồi bật ad set mới.
- Đọc lại qua API xác nhận campaign và ad set mới ACTIVE, ngân sách 100.000đ/ngày, không có ngày kết thúc. Sáu ads đang xử lý hoặc chờ duyệt. Insights hôm nay chưa có dòng chi tiêu tại lần kiểm tra sau khi bật. Tra các ID Meta ở trên để đọc trạng thái hiện hành; receipt local của lượt dựng đã dọn.

## Định hướng tài khoản quảng cáo — 21/11/2026

- Dũng báo đã thêm tài khoản phụ, dự kiến dùng làm tài khoản chạy quảng cáo chính về sau. Lý do Dũng nêu là tài khoản phụ không bị Meta cộng 10% VAT. Chưa đối chiếu hóa đơn và cách tính thuế áp dụng cho shop.
- Phương án Dũng đang cân nhắc là giảm dần ngân sách tài khoản cũ, chạy thử ngân sách nhỏ ở tài khoản phụ trong 1–2 ngày, sau đó đưa chiến dịch mới sang nếu chạy ổn. Đây là phương án đang bàn. Chưa chốt chiến dịch thử, mức ngân sách hay ngày chuyển.
- Lần đọc Meta API ngày 21/11 trả mã 190/463 (token quảng cáo hết hạn). Chưa xác nhận ngân sách hiện tại hoặc quyền trên tài khoản phụ. Chưa thay đổi quảng cáo trên Meta.

## Rà nhu cầu trước khi chia ngân sách — 21/11/2026

- Dũng muốn dựa vào ý định mua thật trước khi chốt ngân sách theo dòng giày, loại quảng cáo và sau đó mới chia giữa hai tài khoản. Phương án đang bàn là 75% Tiempo và 25% dùng chung cho Messi/Vapor, tách riêng màu khi có nhu cầu lặp lại và đủ hàng.
- Messenger Page chính từ 10:20 ngày 17/11 đến 12:00 ngày 21/11 ghi nhận khách xác nhận 24 đôi Tiempo, 4 Messi và 4 Vapor. Hai đôi Tiempo trong số này chuyển từ ý định kỳ trước sang đã chốt. Số tích lũy theo lựa chọn cuối từ 29/10 là 66/15/4 đôi; đây là xác nhận mua trong chat, bao gồm ca thiếu size, đổi/trả hoặc chưa rõ giao. Vapor kỳ cũ rà theo tên mẫu và ID quảng cáo đã biết. Phạm vi gồm 530 hội thoại nền và 216 hội thoại kỳ mới, giao nhau 42; 145 hội thoại kỳ mới có lịch sử chưa đầy đủ. Bản xuất local đã dọn; tin gốc tra Facebook MCP.
- Admin ngày 21/11: Tiempo 86 đôi, Messi 46 đôi, Vapor 19 đôi tồn vật lý. Tiempo xanh nhạt móc chanh có 11 lượt chốt kỳ mới và 31 đôi tồn. Vapor đỏ/hồng có hai lượt chốt mỗi màu, cả hai đang thiếu size 41 và mỗi màu còn thiếu thêm một size trong 40–42.
- Đề xuất lấy 75/25 làm mốc thử cho ngân sách Messenger, dùng nhóm tương tác khi có mục tiêu riêng và khoản thử hữu hạn. Cần chi tiêu theo ad cùng kỳ và số đơn hoặc lượt muốn mua có thể gắn nguồn để đo hiệu quả. Chưa chốt ngân sách hay chỉnh quảng cáo.

## Phương án chuyển sang tài khoản phụ — 21/11/2026

- Dũng đặt mục tiêu ngân sách Messenger 600.000đ/ngày sau chuyển đổi, gồm 450.000đ Tiempo và 150.000đ dùng chung Messi/Vapor. Đợt này chuẩn bị sáu bài Page chính gồm bốn bài Tiempo một màu, một bài Tiempo tổng hợp và một bài Messi tổng hợp đủ sáu màu. [Caption chờ duyệt](../../fanpage-posts/2026-11-21/README.md).
- Token nick chính mới đọc được cả hai tài khoản, có `ads_read`, `ads_management` và tác vụ `ADVERTISE`/`MANAGE` trên mỗi tài khoản. Dũng báo đã chọn được Page chính trong bản nháp Ads Manager ở tài khoản phụ. Chưa xác nhận tài khoản phụ đã qua yêu cầu xác minh điện thoại hoặc phát sinh phân phối/thanh toán.
- Đọc live 21/11, tài khoản chính `814094494973387` đang cấu hình Messenger 480.000đ/ngày, gồm Tiempo 240.000đ, Messi 120.000đ và Vapor 120.000đ. Nhóm tương tác 50.000đ/ngày đã qua thời điểm kết thúc 19/11. Tài khoản phụ `1554033896044468` chưa có campaign.
- Phương án ba ngày đầu gồm tài khoản phụ chạy Messenger Messi/Vapor 150.000đ/ngày với 12 quảng cáo (5 bài Vapor, 6 bài Messi đơn và bài Messi tổng hợp mới thay bài gom cũ) và tương tác sáu bài mới khoảng 100.000đ/ngày. Tài khoản chính giữ Tiempo 240.000đ/ngày sau khi dừng campaign Vapor và ad set Messi trong campaign Messenger 360k. Tổng cấu hình hai bên khoảng 490.000đ/ngày, trong đó Messenger 390.000đ/ngày.
- Đề xuất xác nhận nhóm Messenger trên tài khoản phụ có phân phối và chi tiêu trước khi dừng Vapor/Messi cũ. Đặt ngân sách trọn đời 300.000đ trong 72 giờ cho tương tác. Sau ba ngày, khi tương tác đã kết thúc, bật campaign Messenger Tiempo mới với năm bài và 450.000đ/ngày. Khi nhóm Tiempo mới có phân phối, tạm dừng ad set Tiempo cũ để về 600.000đ/ngày trên tài khoản phụ. Ba ngày là mốc kiểm tra vận hành. Đánh giá hiệu quả Messenger theo tin hỏi mua thật và đơn chốt gắn nguồn khi có đủ dữ liệu.
- Dũng đang xin ý kiến về cách triển khai. Chưa xuất bản bài, tạo chiến dịch, chỉnh ngân sách hay dừng quảng cáo trong lượt này.

## Đã dựng hai chiến dịch trên tài khoản phụ — 21/11/2026

- Dũng đã đăng sáu bài và giao dựng ads trên tài khoản phụ `1554033896044468`. Tài khoản chính chỉ dùng làm nguồn đọc. Đã xác nhận đủ sáu bài mới trên Page chính qua API.
- Messenger Messi/Vapor `120252937280520732`, ad set `120252937281760732`, 150.000đ/ngày, 12 ads gồm bài Messi tổng hợp mới `693218564214489_1458069663205641`. Targeting và mẫu mở Messenger khớp nguồn live. Meta từ chối cửa sổ ghi nhận cũ; ad set mới dùng 1 ngày sau nhấp theo yêu cầu API.
- Tương tác `120252937293170732`, ad set `120252937293610732`, 300.000đ trọn đời, sáu ads dùng lại đúng bài mới, targeting như nguồn live. Lịch 13:32:23 ngày 21/11 đến 13:32:23 ngày 24/11, giờ Việt Nam.
- Đã đọc lại đủ 18 ads. Cả hai campaign đang PAUSED, quảng cáo đang xử lý hoặc chờ duyệt. Chưa dựng Messenger Tiempo 450.000đ của giai đoạn tiếp theo. Đây là trạng thái lúc dựng ngày 21/11; các ID campaign/ad set ở trên dùng để tra Meta, không phụ thuộc script hoặc receipt local.

## Tra cứu lịch sử set ads

- [Bổ sung 15/11: Vapor, Messi hồng và phân bổ ngân sách](../2026-11-15-bo-sung/README.md): đã dựng, Dũng tự bật; Vapor 120k/ngày, Tiempo 240k, Messi 120k; tương tác sáu bài 50k/ngày bốn ngày. Đã kiểm tra live và sửa tên khớp ngân sách.

- [Đợt 29/10: cấu hình và kết quả Meta đến 09/11](../2026-10-29/README.md): hai campaign cũ, bốn ad set, chi phí, hội thoại và phân bổ placements; ghi rõ giới hạn quy kết.
- [Đợt 08/11: cấu hình và nhật ký quyết định](../2026-11-08-dot-moi/README.md): hai campaign mới, ngân sách, audience, placements, mẫu hội thoại và tình trạng bàn giao cho Dũng. Trạng thái chỉ là snapshot theo thời điểm ghi.

## Mốc trạng thái đã biết

- 29/10: tạo 2 campaign / 4 ad set / 24 ads, đều paused lúc kiểm chứng ban đầu.
- 30/10: Dũng báo đã chạy, chỉ giữ Messenger, khoảng 400k/ngày; hai nhóm tương tác đã tắt theo ảnh.
- 02/11: ảnh Dũng cung cấp hiển thị hai campaign tắt; Dũng muốn nghỉ ads đợt test, nhận đơn lẻ và chạy đợt tiếp khi có hàng.

Đây là các mốc đã ghi, không phải trạng thái live ngày 05/11. Chưa có xác nhận bật lại hoặc ngân sách mới.

## File cần dùng

- [Performance 02/11](../2026-10-29/PERFORMANCE-2026-11-02.md): số đọc từ ảnh, kỳ 03/10–01/11, 9/12 dòng Messenger; chưa đủ để tính CPA/ROAS/lợi nhuận.
- [Mẫu hội thoại](../templates/MAU-HOI-THOAI.md): ba câu mở Dũng chọn, đã gắn cho 12 Messenger ads ngày 29/10.
- [ID đợt 29/10](../2026-10-29/ads-state.json): ID campaign/ad set/ad, giữ để tra và tránh tạo trùng; trạng thái trong file là snapshot cũ.
- [Payload mẫu hội thoại](../templates/messenger-template.json): mẫu đã chuẩn bị.
- [Bài và link Facebook](../../fanpage-posts/README.md): nguồn 12 bài đã dùng cho ads.

Hai campaign: Nhiều màu `120254476314060057`, Một màu `120254476321520057`; ad set Messenger tương ứng `120254476317410057` và `120254476340700057`. Tài khoản `814094494973387`.

Log thử CTA/API, screenshot và bản đọc kiểm chứng local cũ đã dọn; ID và kết quả cần giữ nằm trong hồ sơ từng đợt. Không dùng snapshot paused ban đầu để suy rằng ads chưa từng chạy. Meta có thể dùng ID hiển thị riêng cho ads; chưa xác nhận gộp social proof với bài gốc.

## Kết quả camp ảnh Tiempo 480k/ngày — 04/12/2026

Đọc trực tiếp Meta Insights v24.0 lúc khoảng 10:24 giờ Việt Nam, kỳ từ
29/11 lúc bắt đầu phân phối đến lần đọc 04/12. Camp
`120254996793030057` còn đủ bốn nhóm ACTIVE, 120.000đ/ngày mỗi nhóm.
Bài ảnh mới của trắng–vàng và xanh dương–bạc đã PAUSED, bài ảnh cũ của
cả bốn nhóm vẫn ACTIVE. Chi tiêu dưới đây chưa cộng thuế, phí thẻ.

| Nhóm | Chi tiêu | Lượt bắt đầu hội thoại Meta | Sự kiện tạo đơn Meta | Lượt mua chốt có tạo đơn trong Messenger |
| --- | ---: | ---: | ---: | ---: |
| Đỏ–đen | 614.192đ | 72 | 8 | 5 |
| Xanh nhạt–chanh | 608.798đ | 59 | 6 | 4 |
| Xanh dương–bạc | 590.744đ | 61 | 11 | 7 |
| Trắng–vàng | 608.908đ | 68 | 7 | 5 |
| Toàn camp | 2.422.642đ | 260 | 32 | 21 |

Phân bổ trong từng nhóm, theo thứ tự **chi tiêu / hội thoại Meta / sự
kiện tạo đơn Meta**:

- Đỏ–đen: ảnh cũ 527.516đ / 65 / 8, ảnh mới 86.676đ / 7 / 0.
- Xanh nhạt–chanh: ảnh cũ 575.726đ / 57 / 6, ảnh mới 33.072đ / 2 / 0.
- Xanh dương–bạc: ảnh cũ 537.695đ / 59 / 10, ảnh mới 53.049đ / 2 / 1.
- Trắng–vàng: ảnh cũ 566.943đ / 66 / 7, ảnh mới 41.965đ / 2 / 0.

Ảnh cũ nhận 2.207.880đ và ảnh mới 214.762đ (8,9% tổng chi tiêu).
Meta ghi 31 sự kiện tạo đơn ở ảnh cũ và 1 ở ảnh mới. Nhóm xanh
dương–bạc có chi phí thấp nhất trên lượt mua chốt đối chiếu được
(84.392đ), cả theo chỉ số sự kiện Meta (53.704đ).

Đối chiếu Page `693218564214489`: 252 inbox duy nhất có referral tới
tám ads. Đọc 25 hội thoại ứng viên theo tin thông báo tạo đơn, chuyển
người xử lý hoặc intent đã xác nhận. Trong đó 23 thông báo tạo đơn thuộc
21 lượt mua có khách chốt và có dấu vết tạo đơn. Hai thông báo lặp thuộc
lượt mua đã tính. Số theo nhóm lấy theo quảng cáo dẫn hội thoại, có thể
khác màu khách chọn. Số này là phần nhìn thấy qua nguồn đồng bộ, còn
trạng thái giao và thu tiền chưa đối chiếu. Báo cáo Admin có 33 lượt
intent liên quan và chưa có số đơn đã đối soát theo campaign. Có ít nhất
một hồ sơ SaleNote đã xác minh khớp hội thoại và lượt mua khi rà riêng.

Dũng nhớ giai đoạn chạy ảnh hiệu quả trước đó phân bổ Tiempo
240.000đ/ngày, Messi 120.000đ/ngày và Vapor 120.000đ/ngày, có những ngày
được cỡ chục đơn liên tục. Đây là kết quả theo ghi nhận của Dũng, chưa
đối chiếu lại theo ngày. Dũng muốn xem kết quả hiện tại trước khi điều
chỉnh và lưu ý bài ít được phân phối cần đủ ngân sách để đo hiệu quả.

## Đối soát SaleNote và vận đơn camp ảnh — 04/12/2026

Dũng yêu cầu dùng đơn thực tế qua SaleNote và vận đơn, bỏ chỉ số sự kiện
tạo đơn Meta khi đánh giá. Kỳ từ 10:52:30 ngày 29/11, lúc bật camp ảnh,
tới khoảng 10:32 ngày 04/12, giờ Việt Nam. Đã rà đủ 165 hồ sơ SaleNote,
gồm 158 hồ sơ đóng. Chọn theo thời điểm khách chốt, ghép hồ sơ với
referral Messenger và mã vận đơn đã liên kết. Đã làm mới 33 mã SuperAI
đã biết liên quan đến kỳ rà. Meta chỉ dùng cho chi tiêu và lượt bắt
đầu hội thoại. Chi tiêu chưa gồm thuế, phí thẻ.

| Nguồn quảng cáo ảnh | Tiêu | Hội thoại | Chốt | Hãng đã nhận | Giao xong | Chi phí/đơn đã gửi |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Đỏ trắng móc đen | 615.260đ | 72 | 5 | 5 | 1 | 123.052đ |
| Trắng móc vàng | 609.320đ | 68 | 5 | 5 | 3 | 121.864đ |
| Xanh nhạt móc chanh | 610.041đ | 59 | 4 | 4 | 0 | 152.510đ |
| Xanh dương móc bạc | 591.886đ | 61 | 7 | 6 | 2 | 98.648đ |
| Tổng camp ảnh | 2.426.507đ | 260 | 21 | 20 | 6 | 121.325đ |

Camp ảnh có 12 kiện tiếp tục giao, 2 kiện khách đã yêu cầu hoàn
(màu thực gửi đỏ–đen 1, xanh nhạt–chanh 1) và 1 lượt đã chốt rồi hủy
trước giao. Hai kiện yêu cầu hoàn đều đã bàn giao cho hãng, chưa tính
là giao xong. Đơn giao xong đọc trạng thái hãng, chưa đối chiếu tiền về.
Số lượt chốt quy được camp ảnh theo ngày từ 29/11 đến 04/12 lần lượt là
0, 8, 6, 5, 2, 0. Số đến giữa buổi sáng 04/12 có thể cập nhật tiếp.

Theo màu thực gửi, 20 đơn camp ảnh gồm xanh nhạt–chanh 8, đỏ–đen 6,
trắng–vàng 4, xanh dương–bạc 2. Trong 8 đơn xanh nhạt–chanh, 4 đến từ
ads ảnh cùng màu, 3 từ ảnh xanh dương–bạc, 1 từ ảnh trắng–vàng.

Toàn shop cùng kỳ chốt 31 đơn, gồm 30 Tiempo và 1 Vapor. Đã gửi 29 đơn,
giao xong 12. Chốt/gửi/giao xong theo SKU thực tế: đỏ–đen 10/10/4,
xanh nhạt–chanh 9/9/1, trắng–vàng 6/5/4, xanh dương–bạc 5/4/3,
Vapor 1/1/0. Xanh nhạt–chanh còn thêm 1 kiện thay size thuộc lượt mua
27/11, hãng đã nhận trong kỳ. Tổng thấy 10 kiện xanh nhạt–chanh đã gửi
trong kỳ, trong đó 9 là đơn mới. Không cộng kiện thay size vào đơn mới.

Khi cân nhắc chỉnh ngân sách đợt này, Dũng chọn so chi tiêu với số đơn hãng
đã nhận theo nhóm quảng cáo dẫn khách vào. Chi phí trung bình dùng số
đơn đã gửi làm mẫu số. Chênh lệch trong kỳ: camp ảnh 21 đơn chốt, 20 đã
gửi. Toàn shop 31 đơn chốt, 29 đã gửi. Mười đơn ngoài camp ảnh gồm ba
đơn có nguồn liên quan tới camp video (hai đã gửi) và bảy đơn có referral
từ ads khác (đều đã gửi).

Đối chiếu lại nguồn của bảy đơn ngoài hai camp Tiempo đang chạy: bốn
hội thoại chỉ có ad Tiempo đỏ–đen cũ `120254658415980057`, một chỉ có
ad Tiempo xanh nhạt–chanh cũ `120254658415990057`, một chỉ có ad Tiempo
gom bốn màu `120252988888480732` trên tài khoản phụ, và một có đồng
thời ad xanh nhạt–chanh cũ với Vapor hồng–đen `120252937286000732` trên
tài khoản phụ. Sáu trong bảy có hội thoại từ trước lúc chuyển camp
ảnh. Với đơn còn lại, referral chỉ về ad cũ, còn tin đã đồng bộ bắt
đầu sau lúc chuyển. Hai ad Tiempo cũ dùng cùng post ID như hai ad
ảnh cũ đỏ–đen/xanh nhạt–chanh trong camp 29/11, nhưng ad ID khác.
Chưa có bằng chứng gắn lượt mua nào trong bảy đơn này với ad ID
của camp 29/11 nên không cộng vào chi phí/đơn theo camp.

Meta Insights theo ngày trên cả hai tài khoản xác nhận ngày 30/11 và
01/12 chỉ camp ảnh 29/11 có chi tiêu. Từ 02/12 có thêm camp video.
Ngày chuyển 29/11 còn ghi chi tiêu cho các camp cũ trên tài khoản chính.
Tài khoản phụ không có chi tiêu từ 29/11 đến mốc đọc 04/12.

## Giảm ngân sách camp ảnh xuống 240.000đ/ngày — 04/12/2026

Dũng duyệt và giao áp dụng mức 240.000đ/ngày cho camp ảnh 120254996793030057.
Đã ghi ngân sách từng nhóm trên Meta và đọc lại tại 2026-12-04T10:45:21+07:00, giờ Việt Nam.

- Xanh dương móc bạc · ad set 120254996796320057 · 72.000đ/ngày.
- Đỏ trắng móc đen · ad set 120254996793200057 · 65.000đ/ngày.
- Trắng móc vàng · ad set 120254996798190057 · 55.000đ/ngày.
- Xanh nhạt móc chanh · ad set 120254996795090057 · 48.000đ/ngày.

Tổng đúng 240.000đ/ngày. Cả bốn nhóm ACTIVE, ngân sách đặt riêng từng
nhóm và không có ngày kết thúc. Tên cũ trên Meta vẫn chứa mức 120k.
Đã đọc lại camp video, hai nhóm đang chạy vẫn có tổng 120.000đ/ngày.
Sau khoảng ba ngày, mốc đánh giá là chi phí trên mỗi đơn hãng đã nhận,
đối chiếu số đơn theo nhóm quảng cáo nguồn. Điểm cộng từ ad cũ là giả
định khi chia ngân sách đợt này, không đưa vào số đơn thực tế.

Dũng giao đổi tên để khớp mức mới. Meta đã xác nhận lúc 2026-12-04T10:46:49+07:00:
`YBDS | 2026-11-29 | Messenger Tiempo | 4 mau | 240k/ngay` và
các tên nhóm `MSG | Tiempo | XanhBac | 72k`, `MSG | Tiempo | DoDen | 65k`,
`MSG | Tiempo | TrangVang | 55k`, `MSG | Tiempo | XanhChanh | 48k`.
Đối chiếu lại ngân sách, trạng thái và lịch sau thao tác đổi tên đạt.
