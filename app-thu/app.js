/* App "Sức khỏe Tỉnh thức Việt" (Thầy Nhơn giao 01/01/2027). Ghi chép nằm ở localStorage 'app-tt'; có tài khoản thì đồng bộ qua /api/thuc-hanh/app/dong-bo (worker/app-tu-than.js).
   Mỗi màn một địa chỉ # để nút Quay lại của điện thoại chạy đúng. */
(() => {
  const D = __DU_LIEU__;
  const $ = (s, g = document) => g.querySelector(s), man = $('#man'), lop = $('#lop'), thanh = $('#thanh');
  const esc = (s) => String(s ?? '').replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' })[c]);
  const KHOA = 'app-tt', G = '/assets/img/', H = (t) => `${G}hinh/${t}.svg`, B3 = (t) => `${G}hinh3d/${t}.webp`;
  // Hình dùng trong app, liệt kê đủ đường dẫn để app giữ sẵn khi mất mạng:
  const HINH = { khien: '/assets/img/hinh/khien.svg', dongho: '/assets/img/hinh3d/dongho.webp', chuong: '/assets/img/hinh3d/chuong.webp', dt: '/assets/img/app/dien-thoai.svg', but: '/assets/img/hinh3d/but.webp', canhbao: '/assets/img/hinh3d/canhbao.webp',
    lich: '/assets/img/hinh3d/lich.webp', sen: '/assets/img/hinh3d/sen.webp', nang: '/assets/img/hinh3d/nang.webp', trang: '/assets/img/hinh3d/trang.webp', la: '/assets/img/hinh3d/cay.webp', may: '/assets/img/hinh3d/may.webp', tim: '/assets/img/hinh3d/tim2.webp',
    kham: '/assets/img/hinh3d/bvien.webp', sach: '/assets/img/hinh3d/sach.webp', noi: '/assets/img/hinh3d/noi.webp', gio: '/assets/img/hinh3d/gio.webp', thien: '/assets/img/hinh3d/thien.webp', tap: '/assets/img/hinh/vung-tay.svg', amduong: '/assets/img/app/thai-cuc.svg', bando: '/assets/img/app/bieu-tuong.svg', goi: '/assets/img/hinh/goi.svg', giancl: '/assets/img/hinh/gian-co.svg', lk: '/assets/img/hinh/noi-chuyen.svg', nui: '/assets/img/hinh3d/nui.webp', gan: '/assets/img/hinh3d/gan.webp', hat: '/assets/img/app/chuoi-hat.svg', thu: '/assets/img/hinh3d/thu.webp' };
  const im = (u, r, alt = '') => `<img src="${u}" alt="${alt}" width="${r}" height="${r}">`;

  /* ---- Kho trên máy ---- */
  let kho = {};
  try { kho = JSON.parse(localStorage.getItem(KHOA)) || {}; } catch { /* máy chặn lưu: vẫn dùng được, không nhớ */ }
  kho.ngay ||= {};
  const luu = () => { if (kho.daChao && !kho.tu) kho.tu = coNgay()[0] || ma(); try { localStorage.setItem(KHOA, JSON.stringify(kho)); return true; } catch { return false; } };
  const ma = (d = new Date()) => `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, '0')}-${String(d.getDate()).padStart(2, '0')}`;
  const lui = (n) => { const d = new Date(); d.setHours(12, 0, 0, 0); d.setDate(d.getDate() - n); return d; };
  const ngayCua = (k) => (kho.ngay[k] ||= { lam: [] }), nay = () => ngayCua(ma());
  kho.ban ||= {};  // những ngày chưa gửi lên tài khoản
  const rid = () => Math.random().toString(36).slice(2, 8) + Date.now().toString(36);
  const gioNay = () => { const d = new Date(); return `${d.getHours()}:${String(d.getMinutes()).padStart(2, '0')}`; };
  for (const n of Object.values(kho.ngay)) { n.lam ||= []; for (const x of n.lam) x.i ||= rid(); if (n.long === 'met') { n.nguoi ||= 'met'; delete n.long; } }
  const daSua = (k = ma()) => { ngayCua(k).s = Date.now(); kho.ban[k] = 1; const r = luu(); henDB(); return r; };
  const themLam = (x, k = ma()) => { const y = { i: rid(), g: gioNay(), ...x }; ngayCua(k).lam.push(y); daSua(k); return y; };
  const coTap = (k) => !!(kho.ngay[k] && kho.ngay[k].lam.length);
  const bai = (id) => D.bai.find((b) => b.id === id);
  const THU = ['Chủ nhật', 'Thứ hai', 'Thứ ba', 'Thứ tư', 'Thứ năm', 'Thứ sáu', 'Thứ bảy'];
  const doiNgay = (k) => { const [y, m, d] = k.split('-').map(Number), t = new Date(y, m - 1, d); return `${THU[t.getDay()]}, ${d}/${m}`; };
  const rong = () => matchMedia('(min-width:800px)').matches;
  // Nút ngôi nhà về trang chủ web: luôn có, kể cả khi đã cài app hay chưa đăng ký (Thầy Nhơn giao 02/01/2027)
  const veWeb = () => `<a class="ve-web" href="/" aria-label="Về trang chủ web Thầy Nhơn" title="Về trang chủ web"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.900" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 11.500 12 4l9 7.500M5.500 9.800V20h13V9.800M9.800 20v-5.500h4.400V20"/></svg><span>Web</span></a>`;
  const caiRoi = () => matchMedia('(display-mode: standalone)').matches || navigator.standalone === true;
  const ua = navigator.userAgent, ios = /iPhone|iPad|iPod/.test(ua) || (/Macintosh/.test(ua) && navigator.maxTouchPoints > 1), trongMang = /Zalo|FBAN|FBAV|FB_IAB|Instagram|TikTok|musical_ly/i.test(ua);
  let moiCai = null;
  addEventListener('beforeinstallprompt', (e) => { e.preventDefault(); moiCai = e; if (/^#(cai)?$/.test(location.hash)) ve(); });
  addEventListener('appinstalled', () => { moiCai = null; if (location.hash === '#cai') ve(); });

  const thongBao = (t) => { let b = $('.bao'); if (b) b.remove(); b = document.createElement('div'); b.className = 'bao'; b.setAttribute('role', 'status'); b.textContent = t; document.body.append(b); setTimeout(() => b.remove(), 3200); };
  const chep = async (t) => { try { await navigator.clipboard.writeText(t); return true; } catch { const o = document.createElement('textarea'); o.value = t; document.body.append(o); o.select(); const r = document.execCommand('copy'); o.remove(); return r; } };

  /*__DICH__*/
  /* ---- Thanh dưới ---- */
  const N = (d) => `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${d}</svg>`;
  const MUC = [['hom-nay', 'Hôm nay', N('<circle cx="12" cy="12" r="4.2"/><path d="M12 2.500v2.300M12 19.200v2.300M2.500 12h2.300M19.200 12h2.300M5.300 5.300l1.600 1.600M17.100 17.100l1.600 1.600M5.300 18.700l1.600-1.600M17.100 6.900l1.600-1.600"/>')],
    ['kham-pha', 'Khám phá', N('<circle cx="12" cy="12" r="9"/><path d="m15.800 8.200-2.300 5.300-5.300 2.300 2.300-5.300z"/>')],
    ['thuc-hanh', 'Thực hành', N('<path d="M12 4c2.800 3.300 2.800 8.800 0 13-2.800-4.200-2.800-9.700 0-13zM5 8.500c3.300.8 5.800 4.300 7 8.500-4.300.4-7.500-3.600-7-8.500zM19 8.500c-3.300.8-5.800 4.300-7 8.500 4.300.4 7.500-3.600 7-8.500zM5 20.500h14"/>')],
    ['nhat-ky', 'Nhật ký', N('<path d="M6 3.500h11.500a1.500 1.500 0 0 1 1.500 1.500v14a1.500 1.500 0 0 1-1.500 1.500H6zM6 3.500v17M3.800 8H6M3.800 12H6M3.800 16H6M9.500 8.500h6M9.500 12h6M9.500 15.500h3.500"/>')],
    ['cua-toi', 'Của tôi', N('<circle cx="12" cy="8" r="4"/><path d="M4 20.500c.8-4.300 4-6.500 8-6.500s7.200 2.200 8 6.500"/>')]];
  const veThanh = (k) => { thanh.innerHTML = MUC.map(([m, t, i]) => `<a href="#${m}"${m === 'thuc-hanh' ? ' class="giua-t"' : ''}${m === k ? ' aria-current="page"' : ''}><i>${i}</i><span>${t}</span></a>`).join(''); };
  const KHU = ['Khám phá', 'Thực hành', 'Nhật ký', 'Của tôi'];
  const dau = (t, ve, phu = '') => `<header class="dau">${ve ? `<a class="ve" href="#${ve}" aria-label="Quay lại">‹</a>` : KHU.includes(t) ? '<img class="dau__an" src="/assets/an-tam-tai-nho-192.png" alt="" width="38" height="38">' : ''}<h1>${t}</h1>${phu ? `<p>${phu}</p>` : ''}</header>`;
  const hang = (ds) => `<ul class="hang">${ds.map(([h, t, m, u, ngoai]) => `<li><a href="${u}"${ngoai ? ' target="_blank" rel="noopener"' : ''}>${h[0] === '/' ? im(h, 48) : BT(h)}<span><b>${t}</b>${m ? `<small>${m}</small>` : ''}</span><i>›</i></a></li>`).join('')}</ul>`;
  // Biểu tượng nét: Lucide, giấy phép ISC (lucide.dev/license), nhúng thẳng để dùng khi mất mạng
  const NETV = { kinh: '<circle cx="11" cy="11" r="8"/><path d="m21 21-4.300-4.300"/>', chuy: '<circle cx="12" cy="12" r="10"/><path d="M12 8v4M12 16h.01"/>', matmang: '<path d="m2 2 20 20M5.800 5.800A7 7 0 0 0 9 19h8.500a4.500 4.500 0 0 0 1.300-.2M21.500 16.500A4.500 4.500 0 0 0 17.500 10h-1.800A7 7 0 0 0 10 5.100"/>', ngoi: '<circle cx="12" cy="5" r="2.500"/><path d="M12 9.500c-2.300 0-3.400 1.500-3.700 3.600L7 16.500M12 9.500c2.300 0 3.400 1.500 3.700 3.600l1.300 3.400M12 9.500v5.500M12 15c-3.500.300-7 1.800-7 3.500 0 1.400 1.600 2 3.500 2 2.500 0 4.500-1.500 7-2.500M12 15c3.500.300 7 1.800 7 3.500 0 1.400-1.600 2-3.500 2-1.200 0-2.300-.300-3.500-.900"/>', hat: '<circle cx="12.00" cy="2.50" r="1.600"/><circle cx="16.11" cy="3.84" r="1.600"/><circle cx="18.66" cy="7.34" r="1.600"/><circle cx="18.66" cy="11.66" r="1.600"/><circle cx="16.11" cy="15.16" r="1.600"/><circle cx="12.00" cy="16.50" r="1.600"/><circle cx="7.89" cy="15.16" r="1.600"/><circle cx="5.34" cy="11.66" r="1.600"/><circle cx="5.34" cy="7.34" r="1.600"/><circle cx="7.88" cy="3.84" r="1.600"/><path d="M12 18.100v1.400M10.500 22l1.500-2.500 1.500 2.500"/>', co: '<circle cx="13.500" cy="6.500" r="3.500"/><path d="M12.500 10.200V13c0 1.500-1 2-3 2.500-3 .700-4.500 2.500-4.500 5.500h14c0-3-1.500-4.800-4-5.500M6.500 3C5 4.200 4.300 5.800 4.300 7.800M6.500 3 3.900 3.300M6.500 3l.400 2.600"/>', vuon: '<circle cx="12" cy="4.500" r="2"/><path d="M4.500 4.500 9.500 9h5l5-4.500M9.500 9l.500 6-2 6.500M14.500 9l-.500 6 2 6.500M10 15h4"/>', giuong: '<path d="M3 5v15M3 16.500h18V20M21 16.500V13a3 3 0 0 0-3-3h-7v6.500"/><circle cx="7" cy="12.500" r="1.800"/>', amd: '<circle cx="12" cy="12" r="9"/><path d="M12 3a4.500 4.500 0 0 1 0 9 4.500 4.500 0 0 0 0 9"/><circle cx="12" cy="7.500" r=".700"/><circle cx="12" cy="16.500" r=".700"/>', bung: '<path d="M8 3c.500 4-2 6-2 10.500S8 20 8 21M16 3c-.500 4 2 6 2 10.500S16 20 16 21M12 15.500v.010M9.500 12a3.600 3.600 0 0 1 5 0M9.500 19a3.600 3.600 0 0 0 5 0"/>', nn: '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c5 5.300 5 12.700 0 18M12 3c-5 5.300-5 12.700 0 18"/>', nen: '<path d="M20.500 14.300A8.500 8.500 0 1 1 9.700 3.500a7 7 0 0 0 10.800 10.800z"/>', nhac: '<path d="M9 18V5l11-2v13"/><circle cx="6.500" cy="18" r="2.500"/><circle cx="17.500" cy="16" r="2.500"/>', lai: '<path d="M3 12a9 9 0 1 0 3-6.700L3 8"/><path d="M3 3v5h5"/>', mam: '<path d="M7 20h10"/><path d="M10 20c5.500-2.500.800-6.400 3-10"/><path d="M9.500 9.400c1.100.800 1.800 2.200 2.300 3.700-2 .400-3.500.400-4.800-.300-1.200-.600-2.300-1.900-3-4.200 2.800-.500 4.400 0 5.500.800z"/><path d="M14.100 6a7 7 0 0 0-1.100 4c1.900-.100 3.300-.600 4.300-1.400 1-1 1.600-2.300 1.700-4.600-2.700.100-4 1-4.900 2z"/>', sao: '<path d="M11.525 2.295a.530.530 0 0 1 .950 0l2.310 4.679a2.123 2.123 0 0 0 1.595 1.160l5.166.756a.530.530 0 0 1 .294.904l-3.736 3.638a2.123 2.123 0 0 0-.611 1.878l.882 5.140a.530.530 0 0 1-.771.560l-4.618-2.428a2.122 2.122 0 0 0-1.973 0L6.396 21.010a.530.530 0 0 1-.770-.560l.881-5.139a2.122 2.122 0 0 0-.611-1.879L2.160 9.795a.530.530 0 0 1 .294-.906l5.165-.755a2.122 2.122 0 0 0 1.597-1.160z"/>', qr: '<rect width="5" height="5" x="3" y="3" rx="1"/><rect width="5" height="5" x="16" y="3" rx="1"/><rect width="5" height="5" x="3" y="16" rx="1"/><path d="M21 16h-3a2 2 0 0 0-2 2v3"/><path d="M21 21v.010"/><path d="M12 7v3a2 2 0 0 1-2 2H7"/><path d="M3 12h.010"/><path d="M12 3h.010"/><path d="M12 16v.010"/><path d="M16 12h1"/><path d="M21 12v.010"/><path d="M12 21v-1"/>', tai: '<path d="M12 15V3"/><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><path d="m7 10 5 5 5-5"/>', anh2: '<rect width="18" height="18" x="3" y="3" rx="2"/><circle cx="9" cy="9" r="2"/><path d="m21 15-3.086-3.086a2 2 0 0 0-2.828 0L6 21"/>', xich: '<path d="M10 13a5 5 0 0 0 7.540.540l3-3a5 5 0 0 0-7.070-7.070l-1.720 1.710"/><path d="M14 11a5 5 0 0 0-7.540-.540l-3 3a5 5 0 0 0 7.070 7.070l1.710-1.710"/>', dong: '<path d="M18 6 6 18"/><path d="m6 6 12 12"/>', but: '<path d="M21.174 6.812a1 1 0 0 0-3.986-3.987L3.842 16.174a2 2 0 0 0-.5.83l-1.321 4.352a.5.5 0 0 0 .623.622l4.353-1.32a2 2 0 0 0 .83-.497z"/><path d="m15 5 4 4"/>', cham: '<circle cx="12" cy="12" r="1"/><circle cx="19" cy="12" r="1"/><circle cx="5" cy="12" r="1"/>', anh: '<path d="M13.997 4a2 2 0 0 1 1.76 1.05l.486.9A2 2 0 0 0 18.003 7H20a2 2 0 0 1 2 2v9a2 2 0 0 1-2 2H4a2 2 0 0 1-2-2V9a2 2 0 0 1 2-2h1.997a2 2 0 0 0 1.759-1.048l.489-.904A2 2 0 0 1 10.004 4z"/><circle cx="12" cy="13" r="3"/>', tho: '<path d="M12.8 19.6A2 2 0 1 0 14 16H2"/><path d="M17.5 8a2.5 2.5 0 1 1 2 4H2"/><path d="M9.8 4.4A2 2 0 1 1 11 8H2"/>', vd: '<path d="M4 16v-2.38C4 11.5 2.97 10.5 3 8c.03-2.72 1.49-6 4.5-6C9.37 2 10 3.8 10 5.5c0 3.11-2 5.66-2 8.68V16a2 2 0 1 1-4 0"/><path d="M20 20v-2.38c0-2.12 1.03-3.12 1-5.62-.03-2.72-1.49-6-4.5-6C14.63 6 14 7.8 14 9.5c0 3.11 2 5.66 2 8.68V20a2 2 0 1 0 4 0"/><path d="M16 17h4"/><path d="M4 13h4"/>', an: '<path d="M11.248 3c.273.1.808.53.747 1.36-.05.83-.938 1.2-.989 2.02-.06.78.333 1.24.727 1.62"/><path d="M16.252 3c.268.1.794.53.745 1.36-.06.83-.923 1.2-.993 2.02-.05.78.338 1.24.725 1.62"/><path d="M19.5 12 22 6"/><path d="M4 12a1 1 0 0 0-.99 1.133A9 9 0 0 0 12 21a9 9 0 0 0 8.99-7.867A1 1 0 0 0 20 12z"/><path d="M6.252 3c.268.1.794.53.745 1.36-.06.83-.923 1.2-.993 2.02-.05.78.338 1.24.735 1.62"/><path d="M7 21h10"/>', ds: '<path d="M11 14h2a2 2 0 0 0 0-4h-3c-.6 0-1.1.2-1.4.6L3 16"/><path d="m14.45 13.39 5.05-4.694C20.196 8 21 6.85 21 5.75a2.75 2.75 0 0 0-4.797-1.837.276.276 0 0 1-.406 0A2.75 2.75 0 0 0 11 5.75c0 1.2.802 2.248 1.5 2.946L16 11.95"/><path d="m2 15 6 6"/><path d="m7 20 1.6-1.4c.3-.4.8-.6 1.4-.6h4c1.1 0 2.1-.4 2.8-1.2l4.6-4.4a1 1 0 0 0-2.75-2.91"/>', th: '<path d="M4 19.5v-15A2.5 2.5 0 0 1 6.5 2H19a1 1 0 0 1 1 1v18a1 1 0 0 1-1 1H6.5a1 1 0 0 1 0-5H20"/><path d="M8.62 9.8A2.25 2.25 0 1 1 12 6.836a2.25 2.25 0 1 1 3.38 2.966l-2.626 2.856a.998.998 0 0 1-1.507 0z"/>', nk: '<path d="M13.4 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2v-7.4"/><path d="M2 6h4"/><path d="M2 10h4"/><path d="M2 14h4"/><path d="M2 18h4"/><path d="M21.378 5.626a1 1 0 1 0-3.004-3.004l-5.01 5.012a2 2 0 0 0-.506.854l-.837 2.87a.5.5 0 0 0 .62.62l2.87-.837a2 2 0 0 0 .854-.506z"/>', lich: '<path d="M8 2v3"/><path d="M16 2v3"/><rect x="3" y="3" width="18" height="18" rx="2"/><path d="M3 9h18"/><path d="m9 15 2 2 4-4"/>', chuong: '<path d="M10.268 21a2 2 0 0 0 3.464 0"/><path d="M3.262 15.326A1 1 0 0 0 4 17h16a1 1 0 0 0 .74-1.673C19.41 13.956 18 12.499 18 8A6 6 0 0 0 6 8c0 4.499-1.411 5.956-2.738 7.326"/>', nguoi: '<path d="M17.925 20.056a6 6 0 0 0-11.851.001"/><circle cx="12" cy="11" r="4"/><circle cx="12" cy="12" r="10"/>', bando: '<path d="M14.106 5.553a2 2 0 0 0 1.788 0l3.659-1.83A1 1 0 0 1 21 4.619v12.764a1 1 0 0 1-.553.894l-4.553 2.277a2 2 0 0 1-1.788 0l-4.212-2.106a2 2 0 0 0-1.788 0l-3.659 1.83A1 1 0 0 1 3 19.381V6.618a1 1 0 0 1 .553-.894l4.553-2.277a2 2 0 0 1 1.788 0z"/><path d="M15 5.764v15"/><path d="M9 3.236v15"/>', hoc: '<path d="M21.42 10.922a1 1 0 0 0-.019-1.838L12.83 5.18a2 2 0 0 0-1.66 0L2.6 9.08a1 1 0 0 0 0 1.832l8.57 3.908a2 2 0 0 0 1.66 0z"/><path d="M22 10v6"/><path d="M6 12.5V16a6 3 0 0 0 12 0v-3.5"/>', luu: '<path d="M17 3a2 2 0 0 1 2 2v15a1 1 0 0 1-1.496.868l-4.512-2.578a2 2 0 0 0-1.984 0l-4.512 2.578A1 1 0 0 1 5 20V5a2 2 0 0 1 2-2z"/>', dat: '<path d="M16 18h6"/><path d="M16 2v3"/><path d="M19 15v6"/><path d="M21 11.5V5a2 2 0 0 0-2-2H5a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h8.3"/><path d="M3 9h18"/><path d="M8 2v3"/>', hoi: '<path d="M2.992 16.342a2 2 0 0 1 .094 1.167l-1.065 3.29a1 1 0 0 0 1.236 1.168l3.413-.998a2 2 0 0 1 1.099.092 10 10 0 1 0-4.777-4.719"/>', tay: '<path d="M18 11V6a2 2 0 0 0-2-2 2 2 0 0 0-2 2"/><path d="M14 10V4a2 2 0 0 0-2-2 2 2 0 0 0-2 2v2"/><path d="M10 10.5V6a2 2 0 0 0-2-2 2 2 0 0 0-2 2v8"/><path d="M18 8a2 2 0 1 1 4 0v6a8 8 0 0 1-8 8h-2c-2.8 0-4.5-.86-5.99-2.34l-3.6-3.6a2 2 0 0 1 2.83-2.82L7 15"/>', la: '<path d="M11 20a10 10 0 0 0 10-10 25.9 25.9 0 0 0-1.04-7.281 1 1 0 0 0-1.755-.325C15.833 5.5 13 5.5 9.8 6.1A7 7 0 0 0 11 20"/><path d="M2 21a5 5 0 0 1 2.911-4.544C7.613 15.212 8.351 15.24 11 13"/>', nhom: '<path d="M14 21a6 6 0 0 0-12 0"/><path d="M22 17a6 6 0 0 0-6-6 4 4 0 1 0-3.2-6.4"/><circle cx="8" cy="11" r="4"/>', sk: '<path d="M12.127 21H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2v5.125"/><path d="M14.62 17.8A2.25 2.25 0 1 1 18 14.836a2.25 2.25 0 1 1 3.38 2.966l-2.626 2.856a.998.998 0 0 1-1.507 0z"/><path d="M16 2v3"/><path d="M3 9h18"/><path d="M8 2v3"/>', chu: '<path d="m15 16 2.536-7.328a1.02 1.02 1 0 1 1.928 0L22 16"/><path d="M15.697 14h5.606"/><path d="m2 16 4.039-9.69a.5.5 0 0 1 .923 0L11 16"/><path d="M3.304 13h6.392"/>', khien: '<path d="M20 13c0 5-3.5 7.5-7.66 8.95a1 1 0 0 1-.67-.01C7.5 20.5 4 18 4 13V6a1 1 0 0 1 1-1c2 0 4.5-1.2 6.24-2.72a1.17 1.17 0 0 1 1.52 0C14.51 3.81 17 5 19 5a1 1 0 0 1 1 1z"/><path d="m9 12 2 2 4-4"/>', dt: '<rect x="6" y="2" width="12" height="20" rx="2" ry="2"/><path d="M12 18h.01"/>', gopy: '<path d="M22 17a2 2 0 0 1-2 2H6.828a2 2 0 0 0-1.414.586l-2.202 2.202A.71.71 0 0 1 2 21.286V5a2 2 0 0 1 2-2h16a2 2 0 0 1 2 2z"/><path d="M7.5 9.5c0 .687.265 1.383.697 1.844l3.009 3.264a1.14 1.14 0 0 0 .407.314 1 1 0 0 0 .783-.004 1.14 1.14 0 0 0 .398-.31l3.008-3.264A2.77 2.77 0 0 0 16.5 9.5 2.5 2.5 0 0 0 12 8a2.5 2.5 0 0 0-4.5 1.5"/>', chia: '<circle cx="18" cy="5" r="3"/><circle cx="6" cy="12" r="3"/><circle cx="18" cy="19" r="3"/><line x1="8.59" x2="15.42" y1="13.51" y2="17.49"/><line x1="15.41" x2="8.59" y1="6.51" y2="10.49"/>', tin: '<circle cx="12" cy="12" r="10"/><path d="M12 16v-4"/><path d="M12 8h.01"/>', toi: '<path d="m9 18 6-6-6-6"/>', nang: '<circle cx="12" cy="12" r="4"/><path d="M12 2v2"/><path d="M12 20v2"/><path d="m4.93 4.93 1.41 1.41"/><path d="m17.66 17.66 1.41 1.41"/><path d="M2 12h2"/><path d="M20 12h2"/><path d="m6.34 17.66-1.41 1.41"/><path d="m19.07 4.93-1.41 1.41"/>', the: '<path d="M13 19a4 4 0 0 0-8 0"/><path d="M16 10h2"/><path d="M16 14h2"/><circle cx="9" cy="12" r="3"/><rect x="2" y="5" width="20" height="14" rx="2"/>', khoa: '<circle cx="12" cy="16" r="1"/><rect x="3" y="10" width="18" height="12" rx="2"/><path d="M7 10V7a5 5 0 0 1 10 0v3"/>', vao: '<path d="m10 17 5-5-5-5"/><path d="M15 12H3"/><path d="M15 3h4a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2h-4"/>', tim: '<path d="M2 9.5a5.5 5.5 0 0 1 9.591-3.676.56.56 0 0 0 .818 0A5.49 5.49 0 0 1 22 9.5c0 2.29-1.5 4-3 5.5l-5.492 5.313a2 2 0 0 1-3 .019L5 15c-1.5-1.5-3-3.2-3-5.5"/><path d="M3.22 13H9.5l.5-1 2 4.5 2-7 1.5 3.5h5.27"/>', tich: '<path d="M20 6 9 17l-5-5"/>' };
  const nv = (k, r = 24) => `<svg class="nv" viewBox="0 0 24 24" width="${r}" height="${r}" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${NETV[k]}</svg>`;
  // Một kiểu cho mọi lúc trống, đang mở, thiếu mạng, có lỗi: biểu tượng, một câu, nút nếu có việc để làm
  const TT = (k, t, nut = '') => `<div class="tthai"${k === 'cho' ? ' role="status"' : ''}>${nv({ trong: 'la', cho: 'tho', mang: 'matmang', loi: 'chuy' }[k], 26)}<p>${t}</p>${nut}</div>`;
  const BT = (k, r = 26) => `<span class="bt">${nv(k, r)}</span>`, NETBAI = { 'chin-dong-tac': 'nang', 'NS-001': 'vuon', 'quan-sat-tho': 'tho', 'TH-002': 'co', 'TT-003': 'la', 'KH-002': 'bung', 'bua-an': 'an', 'buoi-toi': 'nen', 'TT-002': 'giuong', 'biet-on': 'tim' }, NETTRU = { 'hoi-tho': 'tho', 'van-dong': 'vd', 'an-uong': 'an', 'duong-sinh': 'ds', 'tam-hon': 'th' };
  const hangN = (ds) => `<ul class="hang hang--n">${ds.map(([h, t, m, u, ngoai]) => { const r = `${nv(h)}<span><b>${t}</b>${m ? `<small>${m}</small>` : ''}</span>${nv('toi', 20)}`; return `<li>${u[0] === '@' ? `<button ${u.slice(1)}>${r}</button>` : `<a href="${u}"${ngoai ? ' target="_blank" rel="noopener"' : ''}>${r}</a>`}</li>`; }).join('')}</ul>`;
  const AN = '<p class="an an--1">Không thay thế chẩn đoán y khoa. Khẩn cấp gọi <a href="tel:115">115</a></p>', PHAPLY = () => `<p class="an an--1"><a href="${D.link.rieng}" target="_blank" rel="noopener">Quyền riêng tư</a></p>`;

  /* ---- Màn chào, cài app ---- */
  const coSo = () => Object.values(kho.ngay).some(coGi);
  // Màn mở đầu theo hình thứ hai Thầy Nhơn gửi 02/01/2027: cảnh, logo, dải cọ, hình thẻ tách bằng anh-goc/app/mo-dau/tach.py; chữ và nút là HTML.
  // Thẻ nào thì nhớ phần ấy (sau), đăng ký hoặc đăng nhập xong mở thẳng phần đó
  let sau = ''; const dich = () => { const h = sau || 'hom-nay'; sau = ''; return `#${h}`; };
  const NET = (d) => `<svg viewBox="0 0 32 32" width="32" height="32" fill="none" stroke="currentColor" stroke-width="1.700" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${d}</svg>`;
  /* ---- Chào đón: dùng tự do, chỉ hỏi muốn được gọi là gì, một lần (Thầy Nhơn chốt 02/01/2027, đề án SKTT-APP-MASTER-2027) ---- */
  const XH0 = 'Anh/Chị', XH = [XH0, 'Bạn', 'Anh', 'Chị', 'Cô', 'Chú', 'Bác'], KX = '-', xhCua = (g) => g.x || XH0;  // KX: không cần xưng hô, chỉ gọi tên
  const oTen = () => { const g = kho.goi || {}, x0 = xhCua(g), rieng = x0 !== KX && !XH.includes(x0); return `<label class="o-ten"><span class="an-chu">Tên gọi của bạn</span><input name="goi" maxlength="60" autocomplete="nickname" placeholder="Tên bạn muốn được gọi" value="${esc(g.t)}"></label>
    <fieldset class="xh"><legend>Xưng hô</legend><div>${XH.map((x) => `<label><input type="radio" name="xh" value="${x}"${x0 === x ? ' checked' : ''}><span>${x}</span></label>`).join('')}<label><input type="radio" name="xh" value="${KX}"${x0 === KX ? ' checked' : ''}><span>Không cần</span></label><label><input type="radio" name="xh" value="*"${rieng ? ' checked' : ''}><span>Tự ghi</span></label></div><input name="xhr" maxlength="20" aria-label="Xưng hô tự ghi" placeholder="Ví dụ: Ông, Bà, Em"${rieng ? '' : ' hidden'} value="${rieng ? esc(g.x) : ''}"></fieldset>`; };
  // Thương hiệu Thầy Nhơn luôn đứng trên, Không gian nằm dưới (Thầy chốt 02/01/2027). Chạm vào thì về trang chủ.
  // Cổng chào V2.0 (Thầy giao 02/01/2027, 16:27): trên là cảnh và lời chào, dưới là tên gọi. Không hỏi ngày sinh, địa chỉ, điện thoại, email.
  const chao = () => { const g = kho.goi || {}, x0 = xhCua(g), rieng = x0 !== KX && !XH.includes(x0); return `<form class="cong" id="fgoi" novalidate><div class="cong__canh"><img class="cong__nen" src="/assets/img/app/tru/hoi-tho-2.webp" alt="">
    <p class="cong__moi"><img src="/assets/an-tam-tai-nho-192.png" alt="Ấn triện Nguyễn Quý Nhơn" width="46" height="46">Chào mừng đến với<span class="cong__nn" role="group" aria-label="Language · Ngôn ngữ" data-rieng>${NN.map(([k, t]) => `<button type="button" data-nn="${k}" lang="${k}" aria-label="${t}" aria-pressed="${nn() === k}">${k.toUpperCase()}</button>`).join('')}</span></p><h1><span>Không gian</span> <img src="/assets/img/app/ten-tinh-thuc.svg" alt="Sức khỏe Tỉnh thức Việt" width="396" height="180"></h1><p class="cong__loi">Một nơi để trở về, lắng nghe <br>và chăm sóc chính mình.</p></div>
    <div class="cong__hoi"><div class="cong__thay"><figure><img src="/assets/img/trang-chu/chan-dung-an-trien-480.webp" alt="Chân dung Thầy Nhơn" width="480" height="480"><figcaption>Nguyễn Quý Nhơn</figcaption></figure><p><b>Thầy Nhơn</b><span>Yoga Trị liệu &amp; Y học cổ truyền</span><small>Người sáng lập và đồng hành chuyên môn</small></p></div>
    <h2 id="cong-h">Nên xưng hô với Anh/Chị thế nào?</h2><div class="cong__ten" role="group" aria-labelledby="cong-h"><label><span class="an-chu">Xưng hô</span><select name="xh">${XH.map((x) => `<option${x0 === x ? ' selected' : ''}>${x}</option>`).join('')}<option value="*"${rieng ? ' selected' : ''}>Khác</option><option value="${KX}"${x0 === KX ? ' selected' : ''}>Không cần</option></select></label><label><span class="an-chu">Tên hoặc pháp danh</span><input name="goi" maxlength="60" autocomplete="nickname" placeholder="Tên hoặc pháp danh" value="${esc(g.t)}"></label></div><input name="xhr" maxlength="20" aria-label="Xưng hô khác" placeholder="Ví dụ: Ông, Bà, Sư cô"${rieng ? '' : ' hidden'} value="${rieng ? esc(g.x) : ''}">
    <button class="nut">Bắt đầu hành trình</button><a class="cong__tudo" href="#hom-nay" data-boqua>Khám phá tự do, không cần đăng ký</a>
    <footer><a href="#ket-noi" data-giuten>Kết nối thành viên</a><p>Thông tin chỉ lưu trên thiết bị này. <a href="${D.link.rieng}" target="_blank" rel="noopener">Quyền riêng tư</a></p></footer></div></form>`; };
  const giuTen = (f) => { const t = f.goi.value.trim(), x = f.xh.value === '*' ? f.xhr.value.trim() : f.xh.value; kho.goi = t || (x && ![XH0, KX].includes(x)) ? { t, x } : undefined; };
  const BIA = [['tru/hoi-tho-1', 'Hồ sen sớm', '50% 48%'], ['bia/1', 'Rừng tre', '50% 62%'], ['bia/3', 'Bình minh', '50% 34%'], ['bia/9', 'Cổng tre', '50% 48%'], ['tru/tam-hon-3', 'Bên cửa sổ', '50% 62%'], ['buoi/toi-1', 'Hồ đêm', '50% 52%']];
  const biaToi = () => BIA.find((x) => x[0] === kho.bia) || BIA[0], loiToi = () => (kho.loiToi ?? (kho.hs && kho.hs.loi)) || '';
  const tenGoiMan = () => dau('Chỉnh sửa hồ sơ', 'ho-so') + `<div class="ruot"><section class="the suaanh">${daiDien(88)}<div><label class="nut vien nut--nho chonanh">${nv('anh', 20)} Chọn ảnh<input type="file" accept="image/*" data-anh></label>${kho.anh ? '<button class="chu" type="button" data-boanh>Bỏ ảnh</button>' : ''}</div></section><form class="the" id="fgoi" data-hs novalidate>${oTen()}
      <label class="o-loi"><b>Pháp danh</b><input name="phap" maxlength="40" autocomplete="off" placeholder="Nếu có, sẽ hiện trên thẻ" value="${esc(kho.phapDanh)}"></label>
      <label class="o-loi"><b>Câu tôi tự nhắc mình</b><input name="loi" maxlength="90" autocomplete="off" placeholder="Để trống thì hiện câu của buổi" value="${esc(loiToi())}"></label>
      <fieldset class="chonbia"><legend>Ảnh bìa</legend><div>${BIA.map(([m, t, v]) => `<label><input type="radio" name="bia" value="${m}"${m === biaToi()[0] ? ' checked' : ''}><span><img src="${G}app/${m}.webp" alt="" style="object-position:${v}" loading="lazy">${t}</span></label>`).join('')}</div></fieldset>
      <button class="nut">Lưu</button>${kho.goi ? '<button class="chu" type="button" data-xoaten>Xóa tên gọi trên máy này</button>' : ''}</form><p class="an">Ảnh, tên và câu nhắc chỉ nằm trên máy này. Đây không phải tài khoản.</p></div>`;
  const giuHS = (f) => { giuTen(f); kho.loiToi = f.loi.value.trim(); kho.bia = f.bia.value; kho.phapDanh = f.phap.value.trim() || undefined; };
  const ketNoi = () => dau('Kết nối thành viên', kho.daChao ? 'cua-toi' : 'chao') + `<div class="ruot"><section class="the"><h2>Thành viên là tùy chọn</h2><p>Mọi bài miễn phí, lịch tập và nhật ký đều dùng được ngay, không cần tài khoản.</p><h3>Có tài khoản thì thêm</h3><ul class="cham"><li>Giữ nhật ký khi đổi máy, mở được trên nhiều máy.</li><li>Gửi câu hỏi cho Thầy Nhơn ngay trong app.</li><li>Tài liệu chuyên sâu, khi được Thầy Nhơn duyệt.</li></ul><h3>Điều được lưu</h3><p>Thông tin đăng ký. Nhật ký chỉ được lưu khi bạn cho phép, và Thầy Nhơn chỉ xem khi bạn cho phép thêm.</p></section><a class="nut" href="#tai-khoan/dang-ky">Tạo tài khoản</a><a class="nut vien" href="#tai-khoan/dang-nhap">Tôi đã có tài khoản</a><a class="chu" href="#hom-nay" data-boqua>Để sau</a><p class="an"><a href="${D.link.rieng}" target="_blank" rel="noopener">Quyền riêng tư</a></p></div>`;
  // Lời chào theo giờ trên máy; không đoán giới tính, không cắt tên
  // Lời chào đổi mỗi buổi, bốc ngẫu nhiên trên từng máy (Thầy giao 02/01/2027, 17:37). * là xưng hô và tên; chưa có tên thì bỏ phần ấy.
  const CHAO = { sang: ['Chào buổi sáng, *', 'Ngày mới an lành, *', 'Sáng nay thong thả nhé, *', 'Một ngày mới, chào *', 'Chúc * một sáng nhẹ nhàng', 'Mừng * ghé lại sáng nay'],
    trua: ['Chào buổi trưa, *', 'Trưa an lành, *', 'Nghỉ một chút nhé, *', 'Mừng * ghé lại trưa nay', 'Chúc * một trưa thong thả'],
    chieu: ['Chào buổi chiều, *', 'Chiều an lành, *', 'Chậm lại một chút nhé, *', 'Mừng * ghé lại chiều nay', 'Chúc * một chiều nhẹ nhàng'],
    toi: ['Buổi tối bình an, *', 'Chào buổi tối, *', 'Tối nay nghỉ ngơi nhé, *', 'Mừng * ghé lại tối nay', 'Chúc * một tối an yên'] };
  const CHAOEN = { sang: ['Good morning, *', 'A peaceful morning to you, *'], trua: ['A calm midday to you, *', 'Time for a short rest, *'], chieu: ['Good afternoon, *', 'Slow down a little, *'], toi: ['Good evening, *', 'A restful evening to you, *'] };
  const loiChao = () => { if (laAnh()) { const ds = CHAOEN[buoi4()], t = ((kho.goi || {}).t || '').trim(), m = ds[layCau().ch % ds.length]; return esc(t ? m.replace('*', () => t) : m.replace(', *', '')); } const c = kho.goi || {}, t = (c.t || '').trim(), x = c.x && c.x !== KX && (t || c.x !== XH0) ? c.x.toLowerCase() : '', ai = [x, t].filter(Boolean).join(' '), m = CHAO[buoi4()][layCau().ch % CHAO[buoi4()].length];
    return esc(ai ? m.replace('*', () => ai) : m.replace(/, (chào )?\*$/, '').replace('*', 'bạn')); };
  const buoc = (ds) => `<ol class="buoc">${ds.map((x) => `<li>${x}</li>`).join('')}</ol>`;
  const CHIA = '<svg class="ky" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-label="biểu tượng ô vuông có mũi tên lên"><path d="M8 9H5.500v12h13V9H16M12 15V3M8.500 6.500 12 3l3.500 3.500"/></svg>';
  const cai = () => {
    let r;
    if (caiRoi()) r = `<div class="the giua">${im(HINH.dt, 84)}<h2>App đã ở trên màn hình chính</h2><p>Lần sau bạn chạm biểu tượng người ngồi trên hoa sen để mở.</p></div>`;
    else if (trongMang) r = `<div class="the">${im(HINH.canhbao, 56)}<h2>Bạn đang mở trong Zalo hoặc Facebook</h2><p>Ở đây chưa cài được. Mở bằng trình duyệt trước:</p>${buoc(['Chạm nút <b>ba chấm</b> ở góc màn hình.', `Chọn <b>Mở bằng trình duyệt</b>${ios ? ' (Safari)' : ' (Chrome)'}.`, 'Làm tiếp theo lời chỉ ở trang ấy.'])}<button class="nut vien" data-chep-link>Hoặc chép địa chỉ app</button></div>`;
    else if (moiCai) r = `<div class="the giua">${im(HINH.dt, 84)}<h2>Cài app vào điện thoại</h2><p>Nhẹ máy, không tốn phí, mở được cả khi mất mạng.</p><button class="nut" data-cai>Cài app</button></div>`;
    else if (ios) r = `<div class="the"><h2>Trên iPhone, mở bằng Safari</h2>${buoc([`Chạm nút <b>Chia sẻ</b> ${CHIA}. Không thấy thì chạm nút ba chấm trước.`, 'Kéo xuống, chọn <b>Thêm vào MH chính</b>.', 'Chạm <b>Thêm</b> ở góc trên.'])}<p>Cài xong, hãy mở app từ màn hình chính rồi mới bắt đầu ghi chép.</p></div>`;
    else r = `<div class="the"><h2>Trên điện thoại Android, mở bằng Chrome</h2>${buoc(['Chạm nút <b>ba chấm</b> ở góc trên.', 'Chọn <b>Thêm vào màn hình chính</b> hoặc <b>Cài đặt ứng dụng</b>.', 'Chạm <b>Cài đặt</b>.'])}<p>Cài xong, mở app từ màn hình chính.</p></div>`;
    return dau('Đưa app ra màn hình', 'cai-dat') + `<div class="ruot">${r}<a class="nut${caiRoi() ? '' : ' vien'}" href="#hom-nay">${caiRoi() ? 'Vào app' : 'Để sau'}</a></div>`;
  };

  /* ---- Hôm nay ---- */
  const buoi = () => { const g = new Date().getHours(); return g >= 3 && g < 11 ? 'sang' : g < 18 && g >= 11 ? 'ngay' : 'toi'; };
  const KHOANG = [['sang', 'Sáng', 'nang'], ['ngay', 'Trong ngày', 'la'], ['toi', 'Tối', 'trang']];
  const CHINH = { sang: 'chin-dong-tac', ngay: 'quan-sat-tho', toi: 'buoi-toi' };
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
  const SANG_TOI = () => (buoi() === 'sang' ? 'chin-dong-tac' : 'buoi-toi');
  const CHINHTRU = { 'hoi-tho': () => 'quan-sat-tho', 'van-dong': () => 'NS-001', 'an-uong': () => 'bua-an', 'duong-sinh': SANG_TOI, 'tam-hon': () => 'biet-on' };
  const goiYBai = () => { const c = CHINH[buoi()]; if (!noTru(bai(c).tru)) return bai(c); const t = ['hoi-tho', 'van-dong', 'an-uong', 'tam-hon', 'duong-sinh'].find((x) => !noTru(x)); return t ? bai(CHINHTRU[t]()) : null; };
  const CU = [['chuong', 'Chuông', 'chuong'], ['hat', 'Chuỗi hạt', 'hat'], ['ban-do', 'Giải mã', 'bando'], ['nhac', 'Nhắc giờ', 'dongho']];
  const tuan = () => { const k = Object.keys(kho.ngay).sort()[0] || ma(), [y, m, d] = k.split('-').map(Number), t = new Date(); return Math.max(0, Math.floor((new Date(t.getFullYear(), t.getMonth(), t.getDate(), 12) - new Date(y, m - 1, d, 12)) / 864e5 / 7)); };
  /* ---- Ngày âm, ngày lễ ---- */
  const CAN = ['Giáp', 'Ất', 'Bính', 'Đinh', 'Mậu', 'Kỷ', 'Canh', 'Tân', 'Nhâm', 'Quý'], CHI = ['Tý', 'Sửu', 'Dần', 'Mão', 'Thìn', 'Tỵ', 'Ngọ', 'Mùi', 'Thân', 'Dậu', 'Tuất', 'Hợi'];
  const namAL = (t, a = AL(t)) => { const y = t.getFullYear() - (a.m >= 10 && t.getMonth() < 2 ? 1 : 0); return `${CAN[(y + 6) % 10]} ${CHI[(y + 8) % 12]}`; };
  const thangAL = (a) => `Tháng ${a.m === 1 ? 'Giêng' : a.m === 12 ? 'Chạp' : a.m}${a.nhuan ? ' nhuận' : ''}`;
  const LE_D = { '1/1': 'Tết Dương lịch', '27/2': 'Ngày Thầy thuốc Việt Nam', '8/3': 'Ngày Quốc tế Phụ nữ', '7/4': 'Ngày Sức khỏe Thế giới', '30/4': 'Ngày Thống nhất', '1/5': 'Ngày Quốc tế Lao động', '1/6': 'Ngày Quốc tế Thiếu nhi', '21/6': 'Ngày Quốc tế Yoga', '27/7': 'Ngày Thương binh Liệt sĩ', '2/9': 'Ngày Quốc khánh', '20/10': 'Ngày Phụ nữ Việt Nam', '20/11': 'Ngày Nhà giáo Việt Nam' };
  const LE_A = { '1/1': 'Tết Nguyên đán', '15/1': 'Rằm tháng Giêng', '10/3': 'Giỗ Tổ Hùng Vương', '15/4': 'Đại lễ Phật đản', '5/5': 'Tết Đoan ngọ', '15/7': 'Vu Lan báo hiếu', '15/8': 'Tết Trung thu', '8/12': 'Ngày Phật thành đạo' };
  const le = (t) => { const a = AL(t); return [LE_D[`${t.getDate()}/${t.getMonth() + 1}`], !a.nhuan && LE_A[`${a.d}/${a.m}`]].filter(Boolean).join(' · ') || (a.d === 1 ? 'Mùng Một' : a.d === 15 ? 'Ngày Rằm' : ''); };

  /* ---- Thẻ bìa mỗi ngày: trụ cột xoay theo ngày trong năm, câu và ảnh xoay theo vòng (đủ 73 câu mỗi trụ cột là trọn 365 ngày) ---- */
  // Hình năm trụ cột (Thầy Nhơn gửi 02/01/2027): mỗi trụ cột ba tấm, mỗi ngày một tấm khác
  const soNgay = (t = new Date()) => Math.round((new Date(t.getFullYear(), t.getMonth(), t.getDate(), 12) - new Date(t.getFullYear(), 0, 1, 12)) / 864e5), hinhTru = (id) => `${G}app/tru/${id}-${soNgay() % 3 + 1}.webp`, nhoTru = (t) => t.nho[soNgay() % 3];
  // Bộ 1.000 câu Thầy Nhơn gửi 02/01/2027, đã lọc (noi-dung/nhap_1000.py). D.cau: [mã, trụ cột, câu, buổi hợp, nhãn nguồn, [mã gần ý]]. Khách có ghi cảm nhận thì lần mở sau thường gặp câu hợp cảm nhận (D.hop).
  const may = (n) => { const u = new Uint32Array(1); crypto.getRandomValues(u); return Math.floor(u[0] / 4294967296 * n); };
  // Mỗi LẦN MỞ app là một câu khác, kể cả cùng một buổi (Thầy giao 02/01/2027, 19:09); đi lại giữa các khu thì giữ nguyên. Chưa gặp hết câu hợp buổi thì không lặp; câu cùng nguồn với ba câu vừa gặp cũng tránh.
  let phien = 0;
  const layCau = () => { const k = ma(), b = buoi4(), day = (kho.ngay[k] || {}).day || '', hop = D.hop[day], x = kho.cau, cu = phien && x && x.k === k && x.b === b && D.cau.find((c) => c[0] === x.id);
    if (cu) return { ...x, c: cu };
    const gap = kho.daGap || [], ganY = new Set(D.cau.filter((c) => gap.slice(-12).includes(c[0])).flatMap((c) => c[5])), nguon3 = gap.slice(-3).map((m) => (D.cau.find((c) => c[0] === m) || [])[4]).filter(Boolean), B = b[0] === 't' ? (b === 'toi' ? 'd' : 't') : b[0], hopBuoi = D.cau.filter((c) => !c[3] || c[3].includes(B));
    let ds = hopBuoi.filter((c) => !gap.includes(c[0])), vong = gap; const loc = (f) => { const r = ds.filter(f); if (r.length) ds = r; };
    if (!ds.length) { vong = gap.slice(-60); ds = hopBuoi.filter((c) => !vong.includes(c[0])); }
    loc((c) => !ganY.has(c[0])); loc((c) => !nguon3.includes(c[4])); if (hop && may(4)) loc((c) => hop.includes(c[1])); if (!may(4)) loc((c) => c[3]);
    const c = ds[may(ds.length)], cs = canhCua(b), cc = cs.map((_, n) => n).filter((n) => !x || x.b !== b || n !== x.canh); phien = 1; kho.cau = { k, b, id: c[0], ch: may(60), canh: cc.length ? cc[may(cc.length)] : 0 }; kho.daGap = [...vong, c[0]]; luu(); return { ...kho.cau, c }; };
  const loiNgay = (t) => { const { c } = layCau(); return { tru: c[1], loi: c[2], nguon: c[4], anh: `${G}app/tru/${c[1]}-${soNgay(t) % 3 + 1}.webp` }; };
  // Cảnh theo giờ trong ngày: [hình, điểm nhìn, 1 = nền tối, chữ sáng]; mỗi ngày đổi một cảnh
  const CANH = { sang: [['tru/hoi-tho-1', '50% 52%'], ['tru/hoi-tho-3', '50% 62%']], trua: [['bia/9', '50% 42%'], ['bia/10', '50% 40%'], ['tru/tam-hon-3', '50% 62%']], chieu: [['bia/3', '50% 22%'], ['bia/18', '50% 30%']], toi: [['buoi/toi-1', '50% 52%', 1], ['buoi/toi-3', '50% 62%', 1]] };
  // Cảnh Thầy Nhơn dựng thêm: chỉ cần thêm tệp site/assets/img/app/canh/<buổi>-<số>.webp (anh-goc/app/canh.py), app_thu.py tự gom vào D.canh
  const canhCua = (b) => [...(D.canh[b] || []), ...CANH[b]];
  const buoi4 = () => { const g = new Date().getHours(); return g >= 3 && g < 11 ? 'sang' : g >= 11 && g < 14 ? 'trua' : g >= 14 && g < 18 ? 'chieu' : 'toi'; };
  const tenNgay = (t) => `${THU[t.getDay()]}, ngày ${t.getDate()} tháng ${t.getMonth() + 1} năm ${t.getFullYear()}`;
  const trichDan = (q) => `<figure class="trich"><blockquote>${q.loi.map(esc).join('<br>')}</blockquote><figcaption>${esc(q.nguon)}</figcaption></figure>`;
  const dauBuoi = (k) => [...new Set((kho.ngay[k] ? kho.ngay[k].lam : []).map(buoiCua))];
  const cham3 = (k) => { const co = dauBuoi(k); return `<i class="cham3">${['sang', 'ngay', 'toi'].map((b) => (co.includes(b) ? `<u class="c-${b}"></u>` : '')).join('')}</i>`; };
  const buoiCua = (x) => { if (x.k) return x.k; const g = parseInt(x.g, 10); return g >= 3 && g < 11 ? 'sang' : g >= 11 && g < 18 ? 'ngay' : 'toi'; };
  const tuanNay = () => { const t = new Date(), l = (t.getDay() + 6) % 7; return `<ul class="tuan7" aria-label="Tuần này">${['Hai', 'Ba', 'Tư', 'Năm', 'Sáu', 'Bảy', 'CN'].map((n, i) => { const d = lui(l - i), k = ma(d), a = AL(d), nd = `<small>${n}</small><b>${d.getDate()}</b><em>${a.d === 1 ? `1/${a.m}` : a.d}</em>${cham3(k)}`; return `<li${k === ma() ? ' class="nay"' : ''}>${k <= ma() ? `<a href="#lich/${k}">${nd}</a>` : `<span>${nd}</span>`}</li>`; }).join('')}</ul>`; };
  const tenGoi = () => (kho.goi && kho.goi.t) || (kho.hs && kho.hs.ten) || (kho.tk && kho.tk.ten) || '';
  const daiDien = (r) => (kho.anh ? `<img class="daidien" src="${kho.anh}" alt="" width="${r}" height="${r}">` : tenGoi() ? `<span class="daidien" style="width:${r}px;height:${r}px;font-size:${Math.round(r * .44)}px" aria-hidden="true">${esc(tenGoi().trim().split(/\s+/).pop()[0].toUpperCase())}</span>` : `<span class="daidien" style="width:${r}px;height:${r}px" aria-hidden="true"><svg viewBox="0 0 24 24" width="${Math.round(r * .6)}" height="${Math.round(r * .6)}" fill="none" stroke="currentColor" stroke-width="1.700" stroke-linecap="round"><circle cx="12" cy="8" r="4"/><path d="M4 20.500c.8-4.300 4-6.500 8-6.500s7.200 2.200 8 6.500"/></svg></span>`);

  /* ---- Bài viết: nhật ký mới lấy thẳng từ web (Thầy Nhơn đăng bài là app có), giữ bản gần nhất để đọc danh sách khi mất mạng ---- */
  let bv = null, bvLuc = 0, bvLoi = false;
  try { bv = JSON.parse(localStorage.getItem('app-bv')); } catch { /* chưa có */ }
  const layBV = async () => {
    if (Date.now() - bvLuc < 6e5) return; bvLuc = Date.now();
    try { const r = await fetch('/api/cong-dong/bai'); if (!r.ok) throw 0; const ds = (await r.json()).bai.map((x) => ({ ten: x.tieu_de, tom: x.tom_tat || '', anh: (x.anh || [])[0] || '', url: `/cong-dong/bai?id=${x.id}`, luc: x.tao_luc, n: x.ngay })).sort((a, b) => (a.luc < b.luc ? 1 : -1)).slice(0, 20);
      const cu = JSON.stringify(bv); bv = ds; bvLoi = false; try { localStorage.setItem('app-bv', JSON.stringify(ds)); } catch { /* đầy */ } if (cu !== JSON.stringify(ds) && /^#?(hom-nay|bai-viet|kham-pha|tin)?$/.test(location.hash)) giuCho(() => {}); } catch { bvLuc = 0; if (!bvLoi) { bvLoi = true; if (location.hash === '#bai-viet') giuCho(() => {}); } }
  };
  const dsBV = (ds) => `<ul class="baiviet">${ds.map((x) => `<li><a href="${x.url}" target="_blank" rel="noopener">${x.anh ? `<img src="${esc(x.anh)}" alt="" width="104" height="104" loading="lazy">` : `<span class="trong">${im(HINH.sen, 60)}</span>`}<span><b>${esc(x.ten)}</b><small>${esc(x.tom)}</small></span></a></li>`).join('')}</ul>`;
  const baiViet = () => dau('Thư viện', 'kham-pha') + `<div class="ruot">${bv && bv.length ? `<h2 class="muc-t">Nhật ký Thầy Nhơn</h2>${dsBV(bv)}` : (bvLoi || !navigator.onLine ? TT('mang', 'Nhật ký cần có mạng để tải lần đầu.') : TT('cho', 'Đang mở nhật ký…'))}<h2 class="muc-t">Năm trụ cột sức khỏe tự thân</h2>${dsBV(D.doc)}</div>`;

  const NET2 = (d) => `<svg viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" stroke-width="1.800" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${d}</svg>`;
  const MAT = { khoe: 'M8 14.200c1.200 1.800 2.500 2.600 4 2.600s2.800-.8 4-2.600', vua: 'M8.300 15.500h7.400', met: 'M8 16.800c1.200-1.600 2.500-2.300 4-2.300s2.800.7 4 2.300' };
  // Cảm nhận hằng ngày, Thân và Tâm (V3.0, Thầy duyệt 02/01/2027): thẻ gọn ở Hôm nay, ghi ở màn riêng. Mã cũ giữ nguyên nghĩa; 'ban' là mức thêm mới
  const THAN3 = [['khoe', 'Khỏe khoắn'], ['vua', 'Bình thường'], ['met', 'Mệt mỏi']], TAM3 = [['an', 'Bình an'], ['ban', 'Bận tâm'], ['lo', 'Nặng lòng']];
  const tenMuc = (ds, v) => (ds.find((x) => x[0] === v) || [0, v === 'vua' ? 'Vừa' : ''])[1];
  const camNhan = () => { const n = nay(), co = [n.day && `Thân: ${tenMuc(THAN3, n.day).toLowerCase()}`, n.long && `Tâm: ${tenMuc(TAM3, n.long).toLowerCase()}`].filter(Boolean); return `<section class="camn"><div><h2>Hôm nay bạn thế nào?</h2><p>${co.length ? co.join(' <br>') : 'Dừng lại một chút, lắng nghe mình.'}</p></div><a class="nut vien" href="#ghi-nhan">${co.length ? 'Sửa' : 'Ghi nhận'}</a><a class="chu" href="#nhat-ky">Nhật ký của tôi</a></section>`; };
  const ghiNhan = () => { const n = nay(), nhom = (q, t, ds, v) => `<fieldset class="the chon4"><legend>${t}</legend><div>${[...ds, ['', 'Chưa muốn ghi']].map(([m, tm], i) => `<label><input type="radio" name="${q}" value="${m}"${(v || '') === m && (v || n.day || n.long) ? ' checked' : ''}><span>${i < 3 ? NET2(`<circle cx="12" cy="12" r="9"/><path d="M9 9.800v.3M15 9.800v.3"/><path d="${MAT[['khoe', 'vua', 'met'][i]]}"/>`) : ''}${tm}</span></label>`).join('')}</div></fieldset>`;
    return dau('Hôm nay bạn thế nào?', 'hom-nay') + `<div class="ruot"><form id="fcn" class="fcn" novalidate>${nhom('than', 'Thân', THAN3, n.day)}${nhom('tam', 'Tâm', TAM3, n.long)}
      <label class="the ghichu"><b>Ghi chú, nếu muốn</b><textarea name="ghi" rows="3" maxlength="1900" placeholder="Một điều bạn nhận ra hôm nay">${esc(n.ghi || '')}</textarea></label>
      ${kho.nkMay ? '' : `<fieldset class="the chon4 chon4--luu"><legend>Bạn có muốn app giữ lại không?</legend><div><label><input type="radio" name="giu" value="1"><span>Giữ trên máy này</span></label><label><input type="radio" name="giu" value="0"><span>Không lưu</span></label></div><p class="nho">Ai dùng chung máy này có thể mở xem. Xóa dữ liệu trình duyệt thì mất. Bạn đổi ý lúc nào cũng được.</p></fieldset>`}
      <p class="loi" role="alert"></p><button class="nut">Lưu ghi nhận</button><a class="chu" href="#hom-nay">Bỏ qua</a></form><p class="an">${kho.nkMay ? `Đang lưu trên máy này${kho.tk && choLuu() ? ' và trong tài khoản của bạn' : ''}. ` : ''}Đây là điều bạn tự cảm nhận, không phải đánh giá bệnh.</p>${AN}</div>`; };
  /* ---- Cỡ chữ: chuẩn, lớn, rất lớn; nhớ trên máy ---- */
  const CO = [['100', 'Chuẩn'], ['120', 'Lớn'], ['140', 'Rất lớn']], datChu = () => { const g = document.documentElement; g.dataset.chu = kho.chu || '100'; g.toggleAttribute('data-chuto', parseFloat(getComputedStyle(g).fontSize) > 24); };  // data-chuto: máy phóng chữ quá 150%
  const coChu = () => dau('Cỡ chữ', 'cai-dat') + `<div class="ruot"><fieldset class="the chon4"><legend>Chọn cỡ dễ đọc với bạn</legend><div class="chon3">${CO.map(([v, t]) => `<label><input type="radio" name="cochu" value="${v}"${(kho.chu || '100') === v ? ' checked' : ''}><span>${t}</span></label>`).join('')}</div></fieldset><section class="the"><h2>Đọc thử</h2><p>Dừng lại một chút, lắng nghe hơi thở của mình.</p></section><p class="an">Cỡ chữ đổi ngay và chỉ nhớ trên máy này.</p></div>`;
  const tinMoi = () => [...D.tin.filter((x) => !x.het || new Date(x.het) > new Date()), ...(bv || []).slice(0, 3).map((x) => ({ nhan: 'Nhật ký hành trình', ten: x.ten, anh: x.anh, url: x.url }))];
  const dsTin = (ds) => `<ul class="dstin">${ds.map((x) => `<li><a href="${x.url}" target="_blank" rel="noopener">${x.anh ? `<img src="${esc(x.anh)}" alt="" width="76" height="76" loading="lazy">` : ''}<span><small>${esc(x.nhan)}</small><b>${esc(x.ten)}</b></span></a></li>`).join('')}</ul>`;
  const tinMan = () => dau('Thông tin mới', 'hom-nay') + `<div class="ruot">${dsTin(tinMoi())}</div>`;
  // Sáu ô: năm trụ cột đúng thứ tự, ô cuối là Tổng quan, KHÔNG phải trụ cột thứ sáu
  const cacTru = () => `<ul class="tru6">${D.tru.map((t) => `<li><a href="#tru/${t.id}"><img src="${nhoTru(t)}" data-tru="${t.id}" alt="" width="440" height="330"><b>${t.ngan}</b></a></li>`).join('')}<li class="tru6__tong"><a href="/suc-khoe-tu-than/nam-tru-cot/" target="_blank" rel="noopener"><i><svg viewBox="0 0 64 64" width="60" height="60" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="32" cy="32" r="19"/>${Array.from({ length: 5 }, (_, i) => { const g = i * 1.25664 - 1.5708; return `<circle cx="${(32 + 19 * Math.cos(g)).toFixed(1)}" cy="${(32 + 19 * Math.sin(g)).toFixed(1)}" r="6.500" fill="var(--nhat)"/>`; }).join('')}<circle cx="32" cy="32" r="4" fill="currentColor"/></svg></i><b>Hiểu 5 trụ cột</b></a></li></ul>`;
  const truLon = () => `<ul class="trulon">${D.tru.map((t, i) => `<li${noTru(t.id) ? ' class="xong"' : ''}><a href="#tru/${t.id}"><img src="${i ? nhoTru(t) : hinhTru(t.id)}" alt="" width="900" height="985" loading="lazy"><b>${t.ten}${noTru(t.id) ? '<small>Hôm nay đã chăm</small>' : ''}</b></a></li>`).join('')}</ul>`;
  const CONGCU = () => [['bando', 'Bản đồ sức khỏe', '#ban-do'], ['amd', 'Thể trạng âm dương', '#ban-do/am-duong'], ['hoc', 'Thư viện', '#bai-viet']];
  const congCu = () => `<ul class="cc3">${CONGCU().map(([h, t, u]) => `<li><a href="${u}">${h[0] === '/' ? im(h, 46) : BT(h)}<b>${t}</b></a></li>`).join('')}</ul>`;
  // Màn Hôm nay V2.0 (Thầy giao 02/01/2027, 16:27). Vùng tĩnh: cảnh theo giờ, lời chào, thông điệp, một bài để bắt đầu; KHÔNG chen sự kiện, quảng bá vào đây. Vùng động ở dưới.
  const vungTinh = (c, da) => { const d = new Date(), cn = loiNgay(d), a = AL(d), l = le(d), b = buoi4(), cs = canhCua(b), [h, vt, toi] = cs[(kho.cau.canh || 0) % cs.length]; return `<section class="tinh tinh--${b}${toi ? ' tinh--dem' : ''}"><img class="tinh__canh" src="${G}app/${h}.webp" style="object-position:${vt}" alt="" width="900" height="985">
      <header><a class="nhathay" href="/" target="_blank" rel="noopener"><img src="/assets/an-tam-tai-nho-192.png" alt="" width="40" height="40"><span><b>Sức khỏe Tỉnh thức Việt</b><small>cùng Thầy Nhơn</small></span></a><a href="#tin" aria-label="Thông tin mới">${NET2('<path d="M6 16.500V11a6 6 0 0 1 12 0v5.500l1.500 2h-15zM10 21h4"/>')}</a><a href="#cua-toi" aria-label="Của tôi">${daiDien(36)}</a></header>
      <div class="tinh__chao"><h1>${loiChao()}</h1><p>${THU[d.getDay()]}, ${d.getDate()}/${d.getMonth() + 1} · ${a.d} ${thangAL(a).toLowerCase()} âm lịch${l ? ` · ${l}` : ''}</p></div>
      <div class="tinh__to"><div class="tinh__loi${cn.loi.length > 88 ? ' tinh__loi--dai' : cn.loi.length < 52 ? ' tinh__loi--ngan' : ''}"><p><small>Thông điệp ${{ sang: 'buổi sáng', trua: 'buổi trưa', chieu: 'buổi chiều', toi: 'buổi tối' }[b]}</small>${esc(cn.loi)}${cn.nguon ? `<small class="tinh__nguon">${esc(cn.nguon)}</small>` : ''}</p><a href="#chia-se/loi" aria-label="Chia sẻ thông điệp">${NET2('<path d="M12 15V4M8 7.500 12 3.500l4 4M5 12v7.500h14V12"/>')}</a></div>
        <div class="tinh__tap">${im(c.anh, 64)}<p><small>Một ngày tỉnh thức</small><b>${c.ten}</b><span>${c.phut}${da ? ' · Đã tập' : ''}</span></p><a class="nut" href="#tap/${c.id}" aria-label="${da ? 'Tập lại' : 'Bắt đầu thực hành'}: ${c.ten}">${da ? 'Tập lại' : 'Bắt đầu thực hành'}</a></div></div></section>`; };
  const homNay = () => {
    const c = goiYBai() || bai('quan-sat-tho'), da = nay().lam.some((y) => y.b === c.id);
    return `${vungTinh(c, da)}<div class="ruot ruot--hn"><section class="khoi khoi--tru"><div><h2>Chăm sóc mình mỗi ngày</h2><p class="nho">Năm trụ cột sức khỏe tự thân</p></div>${cacTru()}</section>
      ${camNhan()}
      <section class="khoi"><h2>Hiểu mình hơn</h2><div class="hieu"><a href="#ban-do">${BT('bando', 30)}<span><b>Bản đồ sức khỏe</b><small>Góc nhìn văn hóa, để hiểu mình hơn</small></span><i aria-hidden="true">›</i></a><a href="#ban-do/am-duong">${BT('amd', 22)}<b>Thể trạng âm dương</b></a><a href="#bai-viet">${BT('hoc', 22)}<b>Thư viện</b></a></div></section>
      <section class="khoi khoi--moi"><h2>Sự kiện và bài mới <a href="#tin">Xem thêm</a></h2>${dsTin(tinMoi().slice(0, 3))}</section>
      ${vaiCo('duyet').length ? `<section class="khoi"><h2>Dành cho nghề của bạn</h2>${hang([[HINH.sach, 'Tài liệu chuyên sâu', vaiCo('duyet').map((v) => VTEN[v]).join(', '), '#hoc']])}</section>` : ''}
      <p class="nguoidh"><img src="/assets/img/trang-chu/chan-dung-tron-400.webp" alt="" width="52" height="52" loading="lazy"><span>Thầy Nhơn, người sáng lập và đồng hành chuyên môn. <br><a href="/ve-toi/" target="_blank" rel="noopener">Về Thầy Nhơn</a> <a href="${D.link.dat_lich}" target="_blank" rel="noopener">Đặt lịch gặp</a></span></p>${AN}</div>`;
  };

  /* ---- Khám phá: theo nhu cầu, theo chuyên ngành, công cụ hiểu mình, thư viện ---- */
  const NHUCAU = [['Khó ngủ', '#tap/TT-002', 'giuong'], ['Mỏi cổ vai gáy', '#tap/TH-002', 'co'], ['Căng thẳng', '#tap/TT-003', 'la'], ['Ít vận động', '#tap/NS-001', 'vuon'], ['Ăn uống chưa ổn', '#tap/bua-an', 'an'], ['Muốn hiểu thể trạng', '#ban-do/am-duong', 'amd']];
  const CNGANH = [['Y học cổ truyền', '/nen-tang-chuyen-mon/y-hoc-co-truyen/'], ['Yoga trị liệu', '/nen-tang-chuyen-mon/yoga-ayurveda/'], ['Ayurveda', '/nen-tang-chuyen-mon/yoga-ayurveda/'], ['Y học tự nhiên', '/nen-tang-chuyen-mon/y-hoc-tu-nhien/'], ['Đồng ứng, Diện chẩn', '/nen-tang-chuyen-mon/dong-ung-dien-chan/'], ['Khí công', '/nen-tang-chuyen-mon/khi-cong/'], ['Kinesiology', '/nen-tang-chuyen-mon/kinesiology/'], ['Thiền, hơi thở', '/nen-tang-chuyen-mon/thien-hoi-tho/']];
  /* ---- Tìm và lọc ngay trong app: bài tập, bài đọc; không dấu cũng ra ---- */
  const KD = (t) => String(t || '').normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/đ/gi, 'd').toLowerCase();
  const LOAI = [['', 'Tất cả'], ['bai', 'Bài tập'], ['doc', 'Bài đọc']], GIO = [['', 'Mọi thời lượng', 0, 999], ['a', '1–5 phút', 1, 5], ['b', '6–15 phút', 6, 15], ['c', 'Trên 15 phút', 16, 999]], tk = { q: '', l: '', g: '' };
  const khopGio = (b) => { const [, , lo, hi] = GIO.find((x) => x[0] === tk.g), n = (b.phut.match(/\d+/g) || []).map(Number); return !tk.g || (n.length > 0 && n[0] <= hi && n[n.length - 1] >= lo); };
  const kqTim = () => {
    const q = KD(tk.q).split(/\s+/).filter(Boolean), co = (...t) => { const x = KD(t.join(' ')); return q.every((w) => x.includes(w)); };
    const b = tk.l === 'doc' ? [] : D.bai.filter((x) => khopGio(x) && co(x.ten, x.cho, (tru(x.tru) || {}).ten)), d = tk.l === 'bai' || tk.g ? [] : [...D.doc, ...(bv || [])].filter((x) => co(x.ten, x.tom));
    return b.length + d.length ? `<p class="an-chu">${b.length + d.length} kết quả</p>${b.length ? `<h2 class="muc-t">Bài tập</h2><ul class="cacbai">${b.map(theBai).join('')}</ul>` : ''}${d.length ? `<h2 class="muc-t">Bài đọc</h2>${dsBV(d)}` : ''}` : TT('trong', 'Chưa tìm thấy nội dung phù hợp. Bạn thử từ khác nhé.', '<button class="nut vien" data-timlai>Xóa từ tìm và bộ lọc</button>');
  };
  const chipLoc = (t, ten, ds) => `<div class="loc" role="group" aria-label="${t}">${ds.map(([v, n]) => `<button data-loctim="${ten}|${v}" aria-pressed="${tk[ten] === v}">${n}</button>`).join('')}</div>`;
  const timMan = () => dau('Tìm kiếm', 'kham-pha') + `<div class="ruot"><label class="otim otim--o">${NET2('<circle cx="11" cy="11" r="6.500"/><path d="m16 16 4.500 4.500"/>')}<span class="an-chu">Tìm kiến thức hoặc bài thực hành</span><input type="search" id="otim" value="${esc(tk.q)}" maxlength="60" autocomplete="off" enterkeyhint="search" placeholder="Tìm bài viết, bài tập"></label>${chipLoc('Loại nội dung', 'l', LOAI)}${tk.l === 'doc' ? '' : chipLoc('Thời lượng', 'g', GIO)}<div id="kqtim" role="region" aria-live="polite" aria-label="Kết quả">${kqTim()}</div><p class="an"><a href="/tim-kiem/" target="_blank" rel="noopener">Tìm trên cả trang web</a></p></div>`;
  const khamPha = () => dau('Khám phá') + `<div class="ruot"><a class="otim" href="#tim">${NET2('<circle cx="11" cy="11" r="6.500"/><path d="m16 16 4.500 4.500"/>')}Tìm bài viết, bài tập</a>
      <section class="khoi"><h2>Bạn đang cần gì?</h2><ul class="nhucau">${NHUCAU.map(([t, u, h]) => `<li><a href="${u}">${BT(h)}<b>${t}</b></a></li>`).join('')}</ul></section>
      <section class="khoi"><h2>Hiểu mình hơn</h2>${congCu()}</section>
      <section class="khoi"><h2>Theo chuyên ngành</h2><ul class="cnganh">${CNGANH.map(([t, u]) => `<li><a href="${u}" target="_blank" rel="noopener">${t}</a></li>`).join('')}</ul></section>
      <section class="khoi"><h2>Đọc thêm <a href="#bai-viet">Xem tất cả</a></h2>${dsBV(D.doc.slice(0, 3))}</section>
      ${hang([['th', 'Triết lý Nhân Y Đạo', 'Con đường và cách làm nghề của Thầy Nhơn', '/nhan-y-dao/triet-ly-nhan-y-dao/', 1]])}${AN}</div>`;

  /* ---- Thực hành ---- */
  let loc = '';
  const thucHanh = () => { const k = loc || buoi(); return dau('Thực hành') + `<div class="ruot"><ul class="th4">${[['#ngoi', 'Thiền, ngồi yên', 'ngoi'], ['#tap/quan-sat-tho', 'Quan sát hơi thở', 'tho'], ['#chuong', 'Chuông tỉnh thức', 'chuong'], ['#hat', 'Chuỗi hạt', 'hat']].map(([u, t, h]) => `<li><a href="${u}">${BT(h, 30)}<b>${t}</b></a></li>`).join('')}</ul>
      <section class="khoi"><h2>Bài tập theo buổi</h2><div class="tabb" role="group" aria-label="Chọn buổi">${KHOANG.map(([m, t]) => `<button data-loc="${m}" aria-pressed="${m === k}">${t}</button>`).join('')}</div><ul class="cacbai">${D.bai.filter((b) => b.nhom === k).map(theBai).join('')}</ul></section>
      <section class="khoi"><h2>Theo năm trụ cột</h2>${truLon()}</section>
      ${hang([['kinh', 'Tìm bài theo thời gian', 'Từ 1 phút tới trên 15 phút', '#tim'], ['bando', 'Vòng sức khỏe tự thân', 'Nhìn cả năm trụ cột trên một vòng', '#tu-than'], ['tim', 'An toàn khi tập', 'Khi nào dừng, khi nào gọi 115', '#an-toan']])}${AN}</div>`; };

  /* ---- Tu tập ---- */
  /* ---- Sức khỏe tự thân: vòng vệ tinh (Thầy Nhơn gửi mẫu 01/01/2027). Giữa: bài nên tập lúc này; vòng trong: năm trụ cột; trên: các bộ giải mã; dưới: lắng tâm ----
     Thầy gửi thêm bộ giải mã (lục phủ ngũ tạng…) thì thêm một dòng vào GIAI_MA và một màn trong M; tối đa ba bộ trên vòng, bộ sau nữa nằm ở màn Hiểu mình. */
  const GIAI_MA = [['ban-do', 'Giải mã sức khỏe', 'bando'], ['ban-do/am-duong', 'Tạng thể âm dương', 'amd']];
  const LANG = [['chuong', 'Tiếng chuông', 'chuong'], ['ngoi', 'Ngồi yên', 'ngoi'], ['hat', 'Chuỗi hạt', 'hat']];
  const QUAN = [['tap/TT-002', 'Khó ngủ'], ['tap/TH-002', 'Mỏi cổ vai gáy'], ['tap/TT-003', 'Đầu căng thẳng'], ['tap/NS-001', 'Người cứng, ít đi'], ['tap/bua-an', 'Ăn vội, ăn quá no'], ['ngoi', 'Lòng nhiều lo nghĩ'], ['tap/buoi-toi', 'Tối muốn nghỉ'], ['tap/chin-dong-tac', 'Khởi động sáng'], ['tap/biet-on', 'Muốn nhẹ lòng']];
  const theBai = (b) => `<li><a href="#tap/${b.id}">${BT(NETBAI[b.id] || NETTRU[b.tru] || 'la', 34)}<b>${b.ten}</b><small>${b.phut}</small>${nay().lam.some((x) => x.b === b.id) ? '<i>Đã tập</i>' : ''}</a></li>`;
  const veTinh = () => {
    const c = goiYBai() || bai('quan-sat-tho'), q = [];
    const dat = (x, y, u, t, h, lop) => q.push(`<li class="${lop}" style="left:${x}%;top:${y}%"><a href="#${u}"><span>${h[0] === '/' ? im(h, 74) : nv(h, 26)}</span><b>${t}</b></a></li>`);
    (GIAI_MA.length > 2 ? [14, 50, 86] : [16, 84]).forEach((x, i) => dat(x, GIAI_MA.length > 2 && i === 1 ? 2 : 9, ...GIAI_MA[i], 'vt-gm'));
    D.tru.forEach((t, i) => { const [x, y] = [[50, 15.5], [83.5, 38], [72, 65], [28, 65], [16.5, 38]][i]; dat(x, y, `tru/${t.id}`, t.ngan, t.to, `vt-tru${noTru(t.id) ? ' xong' : ''}`); });
    [[15, 87], [50, 89], [85, 87]].forEach(([x, y], i) => dat(x, y, ...LANG[i], 'vt-lang'));
    return `<nav class="vetinh" aria-label="Các phần chăm sức khỏe tự thân"><svg viewBox="0 0 358 520" aria-hidden="true"><circle cx="179" cy="222" r="78"/><circle cx="179" cy="222" r="128"/><circle cx="179" cy="222" r="205"/></svg><a class="vt-giua" href="#tap/${c.id}"><small>Tập lúc này</small><b>${c.ten}</b><em>${c.phut}</em></a><ul>${q.join('')}</ul></nav>`;
  };
  const dsBai = () => dau('Sức khỏe tự thân', 'thuc-hanh') + `<div class="ruot">${veTinh()}
    <section class="quan"><h2>Hôm nay bạn quan tâm điều gì?</h2><ul>${QUAN.map(([u, t]) => `<li><a href="#${u}">${t}</a></li>`).join('')}<li><a class="hoi" href="#hoi-thay">Điều khác, hỏi Thầy Nhơn</a></li></ul></section>
    ${KHOANG.map(([k, t, h]) => `<section><h2 class="nhom">${BT({ nang: 'nang', la: 'la', trang: 'nen' }[h], 20)}${t}</h2><ul class="cacbai">${D.bai.filter((b) => b.nhom === k).map(theBai).join('')}</ul></section>`).join('')}${AN}</div>`;
  const moTru = (t) => dau(t.ten, 'thuc-hanh') + `<div class="ruot"><img class="trubia" src="${hinhTru(t.id)}" data-tru="${t.id}" alt="" width="900" height="985"><dl class="ttt">${['Thân', 'Tâm', 'Trí'].map((x, i) => `<div><dt>${x}</dt><dd>${t.ba[i]}</dd></div>`).join('')}</dl>
    <h2 class="nhom">Thực hành</h2><ul class="cacbai">${D.bai.filter((b) => b.tru === t.id).map(theBai).join('')}${['hoi-tho', 'tam-hon'].includes(t.id) ? `<li><a href="#ngoi">${BT('ngoi', 34)}<b>Ngồi yên</b><small>5–20 phút</small></a></li>` : ''}</ul>
    ${noTru(t.id) ? '<p class="du">Hôm nay bạn đã chăm phần này.</p>' : `<button class="nut vien" data-ngoai="${t.id}">Hôm nay tôi đã tự tập</button>`}<p class="giua"><a href="${t.url}" target="_blank" rel="noopener">Đọc thêm trên web</a></p>${AN}</div>`;

  /* ---- Ngồi yên ---- */
  const KIEU = { tho: ['Hơi thở', 'hoi-tho', ['Ở bụng, hoặc ở cánh mũi.', 'Vào thì biết vào, ra thì biết ra.', 'Tâm đi lạc, nhẹ nhàng đưa về.'], 'Chỉ nhìn hơi thở'], on: ['Biết ơn', 'tam-hon', ['Ngồi yên, thả lỏng vai và nét mặt.', 'Nhớ tới một người mình biết ơn.', 'Ở lại với cảm giác ấy.'], 'Ngồi với lòng biết ơn'], lanh: ['Chúc lành', 'tam-hon', ['Mong cho mình được bình an.', 'Mong cho người thân được bình an.', 'Mong cho mọi người được bình an.'], 'Gửi lời chúc lành'] };
  kho.ngoi ||= { k: 'tho', p: 5, nhac: 0 };
  const ngoiYen = () => { const o = kho.ngoi; return dau('Ngồi yên', 'thuc-hanh') + `<div class="ruot ruot--ngoi"><div class="ngoianh" aria-hidden="true"><img src="${nhoTru(D.tru[0])}" alt="" width="132" height="132"></div><h2>Ngồi với</h2><div class="chonk">${Object.entries(KIEU).map(([k, v]) => `<button data-kieu="${k}" aria-pressed="${o.k === k}">${v[0]}</button>`).join('')}</div>
    <h2>Trong bao lâu</h2><div class="chonp">${[1, 3, 5, 10, 15, 20].map((p) => `<button data-ngoip="${p}" aria-pressed="${o.p === p}">${p}<small>phút</small></button>`).join('')}</div>
    <label class="tich tich--nhac"><input type="checkbox" data-nhacnen${o.nhac ? ' checked' : ''}><span>Mở nhạc nhẹ</span></label><button class="nut" data-ngoi>Ngồi xuống</button><p class="an">Chuông mở đầu và kết thúc. Ngồi mà thấy bất an thì mở mắt, đứng dậy đi lại. Mới tập, 1 đến 5 phút là đủ.</p></div>`; };
  /* nhạc nhẹ: bản nhạc nền của web, tải một lần rồi giữ trên máy */
  let nhacEl = null;
  const sanNhac = async () => { if (nhacEl) return; nhacEl = new Audio(); nhacEl.loop = true; nhacEl.volume = 0.5; const u = '/assets/am-thanh/nen.mp3'; nhacEl.src = u; try { const c = await caches.open('app-nhac'); let r = await c.match(u); if (!r) { r = await fetch(u); if (!r.ok) return; await c.put(u, r.clone()); } const b = await r.blob(); if (nhacEl && nhacEl.paused) nhacEl.src = URL.createObjectURL(b); } catch { /* không giữ được thì nghe thẳng từ web */ } };
  const tatNhac = () => { if (nhacEl) { nhacEl.pause(); nhacEl.currentTime = 0; } };

  /* ---- Chuông, chuỗi hạt ---- */
  const chuongMan = () => dau('Chuông tỉnh thức', 'thuc-hanh') + `<div class="ruot ruot--toi"><button class="chuong" data-chuong aria-label="Thỉnh một tiếng chuông"><i></i><i></i>${im(HINH.chuong, 168)}</button><h2>Chạm để nghe chuông</h2><p>Nghe cho hết tiếng chuông. <br>Thả lỏng vai, trở về với hơi thở.</p></div>`;
  const VIEC = ['Niệm', 'Biết ơn', 'Đếm động tác'];
  const hatMan = () => { const h = (kho.hat ||= { n: 0, v: 0 }), m = h.n % 108, vong = (nay().lam.filter((x) => x.b === 'hat').length); return dau('Chuỗi hạt', 'tap') + `<div class="ruot ruot--toi"><div class="chonk">${VIEC.map((v, i) => `<button data-viec="${i}" aria-pressed="${h.v === i}">${v}</button>`).join('')}</div>
    <button class="chuoi" data-hat aria-label="Lần một hạt"><svg viewBox="0 0 320 320" aria-hidden="true">${Array.from({ length: 108 }, (_, i) => { const g = (i / 108) * 2 * Math.PI - Math.PI / 2; return `<circle cx="${(160 + 146 * Math.cos(g)).toFixed(1)}" cy="${(160 + 146 * Math.sin(g)).toFixed(1)}" r="${i % 27 ? 4 : 6.5}"${i < m ? ' class="co"' : ''}/>`; }).join('')}</svg><span><b>${m}</b><small>trên 108 hạt</small></span></button>
    <p>${vong ? `Hôm nay đã trọn <b>${vong} chuỗi</b>.` : 'Chạm vào giữa chuỗi, mỗi lần một hạt.'}</p>${m ? '<p class="doi"><button data-hatlai>Bắt đầu lại từ hạt đầu</button></p>' : ''}</div>`; };
  /* ---- Bài yêu thích và điều muốn giữ: nằm trên máy này, không gửi đi ---- */
  const dsThich = () => (kho.thich || []).filter(bai), daThich = (id) => dsThich().includes(id);
  const yeuThich = () => dau('Bài tập yêu thích', 'cua-toi') + `<div class="ruot">${dsThich().length ? `<ul class="cacbai">${dsThich().map((x) => theBai(bai(x))).join('')}</ul>` : TT('trong', 'Mở một bài tập, chạm “Lưu bài này” thì bài sẽ nằm ở đây.', '<a class="nut vien" href="#thuc-hanh">Chọn bài tập</a>')}</div>`;
  const MT = [['hoi-tho', 'Mỗi ngày vài phút cùng hơi thở'], ['van-dong', 'Vận động nhẹ, vừa sức mình'], ['an-uong', 'Ăn chậm, biết mình đang ăn'], ['duong-sinh', 'Tự chăm mình buổi sáng hoặc tối'], ['tam-hon', 'Một lúc lắng lại mỗi ngày']];
  const mtCua = () => { const m = kho.mt || {}; return [...MT.filter(([id]) => (m.c || []).includes(id)).map(([id, t]) => [id, t]), ...(m.r ? [['', m.r]] : [])]; };
  const mucTieu = () => { const m = kho.mt || {}; return dau('Mục tiêu chăm sóc', 'cua-toi') + `<div class="ruot"><form class="ghinhan" id="fmt" novalidate><fieldset class="the mt"><legend>Bạn muốn chăm điều gì lúc này?</legend><p class="nho">Chọn một, hai điều là đủ. Đổi lúc nào cũng được.</p>${MT.map(([id, t]) => `<label>${nv(NETTRU[id])}<span>${t}</span><input type="checkbox" name="mt" value="${id}"${(m.c || []).includes(id) ? ' checked' : ''}></label>`).join('')}</fieldset>
      <section class="the"><label class="ghichu"><b>Điều của riêng bạn (tùy chọn)</b><input name="rieng" maxlength="80" autocomplete="off" value="${esc(m.r || '')}" placeholder="Ví dụ: đi bộ cùng mẹ buổi chiều"></label></section><button class="nut">Lưu mục tiêu</button>${mtCua().length ? '<button type="button" class="chu" data-bomt>Bỏ mục tiêu</button>' : ''}</form><p class="an">Mục tiêu chỉ nằm trên máy này. App không chấm điểm, không nhắc bạn đã bỏ lỡ.</p></div>`; };
  const moBai = (b) => dau(b.ten, 'thuc-hanh') + `<div class="ruot"><div class="mo"><span class="khung khung--to">${im(b.anh, 170)}</span><p><b>${b.phut}</b>${b.cho ? `<span>${b.cho}</span>` : ''}${b.buoc ? `<span>${b.buoc.length} bước, có hình</span>` : ''}</p></div>
    ${b.tho ? `<div class="chonphut" role="group" aria-label="Chọn thời gian">${[1, 3, 5].map((p) => `<button data-phut="${p}" aria-pressed="${p === phut}">${p} phút</button>`).join('')}</div>` : ''}
    <button class="nut" data-tap="${b.id}">${b.ghi ? 'Bắt đầu ghi' : b.id === 'bua-an' ? 'Bắt đầu' : 'Bắt đầu tập'}</button>
    <button class="nut vien nutluu" data-thich="${b.id}" aria-pressed="${daThich(b.id)}">${nv('luu', 20)}<span>${daThich(b.id) ? 'Đã lưu' : 'Lưu bài này'}</span></button>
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
  // Giờ tạm dừng không tính vào phút tập: đẩy mốc bắt đầu luc0 đi đúng bằng lúc nghỉ
  const tiepDem = () => { const n = Date.now() - T.nghi; T.het += n; luc0 += n; T.nghi = 0; T.id = setInterval(T.chay, 250); T.chay(); };
  const dungDem = () => { clearInterval(T.id); T.nghi = Date.now(); };
  const tatDem = () => { if (T) { if (T.nghi) luc0 += Date.now() - T.nghi; clearInterval(T.id); T = null; } };
  const dem = (s, khi, xong) => { tatDem(); const t = T = { het: Date.now() + s * 1000, nghi: 0 }; t.chay = () => { const c = Math.max(0, Math.ceil((t.het - Date.now()) / 1000)); khi(c); if (!c) { tatDem(); chuong(); xong(); } }; t.id = setInterval(t.chay, 250); t.chay(); };
  const dongLop = () => { tatDem(); tatNhac(); if (khoaMan) { khoaMan.release().catch(() => {}); khoaMan = null; } lop.hidden = true; lop.innerHTML = ''; man.inert = thanh.inert = false; };
  const moLop = () => { lop.hidden = false; man.inert = thanh.inert = true; };
  let luc0 = 0;
  const batDau = (b) => {
    moTieng(); luc0 = Date.now();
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
      if (o.dataset.dem) { const s = $('span', o); if (T && T.nghi) { o.classList.add('chay'); tiepDem(); } else if (T) { dungDem(); o.classList.remove('chay'); s.innerHTML = `<b>Tiếp tục</b> ${s.textContent}`; } else { o.classList.add('chay'); dem(+o.dataset.dem, (c) => { s.textContent = ss(c); }, () => { o.classList.remove('chay'); s.textContent = 'Xong. Đếm lại?'; }); } }
    };
    const r = $('.tapman__ruot', lop), c = $('.conduoi', lop), xet = () => { c.hidden = r.scrollHeight - r.scrollTop - r.clientHeight < 24; };
    if (x.luu) c.textContent = 'Xem lưu ý ở dưới ⌄'; r.scrollTop = 0; r.onscroll = xet; xet(); $('h1', lop).focus({ preventScroll: true });
  };
  const tho = (b) => {
    const k = KIEU[b.kieu || 'tho'], p = b.p || phut, s = p * 60; lop.className = 'tapman tapman--tho';
    lop.innerHTML = `<header><button class="dong" data-dong aria-label="Dừng">✕</button></header><div class="tapman__ruot"><h1 tabindex="-1">${k[3]}</h1><div class="vongtho"><svg viewBox="0 0 200 200" aria-hidden="true"><circle cx="100" cy="100" r="92"/><circle class="di" cx="100" cy="100" r="92" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/></svg>${im(HINH.sen, 96)}</div><p class="congio" aria-hidden="true"></p><p>${k[2].join(' <br>')}</p></div><footer><button class="nut vien" data-dung>Tạm dừng</button><button class="nut" data-som hidden>Kết thúc</button></footer>`;
    const het = () => { tatNhac(); ketThuc({ ...b, p }); };
    lop.onclick = (e) => {
      const o = e.target.closest('button'); if (!o) return; if ('dong' in o.dataset) return history.back();
      if ('som' in o.dataset) { tatDem(); if (Date.now() - luc0 < 3e4) { thongBao('Chưa tới nửa phút nên app không ghi lại.'); return history.back(); } return het(); }
      if (!T) return; const dung = !T.nghi; if (dung) { dungDem(); tatNhac(); } else { tiepDem(); if (b.kieu && kho.ngoi.nhac && nhacEl) nhacEl.play().catch(() => {}); }
      o.textContent = dung ? 'Tiếp tục' : 'Tạm dừng'; $('[data-som]', lop).hidden = !dung; lop.classList.toggle('dangnghi', dung);
    };
    if (b.kieu) { chuong(); if (kho.ngoi.nhac && nhacEl) nhacEl.play().catch(() => {}); }
    dem(s, (c) => { $('.congio', lop).textContent = ss(c); $('.di', lop).style.strokeDashoffset = c / s; }, het); $('h1', lop).focus({ preventScroll: true });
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
    tatDem(); const x = themLam({ b: b.id, m: Math.max(1, Math.min(180, Math.round((Date.now() - luc0) / 6e4))), ...(b.p && { p: b.p }), ...(b.kieu && { t: KIEU[b.kieu][1] }) });
    lop.className = 'tapman tapman--xong';
    lop.innerHTML = `<div class="tapman__ruot">${im(HINH.sen, 120)}<h1 tabindex="-1">Bạn vừa chăm mình</h1><p class="sophut">${x.m} phút</p><p>Tập xong, bạn thấy sao?</p><div class="camnhan">${[['nhe', 'Nhẹ hơn'], ['cu', 'Như cũ'], ['kho', 'Khó chịu hơn']].map(([k, t]) => `<button data-cn="${k}" aria-pressed="false">${t}</button>`).join('')}</div><div class="loidan" role="status"></div><p>Bạn tập ở đâu?</p><div class="noi">${chonNoi(x.n ? [x.n] : [])}</div></div><footer><button class="nut" data-ve>Xong</button></footer>`;
    lop.onclick = (e) => {
      const o = e.target.closest('button'); if (!o) return;
      if (o.dataset.noi) { x.n = o.dataset.noi; kho.noiCuoi = x.n; daSua(); lop.querySelectorAll('[data-noi]').forEach((z) => z.setAttribute('aria-pressed', z === o)); }
      if (o.dataset.cn) { x.c = o.dataset.cn; daSua(); lop.querySelectorAll('[data-cn]').forEach((z) => z.setAttribute('aria-pressed', z === o)); $('.loidan', lop).innerHTML = { nhe: '<p>Thật vui. Mai mình lại tập nhé.</p>', cu: '<p>Không sao. Cơ thể cần thời gian, làm đều là quý.</p>', kho: '<p class="luuy">Hãy nghỉ, uống nước ấm, hôm sau tập nhẹ hơn hoặc đổi bài. Khó chịu kéo dài thì nên đi khám. Đau ngực, khó thở, yếu liệt: <a href="tel:115">gọi 115</a>.</p>' }[x.c]; }
      if ('ve' in o.dataset) { dongLop(); history.replaceState(null, '', '#hom-nay'); ve(); }
    }; $('h1', lop).focus({ preventScroll: true });
  };

  /* ---- Bản đồ ---- */
  const NHAN = '<p class="nhantl">Góc nhìn văn hóa · tâm linh</p>', NHANDY = '<p class="nhantl">Góc nhìn y học cổ truyền</p>';
  const tamBD = {};  // bản đồ xem cho người khác: chỉ giữ tới khi đóng app
  const kqBD = () => tamBD.bd || kho.bd;
  const tangCua = (h) => D.tang.find((t) => t.hanh === h || t.ma === h);
  const moDY = () => D.dy || kho.thu;  // câu hỏi Đông y chờ Thầy Nhơn duyệt: chỉ ai mở #xem-thu mới thấy
  const gm = () => (kho.hs && kho.hs.gm) || [];
  const ghiGM = (x) => { kho.hs = { ...kho.hs, gm: [...gm(), { t: Date.now(), ...x }].slice(-24), s: Date.now() }; kho.hsBan = 1; luu(); henDB(); };
  const cuoiGM = (l) => gm().filter((x) => x.l === l && x.v.length).pop();
  const noiCham = () => { const x = (moDY() && gm().filter((z) => z.l === 'dy').pop()) || cuoiGM('so'); return x && x.v.length ? x : null; };  // hai lối khác nhau thì theo Đông y (Thầy Nhơn chốt 01/01/2027)
  const ngayGM = (t) => { const d = new Date(t); return `${d.getDate()}/${d.getMonth() + 1}/${d.getFullYear()}`; };
  const theTang = (h, phu) => { const t = tangCua(h); return `<a class="tang" href="#ban-do/cham/${t.ma}">${im(t.anh, 62)}<span><b>${t.vung}</b><small>${phu || `Đông y gọi là tạng ${t.ten}`}</small></span><i>›</i></a>`; };
  const banDo = () => {
    const s = cuoiGM('so'), y = gm().filter((x) => x.l === 'dy').pop(), cu = y && Date.now() - y.t > 30 * 864e5, n = noiCham();
    return `<header class="biabd"><a class="ve" href="#kham-pha" aria-label="Quay lại">‹</a><h1><span class="an-chu">Giải mã bản đồ sức khỏe</span><img src="/assets/img/giai-ma/tieu-de.svg" alt="" width="860" height="352"></h1><p>Năm con số – Năm góc nhìn về chính mình</p></header><div class="ruot"><p class="dan">${moDY() ? 'Hai lối vào, cùng về một nơi: chăm sức khỏe của bạn. Bạn hợp lối nào thì chọn lối ấy.' : 'Nhìn ra nơi nên chăm, rồi chăm mỗi ngày một chút.'}</p>
      ${moDY() ? `<a class="thelon thelon--bd" href="#ban-do/${y ? 'ket-qua-dy' : 'dong-y'}">${im('/assets/img/app/tang-can.svg', 96)}<span><small>Góc nhìn y học cổ truyền</small><b>Theo Đông y</b><em>${y ? `Đã xem ngày ${ngayGM(y.t)}${cu ? '. Đến lúc làm lại để so' : ''}` : 'Hỏi điều cơ thể đang thấy, chừng 3 phút'}</em></span></a>` : ''}
      <a class="thelon${moDY() ? '' : ' thelon--bd'}" href="#ban-do/${kho.bd ? 'ket-qua' : 'nhap'}">${im(HINH.sen, 96)}<span><small>Góc nhìn văn hóa · tâm linh</small><b>Theo thần số học</b><em>${s && kho.bd ? `Đã xem ngày ${ngayGM(s.t)}` : 'Từ họ tên và ngày sinh của bạn'}</em></span></a>
      ${n ? `<h2 class="muc-t">Nơi bạn nên chăm</h2>${n.v.map((h) => theTang(h)).join('')}` : ''}
      <a class="thelon" href="#ban-do/am-duong">${im(HINH.amduong, 80)}<span><small>Xem thêm</small><b>Tạng thể âm dương</b><em>${kho.ad ? `Bạn ${D.ad.kq[kho.ad.kq][0].replace(/<\/?b>/g, '')}` : '12 câu, để ăn và tập hợp mình'}</em></span></a>
      ${kho.bd ? '<p class="doi"><button data-moi>Giải mã cho người khác</button></p>' : ''}${VESO}<p class="nho">Đây là lời gợi nhắc để chăm mình sớm hơn, không phải kết quả khám bệnh.</p>${AN}</div>`;
  };
  const nhap = () => { const h = (!tamBD.khac && kho.hs) || {}; return dau('Theo thần số học', 'ban-do') + `<div class="ruot">${NHAN}<form class="the" id="fbd" novalidate><label>Họ và tên khai sinh<input name="ten" maxlength="80" autocomplete="off" value="${esc(h.ten || '')}"></label><label><span>Pháp danh <small>(nếu có)</small></span><input name="phapDanh" maxlength="60" autocomplete="off" placeholder="Không cần chữ Thích" value="${esc(h.phapDanh || '')}"></label>
    ${ngaySinh(h.sinh, 'Ngày sinh dương lịch')}
    <fieldset class="gioi"><legend>Giới tính</legend>${[['nu', 'Nữ'], ['nam', 'Nam']].map(([v, t]) => `<label><input type="radio" name="gioi" value="${v}"${h.gioi === v ? ' checked' : ''}>${t}</label>`).join('')}</fieldset>
    <p class="loi" role="alert"></p><button class="nut">Mở bản đồ</button><p class="nho">${tamBD.khac ? 'Xem cho người khác thì kết quả không lưu lại.' : 'Kết quả được giữ trên máy của bạn.'}</p></form></div>`; };
  /* ---- Lối Đông y: năm nhóm, mỗi nhóm bốn câu, một màn dấu hiệu nên đi khám. Chấm 0, 1, 2; từ 3 trở lên và gần cao nhất thì là nơi nên chăm ---- */
  const MUC3 = ['Ít khi', 'Đôi khi', 'Hay bị'];
  let dyB = 0, dyT = {}, dyDo = [];
  const dongY = () => {
    const n = D.tang.length, v = `<div class="vach">${Array.from({ length: n + 1 }, (_, j) => `<i${j <= dyB ? ' class="co"' : ''}></i>`).join('')}</div>`, ve1 = dyB ? '<button class="luicau" data-dylui>‹ Phần trước</button>' : '';
    if (dyB >= n) return dau('Theo Đông y', 'ban-do') + `<div class="ruot hoidy">${v}<p class="socau">Phần cuối</p><h2 class="giua">Gần đây bạn có điều nào dưới đây không?</h2><div class="the">${D.do.map(([, t], i) => `<label class="tich"><input type="checkbox" data-dydo="${i}"${dyDo.includes(i) ? ' checked' : ''}><span>${t}</span></label>`).join('')}</div>${dyDo.some((i) => D.do[i][0] === '115') ? '<div class="the dung"><p><b>Nếu đang xảy ra, xin gọi 115 ngay.</b></p><a class="nut nut--do" href="tel:115">Gọi 115</a></div>' : ''}<button class="nut" data-dyxong>${dyDo.length ? 'Xem kết quả' : 'Không có, xem kết quả'}</button>${ve1}</div>`;
    const t = D.tang[dyB], du = t.cau.every((_, i) => dyT[`${t.ma}${i}`] !== undefined);
    return dau('Theo Đông y', 'ban-do') + `<div class="ruot hoidy">${kho.thu && !D.dy ? '<p class="nhantl">Bản xem thử, chờ Thầy Nhơn duyệt</p>' : ''}${v}<p class="socau">Phần ${dyB + 1}/${n + 1} · Trong bốn tuần qua</p><div class="hoidy__dau">${im(t.anh, 72)}<h2>${t.man}</h2></div>
      ${t.cau.map((c, i) => `<fieldset class="the"><legend class="an-chu">${c}</legend><b aria-hidden="true">${c}</b><p>${MUC3.map((m, j) => `<button type="button" class="m${j}" data-dy="${t.ma}${i}|${j}" aria-pressed="${dyT[`${t.ma}${i}`] === j}">${m}</button>`).join('')}</p></fieldset>`).join('')}<button class="nut" data-dytiep${du ? '' : ' disabled'}>Tiếp theo</button>${ve1}</div>`;
  };
  const tinhDY = () => { const d = Object.fromEntries(D.tang.map((t) => [t.hanh, t.cau.reduce((s, _, i) => s + (dyT[`${t.ma}${i}`] || 0), 0)])), m = Math.max(...Object.values(d)), v = D.tang.map((t) => t.hanh).filter((h) => d[h] >= 5 || (d[h] >= 3 && d[h] >= m - 1)).sort((a, b) => d[b] - d[a]).slice(0, 3); return { l: 'dy', d, v, ...(dyDo.length && { kham: dyDo.some((i) => D.do[i][0] === '115') ? 2 : 1 }) }; };
  const mucTang = (n) => (n >= 5 ? ['Nên chăm nhiều', 'm2'] : n >= 3 ? ['Nên để ý', 'm1'] : ['Nhẹ nhàng', 'm0']);
  const ketQuaDY = () => {
    const ds = gm().filter((x) => x.l === 'dy'), x = ds.pop(), tr = ds.pop(); if (!x) return dongY();
    const so = (h) => (tr && tr.d && x.d[h] !== tr.d[h] ? (x.d[h] < tr.d[h] ? '<em class="len">nhẹ hơn lần trước</em>' : '<em class="xuong">nhiều hơn lần trước</em>') : tr ? '<em>như lần trước</em>' : '');
    return dau('Năm tạng của bạn', 'ban-do') + `<div class="ruot">${NHANDY}${x.kham ? `<section class="the dung"><h2>Xin đi khám trước</h2><p>Bạn có đánh dấu điều cần bác sĩ xem. ${x.kham > 1 ? 'Nếu đang xảy ra, gọi 115 ngay.' : 'Hãy sắp xếp đi khám sớm nhé.'}</p>${x.kham > 1 ? '<a class="nut nut--do" href="tel:115">Gọi 115</a>' : ''}</section>` : ''}
      <section class="the"><h2>${x.v.length ? 'Nơi nên chăm lúc này' : 'Năm tạng đang khá đều'}</h2>${x.v.length ? x.v.map((h) => theTang(h)).join('') : '<p>Chưa có nơi nào nổi lên rõ. Bạn giữ nếp ăn, ngủ, tập như đang có nhé.</p>'}</section>
      <section class="the"><h2>Cả năm tạng</h2><ul class="namtang">${D.tang.map((t) => { const [m, l] = mucTang(x.d[t.hanh]); return `<li><a href="#ban-do/cham/${t.ma}">${im(t.anh, 44)}<span><b>${t.ten}</b><small>${t.vung}</small></span><u class="${l}"><i style="width:${Math.max(8, x.d[t.hanh] / 8 * 100)}%"></i></u><strong class="${l}">${m}</strong>${so(t.hanh)}</a></li>`; }).join('')}</ul><p class="nho">Ngày ${ngayGM(x.t)}${tr ? `, so với ngày ${ngayGM(tr.t)}` : '. Sau 30 ngày làm lại, app sẽ so giúp bạn'}.</p></section>
      <p class="nho">Đây là nét của bốn tuần qua theo lời bạn kể, không phải kết quả khám bệnh.</p>${MOI_TV()}<button class="nut vien" data-dylai>Làm lại câu hỏi</button>${AN}</div>`;
  };
  const MOI_TV = () => `<a class="moitv" href="#hoi-thay">${im(HINH.lk, 54)}<span><b>Muốn có lộ trình riêng?</b><small>Chia sẻ để Thầy Nhơn tư vấn cho bạn</small></span><i>›</i></a>`;
  /* ---- Hai lối gặp nhau ở đây: chăm một tạng, theo năm trụ cột. Lời gợi ý Thầy Nhơn đã duyệt (noi-dung/luu-tam.json) ---- */
  const GYC = [['anUong', 'Ăn gì', 'an-uong'], ['baiTap', 'Tập gì', 'van-dong'], ['hitTho', 'Thở ra sao', 'hoi-tho'], ['loiSong', 'Dưỡng sinh ra sao', 'duong-sinh'], ['tamTri', 'Giữ lòng ra sao', 'tam-hon']];
  const cham = (k) => {
    const t = tangCua(k); if (!t) return banDo();
    const tach = (x, n) => { const y = n && x.startsWith(`${n}:`) ? x.slice(n.length + 1).trim() : x; return y.replace(/\p{L}/u, (z) => z.toUpperCase()); };
    const troi = (ds) => `<ol class="troi troi--${ds.length}">${ds.map(([g, n]) => { const i = g.indexOf(', '); return `<li><i aria-hidden="true"></i><b>${i < 0 ? g : g.slice(0, i)}${i < 0 ? '' : `<small>${g.slice(i + 2)}</small>`}</b><span>${n}</span></li>`; }).join('')}</ol>`, luuY = (x) => (x ? `<p class="luuy"><b>Lưu ý:</b> ${x}</p>` : '');
    return dau(t.vung, tamBD.bd || (kho.bd && !moDY()) ? 'ban-do/ket-qua' : 'ban-do') + `<div class="ruot"><section class="the giua chamdau">${im(t.anh, 104)}<h2>Đông y gọi là tạng ${t.ten}</h2><p>${t.noi}</p></section>
      <section class="the viecnay"><small>Việc nhỏ hôm nay</small><b>${t.viec}</b></section>
      ${GYC.map(([m, ten, c], i) => { const g = t.gy[m], v = [...g.lam, ...(g.boSung || [])]; return `<details class="the gy gy--${m}"${i ? '' : ' open'} name="gyc"><summary>${im(tru(c).to, 46)}${ten}</summary>${g.ten ? `<h3>${g.ten}</h3>` : ''}${g.dau ? `<ul class="dongbd">${v.map((x, j) => `<li${g.dau[j][1] === 'Nên bớt' ? ' class="bot"' : ''}>${im(g.dau[j][0], 50)}<div><h3>${g.dau[j][1]}</h3><p>${tach(x, g.dau[j][1])}</p></div></li>`).join('')}</ul>` : `<ol class="sobd sobd--song">${v.map((x) => `<li>${x}</li>`).join('')}</ol>`}${g.thucDon ? `<h3>Một ngày ăn thử</h3>${troi([['Sáng', g.thucDon.sang], ['Trưa', g.thucDon.trua], ['Chiều', g.thucDon.chieu]])}` : ''}${luuY(g.luuY)}</details>`; }).join('')}
      <details class="the gy" name="gyc"><summary>${im(HINH.dongho, 46)}Nếp sống một ngày</summary>${troi(D.nep.viec.map((x) => [x.gio, x.viec]))}${luuY(D.nep.luuY)}</details>
      <h2 class="nhom">Tập ngay trong app</h2><ul class="cacbai">${t.bai.map((x) => theBai(bai(x))).join('')}</ul>${MOI_TV()}${AN}</div>`;
  };
  const theCham = () => { const n = noiCham(); if (!n) return `<a class="thelon thelon--bd" href="#ban-do">${im(HINH.bando, 88)}<span><small>Bắt đầu từ đây</small><b>Giải mã bản đồ sức khỏe</b><em>Xem nơi nào nên chăm</em></span></a>`; const t = tangCua(n.v[new Date().getDate() % n.v.length]); return `<section class="the chamnay"><h2 class="muc-t">Chăm mình hôm nay <a href="#ban-do">Bản đồ ›</a></h2><p class="chamnay__v">${t.viec}</p>${theTang(t.hanh, 'Xem ăn gì, tập gì, thở ra sao')}</section>`; };
  /* Trọn nội dung trang Giải mã trên web nay nằm trong app (Thầy Nhơn giao 02/01/2027): Xem nhanh, Con số, Tiên thiên, Hậu thiên, Năm, Đánh giá; gợi ý chăm từng vùng ở cham().
     Điều đánh dấu chỉ nằm trên máy (bd.d). "Đúng với bạn không?" chỉ cộng vào tổng số ẩn danh. Lời giải: noi-dung/luu-tam.json; cách tính chỉ ở máy chủ */
  const TENSO = [['duongDoi', 'Đường đời', 50, 20], ['linhHon', 'Linh hồn', 21, 50], ['nhanCach', 'Nhân cách', 78.5, 50], ['suMenh', 'Sứ mệnh', 50, 80], ['baiHoc', 'Bài học', 50, 50]];
  const PHAN = [['so', 'Con số', 'sen'], ['tien-thien', 'Tiên thiên', 'la'], ['hau-thien', 'Hậu thiên', 'nang'], ['nam', 'Năm nay', 'lich'], ['danh-gia', 'Đánh giá', 'sach']];
  const TANGBD = { tienThien: ['Sức khỏe tiên thiên', 'Bài học từ quá khứ', 'Vốn liếng bạn mang theo từ ngày sinh ra.', 'Bạn đã từng gặp điều nào?', 'la'], hauThien: ['Sức khỏe hậu thiên', 'Cách sống tạo nên', 'Phần đổi thay theo ăn, ngủ, làm việc và cảm xúc mỗi ngày.', 'Gần đây bạn có gặp không?', 'nang'] };
  const GAP = /115|cấp cứu/;
  let soChon = 'baiHoc', namXem = 0, anhTen = 0, anhTep = null, anhLan = 0;
  const dauBD = (bd) => { if (!bd.d) { const h = bd.kq.tang[1].hanh, n = bd.kq.hauThien.hoi.length; bd.d = { hauThien: ((bd.dau || {})[h] || []).filter((i) => i < n), kham: [] }; } return bd.d; };
  const namBD = (k) => k.nam.find((n) => n.y === namXem) || k.nam[0];
  const tichBD = (bd, m, ds, chu) => `<div class="tichds">${ds.map((c, i) => { const co = (dauBD(bd)[m] || []).includes(chu ? c : i); return `<label class="tich"><input type="checkbox" data-bdt="${m}|${chu ? esc(c) : i}"${co ? ' checked' : ''}><span>${esc(c)}</span></label>${chu && co ? `<p class="baokham">${GAP.test(c) ? 'Nếu đang xảy ra, xin gọi 115 ngay, đừng chờ. <a class="nut nut--do nut--nho" href="tel:115">Gọi 115</a>' : 'Xin sắp xếp đi khám sớm, đừng chờ.'}</p>` : ''}`; }).join('')}</div>`;
  // Vùng nên chăm trước: nơi được đánh dấu nhiều hơn; bằng nhau thì theo nếp sống hôm nay
  const vungTruoc = (bd) => { const d = dauBD(bd), [t, h] = bd.kq.tang; return (d.tienThien || []).length > (d.hauThien || []).length ? t.hanh : h.hanh; };
  const hoiDung = (bd, phan, hanh) => { const k = phan === 'namNay' ? phan + namBD(bd.kq).y : phan, c = (bd.gy || {})[k]; return `<section class="the hoidung" role="group" aria-label="Phần này đúng với bạn không?"><b>Phần này đúng với bạn không?</b><p>${[['dung', 'Đúng với tôi'], ['mot-phan', 'Đúng một phần'], ['chua', 'Chưa đúng']].map(([m, t]) => `<button data-bdgy="${phan}|${hanh}|${k}|${m}" aria-pressed="${c === m}">${t}</button>`).join('')}</p><small>${c ? 'Cảm ơn bạn. Câu trả lời giúp lời giải mã sát với mọi người hơn.' : 'App chỉ đếm số lượt bấm, không ghi tên bạn.'}</small></section>`; };
  const DIEM = { // hình người: hành: [[nhãn, bên phải, y của nhãn, [các chấm x, y]]]
    'Mộc': [['Mắt', 1, 52, [[172, 60], [188, 60]]], ['Vai gáy', 0, 104, [[134, 120], [226, 120]]], ['Gan mật', 0, 190, [[160, 180]]]],
    'Hỏa': [['Giấc ngủ', 1, 42, [[180, 40]]], ['Tim mạch', 1, 142, [[188, 146]]]],
    'Thổ': [['Miệng', 1, 78, [[180, 76]]], ['Dạ dày', 1, 186, [[190, 184]]], ['Tiêu hóa', 0, 214, [[178, 212]]]],
    'Kim': [['Mũi họng', 1, 72, [[180, 70], [180, 94]]], ['Phổi', 0, 140, [[158, 142], [202, 142]]], ['Đại tràng', 1, 216, [[180, 216]]]],
    'Thủy': [['Tai', 1, 60, [[152, 64], [208, 64]]], ['Thận, lưng', 0, 190, [[160, 196], [200, 196]]], ['Gối', 1, 262, [[98, 284], [262, 284]]]] };
  const veNguoi = (h) => `<svg class="nguoibd" viewBox="0 0 360 336" role="img" aria-label="Vùng nên lưu tâm: ${DIEM[h].map((x) => x[0]).join(', ')}"><g class="nguoibd__vong"><circle cx="180" cy="168" r="150"/><circle cx="180" cy="168" r="122"/></g><g class="nguoibd__than"><path d="M166 84Q168 104 160 108Q130 112 120 132Q106 172 92 212Q80 250 66 272L92 284Q116 254 132 222L142 178Q146 214 138 246L222 246Q214 214 218 178L228 222Q244 254 268 284L294 272Q280 250 268 212Q254 172 240 132Q230 112 200 108Q192 104 194 84Z"/><path d="M138 240Q70 256 50 286Q44 308 84 308Q132 308 180 296Q228 308 276 308Q316 308 310 286Q290 256 222 240Z"/><ellipse cx="180" cy="58" rx="28" ry="34"/><circle cx="180" cy="21" r="9"/></g>${DIEM[h].map(([t, ben, y, c]) => { const x = ben ? 262 : 98, d = c.reduce((p, q) => (Math.abs(p[0] - x) < Math.abs(q[0] - x) ? p : q)); return `<path class="nguoibd__day" d="M${d[0]} ${d[1]}L${x} ${y - 6}"/>${c.map((k) => `<circle class="nguoibd__toa" cx="${k[0]}" cy="${k[1]}" r="17"/><circle class="nguoibd__cham" cx="${k[0]}" cy="${k[1]}" r="6"/>`).join('')}<text x="${ben ? x + 4 : x - 4}" y="${y}" text-anchor="${ben ? 'start' : 'end'}">${t}</text>`; }).join('')}</svg>`;
  const CANHBD = 'M0-24C-111-93-90-240-21-264Q0-273 21-264C90-240 111-93 0-24Z';
  const hoaSo = (k) => `<div class="hoaso"><svg viewBox="0 0 600 600" aria-hidden="true"><defs><linearGradient id="bdg1" x1="0" y1="1" x2="0" y2="0"><stop stop-color="#5E2338"/><stop offset=".55" stop-color="#96455A"/><stop offset="1" stop-color="#C9768A"/></linearGradient><radialGradient id="bdg2" cx=".42" cy=".36"><stop stop-color="#FFF3CB"/><stop offset=".55" stop-color="#E9C36B"/><stop offset="1" stop-color="#B98429"/></radialGradient></defs>
    ${[45, 135, 225, 315].map((g) => `<path transform="translate(300 300) rotate(${g})" d="${CANHBD}" fill="#3F2A3A" stroke="#C9768A" stroke-opacity=".55" stroke-width="2"/>`).join('')}${[['duongDoi', 0], ['nhanCach', 90], ['suMenh', 180], ['linhHon', 270]].map(([m, g]) => `<g transform="translate(300 300) rotate(${g})${m === soChon ? ' scale(1.06)' : ''}"><path d="${CANHBD}" fill="url(#bdg1)" stroke="${m === soChon ? '#FFF0BF' : '#F0D79B'}" stroke-width="${m === soChon ? 8 : 2.5}"/></g>`).join('')}<circle cx="300" cy="300" r="82" fill="url(#bdg2)" stroke="#FFF0BF" stroke-width="${soChon === 'baiHoc' ? 9 : 3}"/></svg><div role="tablist" aria-label="Năm chỉ số">${TENSO.map(([m, t, x, y]) => `<button role="tab" aria-selected="${m === soChon}" data-bdso="${m}" class="${m === 'baiHoc' ? 'giua' : ''}" style="left:${x}%;top:${y}%"><b>${esc(k.nam5[m].so || '–')}</b><span>${t}</span></button>`).join('')}</div></div>`;
  const menuBD = (co) => `<nav class="menubd" aria-label="Các phần của bản đồ">${PHAN.map(([m, t, h]) => `<a href="#ban-do/ket-qua/${m}"${m === co ? ' aria-current="page"' : ''}>${im(HINH[h], 34)}<span>${t}</span></a>`).join('')}</nav>`;
  const SAU_BD = `<section class="the giua sauhon"><h2>Muốn đi sâu hơn?</h2><p>${D.moi}</p><a class="nut" href="${D.link.zalo}" target="_blank" rel="noopener">Nhắn Thầy Nhơn</a><a class="nut vien" href="${D.link.dat_lich}" target="_blank" rel="noopener">Đặt lịch gặp</a></section>`;
  const phanBD = {
    so: (bd) => { const o = bd.kq.nam5[soChon], n = o.noi; return `<section class="nenhoa">${hoaSo(bd.kq)}<p>Bốn cánh sen là bốn chỉ số, nhụy vàng là bài học sức khỏe. Chạm từng số để mở lời giải.</p></section>
      <article class="the loiso" aria-live="polite"><header><b>${esc(o.so || '–')}</b><span>${soChon === 'baiHoc' ? 'Bài học sức khỏe' : TENSO.find((x) => x[0] === soChon)[1]}<small>hành ${esc(o.hanh || 'chưa rõ')}</small></span></header>${n ? `<h2>${esc(n.tieuDe)}</h2><p class="tomso">${esc(n.tomTat)}</p>${(n.chiTiet || []).map((c) => `<p>${esc(c)}</p>`).join('')}<p class="skso">${im(HINH.tim, 42)}<span><b>Về sức khỏe.</b> ${esc(n.sucKhoe)}</span></p>` : '<p>Tên này chưa đủ chữ để tính chỉ số.</p>'}</article>`; },
    ...Object.fromEntries([['tien-thien', 'tienThien', 0], ['hau-thien', 'hauThien', 1]].map(([m, k, i]) => [m, (bd) => {
      const n = bd.kq[k], t = TANGBD[k], h = bd.kq.tang[i].hanh, H = bd.kq.hanh[h];
      return `<article class="the bangbd bangbd--${i}"><header>${im(HINH[t[4]], 76)}<span><small>${t[1]}</small><h2>${t[0]}</h2></span></header><p>${t[2]}</p>${veNguoi(h)}<p class="giua">Hành <b>${h}</b>: ${esc(H.tang)}</p><div class="vungbd"><b>${esc(H.vung)}</b>${esc(n.baiHoc)}</div><ul class="dongbd">${n.phan.map((x) => `<li>${im(D.hp[x.ten] || tangCua(h).anh, 52)}<div><h3>${esc(x.ten)}</h3><p>${esc(x.noi)}</p></div></li>`).join('')}</ul></article>
      <section class="the"><h2>${t[3]}</h2><p class="nho">Chạm vào điều đúng với bạn.</p>${tichBD(bd, k, n.hoi)}</section>
      <section class="the khambd"><h2>${im(HINH.kham, 40)}Nên đi khám khi có</h2><p class="nho">Chạm vào nếu bạn đang gặp.</p>${tichBD(bd, 'kham', n.kham, 1)}</section>${hoiDung(bd, k, h)}`; }])),
    nam: (bd) => { const k = bd.kq, x = namBD(k), n = x.noi; return `${k.nam[1] ? `<div class="tab tab--2">${k.nam.map(({ y }) => `<button data-bdnam="${y}" aria-pressed="${y === x.y}" aria-selected="${y === x.y}">Năm ${y}</button>`).join('')}</div>` : ''}${bd.nam !== new Date().getFullYear() ? '<p class="luuy">Đã sang năm mới. <a href="#ban-do/nhap">Giải mã lại</a> để xem năm nay.</p>' : ''}
      <article class="the bangbd bangbd--2"><header><b class="sonam" aria-hidden="true">${esc(x.so)}</b><span><small>${bd.nam === new Date().getFullYear() ? `Hiện tại, bạn ${k.tuoi} tuổi` : `Năm ${bd.nam}, bạn ${k.tuoi} tuổi`}</small><h2>Sức khỏe lưu niên ${x.y}</h2></span></header><div class="vungbd"><b>${esc(n.tieuDe)}</b>Năm ${x.y} với bạn là năm số ${esc(x.so)}, hành ${esc(x.hanh)}. ${esc(n.tomTat)}</div><h3>Năm ${x.y} nên chú ý</h3><ol class="sobd">${n.chuY.map((c) => `<li>${esc(c)}</li>`).join('')}</ol></article>
      <section class="the"><h2>Bạn thấy mình có</h2><p class="nho">Chạm vào điều đúng với bạn.</p>${tichBD(bd, `nam${x.y}`, n.hoi)}</section>
      <section class="the"><h2>Theo tuổi của bạn</h2><p>Sách Tố Vấn viết về tuổi này: ${esc(k.moc[1])}. Nên để ý ${esc(k.moc[2])}.</p>${k.mocToi ? `<p>Mốc kế tiếp là ${k.mocToi.tuoi} tuổi, năm ${k.mocToi.nam}: chuẩn bị trước cho ${esc(k.mocToi.y)}.</p>` : ''}</section>
      <section class="the"><h2>${im(HINH.kham, 40)}Nên hỏi bác sĩ về sàng lọc</h2><ul class="cham">${['Đo huyết áp', ...k.sangLoc].map((c) => `<li>${esc(c)}</li>`).join('')}</ul><p class="nho">Mục này chỉ dựa vào tuổi và giới tính, không dựa vào con số.</p></section>${hoiDung(bd, 'namNay', x.hanh)}`; },
    'danh-gia': (bd) => { const k = bd.kq, d = dauBD(bd), x = namBD(k), G = k.danhGia, [tt, ht] = k.tang.map((t) => t.hanh);
      const nhom = [['tienThien', 'Tiên thiên', k.tienThien.hoi], ['hauThien', 'Hậu thiên', k.hauThien.hoi], [`nam${x.y}`, `Năm ${x.y}`, x.noi.hoi]], hoi = nhom.flatMap(([m, , ds]) => (d[m] || []).map((i) => ds[i])), kham = d.kham || [], tong = hoi.length + kham.length, dem = (m) => (d[m] || []).length;
      const nhat = tt === ht || hoi.length < 2 ? null : dem('tienThien') > hoi.length / 2 ? tt : dem('hauThien') > hoi.length / 2 ? ht : null, liet = (ds) => `<ul class="cham">${ds.map((c) => `<li>${esc(c)}</li>`).join('')}</ul>`;
      return `${kham.length ? `<section class="the dung"><h2>Việc cần làm trước</h2><p>${esc(G.dauHieuKham)}</p><ul>${kham.map((c) => `<li>${esc(c)}</li>`).join('')}</ul>${kham.some((c) => GAP.test(c)) ? '<a class="nut nut--do" href="tel:115">Gọi 115</a>' : ''}</section>` : ''}
      <article class="the bangbd bangbd--3"><header>${im(HINH.sach, 76)}<span><small>Từ những điều bạn đánh dấu</small><h2>Đánh giá của bạn</h2></span></header><ul class="cotbd">${nhom.map(([m, t, ds]) => `<li><b>${t}</b><u aria-hidden="true">${ds.map((_, i) => `<i${i < dem(m) ? ' class="co"' : ''}></i>`).join('')}</u><span>${dem(m)} trên ${ds.length}</span></li>`).join('')}</ul>${hoi.length ? `<h3>Bạn đã đánh dấu</h3>${liet(hoi)}` : ''}
      ${[G[!tong ? 'khong' : tong < 4 ? 'it' : 'nhieu'], tt === ht ? G.trungVung : nhat ? G.noiBat[nhat] : ''].filter(Boolean).map((c) => `<p>${esc(c)}</p>`).join('')}<p class="nho">Danh sách này chỉ nằm trên máy của bạn, không gửi đi đâu.</p></article>
      <h2 class="muc-t">Gợi ý chăm sóc cho bạn</h2><p class="dan">Chọn vùng muốn chăm trước. Đây là những gợi ý căn bản, làm nhẹ nhàng, vừa sức.</p>${[vungTruoc(bd), ...k.vung].filter((h, i, a) => a.indexOf(h) === i).map((h, i) => theTang(h, `${i ? '' : 'Nên chăm trước · '}Ăn, tập, thở, giữ lòng`)).join('')}${SAU_BD}`; }
  };
  const BABD = ['Từ ngày sinh (tiên thiên)', 'Từ cách sống (hậu thiên)', 'Bài học sức khỏe'];
  const xemNhanh = (bd) => { const k = bd.kq, d = dauBD(bd), h = vungTruoc(bd), kham = (d.kham || []).length;
    return `<article class="the bangbd bangbd--tom"><header>${im(HINH.sen, 76)}<span><small>Xem nhanh</small><h2>Ba vùng của bạn</h2></span></header><ul class="bavung">${k.tang.map((t, i) => `<li><a href="#ban-do/cham/${tangCua(t.hanh).ma}">${im(tangCua(t.hanh).anh, 54)}<span><small>${BABD[i]}</small><b>${esc(k.hanh[t.hanh].vung)}</b></span><i>›</i></a></li>`).join('')}</ul>${k.vung.length < 3 ? '<p class="nho">Có vùng được nhắc nhiều lần: đó là nơi nên để tâm trước, không có nghĩa là bệnh nặng hơn.</p>' : ''}
      <div class="viecbd">${im(kham ? HINH.kham : HINH.nang, 50)}<p><b>Một việc nên làm hôm nay</b>${kham ? 'Sắp xếp đi khám, vì bạn đã đánh dấu điều nên đi khám. Nếu đang nguy cấp, xin gọi <a href="tel:115">115</a>.' : `${esc(tangCua(h).viec)}.`}</p></div></article>
      <h2 class="muc-t">Mở từng phần</h2><div class="nam nam--bd">${[['so', 'Năm con số của bạn', 'Năm góc nhìn về chính mình'], ['tien-thien', 'Sức khỏe tiên thiên', 'Vốn liếng mang theo từ ngày sinh'], ['hau-thien', 'Sức khỏe hậu thiên', 'Cách sống hôm nay tạo nên'], ['nam', `Sức khỏe lưu niên ${k.nam[0].y}`, 'Năm nay nên chú ý điều gì'], ['danh-gia', 'Đánh giá và gợi ý', 'Gom điều bạn đánh dấu, chỉ cách chăm']].map(([m, t, n]) => `<a href="#ban-do/ket-qua/${m}">${im(HINH[PHAN.find((x) => x[0] === m)[2]], 52)}<span><b>${t}</b><small>${n}</small></span><i>›</i></a>`).join('')}</div>
      <a class="nut vien" href="#ban-do/ket-qua/anh">Lưu ảnh bản đồ</a>${MOI_TV()}<p class="doi">${tamBD.bd ? '<a href="#ban-do">Về bản đồ của tôi</a>' : '<a href="#ban-do/nhap">Nhập lại</a>'}<button data-moi>Giải mã cho người khác</button></p>${VESO}`; };
  const VESO = `<details class="the"><summary>Về thần số học, ngũ hành</summary><p>Thần số học và ngũ hành ở đây là cách gợi nhắc theo truyền thống. Chưa có bằng chứng khoa học cho thấy họ tên hay ngày sinh dự đoán được bệnh.</p><p><a href="#an-toan">Khi nào cần đi khám?</a></p></details>`;
  const anhBD = (bd) => `<section class="the giua hopanh"><img alt="Ảnh tóm tắt ba vùng nên lưu tâm và một việc nên làm hôm nay" width="1080" height="1440" hidden><p role="status">Đang vẽ ảnh…</p><label class="tich"><input type="checkbox" data-anhten${anhTen ? ' checked' : ''}><span>Ghi tên ${tamBD.bd ? esc(bd.v.ten) : 'tôi'} lên ảnh</span></label><a class="nut" data-anhluu download="ban-do-suc-khoe.png" hidden>Lưu ảnh về máy</a><button class="nut vien" data-anhgui hidden>Gửi cho người thân</button><p class="nho">Nếu bấm lưu không được, chạm giữ vào ảnh rồi chọn Lưu. Ảnh tạo ngay trên máy của bạn, không gửi lên mạng.</p></section>`;
  const ketQua = (m) => {
    const bd = kqBD(); if (!bd) return nhap(); if (!bd.kq.goiY || !bd.kq.danhGia) return nhap();
    const i = PHAN.findIndex((x) => x[0] === m), ten = m === 'anh' ? 'Ảnh bản đồ' : i < 0 ? `Bản đồ sức khỏe của ${esc(bd.v.ten)}` : m === 'nam' ? `Năm ${namBD(bd.kq).y}` : PHAN[i][1], toi = PHAN[i + 1];
    return dau(ten, i < 0 && m !== 'anh' ? 'ban-do' : 'ban-do/ket-qua') + `${i < 0 ? '' : menuBD(m)}<div class="ruot">${NHAN}${m === 'anh' ? anhBD(bd) : i < 0 ? xemNhanh(bd) : phanBD[m](bd)}${i >= 0 && toi ? `<a class="nut" href="#ban-do/ket-qua/${toi[0]}">Xem tiếp: ${toi[1]}</a>` : ''}<p class="an">Đây là lời nhắc để tự quan sát, không phải kết quả khám bệnh. <span>Nguy cấp gọi <a href="tel:115">115</a>.</span></p></div>`;
  };
  // Ảnh 1080 × 1440 vẽ trên máy khách: không ghi ngày sinh, con số hay điều đã đánh dấu
  const taiAnh = (src) => new Promise((ok) => { const z = new Image(); z.onload = () => ok(z); z.onerror = () => ok(null); z.src = src; });
  const veAnhBD = async () => {
    const lan = ++anhLan, bd = kqBD(), hop = $('.hopanh'); if (!bd || !hop) return;
    const k = bd.kq, W = 1080, H = 1440, c = document.createElement('canvas'), x = c.getContext('2d'); c.width = W; c.height = H;
    const ba = k.tang.map((t, i) => ({ ten: BABD[i], vung: k.hanh[t.hanh].vung, anh: tangCua(t.hanh).anh })), to = (n) => `700 ${n}px LoraK, Georgia, serif`, thuong = (n, d = 500) => `${d} ${n}px system-ui, sans-serif`;
    const [vong, ...hinh] = await Promise.all([taiAnh('/assets/img/giai-ma/vong-nam-so.webp'), ...ba.map((v) => taiAnh(v.anh)), document.fonts.load(to(54), 'GIẢI MÃ BẢN ĐỒ SỨC KHỎE').catch(() => {})]);
    const viet = (t, y, font, mau, rong = W - 140, giua = W / 2, can = 'center') => { x.font = font; x.fillStyle = mau; x.textAlign = can; const co = +font.match(/(\d+)px/)[1]; let d = ''; for (const w of t.split(' ')) { if (d && x.measureText(`${d} ${w}`).width > rong) { x.fillText(d, giua, y); y += co * 1.3; d = w; } else d = d ? `${d} ${w}` : w; } x.fillText(d, giua, y); };
    const vua = (t, n, f, rong) => { x.font = f(n); while (n > 26 && x.measureText(t).width > rong) x.font = f(--n); return f(n); };
    const o = (l, t, w, h, mau, vien) => { x.beginPath(); if (x.roundRect) x.roundRect(l, t, w, h, 30); else x.rect(l, t, w, h); x.fillStyle = mau; x.fill(); if (vien) { x.strokeStyle = vien; x.lineWidth = 4; x.stroke(); } };
    const nen = x.createRadialGradient(W / 2, 330, 60, W / 2, 500, 1000); nen.addColorStop(0, '#1D7A4E'); nen.addColorStop(.5, '#07402D'); nen.addColorStop(1, '#021A14'); x.fillStyle = nen; x.fillRect(0, 0, W, H); x.strokeStyle = '#E3B65B'; x.lineWidth = 4; x.strokeRect(28, 28, W - 56, H - 56);
    viet('GIẢI MÃ BẢN ĐỒ SỨC KHỎE', 112, vua('GIẢI MÃ BẢN ĐỒ SỨC KHỎE', 54, to, W - 130), '#F3D386'); viet('Góc nhìn văn hóa · tâm linh', 164, thuong(30), '#F4E9CC'); if (vong) x.drawImage(vong, W / 2 - 181, 184, 362, 300);
    const ten = anhTen ? bd.v.ten : 'Ba vùng nên lưu tâm của tôi'; viet(ten, 540, vua(ten, 46, to, W - 160), '#FFF0C4', 9999);
    let y = 568; ba.forEach((v, i) => { o(70, y, W - 140, 152, '#FBF4DF', '#E3B65B'); if (hinh[i]) x.drawImage(hinh[i], 100, y + 24, 104, 104); viet(v.ten, y + 56, thuong(30, 600), '#5D5642', 740, 236, 'left'); viet(v.vung, y + 112, vua(v.vung, 44, to, 750), '#14493A', 9999, 236, 'left'); y += 170; });
    const viec = `${tangCua(vungTruoc(bd)).viec}.`; x.font = thuong(34, 600); const hai = x.measureText(viec).width > W - 220; y += hai ? 4 : 24; o(70, y, W - 140, hai ? 190 : 146, '#F3D386'); viet('Một việc nên làm hôm nay', y + 58, to(36), '#5A3510'); viet(viec, y + 110, thuong(34, 600), '#2B2A20', W - 220);
    viet('Lời nhắc để tự quan sát, không thay thế khám và điều trị y khoa.', 1326, thuong(27), '#F4E9CC'); viet('App Sức khỏe Tỉnh thức Việt · nguyenquynhon.com/app', 1376, thuong(30, 700), '#F3D386');
    const b = await new Promise((ok) => { c.toBlob(ok, 'image/png'); }); if (lan !== anhLan || !hop.isConnected) return; if (!b) { $('[role=status]', hop).textContent = 'Chưa vẽ được ảnh. Xin thử lại.'; return; }
    const i = $('img', hop); if (i.src) URL.revokeObjectURL(i.src); anhTep = new File([b], 'ban-do-suc-khoe.png', { type: 'image/png' }); i.src = URL.createObjectURL(anhTep); i.hidden = false; $('[role=status]', hop).textContent = ''; const l = $('[data-anhluu]', hop); l.href = i.src; l.hidden = false; $('[data-anhgui]', hop).hidden = !(navigator.canShare && navigator.canShare({ files: [anhTep] }));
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

  /* ---- Lịch: mỗi ngày một trang nhật ký (Thầy Nhơn giao 01/01/2027) ---- */
  let thang = 0;
  const TENCN = { nhe: 'nhẹ hơn', cu: 'như cũ', kho: 'khó chịu hơn' };
  const NOI = [['nha', 'Ở nhà'], ['troi', 'Ngoài trời'], ['lop', 'Ở lớp'], ['lam', 'Nơi làm việc'], ['chua', 'Ở chùa']], tenNoi = (n) => (NOI.find((x) => x[0] === n) || ['', ''])[1];
  const chonNoi = (co) => NOI.map(([k, t]) => `<button data-noi="${k}" aria-pressed="${co.includes(k)}">${t}</button>`).join('');
  const DG = [['ngu', 'Giấc ngủ', [['ngon', 'Ngon'], ['vua', 'Tạm'], ['kho', 'Khó ngủ']]], ['nguoi', 'Trong người', [['khoe', 'Khỏe'], ['vua', 'Vừa'], ['met', 'Mệt']]], ['long', 'Trong lòng', [['an', 'An'], ['vua', 'Vừa'], ['ban', 'Bận tâm'], ['lo', 'Lo, buồn']]]];
  /* ---- Sáng ngủ dậy: đánh dấu vài giây, rồi so bảy ngày này với bảy ngày trước (Thầy Nhơn giao 01/01/2027) ---- */
  const DAY = [['khoe', 'Khỏe'], ['vua', 'Vừa'], ['met', 'Mệt']], CHO = [['dau', 'Đầu'], ['mat', 'Mắt'], ['mui', 'Mũi, họng'], ['vaigay', 'Cổ, vai, gáy'], ['lung', 'Lưng'], ['goi', 'Gối, khớp'], ['te', 'Tê tay chân'], ['bung', 'Bụng'], ['nguc', 'Tức ngực, khó thở'], ['khac', 'Chỗ khác']];
  const tenCho = (c) => (CHO.find((x) => x[0] === c) || ['', ''])[1], tenDay = (v) => (DAY.find((x) => x[0] === v) || ['', ''])[1];
  let moSang = 0;
  const xongSang = (n) => n && n.day && (n.cho || []).length;
  const ruotSang = (k) => { const n = kho.ngay[k] || {}, co = n.cho || []; return `<div class="tudg"><div><b id="sg-ngu">Đêm qua ngủ</b><p role="group" aria-labelledby="sg-ngu">${DG[0][2].map(([v, t], i) => `<button class="m${i}" data-dg="${k}|ngu|${v}" aria-pressed="${n.ngu === v}">${t}</button>`).join('')}</p></div><div><b id="sg-day">Trong người thấy</b><p role="group" aria-labelledby="sg-day">${DAY.map(([v, t], i) => `<button class="m${i}" data-dg="${k}|day|${v}" aria-pressed="${n.day === v}">${t}</button>`).join('')}</p></div></div>
      <div class="chosang"><b id="sg-cho">Chỗ nào chưa ổn?</b><div class="noi" role="group" aria-labelledby="sg-cho"><button data-cho="${k}|khong" aria-pressed="${co.includes('khong')}">Không có chỗ nào</button>${CHO.map(([v, t]) => `<button data-cho="${k}|${v}" aria-pressed="${co.includes(v)}">${t}</button>`).join('')}</div></div>
      ${co.includes('nguc') ? '<div class="the dung"><p><b>Tức ngực, khó thở là dấu hiệu cần đi khám ngay.</b> Đang đau, khó thở nhiều thì gọi 115.</p><a class="nut nut--do" href="tel:115">Gọi 115</a></div>' : ''}${co.includes('te') ? '<p class="luuy">Tê yếu một bên người đến đột ngột thì gọi <a href="tel:115">115</a> ngay.</p>' : ''}`; };
  const theSang = (k) => { const n = kho.ngay[k]; if (xongSang(n) && !moSang) { const c = n.cho.filter((x) => x !== 'khong'); return `<section class="the sangxong">${im(HINH.nang, 44)}<p><b>Sáng nay: ${tenDay(n.day).toLowerCase()}</b><small>${c.length ? `Chưa ổn: ${c.map((x) => tenCho(x).toLowerCase()).join('; ')}` : 'Không có chỗ nào chưa ổn'}</small></p><button data-mosang>Sửa</button>${c.includes('nguc') ? '<a class="nut nut--do" href="tel:115">Đang khó thở: gọi 115</a>' : ''}</section>`; }
    return `<section class="the sang"><h2>${im(HINH.nang, 40)}Sáng nay ngủ dậy</h2>${ruotSang(k)}${xongSang(n) ? '<button class="nut" data-xongsang>Xong</button>' : ''}</section>`; };
  const bieuSang = () => {
    const ks = Array.from({ length: 14 }, (_, i) => ma(lui(13 - i))), co = ks.filter((k) => kho.ngay[k] && kho.ngay[k].day), dem = {}; co.forEach((k) => (kho.ngay[k].cho || []).forEach((c) => { if (c !== 'khong') dem[c] = (dem[c] || 0) + 1; }));
    if (!co.length) return ''; const hay = Object.entries(dem).sort((a, b) => b[1] - a[1]).slice(0, 4), cot = (k) => { const n = kho.ngay[k] || {}, i = { khoe: 0, vua: 1, met: 2 }[n.day]; return `<li${k === ma() ? ' class="nay"' : ''}><u class="${n.day ? `m${i}` : 'rong'}" style="height:${n.day ? [56, 36, 18][i] : 5}px"></u><small>${+k.slice(8)}</small><span class="an-chu">${n.day ? tenDay(n.day) : 'chưa ghi'}</span></li>`; };
    return `<section class="the bieusang"><h2>Buổi sáng của tôi</h2><p class="nho">Có ghi ${co.length} trên 14 ngày. Ngày trống là ngày chưa ghi.</p><div class="cot14"><div><ol>${ks.slice(0, 7).map(cot).join('')}</ol><small>Tuần trước</small></div><div><ol>${ks.slice(7).map(cot).join('')}</ol><small>Bảy ngày này</small></div></div><p class="chuthich chuthich--s"><span><u class="m0"></u>Khỏe</span><span><u class="m1"></u>Vừa</span><span><u class="m2"></u>Mệt</span></p>
      ${hay.length ? `<h3>Chỗ hay chưa ổn, 14 ngày</h3><ul class="tb-bai">${hay.map(([c, n]) => `<li><span>${tenCho(c)}</span><b>${n} sáng</b></li>`).join('')}</ul>` : ''}</section>`;
  };
  const BUOI3 = [['sang', 'Sáng'], ['ngay', 'Ngày'], ['toi', 'Tối']];
  const tenBai = (l) => (bai(l.b) ? bai(l.b).ten : l.b === 'ngoi' ? 'Ngồi yên' : l.b === 'hat' ? 'Trọn một chuỗi hạt' : l.t && tru(l.t) ? `Tự tập: ${tru(l.t).ngan.toLowerCase()}` : 'Bài tập');
  const phutCua = (l) => l.m || l.p || 0;  // phút ngồi thật đứng trước phút đã chọn
  const ngayTap = () => Object.keys(kho.ngay).filter(coTap).sort();
  const coGi = (n) => n && ((n.lam || []).length || n.ghi || n.ngu || n.nguoi || n.long || n.day || (n.cho || []).length);
  /* chạm một ô trong bảng: tích hoặc bỏ tích việc tự ghi; việc tập trong app thì giữ nguyên */
  const tichO = (k, t, b) => { const n = ngayCua(k), co = n.lam.filter((x) => truCua(x) === t && buoiCua(x) === b), tay = co.find((x) => x.b === 'ngoai'); if (tay) { n.lam = n.lam.filter((x) => x !== tay); (n.bo ||= []).push(tay.i); daSua(k); } else if (co.length) thongBao(`Đã ghi từ bài “${tenBai(co[0])}”.`); else themLam({ b: 'ngoai', t, k: b, g: k === ma() && buoi() === b ? gioNay() : '' }, k); };
  const bang = (k) => { const n = kho.ngay[k] || { lam: [] }; return `<table class="bang"><thead><tr><th><span class="an-chu">Trụ cột</span></th>${BUOI3.map(([, t]) => `<th>${t}</th>`).join('')}</tr></thead><tbody>${D.tru.map((t) => `<tr><th><a href="#tru/${t.id}">${im(t.to, 34)}${t.ngan}</a></th>${BUOI3.map(([b, tb]) => { const co = n.lam.some((x) => truCua(x) === t.id && buoiCua(x) === b); return `<td><button data-o="${k}|${t.id}|${b}" aria-pressed="${co}" aria-label="${t.ngan}, buổi ${tb.toLowerCase()}">${co ? '✓' : ''}</button></td>`; }).join('')}</tr>`).join('')}</tbody></table>`; };
  const trangNgay = (k) => {
    const [y, m, d] = k.split('-').map(Number), t = new Date(y, m - 1, d, 12), a = AL(t), n = kho.ngay[k] || { lam: [] }, l = le(t), ke = (i) => { const x = new Date(t); x.setDate(x.getDate() + i); return ma(x); };
    return dau(k === ma() ? 'Nhật ký hôm nay' : `Nhật ký ngày ${d}/${m}`, 'lich') + `<div class="ruot"><nav class="doingay"><a href="#lich/${ke(-1)}" aria-label="Ngày trước">‹</a><p><b>${THU[t.getDay()]}, ${d}/${m}/${y}</b><small>Âm lịch ${a.d} ${thangAL(a).toLowerCase()}, năm ${namAL(t, a)}${l ? ` <br>${l}` : ''}</small></p>${ke(1) <= ma() ? `<a href="#lich/${ke(1)}" aria-label="Ngày sau">›</a>` : '<span></span>'}</nav>
      <section class="the sang"><h2>${im(HINH.nang, 40)}Sáng ngủ dậy</h2>${ruotSang(k)}</section>
      <section class="the"><h2>${k === ma() ? 'Hôm nay' : 'Ngày ấy'} tôi đã chăm mình</h2><p class="nho">Chạm vào ô để đánh dấu. Bài tập trong app tự ghi vào đây.</p>${bang(k)}</section>
      ${n.lam.length ? `<section class="the"><h2>Đã tập những gì</h2><ul class="datap">${n.lam.map((x) => `<li><time>${esc(x.g || BUOI3.find((z) => z[0] === buoiCua(x))[1])}</time><span><b>${tenBai(x)}</b><small>${[phutCua(x) && `${phutCua(x)} phút`, x.n && tenNoi(x.n), x.c && `thấy ${TENCN[x.c]}`].filter(Boolean).join(' · ')}</small></span></li>`).join('')}</ul></section>` : ''}
      <section class="the"><h2>Tôi tập ở đâu?</h2><div class="noi">${chonNoi([...new Set([...(n.noi || []), ...n.lam.map((x) => x.n).filter(Boolean)])])}</div></section>
      <section class="the tudg"><h2>Cuối ngày</h2>${DG.slice(1).map(([q, tq, ds]) => `<div><b id="dg-${q}">${tq}</b><p role="group" aria-labelledby="dg-${q}">${ds.map(([v, tv], i) => `<button class="m${i}" data-dg="${k}|${q}|${v}" aria-pressed="${n[q] === v}">${tv}</button>`).join('')}</p></div>`).join('')}</section>
      <section class="the"><h2><label for="ghi">Viết vài dòng</label></h2><textarea id="ghi" data-k="${k}" rows="4" maxlength="1900" placeholder="Hôm nay mình đã làm gì, nhận ra điều gì?">${esc(n.ghi || '')}</textarea><p class="nho" id="daluu" role="status">Viết tới đâu, app lưu tới đó.</p></section>
      ${MOI_TV()}${AN}</div>`;
  };
  const thongKe = (d) => { const so = new Date(d.getFullYear(), d.getMonth() + 1, 0).getDate(), dau0 = ma(d).slice(0, 8), ks = ngayTap().filter((k) => k.startsWith(dau0)), lam = ks.flatMap((k) => kho.ngay[k].lam), t = new Date(), qua = ma(d).slice(0, 7) === ma().slice(0, 7) ? t.getDate() : so; return { so, qua, ks, lam, n: ks.length, b: Object.fromEntries(BUOI3.map(([b]) => [b, ks.filter((k) => dauBuoi(k).includes(b)).length])), tru: Object.fromEntries(D.tru.map((x) => [x.id, ks.filter((k) => noTru(x.id, k)).length])), phut: lam.reduce((s, x) => s + phutCua(x), 0), dg: DG.map(([q, tq, ds]) => [tq, ds.map(([v, tv]) => [tv, Object.keys(kho.ngay).filter((k) => k.startsWith(dau0) && kho.ngay[k][q] === v).length])]) }; };
  const tienBo = (d) => {
    const x = thongKe(d), tr = thongKe(new Date(d.getFullYear(), d.getMonth() - 1, 1)), m = d.getMonth() + 1, dem = {}; x.lam.forEach((l) => { const t = tenBai(l); dem[t] = (dem[t] || 0) + 1; });
    if (!x.n && !x.dg.some(([, v]) => v.some(([, c]) => c))) return `<section class="the giua"><h2>Tháng ${m} của tôi</h2><p class="nho">Tập một bài, hoặc chạm vào một ngày trên lịch để đánh dấu. Những điều bạn ghi sẽ hiện ở đây.</p></section>`;
    const gan = (q, v) => Array.from({ length: 7 }, (_, i) => kho.ngay[ma(lui(i))]).filter((n) => n && n[q] === v).length, lo = [['ngu', 'kho', 'khó ngủ'], ['nguoi', 'met', 'mệt'], ['long', 'lo', 'lo buồn']].filter(([q, v]) => gan(q, v) >= 3).map((z) => z[2]);
    return `<section class="the tienbo"><h2>Tháng ${m} của tôi</h2><p class="tb-to"><b>${x.n}</b><span>ngày có tập <br>trong ${x.qua} ngày đã qua</span></p>${tr.n ? `<p class="nho">Tháng trước: ${tr.n} ngày.</p>` : ''}
      <ul class="tb-buoi">${BUOI3.map(([b, t]) => `<li><u class="c-${b}"></u><b>${x.b[b]}</b><small>${{ sang: 'buổi sáng', ngay: 'trong ngày', toi: 'buổi tối' }[b]}</small></li>`).join('')}</ul>
      <h3>Năm trụ cột</h3><ul class="tb-tru">${D.tru.map((t) => `<li><span>${t.ngan}</span><div class="tb-vach"><i style="width:${Math.round(x.tru[t.id] / x.qua * 100)}%"></i></div><b>${x.tru[t.id]} ngày</b></li>`).join('')}</ul>
      ${Object.keys(dem).length ? `<h3>Bài đã tập</h3><ul class="tb-bai">${Object.entries(dem).sort((p, q) => q[1] - p[1]).slice(0, 6).map(([t, c]) => `<li><span>${t}</span><b>${c} lần</b></li>`).join('')}</ul>` : ''}
      ${x.dg.some(([, v]) => v.some(([, c]) => c)) ? `<h3>Tự đánh giá</h3><ul class="tb-dg">${x.dg.filter(([, v]) => v.some(([, c]) => c)).map(([t, v]) => `<li><span>${t}</span><div>${v.map(([, c], i) => (c ? `<i class="m${i}" style="flex:${c}"></i>` : '')).join('')}</div><small>${v.filter(([, c]) => c).map(([tv, c]) => `${tv} ${c}`).join(' · ')}</small></li>`).join('')}</ul>` : ''}
      ${lo.length ? `<p class="luuy">Tuần này bạn ghi ${lo.join(', ')} nhiều ngày. Kéo dài thì nên đi khám. Bạn cũng có thể <a href="#hoi-thay">hỏi Thầy Nhơn</a>.</p>` : ''}</section>`;
  };
  const lichMan = () => {
    const g = new Date(), d = new Date(g.getFullYear(), g.getMonth() + thang, 1), so = new Date(d.getFullYear(), d.getMonth() + 1, 0).getDate(), lech = (d.getDay() + 6) % 7, nd = (i) => new Date(d.getFullYear(), d.getMonth(), i, 12);
    const les = Array.from({ length: so }, (_, i) => [i + 1, le(nd(i + 1))]).filter((x) => x[1]);
    return dau('Nhật ký') + `<div class="ruot">${thang === 0 ? `${tuanNay()}<section class="thd thd--nk"><img src="${hinhTru('tam-hon')}" alt="" width="900" height="985"><div><p>Ngồi lại với mình một chút</p><a class="nut" href="#lich/${ma()}">Ghi nhật ký hôm nay</a></div></section><p class="an">${kho.tk ? 'Nhật ký lưu trên máy và trong tài khoản của bạn.' : 'Nhật ký chỉ lưu trên máy này. Không ai khác xem được.'}</p>` : ''}<section class="the lich"><header><button data-thang="-1" aria-label="Tháng trước">‹</button><h2>Tháng ${d.getMonth() + 1} năm ${d.getFullYear()}</h2><button data-thang="1" aria-label="Tháng sau"${thang >= 2 ? ' disabled' : ''}>›</button></header><div class="luoi">${['Hai', 'Ba', 'Tư', 'Năm', 'Sáu', 'Bảy', 'CN'].map((x) => `<b>${x}</b>`).join('')}${'<span></span>'.repeat(lech)}${Array.from({ length: so }, (_, i) => { const t = nd(i + 1), k = ma(t), a = AL(t), lop = `${coTap(k) ? 'co' : ''}${k === ma() ? ' nay' : ''}${a.d === 15 || a.d === 1 ? ' ram' : ''}${t.getDay() ? '' : ' cn'}`, r = `${i + 1}<small>${a.d === 1 ? `1/${a.m}` : a.d}</small>${cham3(k)}`; return k <= ma() ? `<a class="${lop}" href="#lich/${k}">${r}</a>` : `<span class="${lop}">${r}</span>`; }).join('')}</div><p class="chuthich"><span><u class="c-sang"></u>Sáng</span><span><u class="c-ngay"></u>Ngày</span><span><u class="c-toi"></u>Tối</span></p><p class="nho">Chạm vào một ngày để mở trang nhật ký.</p></section>
      ${thang === 0 ? bieuSang() : ''}${thang <= 0 ? tienBo(d) : ''}
      ${les.length ? `<section class="the"><h2>Ngày đáng nhớ trong tháng</h2><ul class="datap">${les.map(([i, t]) => `<li><time>${i}/${d.getMonth() + 1}</time><span><b>${t}</b></span></li>`).join('')}</ul></section>` : ''}
      <a class="thelon" href="#hoi-thay">${im(HINH.lk, 80)}<span><b>Cần hỏi sâu hơn?</b><em>Gửi câu hỏi, gặp Thầy Nhơn</em></span></a>${AN}</div>`;
  };
  const chuSo = () => 'NHẬT KÝ SỨC KHỎE TỈNH THỨC\n\n' + Object.keys(kho.ngay).sort().filter((x) => coGi(kho.ngay[x])).map((x) => { const y = kho.ngay[x]; return `${doiNgay(x)}/${x.slice(0, 4)}\n${y.lam.map((l) => `${[l.g, tenBai(l), phutCua(l) && `${phutCua(l)} phút`, l.n && tenNoi(l.n), l.c && `thấy ${TENCN[l.c]}`].filter(Boolean).join(', ')}\n`).join('')}${y.day ? `Sáng dậy: ${tenDay(y.day).toLowerCase()}${(y.cho || []).filter((c) => c !== 'khong').length ? `, chưa ổn: ${y.cho.filter((c) => c !== 'khong').map((c) => tenCho(c).toLowerCase()).join('; ')}` : ''}\n` : ''}${DG.filter(([q]) => y[q]).map(([q, t, ds]) => `${t}: ${(ds.find((z) => z[0] === y[q]) || ['', ''])[1]}\n`).join('')}${y.ghi ? `${y.ghi}\n` : ''}`; }).join('\n');

  /* ---- Tài khoản: dùng chung tài khoản của web (Đặt lịch), nhật ký đồng bộ nhiều máy ---- */
  const goi = async (duong, than) => { const r = await fetch(`/api/thuc-hanh/${duong}`, { method: 'POST', credentials: 'same-origin', headers: { 'content-type': 'application/json', 'x-pe': '1' }, body: JSON.stringify(than || {}) }), j = await r.json().catch(() => ({})); if (!r.ok) throw Object.assign(new Error(j.loi || 'Máy chủ chưa trả lời, xin thử lại sau.'), { ma: r.status }); return j; };
  const gop = (a, b) => { const [cu, moi] = (a.s || 0) <= (b.s || 0) ? [a, b] : [b, a], bo = [...new Set([...(a.bo || []), ...(b.bo || [])])], m = new Map(); for (const x of [...(cu.lam || []), ...(moi.lam || [])]) if (!bo.includes(x.i)) m.set(x.i, { ...m.get(x.i), ...x }); return { ...moi, bo, lam: [...m.values()].sort((x, y) => (x.g || '').padStart(5, '0').localeCompare((y.g || '').padStart(5, '0'))) }; };
  let dangDB = false, hen = 0;
  /* ---- Cho phép lưu nhật ký (Thầy Nhơn giao 02/01/2027): không cho phép thì nhật ký chỉ ở máy này, máy chủ cũng không nhận. Người đăng ký cũ đã đồng ý bằng ô dy ---- */
  const choLuu = () => { const h = kho.hs; return !!h && (h.nk === undefined ? !!h.dy : h.nk === 1); };
  const danhDauLai = () => { for (const k of Object.keys(kho.ngay)) if (coGi(kho.ngay[k])) { kho.ngay[k].s ||= 1; kho.ban[k] = 1; } };
  const henDB = () => { if (!kho.tk) return; clearTimeout(hen); hen = setTimeout(dongBo, 1500); };
  async function dongBo() {
    if (!kho.tk || kho.tk.het || dangDB) return !dangDB && false; dangDB = true; let xong = false;
    try {
      const ks = Object.keys(choLuu() ? kho.ban : {}).filter((k) => kho.ngay[k]).slice(0, 300), gui = Object.fromEntries(ks.map((k) => [k, kho.ngay[k]])), ds = Object.fromEntries(ks.map((k) => [k, kho.ngay[k].s])), hsS = kho.hsBan && kho.hs ? kho.hs.s : 0, xv = kho.xinVai;
      const r = await goi('app/dong-bo', { moc: kho.moc || 0, ngay: gui, ...(hsS && { ho_so: choLuu() ? kho.hs : { ...kho.hs, gm: undefined } }), ...(xv && { vai_tro: xv }) });
      if (r.nguoi.id !== kho.tk.id) { kho.tk.het = 1; luu(); return false; }
      const cu = JSON.stringify([kho.ngay, kho.hs, kho.vai]); if (JSON.stringify(r.vai) !== JSON.stringify(kho.vai)) hocDL = hocB = null; nhanNhom(r.nhom); kho.vai = r.vai || []; if (xv && kho.xinVai === xv) delete kho.xinVai;
      for (const [k, n] of Object.entries(r.ngay)) kho.ngay[k] = kho.ngay[k] ? gop(n, kho.ngay[k]) : n;
      for (const k of ks) if (kho.ngay[k].s === ds[k]) delete kho.ban[k];
      if (r.ho_so && (!kho.hs || r.ho_so.s >= (kho.hs.s || 0))) { const gmMay = gm(); kho.hs = r.ho_so; if (!choLuu() && gmMay.length) kho.hs.gm = gmMay; } if (hsS && kho.hs.s === hsS) delete kho.hsBan;
      kho.moc = r.moc; luu(); xong = true;
      if (cu !== JSON.stringify([kho.ngay, kho.hs, kho.vai]) && lop.hidden && !/^(INPUT|TEXTAREA|SELECT)$/.test(document.activeElement.tagName)) giuCho(() => {});
      else if (['#ca-nhan', '#cua-toi', '#ho-so', '#cai-dat', '#du-lieu', '#cho-phep'].includes(location.hash) && lop.hidden) giuCho(() => {});
    } catch (e) { if (e.ma === 401) { kho.tk.het = 1; luu(); if (/^#ca-nhan/.test(location.hash)) ve(); } } finally { dangDB = false; }
    if (xong && choLuu() && Object.keys(kho.ban).length) henDB(); return xong;
  }
  let maKP = '', nhapTK = {}, xinMoi = null;
  const vaoTK = async (r, hs) => {
    if (kho.tk && kho.tk.id !== r.nguoi.id) { kho.ngay = {}; kho.ban = {}; delete kho.hs; delete kho.anh; }
    delete kho.vai; delete kho.xinVai; if (xinMoi) kho.xinVai = xinMoi; xinMoi = null; hocDL = hocB = null;
    kho.tk = { id: r.nguoi.id, ten: r.nguoi.ten_hien_thi, dn: r.nguoi.ten_dang_nhap }; kho.moc = 0; danhDauLai();
    const cu = kho.hs; if (hs) { kho.hs = { ...hs, s: Date.now() }; kho.hsBan = 1; } else delete kho.hs; kho.xem = 1; luu(); nhapTK = {}; await dongBo();
    if (!hs && !kho.hs && cu) { kho.hs = { ...cu, s: Date.now() }; kho.hsBan = 1; luu(); henDB(); }
  };
  const O = (n, t, x = '', phu = '') => `<label><span>${t}${phu ? ` <small>${phu}</small>` : ''}</span><input name="${n}" value="${esc(nhapTK[n] || '')}" ${x}></label>`;
  const OMK = (n, t, x) => `<label>${t}<span class="omk"><input name="${n}" type="password" maxlength="100" ${x}><button type="button" data-xemmk>Xem</button></span></label>`;
  const ngaySinh = (v, ten = 'Ngày tháng năm sinh') => { const [y, m, d] = (v || '--').split('-'); return `<fieldset><legend>${ten}</legend><div class="ba-o"><input name="d" inputmode="numeric" maxlength="2" placeholder="Ngày" aria-label="Ngày" value="${+d || ''}"><input name="m" inputmode="numeric" maxlength="2" placeholder="Tháng" aria-label="Tháng" value="${+m || ''}"><input name="y" inputmode="numeric" maxlength="4" placeholder="Năm" aria-label="Năm" value="${y || ''}"></div></fieldset>`; };
  const laSDT = (x) => /^(0\d{9}|\+\d{9,15})$/.test(x || ''), chuanSDT = (x) => x.replace(/[\s.\-()]/g, '').replace(/^\+?84(?=\d{9}$)/, '0');
  const sdtCua = () => (kho.hs && kho.hs.sdt) || (kho.tk && laSDT(kho.tk.dn) ? kho.tk.dn : '');
  const duHS = () => { const h = kho.hs || {}; return !!(h.ten && sdtCua() && h.diaChi && h.tinh && h.sinh && h.dy); };
  const DIACHI = () => O('diaChi', 'Địa chỉ', 'maxlength="160" autocomplete="street-address" placeholder="Số nhà, đường, phường xã"') + `<label><span>Tỉnh, thành phố</span><select name="tinh" autocomplete="address-level1"><option value="">Chọn tỉnh, thành</option>${[...new Set([...D.tinh, 'Ngoài Việt Nam', ...(nhapTK.tinh ? [nhapTK.tinh] : [])])].map((t) => `<option${nhapTK.tinh === t ? ' selected' : ''}>${esc(t)}</option>`).join('')}</select></label>`;
  const TICH = (n, t, co) => `<label class="tich"><input type="checkbox" name="${n}"${co ? ' checked' : ''}><span>${t}</span></label>`;
  const DONGY = () => `<p class="camket"><b>Chúng tôi giữ kín thông tin của bạn.</b> Không bán, không chia sẻ cho bên thứ ba, chỉ dùng để hướng dẫn và tư vấn sức khỏe. <a href="${D.link.rieng}" target="_blank" rel="noopener">Quyền riêng tư</a></p>` + TICH('dongy', 'Tôi đồng ý để web nguyenquynhon.com của Thầy Nhơn lưu thông tin đăng ký ở trên để lập tài khoản và liên hệ khi tôi hỏi. Dưới 16 tuổi thì cha mẹ hoặc người giám hộ đồng ý giúp.') + CHONNK(),
    // Hai việc riêng, không bắt buộc, không đánh dấu sẵn: lưu vào tài khoản, và cho Thầy Nhơn xem
    CHONNK = () => `<fieldset class="chonnk"><legend>Nhật ký sức khỏe: bạn tự chọn</legend><p class="nho">Gồm tự đánh giá mỗi ngày, lần tập, dòng bạn viết và kết quả giải mã. Đây là dữ liệu sức khỏe, thuộc loại nhạy cảm. Không chọn thì nhật ký chỉ nằm trên máy này, app vẫn dùng bình thường.</p>${TICH('nk', 'Cho phép lưu nhật ký vào tài khoản của tôi')}${TICH('dh', 'Cho phép Thầy Nhơn xem kết quả giải mã và tự đánh giá, để hỗ trợ tôi chăm sóc sức khỏe')}</fieldset>`,
    LIENHE = (co) => TICH('lh', 'Báo cho tôi khi Thầy Nhơn có buổi chia sẻ sức khỏe <small>(không bắt buộc)</small>', co);
  /* ---- Vai trò và tài liệu chuyên sâu (Thầy Nhơn giao 02/01/2027): máy chủ giữ quyền, worker/chuyen-sau.js ---- */
  // Tên nhóm lấy từ máy chủ vì Thầy Nhơn còn thêm nhóm; bốn dòng dưới chỉ dùng khi máy chưa lấy được
  const VAI = {}, VTEN = {};
  const datNhom = (ds) => {
    for (const o of [VAI, VTEN]) for (const k of Object.keys(o)) delete o[k];
    VAI['cong-dong'] = ['Thành viên cộng đồng', 'Chăm sức khỏe của mình, vào dùng ngay']; VTEN['cong-dong'] = VAI['cong-dong'][0]; VTEN.gv = 'Giảng viên';
    for (const n of ds) { VTEN[n.ma] = esc(n.ten); if (n.nhan) VAI[n.ma] = [esc(n.ten), esc(n.mo_ta)]; }
  };
  datNhom(kho.nhom || [{ ma: 'chung', ten: 'Nền chung' }, { ma: 'ytl', ten: 'Huấn luyện viên Yoga trị liệu', mo_ta: 'Bài học và trắc nghiệm Yoga trị liệu', nhan: 1 }, { ma: 'tn', ten: 'Kỹ thuật viên chăm sóc sức khỏe tự nhiên', mo_ta: 'Ăn uống, vận động, lối sống', nhan: 1 }, { ma: 'yhct', ten: 'Kỹ thuật viên chăm sóc sức khỏe theo y học cổ truyền', mo_ta: 'Xoa bóp, ấn huyệt, dưỡng sinh', nhan: 1 }]);
  const nhanNhom = (ds) => { if (!Array.isArray(ds) || !ds.length || JSON.stringify(ds) === JSON.stringify(kho.nhom)) return false; kho.nhom = ds; datNhom(ds); luu(); return true; };
  const conHan = (x) => !x.han || x.han > Date.now(), ngayHan = (t) => new Date(t).toLocaleDateString('vi-VN', { timeZone: 'Asia/Ho_Chi_Minh', day: '2-digit', month: '2-digit', year: 'numeric' });
  const sapHet = (t) => t && t - Date.now() < 30 * 864e5, conNgay = (t) => { const n = Math.floor((t - Date.now()) / 864e5); return n > 0 ? `còn ${n} ngày` : 'hôm nay là ngày cuối'; };
  const vaiCo = (tt) => (kho.vai || []).filter((x) => x.tt === tt && x.v !== 'cong-dong' && conHan(x)).map((x) => x.v);
  const vaiHet = () => (kho.vai || []).filter((x) => x.tt === 'duyet' && !conHan(x)), hanCua = (v) => ((kho.vai || []).find((x) => x.v === v) || {}).han;
  const GIAHAN = (chinh) => `<a class="nut${chinh ? '' : ' vien'}" href="${D.link.zalo}" target="_blank" rel="noopener">Nhắn Thầy Nhơn gia hạn</a>`;
  const choDuyet = () => (kho.xinVai && kho.xinVai.vai !== 'cong-dong' ? [kho.xinVai.vai] : []).concat(vaiCo('cho'));
  const OVAI = (ds, ten = 'Bạn vào app với vai trò nào?') => { const o = (v) => `<label class="ovai"><input type="radio" name="vai" value="${v}"${nhapTK.vai === v ? ' checked' : ''}><span><b>${VAI[v][0]}</b><small>${VAI[v][1]}</small></span></label>`, cm = ds.filter((v) => v !== 'cong-dong'); return `<fieldset class="chonvai"><legend>${ten}</legend>${ds.includes('cong-dong') ? o('cong-dong') + '<p class="nho">Vai trò chuyên môn có thêm tài liệu riêng, mở sau khi Thầy Nhơn duyệt:</p>' : ''}${cm.map(o).join('')}</fieldset><div data-hoc${nhapTK.vai && nhapTK.vai !== 'cong-dong' ? '' : ' hidden'}>${O('hoc', 'Bạn đã học khóa nào, ở đâu?', 'maxlength="160" autocomplete="off" placeholder="Ví dụ: Yoga trị liệu K01, Đà Nẵng"')}</div>`; };
  const vaiTro = () => {
    const d = vaiCo('duyet'), c = choDuyet(), gv = d.includes('gv'), het = vaiHet().map((x) => x.v), con = Object.keys(VAI).filter((v) => v !== 'cong-dong' && !d.includes(v) && !het.includes(v) && !c.includes(v)), dong = (v, t, l) => `<li><b>${VTEN[v]}</b><small class="${l}">${t}</small></li>`;
    return dau('Vai trò của tôi', 'cua-toi') + `<div class="ruot"><section class="the"><ul class="dsvai">${dong('cong-dong', 'Đang dùng', 'ok')}${d.map((v) => dong(v, hanCua(v) ? `Xem đến ${ngayHan(hanCua(v))}` : v === 'gv' ? 'Xem mọi nhóm' : 'Xem mãi mãi', sapHet(hanCua(v)) ? 'cho' : 'ok')).join('')}${vaiHet().map((x) => dong(x.v, `Đã hết hạn ngày ${ngayHan(x.han)}`, 'cho')).join('')}${c.map((v) => dong(v, 'Chờ Thầy Nhơn duyệt', 'cho')).join('')}${vaiCo('tu-choi').filter((v) => !c.includes(v)).map((v) => dong(v, 'Chưa được duyệt', 'cho')).join('')}</ul>${d.length ? '<a class="nut" href="#hoc">Mở tài liệu chuyên sâu</a>' : ''}${het.length || d.some((v) => sapHet(hanCua(v))) ? GIAHAN(!d.length) : ''}</section>
      ${con.length && !gv ? `<form class="the" data-tk="xin-vai" novalidate>${OVAI(con, 'Xin thêm vai trò chuyên môn')}<p class="loi" role="alert"></p><button class="nut vien">Gửi Thầy Nhơn duyệt</button></form>` : ''}<p class="an">Cần duyệt sớm, bạn nhắn Thầy Nhơn qua Zalo <a href="${D.link.zalo}" target="_blank" rel="noopener">0915.472.315</a>.</p></div>`;
  };
  let hocDL = null, hocB = null, hocTL = [], hocKQ = null;
  const hocXong = (b) => { const x = hocDL.xong[b.id]; return !x ? '' : x === 1 ? 'Đã học' : `${x[2] ? 'Đã đạt' : 'Chưa đạt'}, đúng ${x[0]}/${x[1]}`; };
  const taiHoc = async (viec, than, f) => { const o = location.hash; try { f(await goi(viec, than)); } catch (e) { if (e.ma === 401) { kho.tk.het = 1; luu(); } if (e.ma === 403) { dongBo(); } f({ loi: e instanceof TypeError ? 'Phần này cần có mạng. Xin thử lại khi máy có mạng.' : e.message }); } if (location.hash === o) ve(); };
  const CHO_TAI = TT('cho', 'Đang mở…'), hocLoi = (t) => `<section class="the giua">${TT('loi', esc(t))}<button class="nut vien" data-hoclai>Thử lại</button><a class="nut vien" href="#vai-tro">Vai trò của tôi</a></section>`;
  const hoc = (b) => {
    if (!vaiCo('duyet').length && vaiHet().length) return dau('Tài liệu chuyên sâu', 'ho-so') + `<div class="ruot"><section class="the giua">${im(HINH.sach, 80)}<h2>Quyền xem đã hết hạn</h2><p>${vaiHet().map((x) => `${VTEN[x.v] || ''}: hết hạn ngày ${ngayHan(x.han)}`).join('<br>')}</p><p>Bài đã học và điểm trắc nghiệm của bạn vẫn được giữ. Để xem tiếp, bạn nhắn Thầy Nhơn gia hạn và gửi phí duy trì.</p>${GIAHAN(1)}</section></div>`;
    if (!vaiCo('duyet').length) return dau('Tài liệu chuyên sâu', 'ho-so') + `<div class="ruot"><section class="the giua">${im(HINH.sach, 80)}<h2>${choDuyet().length ? 'Đang chờ Thầy Nhơn duyệt' : 'Dành cho vai trò chuyên môn'}</h2><p>${choDuyet().length ? 'Duyệt xong, tài liệu của bạn mở ngay tại đây. Trong lúc chờ, bạn vẫn dùng đủ các phần chăm sức khỏe.' : 'Huấn luyện viên Yoga trị liệu và kỹ thuật viên có bài học, trắc nghiệm riêng cho nhóm mình.'}</p><a class="nut" href="#vai-tro">Vai trò của tôi</a></section></div>`;
    if (!b) {
      if (!hocDL) { taiHoc('app/hoc', {}, (x) => { hocDL = x; }); return dau('Tài liệu chuyên sâu', 'ho-so') + CHO_TAI; }
      if (hocDL.loi) return dau('Tài liệu chuyên sâu', 'ho-so') + `<div class="ruot">${hocLoi(hocDL.loi)}</div>`;
      const co = hocDL.nhom.filter((n) => n.phan.length), xg = (y) => { const x = hocDL.xong[y.id]; return x === 1 || !!(x && x[2]); };
      const the = (n) => {
        const ds = n.phan.flatMap((p) => p.bai), x = ds.filter(xg).length, tiep = ds.find((y) => !y.khoa && !xg(y)), cho = ds.find((y) => y.khoa);
        const bai = (y) => { const r = `${im(y.khoa ? '/assets/img/hinh/khoa.svg' : y.loai === 'tn' ? HINH.but : HINH.sach, 36)}<span><b>${esc(y.ten)}</b><small>${[y.loai === 'tn' ? 'Trắc nghiệm' : 'Bài học', y.khoa ? 'Chưa mở khóa' : hocXong(y), y.mo ? '' : 'bản nháp'].filter(Boolean).join(' · ')}</small></span>`; return y.khoa ? `<li><div class="hoc__khoa">${r}</div></li>` : `<li><a href="#hoc/${y.id}">${r}<i>›</i></a></li>`; };
        return `<section class="the hoc"><h2>${esc(n.ten)}</h2>${n.han ? `<p class="${sapHet(n.han) ? 'luuy' : 'nho'}">Xem đến hết ngày ${ngayHan(n.han)}${sapHet(n.han) ? `, ${conNgay(n.han)}. <a href="${D.link.zalo}" target="_blank" rel="noopener">Nhắn Thầy Nhơn gia hạn</a>` : ''}</p>` : ''}${ds.length ? `<p class="hoc__td"><u style="width:${Math.round(100 * x / ds.length)}%"></u></p><small>Đã xong ${x}/${ds.length} bài</small>` : ''}${tiep && !hocDL.gv ? `<a class="nut nut--nho" href="#hoc/${tiep.id}">${x ? 'Học tiếp' : 'Bắt đầu học'}</a>` : ''}${cho ? `<p class="nho">Đạt trắc nghiệm “${esc(cho.khoa)}” để mở các bài tiếp theo.</p>` : ''}${n.phan.map((p) => { const xp = p.bai.filter(xg).length, kh = p.bai.length && p.bai.every((y) => y.khoa); return `<details${tiep && p.bai.includes(tiep) ? ' open' : ''}><summary>${esc(p.ten)}<small>${!p.bai.length ? 'chưa có bài' : kh ? 'Chưa mở' : xp === p.bai.length ? 'Đã xong' : `${xp}/${p.bai.length} bài`}</small></summary>${p.bai.length ? `<ul>${p.bai.map(bai).join('')}</ul>` : ''}</details>`; }).join('')}</section>`;
      };
      return dau('Tài liệu chuyên sâu', 'ho-so') + `<div class="ruot">${hocDL.gv ? '<p class="nhan">Quyền giảng viên: xem mọi bài, cả bản nháp, không bị khóa</p>' : ''}${co.length ? co.map(the).join('') : `<section class="the giua">${im(HINH.sach, 80)}<h2>Bạn đã được duyệt</h2><p>Thầy Nhơn mở bài nào, bài ấy sẽ hiện ở đây.</p></section>`}<p class="an">Tài liệu dành riêng cho học viên. Xin đừng chuyển ra ngoài.</p></div>`;
    }
    if (!hocB || hocB.id !== b) { hocB = { id: b, cho: 1 }; hocTL = []; hocKQ = null; taiHoc('app/hoc-bai', { id: b }, (x) => { hocB = { ...x, id: b }; }); }
    if (hocB.cho) return dau('Tài liệu chuyên sâu', 'hoc') + CHO_TAI;
    if (hocB.loi) return dau('Tài liệu chuyên sâu', 'hoc') + `<div class="ruot">${hocLoi(hocB.loi)}</div>`;
    const t = dau(esc(hocB.ten), 'hoc') + `<div class="ruot"><p class="nhan">${esc(hocB.ten_nhom)} · ${esc(hocB.phan)}</p>`;
    if (!hocB.cau) return t + `<article class="the baihoc"><div class="baihoc__dau"><img src="/assets/img/app/logo-sktt-hinh.webp" alt="" width="360" height="347"><b>Sức khỏe Tỉnh thức Việt</b></div>${vietBai(hocB.noi_dung)}</article><button class="nut" data-hocxong>Tôi đã học xong bài này</button></div>`;
    return t + (hocKQ ? `<section class="the giua"><h2>Đúng ${hocKQ.dung}/${hocKQ.tong} câu</h2><p>${hocKQ.dat ? 'Bạn đã đạt. Bài tiếp theo đã mở.' : `Cần đúng từ ${hocKQ.can}% số câu để mở bài tiếp theo. Bạn xem lại bài học rồi làm lại nhé.`}</p><a class="nut${hocKQ.dat ? '' : ' vien'}" href="#hoc">${hocKQ.dat ? 'Học tiếp' : 'Xem lại bài học'}</a></section>` : `<p class="nho">Cần đúng từ ${hocB.can}% số câu để mở bài tiếp theo.</p>`) + hocB.cau.map((c, i) => { const k = hocKQ && hocKQ.cau[i]; return `<fieldset class="the tn"><legend>Câu ${i + 1}. ${esc(c.h)}</legend>${c.ds.map((x, j) => `<button data-tn="${i}|${j}" aria-pressed="${hocTL[i] === j}"${k ? ` disabled class="${hocKQ.dat ? (j === k.d ? 'dung' : hocTL[i] === j ? 'sai' : '') : hocTL[i] === j ? (k.sai ? 'sai' : 'dung') : ''}"` : ''}>${esc(x)}${!k ? '' : hocKQ.dat ? (j === k.d ? ' <small>Đáp án đúng</small>' : '') : hocTL[i] === j ? ` <small>${k.sai ? 'Chưa đúng' : 'Đúng'}</small>` : ''}</button>`).join('')}${k && k.vi ? `<p class="nho">${esc(k.vi)}</p>` : ''}</fieldset>`; }).join('') + `<button class="nut" ${hocKQ ? 'data-tnlai>Làm lại' : `data-tnxong${hocB.cau.some((_, i) => hocTL[i] == null) ? ' disabled' : ''}>Xem kết quả`}</button></div>`;
  };
  // Bài viết bằng chữ thường: "# " tiêu đề, "- " gạch đầu dòng, "! " lời dặn an toàn, dòng là địa chỉ web thì thành nút mở
  const vietBai = (s) => { let o = '', ul = 0; for (const x of s.split('\n').map((z) => z.trim())) { const li = /^-\s/.test(x); if (ul && !li) { o += '</ul>'; ul = 0; } if (!x) continue; if (li) { if (!ul) { o += '<ul class="cham">'; ul = 1; } o += `<li>${esc(x.slice(2))}</li>`; } else if (/^#\s/.test(x)) o += `<h2>${esc(x.slice(2))}</h2>`; else if (/^!\s/.test(x)) o += `<p class="luuy">${esc(x.slice(2))}</p>`; else if (/^https:\/\/\S+$/.test(x)) o += `<a class="nut vien nut--nho" href="${esc(x)}" target="_blank" rel="noopener">${/youtu|vimeo/.test(x) ? 'Xem video' : 'Mở tài liệu'}</a>`; else o += `<p>${esc(x)}</p>`; } return o + (ul ? '</ul>' : ''); };
  const bamHoc = async (d, o) => {
    if ('hoclai' in d) { hocDL = null; hocB = null; ve(); }
    else if (d.tn) giuCho(() => { const [i, j] = d.tn.split('|'); hocTL[+i] = +j; });
    else if ('tnlai' in d) { hocTL = []; hocKQ = null; ve(); man.scrollTop = 0; }
    else if ('tnxong' in d) { o.disabled = true; try { hocKQ = await goi('app/hoc-cham', { id: hocB.id, tl: hocTL }); hocDL = null; ve(); man.scrollTop = 0; } catch (e) { o.disabled = false; thongBao(e instanceof TypeError ? 'Cần có mạng để chấm bài.' : e.message); } }
    else if ('hocxong' in d) { o.disabled = true; try { await goi('app/hoc-xong', { id: hocB.id }); hocDL = null; thongBao('Đã ghi: học xong bài này.'); location.hash = '#hoc'; } catch (e) { o.disabled = false; thongBao(e instanceof TypeError ? 'Cần có mạng để ghi lại.' : e.message); } }
    else return false; return true;
  };
  const taiKhoan = (b) => {
    const veTK = kho.tk ? 'cua-toi' : 'ket-noi';
    const F = (id, ruot, nut) => `<form class="the" data-tk="${id}" novalidate>${ruot}<p class="loi" role="alert"></p><button class="nut">${nut}</button></form>`, DN = O('dn', 'Số điện thoại', 'type="tel" inputmode="tel" maxlength="60" autocomplete="username"');
    if (b === 'ma') return maKP ? dau('Giữ mã khôi phục') + `<div class="ruot"><section class="the giua">${im(HINH.khien, 72)}<h2>Tài khoản đã sẵn sàng</h2><p>Hãy chụp màn hình hoặc ghi mã này ra giấy. Quên mật khẩu, bạn dùng mã để vào lại.</p><p class="makp">${maKP}</p><button class="nut vien" data-chepma>Chép mã</button><button class="nut" data-catma>Tôi đã giữ mã</button></section>${choDuyet().length ? `<section class="the giua"><h2>Vai trò đang chờ duyệt</h2><p><b>${VTEN[choDuyet()[0]]}</b></p><p>Thầy Nhơn duyệt xong, tài liệu chuyên sâu sẽ mở trong mục Cá nhân. Các phần chăm sức khỏe thì bạn dùng được ngay.</p></section>` : ''}</div>` : caNhan();
    if (b === 'ho-so') { const h = kho.hs || {}; nhapTK = { ten: h.ten || (kho.tk && kho.tk.ten) || '', phapDanh: h.phapDanh, tinh: h.tinh, diaChi: h.diaChi, sdt: sdtCua(), loi: h.loi }; return dau('Hồ sơ tài khoản', 'du-lieu') + `<div class="ruot"><section class="the giua">${daiDien(104)}<label class="nut vien nut--nho chonanh">Chọn ảnh đại diện<input type="file" accept="image/*" data-anh></label><p class="nho">Ảnh chỉ nằm trên máy này, không gửi đi.</p></section>${F('ho-so', O('ten', 'Họ và tên', 'maxlength="60" autocomplete="name"') + O('phapDanh', 'Pháp danh', 'maxlength="60" autocomplete="off"', '(nếu có)') + O('sdt', 'Số điện thoại', 'type="tel" inputmode="tel" maxlength="16" autocomplete="tel"') + DIACHI() + ngaySinh(h.sinh) + O('loi', 'Lời tôi tự nhắc mình', 'maxlength="120" autocomplete="off" placeholder="Ví dụ: Mỗi ngày một chút"') + LIENHE(h.lh), 'Lưu hồ sơ')}<p class="doi"><button data-xuat>Gửi cho mình một bản nhật ký</button><button data-xoa>Xóa hết nhật ký</button>${kho.tk ? '<button data-xoatk>Xóa tài khoản</button>' : ''}</p></div>`; }
    if (b === 'bo-sung') { const h = kho.hs || {}; nhapTK = { ten: h.ten || kho.tk.ten || '', tinh: h.tinh, diaChi: h.diaChi, sdt: sdtCua(), ...nhapTK }; return dau('Thêm vài thông tin', '') + `<div class="ruot"><p class="dan">Chỉ cần điền một lần. Nhật ký cũ của bạn vẫn còn nguyên.</p>${F('bo-sung', ((kho.vai || []).length || kho.xinVai ? '' : OVAI(Object.keys(VAI))) + O('ten', 'Họ và tên', 'maxlength="60" autocomplete="name"') + O('sdt', 'Số điện thoại', 'type="tel" inputmode="tel" maxlength="16" autocomplete="tel"') + DIACHI() + ngaySinh(h.sinh) + DONGY() + LIENHE(h.lh), 'Vào app')}<p class="doi"><button data-thoat>Đăng xuất</button></p></div>`; }
    if (b === 'dang-nhap') return dau('Đăng nhập', veTK) + `<div class="ruot">${F('dang-nhap', DN + OMK('mk', 'Mật khẩu', 'autocomplete="current-password"'), 'Đăng nhập')}<p class="doi"><a href="#tai-khoan/quen">Quên mật khẩu</a><a href="#tai-khoan/dang-ky">Chưa có tài khoản</a></p><p class="nho giua">Đã có tài khoản khi đặt lịch trên web thì dùng lại tài khoản ấy.</p></div>`;
    if (b === 'quen') return dau('Đặt lại mật khẩu', 'tai-khoan/dang-nhap') + `<div class="ruot">${F('quen', DN + O('ma', 'Mã khôi phục', 'maxlength="24" autocomplete="off" autocapitalize="characters" placeholder="XXXX-XXXX-XXXX-XXXX"') + OMK('mk', 'Mật khẩu mới, từ 8 ký tự', 'autocomplete="new-password"'), 'Đặt mật khẩu mới')}<p class="nho giua">Mã khôi phục được cấp lúc tạo tài khoản. Mất mã thì nhắn Thầy Nhơn: 0915.472.315.</p></div>`;
    return dau('Đăng ký', veTK) + `<div class="ruot">${F('dang-ky', OVAI(Object.keys(VAI)) + O('ten', 'Họ và tên', 'maxlength="60" autocomplete="name"') + O('dn', 'Số điện thoại', 'type="tel" inputmode="tel" maxlength="16" autocomplete="username"', '(dùng để đăng nhập)') + DIACHI() + ngaySinh(nhapTK.sinh) + OMK('mk', 'Đặt mật khẩu, từ 8 ký tự', 'autocomplete="new-password"') + DONGY() + LIENHE(0), 'Đăng ký và vào app')}<p class="doi"><a href="#tai-khoan/dang-nhap">Đã có tài khoản, đăng nhập</a></p></div>`;
  };
  const guiTK = async (f) => {
    const loi = $('.loi', f), nut = $('button.nut', f), chu = nut.textContent, L = f.dataset.tk, v = (n) => (f[n] ? f[n].value.trim() : ''), bao = (t) => { loi.textContent = t; loi.scrollIntoView({ block: 'center' }); };
    if (f.vai) { if (!v('vai')) return bao('Xin chọn vai trò của bạn.'); if (v('vai') !== 'cong-dong' && v('hoc').length < 3) return bao('Xin ghi khóa bạn đã học, để Thầy Nhơn duyệt.'); }
    const xin = f.vai ? { vai: v('vai'), hoc: v('vai') === 'cong-dong' ? '' : v('hoc') } : null;
    if (L === 'xin-vai') { kho.xinVai = xin; nhapTK = {}; luu(); const ok = await dongBo(); ve(); man.scrollTop = 0; thongBao(ok ? 'Đã gửi. Xin chờ Thầy Nhơn duyệt.' : 'Sẽ gửi ngay khi máy có mạng.'); return; }
    let sinh = ''; if (f.y && (v('d') || v('m') || v('y'))) { const t = new Date(+v('y'), +v('m') - 1, +v('d')); if (!(+v('y') > 1900 && t.getDate() === +v('d') && t.getMonth() === +v('m') - 1 && t < new Date())) return bao('Ngày sinh chưa đúng, xin xem lại.'); sinh = ma(t); }
    if (f.ten && !v('ten')) return bao('Xin ghi họ và tên.');
    const sdt = f.sdt ? chuanSDT(v('sdt')) : '';
    if (f.sdt && !laSDT(sdt)) return bao('Số điện thoại chưa đúng. Ví dụ: 0912345678.');
    if (L === 'dang-ky' && !laSDT(chuanSDT(v('dn')))) return bao('Số điện thoại chưa đúng. Ví dụ: 0912345678.');
    if (f.diaChi && v('diaChi').length < 5) return bao('Xin ghi địa chỉ: số nhà, đường, phường xã.');
    if (f.tinh && !v('tinh')) return bao('Xin chọn tỉnh, thành phố.');
    if (f.y && !sinh) return bao('Xin ghi ngày tháng năm sinh.');
    if (f.dongy && !f.dongy.checked) return bao('Xin đánh dấu đồng ý lưu thông tin đăng ký, để lập tài khoản.');
    const chonNK = f.nk ? { nk: f.nk.checked ? 1 : 0, nkT: Date.now(), dh: f.nk.checked && f.dh.checked ? 1 : 0 } : {};
    const them = { ten: v('ten'), diaChi: v('diaChi'), tinh: v('tinh'), sinh, lh: f.lh && f.lh.checked ? 1 : 0 };
    if (L === 'ho-so' || L === 'bo-sung') { kho.hs = { ...kho.hs, ...them, sdt, ...(L === 'ho-so' ? { phapDanh: v('phapDanh'), loi: v('loi') } : { dy: 1, ...chonNK }), s: Date.now() }; if (chonNK.nk) danhDauLai(); kho.hsBan = 1; if (xin) kho.xinVai = xin; nhapTK = {}; luu(); henDB(); thongBao('Đã lưu.'); location.hash = L === 'ho-so' ? '#ca-nhan' : dich(); return; }
    const dn = v('dn').replace(/[\s.\-()]/g, (c) => (/@/.test(v('dn')) ? c : '')).replace(/^\+?84(?=\d{9}$)/, '0'), mk = f.mk.value;
    if (!/^0\d{9}$/.test(dn) && !/^\S+@\S+\.\S+$/.test(dn) && !/^\+\d{9,15}$/.test(dn)) return bao('Số điện thoại chưa đúng. Ví dụ: 0912345678.');
    if (L !== 'dang-nhap' && mk.length < 8) return bao('Mật khẩu cần từ 8 ký tự.'); if (!mk) return bao('Xin ghi mật khẩu.');
    loi.textContent = ''; nut.disabled = true; nut.textContent = 'Xin chờ…';
    try {
      const r = L === 'dang-ky' ? await goi('dang-ky', { ten_dang_nhap: dn, ten_hien_thi: v('ten'), mat_khau: mk, dong_y: true }) : L === 'quen' ? await goi('khoi-phuc', { ten_dang_nhap: dn, ma_khoi_phuc: v('ma'), mat_khau_moi: mk }) : await goi('dang-nhap', { ten_dang_nhap: dn, mat_khau: mk });
      if (xin) xinMoi = xin; await vaoTK(r, L === 'dang-ky' ? { ...(kho.hs || {}), ...them, sdt: dn, dy: 1, ...chonNK } : null); maKP = r.ma_khoi_phuc || '';
      if (maKP) { history.replaceState(null, '', '#tai-khoan/ma'); ve(); } else { thongBao('Đã đăng nhập.'); history.replaceState(null, '', dich()); ve(); }
    } catch (x) { nut.disabled = false; nut.textContent = chu; bao(x instanceof TypeError ? 'Cần có mạng. Xin thử lại khi máy có mạng.' : x.message); }
  };

  /* ---- Cá nhân ---- */
  /* Một nguồn thống kê cho mọi nơi trong khu Của tôi. Ngày chăm sóc = ngày có tập hoặc có ghi nhật ký; việc tích tay không có phút nên chỉ tính lần */
  let ky = 'thang', thangHT = 0;
  const KY = [['tuan', 'Tuần này'], ['thang', 'Tháng này'], ['tat', 'Tất cả']];
  const PHAN6 = [['hoi-tho', 'Hơi thở', 'tho', 1], ['van-dong', 'Vận động', 'vd', 1], ['an-uong', 'Ăn uống', 'an', 0], ['duong-sinh', 'Tự dưỡng sinh', 'ds', 0], ['tam-hon', 'Hàm dưỡng tâm hồn', 'th', 1], ['nhat-ky', 'Nhật ký', 'nk', 0]];
  const coNK = (n) => !!n && coGi({ ...n, lam: [] }), coNgay = () => Object.keys(kho.ngay).filter((k) => k <= ma() && coGi(kho.ngay[k])).sort();
  const tong = (k0) => { const tu = k0 === 'tuan' ? ma(lui((new Date().getDay() + 6) % 7)) : k0 === 'thang' ? `${ma().slice(0, 8)}01` : '', ks = coNgay().filter((k) => k >= tu), lam = ks.flatMap((k) => kho.ngay[k].lam), cua = (ds) => ({ lan: ds.length, phut: ds.reduce((t, x) => t + phutCua(x), 0) }); return { ngay: ks.length, ...cua(lam), nk: ks.filter((k) => coNK(kho.ngay[k])).length, tru: (id) => cua(lam.filter((x) => truCua(x) === id)) }; };
  const so3 = (x) => `<ul class="so3">${[[x.ngay, 'ngày chăm sóc'], [x.lan, 'lần thực hành'], [x.phut, 'phút cho mình']].map(([n, t]) => `<li><b>${n}</b><small>${t}</small></li>`).join('')}</ul>`;
  const nhomN = (t, ds) => `<section class="khoi"><h2>${t}</h2>${hangN(ds)}</section>`;
  const tenToi = () => { const g = kho.goi || {}; return [g.x && g.x !== KX && (g.t || g.x !== XH0) ? g.x : '', g.t].filter(Boolean).join(' ') || tenGoi(); };
  const BATDAU = () => hangN([['tho', 'Ngồi yên cùng hơi thở', 'Vài phút là đủ', '#ngoi'], ['nang', bai(SANG_TOI()).ten, bai(SANG_TOI()).phut, `#tap/${SANG_TOI()}`], ['nk', 'Ghi lại hôm nay', 'Thân và Tâm', '#ghi-nhan']]);
  const caNhan = () => {
    const [m, , v] = biaToi(), ten = tenToi(), c = loiToi() ? { loi: loiToi() } : loiNgay(new Date()), t = tong('thang'), cu = coNgay().length;
    return `<header class="ct"><div class="ct__bia"><img src="${G}app/${m}.webp" alt="" style="object-position:${v}"><nav aria-label="Hồ sơ và cài đặt"><a href="#ho-so">${nv('but', 20)}Hồ sơ</a><a href="#cai-dat">${nv('cham', 22)}Cài đặt</a></nav></div>
      <div class="ct__nguoi"><div class="ct__anh">${daiDien(112)}<label aria-label="Đổi ảnh đại diện">${nv('anh', 22)}<input type="file" accept="image/*" data-anh></label></div><h1${ten ? ' data-rieng' : ''}>${ten ? esc(ten) : 'Không gian của bạn'}</h1>${ten ? '' : '<a class="chu" href="#ten-goi">Thêm tên gọi</a>'}<p class="ct__loi">${esc(c.loi)}${c.nguon ? `<small>${esc(c.nguon)}</small>` : ''}</p></div></header>
      <div class="ruot"><section class="the ht"><h2>Hành trình tỉnh thức</h2>${cu ? `<p class="nho">Tháng này</p>${so3(t)}<a class="nut" href="#ho-so">Xem hành trình của tôi</a>` : `<p>Mỗi lần quay về chăm sóc mình đều đáng trân trọng. Bạn có thể bắt đầu từ một điều nhỏ.</p>${BATDAU()}`}</section>
      ${nhomN('Hồ sơ sức khỏe của tôi', [['nguoi', 'Hiểu thể trạng của mình', 'Theo y học cổ truyền, tham khảo', '#ban-do/am-duong'], ['bando', 'Bản đồ sức khỏe', 'Góc nhìn văn hóa', '#ban-do'], ['tim', 'Ghi nhận Thân và Tâm', '', '#ghi-nhan']])}
      ${nhomN('Kế hoạch chăm sóc', [['lich', 'Lịch chăm sóc và nhật ký', '', '#nhat-ky'], ['chuong', 'Lời nhắc tỉnh thức', '', '#nhac'], ['la', 'Mục tiêu chăm sóc', (mtCua()[1] ? `${mtCua().length} điều muốn giữ` : mtCua()[0] ? (mtCua()[0][0] ? mtCua()[0][1] : `<i data-rieng>${esc(mtCua()[0][1])}</i>`) : 'Chọn một điều muốn giữ'), '#muc-tieu'], ['sao', 'Bài tập yêu thích', dsThich().length ? `${dsThich().length} bài` : '', '#yeu-thich'], ['luu', 'Bài viết đã lưu', '', '/thuc-hanh/so-tay/#bai-da-luu', 1]])}
      ${nhomN('Hành trình học tập', [...(vaiCo('duyet').length ? [['hoc', 'Khóa học của tôi', vaiCo('duyet').map((x) => VTEN[x]).join(', '), '#hoc']] : []), ['hoc', 'Khám phá khóa học', 'Yoga trị liệu, xoa bóp ấn huyệt', '/cong-viec/', 1], ...(vaiCo('duyet').length ? [] : [['khoa', 'Tôi là học viên', 'Mở tài liệu chuyên sâu', kho.tk ? '#vai-tro' : '#ket-noi']])])}
      ${nhomN('Đồng hành cùng Thầy Nhơn', [['dat', 'Đặt lịch chăm sóc', '', D.link.dat_lich, 1], ['hoi', 'Gửi câu hỏi cho Thầy', '', '#hoi-thay'], ['tay', 'Dịch vụ chăm sóc sức khỏe', '', '/cham-soc/', 1], ['la', 'Sản phẩm dưỡng sinh', '', '/san-pham/', 1]])}
      ${nhomN('Cộng đồng Sức khỏe Tỉnh thức Việt', [['sk', 'Sự kiện và bài mới', '', '#tin'], ['nhom', 'Kênh chính thức', '', '#ve-app'], ['gopy', 'Góp ý và đánh giá', '', '#gop-y'], ...(UH ? [['mam', 'Ủng hộ Không gian', 'Gieo một hạt lành', '#ung-ho']] : [])])}${AN}${PHAPLY()}</div>`;
  };
  const hocTap = () => {
    if (!vaiCo('duyet').length) return nhomN('Tiến trình học tập', [['hoc', 'Khám phá khóa học', 'Yoga trị liệu, xoa bóp ấn huyệt', '/cong-viec/', 1], ['khoa', vaiHet().length ? 'Quyền xem đã hết hạn' : choDuyet().length ? 'Đang chờ Thầy Nhơn duyệt' : 'Tôi là học viên', 'Mở tài liệu chuyên sâu', kho.tk ? '#vai-tro' : '#ket-noi']]);
    if (!hocDL) taiHoc('app/hoc', {}, (x) => { hocDL = x; });
    const xg = (y) => { const x = hocDL.xong[y.id]; return x === 1 || !!(x && x[2]); }, ds = hocDL && !hocDL.loi ? hocDL.nhom.filter((n) => n.phan.length) : [];
    return `<section class="the hoc"><h2>Tiến trình học tập</h2>${!hocDL ? TT('cho', 'Đang mở…') : hocDL.loi ? TT('mang', 'Phần này cần có mạng.') : ds.length ? ds.map((n) => { const b = n.phan.flatMap((p) => p.bai), x = b.filter(xg).length; return `<p><b>${esc(n.ten)}</b></p>${b.length ? `<p class="hoc__td"><u style="width:${Math.round(100 * x / b.length)}%"></u></p><small>Đã xong ${x} trong ${b.length} bài</small>` : ''}`; }).join('') : '<p class="nho">Thầy Nhơn mở bài nào, bài ấy sẽ hiện ở đây.</p>'}<a class="nut vien" href="#hoc">Mở khóa học của tôi</a></section>`;
  };
  const hoSo = () => {
    const t = tong(ky), co = coNgay().length;
    return dau('Hồ sơ của tôi', 'cua-toi') + `<div class="ruot"><section class="thehs"><a href="#chia-se/hanh-trinh" class="thetoi thetoi--${theNao()[0]}" aria-label="Mở thẻ của tôi"><canvas width="${theNao()[2]}" height="${theNao()[3]}" role="img" data-thetoi></canvas></a><div class="lienhe"><a class="nut vien" href="#ten-goi">${nv('but', 20)}Chỉnh sửa</a><a class="nut vien" href="#chia-se/hanh-trinh">${nv('chia', 20)}Chia sẻ thẻ</a></div></section>
      <section class="the ht"><h2>Hành trình tỉnh thức</h2>${co ? `<div class="tab tab--3" role="group" aria-label="Chọn khoảng thời gian">${KY.map(([k, n]) => `<button data-ky="${k}" aria-pressed="${k === ky}">${n}</button>`).join('')}</div>${so3(t)}<ul class="ht6">${PHAN6.map(([id, n, h, p]) => { const x = id === 'nhat-ky' ? { lan: t.nk } : t.tru(id), ph = p && (x.phut || !x.lan); return `<li><a href="#hanh-trinh/${id}">${nv(h)}<b>${ph ? x.phut : x.lan}<small> ${id === 'nhat-ky' ? 'ngày ghi' : ph ? 'phút' : 'lần'}</small></b><span>${n}</span></a></li>`; }).join('')}</ul><p class="nho giua">Chạm một ô để xem lịch. Mỗi lần quay về chăm sóc mình đều đáng trân trọng.</p>` : `<p>Chưa có ghi chép nào. Bạn có thể bắt đầu từ một điều nhỏ.</p>${BATDAU()}`}</section>
      ${hocTap()}</div>`;
  };
  const hanhTrinh = (id) => {
    const p = PHAN6.find((x) => x[0] === id); if (!p) return hoSo();
    const [, n, h] = p, nk = id === 'nhat-ky', cua = (k) => (kho.ngay[k] ? kho.ngay[k].lam : []).filter((x) => truCua(x) === id), co = (k) => (nk ? coNK(kho.ngay[k]) : cua(k).length > 0), phut = (k) => cua(k).reduce((t, x) => t + phutCua(x), 0);
    const g = new Date(), d = new Date(g.getFullYear(), g.getMonth() + thangHT, 1, 12), so = new Date(d.getFullYear(), d.getMonth() + 1, 0).getDate(), ks = Array.from({ length: so }, (_, i) => `${ma(d).slice(0, 8)}${String(i + 1).padStart(2, '0')}`), c = ks.filter((k) => k <= ma() && co(k)), tp = c.reduce((t, k) => t + phut(k), 0), tl = c.reduce((t, k) => t + cua(k).length, 0);
    const b7 = Array.from({ length: 7 }, (_, i) => ma(lui(6 - i))), dp = !nk && b7.some((k) => phut(k)), gt = (k) => (dp ? phut(k) : cua(k).length), dinh = Math.max(1, ...b7.map(gt));
    return dau(n, 'ho-so') + `<div class="ruot"><ul class="so3 so3--n">${[[c.length, nk ? 'ngày ghi trong tháng' : 'ngày trong tháng'], ...(nk ? [] : [[tl, 'lần thực hành']]), ...(tp ? [[tp, 'phút']] : [])].map(([x, t]) => `<li><b>${x}</b><small>${t}</small></li>`).join('')}</ul>
      <section class="the lich lich--ht"><header><button data-tht="-1" aria-label="Tháng trước">‹</button><h2>Tháng ${d.getMonth() + 1} năm ${d.getFullYear()}</h2><button data-tht="1" aria-label="Tháng sau"${thangHT >= 0 ? ' disabled' : ''}>›</button></header><div class="luoiht">${['T2', 'T3', 'T4', 'T5', 'T6', 'T7', 'CN'].map((x) => `<b>${x}</b>`).join('')}${'<span></span>'.repeat((new Date(d.getFullYear(), d.getMonth(), 1).getDay() + 6) % 7)}${ks.map((k, i) => (k > ma() ? `<span>${i + 1}</span>` : `<a href="#lich/${k}" class="${co(k) ? 'co' : ''}${k === ma() ? ' nay' : ''}"${k === ma() ? ' aria-current="date"' : ''}>${i + 1}${co(k) ? `${nv('tich', 14)}<span class="an-chu">${nk ? 'có ghi' : 'đã thực hành'}</span>` : ''}</a>`)).join('')}</div><p class="nho giua">${nk ? 'Ngày có dấu là ngày bạn đã ghi.' : 'Ngày có dấu là ngày bạn đã thực hành.'}</p></section>
      ${nk ? '' : `<section class="the"><h2>Bảy ngày qua</h2><ol class="cot7">${b7.map((k) => { const x = gt(k); return `<li><b>${x || (co(k) ? '✓' : '–')}</b><i style="height:${x ? Math.round(8 + 72 * x / dinh) : 0}px"></i><small>${+k.slice(8)}/${+k.slice(5, 7)}</small></li>`; }).join('')}</ol><p class="nho giua">${dp ? 'Số phút mỗi ngày.' : 'Số lần mỗi ngày.'} Dấu – là ngày chưa ghi.</p></section>`}
      ${hangN([nk ? [h, 'Ghi nhật ký hôm nay', '', `#lich/${ma()}`] : [h, `Thực hành ${n.toLowerCase()}`, '', `#tru/${id}`]])}</div>`;
  };
  /* Cài đặt riêng cho mỗi người: chỉ đưa mục app làm được thật (Thầy giao 02/01/2027, 19:33) */
  const tuy = (h, ten, name, ds, chon) => `<li class="tuy"><fieldset><legend>${nv(h)}<b>${ten}</b></legend><div class="tuy__o">${ds.map(([v, t]) => `<label><input type="radio" name="${name}" value="${v}"${v === chon ? ' checked' : ''}><span${name === 'cochu' ? '' : ' data-rieng'}>${t}</span></label>`).join('')}</div></fieldset></li>`;
  const soBan = () => { const x = document.querySelector('script[src*="app.js?v="]'); return x ? x.src.split('v=')[1] : 'xem thử'; };
  const caiDat = () => dau('Cài đặt', 'cua-toi') + `<div class="ruot ruot--cd"><section class="khoi"><h2>Giao diện</h2><ul class="hang hang--n">${tuy('nn', 'Ngôn ngữ', 'nn', NN, nn())}${tuy('nen', 'Nền sáng, tối', 'nen', laAnh() ? [['sang', 'Light'], ['toi', 'Dark'], ['may', 'Automatic']] : NEN, kho.nen || 'sang')}${tuy('chu', 'Cỡ chữ', 'cochu', CO, kho.chu || '100')}</ul>${laAnh() ? '<p class="nho">Phần đã dịch là giao diện và lời an toàn. Bài tập, câu tỉnh thức và bài viết hiện còn bằng tiếng Việt.</p>' : ''}</section>
      ${nhomN('Nhắc nhở', [['chuong', 'Lời nhắc tỉnh thức', 'Sáng và tối, qua Lịch của máy', '#nhac']])}
      <section class="khoi"><h2>Trải nghiệm</h2><ul class="hang hang--n"><li><label class="bat">${nv('nhac')}<span><b>Nhạc nhẹ khi ngồi yên</b></span><input type="checkbox" role="switch" data-nhacnen${kho.ngoi.nhac ? ' checked' : ''}></label></li>${hangN([['tho', 'Ngồi yên: thời gian, cách ngồi', '', '#ngoi'], ['lai', 'Xem lại màn chào', 'Đổi tên gọi, ngôn ngữ', '#chao'], ...(caiRoi() ? [] : [['dt', 'Thêm vào màn hình chính', 'Mở nhanh, không cần mạng', '#cai']])]).replace(/^<ul[^>]*>|<\/ul>$/g, '')}</ul></section>
      ${nhomN('Dữ liệu và quyền riêng tư', [['khien', 'Dữ liệu của tôi', 'Xem, xuất, xóa', '#du-lieu'], kho.tk ? ['nguoi', 'Tài khoản của tôi', `<i data-rieng>${esc(kho.tk.ten || '')}</i>`, '#tai-khoan/ho-so'] : ['vao', 'Kết nối thành viên', 'Tùy chọn, giữ nhật ký khi đổi máy', '#ket-noi'], ['khoa', 'Quyền riêng tư', '', D.link.rieng, 1]])}
      ${UH ? `<a class="the uhthe" href="#ung-ho">${HAT}<span><b>Ủng hộ Không gian</b><small>Gieo một hạt lành</small></span>${nv('toi', 20)}</a>` : ''}
      ${nhomN('Chia sẻ và góp ý', [['chia', 'Chia sẻ ứng dụng', 'Gửi cho người thân', '@data-chiaapp'], ['gopy', 'Góp ý và đánh giá', 'Giúp app hoàn thiện hơn', '#gop-y'], ['hoi', 'Liên hệ', 'Gọi, Zalo, địa chỉ', '#ve-app']])}
      ${nhomN('Ứng dụng', [['tim', 'An toàn khi tập', 'Khi nào dừng, khi nào gọi 115', '#an-toan'], ['tin', 'Về Sức khỏe Tỉnh thức Việt', 'Người sáng lập, liên hệ, nguồn', '#ve-app']])}<p class="an an--1"><span>Phiên bản</span> <span data-rieng>${soBan()}</span></p></div>`;
  /* Ủng hộ: chỉ hiện khi đã có tệp mã QR Thầy Nhơn gửi (site/assets/img/app/ung-ho-qr.*); bản xem thử hiện trước với chỗ chờ mã */
  const UH = D.uh || (window.XEM_THU ? { cho: 1 } : null);
  const HAT = '<svg class="uh__hat" viewBox="0 0 160 160" width="128" height="128" aria-hidden="true"><defs><radialGradient id="uhn" cx=".5" cy=".38" r=".7"><stop offset="0" stop-color="#FFF9E9"/><stop offset="1" stop-color="#E4EBDD"/></radialGradient><linearGradient id="uhl" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#8FB489"/><stop offset="1" stop-color="#2F5D49"/></linearGradient><linearGradient id="uhh" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#C9975A"/><stop offset="1" stop-color="#7A4B28"/></linearGradient></defs><circle cx="80" cy="80" r="76" fill="url(#uhn)" stroke="#D8BE8A" stroke-width="1.500"/><path d="M19 112q30-11 61-8t61 8a76 76 0 0 1-122 0z" fill="#D9C6A5"/><path d="M34 126q46-10 92 0" fill="none" stroke="#BFA67C" stroke-width="1.500" stroke-linecap="round"/><path d="M80 108c-1-16 1-28 0-44" fill="none" stroke="#3E6E55" stroke-width="4" stroke-linecap="round"/><path d="M80 70C60 70 46 58 44 38c20 0 35 11 36 32z" fill="url(#uhl)"/><path d="M80 62c0-20 13-34 36-36 1 22-13 36-36 36z" fill="url(#uhl)"/><path d="M52 45q16 7 27 23M108 33q-17 9-27 27" fill="none" stroke="#F3F1DC" stroke-opacity=".7" stroke-width="1.500" stroke-linecap="round"/><path d="M80 102c11 0 17 6 17 13s-8 13-17 13-17-6-17-13 6-13 17-13z" fill="url(#uhh)"/><path d="M72 108q5-3 11-2" fill="none" stroke="#F0D5A8" stroke-width="2" stroke-linecap="round"/></svg>';
  /* Mã QR chỉ mở khi người dùng tự đánh dấu ô tự nguyện; bỏ dấu thì ẩn lại. Không đánh dấu sẵn, không nhớ lựa chọn, không gợi ý số tiền */
  const ungHo = () => (!UH ? veApp() : dau('Ủng hộ', 'cua-toi') + `<div class="ruot uh">${HAT}<p class="uh__phu">Gieo một hạt lành</p><h2>Ủng hộ Không gian<br>Sức khỏe Tỉnh thức Việt</h2><p>Không gian này mở miễn phí cho mọi người. Tấm lòng tùy hỷ của bạn giúp nơi đây được duy trì và đi xa hơn, đến với nhiều người hơn.</p>
      <label class="the uh__o"><input type="checkbox" name="tuhy" autocomplete="off" aria-controls="uhma"><span>Tôi biết ơn Không gian Sức khỏe Tỉnh thức Việt và tự nguyện góp một phần nhỏ để duy trì ứng dụng và hoạt động thiện nguyện cùng cộng đồng.</span></label>
      <section id="uhma" class="the uh__ma" aria-live="polite" hidden></section><p class="uh__tam">Tùy tâm, không bắt buộc. Không ủng hộ, bạn vẫn dùng đầy đủ mọi nội dung.</p>${PHAPLY()}</div>`);
  const maUH = () => (UH.qr ? `<img class="maqr" src="${UH.qr}" alt="Mã QR ủng hộ"><p>Quét bằng ứng dụng ngân hàng, số tiền tùy bạn. Dùng ngay trên máy này thì lưu mã, rồi chọn ảnh trong ứng dụng ngân hàng.</p><a class="nut vien nut--chia" href="${UH.qr}" download>${nv('tai', 20)}Lưu mã</a>` : `<div class="maqr maqr--cho">${nv('qr', 56)}<span>Mã của Thầy Nhơn<br>sẽ đặt ở đây</span></div><p>Bản chính thức chỉ hiện mục này khi đã có mã.</p>`);
  const veApp = () => dau('Về Sức khỏe Tỉnh thức Việt', 'cai-dat') + `<div class="ruot"><section class="the giua"><img src="/assets/an-tam-tai-nho-192.png" alt="Ấn triện Nguyễn Quý Nhơn" width="72" height="72"><h2>Không gian Sức khỏe Tỉnh thức Việt</h2><p>Một nơi để trở về, lắng nghe và chăm sóc chính mình.</p></section>
      ${nhomN('Người sáng lập', [['nguoi', 'Về Thầy Nhơn', 'Hành trình, chứng nhận', '/ve-toi/', 1]])}<section class="the"><p>Thầy Nhơn là Y sĩ Y học cổ truyền, giấy phép hành nghề số 802/QNG-GPHN.</p><p><a href="tel:0915472315">0915.472.315</a> <br>5/5/3 Lê Lợi, P. Cẩm Thành, Quảng Ngãi</p></section>
      <section class="khoi"><h2>Kênh chính thức</h2><ul class="kenh">${[['Zalo', D.link.zalo], ['Facebook', D.link.fb], ['TikTok', D.link.tiktok]].map(([t, u]) => `<li><a href="${u}" target="_blank" rel="noopener">${t}</a></li>`).join('')}</ul></section>
      <section class="the"><h2>Nguồn và lời tri ân</h2><p>Câu tỉnh thức do Thầy Nhơn tuyển chọn; câu của tác giả nào thì ghi tên tác giả ấy. Biểu tượng dùng bộ Lucide (giấy phép ISC) và Fluent Emoji (giấy phép MIT).</p></section>${AN}${PHAPLY()}</div>`;
  const duLieu = () => dau('Dữ liệu của tôi', 'cai-dat') + `<div class="ruot"><section class="the"><h2>${kho.tk && choLuu() ? 'Trên máy này và trong tài khoản' : 'Chỉ trên máy này'}</h2><p>${kho.tk && choLuu() ? 'Nhật ký được giữ trong tài khoản của bạn. Thầy Nhơn chỉ thấy phần bạn tự chia sẻ.' : 'Nhật ký, kết quả thể trạng và tên gọi nằm trong trình duyệt của máy này. Xóa dữ liệu trình duyệt hoặc đổi máy thì mất.'}</p></section>
      ${kho.tk ? hang([[HINH.khien, 'Cho phép lưu nhật ký', choLuu() ? 'Đang cho phép, chạm để đổi' : 'Đang không cho phép, chạm để đổi', '#cho-phep'], [HINH.lk, 'Cho Thầy Nhơn xem', kho.hs && kho.hs.dh ? 'Đang chia sẻ, chạm để đổi' : 'Đang không chia sẻ', '#hoi-thay']]) : ''}<p class="camket"><b>Chúng tôi giữ kín thông tin của bạn.</b> Không bán, không chia sẻ cho bên thứ ba, chỉ dùng để hướng dẫn và tư vấn sức khỏe.</p>
      <button class="nut vien" data-xuat>Xuất nhật ký của tôi</button>${kho.tk ? `${hang([[HINH.but, 'Hồ sơ tài khoản', 'Họ tên, liên hệ', '#tai-khoan/ho-so'], [HINH.khien, 'Vai trò của tôi', '', '#vai-tro']])}<button class="nut vien" data-thoat>Đăng xuất</button>` : hang([[HINH.but, 'Giữ nhật ký khi đổi máy', 'Tạo tài khoản, tùy bạn chọn', '#ket-noi']])}
      <button class="chu chu--do" data-xoa>Xóa nhật ký của tôi</button><p class="an"><a href="${D.link.rieng}" target="_blank" rel="noopener">Quyền riêng tư</a></p></div>`;

  /* ---- Câu hỏi chuyên sâu cho Thầy Nhơn: soạn sẵn, người hỏi tự gửi qua Zalo ---- */
  const CHU = ['Giấc ngủ', 'Cổ, vai, lưng', 'Ăn uống', 'Hơi thở', 'Tinh thần', 'Bản đồ sức khỏe', 'Điều khác'], cauHoi = { c: '', y: '', dh: 0, dg: 0 };
  const tomTat = () => { const ks = Array.from({ length: 30 }, (_, i) => ma(lui(i))), co = ks.filter(coTap), lam = co.flatMap((k) => kho.ngay[k].lam), b = (x) => co.filter((k) => dauBuoi(k).includes(x)).length; return `30 ngày qua: tập ${co.length} ngày (sáng ${b('sang')}, tối ${b('toi')}), ${lam.length} lần. ${D.tru.map((t) => `${t.ngan} ${co.filter((k) => noTru(t.id, k)).length}`).join(', ')}.${DG.map(([q, t, ds]) => { const r = ds.map(([v, tv]) => [tv, ks.filter((k) => kho.ngay[k] && kho.ngay[k][q] === v).length]).filter((z) => z[1]); return r.length ? `\n${t}: ${r.map(([tv, c]) => `${tv.toLowerCase()} ${c} ngày`).join(', ')}.` : ''; }).join('')}`; };
  const choPhep = () => { const c = choLuu(), h = kho.hs || {}; return dau('Cho phép lưu nhật ký', 'du-lieu') + `<div class="ruot"><section class="the dangcs">${im(HINH.khien, 48)}<p><b>${c ? 'Bạn đang cho phép lưu' : 'Bạn đang không cho phép lưu'}</b><small>${c ? 'Nhật ký được giữ trong tài khoản, mở được trên nhiều máy.' : 'Nhật ký chỉ nằm trên máy này. Đổi máy hoặc xóa dữ liệu trình duyệt thì mất.'}</small></p></section>
    <section class="the"><h2>Nhật ký là của bạn</h2><p>Cho phép thì app lưu tự đánh giá mỗi ngày, lần tập, dòng bạn viết và kết quả giải mã vào tài khoản. Đây là dữ liệu sức khỏe, thuộc loại nhạy cảm, nên bạn tự chọn và đổi ý lúc nào cũng được.</p><p>Thầy Nhơn chỉ xem khi bạn cho phép thêm ở mục <a href="#hoi-thay">Chia sẻ với Thầy Nhơn</a>, để hỗ trợ bạn chăm sóc sức khỏe. ${h.dh ? 'Bạn đang chia sẻ.' : 'Bạn đang không chia sẻ.'}</p>
    ${c ? '<button class="nut vien" data-nk="0">Không cho phép nữa</button><p class="nho">Nhật ký trong tài khoản sẽ được xóa và thôi chia sẻ với Thầy Nhơn. Bản trên máy này vẫn còn.</p>' : '<button class="nut" data-nk="1">Cho phép lưu nhật ký</button><p class="nho">Không cho phép thì app vẫn dùng bình thường.</p>'}</section>
    <p class="camket"><b>Chúng tôi giữ kín thông tin của bạn.</b> Không bán, không chia sẻ cho bên thứ ba, chỉ dùng để hướng dẫn và tư vấn sức khỏe. <a href="${D.link.rieng}" target="_blank" rel="noopener">Quyền riêng tư</a></p></div>`; };
  const hoiThay = () => { const h = kho.hs || {}; return dau('Chia sẻ với Thầy Nhơn', 'cua-toi') + `<div class="ruot">${h.dh ? `<section class="the dangcs">${im(HINH.tim, 48)}<p><b>Bạn đang chia sẻ với Thầy Nhơn</b><small>Kết quả giải mã, tự đánh giá 30 ngày gần đây${h.dg ? ', cả những dòng bạn viết' : ''}.</small></p><button class="nut vien nut--nho" data-ngungcs>Ngừng chia sẻ</button></section>` : ''}
    <section class="the gopy"><fieldset><legend>Bạn muốn hỏi về</legend><div>${CHU.map((t) => `<button type="button" data-chude="${t}" aria-pressed="${cauHoi.c === t}">${t}</button>`).join('')}</div></fieldset><label>Điều bạn muốn hỏi<textarea id="hoi" rows="5" maxlength="900" placeholder="Bạn đang thấy gì, từ bao lâu, đã làm gì rồi?">${esc(cauHoi.y)}</textarea></label>
    ${h.dh || !kho.tk ? '' : !choLuu() ? '<p class="nho">Muốn Thầy Nhơn xem kết quả giải mã và tự đánh giá, bạn <a href="#cho-phep">cho phép lưu nhật ký</a> trước. Không cho phép thì vẫn gửi câu hỏi được.</p>' : `<label class="tich"><input type="checkbox" data-kem="dh"${cauHoi.dh ? ' checked' : ''}><span>Cho Thầy Nhơn xem kết quả giải mã và phần tự đánh giá mỗi ngày của tôi</span></label>`}${(h.dh || cauHoi.dh) && !h.dg ? `<label class="tich"><input type="checkbox" data-kem="dg"${cauHoi.dg ? ' checked' : ''}><span>Cho xem cả những dòng nhật ký tôi viết</span></label>` : ''}${kho.tk ? `<button class="nut" data-guithay>Gửi cho Thầy Nhơn</button><p class="nho">${sdtCua() ? `Thầy Nhơn liên hệ lại qua số ${esc(sdtCua())}. ` : ''}Bạn ngừng chia sẻ lúc nào cũng được.</p>` : '<button class="nut" data-guihoi>Gửi qua Zalo</button><p class="nho">Không cần tài khoản. App chép sẵn câu hỏi, bạn dán vào Zalo Thầy Nhơn.</p>'}</section>
    <p class="doi">${kho.tk ? '<button data-guihoi>Gửi qua Zalo</button>' : ''}<a href="${D.link.dat_lich}" target="_blank" rel="noopener">Đặt lịch gặp</a><a href="tel:0915472315">Gọi 0915.472.315</a></p><p class="an an--1">Đau ngực, khó thở, yếu liệt: gọi ngay <a href="tel:115">115</a></p></div>`; };
  /* ---- Chia sẻ: vẽ một tấm hình ngay trên máy rồi mở bảng chia sẻ của điện thoại (Zalo, Facebook…) ---- */
  let hinh = null;
/*__THE__*/
  const chiaSe = (b) => (b === 'hanh-trinh' ? theMan() : dau('Chia sẻ điều hay', 'hom-nay') + `<div class="ruot"><div class="hinhcs"><canvas width="1080" height="1350" role="img" aria-label="Hình để chia sẻ"></canvas></div><button class="nut nut--chia" data-guihinh>${nv('chia', 20)}Chia sẻ</button></div>`);
  const veHinh = async (b) => {
    if (b === 'hanh-trinh') { hinh = null; return hinhThe($('[data-thetoi]')); }
    const c = $('.hinhcs canvas'), g = c.getContext('2d'), t = new Date(), x = loiNgay(t), a = AL(t); hinh = null;
    const tai = (u) => new Promise((r) => { const i = new Image(); i.onload = () => r(i); i.onerror = () => r(null); i.src = u; });
    const [nen, logo] = await Promise.all([tai(x.anh), tai('/assets/an-tam-tai-nho-192.png'), document.fonts.load('700 60px LoraK', 'ệ'), document.fonts.load('700 60px LoraK', 'a')]);
    g.fillStyle = '#0F3225'; g.fillRect(0, 0, 1080, 1350); if (nen) { const r = Math.max(1080 / nen.width, 1350 / nen.height), w = nen.width * r, h = nen.height * r; g.drawImage(nen, (1080 - w) / 2, (1350 - h) / 2, w, h); }
    const m = g.createLinearGradient(0, 0, 0, 1350); [[0, '#0B2419c8'], [.3, '#0B241940'], [.48, '#0B241966'], [.72, '#0B2419e6'], [1, '#0B2419f7']].forEach(([p, k]) => m.addColorStop(p, k)); g.fillStyle = m; g.fillRect(0, 0, 1080, 1350);
    const chu = (s, y, f, k) => { g.font = f; g.fillStyle = k; g.fillText(s, 540, y); }; g.textAlign = 'center'; g.shadowColor = '#000a'; g.shadowBlur = 14;
    const dong = (s, f, w) => { g.font = f; const r = []; let d = ''; for (const z of s.split(' ')) { const u = d ? `${d} ${z}` : z; if (g.measureText(u).width > w && d) { r.push(d); d = z; } else d = u; } r.push(d); if (r.length > 1 && g.measureText(r[r.length - 1]).width < w * .4) return dong(s, f, w * .86); return r; };
    chu(tenNgay(t), 92, '600 38px system-ui,sans-serif', '#FFF6DC'); chu(`Âm lịch ${a.d} ${thangAL(a).toLowerCase()}, năm ${namAL(t, a)}`, 146, '400 34px system-ui,sans-serif', '#FBE3A2');
    { const co = x.loi.length > 88 ? 56 : 70, h = co * 1.34, f = `700 ${co}px LoraK,Georgia,serif`, ds = dong(x.loi, f, 920), y = x.nguon ? 960 : 1010; ds.forEach((s, i) => chu(s, y - (ds.length - 1 - i) * h, f, '#FFF6DC')); if (x.nguon) { const n = '400 32px BeVN,system-ui,sans-serif', dn = dong(x.nguon, n, 900); dn.forEach((s, i) => chu(s, 1036 - (dn.length - 1 - i) * 40, n, '#FBE3A2')); } }
    g.shadowBlur = 0; g.fillStyle = '#E9BC57'; g.fillRect(490, 1062, 100, 4); if (logo) g.drawImage(logo, 486, 1092, 108, 108); chu('Mỗi ngày một điều lành', 1258, '600 34px system-ui,sans-serif', '#FFF6DC'); chu('nguyenquynhon.com/app', 1306, '400 32px system-ui,sans-serif', '#FBE3A2');
    c.toBlob((o) => { if (o) hinh = new File([o], 'dong-hanh-suc-khoe.jpg', { type: 'image/jpeg' }); }, 'image/jpeg', .9);
  };
  /* Chia sẻ: bảng của máy trước (người dùng tự chọn Zalo, Facebook, TikTok, lưu ảnh…); máy không có thì mở bảng nhỏ của app */
  const bangNho = (ten, ruot, bam) => {
    const b = document.createElement('dialog'); b.className = 'bangcs'; b.setAttribute('aria-label', ten); b.innerHTML = ruot;
    b.addEventListener('close', () => b.remove()); b.addEventListener('click', async (e) => { const o = e.target.closest('[data-v]'); if (!o) { if (e.target === b) b.close(); return; } const t = await bam(o.dataset.v); b.close(); if (t) thongBao(t); });
    document.body.append(b); b.showModal();
  };
  const nutBang = (ds) => `<ul>${ds.map(([v, h, t]) => `<li><button data-v="${v}"><i>${nv(h, 24)}</i>${t}</button></li>`).join('')}</ul>`, taiTep = (u, ten) => { const a = document.createElement('a'); a.href = u; a.download = ten; a.click(); };
  const bangChia = (tep) => {
    const u = URL.createObjectURL(tep), chepHinh = window.ClipboardItem && navigator.clipboard && navigator.clipboard.write;
    bangNho('Chia sẻ', `<img src="${u}" alt="Hình sẽ gửi"><p>Chạm giữ vào hình để lưu hoặc gửi đi.</p>${nutBang([['luu', 'tai', 'Lưu hình'], ...(chepHinh ? [['hinh', 'anh2', 'Chép hình']] : []), ['link', 'xich', 'Chép link'], ['dong', 'dong', 'Đóng']])}`, async (v) => {
      setTimeout(() => URL.revokeObjectURL(u), 9000);
      if (v === 'luu') { taiTep(u, tep.name); return 'Hình đang được tải về máy.'; } if (v === 'link') return await chep(`${D.web}/app/`) ? 'Đã chép link.' : 'nguyenquynhon.com/app'; if (v !== 'hinh') return '';
      try { const c = document.createElement('canvas'), i = await layAnh(u); c.width = i.width; c.height = i.height; c.getContext('2d').drawImage(i, 0, 0); await navigator.clipboard.write([new ClipboardItem({ 'image/png': new Promise((r) => { c.toBlob(r, 'image/png'); }) })]); return 'Đã chép hình. Mở nơi muốn gửi rồi dán.'; } catch { return 'Máy chưa cho chép hình. Xin chạm giữ vào hình.'; }
    });
  };
  const guiHinh = async (tep) => { const s = { files: [tep] }; if (navigator.canShare && navigator.canShare(s)) { try { await navigator.share(s); return; } catch (e) { if (e.name === 'AbortError') return; } } bangChia(tep); };

  /* các nút của phần cá nhân; trả true nếu đã xử lý */
  const bamCN = async (d, o) => {
    if ('xemmk' in d) { const i = o.previousElementSibling, h = i.type === 'password'; i.type = h ? 'text' : 'password'; o.textContent = h ? 'Ẩn' : 'Xem'; }
    else if ('chepma' in d) thongBao(await chep(maKP) ? 'Đã chép mã.' : 'Chưa chép được, bạn chụp màn hình nhé.');
    else if ('catma' in d) { maKP = ''; history.replaceState(null, '', dich()); ve(); }
    else if ('thoat' in d) {
      if (Date.now() - chac > 5000) { chac = Date.now(); o.textContent = 'Chạm lần nữa để đăng xuất'; return true; } chac = 0;
      if (!kho.tk.het && (Object.keys(kho.ban).length || kho.hsBan) && !(await dongBo())) { thongBao('Nhật ký chưa gửi xong. Xin thử lại khi có mạng.'); ve(); return true; }
      try { await goi('dang-xuat'); } catch (e) { if (e.ma !== 401) { thongBao('Cần có mạng để đăng xuất.'); ve(); return true; } }
      kho.ngay = {}; kho.ban = {}; for (const k of ['tk', 'hs', 'hsBan', 'anh', 'loiToi', 'phapDanh', 'moc', 'bd', 'ad', 'vai', 'xinVai']) delete kho[k]; hocDL = hocB = null; delete tamBD.bd; cauHoi.y = ''; luu(); thongBao('Đã đăng xuất, máy này không còn giữ nhật ký.'); history.replaceState(null, '', '#chao'); ve();
    }
    else if ('xuat' in d) { const t = chuSo(); if (navigator.share) navigator.share({ title: 'Nhật ký Sức khỏe Tỉnh thức Việt', text: t }).catch(() => {}); else thongBao(await chep(t) ? 'Đã chép. Dán vào Zalo hoặc Ghi chú.' : 'Chưa chép được, xin thử lại.'); }
    else if ('xoa' in d || 'xoatk' in d) {
      if (Date.now() - chac > 5000) { chac = Date.now(); o.textContent = 'xoa' in d ? 'Chạm lần nữa để xóa hết nhật ký và kết quả giải mã' : 'Chạm lần nữa để xóa tài khoản và mọi dữ liệu'; return true; } chac = 0;
      try { if (kho.tk) await goi('xoatk' in d ? 'xoa-tai-khoan' : 'app/xoa', { xac_nhan: 'XOA' }); } catch (e) { thongBao(e.ma === 401 ? 'Xin đăng nhập lại rồi xóa.' : 'Chưa xóa được. Xin thử lại khi có mạng.'); ve(); return true; }
      kho.ngay = {}; kho.ban = {}; delete kho.bd; delete kho.ad; delete kho.mt; if ('xoatk' in d) delete kho.thich; delete tamBD.bd; if (kho.hs) kho.hs.gm = []; if ('xoatk' in d) for (const k of ['tk', 'hs', 'hsBan', 'anh', 'loiToi', 'phapDanh', 'moc', 'vai', 'xinVai']) delete kho[k]; luu(); thongBao('xoa' in d ? 'Đã xóa nhật ký.' : 'Đã xóa tài khoản.'); location.hash = '#ca-nhan'; ve();
    }
    else if (d.chude) giuCho(() => { cauHoi.c = cauHoi.c === d.chude ? '' : d.chude; });
    else if (d.nk) {
      const m = +d.nk; if (!m && Date.now() - chac > 5000) { chac = Date.now(); o.textContent = 'Chạm lần nữa để thôi lưu và xóa bản trong tài khoản'; return true; } chac = 0;
      if (!m) await dongBo();  // lấy về máy này những ngày ghi ở máy khác trước khi xóa trên máy chủ
      kho.hs = { ...kho.hs, nk: m, nkT: Date.now(), ...(!m && { dh: 0, dg: 0 }), s: Date.now() }; kho.hsBan = 1; if (m) danhDauLai(); luu(); ve(); man.scrollTop = 0;
      const ok = await dongBo(); if (!ok) henDB(); thongBao(m ? (ok ? 'Đã cho phép lưu nhật ký.' : 'Sẽ lưu khi máy có mạng.') : ok ? 'Đã thôi lưu và xóa bản trong tài khoản.' : 'Máy này đã thôi gửi. Bản trong tài khoản sẽ xóa khi có mạng.'); ve(); }
    else if ('ngungcs' in d) { kho.hs = { ...kho.hs, dh: 0, dg: 0, s: Date.now() }; kho.hsBan = 1; luu(); ve(); thongBao(await dongBo() ? 'Đã ngừng chia sẻ.' : 'Sẽ ngừng chia sẻ ngay khi máy có mạng.'); }
    else if ('guithay' in d) {
      if (!cauHoi.y.trim()) { thongBao('Xin ghi điều bạn muốn hỏi.'); return true; } o.disabled = true; o.textContent = 'Đang gửi…';
      try {
        await goi('app/hoi', { chu_de: cauHoi.c, noi_dung: cauHoi.y.trim() });
        if (cauHoi.dh || cauHoi.dg) { kho.hs = { ...kho.hs, ...(cauHoi.dh && { dh: 1 }), ...(cauHoi.dg && { dg: 1 }), s: Date.now() }; kho.hsBan = 1; luu(); await dongBo(); }
        Object.assign(cauHoi, { c: '', y: '', dh: 0, dg: 0 }); ve(); man.scrollTop = 0; thongBao('Đã gửi. Thầy Nhơn sẽ xem và liên hệ lại.');
      } catch (x) { ve(); thongBao(x instanceof TypeError ? 'Cần có mạng để gửi. Câu hỏi vẫn còn đây.' : x.ma === 401 ? 'Xin đăng nhập lại rồi gửi.' : x.message); }
    }
    else if ('guihoi' in d) { if (!cauHoi.y.trim()) { thongBao('Xin ghi câu hỏi trước.'); return true; } const t = `HỎI THẦY NHƠN${tenGoi() ? `\nTên: ${tenGoi()}` : ''}${cauHoi.c ? `\nVề: ${cauHoi.c}` : ''}\n\n${cauHoi.y.trim()}${cauHoi.dh || (kho.hs && kho.hs.dh) ? `\n\n${tomTat()}` : ''}`, w = open('', '_blank'), r = await chep(t); if (w) w.location = D.link.zalo; else location.href = D.link.zalo; if (!r) thongBao('Chưa chép được, bạn nhắn thẳng cho Thầy Nhơn nhé.'); }
    else if ('guihinh' in d) { if (!hinh) thongBao('Hình đang vẽ, xin chờ một chút.'); else guiHinh(hinh); }
    else return false;
    return true;
  };
  const doiAnh = (tep) => { const i = new Image(); i.onload = () => { const c = document.createElement('canvas'), n = Math.min(i.width, i.height); c.width = c.height = 256; c.getContext('2d').drawImage(i, (i.width - n) / 2, (i.height - n) / 3, n, n, 0, 0, 256, 256); URL.revokeObjectURL(i.src); kho.anh = c.toDataURL('image/jpeg', .82); thongBao(luu() ? 'Đã đổi ảnh.' : 'Máy đầy, chưa giữ được ảnh.'); ve(); }; i.onerror = () => thongBao('Ảnh này chưa mở được, xin chọn ảnh khác.'); i.src = URL.createObjectURL(tep); };

  const nhacGio = () => {
    kho.nhac ||= { sang: '06:00', toi: '21:00' };
    const gcal = (k) => { const g = kho.nhac[k].replace(':', ''), d = ma().replace(/-/g, ''), h = +g.slice(0, 2), p = +g.slice(2) + 15; return `https://calendar.google.com/calendar/render?action=TEMPLATE&text=${encodeURIComponent(k === 'sang' ? 'Chăm mình buổi sáng' : 'Chăm mình buổi tối')}&dates=${d}T${g}00/${d}T${String(h + (p > 59 ? 1 : 0)).padStart(2, '0')}${String(p % 60).padStart(2, '0')}00&ctz=Asia/Ho_Chi_Minh&recur=RRULE:FREQ%3DDAILY`; };
    return dau('Nhắc giờ tập', 'cai-dat') + `<div class="ruot">${[['sang', 'Buổi sáng', 'nang'], ['toi', 'Buổi tối', 'trang']].map(([k, t, h]) => `<section class="the nhacgio"><h2>${im(HINH[h], 40)}${t}</h2><div class="gio">${D.gio[k].map((x) => `<button data-gio="${k}" data-g="${x}" aria-pressed="${kho.nhac[k] === x}">${x}</button>`).join('')}</div><a class="nut" href="${ios ? `/app/nhac/${k}-${kho.nhac[k].replace(':', '')}.ics` : gcal(k)}"${ios ? '' : ' target="_blank" rel="noopener"'}>Thêm vào Lịch, ${kho.nhac[k]} mỗi ngày</a></section>`).join('')}
      <p class="nho">${ios ? 'iPhone sẽ hỏi, bạn chọn <b>Thêm</b>.' : 'Lịch mở ra, bạn chạm <b>Lưu</b>. Lịch Google thường báo trước 30 phút, bạn chỉnh lại được trong đó.'} Muốn thôi nhắc thì xóa trong ứng dụng Lịch. Không thấy Lịch mở ra, bạn đặt báo thức trong Đồng hồ cũng được.</p></div>`;
  };
  /* Góp ý và đánh giá: gửi riêng cho ban quản trị, không công khai, không kèm nhật ký hay thông tin máy */
  const SAO = ['', 'Chưa hài lòng', 'Cần sửa nhiều', 'Tạm được', 'Hài lòng', 'Rất hài lòng'], gy = { sao: 0, y: '', ten: '', lh: '' }; let gyXong = 0;
  const gopY = () => { if (gyXong) { gyXong = 0; return dau('Góp ý và đánh giá', 'cua-toi') + `<div class="ruot"><section class="the giua camon">${nv('ds', 40)}<h2>Cảm ơn bạn đã góp ý</h2><p>Ban quản trị sẽ đọc và dùng lời góp ý này để hoàn thiện nội dung.</p></section><a class="nut" href="#hom-nay">Về Hôm nay</a></div>`; }
    return dau('Góp ý và đánh giá', 'cua-toi') + `<div class="ruot">${window.XEM_THU ? '<p class="an">Bản xem thử: góp ý ở đây chưa gửi đi đâu.</p>' : ''}<form class="the gopy" id="fgy" novalidate><fieldset class="sao5"><legend>Bạn thấy nơi này thế nào?</legend><div>${[1, 2, 3, 4, 5].map((n) => `<label class="${n <= gy.sao ? 'co' : ''}"><input type="radio" name="sao" value="${n}" aria-label="${n} sao, ${SAO[n].toLowerCase()}"${gy.sao === n ? ' checked' : ''}>${nv('sao', 36)}</label>`).join('')}</div><p aria-live="polite">${SAO[gy.sao] || 'Chạm vào sao để chọn'}</p></fieldset>
      <label>Điều bạn muốn sửa hoặc có thêm<textarea name="y" rows="4" maxlength="1000" placeholder="Không bắt buộc">${esc(gy.y)}</textarea></label><p class="nho">Xin đừng ghi thông tin sức khỏe riêng ở đây.</p>
      <details${gy.ten || gy.lh ? ' open' : ''}><summary>Muốn được trả lời? Để lại liên hệ</summary><label>Tên<input name="ten" maxlength="60" autocomplete="off" value="${esc(gy.ten)}"></label><label>Số điện thoại hoặc Zalo<input name="lh" maxlength="60" autocomplete="off" inputmode="tel" value="${esc(gy.lh)}"></label></details>
      <p class="loi" role="alert"></p><button class="nut">Gửi góp ý</button><p class="an an--1">Chỉ ban quản trị đọc được, không đăng công khai</p></form></div>`; };
  const anToan = () => dau('An toàn khi tập', 'cai-dat') + `<div class="ruot"><section class="the dung"><h2>Gọi 115 ngay, nếu thấy</h2><ul class="gap">${D.gap.map(([t, m]) => `<li><b>${t}</b><small>${m}</small></li>`).join('')}</ul><a class="nut nut--do" href="tel:115">Gọi 115</a></section><section class="the"><h2>Hỏi bác sĩ trước khi tập</h2><ul class="cham">${D.hoi.map((x) => `<li>${x}</li>`).join('')}</ul></section><section class="the"><h2>Khi tập</h2><ul class="cham"><li>Làm chậm, vừa sức. Căng nhẹ thì được, đau thì dừng.</li><li>Ăn no thì đợi 1–2 giờ.</li><li>Không nín thở, không gắng sức.</li><li>Không tự bỏ thuốc bác sĩ đã kê.</li></ul></section><p class="giua"><a href="${D.link.an_toan}" target="_blank" rel="noopener">Đọc đầy đủ trên web</a></p></div>`;

  /* ---- Điều hướng ---- */
  let truoc = ''; datChu(); datNen(); datNN();
  function ve() {
    let h = decodeURIComponent(location.hash.slice(1)).replace(/^so-tay/, 'lich').replace(/^thay$/, 'ca-nhan'); const [a, b, c] = h.split('/');
    if (c !== 'dang-tap' && !lop.hidden) dongLop();
    if (c === 'dang-tap' && lop.hidden) { history.replaceState(null, '', a === 'ngoi' ? '#ngoi' : `#tap/${b}`); h = a === 'ngoi' ? 'ngoi' : `tap/${b}`; }
    if (a === 'xem-thu') { kho.thu = 1; luu(); history.replaceState(null, '', '#ban-do'); h = 'ban-do'; }
    // Dùng tự do: chỉ hỏi tên gọi một lần khi mở app không kèm địa chỉ; mở từ link một bài thì vào thẳng bài ấy
    const ngayNK = /^nhat-ky\/(\d{4}-\d\d-\d\d)$/.exec(h); if (ngayNK) { h = `lich/${ngayNK[1]}`; history.replaceState(null, '', `#${h}`); return ve(); }
    if (!a && !kho.daChao) h = 'chao';
    if (!kho.tk && (['hoc', 'vai-tro'].includes(a) || (a === 'tai-khoan' && ['ho-so', 'bo-sung'].includes(b)))) h = 'ket-noi';
    const k = h.split('/')[0] || 'hom-nay', b2 = h.split('/')[1];
    const M = { chao, cai, 'hom-nay': homNay, tin: tinMan, 'ghi-nhan': ghiNhan, 'yeu-thich': yeuThich, tim: timMan, 'muc-tieu': mucTieu, 'co-chu': coChu, 'kham-pha': khamPha, 'thuc-hanh': thucHanh, 'tu-than': dsBai, 'nhat-ky': lichMan, 'cua-toi': caNhan, 'ho-so': hoSo, 'hanh-trinh': () => hanhTrinh(b), 'cai-dat': caiDat, 've-app': veApp, 'ung-ho': ungHo, 'ten-goi': tenGoiMan, 'ket-noi': ketNoi, 'du-lieu': duLieu, tru: () => (tru(b) ? moTru(tru(b)) : thucHanh()), ngoi: ngoiYen, chuong: chuongMan, hat: hatMan, tap: () => (bai(b) ? moBai(bai(b)) : thucHanh()), 'ban-do': () => ({ nhap, 'ket-qua': () => ketQua(c), 'am-duong': amDuong, ...(moDY() && { 'dong-y': dongY, 'ket-qua-dy': ketQuaDY }), cham: () => cham(c) }[b] || banDo)(), lich: () => (/^\d{4}-\d\d-\d\d$/.test(b || '') && b <= ma() ? trangNgay(b) : lichMan()), 'ca-nhan': caNhan, 'tai-khoan': () => taiKhoan(b2), 'hoi-thay': hoiThay, 'cho-phep': choPhep, 'vai-tro': vaiTro, hoc: () => hoc(b), 'chia-se': () => chiaSe(b), 'bai-viet': baiViet, nhac: nhacGio, 'gop-y': gopY, 'an-toan': anToan };
    trongCong = k === 'chao'; datNen(); man.innerHTML = (M[k] || homNay)(); man.className = `man-${M[k] ? k : 'hom-nay'}`;
    const an = k === 'chao' || (k === 'ket-noi' && !kho.daChao) || h === 'tai-khoan/ma' || (k === 'ban-do' && b === 'dong-y' && moDY()); thanh.hidden = an; document.body.classList.toggle('khongthanh', an);
    if (k === 'ngoi' && kho.ngoi.nhac) sanNhac();
    veThanh(['hom-nay', 'tin', 'ghi-nhan'].includes(k) || (k === 'chia-se' && b !== 'hanh-trinh') || !M[k] ? 'hom-nay' : ['kham-pha', 'ban-do', 'bai-viet', 'tim'].includes(k) ? 'kham-pha' : ['thuc-hanh', 'tu-than', 'tap', 'tru', 'ngoi', 'hat', 'chuong'].includes(k) ? 'thuc-hanh' : ['nhat-ky', 'lich'].includes(k) ? 'nhat-ky' : 'cua-toi');
    if (k === 'chia-se') veHinh(b); if (k === 'ho-so') veTheVao($('[data-thetoi]')); if (k === 'ban-do' && b === 'ket-qua' && c === 'anh') veAnhBD(); if (['hom-nay', 'bai-viet', 'tin'].includes(k)) layBV();
    if (truoc !== h) { man.scrollTop = 0; if (truoc) man.focus({ preventScroll: true }); } truoc = h;
  }
  const giuCho = (f) => { const y = man.scrollTop; f(); ve(); man.scrollTop = y; man.classList.add('yen'); };
  man.addEventListener('click', (e) => { const o = e.target.closest('.chao a[href^="#"]'); if (o && o.dataset.sau) sau = o.dataset.sau; });
  addEventListener('hashchange', () => { if (!/^#ban-do\/(nhap|ket-qua|cham)/.test(location.hash)) { delete tamBD.bd; delete tamBD.khac; } });
  addEventListener('popstate', ve); addEventListener('hashchange', ve);
  let chac = 0;
  man.addEventListener('click', async (e) => {
    const o = e.target.closest('button,a'); if (!o) return; const d = o.dataset;
    if (d.nn) { const f = $('#fgoi'); if (f) giuTen(f); giuCho(() => { kho.nn = d.nn; luu(); datNN(); }); const n = $(`[data-nn=${d.nn}]`); if (n) n.focus(); return; }
    if ('giuten' in d) { giuTen($('#fgoi')); luu(); }
    else if ('boqua' in d) { kho.daChao = 1; luu(); }
    else if ('xoaten' in d) { delete kho.goi; delete kho.phapDanh; luu(); thongBao('Đã xóa tên gọi.'); location.hash = '#ho-so'; }
    else if ('boanh' in d) { const f = $('[data-hs]'); if (f) giuHS(f); delete kho.anh; luu(); giuCho(() => {}); thongBao('Đã bỏ ảnh.'); }
    else if (d.loctim) { const [n, v] = d.loctim.split('|'); giuCho(() => { tk[n] = v; if (tk.l === 'doc') tk.g = ''; }); const z = $(`[data-loctim="${d.loctim}"]`); if (z) z.focus({ preventScroll: true }); }
    else if ('timlai' in d) { giuCho(() => { Object.assign(tk, { q: '', l: '', g: '' }); }); $('#otim').focus(); }
    else if (d.thich) { const co = daThich(d.thich); kho.thich = co ? dsThich().filter((x) => x !== d.thich) : [...dsThich(), d.thich]; luu(); giuCho(() => {}); $('[data-thich]').focus({ preventScroll: true }); thongBao(co ? 'Đã bỏ khỏi bài yêu thích.' : 'Đã lưu vào bài yêu thích.'); }
    else if ('bomt' in d) { delete kho.mt; luu(); thongBao('Đã bỏ mục tiêu.'); location.hash = '#cua-toi'; }
    else if (d.ky) { giuCho(() => { ky = d.ky; }); $(`[data-ky=${ky}]`).focus({ preventScroll: true }); }
    else if (d.tht) giuCho(() => { thangHT = Math.max(-36, Math.min(0, thangHT + +d.tht)); });
    else if ('chiaapp' in d) { const u = `${D.web}/app/`; if (navigator.share) navigator.share({ title: 'Không gian Sức khỏe Tỉnh thức Việt', url: u }).catch(() => {}); else thongBao(await chep(u) ? 'Đã chép địa chỉ app. Dán vào Zalo để gửi.' : 'nguyenquynhon.com/app'); }
    else if (d.loc) giuCho(() => { loc = d.loc; });
    else if ('cai' in d && moiCai) { const m = moiCai; m.prompt(); await m.userChoice; moiCai = null; ve(); }
    else if ('chepLink' in d) thongBao(await chep(`${D.web}/app/`) ? 'Đã chép. Dán vào Safari hoặc Chrome.' : `Địa chỉ: nguyenquynhon.com/app`);
    else if (d.dg) giuCho(() => { const [k, q, v] = d.dg.split('|'), n = ngayCua(k); if (n[q] === v) delete n[q]; else n[q] = v; daSua(k); });
    else if (d.cho) giuCho(() => { const [k, v] = d.cho.split('|'), n = ngayCua(k), c = n.cho || []; n.cho = c.includes(v) ? c.filter((x) => x !== v) : v === 'khong' ? ['khong'] : [...c.filter((x) => x !== 'khong'), v]; moSang = v === 'khong' ? 0 : 1; daSua(k); });
    else if ('mosang' in d) giuCho(() => { moSang = 1; });
    else if ('xongsang' in d) { moSang = 0; ve(); man.scrollTop = 0; thongBao('Đã ghi buổi sáng.'); }
    else if (d.dy) giuCho(() => { const [k, v] = d.dy.split('|'); dyT[k] = +v; });
    else if ('dytiep' in d) { dyB++; ve(); man.scrollTop = 0; }
    else if ('dylui' in d) { dyB--; ve(); man.scrollTop = 0; }
    else if ('dyxong' in d) { ghiGM(tinhDY()); dyB = 0; dyT = {}; dyDo = []; location.hash = '#ban-do/ket-qua-dy'; }
    else if ('dylai' in d) { dyB = 0; dyT = {}; dyDo = []; location.hash = '#ban-do/dong-y'; }
    else if (d.o) giuCho(() => tichO(...d.o.split('|')));
    else if (d.noi) giuCho(() => { const k = location.hash.slice(6), n = ngayCua(k); n.noi = (n.noi || []).includes(d.noi) ? n.noi.filter((x) => x !== d.noi) : [...(n.noi || []), d.noi]; daSua(k); });
    else if (await bamHoc(d, o)) { /* tài liệu chuyên sâu tự lo */ }
    else if (await bamCN(d, o)) { /* phần cá nhân tự lo */ }
    else if (d.phut) giuCho(() => { phut = +d.phut; });
    else if (d.tap) batDau(bai(d.tap));
    else if (d.ngoai) giuCho(() => { themLam({ b: 'ngoai', t: d.ngoai }); thongBao('Đã ghi vào lịch.'); });
    else if (d.kieu) giuCho(() => { kho.ngoi.k = d.kieu; luu(); });
    else if (d.ngoip) giuCho(() => { kho.ngoi.p = +d.ngoip; luu(); });
    else if ('ngoi' in d) batDau({ id: 'ngoi', tho: 1, kieu: kho.ngoi.k, p: kho.ngoi.p });
    else if ('chuong' in d) { moTieng(); chuong(); o.classList.remove('rung'); void o.offsetWidth; o.classList.add('rung'); }
    else if (d.viec) giuCho(() => { kho.hat.v = +d.viec; luu(); });
    else if ('hat' in d) { const h = kho.hat; h.n++; try { navigator.vibrate && navigator.vibrate(18); } catch { /* máy không rung */ } if (h.n >= 108) { h.n = 0; themLam({ b: 'hat', t: 'tam-hon' }); moTieng(); chuong(); luu(); ve(); thongBao('Trọn một chuỗi 108 hạt.'); } else { luu(); $('span b', o).textContent = h.n; o.querySelectorAll('circle')[h.n - 1].classList.add('co'); } }
    else if ('hatlai' in d) { kho.hat.n = 0; luu(); ve(); }
    else if (d.bdso) { giuCho(() => { soChon = d.bdso; }); $(`[data-bdso=${soChon}]`).focus({ preventScroll: true }); const l = $('.loiso'), y = l.getBoundingClientRect().top; if (y > innerHeight * .72) l.scrollIntoView({ behavior: 'smooth', block: 'center' }); }
    else if (d.bdnam) giuCho(() => { namXem = +d.bdnam; });
    else if (d.bdgy) { const [phan, hanh, khoa, muc] = d.bdgy.split('|'), bd = kqBD(), cu = (bd.gy ||= {})[khoa]; if (cu === muc) return; giuCho(() => { bd.gy[khoa] = muc; }); goi('luu-tam/gop-y', { phan, hanh, muc, cu }).then(luu, () => { if (cu) bd.gy[khoa] = cu; else delete bd.gy[khoa]; thongBao('Chưa gửi được, xin bấm lại khi có mạng.'); if (/ket-qua/.test(location.hash)) giuCho(() => {}); }); }
    else if ('anhgui' in d) { if (anhTep) navigator.share({ files: [anhTep] }).catch(() => {}); }
    else if ('moi' in d) { tamBD.khac = 1; location.hash = '#ban-do/nhap'; }
    else if (d.ad) { o.setAttribute('aria-pressed', 'true'); traLoi[cau] = d.ad; setTimeout(() => { if (cau + 1 < D.ad.cau.length) cau++; else { kho.ad = { ...tinhAD(), ngay: ma() }; luu(); cau = 0; traLoi = []; } ve(); man.scrollTop = 0; }, 180); }
    else if ('lui' in d) { cau--; ve(); }
    else if ('lamLai' in d) { delete kho.ad; cau = 0; traLoi = []; ve(); man.scrollTop = 0; }
    else if (d.thang) giuCho(() => { thang = Math.max(-36, Math.min(2, thang + +d.thang)); });
    else if (d.gio) giuCho(() => { kho.nhac[d.gio] = d.g; luu(); });
  });
  man.addEventListener('change', (e) => { if (e.target.name === 'tuhy') { const k = $('#uhma'); k.hidden = !e.target.checked; k.innerHTML = e.target.checked ? maUH() : ''; if (e.target.checked) k.scrollIntoView({ block: 'nearest', behavior: 'smooth' }); } if (e.target.name === 'sao') { gy.sao = +e.target.value; const b = e.target.closest('.sao5'); b.querySelectorAll('label').forEach((l, i) => l.classList.toggle('co', i < gy.sao)); $('p', b).textContent = SAO[gy.sao]; $('.loi', e.target.form).textContent = ''; } if (e.target.name === 'the') { kho.the = e.target.value; luu(); const t = theNao(), c = $('[data-thetoi]'); c.parentNode.className = `thetoi thetoi--${t[0]}`; hinh = null; hinhThe(c); } if (e.target.name === 'cochu') { kho.chu = e.target.value; luu(); datChu(); } if (e.target.name === 'nen') { kho.nen = e.target.value; luu(); datNen(); } if (e.target.name === 'nn') { const v = e.target.value; giuCho(() => { kho.nn = v; luu(); datNN(); }); const o = $(`[name=nn][value=${v}]`); if (o) o.focus({ preventScroll: true }); } if (e.target.name === 'xh') { const o = e.target.form.xhr; o.hidden = e.target.value !== '*'; if (!o.hidden) o.focus(); } if (e.target.name === 'vai') $('[data-hoc]', e.target.form).hidden = e.target.value === 'cong-dong'; if ('anh' in e.target.dataset && e.target.files[0]) { const fh = $('[data-hs]'); if (fh) giuHS(fh); doiAnh(e.target.files[0]); } if ('kem' in e.target.dataset) giuCho(() => { cauHoi[e.target.dataset.kem] = e.target.checked ? 1 : 0; if (!cauHoi.dh && !(kho.hs && kho.hs.dh)) cauHoi.dg = 0; });
    if (e.target.dataset.dydo) giuCho(() => { const i = +e.target.dataset.dydo; dyDo = e.target.checked ? [...dyDo, i] : dyDo.filter((x) => x !== i); });
    if (e.target.dataset.bdt) giuCho(() => { const t = e.target.dataset.bdt, n = t.indexOf('|'), m = t.slice(0, n), v = m === 'kham' ? t.slice(n + 1) : +t.slice(n + 1), d = dauBD(kqBD()), c = d[m] || []; d[m] = e.target.checked ? [...c, v] : c.filter((x) => x !== v); luu(); });
    if ('anhten' in e.target.dataset) { anhTen = e.target.checked ? 1 : 0; veAnhBD(); } if ('nhacnen' in e.target.dataset) { kho.ngoi.nhac = e.target.checked ? 1 : 0; luu(); if (kho.ngoi.nhac) sanNhac(); } });
  man.addEventListener('input', (e) => { if (e.target.id === 'ghi') { const k = e.target.dataset.k; ngayCua(k).ghi = e.target.value; const ok = daSua(k); $('#daluu').textContent = ok ? 'Đã lưu' : 'Máy đang chặn lưu'; }
    if (e.target.id === 'otim') { tk.q = e.target.value; $('#kqtim').innerHTML = kqTim(); }
    if (e.target.id === 'hoi') cauHoi.y = e.target.value; if (e.target.form && e.target.form.id === 'fgy' && e.target.name in gy && e.target.name !== 'sao') gy[e.target.name] = e.target.value; if (['d', 'm'].includes(e.target.name) && e.target.value.length === 2) $(`[name=${e.target.name === 'd' ? 'm' : 'y'}]`, e.target.form).focus(); });
  man.addEventListener('submit', async (e) => {
    e.preventDefault(); const f = e.target;
    if (f.id === 'fgoi') { const moi = !kho.daChao, sua = 'hs' in f.dataset; if (sua) giuHS(f); else giuTen(f); kho.daChao = 1; if (!luu()) thongBao('Máy này không cho lưu. Bạn vẫn dùng được bình thường.'); else if (sua) thongBao('Đã lưu trên máy này.'); location.hash = sua ? '#ho-so' : moi ? '#hom-nay' : '#cua-toi'; return; }
    if (f.id === 'fcn') { const L = (t) => { $('.loi', f).textContent = t; }, than = f.than.value, tam = f.tam.value, ghi = f.ghi.value.trim(), chua = !f.querySelector('[name=than]:checked,[name=tam]:checked') && !ghi; if (chua) return L('Bạn chọn một mức, hoặc chạm Bỏ qua.');
      if (!kho.nkMay && !f.giu.value) return L('Bạn chọn giữ trên máy này hay không lưu nhé.');
      if (!kho.nkMay && f.giu.value === '0') { location.hash = '#hom-nay'; return thongBao('Không lưu gì trên máy.'); }
      kho.nkMay = 1; const n = nay(); for (const [q, v] of [['day', than], ['long', tam], ['ghi', ghi]]) if (v) n[q] = v; else delete n[q];
      if (!daSua()) return L('Máy này đang chặn lưu. Điều bạn vừa ghi vẫn còn trên màn hình.'); location.hash = '#hom-nay'; return thongBao(kho.tk && choLuu() ? 'Đã lưu trên máy này, đang gửi vào tài khoản.' : 'Đã lưu trên thiết bị này.'); }
    if (f.dataset.tk) return guiTK(f);
    if (f.id === 'fmt') { e.preventDefault(); const c = [...f.querySelectorAll('[name=mt]:checked')].map((x) => x.value), t = f.rieng.value.trim(); if (c.length || t) kho.mt = { c, r: t }; else delete kho.mt; luu(); thongBao(c.length || t ? 'Đã lưu mục tiêu.' : 'Chưa chọn mục tiêu nào.'); location.hash = '#cua-toi'; return; }
    if (f.id === 'fgy') { const l = $('.loi', f), n = $('.nut', f); if (!gy.sao) { l.textContent = 'Xin chạm vào sao để chọn mức đánh giá.'; return; } n.disabled = true; l.textContent = ''; try { await goi('gop-y', { sao: gy.sao, y: gy.y, ten: gy.ten, lien_he: gy.lh }); gy.sao = 0; gy.y = gy.ten = gy.lh = ''; gyXong = 1; if (location.hash === '#gop-y') ve(); } catch (x) { n.disabled = false; l.textContent = x.ma ? x.message : 'Chưa gửi được. Xin thử lại khi có mạng, điều bạn viết vẫn còn đây.'; } return; }
    const v = { ten: f.ten.value.trim(), phapDanh: f.phapDanh.value.trim(), d: +f.d.value, m: +f.m.value, y: +f.y.value, gioi: f.gioi.value }, loi = $('.loi', f), nut = $('.nut', f), t = new Date(v.y, v.m - 1, v.d);
    const sai = !v.ten ? 'Xin ghi họ và tên.' : !(v.y > 1900 && t.getDate() === v.d && t.getMonth() === v.m - 1 && t < new Date()) ? 'Ngày sinh chưa đúng, xin xem lại.' : !v.gioi ? 'Xin chọn nữ hoặc nam.' : '';
    loi.textContent = sai; if (sai) { loi.scrollIntoView({ block: 'center' }); return; }
    nut.disabled = true; nut.textContent = 'Đang giải mã…';
    try {
      const r = await fetch('/api/thuc-hanh/luu-tam/giai-ma', { method: 'POST', credentials: 'same-origin', headers: { 'content-type': 'application/json', 'x-pe': '1' }, body: JSON.stringify(v) }), k = await r.json().catch(() => null);
      if (!r.ok || !k) throw new Error((k && k.loi) || 'Máy chủ chưa trả lời, xin thử lại sau.');
      const bd = { v: { ten: v.ten }, kq: k, nam: new Date().getFullYear() };
      if (tamBD.khac) tamBD.bd = bd; else { delete tamBD.bd; kho.bd = bd; kho.hs = { ...kho.hs, phapDanh: v.phapDanh, gioi: v.gioi }; ghiGM({ l: 'so', v: k.vung }); } delete tamBD.khac;
      soChon = 'baiHoc'; namXem = 0; history.replaceState(null, '', '#ban-do/ket-qua'); ve();
    } catch (x) { loi.textContent = navigator.onLine && !(x instanceof TypeError) ? x.message : 'Phần giải mã cần có mạng. Xin thử lại khi máy có mạng.'; nut.disabled = false; nut.textContent = 'Mở bản đồ'; }
  });
  let roi = 0;  // rời app quá một phút rồi quay lại là một lần vào mới: gặp câu khác
  document.addEventListener('visibilitychange', () => { if (document.hidden) { roi = Date.now(); return; } if (!lop.hidden) giuSang(); else { if (roi && Date.now() - roi > 6e4) phien = 0; if (['', '#hom-nay', '#cua-toi'].includes(location.hash)) ve(); dongBo(); } });
  addEventListener('online', () => dongBo()); addEventListener('resize', datChu);
  if ('serviceWorker' in navigator) navigator.serviceWorker.register('/app/sw.js', { scope: '/app/' }).catch(() => {});
  ve(); dongBo();
  if (!kho.tk) goi('app-nhom').then((x) => { if (nhanNhom(x.nhom) && /^#(tai-khoan|vai-tro)/.test(location.hash) && ![...document.querySelectorAll('#man input:not([type=checkbox]):not([type=radio])')].some((i) => i.value)) ve(); }).catch(() => {});
})();
