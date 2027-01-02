"""Nạp bộ 365 câu tỉnh thức Thầy Nhơn gửi 02/01/2027 (17:37) vào noi-dung/loi-tinh-thuc.json. Bản chuẩn: /mnt/project-files/SKTT-365/.
Chữ giữ nguyên bản Thầy gửi. Ở đây chỉ xếp buổi, xếp trụ cột và tạm để ra ngoài: câu trong CHO.
Câu có tên tác giả nhưng chưa tìm đúng nguồn: vẫn dùng (Thầy Nhơn, 02/01/2027 17:40), chỉ ghi tên tác giả, không ghi sách.
Mỗi câu: [mã, trụ cột, câu, buổi ('' = lúc nào cũng hợp; s sáng, t trưa, c chiều, d tối), nguồn, [mã câu gần ý]]
Chạy: python3 noi-dung/nhap_365.py rồi python3 build.py"""
import json, pathlib, re
G = pathlib.Path(__file__).resolve().parent
M = json.loads(pathlib.Path('/mnt/project-files/SKTT-365/SKTT-365_Master_v1.0.json').read_text(encoding='utf-8'))
# Thầy Nhơn dặn 02/01/2027 (17:56): câu nào gây nặng lòng, khó chịu thì bỏ ra. Thầy muốn lấy lại câu nào thì xóa dòng ấy rồi chạy lại.
CHO = {
    'DN001': 'nặng lời với người đang buồn', 'DN018': 'dễ làm người lớn tuổi thấy tiếc nuối', 'DN011': 'nghe như lời trách', 'DN014': 'dễ làm người đang đau thấy không được hiểu',
    'DN023': 'nhắc đời ngắn ngủi, giọng nặng', 'DN046': 'nhắc đời hữu hạn, người đang bệnh dễ chạnh lòng', 'DN047': 'nhắc đời hữu hạn, người đang bệnh dễ chạnh lòng', 'DN049': 'gây lo lắng',
    'DH041': 'nghe như lời trách', 'DS008': 'người đang bệnh dễ thấy bị trách', 'DS023': 'nghe như lời trách', 'AU041': 'nghe như lời trách', 'TH038': 'nghe như lời trách', 'TH044': 'chạm vào vết thương cũ',
    'DN035': 'nguồn mâu thuẫn: bản thư đối chiếu không có câu này, không gán cho Einstein'}
TRU = dict(HT='hoi-tho', VD='van-dong', AU='an-uong', DS='duong-sinh', TH='tam-hon', DH='tam-hon', DN='tam-hon')
RIENG = dict(DH012='hoi-tho', DH043='van-dong', DH044='van-dong', DH046='van-dong', DH050='van-dong', DH053='an-uong', DN027='an-uong', DH054='duong-sinh', DH055='duong-sinh', DN022='duong-sinh', DN023='duong-sinh')
BUOI = {  # buổi hợp theo nội dung; câu chỉ đích danh buổi nào thì chỉ hiện buổi ấy
    's': 'DS004 DS018', 'd': 'DS003 DS005 DS007 DS024 DH019 HT019 TH016 DS050',
    'sc': 'VD001 VD003 VD010 VD016 VD017 VD021 VD022 VD026', 'sct': 'HT003 HT006 HT020 VD002 VD004 VD006 VD007 VD008 VD012 VD018 VD024 VD027 VD029 VD037 VD045 TH031',
    'st': 'TH003 DS023', 'tc': 'VD005 HT013 HT039 HT044 TH006 TH005 TH014 TH041', 'c': 'VD019',
    's ': 'HT011 HT015 HT018 HT030 HT051 VD020 DS002 TH021 TH026 TH027 TH049 TH050 DH009 DH030 DH051 DH049 DN005 DN010 DN012 DN015 DN016 DN018',
    'cd': 'HT014 HT017 HT026 HT037 VD013 VD038 DS016 DS017 DS025 DS045 TH010 TH018 TH037 TH043',
    'd ': 'HT007 HT009 HT023 HT024 HT035 HT043 DS011 DS042 TH002 TH004 TH008 TH011 TH022 TH047 DH032 DH055 DN007 DN048',
}
B = {m: k.strip() for k, v in BUOI.items() for m in v.split()}
def buoi(q):
    if q['id'] in B: return B[q['id']]
    return 'stc' if q['category'] == 'AU' else ''            # lời về bữa ăn: không nhắc lúc đêm khuya
def nguon(q):                                                 # bỏ tên lặp: "từ Kinh Pháp Cú — Kinh Pháp Cú, kệ 1" → "từ Kinh Pháp Cú, kệ 1"
    s = q['display_attribution']
    if not s: return ''
    if q['source_status'] != 'verified_meaning': return f"Diễn ý từ {q['author']}"
    a, _, c = s.partition(' — '); ten = re.sub(r'^(Dịch nghĩa|Diễn ý) từ ', '', a)
    return a + c[len(ten):] if c.startswith(ten) else f'{a}, {c}' if c else a
qs = M['quotes']; ma = {q['id'] for q in qs}; assert set(B) <= ma and len(ma) == 365
dung = [q for q in qs if q['id'] not in CHO]; co = {q['id'] for q in dung}
for q in dung:
    if re.search(r'tối nay|đêm nay|mỗi tối', q['text'], re.I): assert buoi(q) == 'd', q['id']
    if re.search(r'mỗi sáng|buổi sáng', q['text'], re.I): assert buoi(q) == 's', q['id']
f = G / 'loi-tinh-thuc.json'; cu = json.loads(f.read_text(encoding='utf-8'))
if 'loi' in cu: assert {x for v in cu['loi'].values() for x in v} <= {q['text'] for q in qs}, 'có câu cũ không nằm trong bộ 365'
ra = dict(ghi_chu='Bộ 365 câu Thầy Nhơn gửi và cho dùng 02/01/2027 (17:37), thay bộ 35 câu. Tệp này do noi-dung/nhap_365.py sinh, đừng sửa tay phần cau. Câu có nguồn luôn hiện kèm dòng nguồn, không ghi là nguyên văn, không gán cho Thầy Nhơn. hop: khách ghi cảm nhận nào thì ưu tiên câu thuộc trụ cột ấy.',
          hop=cu['hop'], tru=['hoi-tho', 'van-dong', 'an-uong', 'duong-sinh', 'tam-hon'],
          cau=[[q['id'], RIENG.get(q['id'], TRU[q['category']]), q['text'], buoi(q), nguon(q), [r for r in q['related_ids'] if r in co]] for q in dung],
          cho=CHO, trich=cu['trich'])
s = json.dumps({k: v for k, v in ra.items() if k != 'cau'}, ensure_ascii=False, indent=1)
s = s[:-2] + ',\n "cau": [\n' + ',\n'.join('  ' + json.dumps(c, ensure_ascii=False) for c in ra['cau']) + '\n ]\n}\n'; json.loads(s)
f.write_text(s, encoding='utf-8')
for b in 'stcd': print(b, 'hợp', sum(b in c[3] or not c[3] for c in ra['cau']), 'riêng', sum(b in c[3] for c in ra['cau']))
print('dùng', len(ra['cau']), 'để ngoài', len(ra['cho']), 'dài nhất', max(len(c[2]) for c in ra['cau']), 'nguồn dài nhất', max((c[4] for c in ra['cau']), key=len))
