/* App thử "Giải Mã Sức Khỏe Tỉnh Thức" (Thầy Nhơn giao 01/01/2027). Ghi chép chỉ nằm trên máy này (localStorage 'app-tt').
   Mỗi màn một địa chỉ # để nút Quay lại của điện thoại chạy đúng. */
(() => {
  const D = __DU_LIEU__;
  const $ = (s, g = document) => g.querySelector(s), man = $('#man'), lop = $('#lop'), thanh = $('#thanh');
  const esc = (s) => String(s ?? '').replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' })[c]);
  const KHOA = 'app-tt', G = '/assets/img/', H = (t) => `${G}hinh/${t}.svg`, B3 = (t) => `${G}hinh3d/${t}.webp`;
  // Hình dùng trong app, liệt kê đủ đường dẫn để app giữ sẵn khi mất mạng:
  const HINH = { khien: '/assets/img/hinh/khien.svg', dongho: '/assets/img/hinh3d/dongho.webp', chuong: '/assets/img/hinh3d/chuong.webp', dt: '/assets/img/app/dien-thoai.svg', but: '/assets/img/hinh3d/but.webp', canhbao: '/assets/img/hinh3d/canhbao.webp',
    lich: '/assets/img/hinh3d/lich.webp', sen: '/assets/img/hinh3d/sen.webp', nang: '/assets/img/hinh3d/nang.webp', trang: '/assets/img/hinh3d/trang.webp', la: '/assets/img/hinh3d/cay.webp', may: '/assets/img/hinh3d/may.webp', tim: '/assets/img/hinh3d/tim.webp',
    kham: '/assets/img/hinh3d/bvien.webp', sach: '/assets/img/hinh3d/sach.webp', noi: '/assets/img/hinh3d/noi.webp', gio: '/assets/img/hinh3d/gio.webp', thien: '/assets/img/hinh3d/thien.webp', tap: '/assets/img/hinh/vung-tay.svg', amduong: '/assets/img/app/thai-cuc.svg', bando: '/assets/img/hinh/ban-do.svg', goi: '/assets/img/hinh/goi.svg', lk: '/assets/img/hinh/noi-chuyen.svg', nui: '/assets/img/hinh3d/nui.webp', gan: '/assets/img/hinh3d/gan.webp', hat: '/assets/img/app/chuoi-hat.svg' };
  const im = (u, r, alt = '') => `<img src="${u}" alt="${alt}" width="${r}" height="${r}">`;

  /* ---- Kho trên máy ---- */
  let kho = {};
  try { kho = JSON.parse(localStorage.getItem(KHOA)) || {}; } catch { /* máy chặn lưu: vẫn dùng được, không nhớ */ }
  kho.ngay ||= {};
  const luu = () => { try { localStorage.setItem(KHOA, JSON.stringify(kho)); return true; } catch { return false; } };
  const ma = (d = new Date()) => `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, '0')}-${String(d.getDate()).padStart(2, '0')}`;
  const lui = (n) => { const d = new Date(); d.setHours(12, 0, 0, 0); d.setDate(d.getDate() - n); return d; };
  const nay = () => (kho.ngay[ma()] ||= { lam: [] });
  const coTap = (k) => !!(kho.ngay[k] && kho.ngay[k].lam.length);
  const bai = (id) => D.bai.find((b) => b.id === id);
  const THU = ['Chủ nhật', 'Thứ hai', 'Thứ ba', 'Thứ tư', 'Thứ năm', 'Thứ sáu', 'Thứ bảy'];
  const doiNgay = (k) => { const [y, m, d] = k.split('-').map(Number), t = new Date(y, m - 1, d); return `${THU[t.getDay()]}, ${d}/${m}`; };
  const rong = () => matchMedia('(min-width:800px)').matches;
  const veWeb = () => (caiRoi() || rong() ? '' : '<a class="ve-web" href="/">‹ Trang web</a>');
  const caiRoi = () => matchMedia('(display-mode: standalone)').matches || navigator.standalone === true;
  const ua = navigator.userAgent, ios = /iPhone|iPad|iPod/.test(ua) || (/Macintosh/.test(ua) && navigator.maxTouchPoints > 1), trongMang = /Zalo|FBAN|FBAV|FB_IAB|Instagram|TikTok|musical_ly/i.test(ua);
  let moiCai = null;
  addEventListener('beforeinstallprompt', (e) => { e.preventDefault(); moiCai = e; if (/^#(cai)?$/.test(location.hash)) ve(); });
  addEventListener('appinstalled', () => { moiCai = null; if (location.hash === '#cai') ve(); });

  const thongBao = (t) => { let b = $('.bao'); if (b) b.remove(); b = document.createElement('div'); b.className = 'bao'; b.setAttribute('role', 'status'); b.textContent = t; document.body.append(b); setTimeout(() => b.remove(), 3200); };
  const chep = async (t) => { try { await navigator.clipboard.writeText(t); return true; } catch { const o = document.createElement('textarea'); o.value = t; document.body.append(o); o.select(); const r = document.execCommand('copy'); o.remove(); return r; } };

  /* ---- Thanh dưới ---- */
  const N = (d) => `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${d}</svg>`;
  const MUC = [['hom-nay', 'Hôm nay', N('<circle cx="12" cy="12" r="4.2"/><path d="M12 2.500v2.300M12 19.200v2.300M2.500 12h2.300M19.200 12h2.300M5.300 5.300l1.600 1.600M17.100 17.100l1.600 1.600M5.300 18.700l1.600-1.600M17.100 6.900l1.600-1.600"/>')],
    ['tap', 'Tu tập', N('<circle cx="12" cy="5" r="2.300"/><path d="M12 8v6M12 9.500 5.500 13M12 9.500l6.500 3.500M12 14c-3 .3-6.500 2-7.500 5.500h15c-1-3.500-4.500-5.200-7.500-5.500z"/>')],
    ['ngoi', 'Ngồi yên', N('<path d="M12 4c2.800 3.300 2.800 8.800 0 13-2.800-4.200-2.800-9.700 0-13zM5 8.500c3.300.8 5.800 4.300 7 8.500-4.300.4-7.500-3.600-7-8.500zM19 8.500c-3.300.8-5.800 4.300-7 8.500 4.300.4 7.500-3.600 7-8.500zM5 20.500h14"/>')],
    ['so-tay', 'Hành trình', N('<path d="M6 3.500h11a1.500 1.500 0 0 1 1.500 1.500v14a1.500 1.500 0 0 1-1.500 1.500H6zM6 3.500v17M9.500 8.500h5.500M9.500 12h5.500"/>')],
    ['thay', 'Thầy Nhơn', N('<path d="M4 5.500h16v11H11l-4.500 3.500v-3.500H4zM8.500 9.500h7M8.500 12.700h4.500"/>')]];
  const veThanh = (k) => { thanh.innerHTML = MUC.map(([m, t, i]) => `<a href="#${m}"${m === 'ngoi' ? ' class="giua-t"' : ''}${m === k ? ' aria-current="page"' : ''}>${i}<span>${t}</span></a>`).join(''); };
  const dau = (t, ve, phu = '') => `<header class="dau">${ve ? `<a class="ve" href="#${ve}" aria-label="Quay lại">‹</a>` : ''}<h1>${t}</h1>${phu ? `<p>${phu}</p>` : ''}</header>`;
  const hang = (ds) => `<ul class="hang">${ds.map(([h, t, m, u, ngoai]) => `<li><a href="${u}"${ngoai ? ' target="_blank" rel="noopener"' : ''}>${im(h, 48)}<span><b>${t}</b>${m ? `<small>${m}</small>` : ''}</span><i>›</i></a></li>`).join('')}</ul>`;
  const AN = '<p class="an">Không thay thế khám và điều trị. Nguy cấp: gọi <a href="tel:115">115</a>.</p>';

  /* ---- Màn chào, cài app ---- */
  const chao = () => `<section class="chao">${veWeb()}<img src="/assets/logo-nyd-320.png" alt="Thầy Nhơn · Nhân Y Đạo" width="132" height="132">
    <h1>Mỗi ngày tu tập, <br>tự chăm thân tâm</h1><ul><li>${im(HINH.tap, 44)}<span>Năm việc mỗi ngày, <b>làm theo từng bước</b></span></li><li>${im(HINH.thien, 44)}<span>Ngồi yên, <b>có chuông và nhạc nhẹ</b></span></li><li>${im(HINH.khien, 44)}<span>Ghi chép <b>chỉ nằm trên máy bạn</b></span></li></ul>
    <p class="an">App không khám bệnh, không thay thuốc đang dùng. Nguy cấp: gọi <a href="tel:115">115</a>.</p><button class="nut" data-vao>${caiRoi() ? 'Bắt đầu' : 'Dùng ngay, không cần cài'}</button></section>`;
  const buoc = (ds) => `<ol class="buoc">${ds.map((x) => `<li>${x}</li>`).join('')}</ol>`;
  const CHIA = '<svg class="ky" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-label="biểu tượng ô vuông có mũi tên lên"><path d="M8 9H5.500v12h13V9H16M12 15V3M8.500 6.500 12 3l3.500 3.500"/></svg>';
  const cai = () => {
    let r;
    if (caiRoi()) r = `<div class="the giua">${im(HINH.dt, 84)}<h2>App đã ở trên màn hình chính</h2><p>Lần sau bạn chạm biểu tượng bông sen “Tỉnh Thức” để mở.</p></div>`;
    else if (trongMang) r = `<div class="the">${im(HINH.canhbao, 56)}<h2>Bạn đang mở trong Zalo hoặc Facebook</h2><p>Ở đây chưa cài được. Mở bằng trình duyệt trước:</p>${buoc(['Chạm nút <b>ba chấm</b> ở góc màn hình.', `Chọn <b>Mở bằng trình duyệt</b>${ios ? ' (Safari)' : ' (Chrome)'}.`, 'Làm tiếp theo lời chỉ ở trang ấy.'])}<button class="nut vien" data-chep-link>Hoặc chép địa chỉ app</button></div>`;
    else if (moiCai) r = `<div class="the giua">${im(HINH.dt, 84)}<h2>Cài app vào điện thoại</h2><p>Nhẹ máy, không tốn phí, mở được cả khi mất mạng.</p><button class="nut" data-cai>Cài app</button></div>`;
    else if (ios) r = `<div class="the"><h2>Trên iPhone, mở bằng Safari</h2>${buoc([`Chạm nút <b>Chia sẻ</b> ${CHIA}. Không thấy thì chạm nút ba chấm trước.`, 'Kéo xuống, chọn <b>Thêm vào MH chính</b>.', 'Chạm <b>Thêm</b> ở góc trên.'])}<p>Cài xong, hãy mở app từ màn hình chính rồi mới bắt đầu ghi chép.</p></div>`;
    else r = `<div class="the"><h2>Trên điện thoại Android, mở bằng Chrome</h2>${buoc(['Chạm nút <b>ba chấm</b> ở góc trên.', 'Chọn <b>Thêm vào màn hình chính</b> hoặc <b>Cài đặt ứng dụng</b>.', 'Chạm <b>Cài đặt</b>.'])}<p>Cài xong, mở app từ màn hình chính.</p></div>`;
    return dau('Đưa app ra màn hình', kho.xem ? 'thay' : '') + `<div class="ruot">${r}<a class="nut${caiRoi() ? '' : ' vien'}" href="#hom-nay">${caiRoi() ? 'Vào app' : kho.xem ? 'Để sau' : 'Dùng thử ngay, cài sau'}</a></div>`;
  };

  /* ---- Hôm nay ---- */
  const buoi = () => { const g = new Date().getHours(); return g >= 3 && g < 11 ? 'sang' : g < 18 && g >= 11 ? 'ngay' : 'toi'; };
  const KHOANG = [['sang', 'Sáng', 'nang'], ['ngay', 'Trong ngày', 'la'], ['toi', 'Tối', 'trang']];
  const CHINH = { sang: 'chin-dong-tac', ngay: 'quan-sat-tho', toi: 'buoi-toi' };
  const LONG = [['an', 'An', 'nang'], ['vua', 'Vừa vừa', 'may'], ['met', 'Mệt', 'trang']];
  /* Lịch âm Việt Nam (múi giờ +7), tính theo điểm sóc và trung khí */
  const AL = (() => {
    const P = Math.PI / 180, J = (d, m, y) => { const a = Math.floor((14 - m) / 12), Y = y + 4800 - a, M = m + 12 * a - 3; return d + Math.floor((153 * M + 2) / 5) + 365 * Y + Math.floor(Y / 4) - Math.floor(Y / 100) + Math.floor(Y / 400) - 32045; };
    const soc = (k) => { const T = k / 1236.85, S = (x) => Math.sin(x * P), M = 359.2242 + 29.10535608 * k - 3.33e-5 * T * T, N2 = 306.0253 + 385.81691806 * k + 0.0107306 * T * T, F = 21.2964 + 390.67050646 * k - 0.0016528 * T * T;
      const jd = 2415020.75933 + 29.53058868 * k + 1.178e-4 * T * T + 3.3e-4 * S(166.56 + 132.87 * T) + (0.1734 - 3.93e-4 * T) * S(M) + 0.0021 * S(2 * M) - 0.4068 * S(N2) + 0.0161 * S(2 * N2) - 4e-4 * S(3 * N2) + 0.0104 * S(2 * F) - 0.0051 * S(M + N2) - 0.0074 * S(M - N2) + 4e-4 * S(2 * F + M) - 4e-4 * S(2 * F - M) - 6e-4 * S(2 * F + N2) + 0.001 * S(2 * F - N2) + 5e-4 * S(2 * N2 + M);
      return Math.floor(jd - (8.37e-4 * T + 2.65e-4 * T * T - 1.5e-4) + 0.5 + 7 / 24); };
    const cung = (n) => { const T = (n - 0.5 - 7 / 24 - 2451545) / 36525, M = (357.5291 + 35999.0503 * T) * P, L = 280.46645 + 36000.76983 * T + 1.9146 * Math.sin(M) + 0.019993 * Math.sin(2 * M) + 2.9e-4 * Math.sin(3 * M); return Math.floor((((L % 360) + 360) % 360) / 30); };
    const thang11 = (y) => { const k = Math.floor((J(31, 12, y) - 2415021) / 29.530588853), n = soc(k); return cung(n) >= 9 ? soc(k - 1) : n; };
    return (t) => { const n = J(t.getDate(), t.getMonth() + 1, t.getFullYear()), y = t.getFullYear(); let k = Math.floor((n - 2415021.076998695) / 29.530588853), d1 = soc(k + 1); if (d1 > n) d1 = soc(k);
      let a11 = thang11(y), b11 = a11; if (a11 >= d1) a11 = thang11(y - 1); else b11 = thang11(y + 1);
      const lech = Math.floor((d1 - a11) / 29); let th = lech + 11, nhuan = false;
      if (b11 - a11 > 365) { const K = Math.floor((a11 - 2415021.076998695) / 29.530588853 + 0.5); let i = 1, c = cung(soc(K + 1)), tr; do { tr = c; i++; c = cung(soc(K + i)); } while (c !== tr && i < 14); const nh = i - 1; if (lech >= nh) { th = lech + 10; nhuan = lech === nh; } }
      if (th > 12) th -= 12; return { d: n - d1 + 1, m: th, nhuan }; };
  })();
  const chuAL = (t) => { const a = AL(t); return `${a.d === 15 ? 'Rằm' : a.d <= 10 ? `Mùng ${a.d}` : a.d} tháng ${a.m === 1 ? 'Giêng' : a.m === 12 ? 'Chạp' : a.m}${a.nhuan ? ' nhuận' : ''} âm lịch`; };
  /* Năm cánh sen = năm trụ cột; tập trụ cột nào thì cánh ấy nở trong ngày */
  const truCua = (x) => x.t || (bai(x.b) || {}).tru;
  const noTru = (t, k = ma()) => !!(kho.ngay[k] && kho.ngay[k].lam.some((x) => truCua(x) === t));
  const tru = (id) => D.tru.find((t) => t.id === id);
  const hoaSen = () => `<svg class="hoasen" viewBox="0 34 360 192" role="group" aria-label="Năm việc hôm nay">${[0, 4, 1, 3, 2].map((i) => { const t = D.tru[i], g = -76 + 38 * i, co = noTru(t.id), r = 139, x = 180 + Math.sin(g * P180) * (r + (i % 4 ? 12 : 0)), y = 206 - Math.cos(g * P180) * r; return `<a href="#tru/${t.id}" class="canh${co ? ' no' : ''}" aria-label="${t.ngan}${co ? ', đã tập hôm nay' : ''}"><path d="M0 0C-44-30-42-82 0-122 42-82 44-30 0 0z" transform="translate(180 210) rotate(${g})"/>${co ? `<path class="tich-c" d="M-9 0l6 7L10-7" transform="translate(${180 + Math.sin(g * P180) * 74} ${210 - Math.cos(g * P180) * 74})"/>` : ''}<text x="${[44, x, 180, x, 314][i]}" y="${[160, y - 4, y - 2, y - 4, 160][i]}" text-anchor="middle">${t.ngan}</text></a>`; }).join('')}<circle class="nhuy" cx="180" cy="208" r="15"/></svg>`;
  const P180 = Math.PI / 180;
  const LOINHAC = D.tru.flatMap((t) => t.ba), SANG_TOI = () => (buoi() === 'sang' ? 'chin-dong-tac' : 'buoi-toi');
  const CHINHTRU = { 'hoi-tho': () => 'quan-sat-tho', 'van-dong': () => 'NS-001', 'an-uong': () => 'bua-an', 'duong-sinh': SANG_TOI, 'tam-hon': () => 'biet-on' };
  const goiYBai = () => { const c = CHINH[buoi()]; if (!noTru(bai(c).tru)) return bai(c); const t = ['hoi-tho', 'van-dong', 'an-uong', 'tam-hon', 'duong-sinh'].find((x) => !noTru(x)); return t ? bai(CHINHTRU[t]()) : null; };
  const CU = [['chuong', 'Chuông', 'chuong'], ['hat', 'Chuỗi hạt', 'hat'], ['ban-do', 'Hiểu mình', 'sen'], ['nhac', 'Nhắc giờ', 'dongho']];
  const tuan = () => { const k = Object.keys(kho.ngay).sort()[0] || ma(), [y, m, d] = k.split('-').map(Number), t = new Date(); return Math.max(0, Math.floor((new Date(t.getFullYear(), t.getMonth(), t.getDate(), 12) - new Date(y, m - 1, d, 12)) / 864e5 / 7)); };
  const homNay = () => {
    const b = buoi(), c = goiYBai(), d = new Date(), al = AL(d), so = D.tru.filter((t) => noTru(t.id)).length, ngayThu = Math.floor(new Date(d.getFullYear(), d.getMonth(), d.getDate(), 12) / 864e5);
    const loi = { sang: 'Chào buổi sáng', ngay: 'Chào bạn', toi: 'Chào buổi tối' }[b];
    return `<div class="bia bia--${b}">${veWeb()}<p>${THU[d.getDay()]}, ${d.getDate()}/${d.getMonth() + 1} <br>${chuAL(d)}</p><h1>${loi}</h1></div><div class="ruot">
      <section class="the senngay"><h2>${so === 5 ? 'Hôm nay sen đã nở trọn' : so ? `Hôm nay sen nở ${so} cánh` : 'Hôm nay, chạm một cánh sen'}</h2>${hoaSen()}</section>
      ${c ? `<a class="chinh" href="#tap/${c.id}"><span><small>${so ? 'Việc tiếp theo' : 'Bắt đầu từ đây'}</small><b>${c.ten}</b><em>${c.phut}</em></span><i>Tập</i></a>` : '<p class="du">Đủ năm việc rồi. Bạn nghỉ ngơi cho thảnh thơi nhé.</p>'}
      <ul class="cu">${CU.map(([u, t, h]) => `<li><a href="#${u}">${im(HINH[h], 44)}<b>${t}</b></a></li>`).join('')}</ul>
      <figure class="loinhac"><figcaption>${al.d === 15 || al.d === 1 ? `Hôm nay ${al.d === 1 ? 'mùng một' : 'rằm'}, ngồi yên lâu thêm một chút` : 'Lời nhắc hôm nay'}</figcaption><blockquote>${LOINHAC[ngayThu % LOINHAC.length]}</blockquote></figure>
      ${caiRoi() || rong() ? '' : `<a class="nhac-cai" href="#cai">${im(HINH.dt, 34)}<span>Đưa app ra màn hình chính</span><i>›</i></a>`}${AN}</div>`;
  };

  /* ---- Tu tập ---- */
  let xemTheo = 'tru';
  const theBai = (b) => `<li><a href="#tap/${b.id}"><span class="khung">${im(b.anh, 84)}</span><b>${b.ten}</b><small>${b.phut}</small>${nay().lam.some((x) => x.b === b.id) ? '<i>Đã tập</i>' : ''}</a></li>`;
  const dsBai = () => dau('Tu tập') + `<div class="ruot"><div class="tab tab--2" role="tablist">${[['tru', 'Năm trụ cột'], ['buoi', 'Theo buổi']].map(([k, t]) => `<button role="tab" data-xem="${k}" aria-selected="${k === xemTheo}">${t}</button>`).join('')}</div>${xemTheo === 'tru'
    ? `<ul class="nam">${D.tru.map((t) => `<li><a href="#tru/${t.id}">${im(t.to, 92)}<span><b>${t.ten}</b><small>${t.ba[0]}</small></span>${noTru(t.id) ? '<em>✓</em>' : '<i>›</i>'}</a></li>`).join('')}</ul>${hang([[HINH.sen, 'Hiểu mình', 'Giải mã bản đồ, tạng thể âm dương', '#ban-do'], [HINH.hat, 'Chuỗi hạt', 'Lần hạt, giữ tâm một chỗ', '#hat'], [HINH.chuong, 'Chuông tỉnh thức', 'Nghe một tiếng chuông, trở về', '#chuong']])}`
    : KHOANG.map(([k, t, h]) => `<section><h2 class="nhom">${im(HINH[h], 34)}${t}</h2><ul class="cacbai">${D.bai.filter((b) => b.nhom === k).map(theBai).join('')}</ul></section>`).join('')}${AN}</div>`;
  const moTru = (t) => dau(t.ten, 'tap') + `<div class="ruot"><div class="truanh">${im(t.to, 200)}</div><dl class="ttt">${['Thân', 'Tâm', 'Trí'].map((x, i) => `<div><dt>${x}</dt><dd>${t.ba[i]}</dd></div>`).join('')}</dl>
    <h2 class="nhom">Thực hành</h2><ul class="cacbai">${D.bai.filter((b) => b.tru === t.id).map(theBai).join('')}${['hoi-tho', 'tam-hon'].includes(t.id) ? `<li><a href="#ngoi"><span class="khung">${im(HINH.thien, 78)}</span><b>Ngồi yên</b><small>5–20 phút</small></a></li>` : ''}</ul>
    ${noTru(t.id) ? '<p class="du">Hôm nay bạn đã chăm phần này.</p>' : `<button class="nut vien" data-ngoai="${t.id}">Hôm nay tôi đã tự tập</button>`}<p class="giua"><a href="${t.url}" target="_blank" rel="noopener">Đọc thêm trên web</a></p>${AN}</div>`;

  /* ---- Ngồi yên ---- */
  const KIEU = { tho: ['Hơi thở', 'hoi-tho', ['Ở bụng, hoặc ở cánh mũi.', 'Vào thì biết vào, ra thì biết ra.', 'Tâm đi lạc, nhẹ nhàng đưa về.'], 'Chỉ nhìn hơi thở'], on: ['Biết ơn', 'tam-hon', ['Ngồi yên, thả lỏng vai và nét mặt.', 'Nhớ tới một người mình biết ơn.', 'Ở lại với cảm giác ấy.'], 'Ngồi với lòng biết ơn'], lanh: ['Chúc lành', 'tam-hon', ['Mong cho mình được bình an.', 'Mong cho người thân được bình an.', 'Mong cho mọi người được bình an.'], 'Gửi lời chúc lành'] };
  kho.ngoi ||= { k: 'tho', p: 5, nhac: 0 };
  const ngoiYen = () => { const o = kho.ngoi; return dau('Ngồi yên') + `<div class="ruot ruot--ngoi"><div class="ngoianh" aria-hidden="true">${im(HINH.sen, 112)}</div><h2>Ngồi với</h2><div class="chonk">${Object.entries(KIEU).map(([k, v]) => `<button data-kieu="${k}" aria-pressed="${o.k === k}">${v[0]}</button>`).join('')}</div>
    <h2>Trong bao lâu</h2><div class="chonp">${[1, 3, 5, 10, 15, 20].map((p) => `<button data-ngoip="${p}" aria-pressed="${o.p === p}">${p}<small>phút</small></button>`).join('')}</div>
    <label class="tich tich--nhac"><input type="checkbox" data-nhacnen${o.nhac ? ' checked' : ''}><span>Mở nhạc nhẹ</span></label><button class="nut" data-ngoi>Ngồi xuống</button><p class="an">Chuông mở đầu và kết thúc. Ngồi mà thấy bất an thì mở mắt, đứng dậy đi lại. Mới tập, 1 đến 5 phút là đủ.</p></div>`; };
  /* nhạc nhẹ: bản nhạc nền của web, tải một lần rồi giữ trên máy */
  let nhacEl = null;
  const sanNhac = async () => { if (nhacEl) return; nhacEl = new Audio(); nhacEl.loop = true; nhacEl.volume = 0.5; const u = '/assets/am-thanh/nen.mp3'; nhacEl.src = u; try { const c = await caches.open('app-nhac'); let r = await c.match(u); if (!r) { r = await fetch(u); if (!r.ok) return; await c.put(u, r.clone()); } const b = await r.blob(); if (nhacEl && nhacEl.paused) nhacEl.src = URL.createObjectURL(b); } catch { /* không giữ được thì nghe thẳng từ web */ } };
  const tatNhac = () => { if (nhacEl) { nhacEl.pause(); nhacEl.currentTime = 0; } };

  /* ---- Chuông, chuỗi hạt ---- */
  const chuongMan = () => dau('Chuông tỉnh thức', 'tap') + `<div class="ruot ruot--toi"><button class="chuong" data-chuong aria-label="Thỉnh một tiếng chuông"><i></i><i></i>${im(HINH.chuong, 168)}</button><h2>Chạm để nghe chuông</h2><p>Nghe cho hết tiếng chuông. <br>Thả lỏng vai, trở về với hơi thở.</p></div>`;
  const VIEC = ['Niệm', 'Biết ơn', 'Đếm động tác'];
  const hatMan = () => { const h = (kho.hat ||= { n: 0, v: 0 }), m = h.n % 108, vong = (nay().lam.filter((x) => x.b === 'hat').length); return dau('Chuỗi hạt', 'tap') + `<div class="ruot ruot--toi"><div class="chonk">${VIEC.map((v, i) => `<button data-viec="${i}" aria-pressed="${h.v === i}">${v}</button>`).join('')}</div>
    <button class="chuoi" data-hat aria-label="Lần một hạt"><svg viewBox="0 0 320 320" aria-hidden="true">${Array.from({ length: 108 }, (_, i) => { const g = (i / 108) * 2 * Math.PI - Math.PI / 2; return `<circle cx="${(160 + 146 * Math.cos(g)).toFixed(1)}" cy="${(160 + 146 * Math.sin(g)).toFixed(1)}" r="${i % 27 ? 4 : 6.5}"${i < m ? ' class="co"' : ''}/>`; }).join('')}</svg><span><b>${m}</b><small>trên 108 hạt</small></span></button>
    <p>${vong ? `Hôm nay đã trọn <b>${vong} chuỗi</b>.` : 'Chạm vào giữa chuỗi, mỗi lần một hạt.'}</p>${m ? '<p class="doi"><button data-hatlai>Bắt đầu lại từ hạt đầu</button></p>' : ''}</div>`; };
  const moBai = (b) => dau(b.ten, 'tap') + `<div class="ruot"><div class="mo"><span class="khung khung--to">${im(b.anh, 170)}</span><p><b>${b.phut}</b>${b.cho ? `<span>${b.cho}</span>` : ''}${b.buoc ? `<span>${b.buoc.length} bước, có hình</span>` : ''}</p></div>
    ${b.tho ? `<div class="chonphut" role="group" aria-label="Chọn thời gian">${[1, 3, 5].map((p) => `<button data-phut="${p}" aria-pressed="${p === phut}">${p} phút</button>`).join('')}</div>` : ''}
    <button class="nut" data-tap="${b.id}">${b.ghi ? 'Bắt đầu ghi' : b.id === 'bua-an' ? 'Bắt đầu' : 'Bắt đầu tập'}</button>
    <section class="the truoc"><h2>Trước khi tập</h2><ul>${[...b.truoc, ...(b.nhac ? [b.nhac] : [])].map((x) => `<li>${x}</li>`).join('')}</ul></section>
    ${b.dung ? `<section class="the dung"><h2>Dừng ngay, nếu thấy</h2><ul>${b.dung.map((x) => `<li>${x}</li>`).join('')}</ul><p>${b.khan}: <a href="tel:115">gọi 115</a></p></section>` : ''}
    <p class="an">Mang thai, mới mổ, có bệnh nền: <a href="#an-toan">xem trước khi tập</a>.</p></div>`;

  /* ---- Màn tập: một bước một màn ---- */
  let phut = 1, T = null, khoaMan = null, ac = null;
  const giuSang = async () => { try { khoaMan = await navigator.wakeLock.request('screen'); } catch { /* máy không hỗ trợ */ } };
  const moTieng = () => { try { ac ||= new (window.AudioContext || window.webkitAudioContext)(); ac.resume(); } catch { /* máy không có tiếng */ } };
  const chuong = () => {  // một tiếng chuông nhẹ, tự tạo
    try { navigator.vibrate && navigator.vibrate([180, 90, 180]); const t = ac.currentTime; [528, 1056, 1584].forEach((f, i) => { const o = ac.createOscillator(), g = ac.createGain(); o.frequency.value = f; g.gain.setValueAtTime(0.0001, t); g.gain.exponentialRampToValueAtTime(0.22 / (i * 2 + 1), t + 0.02); g.gain.exponentialRampToValueAtTime(0.0001, t + 3.2 - i * 0.7); o.connect(g).connect(ac.destination); o.start(t); o.stop(t + 3.3); }); } catch { /* không có tiếng thì vẫn có chữ */ }
  };
  const ss = (s) => `${Math.floor(s / 60)}:${String(s % 60).padStart(2, '0')}`;
  const tatDem = () => { if (T) { clearInterval(T.id); T = null; } };
  const dem = (s, khi, xong) => { tatDem(); const het = Date.now() + s * 1000; const chay = () => { const c = Math.max(0, Math.ceil((het - Date.now()) / 1000)); khi(c); if (!c) { tatDem(); chuong(); xong(); } }; T = { id: setInterval(chay, 250) }; chay(); };
  const dongLop = () => { tatDem(); tatNhac(); if (khoaMan) { khoaMan.release().catch(() => {}); khoaMan = null; } lop.hidden = true; lop.innerHTML = ''; man.inert = thanh.inert = false; };
  const moLop = () => { lop.hidden = false; man.inert = thanh.inert = true; };
  const batDau = (b) => {
    moTieng();
    giuSang(); history.pushState({ tap: 1 }, '', b.kieu ? '#ngoi/x/dang-tap' : `#tap/${b.id}/dang-tap`); moLop(); b.tho ? tho(b) : b.ghi ? bietOn(b) : toiBuoc(b, 0);
  };
  const toiBuoc = (b, i) => {
    tatDem(); const x = b.buoc[i], n = b.buoc.length, cuoi = i === n - 1;
    lop.className = 'tapman';
    lop.innerHTML = `<header><button class="dong" data-dong aria-label="Dừng tập">✕</button><div class="vach" role="progressbar" aria-valuemin="1" aria-valuemax="${n}" aria-valuenow="${i + 1}" aria-label="Bước">${b.buoc.map((_, j) => `<i${j <= i ? ' class="co"' : ''}></i>`).join('')}</div><span>${i + 1}/${n}</span></header>
      <div class="tapman__ruot"><span class="khung khung--to">${im(x.anh, 210, esc(x.ten))}</span><h1 tabindex="-1">${x.ten}</h1>${x.lieu ? `<p class="lieu">${x.lieu}</p>` : ''}
      ${x.y ? `<ul class="ybuoc">${x.y.map((y) => `<li>${y}</li>`).join('')}</ul>` : ''}${x.giay ? `<button class="demgio" data-dem="${x.giay}">${im(HINH.dongho, 30)}<span>${x.dem}</span></button>` : ''}${x.luu ? `<p class="luuy"><b>Lưu ý:</b> ${x.luu}</p>` : ''}${!x.y && b.nhac && cuoi ? `<p class="luuy">${b.nhac}</p>` : ''}</div>
      <footer><button class="conduoi" data-duoi hidden>Còn ở dưới ⌄</button>${i ? '<button class="nut vien" data-b="-1">Trước</button>' : ''}<button class="nut" data-b="1">${cuoi ? 'Tập xong' : 'Tiếp'}</button></footer>`;
    lop.onclick = (e) => {
      const o = e.target.closest('button'); if (!o) return;
      if ('dong' in o.dataset) return history.back();
      if ('duoi' in o.dataset) return $('.tapman__ruot', lop).scrollBy({ top: 9999, behavior: 'smooth' });
      if (o.dataset.b) return o.dataset.b === '1' && cuoi ? ketThuc(b) : toiBuoc(b, i + +o.dataset.b);
      if (o.dataset.dem) { const s = $('span', o); if (T) { tatDem(); s.textContent = x.dem; o.classList.remove('chay'); } else { o.classList.add('chay'); dem(+o.dataset.dem, (c) => { s.textContent = ss(c); }, () => { o.classList.remove('chay'); s.textContent = 'Xong. Đếm lại?'; }); } }
    };
    const r = $('.tapman__ruot', lop), c = $('.conduoi', lop), xet = () => { c.hidden = r.scrollHeight - r.scrollTop - r.clientHeight < 24; };
    if (x.luu) c.textContent = 'Xem lưu ý ở dưới ⌄'; r.scrollTop = 0; r.onscroll = xet; xet(); $('h1', lop).focus({ preventScroll: true });
  };
  const tho = (b) => {
    const k = KIEU[b.kieu || 'tho'], p = b.p || phut, s = p * 60; lop.className = 'tapman tapman--tho';
    lop.innerHTML = `<header><button class="dong" data-dong aria-label="Dừng">✕</button></header><div class="tapman__ruot"><h1 tabindex="-1">${k[3]}</h1><div class="vongtho"><svg viewBox="0 0 200 200" aria-hidden="true"><circle cx="100" cy="100" r="92"/><circle class="di" cx="100" cy="100" r="92" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/></svg>${im(HINH.sen, 96)}</div><p class="congio" aria-hidden="true"></p><p>${k[2].join(' <br>')}</p></div>`;
    lop.onclick = (e) => { if (e.target.closest('[data-dong]')) history.back(); };
    if (b.kieu) { chuong(); if (kho.ngoi.nhac && nhacEl) nhacEl.play().catch(() => {}); }
    dem(s, (c) => { $('.congio', lop).textContent = ss(c); $('.di', lop).style.strokeDashoffset = c / s; }, () => { tatNhac(); ketThuc({ ...b, p }); }); $('h1', lop).focus({ preventScroll: true });
  };
  const bietOn = (b) => {
    lop.className = 'tapman';
    lop.innerHTML = `<header><button class="dong" data-dong aria-label="Dừng">✕</button></header><div class="tapman__ruot">${im(b.anh, 110)}<h1 tabindex="-1">Hôm nay tôi biết ơn</h1><div class="bao3">${['Một người', 'Một điều nhỏ', 'Chính thân này'].map((t, i) => `<label>${t}<input maxlength="160" data-on="${i}" autocomplete="off"></label>`).join('')}</div></div><footer><button class="nut" data-luuon>Lưu lại</button></footer>`;
    lop.onclick = (e) => { const o = e.target.closest('button'); if (!o) return; if ('dong' in o.dataset) return history.back();
      const ds = [...lop.querySelectorAll('[data-on]')].map((x) => x.value.trim()).filter(Boolean); if (!ds.length) { thongBao('Ghi một điều thôi cũng được.'); return; }
      const n = nay(); n.ghi = [n.ghi, `Biết ơn: ${ds.join('; ')}`].filter(Boolean).join('\n'); ketThuc(b); };
    $('h1', lop).focus({ preventScroll: true });
  };
  const ketThuc = (b) => {
    const daNo = noTru(b.kieu ? KIEU[b.kieu][1] : b.tru);
    tatDem(); const d = new Date(), x = { b: b.id, g: `${d.getHours()}:${String(d.getMinutes()).padStart(2, '0')}`, ...(b.p && { p: b.p }), ...(b.kieu && { t: KIEU[b.kieu][1] }) }; nay().lam.push(x); luu();
    lop.className = 'tapman tapman--xong';
    lop.innerHTML = `<div class="tapman__ruot">${im(HINH.sen, 120)}<h1 tabindex="-1">${D.tru.every((t) => noTru(t.id)) ? 'Sen đã nở trọn <br>năm cánh' : daNo ? 'Bạn vừa chăm mình <br>thêm một lần' : 'Một cánh sen <br>vừa nở'}</h1><p>Tập xong, bạn thấy sao?</p><div class="camnhan">${[['nhe', 'Nhẹ hơn'], ['cu', 'Như cũ'], ['kho', 'Khó chịu hơn']].map(([k, t]) => `<button data-cn="${k}" aria-pressed="false">${t}</button>`).join('')}</div><div class="loidan" role="status"></div></div><footer><button class="nut" data-ve>Xong</button></footer>`;
    lop.onclick = (e) => {
      const o = e.target.closest('button'); if (!o) return;
      if (o.dataset.cn) { x.c = o.dataset.cn; luu(); lop.querySelectorAll('[data-cn]').forEach((z) => z.setAttribute('aria-pressed', z === o)); $('.loidan', lop).innerHTML = { nhe: '<p>Thật vui. Mai mình lại tập nhé.</p>', cu: '<p>Không sao. Cơ thể cần thời gian, làm đều là quý.</p>', kho: '<p class="luuy">Hãy nghỉ, uống nước ấm, hôm sau tập nhẹ hơn hoặc đổi bài. Khó chịu kéo dài thì nên đi khám. Đau ngực, khó thở, yếu liệt: <a href="tel:115">gọi 115</a>.</p>' }[x.c]; }
      if ('ve' in o.dataset) { dongLop(); history.replaceState(null, '', '#hom-nay'); ve(); }
    }; $('h1', lop).focus({ preventScroll: true });
  };

  /* ---- Bản đồ ---- */
  const NHAN = '<p class="nhantl">Góc nhìn văn hóa · tâm linh</p>';
  const tamBD = {};  // kết quả chưa chọn nhớ: chỉ giữ tới khi đóng app
  const kqBD = () => kho.bd || tamBD.bd;
  const banDo = () => dau('Hiểu mình', 'tap') + `<div class="ruot"><a class="thelon thelon--bd" href="#ban-do/${kqBD() ? 'ket-qua' : 'nhap'}">${im(HINH.sen, 96)}<span><small>Góc nhìn văn hóa · tâm linh</small><b>Giải mã bản đồ sức khỏe</b><em>${kqBD() ? `Bản đồ của ${esc(kqBD().v.ten)}` : 'Từ họ tên và ngày sinh, gợi ý vùng nên lưu tâm'}</em></span></a>
    <a class="thelon" href="#ban-do/am-duong">${im(HINH.amduong, 96)}<span><small>Góc nhìn y học cổ truyền</small><b>Tạng thể âm dương</b><em>${kho.ad ? `Bạn ${D.ad.kq[kho.ad.kq][0].replace(/<\/?b>/g, '')}` : '12 câu hỏi, chừng 3 phút'}</em></span></a>
    <p class="nho">Bản đồ là lời gợi nhắc để chăm mình sớm hơn, không phải kết quả khám bệnh.</p>${AN}</div>`;
  const nhap = () => dau('Giải mã bản đồ sức khỏe', 'ban-do') + `<div class="ruot">${NHAN}<form class="the" id="fbd" novalidate><label>Họ và tên<input name="ten" maxlength="80" autocomplete="name" required></label><label><span>Pháp danh <small>(nếu có)</small></span><input name="phapDanh" maxlength="60" autocomplete="off"></label>
    <fieldset><legend>Ngày sinh dương lịch</legend><div class="ba-o"><input name="d" inputmode="numeric" maxlength="2" placeholder="Ngày" aria-label="Ngày"><input name="m" inputmode="numeric" maxlength="2" placeholder="Tháng" aria-label="Tháng"><input name="y" inputmode="numeric" maxlength="4" placeholder="Năm" aria-label="Năm"></div></fieldset>
    <fieldset class="gioi"><legend>Giới tính</legend><label><input type="radio" name="gioi" value="nu">Nữ</label><label><input type="radio" name="gioi" value="nam">Nam</label></fieldset>
    <label class="tich"><input type="checkbox" name="nho"><span>Nhớ bản đồ trên điện thoại này</span></label><p class="loi" role="alert"></p><button class="nut">Giải mã</button><p class="nho">Thông tin được gửi tới web của Thầy Nhơn để tính, trả kết quả rồi thôi, không lưu lại. <a href="${D.link.rieng}" target="_blank" rel="noopener">Quyền riêng tư</a></p></form></div>`;
  const TENSO = [['duongDoi', 'Đường đời'], ['linhHon', 'Linh hồn'], ['nhanCach', 'Nhân cách'], ['suMenh', 'Sứ mệnh'], ['baiHoc', 'Bài học']];
  const GY = [['anUong', 'Ăn uống', 'noi'], ['baiTap', 'Bài tập', 'tap'], ['hitTho', 'Hít thở', 'gio'], ['tamTri', 'Tâm trí', 'thien'], ['loiSong', 'Lối sống', 'dongho']];
  let tabBD = 'vung', vungGY = null;
  const ketQua = () => {
    const bd = kqBD(); if (!bd) return nhap();
    const k = bd.kq, tabs = [['vung', 'Lưu tâm'], ['goi-y', 'Gợi ý'], ['so', 'Con số'], ['nam', 'Năm nay']];
    const ruot = {
      vung: () => k.tang.map((t) => { const p = { tienThien: k.tienThien, hauThien: k.hauThien }[t.ma], L = { tienThien: ['Tiên thiên', 'nền từ gốc, từ thuở nhỏ'], hauThien: ['Hậu thiên', 'nếp sống hôm nay'], baiHoc: ['Bài học', 'nơi nên chăm lâu dài'] }[t.ma]; return `<article class="the vung"><small>${L[0]} · ${L[1]}</small><h2>${esc(k.hanh[t.hanh].vung)}</h2><p>${esc(p ? p.baiHoc : k.nam5.baiHoc.noi.tomTat)}</p></article>`; }).join('')
        + `<details class="the"><summary>Khi nào cần đi khám?</summary><ul class="cham">${[...new Set([...k.tienThien.kham, ...k.hauThien.kham])].map((x) => `<li>${esc(x)}</li>`).join('')}</ul></details><p class="nho">“Nên lưu tâm” không có nghĩa là bạn đang mắc bệnh ở đó.</p>`,
      'goi-y': () => { const v = k.vung.includes(vungGY) ? vungGY : k.vung[0]; return (k.vung.length > 1 ? `<div class="chonvung">${k.vung.map((h) => `<button data-vung="${esc(h)}" aria-pressed="${h === v}">${esc(k.hanh[h].vung)}</button>`).join('')}</div>` : `<p class="dangxem">Cho vùng: <b>${esc(k.hanh[v].vung)}</b></p>`) + GY.map(([m, t, h], i) => { const g = k.goiY[v][m]; return `<details class="the gy"${i ? '' : ' open'} name="gy"><summary>${im(HINH[h], 40)}${t}</summary>${g.ten ? `<h3>${esc(g.ten)}</h3>` : ''}<ul class="cham">${[...g.lam, ...(g.boSung || [])].map((x) => `<li>${esc(x)}</li>`).join('')}</ul>${g.luuY ? `<p class="luuy"><b>Lưu ý:</b> ${esc(g.luuY)}</p>` : ''}</details>`; }).join(''); },
      so: () => TENSO.map(([m, t], i) => { const x = k.nam5[m], n = x.noi || {}; return `<details class="the so" name="so"${i ? '' : ' open'}><summary><i>${esc(x.so)}</i><span><small>${t}</small>${esc(n.tieuDe)}</span></summary><p><b>${esc(n.tomTat)}</b></p>${(n.chiTiet || []).map((c) => `<p>${esc(c)}</p>`).join('')}<p>${esc(n.sucKhoe)}</p></details>`; }).join(''),
      nam: () => k.nam.map((n) => `<article class="the"><small>Năm ${esc(n.y)}</small><h2>${esc(n.noi.tieuDe)}</h2><p>${esc(n.noi.tomTat)}</p><ul class="cham">${n.noi.chuY.map((c) => `<li>${esc(c)}</li>`).join('')}</ul></article>`).join('') + (bd.nam !== new Date().getFullYear() ? '<p class="nho">Đã sang năm mới. Bấm “Xem cho người khác” và ghi lại tên để xem năm nay.</p>' : '') };
    return dau(`Bản đồ của ${esc(bd.v.ten)}`, 'ban-do') + `<div class="ruot">${NHAN}<div class="tab" role="tablist">${tabs.map(([m, t]) => `<button role="tab" data-tab="${m}" aria-selected="${m === tabBD}">${t}</button>`).join('')}</div>${ruot[tabBD]()}
      <a class="nut" href="${D.link.zalo}" target="_blank" rel="noopener">Hỏi thêm Thầy Nhơn</a><p class="doi"><a href="${D.link.ban_do}" target="_blank" rel="noopener">Bản đầy đủ trên web</a><button data-moi>Xem cho người khác</button>${kho.bd ? '<button data-quen>Xóa khỏi máy</button>' : ''}</p>${AN}</div>`;
  };
  let cau = 0, traLoi = [];
  const amDuong = () => {
    const A = D.ad;
    if (kho.ad && !traLoi.length && cau === 0) {
      const o = (ds) => `<ul class="bon">${ds.map(([n, l]) => `<li><b>${n}</b><span>${l}</span></li>`).join('')}</ul>`, k = A.kq[kho.ad.kq], v = A.vd[kho.ad.kq], a = A.au[kho.ad.an];
      return dau('Tạng thể âm dương', 'ban-do') + `<div class="ruot"><article class="the giua">${im(HINH.amduong, 92)}<small>Góc nhìn y học cổ truyền</small><h2>Bạn ${k[0]}</h2><p>${k[1]}</p></article><details class="the" open name="ad"><summary>${v[0]}</summary>${o(v[1])}</details><details class="the" name="ad"><summary>${a[0]}</summary>${o(a[1])}</details><p class="nho">Đây là nét nghiêng của lúc này, không phải kết quả khám bệnh. Mệt, đau kéo dài thì nên đi khám.</p><button class="nut vien" data-lam-lai>Làm lại 12 câu</button></div>`;
    }
    const c = A.cau[cau], o = [['am', c.am], ['duong', c.duong]];
    return dau('Tạng thể âm dương', 'ban-do') + `<div class="ruot cau"><div class="vach">${A.cau.map((_, j) => `<i${j <= cau ? ' class="co"' : ''}></i>`).join('')}</div><p class="socau">Câu ${cau + 1}/${A.cau.length}</p>${im(c.anh, 104)}<h2>${c.hoi}</h2>${(cau % 2 ? o.reverse() : o).map(([b, t]) => `<button class="chon" data-ad="${b}">${t}</button>`).join('')}<button class="chon chon--giua" data-ad="giua">Ở giữa, lúc này lúc khác</button>${cau ? '<button class="luicau" data-lui>‹ Câu trước</button>' : ''}</div>`;
  };
  const tinhAD = () => { const e = (b, l) => traLoi.filter((x, i) => x === b && (!l || D.ad.cau[i].lanh)).length, a = e('am'), d = e('duong'), la = e('am', 1), ld = e('duong', 1); return { kq: a - d >= 3 ? 'am' : d - a >= 3 ? 'duong' : a >= 4 && d >= 4 ? 'ca-hai' : 'can-bang', an: la - ld >= 2 ? 'am' : ld - la >= 2 ? 'duong' : 'can-bang' }; };

  /* ---- Sổ tay ---- */
  let thang = 0;
  const TENCN = { nhe: 'nhẹ hơn', cu: 'như cũ', kho: 'khó chịu hơn' };
  const tenBai = (l) => (bai(l.b) ? bai(l.b).ten : l.b === 'ngoi' ? 'Ngồi yên' : l.b === 'hat' ? 'Trọn một chuỗi hạt' : l.t && tru(l.t) ? `Tự tập ${tru(l.t).ngan.toLowerCase()}` : 'Bài tập') + (l.p ? ` ${l.p} phút` : '');
  const chuoiNgay = () => { let n = 0, i = coTap(ma()) ? 0 : 1; while (coTap(ma(lui(i)))) { n++; i++; } return n; };
  const soTay = () => {
    const g = new Date(), d = new Date(g.getFullYear(), g.getMonth() + thang, 1), so = new Date(d.getFullYear(), d.getMonth() + 1, 0).getDate(), lech = (d.getDay() + 6) % 7, k = (i) => ma(new Date(d.getFullYear(), d.getMonth(), i)), n = nay();
    const tat = Object.keys(kho.ngay).filter(coTap), tong = tat.length, lam = tat.flatMap((x) => kho.ngay[x].lam), phutN = lam.reduce((t, x) => t + (x.p || 0), 0), vong = lam.filter((x) => x.b === 'hat').length, m = tong % 108, chuoi = chuoiNgay();
    const cu = Object.keys(kho.ngay).filter((x) => { const y = kho.ngay[x]; return y.lam.length || y.ghi || y.long; }).sort().reverse().slice(0, 14);
    return dau('Hành trình') + `<div class="ruot"><section class="the h108"><svg viewBox="0 0 320 320" aria-hidden="true">${Array.from({ length: 108 }, (_, i) => { const a = (i / 108) * 2 * Math.PI - Math.PI / 2; return `<circle cx="${(160 + 146 * Math.cos(a)).toFixed(1)}" cy="${(160 + 146 * Math.sin(a)).toFixed(1)}" r="${i % 27 ? 4 : 6.5}"${i < m ? ' class="co"' : ''}/>`; }).join('')}</svg><div><small>Chặng 108 ngày</small><b>${m}</b><small>${m ? 'ngày đã tu tập' : 'Mỗi ngày tập, một hạt sáng'}</small></div></section>
      <ul class="so3"><li><b>${chuoi}</b><small>ngày liền nhau</small></li><li><b>${phutN}</b><small>phút ngồi yên</small></li><li><b>${vong}</b><small>chuỗi hạt</small></li></ul>
      <section class="the long"><h2>Lúc này bạn thấy thế nào?</h2><div>${LONG.map(([q, t, h]) => `<button data-long="${q}" aria-pressed="${n.long === q}">${im(HINH[h], 40)}<b>${t}</b></button>`).join('')}</div></section>
      <section class="the"><h2><label for="ghi">Ghi vài dòng cho hôm nay</label></h2><textarea id="ghi" rows="3" maxlength="900" placeholder="Hôm nay mình nhận ra điều gì?">${esc(n.ghi || '')}</textarea><button class="nut" data-ghi>Lưu lại</button></section>
      <section class="the lich"><header><button data-thang="-1" aria-label="Tháng trước">‹</button><h2>Tháng ${d.getMonth() + 1}/${d.getFullYear()}</h2><button data-thang="1" aria-label="Tháng sau"${thang >= 0 ? ' disabled' : ''}>›</button></header><div class="luoi">${['T2', 'T3', 'T4', 'T5', 'T6', 'T7', 'CN'].map((x) => `<b>${x}</b>`).join('')}${'<span></span>'.repeat(lech)}${Array.from({ length: so }, (_, i) => { const a = AL(new Date(d.getFullYear(), d.getMonth(), i + 1, 12)); return `<span class="${coTap(k(i + 1)) ? 'co' : ''}${k(i + 1) === ma() ? ' nay' : ''}${a.d === 15 || a.d === 1 ? ' ram' : ''}">${i + 1}<small>${a.d === 1 ? `1/${a.m}` : a.d}</small></span>`; }).join('')}</div><p class="nho">Số nhỏ là ngày âm lịch. Ô xanh là ngày có tập.</p></section>
      ${cu.length ? `<section class="the nk"><h2>Những ngày qua</h2><ul>${cu.map((x) => { const y = kho.ngay[x]; return `<li><b>${doiNgay(x)}</b>${y.long ? `<small>Lòng: ${LONG.find((l) => l[0] === y.long)[1].toLowerCase()}</small>` : ''}${y.lam.map((l) => `<span>${esc(l.g)} · ${tenBai(l)}${l.c ? `, ${TENCN[l.c]}` : ''}</span>`).join('')}${y.ghi ? `<p>${esc(y.ghi)}</p>` : ''}</li>`; }).join('')}</ul></section>` : ''}
      <p class="nho">Nghỉ một ngày cũng không sao, mai mình tập tiếp. Những ghi chép này chỉ nằm trên điện thoại của bạn, gỡ app là mất.</p><p class="doi"><button data-xuat>Gửi cho mình một bản</button><button data-xoa>Xóa ghi chép</button></p></div>`;
  };
  const chuSo = () => 'HÀNH TRÌNH TU TẬP\n\n' + Object.keys(kho.ngay).sort().map((x) => { const y = kho.ngay[x]; if (!y.lam.length && !y.ghi && !y.long) return ''; return `${doiNgay(x)}/${x.slice(0, 4)}\n${y.long ? `Lòng: ${LONG.find((l) => l[0] === y.long)[1]}\n` : ''}${y.lam.map((l) => `${l.g} ${tenBai(l)}${l.c ? ` (${TENCN[l.c]})` : ''}\n`).join('')}${y.ghi ? `${y.ghi}\n` : ''}\n`; }).join('');

  /* ---- Thầy Nhơn, nhắc giờ, góp ý, an toàn ---- */
  const thay = () => dau('Thầy Nhơn') + `<div class="ruot"><div class="lienhe"><a class="nut" href="${D.link.zalo}" target="_blank" rel="noopener">Nhắn Zalo</a><a class="nut vien" href="tel:0915472315">Gọi điện</a></div><p class="giua sdt">0915.472.315</p>
    ${hang([[HINH.lich, 'Đặt lịch gặp Thầy Nhơn', 'Chọn ngày giờ trên web', D.link.dat_lich, 1], [HINH.chuong, 'Nhắc giờ tập', 'Mỗi sáng, mỗi tối', '#nhac'], [HINH.dt, 'Đưa app ra màn hình', caiRoi() ? 'Đã xong' : 'Mở nhanh, không cần mạng', '#cai'], [HINH.but, 'Góp ý cho app', 'Giúp app dễ dùng hơn', '#gop-y'], [HINH.kham, 'An toàn khi tập', 'Khi nào gọi 115', '#an-toan'], [HINH.khien, 'Quyền riêng tư', 'Dữ liệu của bạn ở đâu', D.link.rieng, 1]])}
    <p class="an">Thầy Nhơn là Y sĩ Y học cổ truyền, giấy phép hành nghề số 802/QNG-GPHN. App không thay thế khám và điều trị.</p></div>`;
  const nhacGio = () => {
    kho.nhac ||= { sang: '06:00', toi: '21:00' };
    const gcal = (k) => { const g = kho.nhac[k].replace(':', ''), d = ma().replace(/-/g, ''), h = +g.slice(0, 2), p = +g.slice(2) + 15; return `https://calendar.google.com/calendar/render?action=TEMPLATE&text=${encodeURIComponent(k === 'sang' ? 'Chăm mình buổi sáng' : 'Chăm mình buổi tối')}&dates=${d}T${g}00/${d}T${String(h + (p > 59 ? 1 : 0)).padStart(2, '0')}${String(p % 60).padStart(2, '0')}00&ctz=Asia/Ho_Chi_Minh&recur=RRULE:FREQ%3DDAILY`; };
    return dau('Nhắc giờ tập', 'thay') + `<div class="ruot">${[['sang', 'Buổi sáng', 'nang'], ['toi', 'Buổi tối', 'trang']].map(([k, t, h]) => `<section class="the nhacgio"><h2>${im(HINH[h], 40)}${t}</h2><div class="gio">${D.gio[k].map((x) => `<button data-gio="${k}" data-g="${x}" aria-pressed="${kho.nhac[k] === x}">${x}</button>`).join('')}</div><a class="nut" href="${ios ? `/app/nhac/${k}-${kho.nhac[k].replace(':', '')}.ics` : gcal(k)}"${ios ? '' : ' target="_blank" rel="noopener"'}>Thêm vào Lịch, ${kho.nhac[k]} mỗi ngày</a></section>`).join('')}
      <p class="nho">${ios ? 'iPhone sẽ hỏi, bạn chọn <b>Thêm</b>.' : 'Lịch mở ra, bạn chạm <b>Lưu</b>. Lịch Google thường báo trước 30 phút, bạn chỉnh lại được trong đó.'} Muốn thôi nhắc thì xóa trong ứng dụng Lịch. Không thấy Lịch mở ra, bạn đặt báo thức trong Đồng hồ cũng được.</p></div>`;
  };
  const HOI = [['de', 'App có dễ dùng không?', ['Dễ', 'Tạm được', 'Khó']], ['chu', 'Chữ và hình thế nào?', ['Rõ', 'Hơi nhỏ', 'Khó hiểu']], ['bai', 'Bạn thích phần nào nhất?', ['Bài tập', 'Ngồi yên', 'Hiểu mình', 'Hành trình']]];
  const gy = {};
  const gopY = () => dau('Góp ý cho app', 'thay') + `<div class="ruot"><form class="the gopy" id="fgy">${HOI.map(([k, t, ds]) => `<fieldset><legend>${t}</legend><div>${ds.map((x) => `<button type="button" data-gy="${k}" data-v="${x}" aria-pressed="${gy[k] === x}">${x}</button>`).join('')}</div></fieldset>`).join('')}<label>Điều bạn muốn sửa hoặc muốn có thêm<textarea name="y" rows="4" maxlength="800">${esc(gy.y || '')}</textarea></label><button class="nut">Chép góp ý và mở Zalo</button><p class="nho">Zalo mở ra, bạn chạm giữ vào ô nhắn tin, chọn <b>Dán</b> rồi gửi.</p></form></div>`;
  const anToan = () => dau('An toàn khi tập', 'thay') + `<div class="ruot"><section class="the dung"><h2>Gọi 115 ngay, nếu thấy</h2><ul class="gap">${D.gap.map(([t, m]) => `<li><b>${t}</b><small>${m}</small></li>`).join('')}</ul><a class="nut nut--do" href="tel:115">Gọi 115</a></section><section class="the"><h2>Hỏi bác sĩ trước khi tập</h2><ul class="cham">${D.hoi.map((x) => `<li>${x}</li>`).join('')}</ul></section><section class="the"><h2>Khi tập</h2><ul class="cham"><li>Làm chậm, vừa sức. Căng nhẹ thì được, đau thì dừng.</li><li>Ăn no thì đợi 1–2 giờ.</li><li>Không nín thở, không gắng sức.</li><li>Không tự bỏ thuốc bác sĩ đã kê.</li></ul></section><p class="giua"><a href="${D.link.an_toan}" target="_blank" rel="noopener">Đọc đầy đủ trên web</a></p></div>`;

  /* ---- Điều hướng ---- */
  let truoc = '';
  function ve() {
    let h = decodeURIComponent(location.hash.slice(1)); const [a, b, c] = h.split('/');
    if (c !== 'dang-tap' && !lop.hidden) dongLop();
    if (c === 'dang-tap' && lop.hidden) { history.replaceState(null, '', a === 'ngoi' ? '#ngoi' : `#tap/${b}`); h = a === 'ngoi' ? 'ngoi' : `tap/${b}`; }
    if (!kho.xem && a !== 'cai') h = 'chao';
    const k = h.split('/')[0] || 'hom-nay';
    const M = { chao, cai, 'hom-nay': homNay, tru: () => (tru(b) ? moTru(tru(b)) : dsBai()), ngoi: ngoiYen, chuong: chuongMan, hat: hatMan, tap: () => (bai(b) ? moBai(bai(b)) : dsBai()), 'ban-do': () => ({ nhap, 'ket-qua': ketQua, 'am-duong': amDuong }[b] || banDo)(), 'so-tay': soTay, thay, nhac: nhacGio, 'gop-y': gopY, 'an-toan': anToan };
    man.innerHTML = (M[k] || homNay)(); man.className = `man-${M[k] ? k : 'hom-nay'}`;
    const an = k === 'chao' || (k === 'cai' && !kho.xem); thanh.hidden = an; document.body.classList.toggle('khongthanh', an);
    if (k === 'ngoi' && kho.ngoi.nhac) sanNhac();
    veThanh(['cai', 'nhac', 'gop-y', 'an-toan'].includes(k) ? 'thay' : ['tru', 'ban-do', 'hat', 'chuong'].includes(k) ? 'tap' : M[k] ? k : 'hom-nay');
    if (truoc !== h) { man.scrollTop = 0; if (truoc) man.focus({ preventScroll: true }); } truoc = h;
  }
  const giuCho = (f) => { const y = man.scrollTop; f(); ve(); man.scrollTop = y; };
  addEventListener('popstate', ve); addEventListener('hashchange', ve);
  let chac = 0;
  man.addEventListener('click', async (e) => {
    const o = e.target.closest('button,a'); if (!o) return; const d = o.dataset;
    if ('vao' in d) { kho.xem = 1; luu(); if (navigator.storage && navigator.storage.persist) navigator.storage.persist().catch(() => {}); location.hash = '#hom-nay'; }
    else if ('cai' in d && moiCai) { const m = moiCai; m.prompt(); await m.userChoice; moiCai = null; ve(); }
    else if ('chepLink' in d) thongBao(await chep(`${D.web}/app/`) ? 'Đã chép. Dán vào Safari hoặc Chrome.' : `Địa chỉ: nguyenquynhon.com/app`);
    else if (d.long) giuCho(() => { nay().long = nay().long === d.long ? '' : d.long; luu(); });
    else if (d.phut) giuCho(() => { phut = +d.phut; });
    else if (d.tap) batDau(bai(d.tap));
    else if (d.xem) { xemTheo = d.xem; ve(); }
    else if (d.ngoai) giuCho(() => { const t = new Date(); nay().lam.push({ b: 'ngoai', t: d.ngoai, g: `${t.getHours()}:${String(t.getMinutes()).padStart(2, '0')}` }); luu(); thongBao('Đã ghi vào hành trình.'); });
    else if (d.kieu) giuCho(() => { kho.ngoi.k = d.kieu; luu(); });
    else if (d.ngoip) giuCho(() => { kho.ngoi.p = +d.ngoip; luu(); });
    else if ('ngoi' in d) batDau({ id: 'ngoi', tho: 1, kieu: kho.ngoi.k, p: kho.ngoi.p });
    else if ('chuong' in d) { moTieng(); chuong(); o.classList.remove('rung'); void o.offsetWidth; o.classList.add('rung'); }
    else if (d.viec) giuCho(() => { kho.hat.v = +d.viec; luu(); });
    else if ('hat' in d) { const h = kho.hat; h.n++; try { navigator.vibrate && navigator.vibrate(18); } catch { /* máy không rung */ } if (h.n >= 108) { h.n = 0; const t = new Date(); nay().lam.push({ b: 'hat', t: 'tam-hon', g: `${t.getHours()}:${String(t.getMinutes()).padStart(2, '0')}` }); moTieng(); chuong(); luu(); ve(); thongBao('Trọn một chuỗi 108 hạt.'); } else { luu(); $('span b', o).textContent = h.n; o.querySelectorAll('circle')[h.n - 1].classList.add('co'); } }
    else if ('hatlai' in d) { kho.hat.n = 0; luu(); ve(); }
    else if (d.tab) { tabBD = d.tab; ve(); }
    else if (d.vung) giuCho(() => { vungGY = d.vung; });
    else if ('moi' in d) { location.hash = '#ban-do/nhap'; }
    else if ('quen' in d) { delete kho.bd; delete tamBD.bd; luu(); thongBao('Đã xóa bản đồ khỏi máy.'); location.hash = '#ban-do'; }
    else if (d.ad) { o.setAttribute('aria-pressed', 'true'); traLoi[cau] = d.ad; setTimeout(() => { if (cau + 1 < D.ad.cau.length) cau++; else { kho.ad = { ...tinhAD(), ngay: ma() }; luu(); cau = 0; traLoi = []; } ve(); man.scrollTop = 0; }, 180); }
    else if ('lui' in d) { cau--; ve(); }
    else if ('lamLai' in d) { delete kho.ad; cau = 0; traLoi = []; ve(); man.scrollTop = 0; }
    else if (d.thang) giuCho(() => { thang = Math.min(0, thang + +d.thang); });
    else if ('ghi' in d) giuCho(() => { nay().ghi = $('#ghi').value.trim(); thongBao(luu() ? 'Đã lưu trên máy này.' : 'Máy đang chặn lưu, chưa ghi được.'); });
    else if ('xuat' in d) { const t = chuSo(); if (navigator.share) navigator.share({ title: 'Hành trình tu tập', text: t }).catch(() => {}); else thongBao(await chep(t) ? 'Đã chép. Dán vào Zalo hoặc Ghi chú.' : 'Chưa chép được, xin thử lại.'); }
    else if ('xoa' in d) { if (Date.now() - chac < 5000) { kho.ngay = {}; luu(); chac = 0; ve(); thongBao('Đã xóa ghi chép.'); } else { chac = Date.now(); o.textContent = 'Chạm lần nữa để xóa'; } }
    else if (d.gio) giuCho(() => { kho.nhac[d.gio] = d.g; luu(); });
    else if (d.gy) { gy[d.gy] = d.v; o.parentNode.querySelectorAll('button').forEach((z) => z.setAttribute('aria-pressed', z === o)); }
  });
  man.addEventListener('change', (e) => { if ('nhacnen' in e.target.dataset) { kho.ngoi.nhac = e.target.checked ? 1 : 0; luu(); if (kho.ngoi.nhac) sanNhac(); } });
  man.addEventListener('input', (e) => { if (e.target.name === 'y' && e.target.form.id === 'fgy') gy.y = e.target.value; if (['d', 'm'].includes(e.target.name) && e.target.value.length === 2) $(`[name=${e.target.name === 'd' ? 'm' : 'y'}]`, e.target.form).focus(); });
  man.addEventListener('submit', async (e) => {
    e.preventDefault(); const f = e.target;
    if (f.id === 'fgy') { const t = `GÓP Ý APP TỈNH THỨC\n${HOI.map(([k, q]) => `${q} ${gy[k] || '(chưa chọn)'}`).join('\n')}\nÝ thêm: ${f.y.value.trim() || '(không)'}\nMáy: ${ios ? 'iPhone' : /Android/.test(ua) ? 'Android' : 'khác'}, ${caiRoi() ? 'đã cài' : 'mở trên trình duyệt'}`; const w = open('', '_blank'); const r = await chep(t); if (w) w.location = D.link.zalo; else location.href = D.link.zalo; if (!r) thongBao('Chưa chép được, bạn nhắn thẳng cho Thầy Nhơn nhé.'); return; }
    const v = { ten: f.ten.value.trim(), phapDanh: f.phapDanh.value.trim(), d: +f.d.value, m: +f.m.value, y: +f.y.value, gioi: f.gioi.value }, loi = $('.loi', f), nut = $('.nut', f), t = new Date(v.y, v.m - 1, v.d);
    const sai = !v.ten ? 'Xin ghi họ và tên.' : !(v.y > 1900 && t.getDate() === v.d && t.getMonth() === v.m - 1 && t < new Date()) ? 'Ngày sinh chưa đúng, xin xem lại.' : !v.gioi ? 'Xin chọn nữ hoặc nam.' : '';
    loi.textContent = sai; if (sai) { loi.scrollIntoView({ block: 'center' }); return; }
    nut.disabled = true; nut.textContent = 'Đang giải mã…';
    try {
      const r = await fetch('/api/thuc-hanh/luu-tam/giai-ma', { method: 'POST', credentials: 'same-origin', headers: { 'content-type': 'application/json', 'x-pe': '1' }, body: JSON.stringify(v) }), k = await r.json().catch(() => null);
      if (!r.ok || !k) throw new Error((k && k.loi) || 'Máy chủ chưa trả lời, xin thử lại sau.');
      const bd = { v: { ten: v.ten }, kq: k, nam: new Date().getFullYear() }; tamBD.bd = bd; if (f.nho.checked) { kho.bd = bd; luu(); } else { delete kho.bd; luu(); }
      tabBD = 'vung'; vungGY = null; history.replaceState(null, '', '#ban-do/ket-qua'); ve();
    } catch (x) { loi.textContent = navigator.onLine && !(x instanceof TypeError) ? x.message : 'Phần giải mã cần có mạng. Xin thử lại khi máy có mạng.'; nut.disabled = false; nut.textContent = 'Giải mã'; }
  });
  document.addEventListener('visibilitychange', () => { if (document.hidden) return; if (!lop.hidden) giuSang(); else if (!location.hash || location.hash === '#hom-nay') ve(); });
  if ('serviceWorker' in navigator) navigator.serviceWorker.register('/app/sw.js', { scope: '/app/' }).catch(() => {});
  ve();
})();
