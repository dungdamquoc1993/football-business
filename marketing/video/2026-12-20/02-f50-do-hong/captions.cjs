const cues = [
  [0, 'Anh em nào đá|<b>tiền vệ cánh</b>'],
  [40, 'hay quen với|lối chơi <b>tốc độ</b>'],
  [78, 'thì đừng bỏ qua đôi'],
  [110, '<small>WINBRO TF &nbsp; / &nbsp; ĐỎ HỒNG</small><strong>F50 <b>HYPERFAST</b></strong>', 'name'],
  [159, 'Phần <b>gót giày</b>|được may chắc chắn'],
  [199, 'và bên trong có|một <b>lớp mút</b>'],
  [240, 'Phần <b>đế cao su</b>'],
  [265, '<b>Đàn hồi tốt</b>'],
  [290, 'Vô cùng <b>dẻo dai</b>'],
  [321, 'Và đặc biệt đối với|phối màu <b>đỏ</b> này'],
  [376, 'thì khi <b>lên chân</b>'],
  [404, 'nó rất là <b>ấn tượng</b>|anh em nhá!'],
  [445, ''],
  [450, 'Anh em hãy ấn ngay|vào phần <b>giỏ hàng</b>'],
  [496, 'để đặt đôi <b>F50</b>|<b>Hyperfast</b> này nhá!'],
  [559, ''],
];
require('../studio/captions.cjs')(cues, '#ffcb52').catch(e=>{console.error(e);process.exitCode=1});
