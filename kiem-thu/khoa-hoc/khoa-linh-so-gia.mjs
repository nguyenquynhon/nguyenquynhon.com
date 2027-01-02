// Khóa GIẢ kiểu linh số: có phần thêm (bảng cặp, nhật ký, tình huống, dự án), nhóm học riêng, thang điểm có hệ số. Bảng cặp xếp theo số, không phải bảng thật (kho mã nguồn công khai).
import { khoaGia } from './khoa-gia.mjs';
export function khoaLinhSoGia() {
  const t = khoaGia(), so = [1, 2, 3, 4, 6, 7, 8, 9]; t.course_id = 'SKTT-NLHH-01'; t.formula_catalog = []; t.image_index = []; t.counts.formula_catalog = 0;
  Object.assign(t, { badge: 'Nhãn thử', notice: 'Lưu ý thử.', learner_group: { id: 'nlhh', name: 'Nhóm thử', note: 'Ghi chú thử' }, quiz_bank: { suffix: 'OT', title: 'Ôn thử', categories: [{ id: 'A', name: 'Chủ đề A' }, { id: 'B', name: 'Chủ đề B' }] } });
  t.modules.forEach((m) => m.lessons.forEach((l) => { l.objective = ''; l.minutes = 80; })); t.supplementary_quiz.forEach((q, i) => { q.category_id = i ? 'B' : 'A'; });
  t.extra_sections = [{ id: 'GT', kind: 'gioi-thieu', title: 'Giới thiệu thử', intro: 'Lời thử', items: [{ loi: 'Ý thử' }] },
    { id: 'BC', kind: 'bang-cap', title: 'Bảng thử', intro: '', items: so.map((a) => ({ id: 'N' + a, ten: 'Nhóm ' + a, nhan: 'nhãn', cap: so.map((b) => `${a}${b}`), diem: 'Điểm', can_bang: 'Cân bằng', goi_y: 'Gợi ý' })) },
    { id: 'NK', kind: 'nhat-ky', title: 'Nhật ký thử', intro: '', items: Array.from({ length: 21 }, (_, i) => ({ loi: `Gợi ý ngày ${i + 1}` })) },
    { id: 'TH', kind: 'tinh-huong', title: 'Tình huống thử', intro: '', items: [{ id: 'C1', module: 'THU-M01', tinh_huong: 'Tình huống 1', tieu_chi: 'TIEU-CHI-KIN' }] },
    { id: 'DA', kind: 'du-an', title: 'Dự án thử', intro: 'tình huống 30%', items: [{ loi: 'Việc thử' }] }];
  t.practical_assessment = { proposed_pass_score: 75, items: [{ id: 'TN', criterion: 'Trắc nghiệm', score_max: 24, weight: 1.25 }, { id: 'TH', criterion: 'Tình huống', score_max: 30, weight: 1 }, { id: 'DA', criterion: 'Dự án', score_max: 100, weight: 0.4 }, { id: 'AT', criterion: 'Giữ giới hạn', critical: true, score_max: 1, weight: 0 }] };
  return t;
}
