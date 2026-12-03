/**
 * Nhận đơn "Đăng ký thành viên" từ web Đức Nghiêm Trí và ghi vào trang tính "Đơn đăng ký".
 * Dán toàn bộ đoạn này vào: Google Sheet > Tiện ích mở rộng > Apps Script, rồi Triển khai thành Ứng dụng web.
 */
var TEN_TRANG = 'Đơn đăng ký';
var EMAIL_BAO = 'ducnghiemtri@gmail.com'; // có đơn mới thì gửi thư báo về đây. Để '' nếu không muốn nhận thư.

function doPost(e) {
  var p = (e && e.parameter) || {};
  if (p.website) return traLoi_(true);                 // ô bẫy chống máy gửi rác: người thật không điền ô này
  if (!p['Họ tên'] || !p['Điện thoại Zalo'] || p['Đồng ý lưu và liên hệ'] !== 'Có') return traLoi_(false);

  var khoa = LockService.getScriptLock();
  khoa.waitLock(10000);
  try {
    var trang = SpreadsheetApp.getActiveSpreadsheet().getSheetByName(TEN_TRANG);
    var cot = trang.getRange(1, 1, 1, trang.getLastColumn()).getValues()[0];
    var dong = cot.map(function (ten) {
      if (ten === 'Thời gian') return new Date();
      if (ten === 'Trạng thái') return 'Chờ duyệt';
      var v = p[ten] == null ? '' : String(p[ten]).slice(0, 600);
      return v ? "'" + v : '';                          // dấu ' giữ nguyên số 0 đầu số điện thoại, chặn công thức lạ
    });
    trang.appendRow(dong);
  } finally {
    khoa.releaseLock();
  }

  if (EMAIL_BAO) {
    try {
      MailApp.sendEmail(EMAIL_BAO, 'Đơn đăng ký thành viên mới: ' + p['Họ tên'],
        'Có đơn đăng ký mới trên web.\n\nHọ tên: ' + p['Họ tên'] + '\nZalo: ' + p['Điện thoại Zalo'] +
        '\nTỉnh thành: ' + (p['Tỉnh thành'] || '') + '\nMối quan tâm: ' + (p['Mối quan tâm'] || '') +
        '\n\nXem đầy đủ trong Google Sheet: ' + SpreadsheetApp.getActiveSpreadsheet().getUrl());
    } catch (loi) {}
  }
  return traLoi_(true);
}

function doGet() { return traLoi_(true); }

function traLoi_(ok) {
  return ContentService.createTextOutput(JSON.stringify({ ok: ok })).setMimeType(ContentService.MimeType.JSON);
}
