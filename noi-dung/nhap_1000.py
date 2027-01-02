"""Nạp bộ 1.000 câu tỉnh thức Thầy Nhơn gửi 02/01/2027 (19:09; gồm trọn bộ 365 câu gửi 17:37) vào noi-dung/loi-tinh-thuc.json. Bản chuẩn: /mnt/project-files/SKTT-1000/.
595 câu phần V là lời chiêm nghiệm biên soạn theo sách, KHÔNG phải trích dẫn: nhãn "Chiêm nghiệm theo …", không đặt trong ngoặc kép.
Chữ giữ nguyên bản Thầy gửi. Ở đây chỉ xếp buổi, xếp trụ cột và tạm để ra ngoài: câu trong CHO.
Câu có tên tác giả nhưng chưa tìm đúng nguồn: vẫn dùng (Thầy Nhơn, 02/01/2027 17:40), chỉ ghi tên tác giả, không ghi sách.
Mỗi câu: [mã, trụ cột, câu, buổi ('' = lúc nào cũng hợp; s sáng, t trưa, c chiều, d tối), nguồn, [mã câu gần ý]]
Chạy: python3 noi-dung/nhap_1000.py rồi python3 build.py"""
import json, pathlib, re
G = pathlib.Path(__file__).resolve().parent
M = json.loads(pathlib.Path('/mnt/project-files/SKTT-1000/SKTT-1000_Master_v2.0.json').read_text(encoding='utf-8'))
# Thầy Nhơn dặn 02/01/2027 (17:56): câu nào gây nặng lòng, khó chịu thì bỏ ra. Thầy muốn lấy lại câu nào thì xóa dòng ấy rồi chạy lại.
CHO = {
    'DN001': 'nặng lời với người đang buồn', 'DN018': 'dễ làm người lớn tuổi thấy tiếc nuối', 'DN011': 'nghe như lời trách', 'DN014': 'dễ làm người đang đau thấy không được hiểu',
    'DN023': 'nhắc đời ngắn ngủi, giọng nặng', 'DN046': 'nhắc đời hữu hạn, người đang bệnh dễ chạnh lòng', 'DN047': 'nhắc đời hữu hạn, người đang bệnh dễ chạnh lòng', 'DN049': 'gây lo lắng',
    'DH041': 'nghe như lời trách', 'DS008': 'người đang bệnh dễ thấy bị trách', 'DS023': 'nghe như lời trách', 'AU041': 'nghe như lời trách', 'TH038': 'nghe như lời trách', 'TH044': 'chạm vào vết thương cũ',
    'DN035': 'nguồn mâu thuẫn: bản thư đối chiếu không có câu này, không gán cho Einstein'}
# Phần thêm (40 + 595 câu): lý do chung cho từng nhóm
def _bo(ly_do, ds):
    for m in ds.split(): assert m not in CHO, m; CHO[m] = ly_do
_bo('chờ Thầy Nhơn xác nhận: bộ câu ghi cần đối chiếu lại bài giảng', 'MN001 MN002 MN003 MN004 MN005 MN006 MN007 MN008')
_bo('chờ Thầy Nhơn xác nhận: dịch từ câu đã xuất bản, cần rà quyền công bố', 'TNH001 TNH009')
_bo('lời dặn người hành nghề, không dành cho người dùng app', 'XHAI001 XHAI002 XHAI003 XHAI004 XHAI005 XHAI006 XHAI007 XHAI008 XHAI009 XHAI010 XHIP002 XHIP003 XHIP004 XHIP005 XHIP006 XHIP007 XHIP008 XHIP009 XHIP010 XHIP011 XHIP012 XSUN001 XSUN002 XSUN003 XSUN004 XSUN005 XSUN006 XSUN007 XSUN009 XSUN010 XFLO001 XFLO002 XFLO004 XFLO005 XFLO006 XFLO008 XFLO009 XFLO010 XFLO011 XFLO013 XFLO014 XFLO015 XOSL010 XNEI020 XTUE007 XTUE008 XJAM007 XMON004 XMON008 XMON009')
_bo('nói về việc cai quản, dẫn dắt tổ chức, xa với chăm sóc mình', 'XMEN001 XMEN002 XMEN020 XDAO007 XDAO008 XDAO028 XBUF002 XBUF004 XBUF005 XGIT014 XSEN020')
_bo('nhắc đời hữu hạn, mất mát hoặc thân yếu, người đang bệnh dễ chạnh lòng', 'TT001 TT007 XDPH011 XSUT025 XZHU007 XZHU012 XHIP001 XMAR007 XMAR009 XMAR012 XMAR015 XMAR021 XEPI003 XEPI009 XEPI011 XSEN001 XSEN002 XSEN021 XSEN023 XJOB003 XJOB004 XJOB005')
_bo('dễ gây nặng lòng hoặc lo lắng', 'LT009 XDPH010 XDAO016 XGIT005 XSUT012 XSUT013 XMEN018 XEPI002 XEPI019 XSEN009 XSEN011 XBIB009 XBIB013 XQUR003 XEME005 XMON001 XPLV007 XBUF001 XDAL002')
_bo('nghe như lời trách', 'XDPH007 XDPH029 XSUT017 XSUT029 XANA009 XANA012 XANA014 XANA018 XANA023 XEPI006 XEPI022 XEPI023 XEPI025 XBIB002 XBIB008 XBIB018 XBIB029 XTHO001 XEME001 XEME002 XGAN001 XFRA007 XPLV002 XTAG005')
_bo('khô như định nghĩa hoặc cần đọc cả sách mới hiểu', 'LT012 XDPH024 XSUT006 XSUT007 XSUT011 XGIT007 XGIT008 XGIT011 XGIT012 XGIT017 XGIT018 XYOG002 XYOG003 XYOG004 XYOG005 XYOG009 XYOG011 XYOG013 XYOG015 XYOG016 XYOG017 XYOG018 XYOG020 XYOG021 XYOG022 XYOG024 XYOG029 XDAO001 XDAO002 XDAO017 XZHU015 XZHU017 XZHU019 XZHU020 XANA005 XANA013 XMEN007 XMEN008 XMEN009 XZHO001 XZHO002 XZHO005 XTRN004 XTUT004 XTUT005 XNEI002 XNEI004 XNEI013 XNEI014 XNEI015 XNEI016 XMAR011 XMAR014 XMAR017 XMAR025 XSEN013 XARI003 XARI004 XARI006 XARI007 XARI008 XARI009 XARI010 XFRA008 XTHO002 XTHO008 XEME009 XGAN003 XGAN007 XGAN008 XGAN010 XVIV001 XVIV002 XVIV003 XVIV006 XTAG004 XTAG006 XJAM005 XIYE006')
_bo('lời riêng của một niềm tin, app dành cho mọi người', 'XQUR001 XQUR002 XQUR009 XDAL008')
_bo('nói đích danh một mùa, để dành khi app hiện câu theo mùa', 'XNEI006 XNEI007 XNEI008 XNEI010 XNEI011')
TRU = dict(HT='hoi-tho', VD='van-dong', AU='an-uong', DS='duong-sinh', TH='tam-hon', DH='tam-hon', DN='tam-hon')
RIENG = dict(DH012='hoi-tho', DH043='van-dong', DH044='van-dong', DH046='van-dong', DH050='van-dong', DH053='an-uong', DN027='an-uong', DH054='duong-sinh', DH055='duong-sinh', DN022='duong-sinh', DN023='duong-sinh')
BUOI = {  # buổi hợp theo nội dung; câu chỉ đích danh buổi nào thì chỉ hiện buổi ấy
    's': 'DS004 DS018 XMAR004 XMAR018 XDAO011', 'd': 'DS003 DS005 DS007 DS024 DH019 HT019 TH016 DS050 TNH008 XSEN025',
    'sc': 'VD001 VD003 VD010 VD016 VD017 VD021 VD022 VD026', 'sct': 'HT003 HT006 HT020 VD002 VD004 VD006 VD007 VD008 VD012 VD018 VD024 VD027 VD029 VD037 VD045 TH031',
    'st': 'TH003 DS023', 'tc': 'XBIB031 VD005 HT013 HT039 HT044 TH006 TH005 TH014 TH041', 'c': 'VD019',
    's ': 'HT011 HT015 HT018 HT030 HT051 VD020 DS002 TH021 TH026 TH027 TH049 TH050 DH009 DH030 DH051 DH049 DN005 DN010 DN012 DN015 DN016 DN018',
    'cd': 'HT014 HT017 HT026 HT037 VD013 VD038 DS016 DS017 DS025 DS045 TH010 TH018 TH037 TH043',
    'd ': 'HT007 HT009 HT023 HT024 HT035 HT043 DS011 DS042 TH002 TH004 TH008 TH011 TH022 TH047 DH032 DH055 DN007 DN048',
}
B = {m: k.strip() for k, v in BUOI.items() for m in v.split()}
def buoi(q):
    if q['id'] in B: return B[q['id']]
    return 'stc' if 'AU' in (q['category'], q.get('pillar')) else ''            # lời về bữa ăn: không nhắc lúc đêm khuya
NHAN = {'Luận Ngữ (Khổng môn)': 'Luận Ngữ', 'Trang Tử (Nam Hoa Kinh)': 'Nam Hoa Kinh', 'Lão Tử': 'Đạo Đức Kinh của Lão Tử', 'Hippocrates (truyền thống Hippocratic)': 'truyền thống Hippocrates', 'Truyền thống B.K.S. Iyengar': 'truyền thống Yoga Iyengar', 'Truyền thống Làng Mai – Thiền sư Thích Nhất Hạnh': 'truyền thống Làng Mai'}
def nguon(q):                                                 # bỏ tên lặp: "từ Kinh Pháp Cú — Kinh Pháp Cú, kệ 1" → "từ Kinh Pháp Cú, kệ 1"
    s, a = q['display_attribution'], q['author']
    if q['part'] == 'V': return 'Chiêm nghiệm theo ' + NHAN.get(a, a)
    if q['part'] == 'IV': return ('Dịch nghĩa từ ' if q['type'] == 'meaning_translation' else 'Diễn ý theo ') + NHAN.get(a, a)
    if not s: return ''
    if q['source_status'] != 'verified_meaning': return f"Diễn ý từ {q['author']}"
    a, _, c = s.partition(' — '); ten = re.sub(r'^(Dịch nghĩa|Diễn ý) từ ', '', a)
    return a + c[len(ten):] if c.startswith(ten) else f'{a}, {c}' if c else a
qs = M['quotes']; ma = {q['id'] for q in qs}; assert set(B) <= ma and len(ma) == 1000 and set(CHO) <= ma, set(CHO) - ma
dung = [q for q in qs if q['id'] not in CHO]; co = {q['id'] for q in dung}
for q in dung:
    if re.search(r'tối nay|đêm nay|mỗi tối', q['text'], re.I): assert buoi(q) == 'd', q['id']
    if re.search(r'mỗi sáng|buổi sáng', q['text'], re.I): assert buoi(q) == 's', q['id']
f = G / 'loi-tinh-thuc.json'; cu = json.loads(f.read_text(encoding='utf-8'))
if 'loi' in cu: assert {x for v in cu['loi'].values() for x in v} <= {q['text'] for q in qs}, 'có câu cũ không nằm trong bộ'
ra = dict(ghi_chu='Bộ 1.000 câu Thầy Nhơn gửi và giao đưa vào app 02/01/2027 (19:09), đã lọc. Tệp này do noi-dung/nhap_1000.py sinh, đừng sửa tay phần cau. Câu có nguồn luôn hiện kèm dòng nguồn, không ghi là nguyên văn, không gán cho Thầy Nhơn. hop: khách ghi cảm nhận nào thì ưu tiên câu thuộc trụ cột ấy.',
          hop=cu['hop'], tru=['hoi-tho', 'van-dong', 'an-uong', 'duong-sinh', 'tam-hon'],
          cau=[[q['id'], RIENG.get(q['id'], TRU[q.get('pillar') or q['category']]), q['text'], buoi(q), nguon(q), [r for r in q['related_ids'] if r in co]] for q in dung],
          cho=CHO, trich=cu['trich'])
s = json.dumps({k: v for k, v in ra.items() if k != 'cau'}, ensure_ascii=False, indent=1)
s = s[:-2] + ',\n "cau": [\n' + ',\n'.join('  ' + json.dumps(c, ensure_ascii=False) for c in ra['cau']) + '\n ]\n}\n'; json.loads(s)
f.write_text(s, encoding='utf-8')
for b in 'stcd': print(b, 'hợp', sum(b in c[3] or not c[3] for c in ra['cau']), 'riêng', sum(b in c[3] for c in ra['cau']))
print('dùng', len(ra['cau']), 'để ngoài', len(ra['cho']), 'dài nhất', max(len(c[2]) for c in ra['cau']), 'nguồn dài nhất', max((c[4] for c in ra['cau']), key=len))

# Danh sách để ngoài cho Thầy Nhơn xem lại, gom theo lý do
T = {q['id']: q for q in qs}; nh = {}
for m, l in CHO.items(): nh.setdefault(l, []).append(T[m])
pathlib.Path('/mnt/project-files/SKTT-1000/cau-de-rieng.md').write_text('# Các câu để riêng trong bộ 1.000 câu\n\nĐang dùng %d câu, để riêng %d câu. Thầy muốn lấy lại câu nào thì nhắn mã số đầu dòng.\n' % (len(dung), len(CHO)) + ''.join('\n## %s (%d câu)\n\n' % (l[0].upper() + l[1:], len(v)) + ''.join('- %s: %s%s\n' % (q['id'], q['text'], ' (%s)' % nguon(q) if nguon(q) else '') for q in v) for l, v in sorted(nh.items(), key=lambda x: (not x[0].startswith('chờ'), -len(x[1])))), encoding='utf-8')
import collections; print(collections.Counter(c[1] for c in ra['cau']))
