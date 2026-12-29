// BẢNG QUY TẮC – sửa ở đây, không cần đụng tới phần còn lại của trang.
// Mục ghi (CHỜ DUYỆT) là đề xuất, chưa được Thầy Nhơn xác nhận.
const QUY_TAC = {
  // Bảng 1. Con số của chữ cái (đã bỏ dấu, Đ tính như D)
  chuCai: { 1: 'AJS', 2: 'BKT', 3: 'CLU', 4: 'DMV', 5: 'ENW', 6: 'FOX', 7: 'GPY', 8: 'HQZ', 9: 'IR' },
  nguyenAm: 'AEIOUY',
  soGiuNguyen: [11, 22, 33],

  // Bảng 2. Con số ra ngũ hành (CHỜ DUYỆT; riêng số 4: 'Thổ' hay 'Thủy')
  soRaHanh: { 1: 'Mộc', 2: 'Thổ', 3: 'Kim', 4: 'Thổ', 5: 'Hỏa', 6: 'Thổ', 7: 'Kim', 8: 'Thủy', 9: 'Hỏa', 11: 'Thủy', 22: 'Thổ', 33: 'Hỏa' },

  chiSo: [
    { ma: 'duongDoi', ten: 'Đường đời', nguon: 'từ ngày sinh' },
    { ma: 'linhHon', ten: 'Linh hồn', nguon: 'từ nguyên âm trong tên' },
    { ma: 'nhanCach', ten: 'Nhân cách', nguon: 'từ phụ âm trong tên' },
    { ma: 'dinhMenh', ten: 'Sứ mệnh', nguon: 'từ cả họ và tên' }
  ],

  // Bảng 3. Ba tầng (Thầy chốt 29/12/2026): ngày sinh là tiên thiên, họ tên là hậu thiên, cộng cả bốn chỉ số ra bài học sức khỏe.
  // Khi cộng, 11, 22, 33 giữ nguyên giá trị (CHỜ DUYỆT). Câu hỏi của từng tầng do Claude soạn (CHỜ DUYỆT).
  tang: [
    { ma: 'tienThien', ten: 'Tiên thiên', y: 'Vốn có từ lúc sinh ra, nên giữ gìn từ sớm.', hoi: 'Từ nhỏ, vùng này của bạn thế nào?' },
    { ma: 'hauThien', ten: 'Hậu thiên', y: 'Dễ hao tổn theo cách sống hằng ngày.', hoi: 'Ăn, ngủ, vận động, công việc và cảm xúc đang giúp hay làm mệt vùng này?' },
    { ma: 'baiHoc', ten: 'Bài học', y: 'Vùng ứng với bài học sức khỏe của bạn.', hoi: '' }
  ],
  tuoiNhoNhat: 18, // (CHỜ DUYỆT)

  // Bảng 4. Năm vùng sức khỏe; baiHoc, tuHoi là lời gợi mở cho bài học sức khỏe (Claude soạn, CHỜ DUYỆT)
  hanh: {
    'Mộc': {
      baiHoc: 'Tập mềm lại', tuHoi: 'Điều gì làm tôi bực mà tôi chưa nói ra được cho êm?',
      vung: 'Gan mật, gân cơ, mắt', tang: 'Can, Đởm', phan: 'gân, mắt, hai bên sườn', camXuc: 'giận',
      hoi: ['Cổ vai gáy hay căng', 'Mắt hay mỏi, khô', 'Hay nén giận'],
      quaKhu: 'đau mỏi cổ vai gáy, mỏi mắt hay khó chịu vùng gan mật',
      nam: 'giữ gân cơ mềm mại và cho cơn giận một lối ra',
      kham: ['Vàng da, vàng mắt', 'Đau hạ sườn phải kéo dài', 'Đau đầu dữ dội, đột ngột: gọi 115 ngay']
    },
    'Hỏa': {
      baiHoc: 'Tập lắng xuống', tuHoi: 'Lúc nào trong ngày tôi thật sự được yên?',
      vung: 'Tim mạch, giấc ngủ', tang: 'Tâm, Tiểu trường', phan: 'mạch, lưỡi, giấc ngủ', camXuc: 'hưng phấn, bồn chồn',
      hoi: ['Khó ngủ, ngủ không sâu', 'Hay hồi hộp', 'Hơn một năm chưa đo huyết áp'],
      quaKhu: 'mất ngủ, hồi hộp hay huyết áp bất thường',
      nam: 'giữ giấc ngủ đều và theo dõi huyết áp',
      kham: ['Đau thắt ngực, khó thở, ngất: gọi 115 ngay', 'Méo miệng, yếu nửa người, nói khó: gọi 115 ngay']
    },
    'Thổ': {
      baiHoc: 'Tập bớt lo', tuHoi: 'Tôi đang lo thay cho ai, và ai đang lo cho tôi?',
      vung: 'Dạ dày, tiêu hóa', tang: 'Tỳ, Vị', phan: 'cơ bắp, miệng, đường tiêu hóa', camXuc: 'lo nghĩ',
      hoi: ['Ăn xong hay đầy bụng', 'Hay ợ nóng', 'Ăn uống thất thường'],
      quaKhu: 'đầy bụng, ợ nóng hay đau dạ dày',
      nam: 'ăn đúng bữa, nhai kỹ và bớt lo nghĩ khi ăn',
      kham: ['Phân đen hoặc có máu, nôn ra máu: đi cấp cứu ngay', 'Nuốt nghẹn', 'Sụt cân không rõ lý do']
    },
    'Kim': {
      baiHoc: 'Tập buông', tuHoi: 'Nỗi buồn nào tôi còn giữ trong lòng?',
      vung: 'Hô hấp, da, đại tràng', tang: 'Phế, Đại trường', phan: 'mũi, họng, da', camXuc: 'buồn',
      hoi: ['Ho, nghẹt mũi khi trở trời', 'Leo cầu thang bị hụt hơi', 'Đại tiện không đều'],
      quaKhu: 'ho, viêm mũi họng hay rối loạn đại tiện',
      nam: 'tập thở mỗi ngày và giữ ấm mũi họng',
      kham: ['Ho trên hai tuần, ho ra máu', 'Khó thở tăng dần', 'Thói quen đại tiện thay đổi kéo dài']
    },
    'Thủy': {
      baiHoc: 'Tập nghỉ và vững lòng', tuHoi: 'Tôi đang sợ điều gì, và đã bao lâu tôi chưa nghỉ đủ?',
      vung: 'Thận, tiết niệu, xương khớp', tang: 'Thận, Bàng quang', phan: 'xương, lưng gối, tai, tóc', camXuc: 'sợ',
      hoi: ['Lưng gối hay mỏi', 'Đêm dậy tiểu nhiều lần', 'Tay chân hay lạnh'],
      quaKhu: 'đau mỏi lưng gối hay khó chịu khi đi tiểu',
      nam: 'giữ ấm lưng gối và nghỉ ngơi cho đủ',
      kham: ['Tiểu ra máu', 'Phù chân, phù mặt', 'Đau lưng kèm sốt, hoặc yếu, tê chân: đi khám ngay']
    }
  },

  // Bảng 5, 6. Giai đoạn đời: [từ tuổi, theo Tố Vấn, điều nên lưu tâm]
  giaiDoan: {
    nu: [
      [7, 'Thận khí thịnh', 'ăn đủ, ngủ đủ, theo dõi chu kỳ'],
      [21, 'Thận khí đầy, gân cốt mạnh nhất vào khoảng 28 tuổi', 'giữ nền vận động, chăm sóc thai sản'],
      [35, 'mạch Dương minh bắt đầu suy', 'tiêu hóa, giấc ngủ, cổ tử cung'],
      [42, 'ba kinh dương suy, tóc bắt đầu bạc', 'huyết áp, đường huyết, tuyến vú'],
      [49, 'thiên quý kiệt, mãn kinh', 'xương khớp, tim mạch, giấc ngủ, tuyến vú, đại trực tràng']
    ],
    nam: [
      [8, 'Thận khí thực', 'ăn đủ, ngủ đủ, vận động'],
      [24, 'Thận khí đầy, gân cốt mạnh nhất vào khoảng 32 tuổi', 'rượu bia, thuốc lá, cân nặng'],
      [40, 'Thận khí bắt đầu suy', 'huyết áp, đường huyết, phổi nếu hút thuốc'],
      [48, 'dương khí suy, tóc bạc', 'tim mạch, đại trực tràng, tuyến tiền liệt'],
      [56, 'Can khí suy, gân cơ kém linh hoạt', 'gân khớp, thăng bằng, tim mạch'],
      [64, 'răng và tóc rụng', 'phòng té ngã, dinh dưỡng, trí nhớ']
    ]
  },

  // Bảng 7. Mốc sàng lọc: [nội dung, từ tuổi, đến tuổi, giới]
  sangLoc: [
    ['Đái tháo đường típ 2', 45, 200, ''],
    ['Bệnh phổi tắc nghẽn mạn tính', 40, 200, ''],
    ['Ung thư vú', 40, 70, 'nu'],
    ['Ung thư cổ tử cung', 30, 49, 'nu'],
    ['Ung thư khoang miệng', 46, 200, 'nam'],
    ['Ung thư đại trực tràng', 50, 200, ''],
    ['Ung thư tuyến tiền liệt', 50, 69, 'nam'],
    ['Trầm cảm, lo âu, rối loạn do rượu', 18, 200, '']
  ]
};
if (typeof module !== 'undefined') module.exports = QUY_TAC;
