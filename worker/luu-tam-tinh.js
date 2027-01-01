// GIỮ KÍN (Thầy dặn 30/12/2026): cách tính của trang Giải Mã Bản Đồ Sức Khỏe chỉ chạy trên máy chủ.
// Không chép tệp này, các bảng số hay phép tính vào site/ (thư mục ai cũng tải được), không trả tổng thô hay các bước tính về trang.
import { NOI_DUNG as N } from './luu-tam-noi-dung.js';

// BẢNG QUY TẮC – sửa ở đây, không cần đụng tới phần còn lại của trang.
// Mục ghi (CHỜ DUYỆT) là đề xuất, chưa được Thầy Nhơn xác nhận.
export const QUY_TAC = {
  // Bảng 1. Con số của chữ cái (đã bỏ dấu, Đ tính như D)
  chuCai: { 1: 'AJS', 2: 'BKT', 3: 'CLU', 4: 'DMV', 5: 'ENW', 6: 'FOX', 7: 'GPY', 8: 'HQZ', 9: 'IR' },
  nguyenAm: 'AEIOUY',
  soGiuNguyen: [11, 22, 33],

  // Bảng 2. Con số ra ngũ hành (Thầy chốt 29/12/2026, theo các ca mẫu)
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

// PHẦN TÍNH
export function taoMayTinh(Q) {
  const soCua = {};
  for (const [so, chu] of Object.entries(Q.chuCai)) for (const c of chu) soCua[c] = +so;
  const chuan = s => s.normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/đ/gi, 'D').toUpperCase().replace(/[^A-Z]/g, '');
  // Chữ "Thích", "Thích Nữ" đứng đầu pháp danh không tính (Thầy chốt 30/12/2026)
  const boThich = s => s.normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/^\s*thich(\s+nu)?(?=\s|$)/i, '');
  const congSo = n => [...String(n)].reduce((t, c) => t + +c, 0);
  const rut = (n, giu = Q.soGiuNguyen) => { while (n > 9 && !giu.includes(n)) n = congSo(n); return n; };

  // ten + phapDanh được cộng chung; nay = {d, m, y} là ngày xem
  function tinh({ ten, phapDanh = '', d, m, y, gioi }, nay) {
    const chu = [...chuan(ten + boThich(phapDanh))].map(c => ({ c, so: soCua[c], na: Q.nguyenAm.includes(c) }));
    const tong = loc => chu.filter(loc).reduce((t, x) => t + x.so, 0);
    const tho = {
      duongDoi: congSo(`${d}${m}${y}`),
      linhHon: tong(x => x.na), nhanCach: tong(x => !x.na), dinhMenh: tong(() => true)
    };
    const chiSo = Q.chiSo.map(k => { const so = rut(tho[k.ma]); return { ...k, tho: tho[k.ma], so, hanh: Q.soRaHanh[so] }; });
    const lay = ma => chiSo.find(k => k.ma === ma).so, tongBon = chiSo.reduce((t, k) => t + k.so, 0);
    const soTang = { tienThien: lay('duongDoi'), hauThien: lay('dinhMenh'), baiHoc: rut(tongBon) };
    const tang = Q.tang.map(t => ({ ...t, so: soTang[t.ma], hanh: Q.soRaHanh[soTang[t.ma]] }));
    const vung = [...new Set(tang.map(t => t.hanh))]; // tầng trùng hành thì gộp, đọc một lần
    const tuoi = nay.y - y - (nay.m < m || (nay.m === m && nay.d < d) ? 1 : 0);
    const gd = Q.giaiDoan[gioi];
    let i = gd.findIndex((g, j) => tuoi >= g[0] && (!gd[j + 1] || tuoi < gd[j + 1][0]));
    const soNam = rut(congSo(`${d}${m}${nay.y}`), []);
    return {
      chu, chiSo, tongBon, tang, vung, tuoi,
      mocQua: gd.slice(0, i + 1).map(g => ({ tuoi: g[0], nam: y + g[0] })),
      moc: gd[i], mocToi: gd[i + 1] && { tuoi: gd[i + 1][0], nam: y + gd[i + 1][0], y: gd[i + 1][2] },
      nam: { y: nay.y, so: soNam, hanh: Q.soRaHanh[soNam] },
      sangLoc: Q.sangLoc.filter(s => tuoi >= s[1] && tuoi <= s[2] && (!s[3] || s[3] === gioi)).map(s => s[0])
    };
  }
  return { tinh, chuan };
}

const may = taoMayTinh(QUY_TAC);
const SU_MENH = (ma) => (ma === 'dinhMenh' ? 'suMenh' : ma);

// Trả về đúng phần của người xem: con số, vùng nên lưu tâm và lời giải ứng với các con số ấy.
export function giaiMa(v, nay) {
  if (!may.chuan(v.ten)) return null;
  const k = may.tinh(v, nay), nam5 = {};
  for (const x of [...k.chiSo, k.tang[2]]) nam5[SU_MENH(x.ma)] = { so: x.so, hanh: x.hanh || '', noi: N.chiSo[SU_MENH(x.ma)][x.so] || null };
  const nam = [k.nam, ...(nay.m === 12 ? [may.tinh(v, { ...nay, y: nay.y + 1 }).nam] : [])].map((n) => ({ ...n, noi: N.namNay[n.so] }));
  const lay = (o) => Object.fromEntries(k.vung.map((h) => [h, o[h]])), { noiBat, ...danhGia } = N.danhGia;
  return {
    nam5, nam, tuoi: k.tuoi, moc: k.moc, mocToi: k.mocToi || null, sangLoc: k.sangLoc, vung: k.vung,
    tang: k.tang.map((x) => ({ ma: x.ma, ten: x.ten, hanh: x.hanh })), hanh: lay(QUY_TAC.hanh),
    tienThien: N.tienThien[k.tang[0].hanh], hauThien: N.hauThien[k.tang[1].hanh],
    danhGia: { ...danhGia, noiBat: lay(noiBat) }, goiY: lay(N.goiY), viec: lay(N.viecHomNay), lichNgay: N.lichNgay || null
  };
}
