// Ôn tập và tự đánh giá (ngân hàng đề của Học viện, 02/01/2027). Máy chủ: worker/ngan-hang.js, /api/thuc-hanh/on-tap/*.
// Trang chỉ vẽ: máy chủ chọn câu, trộn đáp án, chấm điểm. Đáp án và giải thích chỉ về máy sau khi học viên xác nhận câu ấy.
(function () {
  const o = document.querySelector('[data-on-tap]'); if (!o) return;
  const BO = o.dataset.onTap, VE = o.dataset.ve || '/', TEN_TRANG = o.dataset.ten, VAI = o.dataset.vai || 'Kỹ thuật viên theo y học cổ truyền', LOP = o.dataset.lop || 'lớp Kỹ thuật viên', API = '/api/thuc-hanh/', CHU = 'ABCDEF', KHOA_TRANG = 'ot-moi-man';
  const TEN = { on: 'Ôn tập', 'danh-gia': 'Tự đánh giá', thi: 'Bài thi' };
  const NUT = { dung: '<path d="m5 12.5 4.5 4.5L19 7.5"/>', sai: '<path d="M7 7l10 10M17 7 7 17"/>', lui: '<path d="m14 6-6 6 6 6"/>', toi: '<path d="m10 6 6 6-6 6"/>' };
  function h(the, t, ...con) {
    const e = document.createElement(the);
    for (const [k, v] of Object.entries(t || {})) { if (v === null || v === undefined || v === false) continue; if (k.startsWith('on')) e.addEventListener(k.slice(2), v); else if (k === 'class') e.className = v; else e.setAttribute(k, v === true ? '' : v); }
    for (const c of con.flat(3)) if (c !== null && c !== undefined && c !== false && c !== '') e.append(c.nodeType ? c : String(c)); return e;
  }
  const hinh = (k) => { const s = document.createElement('span'); s.className = 'ot-hinh'; s.setAttribute('aria-hidden', 'true'); s.innerHTML = `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">${NUT[k]}</svg>`; return s; };
  const so1 = (x) => x.toLocaleString('vi-VN', { minimumFractionDigits: 1, maximumFractionDigits: 1 }), ngay = (t) => new Date(t).toLocaleString('vi-VN', { day: '2-digit', month: '2-digit', hour: '2-digit', minute: '2-digit', timeZone: 'Asia/Ho_Chi_Minh' });
  const gio = (s) => (s < 60 ? `${s} giây` : s < 3600 ? `${Math.floor(s / 60)} phút${s % 60 ? ` ${s % 60} giây` : ''}` : s < 172800 ? `${Math.floor(s / 3600)} giờ ${Math.floor((s % 3600) / 60)} phút` : `${Math.floor(s / 86400)} ngày`);
  const ma = () => (crypto.randomUUID ? crypto.randomUUID() : '10000000-1000-4000-8000-100000000000'.replace(/[018]/g, (c) => (+c ^ (crypto.getRandomValues(new Uint8Array(1))[0] & (15 >> (+c / 4)))).toString(16)));
  const cho = (ms) => new Promise((ok) => setTimeout(ok, ms));
  // Gửi lại là gửi đúng nội dung cũ; máy chủ chỉ tính lần đầu nên mạng chập chờn không làm sai điểm
  async function goi(viec, than, lan = 2) {
    for (let i = 0; ; i++) {
      let r; const bo = new AbortController(), hen = setTimeout(() => bo.abort(), 15000);
      try { r = await fetch(API + viec, { method: 'POST', credentials: 'same-origin', headers: { 'content-type': 'application/json', 'x-pe': '1' }, body: JSON.stringify(than || {}), signal: bo.signal }); } catch (e) { r = null; } finally { clearTimeout(hen); }
      if (r && r.status < 500) { const d = await r.json().catch(() => ({})); if (r.ok) return d; throw Object.assign(new Error(d.loi || 'Có lỗi, xin thử lại.'), { ma: r.status, d }); }
      if (i >= lan) throw Object.assign(new Error('Chưa kết nối được. Xin kiểm tra mạng rồi thử lại.'), { ma: 0 });
      await cho(700 * (i + 1));
    }
  }
  const moiMan = () => { let v = null; try { v = +localStorage.getItem(KHOA_TRANG); } catch (e) { /* trình duyệt chặn lưu */ } return v === 1 || v === 2 ? v : matchMedia('(min-width:768px)').matches ? 2 : 1; };
  const nhoMan = (n) => { try { localStorage.setItem(KHOA_TRANG, n); } catch (e) { /* bỏ qua */ } };
  let du = null, L = null, vt = 0, chon = {}, man = moiMan();
  const lamBai = (v) => document.documentElement.classList.toggle('ot-lam', v);
  const ve = (...con) => { o.replaceChildren(...con.flat().filter(Boolean)); o.removeAttribute('aria-busy'); };
  const dau = (el) => { window.scrollTo({ top: 0, behavior: 'instant' }); if (el) { el.tabIndex = -1; el.focus({ preventScroll: true }); } };
  const nut = (t, f, lop = '', them) => h('button', { type: 'button', class: 'ot-nut ' + lop, onclick: f, ...them }, t);
  const bao = (m) => h('p', { class: 'ot-bao', role: 'alert' }, m);
  const H1 = (t) => h('h1', { class: 'ot-h1' }, t);
  async function ban(b, viec) { b.disabled = true; b.setAttribute('aria-busy', 'true'); try { return await viec(); } finally { b.disabled = false; b.removeAttribute('aria-busy'); } }
  const datHash = (id) => { const m = id ? '#luot-' + id : '#'; if (location.hash !== m && !(m === '#' && !location.hash)) history.pushState(null, '', id ? m : location.pathname + location.search); };

  /* ---------- Vào cửa ---------- */
  function cua(tieuDe, loi, ...con) { lamBai(false); ve(h('section', { class: 'ot-the ot-cua' }, H1(tieuDe), h('p', {}, loi), con)); }
  function dangNhap(loiNhan) {
    const tb = h('p', { class: 'ot-bao', role: 'alert' }), f = h('form', { class: 'ot-dn' },
      h('label', { for: 'ot-sdt' }, 'Số điện thoại'), h('input', { id: 'ot-sdt', name: 'sdt', type: 'tel', autocomplete: 'username', required: true }), h('label', { for: 'ot-mk' }, 'Mật khẩu'), h('input', { id: 'ot-mk', name: 'mk', type: 'password', autocomplete: 'current-password', required: true }), tb, h('button', { class: 'ot-nut ot-nut--chinh' }, 'Đăng nhập'));
    f.addEventListener('submit', (e) => { e.preventDefault(); tb.textContent = ''; const b = f.querySelector('button'), t = f.sdt.value.trim(); ban(b, () => goi('dang-nhap', { ten_dang_nhap: /@/.test(t) ? t : t.replace(/[^\d+]/g, ''), mat_khau: f.mk.value })).then(vao).catch((x) => { tb.textContent = x.message; }); });
    cua(TEN_TRANG, loiNhan || `Phần này dành cho học viên ${LOP} của Thầy Nhơn. Bạn đăng nhập bằng tài khoản đã dùng trên web hoặc trong app.`, f, h('p', { class: 'ot-nho' }, 'Chưa có tài khoản? ', h('a', { href: '/app/' }, 'Mở app'), `, đăng ký và chọn vai trò ${VAI}. Thầy Nhơn duyệt xong, bạn quay lại đây.`));
  }
  function suCo(e, lai) {
    if (e.ma === 401) return dangNhap();
    if (e.ma === 403) return cua(TEN_TRANG, e.message, h('p', {}, h('a', { class: 'ot-nut', href: 'https://zalo.me/0915472315', target: '_blank', rel: 'noopener' }, 'Nhắn Zalo Thầy Nhơn')), h('p', { class: 'ot-nho' }, 'Chưa xin vào nhóm học? ', h('a', { href: '/app/' }, 'Mở app'), ` và chọn vai trò ${VAI}.`));
    return cua('Chưa mở được', e.message, nut('Thử lại', lai || vao, 'ot-nut--chinh'));
  }
  async function vao() {
    const m = location.hash.match(/^#luot-([0-9a-f-]{36})$/i);
    try { if (m) { if (!L || L.id !== m[1]) L = await goi('on-tap/luot', { id: m[1] }); return moLuot(); } } catch (e) { if (e.ma !== 404) return suCo(e); history.replaceState(null, '', location.pathname + location.search); }
    try { du = await goi('on-tap/mo', { bo: BO }); trangChon(); } catch (e) { suCo(e); }
  }

  /* ---------- Chọn bài ---------- */
  function trangChon(giuCho) {
    lamBai(false); L = null;
    if (du.cho || !du.tong) return cua(TEN_TRANG, 'Các câu hỏi đang được Thầy Nhơn xem lại từng câu. Khi sẵn sàng, phần ôn tập sẽ mở tại đây.', h('a', { class: 'ot-nut', href: VE }, 'Về Học viện'));
    const c = trangChon.c || (trangChon.c = { cd: 'on', so: du.on.default_size, loc: [] }), tt = h('div', { 'aria-live': 'polite' });
    const thi = c.cd === 'thi', bang = c.cd === 'on' ? du.on : du.danh_gia, co = c.loc.length ? du.chu_de.filter((x) => c.loc.includes(x.id)).reduce((n, x) => n + x.so, 0) : du.tong;
    const lai = (id) => { trangChon(1); const e = document.getElementById(id); if (e) e.focus({ preventScroll: true }); };
    const mot = (ten, ma, gt, nhan, phu, f) => { const id = `ot-${ten}-${ma}`; return h('label', { class: 'ot-o' }, h('input', { type: 'radio', name: 'ot-' + ten, id, checked: gt, onchange: () => { f(); lai(id); } }), h('span', {}, h('b', {}, nhan), phu && h('small', {}, phu))); };
    async function batDau(b, them) {
      tt.replaceChildren();
      const t = { bo: BO, id: ma(), che_do: c.cd, trang: man, ...(!thi && { so: c.so, chu_de: c.loc }), ...them };
      try { L = await ban(b, () => goi('on-tap/tao', t)); vt = 0; chon = {}; datHash(L.id); lamCau(); } catch (e) {
        if (e.ma === 401 || e.ma === 403) return suCo(e);
        tt.replaceChildren(e.d && e.d.co ? h('div', { class: 'ot-hoi' }, h('p', {}, `${e.message} Bạn có muốn làm ${e.d.co} câu không?`), h('div', { class: 'ot-hang' }, nut(`Làm ${e.d.co} câu`, (x) => batDau(x.currentTarget, { nhan_co: e.d.co }), 'ot-nut--chinh'), nut('Chọn lại', () => tt.replaceChildren()))) : bao(e.message)); const n = tt.querySelector('button'); if (n) n.focus();
      }
    }
    const h1 = H1(TEN_TRANG);
    ve(h('header', { class: 'ot-mo' }, h1, h('p', {}, `${du.tong} câu, ${du.chu_de.length} chủ đề. Làm từng câu, xem ngay lời giải thích.`)),
      du.dang.length && h('section', { class: 'ot-the ot-tiep' }, h('h2', {}, 'Đang làm dở'), du.dang.slice(0, 1).map((x) => h('div', { class: 'ot-hang' }, h('p', {}, `${TEN[x.che_do]}, đã trả lời ${x.da}/${x.tong} câu`), nut('Làm tiếp', (e) => ban(e.currentTarget, async () => { L = await goi('on-tap/luot', { id: x.id }); datHash(L.id); moLuot(); }).catch(suCo), 'ot-nut--chinh')))),
      h('section', { class: 'ot-the' },
        h('fieldset', {}, h('legend', {}, 'Bạn muốn làm gì?'), h('div', { class: 'ot-luoi ot-luoi--hai' }, mot('cd', 'on', c.cd === 'on', 'Ôn tập', 'Học từng câu, chọn chủ đề', () => { c.cd = 'on'; c.so = du.on.default_size; }), mot('cd', 'dg', c.cd === 'danh-gia', 'Tự đánh giá', 'Xem mình nắm được bao nhiêu', () => { c.cd = 'danh-gia'; c.so = du.danh_gia.default_size; }), du.thi && mot('cd', 'thi', thi, 'Bài thi', `${du.thi.so} câu, nộp bài mới có kết quả`, () => { c.cd = 'thi'; }))),
        !thi && h('fieldset', {}, h('legend', {}, 'Bao nhiêu câu?'), h('div', { class: 'ot-luoi ot-luoi--so' }, bang.sizes.map((n) => mot('so', n, c.so === n, n, '', () => { c.so = n; })))),
        !thi && h('fieldset', {}, h('legend', {}, 'Chủ đề'), h('div', { class: 'ot-luoi ot-luoi--cd' }, h('label', { class: 'ot-o ot-o--dai' }, h('input', { type: 'checkbox', id: 'ot-cd-tat', checked: !c.loc.length, onchange: () => { c.loc = []; lai('ot-cd-tat'); } }), h('span', {}, h('b', {}, 'Tất cả chủ đề'), h('small', {}, `${du.tong} câu`))),
          du.chu_de.map((x) => h('label', { class: 'ot-o ot-o--dai' }, h('input', { type: 'checkbox', id: 'ot-cd-' + x.id, checked: c.loc.includes(x.id), disabled: !x.so, onchange: (e) => { c.loc = e.target.checked ? [...c.loc, x.id] : c.loc.filter((y) => y !== x.id); lai('ot-cd-' + x.id); } }), h('span', {}, h('b', {}, x.ten), h('small', {}, `${x.so} câu`)))))),
        h('fieldset', {}, h('legend', {}, 'Mỗi màn hình'), h('div', { class: 'ot-luoi ot-luoi--hai' }, [1, 2].map((n) => mot('man', n, man === n, `${n} câu`, '', () => { man = n; nhoMan(n); })))),
        !thi && co < c.so && h('p', { class: 'ot-nho' }, `Chủ đề bạn chọn có ${co} câu.`), tt,
        nut(thi ? 'Bắt đầu bài thi' : c.cd === 'on' ? 'Bắt đầu ôn tập' : 'Bắt đầu tự đánh giá', (e) => batDau(e.currentTarget), 'ot-nut--chinh ot-nut--rong')),
      du.sai > 0 && h('section', { class: 'ot-the' }, h('div', { class: 'ot-hang' }, h('div', {}, h('h2', {}, 'Luyện lại câu chưa đúng'), h('p', {}, `Bạn còn ${du.sai} câu lần gần nhất chưa đúng.`)), nut(`Luyện ${du.sai} câu`, (e) => { c.cd = 'on'; batDau(e.currentTarget, { che_do: 'on', cau_sai: true }); }))),
      du.lich_su.length > 0 && h('section', { class: 'ot-the' }, h('h2', {}, 'Những lần đã làm'), h('ul', { class: 'ot-ls' }, du.lich_su.slice(0, 8).map((x) => h('li', {}, h('button', { type: 'button', onclick: (e) => ban(e.currentTarget, async () => { L = await goi('on-tap/luot', { id: x.id }); datHash(L.id); moLuot(); }).catch(suCo) }, h('span', {}, h('b', {}, TEN[x.che_do]), h('small', {}, ngay(x.luc))), h('span', {}, `${x.dung}/${x.tong} câu đúng`)))))),
      h('p', { class: 'ot-nho ot-giua' }, 'Kết quả giúp bạn tự học, không phải chứng nhận năng lực nghề. Phần thực hành được đánh giá riêng. Nội dung không thay thế chẩn đoán và điều trị y khoa.'));
    if (!giuCho) dau(h1);
  }

  /* ---------- Làm bài ---------- */
  const xongCau = (c) => !!(c.tl || c.da_luu), daLam = () => L.cau.filter(xongCau).length;
  function moLuot() { if (L.tt === 'xong') return ketQua(); chon = {}; const i = L.cau.findIndex((c) => !xongCau(c)); vt = i < 0 ? L.cau.length - 1 : i; lamCau(); }
  function phanHoi(c) {
    const t = c.tl, vi = (id) => c.lua_chon.findIndex((x) => x.id === id), d = vi(t.dap_an), m = vi(t.chon), chuCua = (i) => `${CHU[i]}. ${c.lua_chon[i].text}`;
    return h('div', { class: 'ot-ph ' + (t.dung ? 'ot-ph--dung' : 'ot-ph--sai') }, h('h3', { class: 'ot-ph__ten', tabindex: '-1' }, hinh(t.dung ? 'dung' : 'sai'), t.dung ? 'Chính xác' : 'Chưa chính xác'),
      t.dung ? h('p', {}, h('b', {}, 'Đáp án: '), chuCua(d)) : [m >= 0 && h('p', {}, h('b', {}, 'Bạn chọn: '), chuCua(m)), h('p', {}, h('b', {}, 'Đáp án đúng: '), chuCua(d))], h('p', { class: 'ot-ph__gt' }, t.giai_thich),
      t.yhct && h('p', { class: 'ot-ph__yh' }, 'Kiến thức theo lý luận y học cổ truyền, không phải lời khẳng định về hiệu quả điều trị.'),
      h('p', { class: 'ot-ph__ng' }, 'Nguồn: ', t.nguon.map((n, i) => [i ? ' · ' : '', n.url ? h('a', { href: n.url, target: '_blank', rel: 'noopener' }, n.ten) : `${n.ten}${t.trang ? `, trang ${t.trang}` : ''}`])));
  }
  function theCau(i) {
    const c = L.cau[i], thi = L.che_do === 'thi', ten = 'ot-c' + i, xn = h('button', { class: 'ot-nut ot-nut--chinh ot-nut--rong' }), tb = h('div', { role: 'alert' });
    const lop = (x) => (!c.tl ? '' : x.id === c.tl.dap_an ? ' ot-lc--dung' : x.id === c.tl.chon ? ' ot-lc--sai' : ' ot-lc--mo'), nhanXN = () => { xn.textContent = thi ? (c.da_luu && chon[c.ma] === c.da_luu ? 'Đã lưu' : 'Lưu câu trả lời') : 'Xác nhận đáp án'; xn.disabled = !chon[c.ma] || (thi && chon[c.ma] === c.da_luu); };
    if (c.da_luu && !chon[c.ma]) chon[c.ma] = c.da_luu;
    const f = h('form', { class: 'ot-the ot-cau', id: ten, 'aria-label': `Câu ${i + 1}` }, h('fieldset', { disabled: !!c.tl }, h('legend', {}, h('span', { class: 'ot-cau__so' }, `Câu ${i + 1} · ${c.chu_de}`), h('span', { class: 'ot-cau__hoi' }, c.hoi)),
      c.lua_chon.map((x, k) => h('label', { class: 'ot-lc' + lop(x) }, h('input', { type: 'radio', name: ten, value: x.id, checked: (c.tl ? c.tl.chon : chon[c.ma]) === x.id, onchange: () => { chon[c.ma] = x.id; nhanXN(); } }), h('span', { class: 'ot-lc__chu', 'aria-hidden': 'true' }, CHU[k]), h('span', { class: 'ot-lc__loi' }, x.text), c.tl && x.id === c.tl.dap_an && h('span', { class: 'ot-lc__dau' }, hinh('dung'), 'Đúng'), c.tl && !c.tl.dung && x.id === c.tl.chon && h('span', { class: 'ot-lc__dau' }, hinh('sai'), 'Bạn chọn')))), tb, c.tl ? phanHoi(c) : xn);
    nhanXN();
    f.addEventListener('submit', (e) => {
      e.preventDefault(); if (c.tl || xn.disabled) return; const id = chon[c.ma], fs = f.querySelector('fieldset'), luot = L; tb.replaceChildren(); fs.disabled = true; xn.textContent = 'Đang lưu…';
      ban(xn, () => goi('on-tap/tra-loi', { id: L.id, ma: c.ma, chon: id })).then((d) => {
        if (d.tl) c.tl = d.tl; else c.da_luu = d.da_luu; if (L !== luot || !f.isConnected) return;
        const m = theCau(i); f.replaceWith(m); capNhat(); const p = m.querySelector('.ot-ph__ten, button'); if (p) { p.focus({ preventScroll: true }); if (c.tl) p.parentNode.scrollIntoView({ block: 'nearest', behavior: matchMedia('(prefers-reduced-motion:reduce)').matches ? 'auto' : 'smooth' }); }
      }).catch((x) => { if (x.ma === 401 || x.ma === 403) return suCo(x); tb.replaceChildren(bao('Chưa lưu được câu này. ' + x.message)); nhanXN(); xn.textContent = 'Gửi lại'; fs.disabled = x.ma === 0; });  // mất mạng: giữ nguyên lựa chọn đã gửi, chỉ gửi lại đúng lựa chọn ấy
    });
    return f;
  }
  let capNhat = () => {};
  function lamCau() {
    lamBai(true); const n = L.cau.length, d = Math.min(man, n), a = Math.floor(vt / d) * d, b = Math.min(a + d, n), thi = L.che_do === 'thi';
    const h1 = h('h1', { class: 'ot-so' }, b - a > 1 ? `Câu ${a + 1}–${b} / ${n}` : `Câu ${a + 1} / ${n}`), nhan = h('span', { id: 'ot-td' }), td = h('progress', { max: n, 'aria-labelledby': 'ot-td' }), toi = h('button', { type: 'button', class: 'ot-nut' }), ds = h('ol', { class: 'ot-ds' });
    const di = (i) => { vt = Math.max(0, Math.min(n - 1, i)); lamCau(); };
    capNhat = () => {
      const k = daLam(), het = L.cau.slice(a, b).every(xongCau), cuoi = b >= n; nhan.textContent = `${k}/${n} đã trả lời`; td.value = k;
      toi.replaceChildren(cuoi ? (thi ? 'Nộp bài' : 'Xem kết quả') : het ? 'Câu tiếp theo' : 'Bỏ qua, câu sau', cuoi ? '' : hinh('toi')); toi.className = 'ot-nut ' + (het ? 'ot-nut--chinh' : '');
      ds.replaceChildren(...L.cau.map((c, i) => h('li', {}, h('button', { type: 'button', class: c.tl ? (c.tl.dung ? 'ot-dung' : 'ot-sai') : c.da_luu ? 'ot-luu' : '', 'aria-current': i >= a && i < b ? 'true' : null, 'aria-label': `Câu ${i + 1}, ${c.tl ? (c.tl.dung ? 'đúng' : 'chưa đúng') : c.da_luu ? 'đã lưu' : 'chưa trả lời'}`, onclick: () => di(i) }, i + 1, c.tl ? hinh(c.tl.dung ? 'dung' : 'sai') : ''))));
    };
    toi.addEventListener('click', () => (b < n ? di(b) : nop(toi)));
    const doi = nut(man === 1 ? 'Xem 2 câu mỗi màn' : 'Xem 1 câu mỗi màn', () => { man = man === 1 ? 2 : 1; nhoMan(man); vt = a; lamCau(); }, 'ot-nut--nho');
    ve(h('header', { class: 'ot-dau' }, h('div', { class: 'ot-dau__h' }, nut([hinh('lui'), 'Ra ngoài'], raNgoai, 'ot-nut--nho', { 'aria-label': 'Ra ngoài, bài làm được giữ lại' }), h1, nhan), td),
      h('div', { class: 'ot-cac' + (b - a > 1 ? ' ot-cac--hai' : '') }, L.cau.slice(a, b).map((_, k) => theCau(a + k))),
      h('div', { class: 'ot-phu' }, h('details', {}, h('summary', {}, 'Danh sách câu'), ds), h('div', { class: 'ot-hang' }, n > 1 && doi, b < n && nut(thi ? 'Nộp bài' : 'Kết thúc sớm', (e) => nop(e.currentTarget), 'ot-nut--nho'))),
      h('nav', { class: 'ot-chan', 'aria-label': 'Chuyển câu' }, nut([hinh('lui'), 'Câu trước'], () => di(a - d), '', { disabled: a === 0 }), toi));
    capNhat(); dau(h1);
  }
  const raNgoai = () => { L = null; datHash(''); vao(); };
  function hoiLai(tieuDe, loi, dongY, nhan, thoi) {
    const d = h('dialog', { class: 'ot-hop', 'aria-labelledby': 'ot-hop-t' }, h('h2', { id: 'ot-hop-t' }, tieuDe), h('p', {}, loi), h('div', { class: 'ot-hang' }, nut(thoi, () => d.close(), 'ot-nut--chinh', { autofocus: true }), nut(nhan, () => { d.close(); dongY(); })));
    d.addEventListener('close', () => d.remove()); o.append(d); d.showModal();
  }
  function nop(b) {
    const thieu = L.cau.length - daLam(), lam = () => ban(b, () => goi('on-tap/xong', { id: L.id })).then((d) => { L = d; ketQua(); }).catch((e) => { if (e.ma === 401 || e.ma === 403) return suCo(e); const c = o.querySelector('.ot-phu'); c.querySelectorAll('.ot-bao').forEach((x) => x.remove()); c.prepend(bao('Chưa nộp được. ' + e.message)); });
    if (thieu || L.che_do === 'thi') hoiLai(thieu ? `Còn ${thieu} câu chưa trả lời` : 'Nộp bài thi?', thieu ? `Những câu này được tính 0 điểm.${L.che_do === 'thi' ? ' Nộp rồi không sửa được nữa.' : ''}` : 'Nộp rồi không sửa được nữa.', lam, L.che_do === 'thi' ? 'Nộp bài' : 'Kết thúc', 'Làm tiếp'); else lam();
  }

  /* ---------- Kết quả ---------- */
  function ketQua() {
    lamBai(false); const k = L.ket, thi = L.che_do === 'thi', h1 = H1(`Bạn đúng ${k.dung} trên ${k.tong} câu`), can = L.cau.filter((c) => !c.tl || !c.tl.dung), tb = h('div', {});
    const hang = (ten, x, dam) => { const on = x.dung * 100 < 80 * x.tong; return h('li', { class: dam ? 'ot-tk--dam' : '' }, h('span', {}, ten), h('b', {}, `${x.dung}/${x.tong}`), h('i', { 'aria-hidden': 'true' }, h('i', { style: `width:${(100 * x.dung) / x.tong}%` })), h('small', {}, on ? 'Cần ôn thêm' : 'Đã nắm khá tốt')); };
    const lai = (b, t) => ban(b, () => goi('on-tap/tao', { bo: BO, id: ma(), che_do: 'on', trang: man, ...t })).then((d) => { L = d; vt = 0; chon = {}; datHash(L.id); lamCau(); }).catch((e) => (e.ma === 401 || e.ma === 403 ? suCo(e) : tb.replaceChildren(bao(e.message))));
    ve(h('section', { class: 'ot-the ot-kq' }, h('p', { class: 'ot-nho' }, `${TEN[L.che_do]}, ${k.tong} câu`), h1,
      thi && h('p', { class: 'ot-kq__dat' }, k.dat ? 'Bạn đã đạt phần lý thuyết.' : `Cần ôn thêm. Mức đạt là ${k.can}% toàn bài và ${k.can_an_toan}% nhóm an toàn.`),
      h('dl', { class: 'ot-kq__so' }, [[so1(k.phan_tram) + '%', 'Phần trăm đúng'], [so1(k.diem10), 'Thang điểm 10'], [k.tong - k.tra_loi, 'Chưa trả lời'], [gio(k.giay), 'Thời gian']].map(([a, b]) => h('div', {}, h('dt', {}, b), h('dd', {}, a)))),
      h('div', { class: 'ot-hang ot-hang--nut' }, !thi && can.length > 0 && nut('Ôn lại câu sai', (e) => lai(e.currentTarget, { tu_luot: L.id }), 'ot-nut--chinh'), nut('Làm lượt mới', raNgoai, can.length && !thi ? '' : 'ot-nut--chinh'), h('a', { class: 'ot-nut', href: VE }, 'Về Học viện')), tb),
      h('section', { class: 'ot-the' }, h('h2', {}, 'Theo từng chủ đề'), h('ul', { class: 'ot-tk' }, k.chu_de.map((x) => hang(x.ten, x)), k.an_toan.tong > 0 && !k.chu_de.some((x) => /an toàn/i.test(x.ten) && x.tong === k.an_toan.tong) && hang('Các câu về an toàn', k.an_toan, 1))),
      L.cau.some((c) => c.tl) && h('section', { class: 'ot-the' }, h('h2', {}, can.length ? 'Xem lại câu chưa đúng' : 'Xem lại các câu'), (can.length ? can : L.cau).map((c) => h('details', { class: 'ot-xl' }, h('summary', {}, h('small', {}, `Câu ${L.cau.indexOf(c) + 1}${c.tl ? '' : ', chưa trả lời'}`), c.hoi), c.tl ? phanHoi(c) : h('p', {}, 'Bạn bỏ qua câu này. Bấm "Ôn lại câu sai" để trả lời rồi xem giải thích.')))),
      h('p', { class: 'ot-nho ot-giua' }, 'Kết quả giúp bạn tự học, không phải chứng nhận năng lực nghề. Phần thực hành được đánh giá riêng.'));
    dau(h1);
  }
  window.addEventListener('popstate', () => { if (!/^#luot-/.test(location.hash)) L = null; vao(); });
  vao();
})();
