const cues = [
  [0, 'Giới thiệu với anh em|một <b>mẫu giày mới</b>'],
  [55, '<small>XSTARS &nbsp; / &nbsp; 19 TF</small><strong>NEMEZIZ <b>MESSI</b></strong>', 'name'],
  [91, 'với <b>phối màu bạc</b>'],
  [117, 'vô cùng <b>ấn tượng</b>|này anh em nhá!'],
  [150, 'Phần da <b>microfiber</b>|cao cấp'],
  [197, '<b>Siêu mềm</b> và ôm chân'],
  [249, 'Bộ <b>đế cao su</b>|đàn hồi tốt'],
  [297, 'kết hợp với <b>dàn đinh dăm</b>'],
  [338, 'được <b>phân bổ đều</b>'],
  [370, ''],
  [383, 'Anh em nhanh tay|nhấn ngay vào <b>giỏ hàng</b>'],
  [430, 'để đặt đôi|<b>Nemeziz Messi</b> này'],
  [468, 'anh em nhá!'],
  [492, ''],
];
require('../studio/captions.cjs')(cues, '#7eeaff').catch(e=>{console.error(e);process.exitCode=1});
