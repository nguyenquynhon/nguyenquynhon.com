// Cộng đồng: thông báo, hoạt động sắp diễn ra, nhật ký hoạt động (Thầy chốt 03/12/2026 22:24).
// Không có tài khoản thành viên, không trao đổi giữa thành viên. Chỉ Thầy và 2 trợ lý đăng bài.
// Dữ liệu (bài, ảnh, đơn đăng ký tham gia) nằm trong một Durable Object SQLite, gói miễn phí.
// Mật khẩu quản trị KHÔNG nằm trong mã: Thầy đặt trong Cloudflare (Variables and Secrets):
//   MK_THAY, MK_TRO_LY_1, MK_TRO_LY_2. Ô nào chưa đặt thì tài khoản đó chưa đăng nhập được.

// 'Phụng sự Tam Bảo' (Thầy 07/12/2026): nhóm bài riêng, hiện ở mục 04 Nhật ký phụng sự Tam Bảo, không chung nhật ký hoạt động.
export const LOAI = ['Thông báo', 'Học tập', 'Giao lưu', 'Tu tập', 'Ngoại khóa', 'Thiện nguyện', 'Hành pháp', 'Workshop', 'Phụng sự Tam Bảo'];
// MỘT hệ đăng nhập quản trị cho cả web (Thầy chốt 05/12/2026): Quý Nhơn là tài khoản master
// có mọi quyền ('*'); hai trợ lý được giao từng việc. Thêm khu mới thì thêm quyền vào đây.
//   cong_dong: đăng, sửa bài Cộng đồng, xem đăng ký tham gia
//   pl_soan:   soạn nháp Pháp Lành, gửi Thầy duyệt (chỉ Thầy đăng pháp)
export const TAI_KHOAN = {
  'thay': { ten: 'Admin', bien: 'MK_THAY', quyen: ['*'] },
  'tro-ly-1': { ten: 'Support1', bien: 'MK_TRO_LY_1', quyen: ['cong_dong', 'pl_soan', 'asana_soan'] },
  'tro-ly-2': { ten: 'Support2', bien: 'MK_TRO_LY_2', quyen: ['cong_dong', 'pl_soan', 'asana_soan'] },
};
export const coQuyen = (tk, q) => !!TAI_KHOAN[tk] && (TAI_KHOAN[tk].quyen.includes('*') || TAI_KHOAN[tk].quyen.includes(q));
const NGAY_PHIEN = 30;
const ANH_TOI_DA = 1800000; // byte, sau khi trình duyệt đã thu nhỏ ảnh
const ANH_MOI_BAI = 10;

// Bài mở đầu (Thầy: "cứ viết tạm bài đăng, hình sẽ gởi hoàn thiện sau"). Chỉ gieo một lần.
const BAI_MO_DAU = [
  { loai: 'Thông báo', ghim: 1, tieu_de: 'Trang Cộng đồng đã mở',
    tom_tat: 'Nơi tôi và các học viên ghi lại những buổi học, buổi tu tập, những chuyến thiện nguyện và hoạt động đã cùng nhau đi qua.',
    noi_dung: 'Trang Cộng đồng là nơi tôi và các học viên ghi lại những buổi học, buổi tu tập, những chuyến thiện nguyện và các hoạt động đã cùng nhau đi qua.\n\nĐây không phải mạng xã hội. Ở đây chỉ có thông báo, lịch các hoạt động sắp tới và nhật ký những việc đã làm. Hoạt động nào mở đăng ký, bạn bấm "Đăng ký tham gia" ngay trong bài, hoặc nhắn Zalo 0915.472.315.\n\nCảm ơn mọi nhân duyên đã cùng đi đoạn đường này.' },
  { loai: 'Học tập', tieu_de: 'Khóa K1 Huấn luyện viên Yoga trị liệu 100 giờ tại Đà Nẵng', dia_diem: 'Đà Nẵng',
    tom_tat: 'Khóa đầu tiên đào tạo người hướng dẫn Yoga trị liệu có nền tảng chuyên môn.',
    noi_dung: 'Khóa K1 Huấn luyện viên Yoga trị liệu 100 giờ là khóa đào tạo đầu tiên tôi tổ chức tại Đà Nẵng.\n\nCác học viên cùng học nền tảng Yoga trị liệu, cách quan sát tư thế, hơi thở, và cách xây dựng bài tập phù hợp với thể trạng từng người.\n\nTừ khóa này, tôi tiếp tục chuẩn hóa giáo trình, quy trình thực hành và cách đánh giá cho những khóa sau.' },
  { loai: 'Học tập', tieu_de: 'Hai khóa Kỹ thuật viên xoa bóp ấn huyệt tại Quảng Ngãi', dia_diem: 'Quảng Ngãi',
    tom_tat: 'Học kỹ thuật xoa bóp, ấn huyệt và chăm sóc cơ thể, chú trọng thực hành.',
    noi_dung: 'Khóa Kỹ thuật viên xoa bóp ấn huyệt tinh hoa thực chiến đã được tổ chức hai lần tại Quảng Ngãi.\n\nPhần lớn thời gian là thực hành: kỹ thuật xoa bóp, massage, ấn huyệt và chăm sóc cơ thể, để học viên làm được, làm đúng và làm an toàn.' },
  { loai: 'Học tập', tieu_de: 'Workshop Tự chăm sóc bệnh cơ xương khớp tại nhà', dia_diem: 'Quảng Ngãi',
    tom_tat: 'Bốn buổi workshop giúp bà con nhận biết vấn đề cơ xương khớp thường gặp và tự vận động mỗi ngày.',
    noi_dung: 'Workshop Tự chăm sóc bệnh cơ xương khớp tại nhà đã diễn ra bốn lần tại Quảng Ngãi.\n\nTrong mỗi buổi, chúng tôi cùng nhau nhận biết những vấn đề cơ xương khớp thường gặp, tập các động tác vận động, dưỡng sinh nhẹ nhàng và những cách tự chăm sóc có thể làm hằng ngày.\n\nNội dung chỉ mang tính hướng dẫn chung, không thay thế chẩn đoán và điều trị y khoa.' },
  { loai: 'Tu tập', tieu_de: 'Khóa Sức khỏe Tỉnh thức An cư cho Quý Tăng Ni',
    tom_tat: 'Vận động dưỡng sinh, hơi thở và thư giãn, phù hợp với đời sống tu học mùa an cư.',
    noi_dung: 'Trong mùa an cư, tôi có nhân duyên được chia sẻ khóa Sức khỏe Tỉnh thức với Quý Tăng Ni.\n\nKhóa học gồm vận động dưỡng sinh, điều hòa hơi thở, thư giãn và những cách chăm sóc thân thể giản dị, phù hợp với nếp tu học.\n\nXin tri ân Quý Tăng Ni đã tạo điều kiện cho buổi chia sẻ.' },
  { loai: 'Hành pháp', tieu_de: 'Sức khỏe Tự nhiên Đạo tràng tại ba ngôi chùa',
    tom_tat: 'Cùng Phật tử cư sĩ vận động, thở, ăn uống cân bằng và thực hành tỉnh thức.',
    noi_dung: 'Khóa Sức khỏe Tự nhiên Đạo tràng đã được triển khai tại ba ngôi chùa, dành cho Phật tử và cư sĩ.\n\nNội dung gồm vận động dưỡng sinh, chăm sóc cơ thể, dinh dưỡng, hơi thở và thực hành tỉnh thức, để mỗi người mang về nhà một vài thói quen nhỏ.\n\nChùa và đạo tràng muốn mời, xin nhắn Zalo 0915.472.315.' },
  { loai: 'Giao lưu', tieu_de: 'Workshop Sức khỏe Tự nhiên tại Pleiku và Đà Nẵng', dia_diem: 'Pleiku · Đà Nẵng',
    tom_tat: 'Những buổi gặp gỡ, chia sẻ về cách chăm sóc sức khỏe thuận tự nhiên.',
    noi_dung: 'Workshop Sức khỏe Tự nhiên đã được tổ chức tại Pleiku và Đà Nẵng.\n\nĐây là những buổi gặp gỡ để cùng nhau tìm hiểu cách chăm sóc sức khỏe thuận tự nhiên: ăn uống, vận động, nghỉ ngơi và lắng nghe cơ thể mình.' },
];

// Bài thêm sau (mỗi bài có khóa riêng, gieo đúng một lần; Thầy sửa hay xóa trong trang quản trị thì không gieo lại).
// Ảnh dạng '/assets/img/cong-dong/…' là ảnh tĩnh nằm trong site/, không qua bảng anh.
const BAI_THEM = [
  { khoa: 'son-chau-2026-08', loai: 'Phụng sự Tam Bảo', dia_diem: 'Chùa Sơn Châu',
    tieu_de: 'Hành trình phụng sự – Hướng dẫn chăm sóc sức khỏe thuận tự nhiên cho Phật tử tại chùa Sơn Châu (08/2026)',
    anh: ['/assets/img/cong-dong/son-chau-2026-08-poster.webp'],
    tom_tat: 'Tháng 8/2026, tại chùa Sơn Châu, chương trình Hướng dẫn chăm sóc sức khỏe thuận tự nhiên dành cho Phật tử đã diễn ra trong không khí gần gũi, hoan hỷ và đầy ý nghĩa.',
    noi_dung: 'Tháng 8/2026, tại chùa Sơn Châu, chương trình Hướng dẫn chăm sóc sức khỏe thuận tự nhiên dành cho Phật tử đã diễn ra trong không khí gần gũi, hoan hỷ và đầy ý nghĩa.\n\nThông qua những kiến thức nền tảng của Y học cổ truyền, dưỡng sinh, vận động nhẹ nhàng, hơi thở và dinh dưỡng thuận tự nhiên, chương trình giúp quý Phật tử hiểu hơn về cơ thể, biết cách lắng nghe những thay đổi của thân tâm và chủ động chăm sóc sức khỏe mỗi ngày.\n\nĐây không chỉ là hoạt động chia sẻ kiến thức sức khỏe, mà còn là một hành trình gieo duyên lành, lan tỏa tinh thần sống tỉnh thức và biết chăm sóc chính mình.\n\nĐức Nghiêm Trí tin rằng:\n\nChăm sóc sức khỏe không chỉ là tìm cách chữa lành khi thân bệnh, mà còn là học cách hiểu mình, nuôi dưỡng thân tâm và phòng ngừa từ những điều giản dị trong đời sống.\n\nNguyện đem những kiến thức và kinh nghiệm đã học, đã hành trì chia sẻ đến cộng đồng, để mỗi người đều có thêm cơ hội sống khỏe mạnh, an vui và tỉnh thức.\n\nĐức Nghiêm Trí – Sức khỏe tỉnh thức Việt\nHiểu mình · Biết chăm sóc · Sống tỉnh thức.' },
  // An cư Kiết hạ diễn ra trước tháng 8, nên xếp dưới bài Sơn Châu (truoc: đổi id với bài kia một lần).
  { khoa: 'tinh-nghiem-2026', truoc: 'son-chau-2026-08', loai: 'Phụng sự Tam Bảo', dia_diem: 'Chùa Tịnh Nghiêm',
    tieu_de: 'Nhật ký phụng sự – Chăm sóc sức khỏe tự nhiên cho chư Ni mùa An cư Kiết hạ tại chùa Tịnh Nghiêm (2026)',
    anh: ['/assets/img/cong-dong/tinh-nghiem-2026-poster.webp'],
    tom_tat: 'Trong mùa An cư Kiết hạ năm 2026, Đức Nghiêm Trí có duyên lành được đồng hành, chia sẻ kiến thức chăm sóc sức khỏe tự nhiên cùng quý Ni tại chùa Tịnh Nghiêm.',
    noi_dung: "Trong mùa An cư Kiết hạ năm 2026, Đức Nghiêm Trí có duyên lành được đồng hành, chia sẻ kiến thức chăm sóc sức khỏe tự nhiên cùng quý Ni tại chùa Tịnh Nghiêm.\n\nChương trình là dịp để cùng nhau tìm hiểu về cơ thể, phương pháp chăm sóc sức khỏe theo Y học cổ truyền, dưỡng sinh, vận động phù hợp, hơi thở và dinh dưỡng thuận tự nhiên.\n\nĐối với người xuất gia, sức khỏe thân thể cũng là một điều kiện cần thiết để duy trì đời sống tu học, hành trì và phụng sự. Biết chăm sóc thân đúng cách chính là góp phần gìn giữ sức khỏe, nuôi dưỡng sự an ổn và tạo điều kiện thuận lợi cho con đường tu tập lâu dài.\n\nVới Đức Nghiêm Trí, mỗi buổi chia sẻ không đơn thuần là một hoạt động đào tạo kiến thức, mà còn là một cơ hội gieo duyên lành, học hỏi và phụng sự trong tinh thần khiêm cung.\n\nNguyện đem những kiến thức và kinh nghiệm đã học, đã hành chia sẻ đến cộng đồng; góp một phần nhỏ vào hành trình chăm sóc sức khỏe thân tâm cho những người đang ngày đêm gìn giữ và lan tỏa những giá trị tốt đẹp của đời sống tỉnh thức.\n\nMột chút duyên lành – Một chút hiểu biết – Một chút phụng sự.\n\nNguyện hồi hướng tất cả thiện lành đến Tam Bảo, quý Ni và đại chúng. Mong quý vị luôn thân tâm an lạc, đạo nghiệp tinh chuyên.\n\nĐỨC NGHIÊM TRÍ – SỨC KHỎE TỈNH THỨC VIỆT\n\nHiểu mình · Biết chăm sóc · Sống tỉnh thức." },
  // Chùa Viên Quang 10/2026 (Thầy 07/12: Sơn Châu và Viên Quang cũng vào nhóm Phụng sự Tam Bảo).
  { khoa: 'vien-quang-2026-10', loai: 'Phụng sự Tam Bảo', dia_diem: 'Chùa Viên Quang',
    tieu_de: 'Nhật ký phụng sự – Hướng dẫn chăm sóc sức khỏe thuận tự nhiên cho Phật tử tại chùa Viên Quang (10/2026)',
    anh: ['/assets/img/cong-dong/vien-quang-2026-10-poster.webp'],
    tom_tat: 'Tháng 10/2026, Đức Nghiêm Trí có duyên lành được gặp gỡ, chia sẻ và hướng dẫn kiến thức chăm sóc sức khỏe thuận tự nhiên cho quý Phật tử tại chùa Viên Quang.',
    noi_dung: "Tháng 10/2026, Đức Nghiêm Trí có duyên lành được gặp gỡ, chia sẻ và hướng dẫn kiến thức chăm sóc sức khỏe thuận tự nhiên cho quý Phật tử tại chùa Viên Quang.\n\nTrong chương trình, Thầy Nhơn đã chia sẻ những kiến thức và phương pháp chăm sóc sức khỏe dựa trên nền tảng Y học cổ truyền, kết hợp vận động dưỡng sinh, hơi thở và những thực hành tự chăm sóc cơ thể trong đời sống hằng ngày.\n\nKhông chỉ dừng lại ở việc truyền đạt kiến thức, chương trình còn dành thời gian hướng dẫn thực hành, giúp quý Phật tử hiểu hơn về cơ thể, nhận biết những dấu hiệu cần quan tâm và chủ động chăm sóc sức khỏe phù hợp với điều kiện của bản thân.\n\nĐối với Đức Nghiêm Trí, chăm sóc sức khỏe không đơn thuần là tìm cách khắc phục bệnh tật khi đã xuất hiện, mà quan trọng hơn là xây dựng nhận thức đúng, nuôi dưỡng thói quen sống lành mạnh và biết trân trọng thân thể mình.\n\nMột cơ thể được chăm sóc đúng cách sẽ tạo thêm điều kiện thuận lợi để mỗi người học tập, tu dưỡng, hành trì và phụng sự cuộc đời.\n\nMỗi chuyến đi, mỗi buổi chia sẻ tại đạo tràng đều là một cơ hội gieo duyên lành. Người chia sẻ có dịp trao đi những điều mình đã học hỏi và thực hành; người tiếp nhận có thêm kiến thức để tự chăm sóc bản thân và gia đình.\n\nNguyện cho những hạt giống hiểu biết được tiếp tục nuôi dưỡng, để sức khỏe không còn là điều chỉ được quan tâm khi đau bệnh, mà trở thành một phần của đời sống tỉnh thức mỗi ngày.\n\nXin tri ân nhân duyên tại chùa Viên Quang và quý Phật tử đã cùng tham dự, lắng nghe và thực hành.\n\nNguyện đem chút kiến thức nhỏ bé này làm phương tiện phụng sự, góp phần lan tỏa tinh thần chăm sóc sức khỏe tự nhiên đến cộng đồng.\n\nĐỨC NGHIÊM TRÍ – SỨC KHỎE TỈNH THỨC VIỆT\n\nHiểu mình · Biết chăm sóc · Sống tỉnh thức." },
  // Lễ bổ nhiệm Trụ trì chùa Phước Điền (poster ghi khoảng tháng 5/2026), sớm nhất nhóm Tam Bảo nên xếp dưới cùng.
  { khoa: 'phuoc-dien-2026', truoc: ['tinh-nghiem-2026', 'son-chau-2026-08', 'vien-quang-2026-10'], loai: 'Phụng sự Tam Bảo',
    dia_diem: 'Chùa Phước Điền · TP. Quảng Ngãi',
    tieu_de: 'Một nhân duyên phụng sự tại Chùa Phước Điền – TP. Quảng Ngãi',
    anh: ['/assets/img/cong-dong/phuoc-dien-2026-poster.webp'],
    tom_tat: 'Nhân dịp Lễ công bố và trao quyết định bổ nhiệm Trụ trì chùa Phước Điền năm 2026, Đức Nghiêm Trí có duyên đồng hành cùng Ban Tổ chức trong công tác hỗ trợ nhân sự y tế.',
    noi_dung: "Nhân dịp Lễ công bố và trao quyết định bổ nhiệm Trụ trì chùa Phước Điền năm 2026, Đức Nghiêm Trí có duyên đồng hành cùng Ban Tổ chức trong công tác hỗ trợ nhân sự y tế, góp phần bảo đảm an toàn sức khỏe cho đại chúng trong suốt thời gian diễn ra buổi lễ.\n\nMột việc làm nhỏ, một tấm lòng phụng sự. Nguyện góp chút sức mình trong tinh thần trách nhiệm, khiêm cung và thành kính hướng về Tam Bảo.\n\nPhụng sự bằng tâm chân thành – Trao đi bằng sự tận tâm." },
  // Lớp Yoga phục hồi cộng đồng tại Quảng Ngãi (Thầy gửi 08/12/2026): nhật ký hoạt động, poster đã đổi logo + sửa chữ.
  { khoa: 'yoga-phuc-hoi-qng', loai: 'Học tập', dia_diem: 'Quảng Ngãi',
    tieu_de: 'Lớp Yoga phục hồi cộng đồng tại Quảng Ngãi – Hành trình chăm sóc sức khỏe từ những điều giản dị',
    anh: ['/assets/img/cong-dong/yoga-phuc-hoi-2026-poster.webp'],
    tom_tat: 'Yoga phục hồi cộng đồng tại Quảng Ngãi là hoạt động hướng đến việc lan tỏa tinh thần chăm sóc sức khỏe chủ động thông qua vận động phù hợp, điều hòa hơi thở và nuôi dưỡng sự an yên trong thân tâm.',
    noi_dung: "Yoga phục hồi cộng đồng tại Quảng Ngãi là hoạt động hướng đến việc lan tỏa tinh thần chăm sóc sức khỏe chủ động thông qua vận động phù hợp, điều hòa hơi thở và nuôi dưỡng sự an yên trong thân tâm.\n\nTại không gian tập luyện, mỗi người đến với Yoga bằng một thể trạng, một độ tuổi và một câu chuyện sức khỏe khác nhau. Có người mong muốn cải thiện sự linh hoạt, có người cần thư giãn sau những ngày làm việc căng thẳng, cũng có người đơn giản muốn dành thời gian quan tâm và chăm sóc chính mình.\n\nĐiểm chung của tất cả là mong muốn sống khỏe hơn, hiểu cơ thể mình hơn và duy trì một lối sống tích cực.\n\n1. Yoga phục hồi – Không phải để chinh phục tư thế, mà để hiểu cơ thể\n\nTrong lớp học Yoga phục hồi cộng đồng, chúng tôi không đặt nặng việc thực hiện những tư thế khó hay chạy theo hình thức bên ngoài.\n\nĐiều được quan tâm là khả năng vận động phù hợp với từng người.\n\nThông qua những bài tập được điều chỉnh theo thể trạng, học viên từng bước làm quen với:\n\n* Các động tác vận động nhẹ nhàng, hỗ trợ duy trì sự linh hoạt của cơ thể.\n* Những bài tập kéo giãn phù hợp với khả năng vận động.\n* Thực hành hơi thở có ý thức.\n* Các tư thế thư giãn và phục hồi.\n* Nhận biết giới hạn cơ thể, tránh tập luyện quá sức.\n\nYoga phục hồi không phải là cuộc thi về độ dẻo dai. Một người mới bắt đầu, một người trung niên hay người lớn tuổi đều có thể tìm thấy cách vận động phù hợp nếu được hướng dẫn và điều chỉnh đúng mức.\n\n2. Giá trị của Yoga trong chăm sóc sức khỏe cộng đồng\n\nCuộc sống hiện đại khiến nhiều người phải ngồi lâu, ít vận động, chịu áp lực công việc và thường xuyên căng thẳng.\n\nNhững thói quen này có thể ảnh hưởng đến sức khỏe thể chất, tinh thần và chất lượng cuộc sống.\n\nViệc duy trì tập luyện Yoga phù hợp có thể góp phần:\n\nChăm sóc hệ cơ xương khớp: Duy trì biên độ vận động, tăng cường sự linh hoạt và khả năng kiểm soát cơ thể.\n\nĐiều hòa hơi thở: Hình thành thói quen quan sát và điều chỉnh nhịp thở, hỗ trợ thư giãn.\n\nNuôi dưỡng sức khỏe tinh thần: Tạo khoảng thời gian tạm dừng, giảm áp lực và kết nối với chính mình.\n\nDuy trì vận động chủ động: Khuyến khích mỗi người hình thành thói quen tập luyện đều đặn, phù hợp với tuổi tác và thể trạng.\n\nĐiều quan trọng không nằm ở việc tập được bao nhiêu tư thế, mà là mỗi người có thể duy trì việc chăm sóc sức khỏe một cách an toàn và bền vững.\n\n3. Một không gian tập luyện – Nhiều hành trình sức khỏe\n\nNhìn những học viên cùng nhau trải thảm, thực hành từng động tác và lắng nghe hơi thở, chúng tôi nhận ra rằng giá trị của một lớp Yoga cộng đồng không chỉ nằm trong những giờ tập luyện.\n\nĐó còn là sự kết nối giữa con người với con người.\n\nNgười tập trước hướng dẫn người mới. Người khỏe hơn biết quan tâm đến người cần hỗ trợ. Mỗi người có một tốc độ riêng nhưng cùng gặp nhau ở tinh thần học hỏi và chăm sóc sức khỏe.\n\nKhông cần phải hoàn hảo mới bắt đầu tập Yoga.\n\nChỉ cần có sự kiên trì, lắng nghe và tôn trọng cơ thể, mỗi ngày đều có thể là một bước tiến nhỏ trên hành trình sống khỏe.\n\n4. Tinh thần phụng sự sức khỏe cộng đồng\n\nVới Đức Nghiêm Trí – Sức khỏe Tỉnh thức Việt, hoạt động Yoga cộng đồng không đơn thuần là tổ chức một lớp học vận động.\n\nĐây còn là một phần trong hành trình lan tỏa kiến thức và thực hành chăm sóc sức khỏe tự nhiên đến cộng đồng.\n\nChúng tôi mong muốn mỗi người không chỉ biết tìm kiếm sự chăm sóc khi cơ thể xuất hiện vấn đề, mà còn chủ động học cách chăm sóc bản thân từ những việc giản dị:\n\n* Biết vận động đúng với khả năng.\n* Biết điều hòa hơi thở.\n* Biết nghỉ ngơi và phục hồi.\n* Biết ăn uống cân bằng.\n* Biết lắng nghe những tín hiệu của cơ thể.\n\nSức khỏe không phải là điều có thể xây dựng trong một ngày. Đó là kết quả của những lựa chọn đúng đắn được duy trì mỗi ngày.\n\n5. Tiếp tục lan tỏa hành trình Yoga phục hồi tại Quảng Ngãi\n\nMỗi lớp học được duy trì là thêm một cơ hội để mọi người gặp gỡ, học hỏi và cùng nhau xây dựng thói quen sống lành mạnh.\n\nĐức Nghiêm Trí trân trọng sự tham gia, tinh thần học tập và những đóng góp của tất cả học viên trong hành trình này.\n\nMong rằng từ những tấm thảm Yoga nhỏ bé, tinh thần chăm sóc sức khỏe chủ động sẽ tiếp tục được lan tỏa đến nhiều gia đình và cộng đồng.\n\nYoga không chỉ là vận động. Đó còn là hành trình lắng nghe, chăm sóc và hiểu chính mình.\n\n⸻\n\nĐỨC NGHIÊM TRÍ – SỨC KHỎE TỈNH THỨC VIỆT\n\nHiểu mình · Biết chăm sóc · Sống tỉnh thức.\n\nMột hành trình phụng sự bắt đầu từ những điều giản dị, để mỗi người biết tự chăm sóc thân tâm và sống khỏe mạnh, an lành hơn mỗi ngày." },
  // Workshop Thiền Chuông Cộng Đồng 12/04/2026 (Thầy gửi 08/12/2026): sớm hơn lớp Yoga phục hồi nên xếp dưới.
  { khoa: 'thien-chuong-2026-04', truoc: ['yoga-phuc-hoi-qng'], loai: 'Workshop', dia_diem: 'Quảng Ngãi',
    tieu_de: 'Workshop Thiền Chuông Cộng Đồng tại Quảng Ngãi – Kết nối âm thanh, nuôi dưỡng sự an yên',
    anh: ['/assets/img/cong-dong/thien-chuong-2026-04-poster.webp'],
    tom_tat: 'Ngày 12/04/2026, CLB Yoga Trị liệu Quảng Ngãi đã tổ chức chương trình Workshop Thiền Chuông Cộng Đồng, với sự đồng hành và hướng dẫn của Cô Phượng, Cô Nhạn – chuyên gia thiền chuông đến từ Trường Quốc tế Yoga và Thiền Greenlife, Đà Nẵng.',
    noi_dung: "Một hành trình lắng nghe – Một khoảng lặng trở về – Một nhịp kết nối cộng đồng.\n\nNgày 12/04/2026, CLB Yoga Trị liệu Quảng Ngãi đã tổ chức chương trình Workshop Thiền Chuông Cộng Đồng, với sự đồng hành và hướng dẫn của Cô Phượng, Cô Nhạn – chuyên gia thiền chuông đến từ Trường Quốc tế Yoga và Thiền Greenlife, Đà Nẵng.\n\nChương trình diễn ra từ 08h00 đến 11h30, mang đến cho các thành viên một không gian trải nghiệm, giao lưu và thực hành thư giãn thông qua âm thanh chuông, sự tĩnh lặng và khả năng lắng nghe chính mình.\n\nĐây không chỉ là một hoạt động giao lưu chuyên môn giữa những người thực hành Yoga và thiền, mà còn là dịp để cộng đồng cùng mở rộng hiểu biết về những phương pháp chăm sóc sức khỏe tinh thần và nuôi dưỡng đời sống nội tâm.\n\n1. Kết nối cộng đồng Yoga và nghệ thuật thiền chuông\n\nTrong hành trình thực hành Yoga, chúng ta thường dành nhiều thời gian để quan tâm đến cơ thể thông qua tư thế, vận động và hơi thở.\n\nTuy nhiên, bên cạnh sự chăm sóc thể chất, khả năng thư giãn, lắng nghe và nhận biết trạng thái tinh thần cũng là một phương diện đáng quan tâm.\n\nWorkshop Thiền Chuông Cộng Đồng được tổ chức với mong muốn mở rộng trải nghiệm thực hành, giúp các thành viên tiếp cận nghệ thuật sử dụng âm thanh chuông trong thư giãn và thiền định.\n\nSự hiện diện của Cô Phượng và Cô Nhạn đã tạo nên cầu nối giao lưu giữa CLB Yoga Trị liệu Quảng Ngãi và Trường Quốc tế Yoga và Thiền Greenlife – Đà Nẵng.\n\n2. Thiền chuông – Nghệ thuật lắng nghe và trở về hiện tại\n\nThiền chuông là một hình thức thực hành sử dụng âm thanh làm đối tượng để hướng sự chú ý về hiện tại.\n\nKhi tiếng chuông ngân lên, người thực hành có thể nhẹ nhàng quan sát âm thanh, cảm nhận sự thay đổi của nó và nhận biết trạng thái thân tâm của chính mình.\n\nKhông cần cố gắng kiểm soát suy nghĩ, không cần tìm kiếm một trạng thái đặc biệt.\n\nChỉ đơn giản là lắng nghe, nhận biết hơi thở và cho phép bản thân có một khoảng thời gian nghỉ ngơi giữa những bộn bề của cuộc sống.\n\nThông qua trải nghiệm thiền chuông, mỗi người có cơ hội:\n\n* Thực hành lắng nghe âm thanh một cách có ý thức.\n* Dành thời gian thư giãn và quan sát hơi thở.\n* Nuôi dưỡng khả năng chú tâm vào hiện tại.\n* Nhận biết cảm xúc và trạng thái cơ thể.\n* Tạo khoảng lặng để nghỉ ngơi sau những áp lực thường ngày.\n\nÂm thanh chuông có thể hỗ trợ trải nghiệm thư giãn và thiền định, nhưng không thay thế các phương pháp điều trị y tế hoặc bảo đảm hiệu quả điều trị bệnh lý.\n\n3. Yoga và thiền chuông – Sự kết nối trong chăm sóc thân tâm\n\nYoga và thiền chuông có những cách tiếp cận khác nhau nhưng có thể bổ trợ cho nhau trong quá trình thực hành chăm sóc sức khỏe.\n\nNếu Yoga giúp chúng ta nhận biết cơ thể qua vận động, tư thế và hơi thở, thì thiền chuông mở ra một không gian để thực hành lắng nghe, quan sát và chú tâm.\n\nSự kết hợp này gợi mở một cách tiếp cận chăm sóc sức khỏe toàn diện hơn:\n\nThân: Duy trì vận động phù hợp, thư giãn và chăm sóc cơ thể.\n\nHơi thở: Học cách nhận biết nhịp thở và nuôi dưỡng sự thư thái.\n\nTâm: Thực hành quan sát, lắng nghe và nhận biết những diễn biến nội tâm.\n\nTrí: Phát triển sự hiểu biết về bản thân thông qua trải nghiệm thực hành.\n\nĐây cũng là tinh thần mà Đức Nghiêm Trí hướng đến trong hành trình lan tỏa Sức khỏe Tỉnh thức Việt.\n\n4. Những khoảnh khắc đẹp trong Workshop Thiền Chuông cộng đồng\n\nĐiều đáng quý của chương trình không chỉ nằm ở những trải nghiệm âm thanh mà còn ở sự hiện diện và kết nối của các thành viên.\n\nNhững tấm thảm Yoga, những chiếc chuông, những gương mặt thân quen và những nụ cười sau buổi thực hành đã tạo nên một không gian cộng đồng gần gũi.\n\nMỗi người đến với chương trình bằng một mong muốn riêng, nhưng cùng gặp nhau trong tinh thần học hỏi, chia sẻ và chăm sóc thân tâm.\n\nMột buổi workshop có thể khép lại, nhưng những điều mỗi người nhận ra và thực hành được hoàn toàn có thể tiếp tục trong đời sống hằng ngày.\n\n5. Tri ân sự đồng hành và lan tỏa giá trị cộng đồng\n\nCLB Yoga Trị liệu Quảng Ngãi trân trọng gửi lời cảm ơn đến:\n\n* Cô Phượng và Cô Nhạn – chuyên gia thiền chuông.\n* Trường Quốc tế Yoga và Thiền Greenlife – Đà Nẵng.\n* Các thành viên CLB Yoga Trị liệu Quảng Ngãi đã nhiệt tình tham gia và kết nối.\n\nSự đồng hành của quý cô cùng tinh thần học hỏi của các thành viên đã góp phần tạo nên một hoạt động cộng đồng ý nghĩa.\n\nChúng tôi tin rằng sức khỏe không chỉ được nuôi dưỡng bằng vận động hay dinh dưỡng, mà còn cần sự quan tâm đến hơi thở, cảm xúc và đời sống tinh thần.\n\nNhững hoạt động giao lưu, trải nghiệm và thực hành như thế này sẽ tiếp tục được khuyến khích, góp phần xây dựng một cộng đồng biết yêu thương, biết chăm sóc và biết sống tỉnh thức.\n\n⸻\n\nLời kết – Trở về với sự tĩnh lặng\n\nCó những điều không cần tìm kiếm ở đâu xa.\n\nĐôi khi, chỉ cần dừng lại một chút, lắng nghe một tiếng chuông, nhận biết một hơi thở và cảm nhận sự hiện diện của chính mình.\n\nTiếng chuông rồi sẽ tan vào không gian, nhưng khả năng lắng nghe và sự tỉnh thức có thể tiếp tục được nuôi dưỡng trong từng khoảnh khắc của cuộc sống.\n\nHiểu mình · Biết chăm sóc · Sống tỉnh thức.\n\nĐỨC NGHIÊM TRÍ – SỨC KHỎE TỈNH THỨC VIỆT\n\nKết nối cộng đồng – Lan tỏa tri thức – Phụng sự sức khỏe tự nhiên Việt Nam." },
  // Chiêu sinh lớp KTV chăm sóc sức khỏe theo YHCT tại Quảng Ngãi (Thầy gửi 08/12/2026): thông báo ghim, mở đăng ký tham gia.
  // Nguyên văn Thầy, bỏ biểu tượng cảm xúc + hashtag; thêm một câu lưu ý góc nhìn văn hóa · tâm linh. Poster đã đổi logo + chữ mềm.
  { khoa: 'chieu-sinh-ktv-xoa-bop-qng-2026', loai: 'Thông báo', ghim: 1, dang_ky: 1, dia_diem: '5/5/3 Lê Lợi, P. Cẩm Thành, tỉnh Quảng Ngãi',
    tieu_de: 'Chiêu sinh lớp học Xoa bóp bấm huyệt – Massage trị liệu theo Y học cổ truyền tại Quảng Ngãi',
    anh: ['/assets/img/cong-dong/ktv-xoa-bop-2026-chieu-sinh.webp'],
    tom_tat: 'Học để biết chăm sóc – Học để biết phụng sự. Lớp đào tạo thực hành Chăm sóc sức khỏe theo Y học cổ truyền tại 5/5/3 Lê Lợi, Quảng Ngãi: 1–3 tháng, lịch linh hoạt, số lượng giới hạn. Đăng ký: 0915 472 315.',
    noi_dung: "HỌC ĐỂ BIẾT CHĂM SÓC – HỌC ĐỂ BIẾT PHỤNG SỰ\n\nBạn muốn biết cách chăm sóc sức khỏe cho cha mẹ, người thân khi đau nhức, mỏi cổ vai gáy, đau lưng, căng cơ?\n\nBạn muốn học xoa bóp bấm huyệt, massage theo Y học cổ truyền để tự chăm sóc bản thân và gia đình?\n\nHay bạn đang tìm một khóa học thực hành về chăm sóc sức khỏe tự nhiên tại Quảng Ngãi?\n\nTHẦY NHƠN CHIÊU SINH LỚP ĐÀO TẠO THỰC HÀNH CHĂM SÓC SỨC KHỎE THEO Y HỌC CỔ TRUYỀN\n\n1. NỘI DUNG ĐÀO TẠO\n\n* Nhận diện thể trạng, quan sát biểu hiện và dấu hiệu sức khỏe thường gặp.\n* Kỹ thuật xoa bóp, massage thư giãn.\n* Bấm huyệt và chăm sóc theo hệ thống kinh lạc YHCT.\n* Kỹ thuật thư giãn cơ, hỗ trợ cân bằng vận động.\n* Phương pháp dưỡng sinh và chăm sóc thân tâm.\n* Thực hành truyền năng lượng theo định hướng tâm pháp.\n* Hướng dẫn ăn uống, vận động, hít thở và chăm sóc sức khỏe chủ động.\n\n2. GIÁ TRỊ BẠN NHẬN ĐƯỢC\n\n* Học trực tiếp tại phòng chăm sóc của Thầy Nhơn.\n* Được cầm tay chỉ việc, hướng dẫn từng kỹ thuật.\n* Thực hành trực tiếp dưới sự giám sát.\n* Tặng trọn bộ tài liệu học tập.\n* Hướng dẫn ứng dụng chăm sóc bản thân và gia đình.\n* Rèn luyện kỹ năng để có thể tham gia công việc chăm sóc sức khỏe phù hợp với năng lực và điều kiện pháp lý.\n\n3. THÔNG TIN KHÓA HỌC\n\n* Địa điểm: 5/5/3 Lê Lợi, Phường Cẩm Thành, tỉnh Quảng Ngãi.\n* Thời gian đào tạo: 1–3 tháng tùy năng lực học viên.\n* Lịch học: Linh hoạt theo thời gian cá nhân.\n* Số lượng: Giới hạn để đảm bảo chất lượng kèm cặp.\n* Giảng dạy trực tiếp: Thầy Nhơn – Y sĩ Y học cổ truyền.\n\nĐĂNG KÝ: 0915 472 315\n\nPhần thực hành năng lượng thuộc góc nhìn văn hóa · tâm linh, hỗ trợ thư giãn, không thay thế điều trị. Khóa học không thay thế chẩn đoán và điều trị y khoa.\n\nLỜI NHẮN TỪ THẦY NHƠN\n\nMột người biết chăm sóc sức khỏe cho chính mình sẽ có thêm khả năng chăm sóc những người thân yêu.\n\nMột đôi bàn tay được rèn luyện đúng cách có thể trở thành phương tiện mang lại sự thư giãn, nâng đỡ và sẻ chia.\n\nHọc chăm sóc sức khỏe không chỉ là học vài động tác xoa bóp hay bấm huyệt, mà còn là học cách hiểu cơ thể, biết quan sát, biết lắng nghe và tôn trọng giới hạn của mỗi người.\n\nThầy Nhơn mong muốn truyền lại những kiến thức và kỹ năng thực hành đã tích lũy, để ngày càng có thêm nhiều người biết chăm sóc sức khỏe chủ động, an toàn và có trách nhiệm.\n\nHọc một kỹ năng – Trao một giá trị – Gieo một duyên lành.\n\nĐỨC NGHIÊM TRÍ – SỨC KHỎE TỈNH THỨC VIỆT." },
  // Nhật ký đào tạo K12 KTV chăm sóc sức khỏe xoa bóp ấn huyệt, Quảng Ngãi, khai giảng 03/2026 (Thầy gửi 08/12/2026).
  // Phần trên dòng "[Đọc toàn văn]" là tóm lược: hai sơ đồ (6 nội dung đào tạo, 4 hướng đồng hành), lời rút từ bài của Thầy.
  // Phần dưới là nguyên văn Thầy (Nhật ký giữ chữ "Thầy Nhơn"). Không ghi ngày cụ thể vì bài chỉ ghi tháng.
  { khoa: 'ktv-k12-qng-2026', loai: 'Học tập', dia_diem: 'Quảng Ngãi',
    tieu_de: 'Nhật ký đào tạo K12 – Kỹ thuật viên Chăm sóc sức khỏe Xoa bóp Ấn huyệt tại Quảng Ngãi (2026)',
    anh: ['/assets/img/cong-dong/ktv-k12-2026-poster.webp'],
    tom_tat: 'Tháng 03/2026, tại Quảng Ngãi, khóa đào tạo Kỹ thuật viên Chăm sóc sức khỏe Xoa bóp Ấn huyệt K12 khai giảng với học viên đến từ nhiều ngành nghề, chung một tình yêu dành cho chăm sóc sức khỏe tự nhiên.',
    noi_dung: "> Gặp nhau bởi nhân duyên – Học tập bằng tâm huyết – Đồng hành trên con đường Y đạo và phụng sự.\n\nTháng 03/2026, tại Quảng Ngãi, khóa đào tạo Kỹ thuật viên Chăm sóc sức khỏe Xoa bóp Ấn huyệt K12 chính thức khai giảng với sự tham gia của những học viên đến từ nhiều ngành nghề và lĩnh vực khác nhau.\n\n## Sáu nội dung đào tạo\n\n* Kiến thức cơ thể: Cấu trúc cơ thể, hệ cơ xương khớp.\n* Kỹ thuật xoa bóp: Xoa, xát, day, miết, bóp.\n* Kiến thức huyệt vị: Huyệt vị cơ bản theo Y học cổ truyền.\n* Chăm sóc cơ xương khớp: Hỗ trợ thư giãn, giảm căng cơ.\n* Thực hành kỹ thuật: Thao tác, lực tay, tư thế, quy trình.\n* An toàn trong chăm sóc: Giới hạn kỹ thuật, chống chỉ định, chuyển cơ sở y tế.\n\n## Bốn hướng đồng hành\n\n* Về chuyên môn: Không ngừng học hỏi, hoàn thiện kỹ năng.\n* Về Tam Bảo: Gieo duyên lành, nuôi dưỡng tâm biết ơn.\n* Về thiện sự: Chăm sóc sức khỏe cộng đồng trong phạm vi chuyên môn.\n* Về đời sống: Chăm sóc bản thân, gia đình, lan tỏa lối sống lành mạnh.\n\n> Học để hiểu – Hành để trưởng thành – Phụng sự để lan tỏa giá trị.\n\nKhóa học: [Xoa bóp bấm huyệt – Massage trị liệu YHCT tại Quảng Ngãi](/hoc-vien/xoa-bop-bam-huyet/)\n\n[Đọc toàn văn]\n\nGặp nhau bởi nhân duyên – Học tập bằng tâm huyết – Đồng hành trên con đường Y đạo và phụng sự.\n\nTháng 03/2026, tại Quảng Ngãi, khóa đào tạo Kỹ thuật viên Chăm sóc sức khỏe Xoa bóp Ấn huyệt K12 chính thức khai giảng với sự tham gia của những học viên đến từ nhiều ngành nghề và lĩnh vực khác nhau.\n\nMỗi người một công việc, một hành trình riêng, nhưng có chung một điểm gặp gỡ: tình yêu dành cho chăm sóc sức khỏe tự nhiên, mong muốn hiểu biết cơ thể và khát vọng được học tập, thực hành những phương pháp chăm sóc sức khỏe thuận tự nhiên.\n\nĐặc biệt, bên cạnh mục tiêu nâng cao kiến thức và kỹ năng chuyên môn, nhiều học viên còn có mong muốn được đồng hành cùng Thầy Nhơn trên hành trình phát triển Y đạo, gieo duyên Tam Bảo và tham gia những hoạt động thiện sự vì cộng đồng.\n\n1. Khi những người khác ngành nghề gặp nhau bởi tình yêu sức khỏe tự nhiên\n\nKhông phải tất cả học viên đều xuất phát từ ngành y hay có nền tảng chuyên môn chăm sóc sức khỏe.\n\nCó người đến từ lĩnh vực kinh doanh, có người làm công việc văn phòng, có người đã quan tâm đến Yoga, dưỡng sinh và chăm sóc sức khỏe gia đình từ lâu.\n\nĐiểm chung của các học viên K12 không nằm ở nghề nghiệp trước đây, mà ở tinh thần ham học hỏi, mong muốn hiểu cơ thể và tìm kiếm một phương pháp sống có ích hơn cho bản thân, gia đình và cộng đồng.\n\nĐó cũng là điều tạo nên nét riêng của lớp học: không chỉ là một môi trường đào tạo kỹ năng, mà còn là nơi những người cùng chí hướng gặp gỡ, chia sẻ và trưởng thành.\n\n2. Nội dung đào tạo: Từ kiến thức cơ thể đến kỹ năng thực hành\n\nChương trình KTV Chăm sóc sức khỏe Xoa bóp Ấn huyệt được định hướng theo phương pháp học đi đôi với thực hành.\n\nNhững nội dung trọng tâm gồm:\n\n* Kiến thức cơ thể: Nhận biết cấu trúc cơ thể, hệ cơ xương khớp và những nguyên tắc cơ bản trong chăm sóc sức khỏe.\n* Kỹ thuật xoa bóp: Học các thao tác xoa, xát, day, miết, bóp và những kỹ thuật chăm sóc cơ thể phù hợp.\n* Kiến thức huyệt vị: Nhận biết và ứng dụng một số huyệt vị cơ bản theo định hướng Y học cổ truyền.\n* Chăm sóc cơ xương khớp: Tiếp cận các phương pháp hỗ trợ thư giãn, giảm căng cơ và cải thiện sự thoải mái trong vận động.\n* Thực hành kỹ thuật: Rèn luyện thao tác, lực tay, tư thế và quy trình thực hành dưới sự hướng dẫn trực tiếp.\n* An toàn trong chăm sóc: Nhận biết giới hạn kỹ thuật, chống chỉ định và những tình huống cần chuyển người được chăm sóc đến cơ sở y tế.\n\nMục tiêu không phải học thật nhiều kỹ thuật trong thời gian ngắn, mà là hiểu nguyên lý, thực hành đúng và hình thành thái độ có trách nhiệm khi chăm sóc người khác.\n\n3. Học nghề không chỉ để làm nghề – mà còn để biết phụng sự\n\nMột trong những giá trị mà Thầy Nhơn mong muốn trao truyền trong quá trình đào tạo là tinh thần học nghề gắn với đạo đức và trách nhiệm.\n\nKiến thức chuyên môn giúp mỗi người có năng lực chăm sóc sức khỏe tốt hơn. Nhưng thái độ, sự khiêm cung và lòng tôn trọng người được chăm sóc mới là những yếu tố cần được nuôi dưỡng lâu dài.\n\nVới định hướng Y đạo, hành trình học tập không chỉ dừng lại ở việc phát triển kỹ năng nghề nghiệp, mà còn mở ra những nhân duyên tốt đẹp:\n\nVề chuyên môn: Không ngừng học hỏi, thực hành, hoàn thiện kỹ năng và nâng cao hiểu biết về chăm sóc sức khỏe tự nhiên.\n\nVề Tam Bảo: Có cơ hội gieo duyên lành, học cách sống thiện, nuôi dưỡng tâm biết ơn và tinh thần hướng thiện.\n\nVề thiện sự: Cùng tham gia những hoạt động chăm sóc sức khỏe cộng đồng, hỗ trợ những hoàn cảnh cần giúp đỡ trong khả năng và phạm vi chuyên môn của mình.\n\nVề đời sống: Biết chăm sóc bản thân, gia đình và lan tỏa những giá trị sống lành mạnh đến những người xung quanh.\n\nĐây là định hướng đồng hành mà Thầy Nhơn mong muốn xây dựng: mỗi người phát triển năng lực của mình, đồng thời biết sử dụng những điều đã học để tạo ra giá trị tốt đẹp cho cuộc sống.\n\n4. K12 – Một lớp học, nhiều nhân duyên và một hướng đi chung\n\nNhìn lại những buổi học đầu tiên, điều đáng quý không chỉ là những kiến thức được ghi chép hay những kỹ thuật được thực hành.\n\nĐó còn là hình ảnh những con người đến từ nhiều hoàn cảnh khác nhau, cùng ngồi lại bên nhau, cùng học, cùng sửa từng thao tác và cùng chia sẻ những trải nghiệm trong hành trình chăm sóc sức khỏe.\n\nThầy Nhơn tin rằng, một người học nghề nghiêm túc hôm nay có thể trở thành người mang lại giá trị cho gia đình và cộng đồng ngày mai.\n\nKhông cần tất cả mọi người phải đi cùng một con đường nghề nghiệp. Điều quan trọng là mỗi người hiểu đúng khả năng của mình, học tập có trách nhiệm và biết đem những điều tốt đẹp đã tiếp nhận để phụng sự cuộc sống.\n\n5. Lời tri ân và định hướng tiếp nối\n\nXin tri ân tất cả học viên đã tin tưởng, dành thời gian và tâm huyết để tham gia khóa đào tạo KTV Chăm sóc sức khỏe Xoa bóp Ấn huyệt K12 tại Quảng Ngãi.\n\nCảm ơn những nhân duyên đã đưa mọi người đến với nhau trong một môi trường học tập và thực hành.\n\nHành trình Y đạo là hành trình dài, đòi hỏi sự học hỏi không ngừng, sự rèn luyện nghiêm túc và tinh thần phụng sự chân thành.\n\nNguyện cho mỗi học viên sau khóa học không chỉ có thêm kiến thức và kỹ năng, mà còn biết trân trọng sức khỏe, sống thiện lành và lan tỏa những giá trị hữu ích đến cộng đồng.\n\nHọc để hiểu – Hành để trưởng thành – Phụng sự để lan tỏa giá trị.\n\nĐức Nghiêm Trí – Sức khỏe Tỉnh thức Việt\n\nHiểu mình · Biết chăm sóc · Sống tỉnh thức." },
  // Nhật ký hành trình núi Bà Đen 18/12/2026 (Thầy gửi 19/12): 7 bài, mỗi bài một địa điểm. Gieo từ bài 7 về bài 1
  // để bài 1 có id lớn nhất, đứng đầu nhật ký (cùng ngày thì xếp id giảm dần).
  {"khoa": "nui-ba-den-2026-12-dinh-nui", "loai": "Tu tập", "ngay": "2026-12-18", "dia_diem": "Núi Bà Đen · Tây Ninh", "tieu_de": "Nhật ký núi Bà Đen (7/7) – Khép lại một ngày an lạc trên đỉnh núi Bà Đen", "anh": ["/assets/img/cong-dong/nui-ba-den-2026-12-hoang-hon.webp"], "tom_tat": "Lần đầu tiên trong đời về núi Bà Đen, một ngày đi qua nhiều nơi, nơi nào cũng để lại một bài học. Con chỉ có hai chữ: biết ơn.", "noi_dung": "Ngày đầu tiên của con ở núi Bà Đen khép lại trên đỉnh núi.\n\nHoàng hôn xuống chậm, mây trôi nhẹ. Nhìn xuống đồng bằng phía dưới, con thấy lòng mình cũng rộng ra. Một ngày đi qua nhiều nơi, nơi nào cũng để lại một điều để mang về: ngồi yên, lắng nghe, mỉm cười, sống giữa đời mà vẫn tỉnh thức, và giữ lời nguyện như giữ một ngọn đèn.\n\nCon ấn tượng với không khí an lành và hạ tầng trang nghiêm, sạch đẹp, có tổ chức. Người hành hương được đón tiếp chu đáo, có không gian để thật sự tu tập.\n\nLần đầu tiên trong đời đến đây, con chỉ có hai chữ: biết ơn. Biết ơn Tam Bảo. Biết ơn Thầy Nhuận Hiếu và đạo tràng Sen Nguyện. Biết ơn hơn 120 Phật tử ba miền Hà Nội, Đà Nẵng, Quảng Ngãi đã cùng đồng niệm Âm Nguyện. Và biết ơn những ai đã góp công dựng nên chốn này.\n\n> Đi xa để trở về. Lên núi để thấy lòng mình rộng hơn.\n\nPhật tử Đức Nghiêm Trí"},
  {"khoa": "nui-ba-den-2026-12-hoa-dang", "loai": "Tu tập", "ngay": "2026-12-18", "dia_diem": "Núi Bà Đen · Tây Ninh", "tieu_de": "Nhật ký núi Bà Đen (6/7) – Thả hoa đăng dưới chân Mẹ Quan Thế Âm", "anh": ["/assets/img/cong-dong/nui-ba-den-2026-12-quan-am-dem.webp"], "tom_tat": "Khi màn đêm buông, đạo tràng thả hoa đăng dưới chân Mẹ Quan Thế Âm. Ngọn đèn Thầy Nhuận Hiếu tặng từ sáng nay đã được dâng lên đúng nơi đã nguyện.", "noi_dung": "Khi màn đêm buông xuống, tôn tượng Mẹ Quan Thế Âm sáng lên giữa trời tối. Đạo tràng cùng nhau thả hoa đăng dưới chân Mẹ.\n\nCon mang theo ngọn đèn Thầy Nhuận Hiếu tặng từ buổi sáng ở sân bay. Suốt cả ngày, con giữ nó như giữ một lời hứa. Giờ đây, ngọn đèn được dâng lên đúng nơi đã nguyện.\n\nNhìn những đốm sáng nhỏ lung linh, con nghĩ đến mẹ của mình, đến những người mẹ đã hy sinh thầm lặng cho con. Con nguyện cho cha mẹ, gia đình, thầy bạn và tất cả những ai có duyên với con được bình an, khỏe mạnh.\n\nMột ngọn đèn nhỏ không xua hết bóng tối. Nhưng mỗi người thắp một ngọn, thì đêm sẽ ấm hơn.\n\n> Mỗi ngọn đèn là một lời nguyện. Mỗi lời nguyện lành là một ánh sáng cho đời.\n\nPhật tử Đức Nghiêm Trí"},
  {"khoa": "nui-ba-den-2026-12-tran-nhan-tong", "loai": "Tu tập", "ngay": "2026-12-18", "dia_diem": "Núi Bà Đen · Tây Ninh", "tieu_de": "Nhật ký núi Bà Đen (5/7) – Lễ nguyện trước Phật hoàng Trần Nhân Tông", "anh": [], "tom_tat": "Đạo tràng làm lễ nguyện trước tôn tượng Phật hoàng Trần Nhân Tông. Con nguyện học theo tinh thần tu tập ngay giữa đời sống hằng ngày.", "noi_dung": "Giữa hành trình, đạo tràng dừng lại làm lễ nguyện trước tôn tượng Phật hoàng Trần Nhân Tông.\n\nVới người Phật tử Việt, Ngài là hình ảnh rất gần gũi: một vị vua giữ nước, rồi buông bỏ ngai vàng để xuất gia, lập nên Thiền phái Trúc Lâm. Đạo Phật của Ngài là đạo Phật sống giữa đời, gắn với quê hương và con người Việt.\n\nCon chắp tay, nguyện học theo tinh thần ấy: tu tập ngay trong công việc hằng ngày. Mỗi lần đặt tay chăm sóc một người, mỗi buổi đứng lớp, đều là một lần thực hành.\n\nCon cũng nguyện gìn giữ và lan tỏa những hiểu biết chăm sóc sức khỏe của cha ông, để nhiều người biết tự chăm sóc mình hơn.\n\n> Tu không phải rời bỏ cuộc đời, mà là sống trọn vẹn và tỉnh thức giữa cuộc đời.\n\nPhật tử Đức Nghiêm Trí"},
  {"khoa": "nui-ba-den-2026-12-di-lac", "loai": "Tu tập", "ngay": "2026-12-18", "dia_diem": "Núi Bà Đen · Tây Ninh", "tieu_de": "Nhật ký núi Bà Đen (4/7) – Nụ cười Đức Bồ Tát Di Lặc", "anh": [], "tom_tat": "Hôm nay cũng trùng ngày 18/12 âm lịch an vị tôn tượng Đức Bồ Tát Di Lặc. Trước Ngài, đạo tràng phát nguyện Bồ Tát thị hiện nhân gian.", "noi_dung": "Ngày 18/12 dương lịch của hành trình lại trùng với ngày 18/12 âm lịch an vị tôn tượng Đức Bồ Tát Di Lặc. Đứng trước Ngài, ai trong đoàn cũng tự nhiên mỉm cười.\n\nTrước Đức Bồ Tát Di Lặc, đạo tràng phát nguyện Bồ Tát thị hiện nhân gian.\n\nNụ cười của Ngài hiền hậu và rộng mở. Không cần lời giảng nào, chỉ cần nhìn thôi là lòng đã nhẹ đi một phần.\n\nCon nghĩ đến sự hoan hỉ. Sáng nay chuyến bay trễ, chân đã mỏi, trời có lúc nắng gắt. Nhưng giữ được một nụ cười trong lòng, mọi chuyện đều dễ đi qua hơn.\n\nTrong chăm sóc sức khỏe, con thường chia sẻ: một tâm vui, an, nhẹ cũng là một phần của sức khỏe. Hôm nay, Đức Di Lặc nhắc lại điều ấy cho chính con.\n\n> Hoan hỉ không phải vì mọi việc đều thuận, mà vì lòng mình đủ rộng để đón nhận.\n\nPhật tử Đức Nghiêm Trí"},
  {"khoa": "nui-ba-den-2026-12-quan-am", "loai": "Tu tập", "ngay": "2026-12-18", "dia_diem": "Núi Bà Đen · Tây Ninh", "tieu_de": "Nhật ký núi Bà Đen (3/7) – Dưới chân Mẹ Quan Thế Âm Bồ Tát", "anh": ["/assets/img/cong-dong/nui-ba-den-2026-12-quan-am.webp"], "tom_tat": "Dưới chân tôn tượng Mẹ Quan Thế Âm Bồ Tát, đạo tràng đồng tâm nguyện cho đất nước bình an. Con học lại bài học lắng nghe.", "noi_dung": "Đến chân tôn tượng Mẹ Quan Thế Âm Bồ Tát, con dừng lại lâu hơn. Mẹ đứng cao giữa trời mây, hiền từ nhìn xuống.\n\nTrước Mẹ, đạo tràng đồng tâm nguyện cho đất nước bình an.\n\nQuán Thế Âm là người lắng nghe tiếng kêu thương của cuộc đời. Đứng dưới chân Mẹ, con nhớ đến những người bệnh con từng chăm sóc, những học trò, những người thân trong gia đình, và gửi đến họ lời nguyện bình an.\n\nRồi con tự hỏi: mình đã thật sự lắng nghe chính mình chưa? Đã nghe được thân khi thân mỏi mệt, nghe được tâm khi tâm bất an?\n\nLàm nghề chăm sóc sức khỏe, con càng thấy lắng nghe là khởi đầu của mọi sự chăm sóc. Lắng nghe người khác bằng sự kiên nhẫn. Lắng nghe mình bằng sự thương yêu.\n\n> Muốn chăm sóc được người, trước hết hãy học lắng nghe chính mình.\n\nPhật tử Đức Nghiêm Trí"},
  {"khoa": "nui-ba-den-2026-12-cau-na-ham", "loai": "Tu tập", "ngay": "2026-12-18", "dia_diem": "Núi Bà Đen · Tây Ninh", "tieu_de": "Nhật ký núi Bà Đen (2/7) – Phát nguyện trước Đức Phật Câu Na Hàm Mâu Ni", "anh": ["/assets/img/cong-dong/nui-ba-den-2026-12-cau-na-ham.webp"], "tom_tat": "Điểm dừng chân đầu tiên là tôn tượng Đức Phật Câu Na Hàm Mâu Ni, đúng ngày tròn một năm an vị theo âm lịch. Đạo tràng phát nguyện tu tập giải thoát tử sanh.", "noi_dung": "Điểm dừng chân đầu tiên của con là tôn tượng Đức Phật Câu Na Hàm Mâu Ni, một trong bảy vị Phật quá khứ. Hôm nay, theo âm lịch, tròn một năm ngày an vị tôn tượng.\n\nTượng Phật màu vàng ngồi giữa làn sương mỏng, phía trước là mặt hồ và những lá sen. Con ngồi xuống, thả lỏng vai, đưa sự chú ý về hơi thở. Hít vào, biết mình đang hít vào. Thở ra, biết mình đang thở ra. Mệt mỏi của chặng đường như lắng xuống.\n\nTrước Đức Phật, đạo tràng phát nguyện tu tập giải thoát tử sanh. Đứng trước một vị Phật của quá khứ rất xa, con thấy mình nhỏ bé, và thấy rõ hơn lẽ vô thường. Bao nhiêu kiếp người đã đến rồi đi. Điều còn lại là những hạt giống lành được gieo trồng.\n\nKhông gian nơi đây trang nghiêm, sạch sẽ, có trật tự. Con biết ơn những người đã góp công gìn giữ, để người hành hương như con có chỗ ngồi yên tu tập.\n\n> Ngồi yên một chút, để thấy mình đang thật sự có mặt.\n\nPhật tử Đức Nghiêm Trí"},
  {"khoa": "nui-ba-den-2026-12-den-nguyen", "loai": "Tu tập", "ngay": "2026-12-18", "dia_diem": "Núi Bà Đen · Tây Ninh", "tieu_de": "Nhật ký núi Bà Đen (1/7) – Chuyến bay trễ hai giờ và ngọn đèn nguyện", "anh": ["/assets/img/cong-dong/nui-ba-den-2026-12-den-nguyen.webp"], "tom_tat": "Sáng 18/12/2026, chuyến bay của nhóm Phật tử Quảng Ngãi từ Chu Lai trễ hai giờ. Trong lúc chờ, con được Thầy Nhuận Hiếu tặng một ngọn đèn để dâng nguyện tại núi Bà Đen.", "noi_dung": "Sáng thứ Sáu 18/12/2026, nhóm Phật tử Quảng Ngãi chúng con tập trung ở sân bay Chu Lai, lên đường về núi Bà Đen cùng đạo tràng Sen Nguyện. Chuyến bay báo trễ hai giờ.\n\nNgày thường, trễ hai giờ dễ làm lòng người sốt ruột. Hôm ấy con tập ngồi yên, thở chậm, nhìn mọi người quanh mình. Hai giờ chờ đợi hóa thành hai giờ được ngồi bên nhau, kể cho nhau nghe vì sao mình lên đường.\n\nTrong lúc chờ, con được Thầy Nhuận Hiếu tặng một ngọn đèn hoa sen để dâng nguyện tại núi Bà Đen. Một món quà nhỏ mà lòng con rất xúc động. Con hoan hỉ đón nhận, và giữ ngọn đèn ấy bên mình suốt chặng đường.\n\nThầy Nhuận Hiếu cũng chia sẻ với đạo tràng về những nhân duyên của chuyến đi. Ngày 18/12/2026 nhằm 10/11 âm lịch, đúng một năm ngày an vị tôn tượng Đức Phật Câu Na Hàm Mâu Ni. Ngày 18/12 dương lịch lại trùng với ngày 18/12 âm lịch an vị tôn tượng Đức Bồ Tát Di Lặc. Hai Âm Nguyện được chọn để hành trì trong chuyến đi là Âm Nguyện 10 và Âm Nguyện 11.\n\nHôm ấy, hơn 120 Phật tử ba miền từ Hà Nội, Đà Nẵng và Quảng Ngãi cùng về núi Bà Đen đồng niệm Âm Nguyện.\n\nĐây là lần đầu tiên trong đời con về núi Bà Đen. Chưa đến nơi, nhân duyên đã gửi trước một bài học: chậm lại cũng là một cách để thấy đủ.\n\n> Gặp được thiện duyên là điều đáng quý, biết nương thiện duyên để tu tập và phát nguyện lại càng đáng quý hơn. (Lời Thầy Nhuận Hiếu)\n\nPhật tử Đức Nghiêm Trí"},
  // Lễ tốt nghiệp K01 + chiêu sinh K02 HLV Yoga trị liệu 100H (Thầy gửi 19/12/2026). Nguyên văn Thầy, bỏ biểu tượng cảm xúc + hashtag;
  // phần trên "[Đọc toàn văn]" là tóm lược rút từ bài. K02 ghim + mở đăng ký quan tâm; K01 có ngày 26/12 nên hiện ở Sắp diễn ra, qua ngày thì vào Nhật ký.
  {"khoa": "chieu-sinh-yoga-tri-lieu-k02-2027", "loai": "Thông báo", "ghim": 1, "dang_ky": 1, "dia_diem": "Trường Quốc tế Yoga & Thiền Greenlife · 52 Hà Văn Tính, Liên Chiểu, Đà Nẵng", "tieu_de": "Chiêu sinh K02 – Huấn luyện viên Yoga Trị liệu 100H tại Đà Nẵng (đầu năm 2027)", "tom_tat": "Tiếp nối duyên lành sau K01: khóa HLV Yoga Trị liệu 100H – K02 tại Trường Quốc tế Yoga & Thiền Greenlife, Đà Nẵng, khai giảng đầu năm 2027. 50H Yoga trị liệu và vận động phục hồi, 50H chăm sóc sức khỏe ứng dụng Y học cổ truyền. Đăng ký quan tâm: 0915.472.315.", "noi_dung": "> Tiếp nối duyên lành – Chuẩn bị đón học viên K02.\n\nKhóa đào tạo Huấn luyện viên Yoga Trị liệu 100H – K02 tại Đà Nẵng, khai giảng đầu năm 2027, dành cho những anh chị em hữu duyên mong muốn học chuyên sâu về chăm sóc sức khỏe tự nhiên, Yoga phục hồi và ứng dụng Y học cổ truyền.\n\n## Chương trình 100 giờ\n\n* Yoga trị liệu: 50H Yoga trị liệu và vận động phục hồi.\n* Y học cổ truyền: 50H kỹ năng chăm sóc sức khỏe ứng dụng Y học cổ truyền.\n* Thực hành: Xây dựng giáo án và kỹ năng hướng dẫn chăm sóc sức khỏe an toàn, phù hợp với từng người.\n\n> Không chỉ học để làm nghề, mà còn học để hiểu mình, biết chăm sóc và sống tỉnh thức hơn mỗi ngày.\n\nĐăng ký quan tâm ngay bên dưới, hoặc nhắn Hotline/Zalo 0915.472.315. Chi tiết chương trình: [Huấn luyện viên Yoga trị liệu 100H](/hoc-vien/yoga-tri-lieu-100h/)\n\n[Đọc toàn văn]\n\nKhép lại một hành trình cũng là lúc chuẩn bị mở ra một hành trình mới.\n\nKhóa đào tạo Huấn luyện viên Yoga Trị liệu 100H – K02 tại Đà Nẵng đang được chuẩn bị dành cho những anh chị em hữu duyên, mong muốn học tập chuyên sâu về chăm sóc sức khỏe tự nhiên, Yoga phục hồi và ứng dụng Y học cổ truyền.\n\n## Chương trình gồm\n\n* 50H Yoga trị liệu và vận động phục hồi.\n* 50H kỹ năng chăm sóc sức khỏe ứng dụng Y học cổ truyền.\n* Chú trọng thực hành, xây dựng giáo án và kỹ năng hướng dẫn chăm sóc sức khỏe an toàn, phù hợp với từng người.\n\nDành cho các HLV Yoga mong muốn nâng cao chuyên môn, những người làm công việc chăm sóc sức khỏe và những ai có tâm nguyện học để chăm sóc bản thân, gia đình và cộng đồng.\n\nKhông chỉ học để làm nghề, mà còn học để hiểu mình, biết chăm sóc và sống tỉnh thức hơn mỗi ngày.\n\nMong rằng từ những lớp học nhỏ, sẽ có thêm nhiều hạt giống lành được gieo xuống, để yêu thương tiếp tục được trao đi.\n\n## Thông tin liên hệ và đăng ký quan tâm K02\n\nGiảng viên: Y sĩ YHCT – Thầy Nguyễn Quý Nhơn (Đức Nghiêm Trí).\n\nNơi học: Trường Quốc tế Yoga & Thiền Greenlife – Đà Nẵng.\n\nĐịa chỉ: 52 Hà Văn Tính, Liên Chiểu, Đà Nẵng.\n\nHotline/Zalo: 0915.472.315.\n\nThông tin chi tiết: [Huấn luyện viên Yoga trị liệu 100H](/hoc-vien/yoga-tri-lieu-100h/)\n\nĐỨC NGHIÊM TRÍ – SỨC KHỎE TỈNH THỨC VIỆT\n\nHiểu mình · Biết chăm sóc · Sống tỉnh thức."},
  {"khoa": "tot-nghiep-yoga-tri-lieu-k01-2026", "loai": "Học tập", "ngay": "2026-12-26", "gio": "16h00 – 20h00", "dia_diem": "Làng Mê, Hòa Bắc, Đà Nẵng", "tieu_de": "Gieo hạt yêu thương – Nở hoa an lạc: Lễ tốt nghiệp K01 Huấn luyện viên Yoga Trị liệu 100H tại Đà Nẵng", "tom_tat": "Khép lại 5 tháng đào tạo HLV Yoga Trị liệu 100H – K01 tại Trường Quốc tế Yoga & Thiền Greenlife. Lễ tốt nghiệp 16h00 – 20h00 ngày 26/12/2026 tại Làng Mê, Hòa Bắc, Đà Nẵng. Trang phục màu trắng, lịch sự và trang nhã.", "noi_dung": "> Gieo hạt yêu thương – Nở hoa an lạc.\n\nHành trình 5 tháng đào tạo Huấn luyện viên Yoga Trị liệu 100H – K01 tại Trường Quốc tế Yoga & Thiền Greenlife, Đà Nẵng, đã đi đến những ngày cuối cùng.\n\n## Thông tin lễ tốt nghiệp K01\n\n* Thời gian: 16h00 – 20h00, ngày 26/12/2026.\n* Địa điểm: Làng Mê, Hòa Bắc, Đà Nẵng.\n* Trang phục: Màu trắng, lịch sự và trang nhã.\n\nTrân trọng kính mời quý thầy cô, các học viên và bạn bè hữu duyên cùng đến chung vui, ghi dấu một chặng đường ý nghĩa của đại gia đình Yoga trị liệu K01.\n\n[Đọc toàn văn]\n\nCó những cuộc gặp gỡ trong cuộc đời bắt đầu từ một chữ Duyên, được nuôi dưỡng bằng tình thương và lớn lên bằng sự chân thành.\n\nVậy là hành trình 5 tháng đào tạo Huấn luyện viên Yoga Trị liệu 100H – K01 tại Trường Quốc tế Yoga & Thiền Greenlife, Đà Nẵng, đã đi đến những ngày cuối cùng.\n\nNăm tháng không quá dài, nhưng đủ để thầy trò cùng nhau học hỏi, thực hành, lắng nghe và trưởng thành.\n\nTừ những bài học về cơ thể, hơi thở, vận động phục hồi đến những kiến thức chăm sóc sức khỏe bằng Y học cổ truyền, mỗi học viên từng bước vun bồi nền tảng chuyên môn, học cách chăm sóc chính mình và nuôi dưỡng khả năng chăm sóc người khác.\n\nĐiều quý giá nhất đối với thầy không chỉ là những tấm chứng nhận tốt nghiệp, mà còn là sự trưởng thành của mỗi học viên, sự gắn kết giữa những con người cùng chung chí hướng và những hạt giống yêu thương được gieo xuống trong suốt hành trình ấy.\n\nBởi một người HLV Yoga trị liệu không chỉ cần có kiến thức và kỹ năng, mà còn cần một trái tim biết lắng nghe, một đôi bàn tay biết nâng niu và một thái độ khiêm nhường trước sức khỏe của mỗi con người.\n\nBiết ơn những duyên lành đã đưa thầy trò gặp nhau. Biết ơn sự tin tưởng, kiên trì và tinh thần học hỏi của các học viên. Biết ơn Trường Quốc tế Yoga & Thiền Greenlife đã tạo nên không gian để những giá trị tốt đẹp này được nuôi dưỡng và lan tỏa.\n\n## Thông tin lễ tốt nghiệp K01\n\nThời gian: 16h00 – 20h00, ngày 26/12/2026.\n\nĐịa điểm: Làng Mê, Hòa Bắc, Đà Nẵng.\n\nTrang phục: Màu trắng, lịch sự và trang nhã.\n\nTrân trọng kính mời quý thầy cô, các học viên và bạn bè hữu duyên cùng đến chung vui, ghi dấu một chặng đường ý nghĩa của đại gia đình Yoga trị liệu K01.\n\nKhóa tiếp theo: [Chiêu sinh K02 – Huấn luyện viên Yoga Trị liệu 100H](/hoc-vien/yoga-tri-lieu-100h/)\n\nĐỨC NGHIÊM TRÍ – SỨC KHỎE TỈNH THỨC VIỆT\n\nHiểu mình · Biết chăm sóc · Sống tỉnh thức."},
];
// Thay hẳn một bài đã gieo bằng bài mới (một lần mỗi khóa). Chỉ thay khi bài cũ còn nguyên chữ con viết tạm; Thầy đã sửa tay hoặc đã xóa thì gieo bài mới thành bài riêng.
const SUA_BAI = [
  { khoa: 'yoga-tri-lieu-k1-2026', cu_tieu_de: 'Khóa K1 Huấn luyện viên Yoga trị liệu 100 giờ tại Đà Nẵng',
    moi: { loai: 'Học tập', ngay: '2026-07-16', dia_diem: 'Đà Nẵng',
      tieu_de: 'Nhật ký đào tạo: Huấn luyện viên Yoga trị liệu quốc tế 100H – Tích hợp Y học cổ truyền và Y học tự nhiên tại Đà Nẵng (2026)',
      anh: ['/assets/img/cong-dong/yoga-tri-lieu-k1-2026-poster.webp'],
      tom_tat: 'Ngày 16/07/2026, tại Đà Nẵng, chương trình đào tạo Huấn luyện viên Yoga trị liệu 100 giờ – tích hợp Y học cổ truyền và Y học tự nhiên được triển khai cho những người đã tốt nghiệp HLV Yoga 200H nền tảng.',
      noi_dung: "Từ HLV Yoga nền tảng đến người đồng hành hỗ trợ chăm sóc và phục hồi sức khỏe.\n\nNgày 16/07/2026, tại Đà Nẵng, chương trình đào tạo Huấn luyện viên Yoga trị liệu 100 giờ – tích hợp Y học cổ truyền và Y học tự nhiên được triển khai với định hướng nâng cấp năng lực chuyên môn cho những người đã tốt nghiệp chương trình HLV Yoga 200H nền tảng.\n\nĐây không đơn thuần là một khóa học bổ sung thêm các tư thế Yoga hay kỹ thuật hướng dẫn vận động. Chương trình hướng đến một cách tiếp cận sâu hơn: hiểu cơ thể, nhận diện những giới hạn chức năng, xây dựng phương pháp vận động phù hợp và biết cách đồng hành hỗ trợ sức khỏe cho từng đối tượng.\n\n1. Vì sao HLV Yoga cần nâng cấp chuyên môn trị liệu?\n\nYoga ngày càng được ứng dụng rộng rãi trong chăm sóc sức khỏe. Tuy nhiên, giữa việc hướng dẫn một lớp Yoga thông thường và việc đồng hành với người có vấn đề về sức khỏe là hai phạm vi chuyên môn khác nhau.\n\nMột HLV Yoga có thể hướng dẫn tốt các tư thế, nhưng khi gặp học viên có đau cổ vai gáy, hạn chế vận động, đau lưng, mất cân bằng cơ thể hoặc thể trạng đặc biệt, người hướng dẫn cần có thêm kiến thức về giải phẫu chức năng, đánh giá vận động và nguyên tắc điều chỉnh bài tập.\n\nVì vậy, việc nâng cấp từ HLV Yoga 200H lên hướng chuyên sâu Yoga trị liệu là một bước phát triển chuyên môn đáng quan tâm đối với những người muốn đi xa hơn trong lĩnh vực chăm sóc sức khỏe.\n\n2. Định hướng đào tạo của chương trình\n\nChương trình được xây dựng theo hướng tích hợp nhiều nền tảng kiến thức:\n\nYoga trị liệu và phục hồi\n\n\n• Hiểu nguyên tắc vận động an toàn.\n\n• Ứng dụng Yoga trong hỗ trợ các vấn đề cơ xương khớp.\n\n• Điều chỉnh tư thế và bài tập theo khả năng của từng người.\n\n• Xây dựng lộ trình thực hành phù hợp với thể trạng.\n\nY học cổ truyền ứng dụng\n\n\n• Nhận thức về kinh lạc và khí huyết.\n\n• Nguyên lý âm dương trong chăm sóc sức khỏe.\n\n• Dưỡng sinh và vận động theo quan điểm Y học cổ truyền.\n\n• Kết hợp các nguyên tắc chăm sóc cơ thể thuận tự nhiên.\n\nY học tự nhiên – Naturopathy\n\n\n• Dinh dưỡng và lối sống lành mạnh.\n\n• Vai trò của nghỉ ngơi, vận động và phục hồi tự nhiên.\n\n• Hướng dẫn những thói quen chăm sóc sức khỏe chủ động.\n\n• Nhận thức về sự phối hợp giữa thân thể, tinh thần và môi trường sống.\n\nGiải phẫu chức năng ứng dụng\n\n\n• Hiểu cấu trúc và chức năng vận động của cơ thể.\n\n• Nhận biết những hạn chế vận động cơ bản.\n\n• Hiểu mối liên hệ giữa cơ, khớp và tư thế.\n\n• Thiết kế bài tập phù hợp, có kiểm soát và có mục tiêu.\n\nPhương pháp huấn luyện và xây dựng lộ trình\n\n\n• Quan sát và đánh giá khả năng vận động.\n\n• Lựa chọn bài tập phù hợp.\n\n• Thiết kế chương trình Yoga cá nhân và nhóm.\n\n• Theo dõi tiến trình và điều chỉnh thực hành.\n\n3. Điểm khác biệt: Học để hiểu, thực hành và ứng dụng\n\nMột định hướng quan trọng của chương trình là không dừng lại ở việc ghi nhớ lý thuyết.\n\nNgười học cần từng bước hình thành khả năng kết nối kiến thức với thực hành:\n\n\n• Hiểu cơ thể trước khi lựa chọn bài tập.\n\n• Hiểu nguyên nhân và giới hạn vận động trước khi điều chỉnh.\n\n• Biết lựa chọn phương pháp phù hợp thay vì áp dụng một bài tập cho tất cả mọi người.\n\n• Biết khi nào có thể hướng dẫn vận động và khi nào cần chuyển người tập đến cơ sở y tế hoặc chuyên gia phù hợp.\n\nĐó là nền tảng để phát triển năng lực của một người hướng dẫn Yoga trị liệu có trách nhiệm.\n\n4. Ai phù hợp với chương trình đào tạo này?\n\nĐối tượng hướng đến của chương trình là:\n\n\n• Người đã tốt nghiệp HLV Yoga 200H nền tảng.\n\n• HLV Yoga đang giảng dạy và muốn nâng cấp kiến thức chuyên môn.\n\n• Người có định hướng phát triển Yoga trị liệu và phục hồi chức năng vận động.\n\n• Người muốn tích hợp kiến thức Y học cổ truyền và chăm sóc sức khỏe tự nhiên vào hoạt động hướng dẫn Yoga.\n\n• Người mong muốn phát triển con đường nghề nghiệp theo hướng chăm sóc sức khỏe chuyên sâu.\n\nĐây là chương trình nâng cao, vì vậy kiến thức và kỹ năng Yoga nền tảng là điều kiện cần thiết để người học tiếp cận tốt hơn.\n\n5. Sau chương trình, học viên hướng đến năng lực gì?\n\nMục tiêu phát triển không chỉ là biết thêm nhiều kỹ thuật, mà là hình thành tư duy hướng dẫn có hệ thống.\n\nHọc viên được định hướng phát triển khả năng:\n\n\n• Hiểu và vận dụng kiến thức giải phẫu chức năng trong hướng dẫn Yoga.\n\n• Thiết kế bài tập phù hợp với thể trạng và khả năng vận động.\n\n• Ứng dụng nguyên tắc Yoga trị liệu trong chăm sóc sức khỏe.\n\n• Kết hợp kiến thức Y học cổ truyền và Y học tự nhiên trong tư vấn lối sống.\n\n• Xây dựng chương trình thực hành cá nhân hóa.\n\n• Nhận biết giới hạn chuyên môn và phối hợp với nhân viên y tế khi cần thiết.\n\nLưu ý: Những năng lực này là định hướng đào tạo; phạm vi hành nghề thực tế phụ thuộc vào trình độ, chứng chỉ, quy định chuyên môn và điều kiện pháp lý tương ứng. Yoga trị liệu không thay thế chẩn đoán hoặc điều trị y khoa.\n\n6. Thông tin chương trình\n\n\n• Tên chương trình: Huấn luyện viên Yoga trị liệu 100H.\n\n• Định hướng: Tích hợp Y học cổ truyền và Y học tự nhiên.\n\n• Đơn vị đào tạo: Học viện Sức khỏe Tỉnh Thức.\n\n• Giảng dạy và hướng dẫn: Thầy Nhơn.\n\n• Thời gian khai giảng: 16/07/2026.\n\n• Địa điểm: Đà Nẵng.\n\n• Đối tượng: Học viên đã tốt nghiệp HLV Yoga 200H nền tảng.\n\n• Định hướng chứng nhận: Chương trình gắn với hệ thống đào tạo Yoga Alliance 100H; phạm vi và loại chứng nhận cụ thể thực hiện theo hồ sơ đăng ký và quy định của đơn vị cấp chứng nhận.\n\n7. Một con đường phát triển chuyên môn có trách nhiệm\n\nĐào tạo Yoga trị liệu không nên được hiểu đơn giản là học thêm một số kỹ thuật để có thể gọi mình là chuyên gia trị liệu.\n\nGiá trị thực sự nằm ở quá trình học tập nghiêm túc, hiểu biết cơ thể, khả năng quan sát, tư duy phản biện và trách nhiệm đối với sức khỏe của người được hướng dẫn.\n\nTại Học viện Sức khỏe Tỉnh Thức, chúng tôi hướng đến việc phát triển những người hướng dẫn không chỉ có khả năng truyền đạt kỹ thuật Yoga, mà còn biết lắng nghe, thấu hiểu thể trạng và đồng hành cùng cộng đồng trên hành trình chăm sóc sức khỏe chủ động.\n\nTừ người hướng dẫn Yoga đến người đồng hành chăm sóc sức khỏe – đó không chỉ là sự nâng cấp về kỹ năng, mà còn là sự trưởng thành về nhận thức và trách nhiệm nghề nghiệp.\n\nNguyện đem kiến thức đã học, kinh nghiệm đã thực hành và những giá trị tốt đẹp của sức khỏe tự nhiên để tiếp tục trao truyền, phụng sự cộng đồng.\n\nHỌC VIỆN SỨC KHỎE TỈNH THỨC\n\nThức tỉnh cơ thể · Tỉnh thức tâm trí · Sống an nhiên." } },
];
// Sửa ảnh bài đã gieo (mỗi lần sửa một khóa, chạy một lần; chỉ đổi khi ảnh vẫn là ảnh cũ, Thầy đã sửa tay thì để yên).
// Thầy cho Nhật ký dùng ảnh có mặt Thầy (07/12/2026), nên bài Sơn Châu đổi sang nguyên poster.
const DOI_ANH = [
  { khoa: 'son-chau-2026-08-poster', cu: ['/assets/img/cong-dong/son-chau-2026-08-tieu-de.webp'],
    moi: ['/assets/img/cong-dong/son-chau-2026-08-poster.webp'] },
  // Thầy gửi thêm 2 video 19/12/2026: ảnh cắt từ video cho bài 4 (Di Lặc) và bài 5 (không gian thờ Trần Nhân Tông).
  { khoa: 'nui-ba-den-2026-12-di-lac-anh', cu: [], tieu_de: 'Nhật ký núi Bà Đen (4/7) – Nụ cười Đức Bồ Tát Di Lặc',
    moi: ['/assets/img/cong-dong/nui-ba-den-2026-12-di-lac.webp'] },
  { khoa: 'nui-ba-den-2026-12-tran-nhan-tong-anh', cu: [], tieu_de: 'Nhật ký núi Bà Đen (5/7) – Lễ nguyện trước Phật hoàng Trần Nhân Tông',
    moi: ['/assets/img/cong-dong/nui-ba-den-2026-12-tran-nhan-tong.webp'] },
  // Thư mời Lễ tốt nghiệp K01 (Thầy gửi 19/12/2026): thư mời của Thầy làm ảnh chính, sau là thư mời 5 HLV K01.
  { khoa: 'tot-nghiep-yoga-tri-lieu-k01-2026-thu-moi', cu: [], tieu_de: 'Gieo hạt yêu thương – Nở hoa an lạc: Lễ tốt nghiệp K01 Huấn luyện viên Yoga Trị liệu 100H tại Đà Nẵng',
    moi: ['/assets/img/cong-dong/tot-nghiep-k01-2026-thay-nhon.webp',
      '/assets/img/cong-dong/tot-nghiep-k01-2026-bich-phuong.webp',
      '/assets/img/cong-dong/tot-nghiep-k01-2026-pham-yen.webp',
      '/assets/img/cong-dong/tot-nghiep-k01-2026-thu-thuy.webp',
      '/assets/img/cong-dong/tot-nghiep-k01-2026-my-hanh.webp',
      '/assets/img/cong-dong/tot-nghiep-k01-2026-thu-huyen.webp'] },
];
// Đổi loại bài đã gieo (một lần mỗi khóa; Thầy đã sửa tay thì để yên).
const DOI_LOAI = [
  { khoa: 'thien-chuong-workshop', tu: 'Giao lưu', den: 'Workshop',
    tieu_de: 'Workshop Thiền Chuông Cộng Đồng tại Quảng Ngãi – Kết nối âm thanh, nuôi dưỡng sự an yên' },
  { khoa: 'son-chau-tam-bao', tu: 'Học tập', den: 'Phụng sự Tam Bảo',
    tieu_de: 'Hành trình phụng sự – Hướng dẫn chăm sóc sức khỏe thuận tự nhiên cho Phật tử tại chùa Sơn Châu (08/2026)' },
  { khoa: 'vien-quang-tam-bao', tu: 'Học tập', den: 'Phụng sự Tam Bảo',
    tieu_de: 'Nhật ký phụng sự – Hướng dẫn chăm sóc sức khỏe thuận tự nhiên cho Phật tử tại chùa Viên Quang (10/2026)' },
  { khoa: 'tinh-nghiem-tam-bao', tu: 'Tu tập', den: 'Phụng sự Tam Bảo',
    tieu_de: 'Nhật ký phụng sự – Chăm sóc sức khỏe tự nhiên cho chư Ni mùa An cư Kiết hạ tại chùa Tịnh Nghiêm (2026)' },
];
export const ANH_TINH = /^\/assets\/img\/cong-dong\/[a-z0-9-]+\.(webp|jpg|png)$/;

const json = (o, s = 200, them = {}) => new Response(JSON.stringify(o), {
  status: s, headers: { 'content-type': 'application/json; charset=utf-8', 'cache-control': 'no-store', ...them },
});
const loi = (thong_bao, s = 400) => json({ loi: thong_bao }, s);

function homNay() { return new Date(Date.now() + 7 * 3600e3).toISOString().slice(0, 10); }
function ngauNhien(n) { const a = new Uint8Array(n); crypto.getRandomValues(a); return [...a].map(b => b.toString(16).padStart(2, '0')).join(''); }
async function bam(s) { return new Uint8Array(await crypto.subtle.digest('SHA-256', new TextEncoder().encode(s))); }
async function giongNhau(a, b) {
  const [x, y] = [await bam(a), await bam(b)];
  let khac = 0; for (let i = 0; i < x.length; i++) khac |= x[i] ^ y[i];
  return khac === 0;
}
function chu(v, toi_da) { return String(v ?? '').replace(/\r/g, '').trim().slice(0, toi_da); }
function layCookie(req, ten) {
  const m = (req.headers.get('cookie') || '').match(new RegExp('(?:^|;\\s*)' + ten + '=([^;]+)'));
  return m ? m[1] : '';
}

export class CongDong {
  constructor(ctx, env) {
    this.ctx = ctx; this.env = env; this.sql = ctx.storage.sql;
    this.sql.exec(`CREATE TABLE IF NOT EXISTS bai (
      id INTEGER PRIMARY KEY AUTOINCREMENT, loai TEXT, tieu_de TEXT, ngay TEXT DEFAULT '', gio TEXT DEFAULT '',
      dia_diem TEXT DEFAULT '', tom_tat TEXT DEFAULT '', noi_dung TEXT DEFAULT '', anh TEXT DEFAULT '[]',
      ghim INTEGER DEFAULT 0, dang_ky INTEGER DEFAULT 0, trang_thai TEXT DEFAULT 'dang',
      tac_gia TEXT DEFAULT '', tao_luc TEXT, sua_luc TEXT)`);
    this.sql.exec('CREATE TABLE IF NOT EXISTS anh (id TEXT PRIMARY KEY, kieu TEXT, du_lieu BLOB, luc TEXT)');
    this.sql.exec(`CREATE TABLE IF NOT EXISTS dk (id INTEGER PRIMARY KEY AUTOINCREMENT, bai_id INTEGER, ho_ten TEXT,
      dien_thoai TEXT, so_nguoi INTEGER, ghi_chu TEXT, luc TEXT)`);
    this.sql.exec('CREATE TABLE IF NOT EXISTS phien (token TEXT PRIMARY KEY, tk TEXT, het_han INTEGER, dau TEXT)');
    this.sql.exec('CREATE TABLE IF NOT EXISTS gioi_han (khoa TEXT PRIMARY KEY, so INTEGER, tu INTEGER)');
    this.sql.exec('CREATE TABLE IF NOT EXISTS cai_dat (k TEXT PRIMARY KEY, v TEXT)');
    const da = this.sql.exec("SELECT v FROM cai_dat WHERE k='da_gieo'").toArray();
    if (!da.length) {
      const luc = new Date().toISOString();
      // Bài ghim trước, rồi các hoạt động theo thứ tự ngược để khóa K1 đứng đầu nhật ký
      for (const b of [BAI_MO_DAU[0], ...BAI_MO_DAU.slice(1).reverse()]) {
        this.sql.exec(`INSERT INTO bai (loai, tieu_de, dia_diem, tom_tat, noi_dung, ghim, tac_gia, tao_luc, sua_luc)
          VALUES (?,?,?,?,?,?,?,?,?)`, b.loai, b.tieu_de, b.dia_diem || '', b.tom_tat, b.noi_dung, b.ghim || 0, 'Quý Nhơn', luc, luc);
      }
      this.sql.exec("INSERT INTO cai_dat (k, v) VALUES ('da_gieo', '1')");
    }
    for (const b of BAI_THEM) {
      const k = 'gieo:' + b.khoa;
      if (this.sql.exec('SELECT v FROM cai_dat WHERE k=?', k).toArray().length) continue;
      const luc = new Date().toISOString();
      const moi = this.sql.exec(`INSERT INTO bai (loai, tieu_de, ngay, gio, dia_diem, tom_tat, noi_dung, anh, ghim, dang_ky, tac_gia, tao_luc, sua_luc)
        VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?) RETURNING id`, b.loai, b.tieu_de, b.ngay || '', b.gio || '', b.dia_diem || '', b.tom_tat, b.noi_dung, JSON.stringify(b.anh || []), b.ghim || 0, b.dang_ky || 0, 'Quý Nhơn', luc, luc).toArray()[0].id;
      // Bài xảy ra trước các bài trong 'truoc': xoay id để nhật ký (xếp id giảm dần) hiện đúng thứ tự thời gian.
      // Bài mới nhận id nhỏ nhất trong nhóm, các bài kia mỗi bài lên một nấc, giữ nguyên thứ tự giữa chúng.
      const ds = [].concat(b.truoc || []).map(kh => BAI_THEM.find(x => x.khoa === kh)).filter(Boolean)
        .map(x => this.sql.exec('SELECT id FROM bai WHERE tieu_de=?', x.tieu_de).toArray()[0]).filter(r => r && r.id < moi)
        .map(r => r.id).sort((a, c) => a - c);
      if (ds.length) {
        const cu = [...ds, moi];
        const moiDen = new Map(); cu.forEach((id, i) => moiDen.set(id, i === cu.length - 1 ? ds[0] : cu[i + 1]));
        cu.forEach(id => { this.sql.exec('UPDATE bai SET id=? WHERE id=?', -id, id); this.sql.exec('UPDATE dk SET bai_id=? WHERE bai_id=?', -id, id); });
        cu.forEach(id => { this.sql.exec('UPDATE bai SET id=? WHERE id=?', moiDen.get(id), -id); this.sql.exec('UPDATE dk SET bai_id=? WHERE bai_id=?', moiDen.get(id), -id); });
      }
      this.sql.exec('INSERT INTO cai_dat (k, v) VALUES (?, ?)', k, '1');
    }
    for (const d of SUA_BAI) {
      const k = 'sua-bai:' + d.khoa;
      if (this.sql.exec('SELECT v FROM cai_dat WHERE k=?', k).toArray().length) continue;
      const cu = BAI_MO_DAU.find(b => b.tieu_de === d.cu_tieu_de);
      const m = d.moi, luc = new Date().toISOString(), anh = JSON.stringify(m.anh || []);
      const r = cu && this.sql.exec('SELECT id FROM bai WHERE tieu_de=? AND noi_dung=?', cu.tieu_de, cu.noi_dung).toArray()[0];
      if (r) {
        this.sql.exec('UPDATE bai SET loai=?, tieu_de=?, ngay=?, dia_diem=?, tom_tat=?, noi_dung=?, anh=?, sua_luc=? WHERE id=?',
          m.loai, m.tieu_de, m.ngay || '', m.dia_diem || '', m.tom_tat, m.noi_dung, anh, luc, r.id);
      } else {
        this.sql.exec(`INSERT INTO bai (loai, tieu_de, ngay, dia_diem, tom_tat, noi_dung, anh, ghim, tac_gia, tao_luc, sua_luc)
          VALUES (?,?,?,?,?,?,?,?,?,?,?)`, m.loai, m.tieu_de, m.ngay || '', m.dia_diem || '', m.tom_tat, m.noi_dung, anh, 0, 'Quý Nhơn', luc, luc);
      }
      this.sql.exec('INSERT INTO cai_dat (k, v) VALUES (?, ?)', k, '1');
    }
    for (const d of DOI_LOAI) {
      const k = 'doi-loai:' + d.khoa;
      if (this.sql.exec('SELECT v FROM cai_dat WHERE k=?', k).toArray().length) continue;
      this.sql.exec('UPDATE bai SET loai=? WHERE loai=? AND tieu_de=?', d.den, d.tu, d.tieu_de);
      this.sql.exec('INSERT INTO cai_dat (k, v) VALUES (?, ?)', k, '1');
    }
    for (const d of DOI_ANH) {
      const k = 'doi-anh:' + d.khoa;
      if (this.sql.exec('SELECT v FROM cai_dat WHERE k=?', k).toArray().length) continue;
      // Có tieu_de thì chỉ đổi đúng bài đó (cu: [] khớp mọi bài chưa có ảnh).
      if (d.tieu_de) this.sql.exec('UPDATE bai SET anh=? WHERE anh=? AND tieu_de=?', JSON.stringify(d.moi), JSON.stringify(d.cu), d.tieu_de);
      else this.sql.exec('UPDATE bai SET anh=? WHERE anh=?', JSON.stringify(d.moi), JSON.stringify(d.cu));
      this.sql.exec('INSERT INTO cai_dat (k, v) VALUES (?, ?)', k, '1');
    }
  }

  // Đếm số lần trong một khoảng thời gian (chống đoán mật khẩu, chống gửi rác)
  vuotGioiHan(khoa, toi_da, giay) {
    const bay_gio = Date.now();
    const r = this.sql.exec('SELECT so, tu FROM gioi_han WHERE khoa=?', khoa).toArray()[0];
    if (!r || bay_gio - r.tu > giay * 1000) { this.sql.exec('INSERT OR REPLACE INTO gioi_han VALUES (?,?,?)', khoa, 1, bay_gio); return false; }
    if (r.so >= toi_da) return true;
    this.sql.exec('UPDATE gioi_han SET so=so+1 WHERE khoa=?', khoa);
    return false;
  }

  docBai(r, qt = false) {
    const b = { id: r.id, loai: r.loai, tieu_de: r.tieu_de, ngay: r.ngay, gio: r.gio, dia_diem: r.dia_diem,
      tom_tat: r.tom_tat, noi_dung: r.noi_dung, anh: JSON.parse(r.anh || '[]'), ghim: !!r.ghim, dang_ky: !!r.dang_ky,
      tao_luc: r.tao_luc };
    if (qt) { b.trang_thai = r.trang_thai; b.tac_gia = r.tac_gia; b.sua_luc = r.sua_luc;
      b.so_dk = this.sql.exec('SELECT COUNT(*) AS n, COALESCE(SUM(so_nguoi),0) AS s FROM dk WHERE bai_id=?', r.id).toArray()[0]; }
    return b;
  }

  // Đổi mật khẩu trong Cloudflare thì mọi phiên cũ của tài khoản đó tự hết hiệu lực
  async dauMk(tk) { const mk = this.env[TAI_KHOAN[tk].bien]; return mk ? [...(await bam('phien:' + mk))].slice(0, 8).join('.') : ''; }

  async taiKhoan(req) {
    const t = layCookie(req, 'qt');
    if (!t) return null;
    const r = this.sql.exec('SELECT tk, het_han, dau FROM phien WHERE token=?', t).toArray()[0];
    if (!r || r.het_han < Date.now() || !TAI_KHOAN[r.tk] || !this.env[TAI_KHOAN[r.tk].bien]) return null;
    if (r.dau !== await this.dauMk(r.tk)) return null;
    return { tk: r.tk, ten: TAI_KHOAN[r.tk].ten, token: t };
  }

  async fetch(req) {
    const url = new URL(req.url);
    const duong = url.pathname.replace(/^\/api\/cong-dong\//, '').split('/').filter(Boolean);
    const ip = req.headers.get('x-ip') || 'khong-ro';
    const m = req.method;
    try {
      // ---------- Công khai ----------
      if (duong[0] === 'bai' && m === 'GET') {
        if (duong[1]) {
          const r = this.sql.exec("SELECT * FROM bai WHERE id=? AND trang_thai='dang'", parseInt(duong[1], 10)).toArray()[0];
          return r ? json({ bai: this.docBai(r), hom_nay: homNay() }) : loi('Không tìm thấy bài.', 404);
        }
        const ds = this.sql.exec("SELECT * FROM bai WHERE trang_thai='dang' ORDER BY ngay DESC, id DESC").toArray().map(r => this.docBai(r));
        return json({ bai: ds, hom_nay: homNay(), loai: LOAI });
      }
      if (duong[0] === 'anh' && duong[1] && m === 'GET') {
        const r = this.sql.exec('SELECT kieu, du_lieu FROM anh WHERE id=?', duong[1]).toArray()[0];
        if (!r) return new Response('', { status: 404 });
        return new Response(r.du_lieu, { headers: { 'content-type': r.kieu, 'cache-control': 'public, max-age=31536000, immutable' } });
      }
      if (duong[0] === 'dang-ky' && duong[1] && m === 'POST') {
        const d = await req.json().catch(() => ({}));
        if (d.website) return json({ ok: true });
        const b = this.sql.exec("SELECT * FROM bai WHERE id=? AND trang_thai='dang'", parseInt(duong[1], 10)).toArray()[0];
        if (!b || !b.dang_ky || (b.ngay && b.ngay < homNay())) return loi('Hoạt động này không còn nhận đăng ký.');
        const ho_ten = chu(d.ho_ten, 80), dt = chu(d.dien_thoai, 20);
        if (!ho_ten || !/^[0-9 .+]{9,20}$/.test(dt)) return loi('Xin ghi họ tên và số điện thoại.');
        if (d.dong_y !== true) return loi('Xin đánh dấu ô đồng ý.');
        if (this.vuotGioiHan('dk:' + ip, 10, 3600)) return loi('Bạn gửi nhiều quá, xin thử lại sau.', 429);
        const so = Math.min(Math.max(parseInt(d.so_nguoi, 10) || 1, 1), 20);
        this.sql.exec('INSERT INTO dk (bai_id, ho_ten, dien_thoai, so_nguoi, ghi_chu, luc) VALUES (?,?,?,?,?,?)',
          b.id, ho_ten, dt, so, chu(d.ghi_chu, 300), new Date().toISOString());
        return json({ ok: true });
      }

      // ---------- Quản trị ----------
      if (duong[0] !== 'qt') return loi('Không có đường này.', 404);
      if (m !== 'GET' && req.headers.get('x-qt') !== '1') return loi('Yêu cầu không hợp lệ.', 403);

      if (duong[1] === 'dang-nhap' && m === 'POST') {
        if (this.vuotGioiHan('dn:' + ip, 6, 900)) return loi('Sai nhiều lần. Xin đợi 15 phút rồi thử lại.', 429);
        const d = await req.json().catch(() => ({}));
        const tk = TAI_KHOAN[d.tai_khoan];
        const mk = tk && this.env[tk.bien];
        if (!tk) return loi('Sai tài khoản hoặc mật khẩu.', 401);
        if (!mk) return loi('Sai tài khoản hoặc mật khẩu.', 401);  // 17/12/2026: không cho biết tài khoản nào chưa đặt mật khẩu
        if (!(await giongNhau(String(d.mat_khau || ''), mk))) return loi('Sai tài khoản hoặc mật khẩu.', 401);
        const token = ngauNhien(32);
        this.sql.exec('DELETE FROM phien WHERE het_han < ?', Date.now());
        this.sql.exec('INSERT INTO phien VALUES (?,?,?,?)', token, d.tai_khoan, Date.now() + NGAY_PHIEN * 864e5, await this.dauMk(d.tai_khoan));
        return json({ ok: true, ten: tk.ten }, 200, {
          'set-cookie': `qt=${token}; Path=/api; HttpOnly; Secure; SameSite=Strict; Max-Age=${NGAY_PHIEN * 86400}` });
      }

      const nguoi = await this.taiKhoan(req);
      if (duong[1] === 'toi' && m === 'GET') return json({ nguoi: nguoi ? { tk: nguoi.tk, ten: nguoi.ten, quyen: TAI_KHOAN[nguoi.tk].quyen } : null, loai: LOAI, hom_nay: homNay() });
      if (!nguoi) return loi('Xin đăng nhập lại.', 401);

      if (duong[1] === 'dang-xuat' && m === 'POST') {
        this.sql.exec('DELETE FROM phien WHERE token=?', nguoi.token);
        const h = new Headers({ 'content-type': 'application/json; charset=utf-8', 'cache-control': 'no-store' });
        h.append('set-cookie', 'qt=; Path=/api; HttpOnly; Secure; SameSite=Strict; Max-Age=0');
        h.append('set-cookie', 'qt=; Path=/api/cong-dong; HttpOnly; Secure; SameSite=Strict; Max-Age=0');
        return new Response(JSON.stringify({ ok: true }), { headers: h });
      }
      if (!coQuyen(nguoi.tk, 'cong_dong')) return loi('Tài khoản này chưa được giao việc Cộng đồng.', 403);
      if (duong[1] === 'bai' && m === 'GET') {
        return json({ bai: this.sql.exec('SELECT * FROM bai ORDER BY id DESC').toArray().map(r => this.docBai(r, true)) });
      }
      if (duong[1] === 'bai' && (m === 'POST' || m === 'PUT')) {
        const d = await req.json().catch(() => ({}));
        const b = {
          loai: LOAI.includes(d.loai) ? d.loai : '', tieu_de: chu(d.tieu_de, 160),
          ngay: /^\d{4}-\d{2}-\d{2}$/.test(d.ngay || '') ? d.ngay : '', gio: chu(d.gio, 60), dia_diem: chu(d.dia_diem, 120),
          tom_tat: chu(d.tom_tat, 400), noi_dung: chu(d.noi_dung, 20000),
          anh: (Array.isArray(d.anh) ? d.anh : []).filter(x => /^[0-9a-f]{32}$/.test(x) || ANH_TINH.test(x)).slice(0, ANH_MOI_BAI),
          ghim: d.ghim ? 1 : 0, dang_ky: d.dang_ky ? 1 : 0, trang_thai: d.trang_thai === 'an' ? 'an' : 'dang',
        };
        if (!b.loai || !b.tieu_de) return loi('Xin chọn loại hoạt động và ghi tiêu đề.');
        const luc = new Date().toISOString();
        if (m === 'POST') {
          const r = this.sql.exec(`INSERT INTO bai (loai, tieu_de, ngay, gio, dia_diem, tom_tat, noi_dung, anh, ghim, dang_ky, trang_thai, tac_gia, tao_luc, sua_luc)
            VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?) RETURNING id`, b.loai, b.tieu_de, b.ngay, b.gio, b.dia_diem, b.tom_tat, b.noi_dung,
            JSON.stringify(b.anh), b.ghim, b.dang_ky, b.trang_thai, nguoi.ten, luc, luc).toArray()[0];
          return json({ ok: true, id: r.id });
        }
        const id = parseInt(duong[2], 10);
        const cu = this.sql.exec('SELECT anh FROM bai WHERE id=?', id).toArray()[0];
        if (!cu) return loi('Không tìm thấy bài.', 404);
        for (const a of JSON.parse(cu.anh || '[]')) if (!b.anh.includes(a)) this.sql.exec('DELETE FROM anh WHERE id=?', a);
        this.sql.exec(`UPDATE bai SET loai=?, tieu_de=?, ngay=?, gio=?, dia_diem=?, tom_tat=?, noi_dung=?, anh=?, ghim=?, dang_ky=?, trang_thai=?, sua_luc=? WHERE id=?`,
          b.loai, b.tieu_de, b.ngay, b.gio, b.dia_diem, b.tom_tat, b.noi_dung, JSON.stringify(b.anh), b.ghim, b.dang_ky, b.trang_thai, luc, id);
        return json({ ok: true, id });
      }
      if (duong[1] === 'bai' && duong[2] && m === 'DELETE') {
        const id = parseInt(duong[2], 10);
        const cu = this.sql.exec('SELECT anh FROM bai WHERE id=?', id).toArray()[0];
        if (!cu) return loi('Không tìm thấy bài.', 404);
        for (const a of JSON.parse(cu.anh || '[]')) this.sql.exec('DELETE FROM anh WHERE id=?', a);
        this.sql.exec('DELETE FROM dk WHERE bai_id=?', id);
        this.sql.exec('DELETE FROM bai WHERE id=?', id);
        return json({ ok: true });
      }
      if (duong[1] === 'anh' && m === 'POST') {
        const kieu = (req.headers.get('content-type') || '').split(';')[0];
        if (!['image/webp', 'image/jpeg', 'image/png'].includes(kieu)) return loi('Chỉ nhận ảnh JPG, PNG hoặc WebP.');
        const du_lieu = await req.arrayBuffer();
        if (!du_lieu.byteLength || du_lieu.byteLength > ANH_TOI_DA) return loi('Ảnh quá lớn.');
        const id = ngauNhien(16);
        this.sql.exec('INSERT INTO anh VALUES (?,?,?,?)', id, kieu, du_lieu, new Date().toISOString());
        return json({ ok: true, id });
      }
      if (duong[1] === 'dang-ky' && duong[2] && m === 'GET') {
        return json({ dk: this.sql.exec('SELECT * FROM dk WHERE bai_id=? ORDER BY id', parseInt(duong[2], 10)).toArray() });
      }
      if (duong[1] === 'dang-ky' && duong[2] && m === 'DELETE') {
        this.sql.exec('DELETE FROM dk WHERE id=?', parseInt(duong[2], 10));
        return json({ ok: true });
      }
      return loi('Không có đường này.', 404);
    } catch (e) {
      return loi('Có lỗi, xin thử lại.', 500);
    }
  }
}
