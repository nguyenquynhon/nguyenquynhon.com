// PHẦN TÍNH – đọc quy tắc từ quy-tac.js
function taoMayTinh(Q) {
  const soCua = {};
  for (const [so, chu] of Object.entries(Q.chuCai)) for (const c of chu) soCua[c] = +so;
  const chuan = s => s.normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/đ/gi, 'D').toUpperCase().replace(/[^A-Z]/g, '');
  const congSo = n => [...String(n)].reduce((t, c) => t + +c, 0);
  const rut = (n, giu = Q.soGiuNguyen) => { while (n > 9 && !giu.includes(n)) n = congSo(n); return n; };

  // ten + phapDanh được cộng chung; nay = {d, m, y} là ngày xem
  function tinh({ ten, phapDanh = '', d, m, y, gioi }, nay) {
    const chu = [...chuan(ten + phapDanh)].map(c => ({ c, so: soCua[c], na: Q.nguyenAm.includes(c) }));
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
if (typeof module !== 'undefined') module.exports = taoMayTinh;
