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
    { ma: 'duongDoi', ten: 'Đường đời' },
    { ma: 'linhHon', ten: 'Linh hồn' },
    { ma: 'nhanCach', ten: 'Nhân cách' },
    { ma: 'dinhMenh', ten: 'Sứ mệnh' }
  ],

  // Bảng 3. Ba tầng (Thầy chốt 29/12/2026): ngày sinh là tiên thiên, họ tên là hậu thiên, cộng cả bốn chỉ số ra bài học sức khỏe.
  // Khi cộng, 11, 22, 33 giữ nguyên giá trị (CHỜ DUYỆT).
  tang: [
    { ma: 'tienThien', ten: 'Tiên thiên' },
    { ma: 'hauThien', ten: 'Hậu thiên' },
    { ma: 'baiHoc', ten: 'Bài học' }
  ],
  tuoiNhoNhat: 18, // (CHỜ DUYỆT)

  // Bảng 4. Năm vùng sức khỏe. Lời giải, câu hỏi, gợi ý: noi-dung/luu-tam.json
  hanh: {
    'Mộc': {
      vung: 'Gan mật, gân cơ, mắt', tang: 'Can, Đởm'
    },
    'Hỏa': {
      vung: 'Tim mạch, giấc ngủ', tang: 'Tâm, Tiểu trường'
    },
    'Thổ': {
      vung: 'Dạ dày, tiêu hóa', tang: 'Tỳ, Vị'
    },
    'Kim': {
      vung: 'Hô hấp, da, đại tràng', tang: 'Phế, Đại trường'
    },
    'Thủy': {
      vung: 'Thận, tiết niệu, xương khớp', tang: 'Thận, Bàng quang'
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
