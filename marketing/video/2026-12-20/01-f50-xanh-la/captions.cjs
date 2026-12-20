const cues = [
  [0, 'Anh em nào mà|<b>chạy cánh</b>'],
  [36, 'hay là quen với cả|lối chơi <b>tốc độ</b>'],
  [81, 'thì nhất định là|phải có một đôi'],
  [118, '<small>WINBRO &nbsp; / &nbsp; TF</small><strong>F50 <b>HYPERFAST</b></strong>', 'name'],
  [175, 'Phần upper'],
  [196, '<b>Siêu mềm</b> và ôm chân'],
  [236, 'Phần đế cao su'],
  [260, '<b>Đàn hồi tốt</b>'],
  [290, 'Vô cùng <b>dẻo dai</b>'],
  [325, 'Nhìn chung là lên chân'],
  [361, 'rất <b>ấn tượng</b> anh em nhá!'],
  [406, ''],
  [411, 'Anh em ấn ngay|vào phần <b>giỏ hàng</b>'],
  [454, 'để đặt đôi <b>F50</b>|<b>Hyperfast</b> này nhá!'],
  [520, ''],
];
require('../studio/captions.cjs')(cues, '#d2ff44').catch(e=>{console.error(e);process.exitCode=1});
