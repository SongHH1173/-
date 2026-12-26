# -*- coding: utf-8 -*-
"""v51 신규 13종 데이터 (2026-12-27 확인분).

국내 3종(편의점 신상·인기 미수록):
  오뚜기 딥 까르보 진짬뽕 (GS25 단독·2026-10-14·110g 505kcal·나트륨 1,460mg(73%)·2,000원)
  삼양 맵탱 쿨스파이시 비빔면 김치맛 (2025-03-27·134g 545kcal·1,220mg·편의점 1,400원)
  오뚜기 진라면 약매 큰컵 (110g 495kcal·CU·GS25 1,600원·나트륨 미확인)
일본 5종(2026-12-28~2027-01-11 신제품, 나트륨은 日 食塩相当量(g)×393 환산):
  에이스콕 오토리요세 NIPPON 홋카이도 하나사키가니 다시 쇼유 라멘 (2027-01-04·63g 268kcal·식염 4.0g·255엔)
  에이스콕 오토리요세 NIPPON 미에 이세에비 다시 미소 라멘 (2027-01-04·63g 268kcal·식염 4.0g·255엔)
  에이스콕 오토리요세 NIPPON 아오모리 오마 참치다시 시오 라멘 (2027-01-04·250kcal·255엔·중량/나트륨 미확인)
  에이스콕 슈퍼컵 1.5배 시비레 탄탄멘 (2027-01-11·298엔·열량/나트륨/중량 미확인)
  명성 잇페이짱 요이세 야키소바 대성 홍백마요 합전 (2026-12-28·179g(면 130g)·368엔·열량/나트륨 미확인)
해외 5종:
  닛신 컵누들 윙 스파이시 버팔로 랜치 (미국·85g 380kcal·1,180mg·$1.18·2026-01-21)
  닛신 컵누들 윙 갈릭 파르메산 (미국·85g 380kcal·1,130mg·$1.18·2026-01-21)
  미 세답 컵 고렝 뻐다스 디나밋 (인도네시아·83g·Rp5,700·열량/나트륨 미확인)
  CJ 오야! 미쿠아 아얌 바왕 (인도네시아·68g·Rp4,800·2026-12·열량/나트륨 미확인)
  하오하오 프리미엄 미 트론 사떼 똠 떡 (베트남·87g·7,000동·열량/나트륨 미확인)

확인되지 않은 값(열량·나트륨·출시일·가격 등)은 비워 둔다.
"""

ITEMS = [
  # ---------------------------------------------------------------
  # 국내 3종
  # ---------------------------------------------------------------
  dict(id="ottogi-deep-carbonara-jin-jjamppong", ko="오뚜기 딥 까르보 진짬뽕",
       en="Ottogi Deep Carbonara Jin Jjamppong",
       brand_ko="오뚜기", brand_en="Ottogi", country="KR", cat="soup", formats=["cup"],
       poster="images/ottogi-deep-carbonara-jin-jjamppong.jpg", posterFrom="다누리 카탈로그 제품컷", tone="#E86A9A",
       taste=dict(heat=2, salt=4, savor=4, nutty=4, sweet=2, body=5, noodle=4, arom=3),
       price=dict(bag=None, cup=2000), released="2026-10-14",
       desc=dict(
         ko="오뚜기 진짬뽕에 체다 치즈의 고소함을 더한 GS25 단독 대컵 컵라면. 2026년 10월 14일 출시, 약 1년간 개발했다. 진짬뽕의 불향과 매콤함은 살리되 치즈 풍미를 앞세워 꾸덕하게 즐기는 스타일. 110g 505kcal·나트륨 1,460mg(1일 기준치 73%). 분말스프·치즈 별첨스프·유성스프 3봉. 전자레인지 조리만 가능(1,000W 2분, 700W 2분 30초). GS25 2,000원.",
         en="Ottogi's Jin Jjamppong with Cheddar cheese, a GS25-exclusive large cup launched 14 October 2026 after about a year of development. Keeps the smoky heat of Jin Jjamppong but leads with cheesy richness in a thick, sticky style. 110 g, 505 kcal, 1,460 mg sodium (73% of the daily value). Three sachets (powder, cheese, seasoned oil); microwave only (1,000 W for 2 min). ₩2,000 at GS25.",
         zh="不倒翁真海鲜面加入切达奶酪的GS25独家大杯杯面，2026年10月14日上市，历时约一年开发。保留真海鲜面的锅气与微辣，突出奶酪浓郁、酱汁浓稠。110克、505千卡、钠1,460毫克（每日参考值73%）。含粉包、奶酪包、油包共3包，仅可微波加热（1000W 2分钟）。GS25售价2,000韩元。",
         ja="オットギ真ジャムポンにチェダーチーズのコクを加えたGS25限定の大盛カップ麺。2026年10月14日発売、約1年の開発。真ジャムポンの香ばしい辛さは残しつつチーズの風味を前面に出したとろみのある味わい。110g・505kcal・ナトリウム1,460mg（1日基準値の73%）。粉末・チーズ・調味油の3袋入り。電子レンジ調理のみ（1000Wで2分）。GS25で2,000ウォン。",
         th="บะหมี่กึ่งสำเร็จรูปถ้วยใหญ่ Jin Jjamppong รสเผ็ดแบบออตโตกิผสมเชดดาร์ชีส ขายเฉพาะที่ GS25 เปิดตัว 14 ตุลาคม 2026 พัฒนาราว 1 ปี ยังคงกลิ่นเผาของจัมปงแต่เน้นความเข้มข้นของชีสแบบซอสข้น 110 กรัม 505 กิโลแคลอรี โซเดียม 1,460 มก. (73% ของเกณฑ์ต่อวัน) ตัวซอง 3 ซอง ใช้ไมโครเวฟเท่านั้น (1000W 2 นาที) ราคา 2,000 วอนที่ GS25",
         vi="Mì ly lớn Jin Jjamppong của Ottogi thêm phô mai Cheddar, độc quyền tại GS25, ra mắt ngày 14/10/2026 sau khoảng 1 năm phát triển. Giữ vị cay thơm khói đặc trưng của Jjamppong nhưng nổi bật hương phô mai béo ngậy, nước sốt sánh. 110 g, 505 kcal, natri 1.460 mg (73% giá trị hằng ngày). Ba gói gia vị; chỉ dùng lò vi sóng (1000 W trong 2 phút). Giá 2.000 won tại GS25.",
         es="Jin Jjamppong de Ottogi con queso Cheddar, taza grande exclusiva de GS25 lanzada el 14 de octubre de 2026 tras casi un año de desarrollo. Mantiene el toque ahumado y picante de Jin Jjamppong pero destaca por su cremosidad de queso y salsa espesa. 110 g, 505 kcal, 1.460 mg de sodio (73% del valor diario). Tres sobres; solo microondas (1.000 W, 2 min). 2.000 wones en GS25."),
       points=dict(ko=["GS25 단독 대컵, 2026-10-14 출시", "진짬뽕 + 체다 치즈 꾸덕 불향 매콤", "110g 505kcal·나트륨 1,460mg, 2,000원"],
                   en=["GS25-exclusive large cup, launched 2026-10-14", "Jin Jjamppong with Cheddar cheese, smoky and thick", "110 g, 505 kcal, 1,460 mg sodium; ₩2,000"]),
       reviews=[("치즈라면팬", 4, 3, "체다 풍미가 진해서 꾸덕하게 비벼 먹기 좋아요.", "Strong Cheddar flavour — nice and thick."),
                ("진짬뽕단골", 3, 3, "진짬뽕의 얼큰함보다 치즈가 앞서요.", "Cheese leads more than the spicy jjamppong kick."),
                ("GS25헌터", 4, 2, "전자레인지 2분이면 완성, 2,000원이면 괜찮아요.", "Two minutes in the microwave for ₩2,000 — fair.")]),

  dict(id="samyang-maepteng-cool-spicy-bibim-kimchi", ko="삼양 맵탱 쿨스파이시 비빔면 김치맛",
       en="Samyang Maeptaeng Cool Spicy Bibim Kimchi",
       brand_ko="삼양", brand_en="Samyang", country="KR", cat="mix", formats=["bag"],
       poster="images/samyang-maepteng-cool-spicy-bibim-kimchi.jpg", posterFrom="삼양식품 공식 제품컷", tone="#19B5A5",
       taste=dict(heat=4, salt=3, savor=3, nutty=1, sweet=2, body=3, noodle=4, arom=4),
       price=dict(bag=1400, cup=None), released="2025-03-27",
       desc=dict(
         ko="삼양 맵탱 브랜드의 첫 비빔면. 특제 고추장 소스에 동남아 '큐베브 후추'의 시원한 매운맛, 김치와 야채 후레이크를 듬뿍 넣었다. 2025년 3월 27일 출시, 134g 545kcal·나트륨 1,220mg. 편의점 가격 1,400원. 패키지에 삼양의 매운맛 지표 '스파이시 펜타곤'이 들어 있다.",
         en="The first bibim (mixed) noodle from Samyang's Maeptaeng line. A special gochujang sauce with the cool heat of Southeast Asian cubeb pepper, plus plenty of kimchi and vegetable flakes. Launched 27 March 2025; 134 g, 545 kcal, 1,220 mg sodium; ₩1,400 at convenience stores. The pack carries Samyang's 'Spicy Pentagon' heat chart.",
         zh="三养魔鬼品牌首款拌面。特制辣椒酱加入东南亚荜澄茄胡椒的清凉辣味，并放入大量泡菜与蔬菜碎。2025年3月27日上市，134克、545千卡、钠1,220毫克，便利店售价1,400韩元。包装印有三养的辣度指标“辣味五边形”。",
         ja="三養「メプテン」ブランド初の混ぜ麺。特製コチュジャンだれに東南アジアのクベバ胡椒の爽やかな辛さ、キムチと野菜フレークをたっぷり。2025年3月27日発売、134g・545kcal・ナトリウム1,220mg。コンビニ価格1,400ウォン。パッケージに三養の辛さ指標「スパイシーペンタゴン」付き。",
         th="บะหมี่แห้งแบบคลุก(first) ของแบรนด์ Maeptaeng จากซัมยาง ซอสโคชูจังพิเศษผสมความเผ็ดสดชื่นของพริกไทยคูเบบจากเอเชียตะวันออกเฉียงใต้ ใส่กิมจิและผักแห้งเต็มที่ เปิดตัว 27 มีนาคม 2025 134 กรัม 545 กิโลแคลอรี โซเดียม 1,220 มก. ราคาร้านสะดวกซื้อ 1,400 วอน กล่องมีแผนภูมิความเผ็ด Spicy Pentagon",
         vi="Mì trộn đầu tiên của dòng Maeptaeng nhà Samyang. Sốt gochujang đặc biệt kết hợp vị cay mát của tiêu cubeb Đông Nam Á, cùng nhiều kimchi và rau sấy. Ra mắt 27/3/2025; 134 g, 545 kcal, natri 1.220 mg; giá 1.400 won tại cửa hàng tiện lợi. Trên bao bì có biểu đồ độ cay Spicy Pentagon của Samyang.",
         es="El primer fideo mezclado de la línea Maeptaeng de Samyang. Salsa especial de gochujang con el picante refrescante de la pimienta cubeba del sudeste asiático, con abundante kimchi y verduras secas. Lanzado el 27 de marzo de 2025; 134 g, 545 kcal, 1.220 mg de sodio; 1.400 wones en tiendas de conveniencia. Incluye la gráfica de picante Spicy Pentagon."),
       points=dict(ko=["삼양 맵탱 첫 비빔면, 2025-03-27 출시", "고추장 소스 + 큐베브 후추 + 김치 후레이크", "134g 545kcal·나트륨 1,220mg, 1,400원"],
                   en=["Samyang's first Maeptaeng bibim noodle, 2025-03-27", "Gochujang sauce + cubeb pepper + kimchi flakes", "134 g, 545 kcal, 1,220 mg sodium; ₩1,400"]),
       reviews=[("비빔면원픽", 4, 3, "김치 맛이 진하고 뒤에 시원한 매운맛이 돌아요.", "Bold kimchi flavour with a cool heat at the end."),
                ("매운맛등급", 4, 2, "1,400원 치고 매운 강도가 제법 있어요.", "Pretty spicy for ₩1,400."),
                ("여름면탐방", 3, 3, "큐베브 후추 향이 낯선데 자꾸 먹게 돼요.", "The cubeb aroma is unusual but keeps me coming back.")]),

  dict(id="ottogi-jin-ramen-slightly-spicy-big-cup", ko="오뚜기 진라면 약매 큰컵",
       en="Ottogi Jin Ramen Slightly Spicy (Big Cup)",
       brand_ko="오뚜기", brand_en="Ottogi", country="KR", cat="soup", formats=["cup"],
       poster="images/ottogi-jin-ramen-slightly-spicy-big-cup.jpg", posterFrom="이마트 에브리데이 제품컷", tone="#5B3E96",
       taste=dict(heat=2, salt=4, savor=4, nutty=2, sweet=2, body=3, noodle=3, arom=3),
       price=dict(bag=None, cup=1600), released="",
       desc=dict(
         ko="오뚜기 진라면 약간매운맛의 큰컵 사이즈. 매운맛·순한맛 큰컵과 같은 110g 구성으로, 맵지 않은 진한 국물을 즐기는 사람에게 맞는다. 110g 495kcal. 편의점(CU·GS25) 1,600원. 나트륨·출시일 미확인. 끓는 물 4분.",
         en="The large-cup size of Ottogi Jin Ramen Slightly Spicy — the mellow middle between the hot and mild versions, 110 g like the other big cups, with a rich broth that is not too hot. 110 g, 495 kcal; ₩1,600 at CU and GS25. Sodium and launch date unconfirmed; 4 minutes with boiling water.",
         zh="不倒翁真拉面微辣味的大杯版，与辣味、原味大杯同为110克，汤头浓郁而不太辣。110克、495千卡，CU与GS25售价1,600韩元。钠含量与上市日期未确认。沸水4分钟。",
         ja="オットギ真ラーメン微辛味の大盛カップ。辛味・マイルドの大盛カップと同じ110gで、辛すぎない濃いスープが特徴。110g・495kcal。CU・GS25で1,600ウォン。ナトリウムと発売日は未確認。熱湯4分。",
         th="เวอร์ชันถ้วยใหญ่ของ Jin Ramen รสเผ็ดน้อยของออตโตกิ ขนาด 110 กรัมเท่ากับรสเผ็ดและรสมิลด์ เวอร์ชันถ้วยใหญ่ น้ำซุปเข้มข้นแต่ไม่เผ็ดจัด 110 กรัม 495 กิโลแคลอรี ราคา 1,600 วอนที่ CU และ GS25 โซเดียมและวันเปิดตัวยังไม่ยืนยัน ชงน้ำร้อน 4 นาที",
         vi="Bản ly lớn của Jin Ramen vị hơi cay của Ottogi, cùng kích cỡ 110 g như các bản ly lớn khác, nước dùng đậm mà không quá cay. 110 g, 495 kcal; giá 1.600 won tại CU và GS25. Natri và ngày ra mắt chưa xác nhận; nước sôi 4 phút.",
         es="La versión taza grande de Jin Ramen ligeramente picante de Ottogi, de 110 g como las demás tazas grandes, con caldo intenso y poco picante. 110 g, 495 kcal; 1.600 wones en CU y GS25. Sodio y fecha de lanzamiento sin confirmar; 4 minutos con agua hirviendo."),
       points=dict(ko=["오뚜기 진라면 약간매운맛 큰컵", "110g 495kcal, CU·GS25 1,600원", "나트륨·출시일 미확인"],
                   en=["Ottogi Jin Ramen Slightly Spicy big cup", "110 g, 495 kcal; ₩1,600 at CU·GS25", "Sodium and launch date unconfirmed"]),
       reviews=[("마일드파", 4, 2, "맵찔이도 편하게 먹는 진한 진라면 국물이에요.", "A rich Jin Ramen broth even mild palates can enjoy."),
                ("큰컵파", 4, 3, "110g이라 한 끼 든든해요.", "At 110 g it's a filling meal."),
                ("오뚜기팬", 3, 3, "약매가 여름에 먹기 딱 좋아요.", "Slightly spicy is just right in summer.")]),

  # ---------------------------------------------------------------
  # 일본 5종
  # ---------------------------------------------------------------
  dict(id="acecook-otoriyose-nippon-hanasaki-crab-shoyu", ko="에이스콕 오토리요세 NIPPON 홋카이도 하나사키가니 다시 쇼유 라멘",
       en="Acecook Otoriyose NIPPON Hokkaido Hanasaki Crab Dashi Shoyu Ramen",
       brand_ko="에이스콕", brand_en="Acecook", country="JP", cat="soup", formats=["cup"],
       poster="images/acecook-otoriyose-nippon-hanasaki-crab-shoyu.jpg", posterFrom="에이스콕 공식 제품컷(3종 합성컷 크롭)", tone="#C8442C",
       taste=dict(heat=1, salt=4, savor=4, nutty=1, sweet=2, body=3, noodle=3, arom=4),
       price=dict(bag=None, cup=255), released="2027-01-04",
       desc=dict(
         ko="에이스콕 '오토리요세 NIPPON' 시리즈 제8탄. 홋카이도산 하나사키가니(대게류) 다시를 넣은 치킨 베이스 쇼유 라멘이다. 2027년 1월 4일 출시, 255엔(세전). 63g(면 50g) 268kcal·나트륨 1,572mg(식염상당량 4.0g×393 환산, 2026년판 기준). 3분. 콘·대두단백·게맛살·파가 들어 있다.",
         en="The 8th run of Acecook's Otoriyose NIPPON series. Chicken-based shoyu ramen with Hokkaido Hanasaki crab dashi. Launched 4 January 2027 at ¥255 before tax. 63 g (50 g noodles), 268 kcal, 1,572 mg sodium (4.0 g salt equivalent × 393, per the 2026 edition). 3 minutes; toppings of corn, soy protein, crab stick and green onion.",
         zh="Acecook“宅配NIPPON”系列第8弹。添加北海道产花咲蟹高汤的鸡肉酱油拉面，2027年1月4日上市，255日元（税前）。63克（面50克）、268千卡、钠1,572毫克（食盐相当量4.0克×393换算，按2026年版）。3分钟，配玉米、大豆蛋白、蟹味棒与葱。",
         ja="エースコック「お取り寄せNIPPON」第8弾。北海道産花咲ガニだしを加えたチキンベースの醤油ラーメン。2027年1月4日発売、255円（税別）。63g（めん50g）・268kcal・ナトリウム1,572mg（食塩相当量4.0g×393換算、2026年版基準）。3分。コーン・大豆たん白・カニ風かまぼこ・ねぎ入り。",
         th="ซีรีส์ Otoriyose NIPPON ครั้งที่ 8 ของเอซคุก ราเมนโชยุน้ำซุปไก่ใส่ดาชิปูฮานาซากิจากฮอกไกโด เปิดตัว 4 มกราคม 2027 ราคา 255 เยนก่อนภาษี 63 กรัม (เส้น 50 กรัม) 268 กิโลแคลอรี โซเดียม 1,572 มก. (เกลือ 4.0 ก.×393, อิงรุ่นปี 2026) ชง 3 นาที ใส่ข้าวโพด โปรตีนถั่วเหลือง ปูอัด และต้นหอม",
         vi="Phần thứ 8 của dòng Otoriyose NIPPON nhà Acecook. Mì shoyu nước dùng gà với dashi cua Hanasaki từ Hokkaido. Ra mắt 4/1/2027, giá 255 yên chưa thuế. 63 g (mì 50 g), 268 kcal, natri 1.572 mg (muối tương đương 4,0 g × 393, theo bản 2026). 3 phút; topping bắp, đạm đậu nành, thanh cua và hành lá.",
         es="La octava entrega de la serie Otoriyose NIPPON de Acecook. Ramen shoyu con caldo de pollo y dashi de cangrejo Hanasaki de Hokkaido. Lanzado el 4 de enero de 2027 por 255 yenes sin impuestos. 63 g (50 g de fideos), 268 kcal, 1.572 mg de sodio (4,0 g de sal equivalente × 393, edición 2026). 3 minutos; con maíz, proteína de soja, palito de cangrejo y cebolleta."),
       points=dict(ko=["오토리요세 NIPPON 제8탄, 2027-01-04·255엔", "홋카이도 하나사키가니 다시 + 치킨 쇼유", "63g 268kcal·나트륨 1,572mg(식염 4.0g 환산)"],
                   en=["Otoriyose NIPPON #8, 2027-01-04, ¥255", "Hokkaido Hanasaki crab dashi + chicken shoyu", "63 g, 268 kcal, 1,572 mg sodium (4.0 g salt)"]),
       reviews=[("게다시덕후", 4, 2, "게 향이 은은하게 퍼지고 국물이 깔끔해요.", "Gentle crab aroma with a clean broth."),
                ("일본한정픽", 4, 3, "63g이라 가볍게 먹기 좋아요.", "At 63 g it's a light cup."),
                ("라면수집가", 4, 2, "패키지 그림이 예뻐서 모으고 싶어요.", "The package art is lovely enough to collect.")]),

  dict(id="acecook-otoriyose-nippon-ise-ebi-miso", ko="에이스콕 오토리요세 NIPPON 미에 이세에비 다시 미소 라멘",
       en="Acecook Otoriyose NIPPON Mie Ise Lobster Miso Ramen",
       brand_ko="에이스콕", brand_en="Acecook", country="JP", cat="soup", formats=["cup"],
       poster="images/acecook-otoriyose-nippon-ise-ebi-miso.jpg", posterFrom="에이스콕 공식 제품컷(3종 합성컷 크롭)", tone="#B58B2A",
       taste=dict(heat=1, salt=4, savor=5, nutty=2, sweet=2, body=4, noodle=3, arom=4),
       price=dict(bag=None, cup=255), released="2027-01-04",
       desc=dict(
         ko="에이스콕 '오토리요세 NIPPON' 제8탄의 미소 라멘. 미에현산 이세에비(이세해로) 다시를 포크 베이스 미소 국물에 넣었다. 2027년 1월 4일 출시, 255엔(세전). 63g(면 50g) 268kcal·나트륨 1,572mg(식염상당량 4.0g×393 환산). 3분. 홍생강 튀김·참깨·대두단백·파가 들어 있다.",
         en="The miso ramen of Acecook's Otoriyose NIPPON 8th run. Pork-based miso broth with Mie Ise lobster dashi. Launched 4 January 2027 at ¥255 before tax. 63 g (50 g noodles), 268 kcal, 1,572 mg sodium (4.0 g salt equivalent × 393). 3 minutes; topped with red-ginger tempura bits, sesame, soy protein and green onion.",
         zh="Acecook“宅配NIPPON”第8弹的味噌拉面。猪肉味噌汤底加入三重县产伊势龙虾高汤，2027年1月4日上市，255日元（税前）。63克（面50克）、268千卡、钠1,572毫克（食盐相当量4.0克×393换算）。3分钟，配红姜天妇罗碎、芝麻、大豆蛋白与葱。",
         ja="エースコック「お取り寄せNIPPON」第8弾のみそラーメン。三重県産伊勢海老だしをポークベースのみそスープに合わせた。2027年1月4日発売、255円（税別）。63g（めん50g）・268kcal・ナトリウム1,572mg（食塩相当量4.0g×393換算）。3分。紅しょうが入り揚げ玉・ごま・大豆たん白・ねぎ入り。",
         th="ราเมนมิโซะในซีรีส์ Otoriyose NIPPON ครั้งที่ 8 ของเอซคุก น้ำซุปมิโซะฐานหมูใส่ดาชิกุ้งมังกรอิเซะจากจังหวัดมิเอะ เปิดตัว 4 มกราคม 2027 ราคา 255 เยนก่อนภาษี 63 กรัม (เส้น 50 กรัม) 268 กิโลแคลอรี โซเดียม 1,572 มก. (เกลือ 4.0 ก.×393) ชง 3 นาที ใส่ขิงแดงทอด งา โปรตีนถั่วเหลือง และต้นหอม",
         vi="Mì miso trong phần thứ 8 của Otoriyose NIPPON nhà Acecook. Nước dùng miso gốc thịt heo với dashi tôm hùm Ise từ tỉnh Mie. Ra mắt 4/1/2027, giá 255 yên chưa thuế. 63 g (mì 50 g), 268 kcal, natri 1.572 mg (muối tương đương 4,0 g × 393). 3 phút; topping gừng hồng chiên giòn, vừng, đạm đậu nành và hành lá.",
         es="El ramen miso de la octava entrega de Otoriyose NIPPON de Acecook. Caldo miso con base de cerdo y dashi de langosta Ise de Mie. Lanzado el 4 de enero de 2027 por 255 yenes sin impuestos. 63 g (50 g de fideos), 268 kcal, 1.572 mg de sodio (4,0 g de sal equivalente × 393). 3 minutos; con jengibre rojo frito, sésamo, proteína de soja y cebolleta."),
       points=dict(ko=["오토리요세 NIPPON 제8탄, 2027-01-04·255엔", "미에 이세에비 다시 + 포크 미소", "63g 268kcal·나트륨 1,572mg(식염 4.0g 환산)"],
                   en=["Otoriyose NIPPON #8, 2027-01-04, ¥255", "Mie Ise lobster dashi + pork miso", "63 g, 268 kcal, 1,572 mg sodium (4.0 g salt)"]),
       reviews=[("미소램버", 4, 3, "새우 향이 진하게 올라오고 미소도 진해요.", "Rich lobster aroma and a deep miso flavour."),
                ("해물라면팬", 4, 2, "62g이라 양은 적지만 국물은 알차요.", "Small at 63 g, but the broth is full-flavoured."),
                ("재출시기다림", 5, 3, "작년에 좋았는데 다시 나와서 반가워요.", "Loved it last year — glad it's back.")]),

  dict(id="acecook-otoriyose-nippon-oma-tuna-shio", ko="에이스콕 오토리요세 NIPPON 아오모리 오마 참치다시 시오 라멘",
       en="Acecook Otoriyose NIPPON Aomori Oma Tuna Shio Ramen",
       brand_ko="에이스콕", brand_en="Acecook", country="JP", cat="soup", formats=["cup"],
       poster="images/acecook-otoriyose-nippon-oma-tuna-shio.jpg", posterFrom="에이스콕 공식 제품컷(3종 합성컷 크롭)", tone="#3F4E9A",
       taste=dict(heat=1, salt=4, savor=4, nutty=1, sweet=1, body=3, noodle=3, arom=4),
       price=dict(bag=None, cup=255), released="2027-01-04",
       desc=dict(
         ko="에이스콕 '오토리요세 NIPPON' 제8탄에서 처음 선보이는 시오 라멘. 아오모리현 오마산 참치(마구로) 다시를 치킨 베이스 국물에 넣었다. 2027년 1월 4일 출시, 255엔(세전). 250kcal(시식 기준). 중량·나트륨 미확인. 3분. 대두단백·부샤(麩)·계란·파가 들어 있다.",
         en="The first shio ramen in Acecook's Otoriyose NIPPON 8th run. Chicken-based broth with dashi from Oma tuna of Aomori. Launched 4 January 2027 at ¥255 before tax. 250 kcal (tasting report). Weight and sodium unconfirmed. 3 minutes; with soy protein, wheat gluten (fu), egg and green onion.",
         zh="Acecook“宅配NIPPON”第8弹首次推出的盐味拉面。鸡肉汤底加入青森县大间产金枪鱼高汤，2027年1月4日上市，255日元（税前）。250千卡（试吃报告）。克重与钠未确认。3分钟，配大豆蛋白、面筋、鸡蛋与葱。",
         ja="エースコック「お取り寄せNIPPON」第8弾で初登場の塩ラーメン。青森県大間産まぐろだしをチキンベースのスープに合わせた。2027年1月4日発売、255円（税別）。250kcal（試食記事）。内容量・ナトリウム未確認。3分。大豆たん白・麩・卵・ねぎ入り。",
         th="ราเมนซิโอครั้งแรกในซีรีส์ Otoriyose NIPPON ครั้งที่ 8 ของเอซคุก น้ำซุปฐานไก่ใส่ดาชิทูน่าจากโอมาซึ่งเป็นทูน่าชื่อดังของอาโอโมริ เปิดตัว 4 มกราคม 2027 ราคา 255 เยนก่อนภาษี 250 กิโลแคลอรี (จากบทรีวิว) น้ำหนักและโซเดียมยังไม่ยืนยัน ชง 3 นาที ใส่โปรตีนถั่วเหลือง ฟู ไข่ และต้นหอม",
         vi="Mì shio lần đầu xuất hiện trong phần thứ 8 của Otoriyose NIPPON nhà Acecook. Nước dùng gốc gà với dashi cá ngừ Ōma của Aomori. Ra mắt 4/1/2027, giá 255 yên chưa thuế. 250 kcal (theo bài nếm thử). Khối lượng và natri chưa xác nhận. 3 phút; topping đạm đậu nành, bánh mì gluten, trứng và hành lá.",
         es="El primer ramen shio de la octava entrega de Otoriyose NIPPON de Acecook. Caldo con base de pollo y dashi de atún de Ōma (Aomori). Lanzado el 4 de enero de 2027 por 255 yenes sin impuestos. 250 kcal (según la cata). Peso y sodio sin confirmar. 3 minutos; con proteína de soja, gluten (fu), huevo y cebolleta."),
       points=dict(ko=["오토리요세 NIPPON 제8탄 첫 시오, 2027-01-04·255엔", "아오모리 오마 참치다시 + 치킨 시오", "250kcal, 중량·나트륨 미확인"],
                   en=["First shio in Otoriyose NIPPON #8, 2027-01-04, ¥255", "Aomori Oma tuna dashi + chicken shio", "250 kcal; weight and sodium unconfirmed"]),
       reviews=[("시오파", 4, 2, "가쓰오 같은 참치 향이 은은하게 나요.", "A gentle dried-tuna aroma."),
                ("오마투어", 4, 3, "참치 다시 치고 국물이 깔끔해요.", "Clean broth with a clear tuna dashi note."),
                ("신제품체크", 3, 2, "면이 조금 밍밍한 느낌이에요.", "The noodles feel a little plain.")]),

  dict(id="acecook-supercup-1-5-shibire-tantanmen", ko="에이스콕 슈퍼컵 1.5배 시비레 탄탄멘",
       en="Acecook Super Cup 1.5x Shibire Tantanmen",
       brand_ko="에이스콕", brand_en="Acecook", country="JP", cat="soup", formats=["cup"],
       poster="images/acecook-supercup-1-5-shibire-tantanmen.jpg", posterFrom="에이스콕 공식 제품컷", tone="#C62828",
       taste=dict(heat=4, salt=4, savor=5, nutty=5, sweet=2, body=5, noodle=4, arom=4),
       price=dict(bag=None, cup=298), released="2027-01-11",
       desc=dict(
         ko="에이스콕 '슈퍼컵 1.5배' 시리즈의 산초 탄탄멘. 포크 베이스에 참깨 페이스트와 두반장을 살리고 화자오(산초)의 향과 마비감을 강하게 넣었다. 2027년 1월 11일 출시, 298엔(세전). 고기 소보로·참깨·파·고추가 들어 있다. 3분, 물 500ml. 중량·열량·나트륨 미확인.",
         en="A Sichuan-pepper tantanmen from Acecook's Super Cup 1.5x line. Pork base with sesame paste and doubanjiang, with a strong aroma and tingling numbing kick of Sichuan pepper. Launched 11 January 2027 at ¥298 before tax. Topped with minced meat, sesame, green onion and chili. 3 minutes, 500 ml water. Weight, calories and sodium unconfirmed.",
         zh="Acecook“Super Cup 1.5倍”系列的花椒担担面。猪肉汤底加入芝麻酱与豆瓣酱，突出花椒的香气与麻感。2027年1月11日上市，298日元（税前）。配肉末、芝麻、葱与辣椒。3分钟，加水500毫升。克重、热量与钠未确认。",
         ja="エースコック「スーパーカップ1.5倍」の花椒しびれ担々麺。ポークベースに練りごま・豆板醤、花椒の香りとしびれを強くきかせた。2027年1月11日発売、298円（税別）。肉そぼろ・ごま・ねぎ・唐辛子入り。3分、お湯500ml。内容量・カロリー・ナトリウム未確認。",
         th="ตันตันเมน STD Sichuan pepper ของเอซคุก ซีรีส์ Super Cup 1.5x น้ำซุปฐานหมูใส่ซอสงาและเต้าบ่านเจี้ยง เน้นกลิ่นและความชาซิงของพริกฮวาเจียว เปิดตัว 11 มกราคม 2027 ราคา 298 เยนก่อนภาษี ใส่หมูสับ งา ต้นหอม และพริก ชง 3 นาที น้ำ 500 มล. น้ำหนัก แคลอรี และโซเดียมยังไม่ยืนยัน",
         vi="Tantanmen vị tiêu Tứ Xuyên của dòng Super Cup 1.5x nhà Acecook. Nước dùng gốc thịt heo với bơ vừng và đậu tương cay, kèm hương thơm và vị tê mạnh của tiêu Tứ Xuyên. Ra mắt 11/1/2027, giá 298 yên chưa thuế. Topping thịt băm, vừng, hành lá và ớt. 3 phút, 500 ml nước. Khối lượng, calo và natri chưa xác nhận.",
         es="Tantanmen con pimienta de Sichuan de la línea Super Cup 1.5x de Acecook. Base de cerdo con pasta de sésamo y doubanjiang, con un fuerte aroma y hormigueo de pimienta de Sichuan. Lanzado el 11 de enero de 2027 por 298 yenes sin impuestos. Con carne picada, sésamo, cebolleta y guindilla. 3 minutos, 500 ml de agua. Peso, calorías y sodio sin confirmar."),
       points=dict(ko=["슈퍼컵 1.5배 시비레 탄탄멘, 2027-01-11·298엔", "참깨 페이스트 + 두반장 + 화자오 마비감", "3분·물 500ml, 열량·나트륨 미확인"],
                   en=["Super Cup 1.5x Shibire Tantanmen, 2027-01-11, ¥298", "Sesame paste + doubanjiang + Sichuan pepper", "3 min, 500 ml water; calories/sodium unconfirmed"]),
       reviews=[("마라팬", 5, 3, "화자오 향이 진해서 진짜 탄탄멘 같아요.", "Strong Sichuan pepper — tastes like real tantanmen."),
                ("매운3단계", 4, 2, "매운기보다는 마비감이 핵심이에요.", "The numbing sensation is the point, not pure heat."),
                ("슈퍼컵덕후", 4, 3, "1.5배라 양이 넉넉해요.", "1.5x size is plenty.")]),

  dict(id="myojo-ippei-chan-omori-kohaku-mayo", ko="명성 잇페이짱 요이세 야키소바 대성 홍백마요 합전",
       en="Myojo Ippei-chan Yomise no Yakisoba Oomori Kohaku Mayonnaise Gassen",
       brand_ko="명성", brand_en="Myojo", country="JP", cat="stir", formats=["cup"],
       poster="images/myojo-ippei-chan-omori-kohaku-mayo.jpg", posterFrom="명성 공식 제품컷", tone="#D32F2F",
       taste=dict(heat=2, salt=4, savor=4, nutty=3, sweet=3, body=4, noodle=4, arom=3),
       price=dict(bag=None, cup=368), released="2026-12-28",
       desc=dict(
         ko="연말연시 한정 대성 잇페이짱 야키소바. 붉은 홍쇼가향 마요와 흰 겨자마요, 붉은 새우튀김알과 흰 간장튀김알로 홍백을 냈다. 2026년 12월 28일 출시, 368엔(세전). 179g(면 130g). 캐베츠·돼지고기 다이스가 들어 있다. 열량·나트륨 미확인. 3분, 물 770ml.",
         en="A year-end limited Oomori Ippei-chan yakisoba. Two special mayos — red shiso-ginger flavour and white mustard mayo — with red shrimp and white soy tempura bits for a red-and-white look. Launched 28 December 2026 at ¥368 before tax. 179 g (130 g noodles); cabbage and pork dice. Calories and sodium unconfirmed. 3 minutes, 770 ml water.",
         zh="年末年初限定大份一平夜店炒面。用红色红姜风味蛋黄酱与白色芥末蛋黄酱、红色虾天妇罗碎与白色酱油天妇罗碎营造红白配色。2026年12月28日上市，368日元（税前）。179克（面130克），配卷心菜与猪肉丁。热量与钠未确认。3分钟，加水770毫升。",
         ja="年末年始限定の大盛一平ちゃん夜店の焼そば。紅しょうが風味マヨと白いからしマヨ、紅あげ玉（えび）と白あげ玉（醤油）で紅白を演出。2026年12月28日発売、368円（税別）。179g（めん130g）。キャベツ・豚肉ダイス入り。カロリー・ナトリウム未確認。3分、お湯770ml。",
         th="ยากิโซบะ Ippei-chan サイズใหญ่รุ่นจำกัดช่วงสิ้นปี-ต้นปี ใช้มายองเนสพิเศษสองสี สีแดงรสขิงดองและสีขาวรสมัสตาร์ด พร้อมเทมปุระกุ้งแดงและเทมปุระซีอิ๊วขาว เปิดตัว 28 ธันวาคม 2026 ราคา 368 เยนก่อนภาษี 179 กรัม (เส้น 130 กรัม) ใส่กะหล่ำปลีและหมูหั่นเต๋า แคลอรีและโซเดียมยังไม่ยืนยัน ชง 3 นาที น้ำ 770 มล.",
         vi="Yakisoba Ippei-chan cỡ lớn giới hạn dịp cuối năm. Hai loại mayonnaise đặc biệt — vị gừng đỏ và mù tạt trắng — cùng tempura tôm đỏ và tempura nước tương trắng tạo màu đỏ–trắng. Ra mắt 28/12/2026, giá 368 yên chưa thuế. 179 g (mì 130 g); bắp cải và thịt heo hạt lựu. Calo và natri chưa xác nhận. 3 phút, 770 ml nước.",
         es="Yakisoba Ippei-chan Oomori edición limitada de fin de año. Dos mayonesas especiales —sabor jengibre rojo y mostaza blanca— con tempura de gamba roja y de soja blanca para el efecto rojo y blanco. Lanzado el 28 de diciembre de 2026 por 368 yenes sin impuestos. 179 g (130 g de fideos); col y dados de cerdo. Calorías y sodio sin confirmar. 3 minutos, 770 ml de agua."),
       points=dict(ko=["명성 잇페이짱 대성 홍백마요 합전, 2026-12-28·368엔", "홍쇼가향 마요 + 흰 겨자마요, 홍백 튀김알", "179g(면 130g), 열량·나트륨 미확인"],
                   en=["Myojo Ippei-chan Oomori Kohaku Mayo Gassen, 2026-12-28, ¥368", "Red ginger mayo + white mustard mayo, red/white tempura bits", "179 g (130 g noodles); calories/sodium unconfirmed"]),
       reviews=[("연말한정픽", 4, 2, "홍백 비주얼이 예쁘고 마요가 두 배라 꾸덕해요.", "Pretty red-and-white look and double mayo richness."),
                ("야키소바팬", 4, 3, "일반 대성보다 마요 맛이 더 진해요.", "More mayo-forward than the regular Oomori."),
                ("일본편의점", 4, 2, "3분이면 완성되는 게 편해요.", "Ready in three minutes — convenient.")]),

  # ---------------------------------------------------------------
  # 해외 5종
  # ---------------------------------------------------------------
  dict(id="nissin-cup-noodles-wings-spicy-buffalo-ranch-us", ko="닛신 컵누들 윙 스파이시 버팔로 랜치 (미국)",
       en="Nissin Cup Noodles Wings Spicy Buffalo with Ranch (US)",
       brand_ko="닛신", brand_en="Nissin", country="US", cat="stir", formats=["cup"],
       poster="images/nissin-cup-noodles-wings-spicy-buffalo-ranch-us.jpg", posterFrom="미국 판매처 제품컷", tone="#1E88E5",
       taste=dict(heat=4, salt=5, savor=4, nutty=2, sweet=2, body=4, noodle=3, arom=4),
       price=dict(bag=None, cup=1.18), released="2026-01-21",
       desc=dict(
         ko="미국 월마트 한정 한정판 컵누들. 버팔로 소스의 매콤함에 랜치의 크리미함을 더한 무국물 '윙' 스타일 라면이다. 85g(3oz) 380kcal·나트륨 1,180mg. $1.18, 2026년 1월 21일 판매 시작. 전자레인지 조리, MSG·인공향료 무첨가. 냉동 치킨윙 대신 간편하게 즐기는 콘셉트.",
         en="A limited-edition Cup Noodles exclusive to Walmart in the US. A soupless 'wings' style ramen with the heat and tang of buffalo sauce balanced by creamy ranch. 85 g (3 oz), 380 kcal, 1,180 mg sodium. $1.18, on sale from 21 January 2026. Microwavable, no added MSG or artificial flavours — a mess-free take on chicken wings.",
         zh="美国沃尔玛限定版合味道。水牛城辣酱的酸辣搭配牧场沙拉的奶香，做成无汤“鸡翅”风味拉面。85克（3盎司）、380千卡、钠1,180毫克。1.18美元，2026年1月21日开售。微波加热，不添加味精与人工香精。",
         ja="米国ウォルマート限定のカップヌードル。バッファローソースの辛さにランチドレッシングのクリーミーさを合わせた汁なし「ウィングス」風。85g（3oz）・380kcal・ナトリウム1,180mg。1.18ドル、2026年1月21日販売開始。電子レンジ対応、MSG・人工香料不使用。",
         th="Cup Noodles รุ่นจำกัดเฉพาะวอลมาร์ตในสหรัฐฯ บะหมี่แห้งสไตล์ปีกไก่ รสซอสบัฟฟาโลเผ็ดผสมความครีมมี่ของซอสแรนช์ 85 กรัม (3 ออนซ์) 380 กิโลแคลอรี โซเดียม 1,180 มก. ราคา 1.18 ดอลลาร์ เริ่มขาย 21 มกราคม 2026 ใช้ไมโครเวฟได้ ไม่ใส่ผงชูรสและกลิ่นสังเคราะห์",
         vi="Cup Noodles phiên bản giới hạn độc quyền tại Walmart (Mỹ). Mì không nước kiểu 'cánh gà' với vị cay chua của sốt buffalo hòa quyện sốt ranch béo. 85 g (3 oz), 380 kcal, natri 1.180 mg. Giá 1,18 USD, bán từ 21/1/2026. Dùng lò vi sóng, không thêm MSG hay hương liệu nhân tạo.",
         es="Cup Noodles edición limitada exclusiva de Walmart en EE. UU. Ramen sin caldo estilo 'alitas' con el picante ácido de la salsa buffalo y la cremosidad del ranch. 85 g (3 oz), 380 kcal, 1.180 mg de sodio. 1,18 USD, a la venta desde el 21 de enero de 2026. Apto para microondas, sin MSG ni sabores artificiales."),
       points=dict(ko=["미국 월마트 한정 컵누들 윙, 2026-01-21·$1.18", "버팔로 + 랜치 무국물 컵, 전자레인지", "85g 380kcal·나트륨 1,180mg"],
                   en=["US Walmart-exclusive Cup Noodles Wings, 2026-01-21, $1.18", "Buffalo + ranch soupless cup, microwavable", "85 g, 380 kcal, 1,180 mg sodium"]),
       reviews=[("버팔로팬", 4, 3, "버팔로 매운맛이 확 오고 랜치는 살짝 은은해요.", "Buffalo heat is upfront; ranch is subtle."),
                ("미국신상", 4, 2, "국물 없이 비벼 먹는 컵라면이라 편해요.", "Handy soupless cup you just mix."),
                ("윙스도전", 3, 3, "치킨윙 대신이긴 살짝 아쉬워요.", "Not quite a wing substitute, but fun.")]),

  dict(id="nissin-cup-noodles-wings-garlic-parmesan-us", ko="닛신 컵누들 윙 갈릭 파르메산 (미국)",
       en="Nissin Cup Noodles Wings Garlic Parmesan (US)",
       brand_ko="닛신", brand_en="Nissin", country="US", cat="stir", formats=["cup"],
       poster="images/nissin-cup-noodles-wings-garlic-parmesan-us.jpg", posterFrom="미국 판매처 제품컷", tone="#C9A227",
       taste=dict(heat=2, salt=5, savor=4, nutty=3, sweet=2, body=4, noodle=3, arom=4),
       price=dict(bag=None, cup=1.18), released="2026-01-21",
       desc=dict(
         ko="미국 월마트 한정 컵누들 윙 시리즈의 갈릭 파르메산. 마늘 향과 파르메산 치즈, 이탈리안 허브를 살린 무국물 '윙' 스타일 라면이다. 85g(3oz) 380kcal·나트륨 1,130mg. $1.18, 2026년 1월 21일 판매 시작. 전자레인지 조리, MSG·인공향료 무첨가.",
         en="The Garlic Parmesan flavour from the Walmart-exclusive US Cup Noodles Wings trio. A soupless 'wings' style ramen with garlic, Parmesan and Italian herbs. 85 g (3 oz), 380 kcal, 1,130 mg sodium. $1.18, on sale from 21 January 2026. Microwavable, no added MSG or artificial flavours.",
         zh="美国沃尔玛限定合味道“鸡翅”系列的大蒜帕尔马干酪味。突出大蒜、帕尔马干酪与意式香草的无汤拉面。85克（3盎司）、380千卡、钠1,130毫克。1.18美元，2026年1月21日开售。微波加热，不添加味精与人工香精。",
         ja="米国ウォルマート限定カップヌードル「ウィングス」シリーズのガーリックパルメザン。ニンニク・パルメザンチーズ・イタリアンハーブをきかせた汁なし風。85g（3oz）・380kcal・ナトリウム1,130mg。1.18ドル、2026年1月21日販売開始。電子レンジ対応、MSG・人工香料不使用。",
         th="Cup Noodles ซีรีส์ Wings รสกระเทียมพาร์เมซาน ขายเฉพาะวอลมาร์ตในสหรัฐฯ บะหมี่แห้งกลิ่นกระเทียม ชีสพาร์เมซาน และสมุนไพรอิตาเลียน 85 กรัม (3 ออนซ์) 380 กิโลแคลอรี โซเดียม 1,130 มก. ราคา 1.18 ดอลลาร์ เริ่มขาย 21 มกราคม 2026 ใช้ไมโครเวฟได้ ไม่ใส่ผงชูรสและกลิ่นสังเคราะห์",
         vi="Vị tỏi phô mai Parmesan trong bộ ba Cup Noodles Wings độc quyền tại Walmart (Mỹ). Mì không nước kiểu 'cánh gà' với tỏi, phô mai Parmesan và thảo mộc Ý. 85 g (3 oz), 380 kcal, natri 1.130 mg. Giá 1,18 USD, bán từ 21/1/2026. Dùng lò vi sóng, không thêm MSG hay hương liệu nhân tạo.",
         es="Sabor ajo y parmesano del trío Cup Noodles Wings exclusivo de Walmart en EE. UU. Ramen sin caldo estilo 'alitas' con ajo, parmesano y hierbas italianas. 85 g (3 oz), 380 kcal, 1.130 mg de sodio. 1,18 USD, a la venta desde el 21 de enero de 2026. Apto para microondas, sin MSG ni sabores artificiales."),
       points=dict(ko=["미국 월마트 한정 컵누들 윙, 2026-01-21·$1.18", "갈릭 파르메산 + 이탈리안 허브 무국물", "85g 380kcal·나트륨 1,130mg"],
                   en=["US Walmart-exclusive Cup Noodles Wings, 2026-01-21, $1.18", "Garlic Parmesan + Italian herbs, soupless", "85 g, 380 kcal, 1,130 mg sodium"]),
       reviews=[("갈릭러버", 4, 3, "마늘 향이 진해서 좋아요.", "Bold garlic aroma — love it."),
                ("치즈팬", 4, 2, "파르메산 치즈 향이 은은하게 돌아요.", "Gentle Parmesan note."),
                ("미국라면", 4, 2, "3분이면 완성되는 컵라면이에요.", "A quick three-minute cup.")]),

  dict(id="mie-sedaap-cup-goreng-pedas-dinamit-id", ko="미 세답 컵 고렝 뻐다스 디나밋 (인도네시아)",
       en="Mie Sedaap Cup Goreng Pedas Dinamit (Indonesia)",
       brand_ko="윙스푸드", brand_en="Wings Food", country="ID", cat="stir", formats=["cup"],
       poster="images/mie-sedaap-cup-goreng-pedas-dinamit-id.jpg", posterFrom="인도네시아 판매처 제품컷", tone="#E65100",
       taste=dict(heat=5, salt=4, savor=4, nutty=2, sweet=3, body=4, noodle=4, arom=4),
       price=dict(bag=None, cup=5700), released="2026-11",
       desc=dict(
         ko="윙스푸드 '미 세답 컵'의 신제품. 미 세답 고렝의 달짝지근 감칠맛에 인도네시아 고추 '카베 라위트'의 매운맛을 더한 'Spicy Fun' 콘셉트다. 83g. 패밀리마트 등 인도네시아 편의점에서 Rp5,700(행사가)에 판매, 2026년 11월경 출시. 열량·나트륨 미확인.",
         en="A new Mie Sedaap Cup from Wings Food. The sweet-savoury taste of Mie Sedaap Goreng with the heat of Indonesian bird's-eye chili (cabe rawit) — a 'Spicy Fun' concept. 83 g. Sold at Rp5,700 (promo) in Indonesian convenience stores such as Family Mart, around November 2026. Calories and sodium unconfirmed.",
         zh="Wings Food 美喜达杯面新品。在美喜达炒面的甜咸风味上加入印尼小米椒（cabe rawit）的辣味，主打“Spicy Fun”概念。83克。2026年11月前后在印尼全家等便利店以Rp5,700（促销价）销售。热量与钠未确认。",
         ja="ウィングスフード「ミー スダップ カップ」の新作。ミー スダップ ゴレンの甘辛い旨みにインドネシアのカベ・ラウィット（小粒唐辛子）の辛さを加えた「Spicy Fun」コンセプト。83g。インドネシアのファミリーマートなどでRp5,700（セール価格）、2026年11月頃発売。カロリー・ナトリウム未確認。",
         th="Mie Sedaap Cup รุ่นใหม่จากวิงส์ฟู้ด รสหวานเค็มของ Mie Sedaap Goreng ผสมความเผ็ดของพริก cabe rawit อินโดนีเซีย ภายใต้แนวคิด Spicy Fun 83 กรัม ขายในร้านสะดวกซื้ออินโดนีเซีย เช่น Family Mart ราคา Rp5,700 (ราคาโปรโมชัน) เปิดตัวราวพฤศจิกายน 2026 แคลอรีและโซเดียมยังไม่ยืนยัน",
         vi="Mie Sedaap Cup mới của Wings Food. Vị ngọt đậm của Mie Sedaap Goreng kết hợp độ cay của ớt chim cabe rawit Indonesia — ý tưởng 'Spicy Fun'. 83 g. Bán tại các cửa hàng tiện lợi Indonesia như Family Mart với giá Rp5.700 (giá khuyến mãi), ra mắt khoảng tháng 11/2026. Calo và natri chưa xác nhận.",
         es="Nuevo Mie Sedaap Cup de Wings Food. El sabor dulce-salado de Mie Sedaap Goreng con el picante del chile cabe rawit indonesio, bajo el concepto 'Spicy Fun'. 83 g. Se vende a Rp5.700 (promoción) en tiendas de conveniencia indonesias como Family Mart, hacia noviembre de 2026. Calorías y sodio sin confirmar."),
       points=dict(ko=["미 세답 컵 고렝 뻐다스 디나밋, 2026-11·Rp5,700", "미 세답 고렝 + 카베 라위트 매운맛", "83g, 열량·나트륨 미확인"],
                   en=["Mie Sedaap Cup Goreng Pedas Dinamit, 2026-11, Rp5,700", "Mie Sedaap Goreng + cabe rawit heat", "83 g; calories/sodium unconfirmed"]),
       reviews=[("인도네시아신상", 4, 3, "카베 라위트 매운맛이 확 오지만 달짝지근해요.", "Proper cabe rawit heat with a sweet edge."),
                ("매운컵팬", 4, 2, "83g이라 간식으로 딱이에요.", "83 g is just right for a snack."),
                ("고렝팬", 4, 3, "미 세답 고렝 맛이 그대로 느껴져요.", "Tastes just like Mie Sedaap Goreng.")]),

  dict(id="cj-ohya-mi-kuah-ayam-bawang-id", ko="CJ 오야! 미쿠아 아얌 바왕 (인도네시아)",
       en="CJ Ohya! Mi Kuah Ayam Bawang (Indonesia)",
       brand_ko="CJ제일제당", brand_en="CJ CheilJedang", country="ID", cat="soup", formats=["bag"],
       poster="images/cj-ohya-mi-kuah-ayam-bawang-id.jpg", posterFrom="ASTRO 제품컷", tone="#C79A1E",
       taste=dict(heat=1, salt=4, savor=4, nutty=2, sweet=3, body=3, noodle=3, arom=4),
       price=dict(bag=4800, cup=None), released="2026-12",
       desc=dict(
         ko="CJ푸드 인도네시아가 2026년 12월 선보인 K-라면 브랜드 '오야!'의 국물라면 4종 중 하나. 닭 육수에 구운 마늘 향을 살린 갈릭 치킨 수프맛이다. 68g, Rp4,800(ASTRO 할인 Rp3,800). 알파마트·인도마렛 등 인도네시아 편의점에서 판매. 열량·나트륨 미확인.",
         en="One of the four soups and stir-fries in 'Ohya!', the K-ramen brand CJ Foods Indonesia launched in December 2026. A garlic chicken soup with chicken broth and roasted garlic aroma. 68 g, Rp4,800 (Rp3,800 on ASTRO discount). Sold at Alfamart, Indomaret and other Indonesian stores. Calories and sodium unconfirmed.",
         zh="CJ Foods Indonesia 于2026年12月推出的K拉面品牌“Ohya!”四款汤面与炒面之一。鸡汤加上烤蒜香的蒜香鸡肉汤味。68克，Rp4,800（ASTRO折后Rp3,800）。在印尼Alfamart、Indomaret等便利店销售。热量与钠未确认。",
         ja="CJフーズ・インドネシアが2026年12月に立ち上げたKラーメンブランド「Ohya!」の汁あり4種の一つ。鶏だしに焼きニンニクの香りをきかせたガーリックチキンスープ味。68g、Rp4,800（ASTRO割引Rp3,800）。アルファマートやインドマレットなどで販売。カロリー・ナトリウム未確認。",
         th="หนึ่งในสี่รสของ Ohya! แบรนด์บะหมี่เกาหลีที่ CJ Foods Indonesia เปิดตัวในเดือนธันวาคม 2026 รสซุปไก่กลิ่นกระเทียมย่างจากน้ำซุปไก่ 68 กรัม Rp4,800 (ส่วนลด ASTRO Rp3,800) ขายที่ Alfamart และ Indomaret ทั่วอินโดนีเซีย แคลอรีและโซเดียมยังไม่ยืนยัน",
         vi="Một trong bốn vị mì nước và mì xào của 'Ohya!', thương hiệu mì Hàn Quốc do CJ Foods Indonesia ra mắt tháng 12/2026. Vị súp gà với nước dùng gà và hương tỏi rang. 68 g, Rp4.800 (giảm giá ASTRO còn Rp3.800). Bán tại Alfamart, Indomaret và các cửa hàng Indonesia. Calo và natri chưa xác nhận.",
         es="Uno de los cuatro sabores de 'Ohya!', la marca de ramen coreano que CJ Foods Indonesia lanzó en diciembre de 2026. Sopa de pollo al ajo con caldo de pollo y aroma de ajo asado. 68 g, Rp4.800 (Rp3.800 con descuento ASTRO). Se vende en Alfamart, Indomaret y otras tiendas indonesias. Calorías y sodio sin confirmar."),
       points=dict(ko=["CJ 오야! 국물라면 4종 중 하나, 2026-12", "닭 육수 + 구운 마늘 향 갈릭 치킨 수프", "68g, Rp4,800(ASTRO 할인 Rp3,800)"],
                   en=["One of CJ Ohya!'s four flavours, 2026-12", "Chicken broth + roasted garlic aroma", "68 g, Rp4,800 (ASTRO discount Rp3,800)"]),
       reviews=[("마늘좋아", 4, 3, "구운 마늘 향이 은은하게 퍼져요.", "A gentle roasted garlic aroma."),
                ("인도네시아라면", 4, 2, "국물이 깔끔하고 부담 없어요.", "Clean, easy-going broth."),
                ("K라면팬", 4, 2, "Rp4,000 안팎이면 가성비 좋아요.", "Good value at around Rp4,000.")]),

  dict(id="haohao-premium-mi-tron-sa-te-tom-tac-vn", ko="하오하오 프리미엄 미 트론 사떼 똠 떡 (베트남)",
       en="Hao Hao Premium Mi Tron Sa Te Tom Tac (Vietnam)",
       brand_ko="하오하오", brand_en="Hao Hao", country="VN", cat="mix", formats=["bag"],
       poster="images/haohao-premium-mi-tron-sa-te-tom-tac-vn.jpg", posterFrom="MENA Select 제품컷", tone="#D84315",
       taste=dict(heat=4, salt=4, savor=4, nutty=2, sweet=2, body=4, noodle=3, arom=4),
       price=dict(bag=7000, cup=None), released="",
       desc=dict(
         ko="에이스콕 베트남 '하오하오 프리미엄' 시리즈의 새 볶음면. 새우 사떼 양념에 금귤(똠 떡)의 새콤함을 더하고, 커진 수프 팩과 풍성한 토핑을 넣었다. 87g, 7,000동(정가 8,000동). 2026년 11월 보도 기준 신제품. 열량·나트륨·출시일 미확인.",
         en="A new dry mixed noodle in Acecook Vietnam's Hao Hao Premium line. Shrimp satay sauce with the tang of kumquat (tom tac), plus a larger soup sachet and generous toppings. 87 g, 7,000 dong (regular 8,000 dong). Reported as new in November 2026. Calories, sodium and launch date unconfirmed.",
         zh="Acecook Vietnam“Hao Hao Premium”系列的新拌面。虾沙爹酱加入金橘（tôm tắc）的酸香，加大汤包并配丰富配料。87克，7,000越南盾（原价8,000盾）。2026年11月报道的新品。热量、钠与上市日期未确认。",
         ja="エースコック・ベトナム「Hao Hao Premium」シリーズの新作まぜ麺。エビのサテ味に金柑（トムタク）の酸味を加え、大きめのスープ袋と具材をたっぷり。87g、7,000ドン（定価8,000ドン）。2026年11月報道の新商品。カロリー・ナトリウム・発売日未確認。",
         th="บะหมี่แห้งรุ่นใหม่ในซีรีส์ Hao Hao Premium ของเอซคุกเวียดนาม ซอสซาเต้กุ้งผสมความเปรี้ยวของมะนาวมงชิด (tôm tắc) พร้อมซองซุปที่ใหญ่ขึ้นและท็อปปิงเยอะ 87 กรัม ราคา 7,000 ดอง (ปกติ 8,000 ดอง) มีรายงานว่าเป็นสินค้าใหม่เมื่อพฤศจิกายน 2026 แคลอรี โซเดียม และวันเปิดตัวยังไม่ยืนยัน",
         vi="Mì trộn mới trong dòng Hảo Hảo Premium của Acecook Việt Nam. Sốt sa tế tôm với vị chua của tắc (quất), kèm gói súp lớn hơn và topping nhiều. 87 g, giá 7.000 đồng (giá thường 8.000 đồng). Được báo chí nêu là sản phẩm mới vào tháng 11/2026. Calo, natri và ngày ra mắt chưa xác nhận.",
         es="Nuevo fideo mixto seco de la línea Hảo Hảo Premium de Acecook Vietnam. Salsa satay de gambas con el toque ácido del kumquat (tắc), con sobre de sopa más grande y abundantes toppings. 87 g, 7.000 dong (precio normal 8.000 dong). Reportado como novedad en noviembre de 2026. Calorías, sodio y fecha de lanzamiento sin confirmar."),
       points=dict(ko=["하오하오 프리미엄 새 볶음면, 2026-11 보도", "새우 사떼 + 금귤 새콤함, 커진 수프 팩", "87g, 7,000동(정가 8,000동)"],
                   en=["New Hao Hao Premium dry noodle, reported 2026-11", "Shrimp satay + kumquat tang, larger soup sachet", "87 g, 7,000 dong (regular 8,000 dong)"]),
       reviews=[("베트남라면팬", 4, 3, "금귤 새콤함이 살아 있어요.", "The kumquat tang really comes through."),
                ("사떼덕후", 4, 2, "새우 사떼 향이 진해요.", "Strong shrimp satay aroma."),
                ("편의점해외", 4, 2, "7,000동이면 한 끼로 괜찮아요.", "7,000 dong is fair for a meal.")]),
]

NAMES = {
  "ottogi-deep-carbonara-jin-jjamppong": {"zh": "不倒翁 深浓卡邦尼 真海鲜面", "ja": "オットギ ディープカルボ 真ジャムポン", "th": "ออตโตกิ ดีพ คาร์โบนาร่า จินจัมปง", "vi": "Ottogi Deep Carbonara Jin Jjamppong", "es": "Ottogi Deep Carbonara Jin Jjamppong"},
  "samyang-maepteng-cool-spicy-bibim-kimchi": {"zh": "三养 魔鬼 清凉辣拌面 泡菜味", "ja": "三養 メプテン クールスパイシー混ぜ麺 キムチ味", "th": "ซัมยาง แมปแท็ง คูลสไปซี่ บิบิม คิมชิ", "vi": "Samyang Maeptaeng Cool Spicy Bibim Kimchi", "es": "Samyang Maeptaeng Cool Spicy Bibim Kimchi"},
  "ottogi-jin-ramen-slightly-spicy-big-cup": {"zh": "不倒翁 真拉面 微辣 大杯", "ja": "オットギ 真ラーメン やや辛口 大盛カップ", "th": "ออตโตกิ จินรามยอน รสเผ็ดน้อย ถ้วยใหญ่", "vi": "Ottogi Jin Ramen vị hơi cay ly lớn", "es": "Ottogi Jin Ramen Ligeramente Picante taza grande"},
  "acecook-otoriyose-nippon-hanasaki-crab-shoyu": {"zh": "Acecook 宅配NIPPON 北海道产花咲蟹高汤酱油拉面", "ja": "エースコック お取り寄せNIPPON 北海道産花咲ガニだし醤油ラーメン", "th": "เอซคุก โอโทริโยเสะ NIPPON ราเมนโชยุปูฮานาซากิ ฮอกไกโด", "vi": "Acecook Otoriyose NIPPON Mì Shoyu Cua Hanasaki Hokkaido", "es": "Acecook Otoriyose NIPPON Ramen Shoyu de Cangrejo Hanasaki de Hokkaido"},
  "acecook-otoriyose-nippon-ise-ebi-miso": {"zh": "Acecook 宅配NIPPON 三重县产伊势龙虾高汤味噌拉面", "ja": "エースコック お取り寄せNIPPON 三重県産伊勢海老だし味噌ラーメン", "th": "เอซคุก โอโทริโยเสะ NIPPON ราเมนมิโซะกุ้งมังกรอิเซะ มิเอะ", "vi": "Acecook Otoriyose NIPPON Mì Miso Tôm Hùm Ise Mie", "es": "Acecook Otoriyose NIPPON Ramen Miso de Langosta Ise de Mie"},
  "acecook-otoriyose-nippon-oma-tuna-shio": {"zh": "Acecook 宅配NIPPON 青森大间产金枪鱼高汤盐味拉面", "ja": "エースコック お取り寄せNIPPON 青森大間産まぐろだし塩ラーメン", "th": "เอซคุก โอโทริโยเสะ NIPPON ราเมนซิโอทูน่าอูมะ อาโอโมริ", "vi": "Acecook Otoriyose NIPPON Mì Shio Cá Ngừ Ōma Aomori", "es": "Acecook Otoriyose NIPPON Ramen Shio de Atún Ōma de Aomori"},
  "acecook-supercup-1-5-shibire-tantanmen": {"zh": "Acecook Super Cup 1.5倍 麻辣担担面", "ja": "エースコック スーパーカップ1.5倍 シビレ担担麺", "th": "เอซคุก ซูเปอร์คัพ 1.5 เท่า ชิบิเระ ตันตันเมน", "vi": "Acecook Super Cup 1.5 Tantanmen Tê Cay", "es": "Acecook Super Cup 1.5x Tantanmen con Hormigueo de Sichuan"},
  "myojo-ippei-chan-omori-kohaku-mayo": {"zh": "明星 一平夜店炒面 大份 红白蛋黄酱大战", "ja": "明星 一平ちゃん夜店の焼そば 大盛 紅白マヨ合戦", "th": "เมียวโจ อิปเปยจัง ยากิโซบะ ใหญ่พิเศษ ศึกมายองเนสแดงขาว", "vi": "Myojo Ippei-chan Yakisoba Oomori Kohaku Mayonnaise", "es": "Myojo Ippei-chan Yakisoba Oomori Batalla Roja y Blanca de Mayonesa"},
  "nissin-cup-noodles-wings-spicy-buffalo-ranch-us": {"zh": "日清合味道 鸡翅 水牛城辣酱牧场（美国）", "ja": "日清カップヌードル ウィングス スパイシーバッファロー・ランチ（米国）", "th": "นิสชิน คัพนูดเดิลส์ วิงส์ สไปซี่ บัฟฟาโล แรนช์ (สหรัฐฯ)", "vi": "Nissin Cup Noodles Wings Spicy Buffalo Ranch (Mỹ)", "es": "Nissin Cup Noodles Wings Buffalo Picante con Ranch (EE. UU.)"},
  "nissin-cup-noodles-wings-garlic-parmesan-us": {"zh": "日清合味道 鸡翅 大蒜帕尔马干酪（美国）", "ja": "日清カップヌードル ウィングス ガーリックパルメザン（米国）", "th": "นิสชิน คัพนูดเดิลส์ วิงส์ กระเทียมพาร์เมซาน (สหรัฐฯ)", "vi": "Nissin Cup Noodles Wings Tỏi Parmesan (Mỹ)", "es": "Nissin Cup Noodles Wings Ajo y Parmesano (EE. UU.)"},
  "mie-sedaap-cup-goreng-pedas-dinamit-id": {"zh": "美喜达杯面 炒面 香辣爆破（印度尼西亚）", "ja": "ミー スダップ カップ ゴレン プダス ディナミット（インドネシア）", "th": "มี เซดาป คัพ กอเรง เปดัส ดีนามิต (อินโดนีเซีย)", "vi": "Mie Sedaap Cup Goreng Pedas Dinamit (Indonesia)", "es": "Mie Sedaap Cup Goreng Pedas Dinamit (Indonesia)"},
  "cj-ohya-mi-kuah-ayam-bawang-id": {"zh": "CJ Ohya! 蒜香鸡汤面（印度尼西亚）", "ja": "CJ Ohya! ミークア アヤム バワン（インドネシア）", "th": "CJ Ohya! มีกัวห์ อายัม บาวัง (อินโดนีเซีย)", "vi": "CJ Ohya! Mì Nước Ayam Bawang (Indonesia)", "es": "CJ Ohya! Sopa de Pollo al Ajo (Indonesia)"},
  "haohao-premium-mi-tron-sa-te-tom-tac-vn": {"zh": "Hao Hao Premium 虾沙爹金橘拌面（越南）", "ja": "ハオハオ プレミアム ミー トロン サテ トム タック（ベトナム）", "th": "ห่าวห่าว พรีเมียม มี่ตรอน ซาเต้ กุ้ง-มะนาวมงชิด (เวียดนาม)", "vi": "Hảo Hảo Premium Mì Trộn Sa Tế Tôm Tắc (Việt Nam)", "es": "Hảo Hảo Premium Fideos Mezclados Sa Te Tôm Tắc (Vietnam)"},
}

BRANDS = {}

UI = {
  "statsP100Title": {"zh": "吃过的每100克平均", "ja": "食べた100gあたり平均", "th": "ค่าเฉลี่ยต่อ 100 กรัมที่เคยกิน", "vi": "Trung bình mỗi 100 g đã ăn", "es": "Media por 100 g de lo probado"},
  "statsP100Need": {"zh": "吃过有每100克数据的拉面后就能与图鉴平均比较", "ja": "100gあたりの情報があるラーメンを食べると図鑑平均と比べられます", "th": "ลองกินบะหมี่ที่มีข้อมูลต่อ 100 กรัม แล้วจะเปรียบเทียบกับค่าเฉลี่ยของสมุดได้", "vi": "Hãy thử mì có dữ liệu trên 100 g để so sánh với mức trung bình của bộ sưu tập", "es": "Prueba un ramen con datos por 100 g para comparar con la media del catálogo"},
  "statsP100Line": {"zh": "吃过的每100克平均", "ja": "食べた100gあたり平均", "th": "ค่าเฉลี่ยที่เคยกินต่อ 100 กรัม", "vi": "Trung bình trên 100 g đã ăn", "es": "Media por 100 g de lo probado"},
}
