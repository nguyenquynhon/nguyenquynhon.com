/* 108 Lời nguyện Tỉnh thức (09/12/2026).
   Dữ liệu cá nhân (đã đọc/nghe/thực hành, yêu thích, nhật ký, lịch sử) chỉ lưu trên máy bằng IndexedDB.
   Không gửi lên máy chủ, không đưa vào thống kê, không ghi nội dung riêng tư lên địa chỉ trang.
   Trình duyệt không cho lưu (ẩn danh, bị chặn) thì dùng bộ nhớ tạm và báo cho người dùng. */
(() => {
  'use strict';
  const TEN_CSDL = 'dnt-108-loi-nguyen', PHIEN_BAN = 1;
  const KHO = { tt: 'trang_thai', yt: 'yeu_thich', nk: 'nhat_ky', ls: 'lich_su', cd: 'cai_dat' };
  const $ = (s, g = document) => g.querySelector(s), $$ = (s, g = document) => [...g.querySelectorAll(s)];
  const thoat = (x) => String(x == null ? '' : x).replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  const bo = (x) => (x || '').toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/đ/g, 'd');
  const ngayMay = (d = new Date()) => `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, '0')}-${String(d.getDate()).padStart(2, '0')}`;
  const docNgay = (s) => { const [y, m, d] = s.split('-').map(Number); return new Date(y, m - 1, d).toLocaleDateString('vi-VN', { weekday: 'long', day: 'numeric', month: 'numeric', year: 'numeric' }); };
  const loiNhan = (chu) => {
    const o = $('.loi-nhan'); if (!o) return;
    o.textContent = chu; o.classList.add('hien'); clearTimeout(loiNhan.t); loiNhan.t = setTimeout(() => o.classList.remove('hien'), 2600);
  };

  /* ---------- Kho dữ liệu trên máy ---------- */
  let tam = null; // bộ nhớ tạm khi không có IndexedDB
  const khoTam = () => (tam = tam || { trang_thai: new Map(), yeu_thich: new Map(), nhat_ky: new Map(), lich_su: new Map(), cai_dat: new Map(), dem: 0 });
  const moCsdl = () => new Promise((ok, loi) => {
    if (!('indexedDB' in window)) return loi(new Error('khong-ho-tro'));
    let r;
    try { r = indexedDB.open(TEN_CSDL, PHIEN_BAN); } catch (e) { return loi(e); }
    r.onupgradeneeded = () => {
      const db = r.result;
      if (!db.objectStoreNames.contains(KHO.tt)) db.createObjectStore(KHO.tt, { keyPath: 'id' });
      if (!db.objectStoreNames.contains(KHO.yt)) db.createObjectStore(KHO.yt, { keyPath: 'id' });
      if (!db.objectStoreNames.contains(KHO.nk)) db.createObjectStore(KHO.nk, { keyPath: 'ma' });
      if (!db.objectStoreNames.contains(KHO.ls)) db.createObjectStore(KHO.ls, { keyPath: 'ma' });
      if (!db.objectStoreNames.contains(KHO.cd)) db.createObjectStore(KHO.cd, { keyPath: 'khoa' });
    };
    r.onsuccess = () => ok(r.result);
    r.onerror = () => loi(r.error);
    r.onblocked = () => loi(new Error('bi-chan'));
  });
  let csdlHua = null;
  const csdl = () => (csdlHua = csdlHua || moCsdl().catch((e) => { console.warn('108 Lời nguyện: không mở được IndexedDB, dùng bộ nhớ tạm.', e && e.message); document.dispatchEvent(new Event('ln-khong-luu')); return null; }));
  const yc = (r) => new Promise((ok, loi) => { r.onsuccess = () => ok(r.result); r.onerror = () => loi(r.error); });
  const Kho = {
    async lay(ten, khoa) { const db = await csdl(); if (!db) return khoTam()[ten].get(khoa); return yc(db.transaction(ten).objectStore(ten).get(khoa)); },
    async tatCa(ten) { const db = await csdl(); if (!db) return [...khoTam()[ten].values()]; return yc(db.transaction(ten).objectStore(ten).getAll()); },
    async ghi(ten, v) {
      const db = await csdl(); const khoa = v.id || v.ma || v.khoa;
      if (!db) { khoTam()[ten].set(khoa, v); return; }
      const t = db.transaction(ten, 'readwrite'); t.objectStore(ten).put(v);
      return new Promise((ok, loi) => { t.oncomplete = ok; t.onerror = () => loi(t.error); t.onabort = () => loi(t.error || new Error('huy')); });
    },
    async xoa(ten, khoa) {
      const db = await csdl(); if (!db) { khoTam()[ten].delete(khoa); return; }
      const t = db.transaction(ten, 'readwrite'); t.objectStore(ten).delete(khoa);
      return new Promise((ok, loi) => { t.oncomplete = ok; t.onerror = () => loi(t.error); });
    },
    async xoaHet() {
      const db = await csdl();
      if (!db) { tam = null; return; }
      const ds = Object.values(KHO), t = db.transaction(ds, 'readwrite');
      ds.forEach((k) => t.objectStore(k).clear());
      return new Promise((ok, loi) => { t.oncomplete = ok; t.onerror = () => loi(t.error); });
    },
  };
  const maMoi = () => (crypto.randomUUID ? crypto.randomUUID() : Date.now().toString(36) + Math.random().toString(36).slice(2));
  const baoLoiLuu = (e) => { console.error(e); loiNhan('Chưa lưu được. Bộ nhớ trình duyệt có thể đã đầy hoặc bị chặn.'); };

  /* ---------- Dữ liệu 108 lời nguyện (nhúng sẵn trong trang) ---------- */
  const duLieu = (() => { try { const o = $('#ln-du-lieu'); return o ? JSON.parse(o.textContent) : null; } catch { return null; } })();
  const theoId = new Map((duLieu ? duLieu.ds : []).map((x) => [x.id, x]));
  const tenLN = (id) => { const x = theoId.get(id); return x ? `${String(x.n).padStart(2, '0')} · ${x.t}` : id; };

  document.addEventListener('ln-khong-luu', () => { const o = $('[data-ln-khong-luu]'); if (o) o.hidden = false; });

  /* ---------- Lời nguyện hôm nay: cùng một ngày (giờ Việt Nam) luôn ra cùng một lời nguyện ---------- */
  const homNay = () => {
    const o = $('[data-ln-hom-nay]'); if (!o || !duLieu) return;
    const ds = duLieu.ds;
    if (!ds.length) { o.innerHTML = '<p class="pl-ghi">Lời nguyện đang được biên soạn.</p>'; return; }
    const vn = new Date(Date.now() + 7 * 3600e3); // giờ Việt Nam (UTC+7), không phụ thuộc múi giờ máy
    const soNgay = Math.floor(Date.UTC(vn.getUTCFullYear(), vn.getUTCMonth(), vn.getUTCDate()) / 864e5);
    const x = ds[((soNgay % ds.length) + ds.length) % ds.length];
    const nhanNgay = new Date(Date.UTC(vn.getUTCFullYear(), vn.getUTCMonth(), vn.getUTCDate())).toLocaleDateString('vi-VN', { timeZone: 'UTC', weekday: 'long', day: 'numeric', month: 'numeric', year: 'numeric' });
    o.innerHTML = `<p class="ln-hn__ngay">${thoat(nhanNgay)}</p><p class="ln-hn__so">Lời nguyện ${String(x.n).padStart(3, '0')} · ${thoat(duLieu.nhom[x.g] || '')}</p>
      <h3 class="ln-hn__ten">${thoat(x.t)}</h3><p class="ln-hn__loi">${thoat(x.p)}</p>
      <p class="ln-hn__hanh"><b>Một việc nhỏ hôm nay:</b> ${thoat(x.h)}</p>
      <a class="nut" href="${x.u}">Xem lời nguyện đầy đủ</a>`;
  };

  /* ---------- Thẻ nhỏ dùng chung ---------- */
  const theNho = (id, phu = '') => { const x = theoId.get(id); if (!x) return ''; return `<li><a href="${x.u}"><span class="ln-nho__so">${String(x.n).padStart(2, '0')}</span><span><b>${thoat(x.t)}</b>${phu ? `<small>${phu}</small>` : ''}</span></a></li>`; };

  const cuaToi = async () => {
    const tiep = $('[data-ln-tiep]'), nkGan = $('[data-ln-nk-gan]'), yt = $('[data-ln-yt]');
    if (!tiep && !nkGan && !yt) return;
    try {
      const [xem, nk, dsYt, tt] = await Promise.all([Kho.lay(KHO.cd, 'xem-cuoi'), Kho.tatCa(KHO.nk), Kho.tatCa(KHO.yt), Kho.tatCa(KHO.tt)]);
      if (tiep && xem && theoId.has(xem.id)) {
        const x = theoId.get(xem.id), i = duLieu.ds.indexOf(x), sau = duLieu.ds[i + 1];
        tiep.innerHTML = `<ul class="ln-nho">${theNho(x.id, 'Bạn mở gần nhất')}${sau ? theNho(sau.id, 'Lời nguyện kế tiếp') : ''}</ul>`;
      }
      if (nkGan && nk.length) {
        nk.sort((a, b) => b.tao.localeCompare(a.tao));
        nkGan.innerHTML = '<ul class="ln-nho">' + nk.slice(0, 3).map((n) => `<li><a href="/phap-lanh/108-loi-nguyen/nhat-ky/#nk-${encodeURIComponent(n.ma)}"><span class="ln-nho__so">✎</span><span><b>${thoat(n.cam_nhan || 'Trang nhật ký')}</b><small>${thoat(docNgay(n.ngay))}${n.ln ? ' · ' + thoat(tenLN(n.ln)) : ''}</small></span></a></li>`).join('') + '</ul>';
      }
      if (yt && dsYt.length) { dsYt.sort((a, b) => b.luc.localeCompare(a.luc)); yt.innerHTML = '<ul class="ln-nho">' + dsYt.slice(0, 5).map((v) => theNho(v.id)).join('') + '</ul>'; }
      const daDoc = new Set(tt.filter((v) => v.doc).map((v) => v.id));
      $$('.ln-hat a[data-id]').forEach((a) => a.classList.toggle('da-doc', daDoc.has(a.dataset.id)));
    } catch (e) { console.warn(e); }
  };

  /* ---------- Thư viện: lọc, tìm, xem thêm ---------- */
  const thuVien = async () => {
    const luoi = $('[data-ln-luoi]'); if (!luoi) return;
    const the = $$('.ln-the', luoi), oTim = $('#ln-tim'), oNhom = $('#ln-nhom'), oHc = $('#ln-hc'), oYt = $('#ln-chi-yt');
    const dem = $('[data-ln-dem]'), rong = $('[data-ln-rong]'), them = $('[data-ln-them]');
    const MOI_LAN = 24; let soHien = MOI_LAN, chuong = '';
    const q = new URLSearchParams(location.search);
    chuong = q.get('chuong') || '';
    if (q.get('nhom') && oNhom) oNhom.value = q.get('nhom');
    if (q.get('hc') && oHc) oHc.value = q.get('hc');
    if (q.get('q') && oTim) oTim.value = q.get('q');
    let yeu = new Set();
    try { yeu = new Set((await Kho.tatCa(KHO.yt)).map((v) => v.id)); const tt = await Kho.tatCa(KHO.tt); const doc = new Set(tt.filter((v) => v.doc).map((v) => v.id)); the.forEach((t) => t.classList.toggle('da-doc', doc.has(t.dataset.id))); } catch {}
    const ve = () => {
      const tu = bo(oTim ? oTim.value.trim() : '').split(/\s+/).filter(Boolean);
      const nhom = oNhom ? oNhom.value : '', hc = oHc ? oHc.value : '', chiYt = oYt && oYt.checked;
      $$('[data-loc-c]').forEach((b) => b.setAttribute('aria-pressed', String(b.dataset.locC === chuong)));
      const hop = the.filter((t) => (!chuong || t.dataset.c === chuong) && (!nhom || t.dataset.g === nhom)
        && (!hc || t.dataset.hc.split(' ').includes(hc)) && (!chiYt || yeu.has(t.dataset.id)) && tu.every((x) => t.dataset.tim.includes(x)));
      const loc = tu.length || chuong || nhom || hc || chiYt;
      the.forEach((t) => { t.hidden = true; });
      hop.forEach((t, i) => { t.hidden = !loc && i >= soHien; });
      dem.textContent = loc ? `${hop.length} lời nguyện phù hợp` : `${the.length} lời nguyện`;
      rong.hidden = hop.length > 0;
      them.hidden = !!loc || soHien >= hop.length;
    };
    const capNhatDiaChi = () => {
      const p = new URLSearchParams();
      if (chuong) p.set('chuong', chuong);
      if (oNhom && oNhom.value) p.set('nhom', oNhom.value);
      if (oHc && oHc.value) p.set('hc', oHc.value);
      history.replaceState(null, '', p.toString() ? '?' + p : location.pathname); // không ghi từ khóa tìm vào địa chỉ
    };
    $$('[data-loc-c]').forEach((b) => b.addEventListener('click', () => { chuong = b.dataset.locC; if (oNhom && oNhom.value && !oNhom.value.startsWith(chuong)) oNhom.value = ''; capNhatDiaChi(); ve(); }));
    [oNhom, oHc].forEach((o) => o && o.addEventListener('change', () => { if (o === oNhom && o.value) chuong = o.value.split('-')[0]; capNhatDiaChi(); ve(); }));
    if (oYt) oYt.addEventListener('change', ve);
    if (oTim) { let h; oTim.addEventListener('input', () => { clearTimeout(h); h = setTimeout(ve, 120); }); }
    them.addEventListener('click', () => { soHien += MOI_LAN; ve(); });
    ve();
  };

  /* ---------- Trang một lời nguyện ---------- */
  const chiTiet = async () => {
    const goc = $('[data-ln-trang="chi-tiet"]'); if (!goc) return;
    const id = goc.dataset.id;
    Kho.ghi(KHO.cd, { khoa: 'xem-cuoi', id, luc: new Date().toISOString() }).catch(() => {});
    // Trạng thái: người dùng tự đánh dấu, không tự bật khi mở trang hay nghe audio
    const nutTt = $$('[data-ln-tt]', goc);
    let tt = { id, doc: false, nghe: false, hanh: false };
    try { tt = Object.assign(tt, await Kho.lay(KHO.tt, id)); } catch {}
    const veTt = () => nutTt.forEach((b) => b.setAttribute('aria-pressed', String(!!tt[b.dataset.lnTt])));
    veTt();
    nutTt.forEach((b) => b.addEventListener('click', async () => {
      const k = b.dataset.lnTt, bat = !tt[k], ngay = ngayMay();
      tt[k] = bat; tt.cap_nhat = new Date().toISOString(); veTt();
      try {
        await Kho.ghi(KHO.tt, tt);
        const ma = `${ngay}|${id}|${k}`;
        if (bat) await Kho.ghi(KHO.ls, { ma, ngay, id, loai: k, luc: tt.cap_nhat });
        else await Kho.xoa(KHO.ls, ma); // bỏ đánh dấu trong ngày thì gỡ khỏi lịch sử ngày đó
        loiNhan(bat ? 'Đã ghi nhận trên máy của bạn.' : 'Đã bỏ đánh dấu.');
      } catch (e) { tt[k] = !bat; veTt(); baoLoiLuu(e); }
    }));
    // Yêu thích
    const nutYt = $('[data-ln-yeu]', goc);
    let yeu = false;
    try { yeu = !!(await Kho.lay(KHO.yt, id)); } catch {}
    const veYt = () => { nutYt.setAttribute('aria-pressed', String(yeu)); $('[data-chu]', nutYt).textContent = yeu ? 'Đã yêu thích' : 'Yêu thích'; $('span', nutYt).textContent = yeu ? '♥' : '♡'; };
    veYt();
    nutYt.addEventListener('click', async () => {
      yeu = !yeu; veYt();
      try { if (yeu) await Kho.ghi(KHO.yt, { id, luc: new Date().toISOString() }); else await Kho.xoa(KHO.yt, id); }
      catch (e) { yeu = !yeu; veYt(); baoLoiLuu(e); }
    });
    // Chia sẻ: chỉ chia sẻ tên và đường dẫn lời nguyện, không kèm dữ liệu riêng
    const nutCs = $('[data-ln-chia-se]', goc);
    nutCs.addEventListener('click', async () => {
      const url = location.origin + goc.dataset.u, title = `Lời nguyện ${goc.dataset.so} · ${goc.dataset.ten}`;
      if (navigator.share) { try { await navigator.share({ title, text: title + ' · Đức Nghiêm Trí', url }); return; } catch (e) { if (e && e.name === 'AbortError') return; } }
      try { await navigator.clipboard.writeText(url); loiNhan('Đã chép đường dẫn lời nguyện.'); }
      catch { prompt('Chép đường dẫn này để chia sẻ:', url); }
    });
    // Audio: một trình phát, không tự phát, đổi bản thì dừng bản đang phát
    const khoi = $('[data-ln-audio]', goc);
    if (khoi) {
      const am = $('audio', khoi), baoLoi = $('[data-ln-audio-loi]', khoi);
      am.addEventListener('error', () => { baoLoi.hidden = false; });
      am.addEventListener('playing', () => { baoLoi.hidden = true; });
      $$('input[name="ln-ban"]', khoi).forEach((r) => r.addEventListener('change', () => {
        if (!r.checked) return;
        am.pause(); baoLoi.hidden = true; am.src = r.dataset.src; am.load();
      }));
    }
  };

  /* ---------- Nhật ký và hành trình ---------- */
  const nhatKy = async () => {
    const goc = $('[data-ln-trang="nhat-ky"]'); if (!goc) return;
    const form = $('[data-ln-form]'), chonLn = $('[data-ln-chon-ln]'), locNk = $('[data-ln-loc-nk]');
    const ds = duLieu ? duLieu.ds : [];
    const opt = ds.map((x) => `<option value="${x.id}">${thoat(String(x.n).padStart(2, '0') + ' · ' + x.t)}</option>`).join('');
    chonLn.insertAdjacentHTML('beforeend', opt); locNk.insertAdjacentHTML('beforeend', opt);
    const q = new URLSearchParams(location.search);
    if (q.get('ln') && theoId.has(q.get('ln'))) chonLn.value = q.get('ln');
    const hoi = $('[data-ln-hoi]');
    const xacNhan = (tieu, chu, nutCo) => new Promise((ok) => {
      if (!hoi || !hoi.showModal) { ok(window.confirm(chu)); return; }
      $('[data-ln-hoi-tieu]', hoi).textContent = tieu; $('[data-ln-hoi-chu]', hoi).textContent = chu; $('[data-ln-hoi-co]', hoi).textContent = nutCo;
      hoi.returnValue = ''; hoi.showModal();
      hoi.addEventListener('close', () => ok(hoi.returnValue === 'co'), { once: true });
    });

    const veHanhTrinh = async () => {
      const [tt, ls] = await Promise.all([Kho.tatCa(KHO.tt), Kho.tatCa(KHO.ls)]);
      ['doc', 'nghe', 'hanh'].forEach((k) => { $(`[data-so="${k}"]`, goc).textContent = tt.filter((v) => v[k] && theoId.has(v.id)).length; });
      const theoNgay = {};
      ls.forEach((v) => { (theoNgay[v.ngay] = theoNgay[v.ngay] || []).push(v); });
      const ngay = Object.keys(theoNgay).sort().reverse().slice(0, 30);
      const TEN = { doc: 'đọc', nghe: 'lắng nghe', hanh: 'thực hành' };
      $('[data-ln-lich]', goc).innerHTML = ngay.length ? ngay.map((d) => {
        const muc = theoNgay[d].sort((a, b) => a.luc.localeCompare(b.luc));
        return `<li><b>${thoat(docNgay(d))}</b><ul>${muc.map((v) => `<li>${TEN[v.loai] || v.loai} · <a href="${theoId.has(v.id) ? theoId.get(v.id).u : '#'}">${thoat(tenLN(v.id))}</a></li>`).join('')}</ul></li>`;
      }).join('') : '<li class="pl-ghi">Chưa có ngày nào. Khi bạn đánh dấu ở trang lời nguyện, ngày đó sẽ hiện ở đây.</li>';
    };

    const veNhatKy = async () => {
      const nk = (await Kho.tatCa(KHO.nk)).sort((a, b) => b.tao.localeCompare(a.tao));
      const loc = locNk.value, hop = nk.filter((n) => !loc || n.ln === loc), o = $('[data-ln-ds-nk]', goc);
      if (!hop.length) { o.innerHTML = `<p class="pl-ghi">${nk.length ? 'Chưa có trang nhật ký nào cho lời nguyện này.' : 'Chưa có trang nhật ký nào.'}</p>`; return; }
      const nhom = {};
      hop.forEach((n) => { (nhom[n.ngay] = nhom[n.ngay] || []).push(n); });
      const dong = (nhan, gt) => gt ? `<dt>${nhan}</dt><dd>${thoat(gt).replace(/\n/g, '<br>')}</dd>` : '';
      o.innerHTML = Object.keys(nhom).sort().reverse().map((d) => `<section class="ln-nk-ngay"><h3>${thoat(docNgay(d))}</h3>${nhom[d].map((n) => `
        <article class="ln-nk" id="nk-${thoat(n.ma)}">
          ${n.ln ? `<p class="ln-nk__ln"><a href="${theoId.has(n.ln) ? theoId.get(n.ln).u : '#'}">${thoat(tenLN(n.ln))}</a></p>` : ''}
          <dl>${dong('Cảm nhận', n.cam_nhan)}${dong('Quán chiếu', n.quan_chieu)}${dong('Điều muốn thay đổi', n.thay_doi)}${dong('Ghi chú', n.ghi_chu)}</dl>
          <p class="ln-nk__luc">${new Date(n.tao).toLocaleTimeString('vi-VN', { hour: '2-digit', minute: '2-digit' })}${n.sua ? ' · đã sửa' : ''}</p>
          <div class="ln-nk__nut"><button type="button" class="ln-nut" data-sua="${thoat(n.ma)}">Sửa</button><button type="button" class="ln-nut ln-nut-xoa" data-xoa="${thoat(n.ma)}">Xóa</button></div>
        </article>`).join('')}</section>`).join('');
    };

    const veYeuThich = async () => {
      const yt = (await Kho.tatCa(KHO.yt)).sort((a, b) => b.luc.localeCompare(a.luc)), o = $('[data-ln-ds-yt]', goc);
      o.innerHTML = yt.length ? '<ul class="ln-nho">' + yt.map((v) => theNho(v.id).replace('</a></li>', `</a><button type="button" class="ln-nut" data-bo-yt="${v.id}" aria-label="Bỏ yêu thích ${thoat(tenLN(v.id))}">Bỏ</button></li>`)).join('') + '</ul>'
        : '<p class="pl-ghi">Chưa có lời nguyện yêu thích. Bấm ♡ ở trang lời nguyện để lưu.</p>';
    };
    const veTatCa = () => Promise.all([veHanhTrinh(), veNhatKy(), veYeuThich()]).catch((e) => console.warn(e));

    const datLaiForm = () => { form.reset(); form.ma.value = ''; $('[data-ln-form-tieu]').textContent = 'Viết nhật ký'; $('[data-ln-huy]').hidden = true; $('[data-ln-luu]').textContent = 'Lưu nhật ký'; };
    form.addEventListener('submit', async (e) => {
      e.preventDefault();
      const f = Object.fromEntries(['ma', 'ln', 'cam_nhan', 'quan_chieu', 'thay_doi', 'ghi_chu'].map((k) => [k, (form[k].value || '').trim()]));
      if (!f.cam_nhan && !f.quan_chieu && !f.thay_doi && !f.ghi_chu) { loiNhan('Bạn viết ít nhất một dòng rồi lưu nhé.'); return; }
      const bay = new Date().toISOString();
      let n;
      if (f.ma) { const cu = await Kho.lay(KHO.nk, f.ma); n = Object.assign({}, cu, f, { sua: bay }); }
      else n = Object.assign(f, { ma: maMoi(), tao: bay, ngay: ngayMay() });
      try { await Kho.ghi(KHO.nk, n); loiNhan(f.ma ? 'Đã lưu phần sửa.' : 'Đã lưu nhật ký trên máy của bạn.'); datLaiForm(); await veNhatKy(); }
      catch (err) { baoLoiLuu(err); }
    });
    $('[data-ln-huy]').addEventListener('click', datLaiForm);
    locNk.addEventListener('change', veNhatKy);
    goc.addEventListener('click', async (e) => {
      const sua = e.target.closest('[data-sua]'), xoa = e.target.closest('[data-xoa]'), boYt = e.target.closest('[data-bo-yt]');
      if (sua) {
        const n = await Kho.lay(KHO.nk, sua.dataset.sua); if (!n) return;
        ['ma', 'ln', 'cam_nhan', 'quan_chieu', 'thay_doi', 'ghi_chu'].forEach((k) => { form[k].value = n[k] || ''; });
        $('[data-ln-form-tieu]').textContent = 'Sửa nhật ký'; $('[data-ln-huy]').hidden = false; $('[data-ln-luu]').textContent = 'Lưu phần sửa';
        $('#viet').scrollIntoView({ behavior: 'smooth' }); form.cam_nhan.focus({ preventScroll: true });
      }
      if (xoa && await xacNhan('Xóa trang nhật ký?', 'Trang nhật ký này sẽ bị xóa khỏi máy, không khôi phục được (trừ khi bạn đã xuất bản sao lưu).', 'Xóa trang này')) {
        try { await Kho.xoa(KHO.nk, xoa.dataset.xoa); if (form.ma.value === xoa.dataset.xoa) datLaiForm(); loiNhan('Đã xóa trang nhật ký.'); await veNhatKy(); } catch (err) { baoLoiLuu(err); }
      }
      if (boYt) { try { await Kho.xoa(KHO.yt, boYt.dataset.boYt); loiNhan('Đã bỏ yêu thích.'); await veYeuThich(); } catch (err) { baoLoiLuu(err); } }
    });

    // Xuất, nhập, xóa toàn bộ
    $('[data-ln-xuat]').addEventListener('click', async () => {
      try {
        const goi = { ung_dung: '108-loi-nguyen-tinh-thuc', phien_ban: 1, xuat_luc: new Date().toISOString() };
        for (const [k, ten] of Object.entries({ trang_thai: KHO.tt, yeu_thich: KHO.yt, nhat_ky: KHO.nk, lich_su: KHO.ls })) goi[k] = await Kho.tatCa(ten);
        const blob = new Blob([JSON.stringify(goi, null, 1)], { type: 'application/json' });
        const a = document.createElement('a'); a.href = URL.createObjectURL(blob); a.download = `108-loi-nguyen-sao-luu-${ngayMay()}.json`;
        document.body.appendChild(a); a.click(); a.remove(); setTimeout(() => URL.revokeObjectURL(a.href), 4000);
        loiNhan('Đã tạo tệp sao lưu.');
      } catch (e) { baoLoiLuu(e); }
    });
    $('[data-ln-nhap]').addEventListener('change', async (e) => {
      const f = e.target.files && e.target.files[0]; e.target.value = '';
      if (!f) return;
      try {
        if (f.size > 5e6) throw new Error('Tệp quá lớn');
        const goi = JSON.parse(await f.text());
        if (!goi || goi.ung_dung !== '108-loi-nguyen-tinh-thuc') throw new Error('Không phải tệp sao lưu 108 Nguyện lành');
        let so = 0;
        const hopLe = { trang_thai: (v) => v && typeof v.id === 'string', yeu_thich: (v) => v && typeof v.id === 'string',
          nhat_ky: (v) => v && typeof v.ma === 'string' && typeof v.tao === 'string' && /^\d{4}-\d{2}-\d{2}$/.test(v.ngay || ''),
          lich_su: (v) => v && typeof v.ma === 'string' && /^\d{4}-\d{2}-\d{2}$/.test(v.ngay || '') };
        const KEY = { trang_thai: KHO.tt, yeu_thich: KHO.yt, nhat_ky: KHO.nk, lich_su: KHO.ls };
        for (const k of Object.keys(KEY)) {
          for (const v of (Array.isArray(goi[k]) ? goi[k] : [])) {
            if (!hopLe[k](v)) continue;
            const cu = await Kho.lay(KEY[k], v.id || v.ma);
            if (k === 'trang_thai' && cu) { await Kho.ghi(KEY[k], Object.assign({}, cu, { doc: cu.doc || !!v.doc, nghe: cu.nghe || !!v.nghe, hanh: cu.hanh || !!v.hanh })); so++; continue; }
            if (!cu) { await Kho.ghi(KEY[k], v); so++; }
          }
        }
        loiNhan(`Đã nhập ${so} mục từ bản sao lưu.`); await veTatCa();
      } catch (err) { console.warn(err); loiNhan('Không đọc được tệp này. Bạn chọn đúng tệp sao lưu đã xuất nhé.'); }
    });
    $('[data-ln-xoa-het]').addEventListener('click', async () => {
      if (!await xacNhan('Xóa toàn bộ dữ liệu?', 'Mọi nhật ký, đánh dấu, lịch sử và lời nguyện yêu thích trên máy này sẽ bị xóa. Nên xuất bản sao lưu trước nếu muốn giữ lại.', 'Xóa tất cả')) return;
      try { await Kho.xoaHet(); datLaiForm(); loiNhan('Đã xóa toàn bộ dữ liệu 108 Nguyện lành trên máy này.'); await veTatCa(); } catch (e) { baoLoiLuu(e); }
    });
    await veTatCa();
    if (location.hash.startsWith('#nk-')) { const o = document.getElementById(decodeURIComponent(location.hash.slice(1))); if (o) o.scrollIntoView(); }
  };

  const chay = () => { csdl(); homNay(); cuaToi(); thuVien(); chiTiet(); nhatKy(); };
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', chay); else chay();
})();
