# -*- coding: utf-8 -*-
"""v52 신규 13종 데이터 (2026-12-27 확인분).

국내 3종(편의점 신상·미수록):
  한일 강릉식 얼큰 순두부 우동 (세븐일레븐·숙면(냉장)·2026-12-23 등록·4,800원·중량/열량/나트륨 미확인)
  한일 파주식 닭칼국수 (세븐일레븐·숙면(냉장)·2026-12-23 등록·4,800원·중량/열량/나트륨 미확인)
  오뚜기 진라면 약매 소컵 (65g 280kcal·나트륨 1,220mg·CU·GS25 1,300원·2026-06-03)
일본 5종(2026-11~2027-01 신제품·리뉴얼·복각, 나트륨은 日 食塩相当量(g)×393 환산):
  야마다이 뉴터치 凄麺 교토 후시미 사케카스 미소 (118g(면 65g) 372kcal·278엔·2027-01-18·나트륨 미확인)
  야마다이 뉴터치 凄麺 지바 다케오카식 쇼유 (111g(면 60g) 308kcal·278엔·2027-01-25 리뉴얼·나트륨 미확인)
  마루짱 ZUBAAAN! 니니쿠 우마부타 쇼유 3식 (129g(면 80g) 466kcal·염분 6.8g=2,672mg·432엔·2027-01-11 복각)
  페야ング 파에야풍 야키소바 (108g 505kcal·염분 3.3g=1,297mg·250엔·2026-11-02)
  스가키야 시오라멘 신카 감수 아오토가라시 시오 라멘 (109g(면 65g) 382kcal·염분 6.4g=2,515mg·336엔·2026-12-07)
해외 5종:
  마루짱 소시 누드 스위트 치즈 (미국·91.6g 410kcal·1,000mg·$1.99·출시일 미확인)
  마루짱 소시 누드 스파이시 치킨 (미국·93.6g 410kcal·1,100mg·$1.99·2026-01-15)
  인도미 하입 아비스 미 냐멕 조그자 렌당 (인도네시아·84g 390kcal·1,030mg·Rp3,500·2025-12-15)
  마마 매콤 치킨 코리안 소스 (태국·60g·฿7·2026-06·열량/나트륨 미확인)
  통일 拉麵道 도쿠노 돈코츠 풍미 (대만·81g 355kcal·1,737mg·NT$49·2026-02-04)

확인되지 않은 값(열량·나트륨·중량·출시일 등)은 비워 둔다.
"""

ITEMS = [
  # ---------------------------------------------------------------
  # 국내 3종
  # ---------------------------------------------------------------
  dict(id="hanil-gangneung-soondubu-udon", ko="한일 강릉식 얼큰 순두부 우동",
       en="Hanil Gangneung-Style Spicy Soft-Tofu Udon",
       brand_ko="한일식품", brand_en="Hanil Foods", country="KR", cat="soup", formats=["cup"],
       poster="images/hanil-gangneung-soondubu-udon.jpg", posterFrom="편의점도감 제품컷(세븐일레븐 공식)", tone="#C8482E",
       taste=dict(heat=4, salt=4, savor=4, nutty=1, sweet=1, body=4, noodle=4, arom=3),
       price=dict(bag=None, cup=4800), released="2026-12-23",
       desc=dict(
         ko="세븐일레븐이 2026년 12월 23일 공식 상품 목록에 올린 한일식품 냉장 숙면 우동. 강릉식 얼큰 순두부 우동으로, 4,800원. 한일식품 품목등록(숙면·냉장, 소비기한 제조일로부터 5개월)은 2026년 12월 4일. 중량·열량·나트륨 미확인.",
         en="A chilled fresh-noodle udon cup from Hanil Foods listed on 7-Eleven's official product list on 23 December 2026. Gangneung-style spicy soft-tofu (sundubu) udon, ₩4,800. The manufacturer registered it (fresh noodle, chilled, 5-month shelf life) on 4 December 2026. Weight, calories and sodium unconfirmed.",
         zh="韩一食品的冷藏生面乌冬面，2026年12月23日登上7-Eleven官方商品目录。江陵式香辣嫩豆腐乌冬面，售价4,800韩元。韩一食品于2026年12月4日完成食品品目登记（生面、冷藏，保质期自生产日起5个月）。重量、热量与钠未确认。",
         ja="ハニル食品の冷蔵生麺うどんカップ。2026年12月23日にセブン-イレブンの公式商品一覧に掲載された。江陵式の辛口スンドゥブうどん、4,800ウォン。ハニル食品の品目登録は2026年12月4日（生麺・冷蔵、消費期限は製造日から5か月）。内容量・カロリー・ナトリウム未確認。",
         th="อูด้งเส้นสดแช่เย็นของฮานิลฟู้ดส์ ขึ้นทะเบียนในรายการสินค้าทางการของเซเว่นอีเลฟเว่นเมื่อ 23 ธันวาคม 2026 เป็นอูด้งซุนดูบูเผ็ดสไตล์คังนึง ราคา 4,800 วอน ขึ้นทะเบียนผลิตภัณฑ์เมื่อ 4 ธันวาคม 2026 (เส้นสด แช่เย็น อายุการเก็บ 5 เดือน) น้ำหนัก แคลอรี และโซเดียมยังไม่ยืนยัน",
         vi="Mì udon sợi tươi để lạnh của Hanil Foods, được niêm yết trong danh mục sản phẩm chính thức của 7-Eleven ngày 23/12/2026. Udon sundubu cay kiểu Gangneung, giá 4.800 won. Hãng đăng ký sản phẩm ngày 4/12/2026 (mì tươi, bảo quản lạnh, hạn 5 tháng). Khối lượng, calo và natri chưa xác nhận.",
         es="Udon de fideo fresco refrigerado de Hanil Foods, incluido en la lista oficial de productos de 7-Eleven el 23 de diciembre de 2026. Udon con sundubu (tofu suave) picante estilo Gangneung, 4.800 wones. Registro del fabricante el 4 de diciembre de 2026 (fideo fresco, refrigerado, 5 meses de vida útil). Peso, calorías y sodio sin confirmar."),
       points=dict(ko=["세븐일레븐 2026-12-23 공식 목록 등록", "한일식품 냉장 숙면 강릉식 순두부 우동", "4,800원 · 중량·열량·나트륨 미확인"],
                   en=["Listed by 7-Eleven on 2026-12-23", "Hanil chilled fresh-noodle Gangneung sundubu udon", "₩4,800; weight, calories, sodium unconfirmed"]),
       reviews=[("순두부러버", 4, 3, "순두부가 들어가 국물이 부드럽고 칼칼해요.", "Soft tofu makes the broth smooth and lightly spicy."),
                ("우동원픽", 4, 2, "4,800원치고 건더기가 괜찮아요.", "Decent toppings for ₩4,800."),
                ("야식탐정", 3, 2, "냉장 숙면이라 면이 쫄깃해요.", "Chilled fresh noodles are nice and chewy.")]),

  dict(id="hanil-paju-chicken-kalguksu", ko="한일 파주식 닭칼국수",
       en="Hanil Paju-Style Chicken Kalguksu",
       brand_ko="한일식품", brand_en="Hanil Foods", country="KR", cat="soup", formats=["cup"],
       poster="images/hanil-paju-chicken-kalguksu.jpg", posterFrom="편의점도감 제품컷(세븐일레븐 공식)", tone="#B0682F",
       taste=dict(heat=2, salt=4, savor=4, nutty=1, sweet=1, body=4, noodle=4, arom=3),
       price=dict(bag=None, cup=4800), released="2026-12-23",
       desc=dict(
         ko="세븐일레븐이 2026년 12월 23일 공식 상품 목록에 올린 한일식품 냉장 숙면. 파주식 닭칼국수로, 4,800원. 한일식품 품목등록(숙면·냉장, 소비기한 제조일로부터 5개월)은 2026년 12월 1일. 중량·열량·나트륨 미확인.",
         en="A chilled fresh-noodle cup from Hanil Foods listed on 7-Eleven's official product list on 23 December 2026. Paju-style chicken kalguksu, ₩4,800. Registered by the manufacturer (fresh noodle, chilled, 5-month shelf life) on 1 December 2026. Weight, calories and sodium unconfirmed.",
         zh="韩一食品的冷藏生面产品，2026年12月23日登上7-Eleven官方商品目录。坡州式鸡肉刀削面，售价4,800韩元。韩一食品于2026年12月1日完成食品品目登记（生面、冷藏，保质期自生产日起5个月）。重量、热量与钠未确认。",
         ja="ハニル食品の冷蔵生麺カップ。2026年12月23日にセブン-イレブンの公式商品一覧に掲載された。坡州式鶏カルグクス、4,800ウォン。ハニル食品の品目登録は2026年12月1日（生麺・冷蔵、消費期限は製造日から5か月）。内容量・カロリー・ナトリウム未確認。",
         th="ผลิตภัณฑ์เส้นสดแช่เย็นของฮานิลฟู้ดส์ ขึ้นทะเบียนในรายการสินค้าทางการของเซเว่นอีเลฟเว่นเมื่อ 23 ธันวาคม 2026 เป็นคัลกุกซูไก่สไตล์พาจู ราคา 4,800 วอน ขึ้นทะเบียนผลิตภัณฑ์เมื่อ 1 ธันวาคม 2026 (เส้นสด แช่เย็น อายุการเก็บ 5 เดือน) น้ำหนัก แคลอรี และโซเดียมยังไม่ยืนยัน",
         vi="Sản phẩm mì sợi tươi để lạnh của Hanil Foods, được niêm yết trong danh mục chính thức của 7-Eleven ngày 23/12/2026. Kalguksu gà kiểu Paju, giá 4.800 won. Hãng đăng ký sản phẩm ngày 1/12/2026 (mì tươi, bảo quản lạnh, hạn 5 tháng). Khối lượng, calo và natri chưa xác nhận.",
         es="Producto de fideo fresco refrigerado de Hanil Foods, incluido en la lista oficial de 7-Eleven el 23 de diciembre de 2026. Kalguksu de pollo estilo Paju, 4.800 wones. Registro del fabricante el 1 de diciembre de 2026 (fideo fresco, refrigerado, 5 meses de vida útil). Peso, calorías y sodio sin confirmar."),
       points=dict(ko=["세븐일레븐 2026-12-23 공식 목록 등록", "한일식품 냉장 숙면 파주식 닭칼국수", "4,800원 · 중량·열량·나트륨 미확인"],
                   en=["Listed by 7-Eleven on 2026-12-23", "Hanil chilled fresh-noodle Paju chicken kalguksu", "₩4,800; weight, calories, sodium unconfirmed"]),
       reviews=[("칼국수파", 4, 3, "닭 육수 맛이 은근히 진해요.", "The chicken broth flavour is quietly rich."),
                ("편의점한끼", 4, 2, "4,800원이면 한 끼로 괜찮아요.", "Fair as a meal at ₩4,800."),
                ("면발연구가", 4, 2, "넓적한 면에 국물이 잘 배요.", "The flat noodles soak up the broth well.")]),

  dict(id="ottogi-jin-ramen-slightly-spicy-small-cup", ko="오뚜기 진라면 약매 소컵",
       en="Ottogi Jin Ramen Slightly Spicy (Small Cup)",
       brand_ko="오뚜기", brand_en="Ottogi", country="KR", cat="soup", formats=["cup"],
       poster="images/ottogi-jin-ramen-slightly-spicy-small-cup.jpg", posterFrom="이마트 에브리데이 제품컷", tone="#5B3E96",
       taste=dict(heat=2, salt=4, savor=4, nutty=2, sweet=2, body=3, noodle=3, arom=3),
       price=dict(bag=None, cup=1300), released="2026-06-03",
       desc=dict(
         ko="오뚜기 진라면 약간매운맛의 작은컵. 2026년 6월 3일 큰컵(용기면)과 함께 정식 출시했다. 매운맛과 순한맛의 중간 정도로 맵지 않은 진한 국물. 65g 280kcal·나트륨 1,220mg(1일 기준치 61%). CU·GS25 1,300원(이마트 에브리데이 1,050원).",
         en="The small cup of Ottogi Jin Ramen Slightly Spicy, launched officially on 3 June 2026 together with the big cup. Sits halfway between the spicy and mild versions with a rich, not-too-hot broth. 65 g, 280 kcal, 1,220 mg sodium (61% of the daily value). ₩1,300 at CU and GS25 (₩1,050 at Emart Everyday).",
         zh="不倒翁真拉面微辣味的小杯版，2026年6月3日与大杯一同正式上市。辣度介于辣味与原味之间，汤头浓郁而不太辣。65克、280千卡、钠1,220毫克（每日参考值61%）。CU与GS25售价1,300韩元（易买得Everyday 1,050韩元）。",
         ja="オットギ真ラーメン微辛味の小カップ。2026年6月3日に大盛カップとともに正式発売された。辛味とマイルドの中間で、辛すぎない濃いスープ。65g・280kcal・ナトリウム1,220mg（1日基準値の61%）。CU・GS25で1,300ウォン（イーマートエブリデイ1,050ウォン）。",
         th="เวอร์ชันถ้วยเล็กของ Jin Ramen รสเผ็ดน้อยของออตโตกิ เปิดตัวอย่างเป็นทางการ 3 มิถุนายน 2026 พร้อมถ้วยใหญ่ รสอยู่ระหว่างรสเผ็ดกับรสมิลด์ น้ำซุปเข้มข้นแต่ไม่เผ็ดจัด 65 กรัม 280 กิโลแคลอรี โซเดียม 1,220 มก. (61% ของเกณฑ์ต่อวัน) ราคา 1,300 วอนที่ CU และ GS25 (1,050 วอนที่อีมาร์ทเอฟเวอร์เดย์)",
         vi="Bản ly nhỏ của Ottogi Jin Ramen vị hơi cay, ra mắt chính thức ngày 3/6/2026 cùng bản ly lớn. Vị nằm giữa cay và thanh, nước dùng đậm mà không quá cay. 65 g, 280 kcal, natri 1.220 mg (61% giá trị hằng ngày). Giá 1.300 won tại CU và GS25 (1.050 won tại Emart Everyday).",
         es="La taza pequeña de Ottogi Jin Ramen Ligeramente Picante, lanzada oficialmente el 3 de junio de 2026 junto con la taza grande. A medio camino entre la versión picante y la suave, con un caldo intenso pero no demasiado picante. 65 g, 280 kcal, 1.220 mg de sodio (61% del valor diario). 1.300 wones en CU y GS25 (1.050 wones en Emart Everyday)."),
       points=dict(ko=["진라면 약간매운맛 소컵, 2026-06-03 정식 출시", "매운맛·순한맛의 중간, 맵지 않은 진한 국물", "65g 280kcal·나트륨 1,220mg, 1,300원"],
                   en=["Jin Ramen Slightly Spicy small cup, 2026-06-03", "Halfway between spicy and mild, rich broth", "65 g, 280 kcal, 1,220 mg sodium; ₩1,300"]),
       reviews=[("진라면덕후", 4, 3, "큰컵보다 양이 딱 좋아 밤에 먹기 편해요.", "The small size is just right for late nights."),
                ("순한맛파", 4, 2, "안 맵고 깔끔해요. 국물이 진해요.", "Mild and clean with a rich broth."),
                ("편의점헌터", 4, 2, "1,300원이면 가성비 좋아요.", "Good value at ₩1,300.")]),

  # ---------------------------------------------------------------
  # 일본 5종
  # ---------------------------------------------------------------
  dict(id="yamadai-sugomen-kyoto-fushimi-sakekasu-miso", ko="야마다이 뉴터치 凄麺 교토 후시미 사케카스 미소 라멘",
       en="Yamadai New Touch Sugomen Kyoto Fushimi Sake Lees Miso Ramen",
       brand_ko="야마다이", brand_en="Yamadai", country="JP", cat="soup", formats=["cup"],
       poster="images/yamadai-sugomen-kyoto-fushimi-sakekasu-miso.jpg", posterFrom="야마다이 보도자료 PDF 내장 제품컷", tone="#6B4B8A",
       taste=dict(heat=2, salt=4, savor=4, nutty=1, sweet=2, body=4, noodle=3, arom=4),
       price=dict(bag=None, cup=278), released="2027-01-18",
       desc=dict(
         ko="야마다이 '뉴터치 凄麺' 고토지 시리즈의 기간한정 신제품. 교토 후시미의 1673년 창업 '다마노히카리(玉乃光) 주조' 주박과 교토부 양조 흰된장(흰된장의 10%)을 넣은 된장 라멘이다. 2027년 1월 18일 출시, 278엔(세전·세후 300엔). 118g(면 65g) 372kcal. 5분. 차슈·멘마·파. 나트륨 미확인. 교토시 관광협회 추천 마크.",
         en="A limited-run release in Yamadai's New Touch Sugomen regional series. Miso ramen with sake lees from Kyoto Fushimi's Tamano Hikari brewery (founded 1673) and white miso brewed in Kyoto Prefecture (10% of the white miso). Out 18 January 2027 at ¥278 before tax (¥300 with tax). 118 g (65 g noodles), 372 kcal, 5 minutes; chashu, menma and green onion. Sodium unconfirmed. Carries the Kyoto City Tourism Association mark.",
         zh="Yamadai“New Touch 凄面”地方系列限期新品。加入京都伏见1673年创业的玉乃光酒造酒粕与京都府酿造白味噌（占白味噌的10%）的味噌拉面。2027年1月18日上市，278日元（税前、含税300日元）。118克（面65克）、372千卡，5分钟，配叉烧、笋干与葱。钠未确认。带京都市观光协会推荐标志。",
         ja="ヤマダイ「ニュータッチ 凄麺」ご当地シリーズの期間限定新商品。京都伏見の1673年創業・玉乃光酒造の酒粕と京都府醸造の白味噌（白味噌のうち10%）を使った味噌ラーメン。2027年1月18日発売、278円（税別・税込300円）。118g（めん65g）・372kcal・5分。チャーシュー・メンマ・ねぎ。ナトリウム未確認。京都市観光協会推奨マーク付き。",
         th="รุ่นจำกัดของซีรีส์ท้องถิ่น New Touch Sugomen ของยามาได ราเมนมิโซะใส่สาเกคาสุจากโรงสาเกทามาโนฮิคาริ เมืองฟุชิมิ เกียวโต (ก่อตั้งปี 1673) และมิโซะขาวที่หมักในจังหวัดเกียวโต (10% ของมิโซะขาว) เปิดตัว 18 มกราคม 2027 ราคา 278 เยนก่อนภาษี (รวมภาษี 300 เยน) 118 กรัม (เส้น 65 กรัม) 372 กิโลแคลอรี 5 นาที ใส่ชาชู เม็นมะ และต้นหอม โซเดียมยังไม่ยืนยัน มีตรารับรองจากสมาคมการท่องเที่ยวเกียวโต",
         vi="Phẩm hạn chế trong dòng địa phương New Touch Sugomen của Yamadai. Mì miso với bã rượu sake từ hãng Tamano Hikari ở Fushimi, Kyoto (thành lập năm 1673) và miso trắng ủ tại tỉnh Kyoto (10% lượng miso trắng). Ra mắt 18/1/2027, giá 278 yên chưa thuế (300 yên đã thuế). 118 g (mì 65 g), 372 kcal, 5 phút; chashu, menma và hành lá. Natri chưa xác nhận. Có dấu chứng nhận của Hiệp hội Du lịch Kyoto.",
         es="Lanzamiento limitado de la serie regional New Touch Sugomen de Yamadai. Ramen miso con orujo de sake de Tamano Hikari, cervecería de Fushimi (Kioto) fundada en 1673, y miso blanco elaborado en la prefectura de Kioto (10% del miso blanco). Sale el 18 de enero de 2027 por 278 yenes sin impuestos (300 yenes con impuestos). 118 g (65 g de fideos), 372 kcal, 5 minutos; chashu, menma y cebolleta. Sodio sin confirmar. Lleva el sello de la Asociación de Turismo de Kioto."),
       points=dict(ko=["뉴터치 凄麺 고토지 기간한정, 2027-01-18·278엔", "다마노히카리 주박 + 교토부 흰된장", "118g 372kcal·5분, 나트륨 미확인"],
                   en=["Sugomen regional limited, 2027-01-18, ¥278", "Tamano Hikari sake lees + Kyoto white miso", "118 g, 372 kcal, 5 min; sodium unconfirmed"]),
       reviews=[("사케덕후", 4, 3, "주박 향이 은은하게 올라와요.", "A gentle sake-lees aroma."),
                ("된장탐험", 4, 2, "흰된장이라 달큰하고 부드러워요.", "White miso makes it sweet and mellow."),
                ("노후라이팬", 4, 2, "5분이면 면이 쫄깃하게 익어요.", "Five minutes gives a chewy noodle.")]),

  dict(id="yamadai-sugomen-chiba-takeoka-shoyu", ko="야마다이 뉴터치 凄麺 지바 다케오카식 쇼유 라멘",
       en="Yamadai New Touch Sugomen Chiba Takeoka-Style Shoyu Ramen",
       brand_ko="야마다이", brand_en="Yamadai", country="JP", cat="soup", formats=["cup"],
       poster="images/yamadai-sugomen-chiba-takeoka-shoyu.jpg", posterFrom="야마다이 보도자료 PDF 내장 제품컷", tone="#3C5FA8",
       taste=dict(heat=1, salt=4, savor=4, nutty=1, sweet=1, body=4, noodle=3, arom=3),
       price=dict(bag=None, cup=278), released="2027-01-25",
       desc=dict(
         ko="지바현 다케오카 라멘을 재현한 '뉴터치 凄麺' 고토지 시리즈의 리뉴얼판. 2027년 1월 25일 리뉴얼 발매(원출시 2023년 4월 10일), 278엔(세전·세후 300엔). 111g(면 60g) 308kcal. 5분. 간장감을 높이고 차슈를 3장으로 늘렸으며 양파가 들어간다. 나트륨 미확인.",
         en="A renewal of the New Touch Sugomen regional cup recreating Chiba's Takeoka ramen. Relaunched 25 January 2027 (first released 10 April 2023) at ¥278 before tax (¥300 with tax). 111 g (60 g noodles), 308 kcal, 5 minutes. Stronger soy flavour, three slices of chashu and onion. Sodium unconfirmed.",
         zh="再现千叶竹冈拉面的“New Touch 凄面”地方系列改版。2027年1月25日改版发售（初版2023年4月10日），278日元（税前、含税300日元）。111克（面60克）、308千卡，5分钟。加强酱油风味，叉烧增至3片，配洋葱。钠未确认。",
         ja="千葉の竹岡らーめんを再現した「ニュータッチ 凄麺」ご当地シリーズのリニューアル品。2027年1月25日リニューアル発売（初発売2023年4月10日）、278円（税別・税込300円）。111g（めん60g）・308kcal・5分。醤油感を高め、チャーシューを3枚に増量、玉ねぎ入り。ナトリウム未確認。",
         th="รุ่นปรับปรุงของ New Touch Sugomen ซีรีส์ท้องถิ่นที่จำลองราเมนทาเกโอกะแห่งจิบะ วางขายใหม่ 25 มกราคม 2027 (เปิดตัวครั้งแรก 10 เมษายน 2023) ราคา 278 เยนก่อนภาษี (รวมภาษี 300 เยน) 111 กรัม (เส้น 60 กรัม) 308 กิโลแคลอรี 5 นาที เพิ่มรสโชยุ ใส่ชาชู 3 ชิ้น และหัวหอม โซเดียมยังไม่ยืนยัน",
         vi="Phiên bản làm mới của dòng địa phương New Touch Sugomen tái hiện ramen Takeoka của Chiba. Bán lại ngày 25/1/2027 (ra mắt lần đầu 10/4/2023), giá 278 yên chưa thuế (300 yên đã thuế). 111 g (mì 60 g), 308 kcal, 5 phút. Vị nước tương đậm hơn, 3 lát chashu và hành tây. Natri chưa xác nhận.",
         es="Renovación de la taza regional New Touch Sugomen que recrea el ramen Takeoka de Chiba. Relanzada el 25 de enero de 2027 (primera versión el 10 de abril de 2023) por 278 yenes sin impuestos (300 yenes con impuestos). 111 g (60 g de fideos), 308 kcal, 5 minutos. Más sabor a soja, tres lonchas de chashu y cebolla. Sodio sin confirmar."),
       points=dict(ko=["뉴터치 凄麺 다케오카식 리뉴얼, 2027-01-25·278엔", "간장감 강화 + 차슈 3장 + 양파", "111g 308kcal·5분, 나트륨 미확인"],
                   en=["Sugomen Takeoka renewal, 2027-01-25, ¥278", "Stronger soy + 3 chashu slices + onion", "111 g, 308 kcal, 5 min; sodium unconfirmed"]),
       reviews=[("간장러버", 4, 3, "간장 국물이 칼칼하고 차슈가 3장이라 좋아요.", "Sharp soy broth with three slices of chashu."),
                ("노후라이팬", 4, 2, "양파 단맛이 국물에 잘 어울려요.", "The onion sweetness suits the broth."),
                ("지바토박이", 4, 2, "다케오카 라멘 느낌이 꽤 나요.", "Captures the Takeoka ramen feel well.")]),

  dict(id="maruchan-zubaan-ninniku-uma-buta-shoyu", ko="마루짱 ZUBAAAN! 니니쿠 우마부타 쇼유 (3식)",
       en="Maruchan ZUBAAAN! Garlic Savory Pork Shoyu (3-Pack)",
       brand_ko="마루짱", brand_en="Maruchan", country="JP", cat="soup", formats=["bag"],
       poster="images/maruchan-zubaan-ninniku-uma-buta-shoyu.jpg", posterFrom="마루짱 공식 제품컷", tone="#E0A419",
       taste=dict(heat=2, salt=5, savor=5, nutty=3, sweet=2, body=5, noodle=4, arom=4),
       price=dict(bag=432, cup=None), released="2027-01-11",
       desc=dict(
         ko="마루짱 ZUBAAAN! 시리즈의 '니니쿠 우마부타 쇼유' 3식 팩이 2027년 1월 11일 기간한정으로 복각됐다(원출시 2022년 4월 4일). 극태 노후라이면에 돼지 기름·간장·마늘을 세게 넣은 돈코츠 쇼유 스프. 1식 129g(면 80g) 466kcal·나트륨 2,672mg(식염상당량 6.8g×393 환산). 432엔(세전).",
         en="The 3-pack of Maruchan ZUBAAAN!'s Garlic Savory Pork Shoyu returned as a limited re-release on 11 January 2027 (first launched 4 April 2022). Extra-thick non-fried noodles with a rich tonkotsu-shoyu soup loaded with pork fat, soy and garlic. Per serving 129 g (80 g noodles), 466 kcal, 2,672 mg sodium (6.8 g salt equivalent × 393). ¥432 before tax.",
         zh="Maruchan ZUBAAAN! 系列的“蒜香猪肉酱油”3包装于2027年1月11日限期复刻（初版2022年4月4日）。极粗非油炸面配以猪油、酱油与大蒜浓郁的豚骨酱油汤。每份129克（面80克）、466千卡、钠2,672毫克（食盐相当量6.8克×393换算）。432日元（税前）。",
         ja="マルちゃんZUBAAAN!「にんにく旨豚醤油」3食パックが2027年1月11日に期間限定で復刻（初発売2022年4月4日）。極太ノンフライ麺に豚脂・醤油・にんにくをしっかり利かせた豚骨醤油スープ。1食129g（めん80g）・466kcal・ナトリウム2,672mg（食塩相当量6.8g×393換算）。432円（税別）。",
         th="แพ็ก 3 ซองของ ZUBAAAN! รสโชยุหมูหอมกระเทียมจากมารุจัง กลับมาจำหน่ายแบบจำกัดอีกครั้ง 11 มกราคม 2027 (เปิดตัวครั้งแรก 4 เมษายน 2022) เส้นหนาไม่ทอด ซุปโทนโกสึโชยุเข้มข้นมันหมู ซีอิ๊ว และกระเทียม ต่อซอง 129 กรัม (เส้น 80 กรัม) 466 กิโลแคลอรี โซเดียม 2,672 มก. (เกลือ 6.8 กรัม×393) ราคา 432 เยนก่อนภาษี",
         vi="Gói 3 phần của Maruchan ZUBAAAN! vị Shoyu thịt heo tỏi, tái bản giới hạn ngày 11/1/2027 (ra mắt lần đầu 4/4/2022). Sợi mì không chiên siêu dày với nước dùng tonkotsu shoyu đậm mỡ heo, nước tương và tỏi. Mỗi phần 129 g (mì 80 g), 466 kcal, natri 2.672 mg (muối tương đương 6,8 g × 393). Giá 432 yên chưa thuế.",
         es="El paquete de 3 de Maruchan ZUBAAAN! sabor Shoyu de cerdo y ajo regresó como reelanzamiento limitado el 11 de enero de 2027 (lanzamiento original el 4 de abril de 2022). Fideos sin freír extra gruesos con un caldo tonkotsu-shoyu cargado de grasa de cerdo, soja y ajo. Por ración 129 g (80 g de fideos), 466 kcal, 2.672 mg de sodio (6,8 g de sal equivalente × 393). 432 yenes sin impuestos."),
       points=dict(ko=["ZUBAAAN! 3식 한정 복각, 2027-01-11·432엔", "극태 노후라이면 + 마늘·돼지기름 돈코츠 쇼유", "129g 466kcal·나트륨 2,672mg(식염 6.8g 환산)"],
                   en=["ZUBAAAN! 3-pack limited return, 2027-01-11, ¥432", "Extra-thick non-fried noodles + garlic pork tonkotsu shoyu", "129 g, 466 kcal, 2,672 mg sodium (6.8 g salt eq.)"]),
       reviews=[("마늘러버", 5, 4, "마늘 향이 확 올라오고 국물이 진해요.", "Punchy garlic aroma with a deep broth."),
                ("극태면팬", 4, 3, "면이 굵고 씹는 맛이 좋아요.", "Thick, satisfying noodles."),
                ("가성비헌터", 4, 3, "3식 432엔이면 착해요.", "Three servings for ¥432 is a fair deal.")]),

  dict(id="maruka-peyoung-paella-yakisoba", ko="페야ング 파에야풍 야키소바",
       en="Peyoung Paella-Style Yakisoba",
       brand_ko="마루카식품", brand_en="Maruka Foods", country="JP", cat="stir", formats=["cup"],
       poster="images/maruka-peyoung-paella-yakisoba.jpg", posterFrom="마루카식품 공식 제품컷", tone="#D9A02B",
       taste=dict(heat=1, salt=3, savor=4, nutty=1, sweet=2, body=3, noodle=4, arom=5),
       price=dict(bag=None, cup=250), released="2026-11-02",
       desc=dict(
         ko="마루카식품 페야ング의 스페인 파에야 풍 야키소바. 해산물 감칠맛에 정향·백리향 같은 향신료를 더했다. 2026년 10월 5일 패밀리마트 선행발매, 11월 2일 일반발매. 108g(면 90g) 505kcal·나트륨 1,297mg(식염상당량 3.3g×393 환산). 250엔(세전). 3분·물 480ml.",
         en="Maruka Foods' Peyoung yakisoba in Spanish paella style: seafood umami with aromatic spices such as clove and thyme. FamilyMart pre-sale 5 October 2026, general release 2 November 2026. 108 g (90 g noodles), 505 kcal, 1,297 mg sodium (3.3 g salt equivalent × 393). ¥250 before tax. 3 minutes, 480 ml water.",
         zh="Maruka食品Peyoung的西班牙海鲜饭风味炒面。海鲜鲜味加上丁香、百里香等香料。2026年10月5日全家先行发售，11月2日一般发售。108克（面90克）、505千卡、钠1,297毫克（食盐相当量3.3克×393换算）。250日元（税前）。3分钟、水480毫升。",
         ja="まるか食品ペヤングのスペイン・パエリア風やきそば。魚介の旨みにクローブやタイムなどの華やかな香りをきかせた。2026年10月5日ファミリーマート先行発売、11月2日一般発売。108g（めん90g）・505kcal・ナトリウム1,297mg（食塩相当量3.3g×393換算）。250円（税別）。3分・湯量480ml。",
         th="ยากิโซบะเปยังของมารุกะฟู้ดส์ รสปาเอย่าแบบสเปน ผสมอูมามิอาหารทะเลกับเครื่องเทศหอมอย่างกานพลูและไทม์ ขายพรีที่ FamilyMart 5 ตุลาคม 2026 แล้ววางขายทั่วไป 2 พฤศจิกายน 2026 108 กรัม (เส้น 90 กรัม) 505 กิโลแคลอรี โซเดียม 1,297 มก. (เกลือ 3.3 กรัม×393) ราคา 250 เยนก่อนภาษี 3 นาที น้ำ 480 มล.",
         vi="Peyoung yakisoba vị paella Tây Ban Nha của Maruka Foods: vị umami hải sản với gia vị thơm như đinh hương và húng tây. Bán trước tại FamilyMart ngày 5/10/2026, bán đại trà ngày 2/11/2026. 108 g (mì 90 g), 505 kcal, natri 1.297 mg (muối tương đương 3,3 g × 393). Giá 250 yên chưa thuế. 3 phút, 480 ml nước.",
         es="Yakisoba Peyoung de Maruka Foods al estilo de la paella española: umami de marisco con especias aromáticas como clavo y tomillo. Preventa en FamilyMart el 5 de octubre de 2026, venta general el 2 de noviembre de 2026. 108 g (90 g de fideos), 505 kcal, 1.297 mg de sodio (3,3 g de sal equivalente × 393). 250 yenes sin impuestos. 3 minutos, 480 ml de agua."),
       points=dict(ko=["페야ング 파에야풍 야키소바, 2026-11-02 일반발매", "해산물 감칠맛 + 정향·백리향 향신료", "108g 505kcal·나트륨 1,297mg, 250엔"],
                   en=["Peyoung paella yakisoba, general release 2026-11-02", "Seafood umami + clove & thyme spices", "108 g, 505 kcal, 1,297 mg sodium; ¥250"]),
       reviews=[("향신료덕후", 4, 3, "정향 향이 독특해서 호불호는 갈려요.", "The clove aroma is distinctive — divisive."),
                ("야키소바팬", 4, 2, "해산물 맛이 생각보다 진해요.", "The seafood flavour is stronger than expected."),
                ("한정품헌터", 3, 2, "한 번쯤 먹어볼 만한 이색 맛이에요.", "A quirky flavour worth trying once.")]),

  dict(id="sugakiya-shioramen-shinka-ao-togarashi-shio", ko="스가키야 시오라멘 신카 감수 아오토가라시 시오 라멘",
       en="Sugakiya Shio Ramen Shinka Supervised Green Chili Shio Ramen",
       brand_ko="스가키야", brand_en="Sugakiya", country="JP", cat="soup", formats=["cup"],
       poster="images/sugakiya-shioramen-shinka-ao-togarashi-shio.jpg", posterFrom="스가키야 공식 제품컷", tone="#2E8B78",
       taste=dict(heat=3, salt=4, savor=4, nutty=2, sweet=1, body=3, noodle=3, arom=4),
       price=dict(bag=None, cup=336), released="2026-12-07",
       desc=dict(
         ko="도쿄 마치다의 명점 '마치다 시오라멘 신카(しおらーめん進化)'의 '아오카라멘'을 오마주한 컵면. 2026년 12월 7일 발매(2024년 12월 이후 두 번째)로 청고추와 튀긴 마늘을 늘렸다. 완계 베이스에 돼지·가쓰오·흰간장을 더한 소금 스프에 튀긴 마늘과 3종 파. 109g(면 65g) 382kcal·나트륨 2,515mg(식염상당량 6.4g×393 환산). 336엔(세전). 물 430ml.",
         en="A cup noodle honouring 'Aokaramen' from Machida Shio Ramen Shinka, the famed Tokyo shop in Machida. Released 7 December 2026 (its second appearance after December 2024) with more green chili and fried garlic. A clear whole-chicken, pork and bonito salt broth with white soy, fried garlic and three kinds of green onion. 109 g (65 g noodles), 382 kcal, 2,515 mg sodium (6.4 g salt equivalent × 393). ¥336 before tax. 430 ml water.",
         zh="致敬东京町田名店“町田盐拉面进化”的“青辛面”的杯面。2026年12月7日上市（继2024年12月后第二次），增加了青辣椒与炸蒜。整鸡、猪肉、鲣鱼加白酱油的清淡盐汤，配炸蒜与三种葱。109克（面65克）、382千卡、钠2,515毫克（食盐相当量6.4克×393换算）。336日元（税前）。水430毫升。",
         ja="東京・町田の名店「町田汁場 しおらーめん進化」の「青辛麺」をオマージュしたカップ麺。2026年12月7日発売（2024年12月以来2回目）で青唐辛子とフライドガーリックを増量。丸鶏ベースに豚・かつお・白醤油を合わせた塩スープに、フライドガーリックと3種のねぎ。109g（めん65g）・382kcal・ナトリウム2,515mg（食塩相当量6.4g×393換算）。336円（税別）。湯量430ml。",
         th="บะหมี่ถ้วยที่ได้แรงบันดาลใจจากเมนู 'อาโอคาราเมน' ของร้านดัง Machida Shio Ramen Shinka ในมาจิดะ โตเกียว วางขาย 7 ธันวาคม 2026 (ครั้งที่สองต่อจากธันวาคม 2024) เพิ่มพริกเขียวและกระเทียมทอด ซุปรสซิโอใสรวมไก่ทั้งตัว หมู และโบคัตโอะ ปรุงด้วยซีอิ๊วขาว ใส่กระเทียมทอดและต้นหอม 3 ชนิด 109 กรัม (เส้น 65 กรัม) 382 กิโลแคลอรี โซเดียม 2,515 มก. (เกลือ 6.4 กรัม×393) ราคา 336 เยนก่อนภาษี น้ำ 430 มล.",
         vi="Mì ly lấy cảm hứng từ món 'Aokaramen' của quán nổi tiếng Machida Shio Ramen Shinka ở Machida, Tokyo. Ra mắt ngày 7/12/2026 (lần thứ hai sau tháng 12/2024) với nhiều ớt xanh và tỏi phi hơn. Nước dùng shio trong với gà nguyên con, thịt heo, cá bào và nước tương trắng, tỏi phi và ba loại hành. 109 g (mì 65 g), 382 kcal, natri 2.515 mg (muối tương đương 6,4 g × 393). Giá 336 yên chưa thuế. 430 ml nước.",
         es="Taza que homenajea el 'Aokaramen' del famoso local Machida Shio Ramen Shinka de Machida, Tokio. Lanzada el 7 de diciembre de 2026 (su segunda aparición tras diciembre de 2024) con más chile verde y ajo frito. Caldo shio claro de pollo entero, cerdo y bonito con soja blanca, ajo frito y tres tipos de cebolleta. 109 g (65 g de fideos), 382 kcal, 2.515 mg de sodio (6,4 g de sal equivalente × 393). 336 yenes sin impuestos. 430 ml de agua."),
       points=dict(ko=["시오라멘 신카 아오카라멘 오마주, 2026-12-07·336엔", "청고추·튀긴 마늘 증량, 3종 파", "109g 382kcal·나트륨 2,515mg(식염 6.4g 환산)"],
                   en=["Honours Shio Ramen Shinka's Aokaramen, 2026-12-07, ¥336", "More green chili & fried garlic, three scallions", "109 g, 382 kcal, 2,515 mg sodium (6.4 g salt eq.)"]),
       reviews=[("시오러버", 4, 3, "청고추 향이 은은하게 올라와요.", "A gentle green chili aroma."),
                ("마늘덕후", 4, 3, "튀긴 마늘이 씹힐 때마다 고소해요.", "Crunchy fried garlic adds a nutty hit."),
                ("명점감수", 4, 2, "맑은 국물이 세련돼요.", "The clear broth feels refined.")]),

  # ---------------------------------------------------------------
  # 해외 5종
  # ---------------------------------------------------------------
  dict(id="maruchan-saucy-noods-sweet-cheese-us", ko="마루짱 소시 누드 스위트 치즈 (미국)",
       en="Maruchan Saucy Noods Sweet Cheese (US)",
       brand_ko="마루짱", brand_en="Maruchan", country="US", cat="stir", formats=["bag"],
       poster="images/maruchan-saucy-noods-sweet-cheese-us.jpg", posterFrom="마루짱 미국 공식 제품컷", tone="#E9A23B",
       taste=dict(heat=1, salt=4, savor=5, nutty=2, sweet=3, body=5, noodle=4, arom=3),
       price=dict(bag=1.99, cup=None), released="",
       desc=dict(
         ko="미국 마루짱 '소시 누드' 볶음면 라인의 세 번째 맛. 체다 치즈 기반의 달콤하고 크리미한 소스에 넓적한 면. 2026년 라인에 합류했다(출시일 미확인). 91.6g(3.23oz) 410kcal·나트륨 1,000mg. 미국 판매가 $1.99. 조리 5분.",
         en="The third flavour of Maruchan USA's Saucy Noods stir-fry line: wide noodles in a sweet, creamy cheddar-based sauce. Joined the line in 2026 (launch date unconfirmed). 91.6 g (3.23 oz), 410 kcal, 1,000 mg sodium. $1.99 in the US. 5 minutes.",
         zh="美国Maruchan“Saucy Noods”炒面系列的第三款。切达奶酪基底的香甜奶油酱配宽面。2026年加入该系列（上市日期未确认）。91.6克（3.23盎司）、410千卡、钠1,000毫克。美国售价1.99美元。5分钟。",
         ja="米国マルちゃん「ソーシー ヌードルズ」焼きそば風ラインの第3弾。チェダーチーズベースの甘くクリーミーなソースに幅広麺。2026年にラインへ加わった（発売日未確認）。91.6g（3.23oz）・410kcal・ナトリウム1,000mg。米国販売価格$1.99。調理5分。",
         th="รสที่สามของラインบะหมี่ผัด Saucy Noods จากมารุจังสหรัฐฯ เส้นแบนคลุกซอสชีสเชดดาร์ครีมหวาน เข้าร่วมラインในปี 2026 (วันวางขายยังไม่ยืนยัน) 91.6 กรัม (3.23 ออนซ์) 410 กิโลแคลอรี โซเดียม 1,000 มก. ราคา $1.99 ในสหรัฐฯ ใช้เวลา 5 นาที",
         vi="Hương vị thứ ba của dòng mì xào Saucy Noods (Maruchan Mỹ): sợi mì bản rộng với sốt phô mai cheddar béo ngọt. Gia nhập dòng năm 2026 (ngày ra mắt chưa xác nhận). 91,6 g (3.23 oz), 410 kcal, natri 1.000 mg. Giá $1.99 tại Mỹ. 5 phút.",
         es="El tercer sabor de la línea de fideos salteados Saucy Noods de Maruchan EE. UU.: fideos anchos con una salsa cremosa y dulce a base de queso cheddar. Se sumó a la línea en 2026 (fecha sin confirmar). 91,6 g (3,23 oz), 410 kcal, 1.000 mg de sodio. 1,99 $ en EE. UU. 5 minutos."),
       points=dict(ko=["소시 누드 세 번째 맛 스위트 치즈 (2026)", "체다 치즈 기반 달콤 크리미 소스 + 넓적면", "91.6g 410kcal·나트륨 1,000mg, $1.99"],
                   en=["Saucy Noods' third flavour, Sweet Cheese (2026)", "Sweet creamy cheddar sauce + wide noodles", "91.6 g, 410 kcal, 1,000 mg sodium; $1.99"]),
       reviews=[("치즈덕후", 4, 2, "달콤한 체다 소스가 중독적이에요.", "The sweet cheddar sauce is addictive."),
                ("단짠러버", 4, 2, "단짠 조합이라 아이들도 좋아할 맛.", "Sweet-savoury — kids would like it too."),
                ("라면탐정", 3, 2, "조금 달아서 호불호가 갈려요.", "A bit too sweet for some.")]),

  dict(id="maruchan-saucy-noods-spicy-chicken-us", ko="마루짱 소시 누드 스파이시 치킨 (미국)",
       en="Maruchan Saucy Noods Spicy Chicken (US)",
       brand_ko="마루짱", brand_en="Maruchan", country="US", cat="stir", formats=["bag"],
       poster="images/maruchan-saucy-noods-spicy-chicken-us.jpg", posterFrom="마루짱 미국 공식 제품컷", tone="#C83E2E",
       taste=dict(heat=4, salt=5, savor=5, nutty=2, sweet=2, body=5, noodle=4, arom=4),
       price=dict(bag=1.99, cup=None), released="2026-01-15",
       desc=dict(
         ko="미국 마루짱 '소시 누드' 라인의 매운맛 끝판. 넓적한 면에 칠리·하바네로 매운 소스. 2026년 1월 15일 라인 출시 때 함께 나온 두 매운맛 중 하나다. 93.6g(3.3oz) 410kcal·나트륨 1,100mg. 미국 판매가 $1.99. 조리 5분.",
         en="The hottest end of Maruchan USA's Saucy Noods line: wide noodles in a bold chili-and-habanero sauce. One of the two spicy flavours launched with the line on 15 January 2026. 93.6 g (3.3 oz), 410 kcal, 1,100 mg sodium. $1.99 in the US. 5 minutes.",
         zh="美国Maruchan“Saucy Noods”系列最辣款。宽面配辣椒与哈瓦那辣椒酱。2026年1月15日与系列一同上市的两款辣味之一。93.6克（3.3盎司）、410千卡、钠1,100毫克。美国售价1.99美元。5分钟。",
         ja="米国マルちゃん「ソーシー ヌードルズ」ラインの最も辛い味。幅広麺にチリとハバネロの辛いソース。2026年1月15日のライン発売時に出た2つの辛口の一つ。93.6g（3.3oz）・410kcal・ナトリウム1,100mg。米国販売価格$1.99。調理5分。",
         th="รสเผ็ดที่สุดของライン Saucy Noods จากมารุจังสหรัฐฯ เส้นแบนคลุกซอสพริกและฮาบาเนโร หนึ่งในสองรสเผ็ดที่เปิดตัวพร้อมラインเมื่อ 15 มกราคม 2026 93.6 กรัม (3.3 ออนซ์) 410 กิโลแคลอรี โซเดียม 1,100 มก. ราคา $1.99 ในสหรัฐฯ ใช้เวลา 5 นาที",
         vi="Vị cay nhất trong dòng Saucy Noods (Maruchan Mỹ): sợi mì bản rộng với sốt ớt và habanero. Một trong hai vị cay ra mắt cùng dòng ngày 15/1/2026. 93,6 g (3.3 oz), 410 kcal, natri 1.100 mg. Giá $1.99 tại Mỹ. 5 phút.",
         es="El extremo más picante de Saucy Noods de Maruchan EE. UU.: fideos anchos con una salsa intensa de chile y habanero. Uno de los dos sabores picantes con que nació la línea el 15 de enero de 2026. 93,6 g (3,3 oz), 410 kcal, 1.100 mg de sodio. 1,99 $ en EE. UU. 5 minutos."),
       points=dict(ko=["소시 누드 스파이시 치킨 (Very Hot), 2026-01-15", "칠리·하바네로 매운 소스 + 넓적면", "93.6g 410kcal·나트륨 1,100mg, $1.99"],
                   en=["Saucy Noods Spicy Chicken (Very Hot), 2026-01-15", "Chili-habanero sauce + wide noodles", "93.6 g, 410 kcal, 1,100 mg sodium; $1.99"]),
       reviews=[("매운맛등급", 4, 2, "하바네로 매운맛이 제법 강해요.", "The habanero heat is quite strong."),
                ("미국라면", 4, 2, "소스가 면에 잘 붙어요.", "The sauce clings nicely to the noodles."),
                ("야식러", 4, 2, "5분이면 완성이라 편해요.", "Ready in 5 minutes — convenient.")]),

  dict(id="indomie-hype-abis-nyemek-jogja-rendang-id", ko="인도미 하입 아비스 미 냐멕 조그자 렌당 (인도네시아)",
       en="Indomie Hype Abis Mi Nyemek Jogja Rendang (Indonesia)",
       brand_ko="인도미", brand_en="Indomie", country="ID", cat="stir", formats=["bag"],
       poster="images/indomie-hype-abis-nyemek-jogja-rendang-id.jpg", posterFrom="판매처 제품컷", tone="#6F3E8F",
       taste=dict(heat=3, salt=4, savor=5, nutty=2, sweet=3, body=4, noodle=4, arom=4),
       price=dict(bag=3500, cup=None), released="2025-12-15",
       desc=dict(
         ko="인도미 '하입 아비스' 라인의 미 냐멕(nyemek) 조그자 렌당. 끓는 물 12큰술만 남겨 국물이 졸아든 냐멕 스타일로, 조그자 원조 '와민도 냐메케 부 시티'와 협업했다. 2025년 12월 15일 출시. 84g 390kcal·나트륨 1,030mg. Rp3,500.",
         en="Indomie Hype Abis Mi Nyemek Jogja Rendang: a nyemek noodle from Yogyakarta with just 12 tablespoons of boiling water left so the broth thickens, made with the original Warmindo Nyemekee Bu Siti. Launched 15 December 2025. 84 g, 390 kcal, 1,030 mg sodium. Rp3,500.",
         zh="Indomie“Hype Abis”系列的日惹Nyemek仁当味。只留12勺开水让汤汁收浓的Nyemek风格，与日惹原祖“Warmindo Nyemekee Bu Siti”合作。2025年12月15日上市。84克、390千卡、钠1,030毫克。Rp3,500。",
         ja="インドミー「ハイプ アビス」ラインのミー ニャメック ジョグジャ レンダン。熱湯12さじ分だけ残してスープを煮詰めるニャメック風で、ジョグジャの元祖「ワルミンド ニャメケ ブ シティ」と協業。2025年12月15日発売。84g・390kcal・ナトリウム1,030mg。Rp3,500。",
         th="Indomie Hype Abis Mi Nyemek Jogja Rendang ไม้น้ำซุปข้นแบบ nyemek จากยอกยาการ์ตา ใส่น้ำร้อนเพียง 12 ช้อนโต๊ะเพื่อให้ซุปข้น ร่วมพัฒนากับ Warmindo Nyemekee Bu Siti ต้นตำรับในยอกยาการ์ตา เปิดตัว 15 ธันวาคม 2025 84 กรัม 390 กิโลแคลอรี โซเดียม 1,030 มก. ราคา Rp3,500",
         vi="Indomie Hype Abis Mi Nyemek Jogja Rendang: mì nyemek kiểu Yogyakarta chỉ chừa 12 thìa nước sôi để nước dùng sánh lại, hợp tác với Warmindo Nyemekee Bu Siti gốc ở Yogyakarta. Ra mắt 15/12/2025. 84 g, 390 kcal, natri 1.030 mg. Giá Rp3.500.",
         es="Indomie Hype Abis Mi Nyemek Jogja Rendang: fideo nyemek de Yogyakarta al que solo se le dejan 12 cucharadas de agua hirviendo para espesar el caldo, creado con el Warmindo Nyemekee Bu Siti original. Lanzado el 15 de diciembre de 2025. 84 g, 390 kcal, 1.030 mg de sodio. Rp3.500."),
       points=dict(ko=["인도미 하입 아비스 미 냐멕 조그자 렌당, 2025-12-15", "끓는 물 12큰술 냐멕 스타일 + 렌당 양념", "84g 390kcal·나트륨 1,030mg, Rp3,500"],
                   en=["Indomie Hype Abis Mi Nyemek Jogja Rendang, 2025-12-15", "12-spoon nyemek style + rendang seasoning", "84 g, 390 kcal, 1,030 mg sodium; Rp3,500"]),
       reviews=[("인도미팬", 5, 3, "국물이 걸쭉해서 미고렝과 또 다른 매력이에요.", "Thick broth gives it a charm apart from Mi Goreng."),
                ("렌당덕후", 4, 3, "렌당 향이 진하고 살짝 매콤해요.", "Bold rendang aroma with a gentle kick."),
                ("세계라면투어", 4, 2, "8개국어 중에서도 이 계열은 처음이에요.", "A new textural style within the line.")]),

  dict(id="mama-spicy-chicken-korean-sauce-th", ko="마마 매콤 치킨 코리안 소스 (태국)",
       en="MAMA Spicy Chicken with Korean Sauce (Thailand)",
       brand_ko="마마", brand_en="MAMA", country="TH", cat="stir", formats=["bag"],
       poster="images/mama-spicy-chicken-korean-sauce-th.jpg", posterFrom="Lotus's 판매처 제품컷", tone="#A65E2E",
       taste=dict(heat=4, salt=4, savor=4, nutty=1, sweet=3, body=3, noodle=3, arom=4),
       price=dict(bag=7, cup=None), released="2026-06",
       desc=dict(
         ko="타이 프레지던트 푸즈가 2026년 6월 선보인 7밧짜리 마마 신제품 2종 중 하나(10여 년 만의 7밧대 신맛). 달콤매콤한 한국식 소스를 면에 비빈 드라이 누들(บะหมี่แห้ง)이다. 60g, ฿7. 열량·나트륨 미확인.",
         en="One of two new 7-baht MAMA flavours Thai President Foods launched in June 2026 — the first new 7-baht flavours in over a decade. A dry noodle (ba mee haeng) tossed with a sweet-spicy Korean-style sauce. 60 g, ฿7. Calories and sodium unconfirmed.",
         zh="泰国Thai President Foods于2026年6月推出的两款7泰铢MAMA新品之一（十余年来首批7泰铢新口味）。甜辣韩式酱拌的干面（บะหมี่แห้ง）。60克、฿7。热量与钠未确认。",
         ja="タイ・プレジデントフーズが2026年6月に投入した7バーツのMAMA新味2種の一つ（10年ぶりの7バーツ新味）。甘辛い韓国風ソースを絡めた乾麺（バミー・ヘーン）。60g、฿7。カロリー・ナトリウム未確認。",
         th="หนึ่งในสองรสใหม่ราคา 7 บาทของมาม่าที่ไทยเพรซิเดนท์ฟูดส์เปิดตัวในเดือนมิถุนายน 2026 (รสใหม่ระดับ 7 บาทครั้งแรกในรอบกว่าทศวรรษ) บะหมี่แห้งคลุกซอสสไตล์เกาหลีหวานเผ็ด 60 กรัม ฿7 แคลอรีและโซเดียมยังไม่ยืนยัน",
         vi="Một trong hai vị mới giá 7 baht của MAMA do Thai President Foods ra mắt tháng 6/2026 (vị mới giá 7 baht lần đầu sau hơn một thập kỷ). Mì khô trộn sốt kiểu Hàn Quốc cay ngọt. 60 g, ฿7. Calo và natri chưa xác nhận.",
         es="Uno de los dos nuevos sabores MAMA de 7 baht que Thai President Foods lanzó en junio de 2026, los primeros en más de una década. Fideo seco (ba mee haeng) mezclado con una salsa coreana dulce y picante. 60 g, ฿7. Calorías y sodio sin confirmar."),
       points=dict(ko=["마마 7밧 신제품, 2026-06", "달콤매콤 한국식 소스 + 드라이 누들", "60g, ฿7 · 열량·나트륨 미확인"],
                   en=["New 7-baht MAMA flavour, 2026-06", "Sweet-spicy Korean-style sauce + dry noodles", "60 g, ฿7; calories and sodium unconfirmed"]),
       reviews=[("태국라면팬", 4, 3, "달콤매콤해서 한국 입맛에도 잘 맞아요.", "Sweet and spicy — suits Korean palates too."),
                ("가성비헌터", 4, 2, "7밧이면 가성비 최고예요.", "Unbeatable value at 7 baht."),
                ("소스덕후", 4, 2, "소스가 양이 넉넉해요.", "The sauce sachet is generous.")]),

  dict(id="unipresident-ramendo-tokunou-tonkotsu-tw", ko="통일 拉麵道 도쿠노 돈코츠 풍미 (대만)",
       en="Uni-President Ramendo Rich Tonkotsu Flavor (Taiwan)",
       brand_ko="통일", brand_en="Uni-President", country="TW", cat="soup", formats=["cup"],
       poster="images/unipresident-ramendo-tokunou-tonkotsu-tw.jpg", posterFrom="만가복(統一) 판매처 제품컷", tone="#C9932B",
       taste=dict(heat=1, salt=4, savor=5, nutty=2, sweet=1, body=5, noodle=4, arom=3),
       price=dict(bag=None, cup=49), released="2026-02-04",
       desc=dict(
         ko="통일(統一)의 컵면 브랜드 '라멘도(拉麵道)'가 2026년 2월 4일 7-ELEVEN 한정으로 내놓은 신제품. 2.5mm 두께의 라멘식 면에 8시간 우려낸 돈코츠 백탕과 고탕팩을 넣었다. 81g 355kcal·나트륨 1,737mg. NT$49.",
         en="A new cup from Uni-President's Ramendo brand, sold only at 7-ELEVEN from 4 February 2026. 2.5 mm ramen-style noodles with an 8-hour tonkotsu white broth and a soup sachet. 81 g, 355 kcal, 1,737 mg sodium. NT$49.",
         zh="统一旗下杯面品牌“拉面道”于2026年2月4日在7-ELEVEN限定上市的新品。2.5毫米拉面式面条，配8小时熬制的豚骨白汤与高汤包。81克、355千卡、钠1,737毫克。NT$49。",
         ja="統一のカップ麺ブランド「拉麵道」が2026年2月4日に7-ELEVEN限定で出した新商品。2.5mmのラーメン風麺に8時間炊き出した豚骨白湯とスープパック。81g・355kcal・ナトリウム1,737mg。NT$49。",
         th="บะหมี่ถ้วยรุ่นใหม่ของแบรนด์ Ramendo จากยูนิเพรสซิเดนท์ ขายเฉพาะที่ 7-ELEVEN ตั้งแต่วันที่ 4 กุมภาพันธ์ 2026 เส้นแบบราเมนหนา 2.5 มม. กับน้ำซุปโทนโกสึขาวเคี่ยวนาน 8 ชั่วโมงและซองน้ำซุป 81 กรัม 355 กิโลแคลอรี โซเดียม 1,737 มก. ราคา NT$49",
         vi="Ly mì mới của thương hiệu Ramendo nhà Uni-President, chỉ bán tại 7-ELEVEN từ 4/2/2026. Sợi mì kiểu ramen dày 2,5 mm với nước dùng tonkotsu trắng nấu 8 giờ và gói nước dùng. 81 g, 355 kcal, natri 1.737 mg. Giá NT$49.",
         es="Nueva taza de la marca Ramendo de Uni-President, exclusiva de 7-ELEVEN desde el 4 de febrero de 2026. Fideos estilo ramen de 2,5 mm con caldo tonkotsu blanco cocido 8 horas y sobre de caldo. 81 g, 355 kcal, 1.737 mg de sodio. NT$49."),
       points=dict(ko=["통일 라멘도 도쿠노 돈코츠, 2026-02-04·7-ELEVEN 한정", "2.5mm 라멘식 면 + 8시간 돈코츠 백탕", "81g 355kcal·나트륨 1,737mg, NT$49"],
                   en=["Uni-President Ramendo Rich Tonkotsu, 2026-02-04, 7-ELEVEN only", "2.5 mm ramen-style noodles + 8-hour tonkotsu broth", "81 g, 355 kcal, 1,737 mg sodium; NT$49"]),
       reviews=[("대만라면팬", 5, 3, "면이 굵고 탱글해서 라멘집 느낌이 나요.", "Thick chewy noodles feel like a ramen shop."),
                ("돈코츠덕후", 4, 3, "국물이 진하고 고소해요.", "Rich and savoury broth."),
                ("편의점한정", 4, 2, "NT$49면 값어치는 해요.", "Worth it at NT$49.")]),
]

NAMES = {
  "hanil-gangneung-soondubu-udon": {"zh": "韩一 江陵式香辣嫩豆腐乌冬面", "ja": "ハニル 江陵式 辛口スンドゥブうどん", "th": "ฮานิล อูด้งซุนดูบูเผ็ดสไตล์คังนึง", "vi": "Hanil Mì Udon Sundubu Cay Kiểu Gangneung", "es": "Hanil Udon con Sundubu Picante Estilo Gangneung"},
  "hanil-paju-chicken-kalguksu": {"zh": "韩一 坡州式鸡肉刀削面", "ja": "ハニル 坡州式 鶏カルグクス", "th": "ฮานิล คัลกุกซูไก่สไตล์พาจู", "vi": "Hanil Mì Kalguksu Gà Kiểu Paju", "es": "Hanil Kalguksu de Pollo Estilo Paju"},
  "ottogi-jin-ramen-slightly-spicy-small-cup": {"zh": "不倒翁 真拉面 微辣 小杯", "ja": "オットギ 真ラーメン やや辛口 小カップ", "th": "ออตโตกิ จินรามยอน รสเผ็ดน้อย ถ้วยเล็ก", "vi": "Ottogi Jin Ramen vị hơi cay ly nhỏ", "es": "Ottogi Jin Ramen Ligeramente Picante taza pequeña"},
  "yamadai-sugomen-kyoto-fushimi-sakekasu-miso": {"zh": "Yamadai New Touch 凄面 京都伏见酒粕味噌拉面", "ja": "ヤマダイ ニュータッチ 凄麺 京都伏見酒粕味噌ラーメン", "th": "ยามาได นิวทัช สุโกเมน ราเมนมิโซะสาเกคาสึเกียวโตฟุชิมิ", "vi": "Yamadai New Touch Sugomen Mì Miso Sake Kasu Kyoto Fushimi", "es": "Yamadai New Touch Sugomen Ramen Miso con Orujo de Sake de Kioto Fushimi"},
  "yamadai-sugomen-chiba-takeoka-shoyu": {"zh": "Yamadai New Touch 凄面 千叶竹冈式酱油拉面", "ja": "ヤマダイ ニュータッチ 凄麺 千葉竹岡式らーめん", "th": "ยามาได นิวทัช สุโกเมน ราเมนโชยุสไตล์ทาเกโอกะ จิบะ", "vi": "Yamadai New Touch Sugomen Mì Shoyu Kiểu Takeoka Chiba", "es": "Yamadai New Touch Sugomen Ramen Shoyu Estilo Takeoka de Chiba"},
  "maruchan-zubaan-ninniku-uma-buta-shoyu": {"zh": "Maruchan ZUBAAAN! 蒜香猪肉酱油 3包装", "ja": "マルちゃん ZUBAAAN! にんにく旨豚醤油 3食パック", "th": "มารุจัง ZUBAAAN! โชยุหมูหอมกระเทียม แพ็ก 3 ซอง", "vi": "Maruchan ZUBAAAN! Mì Shoyu Thịt Heo Tỏi 3 Gói", "es": "Maruchan ZUBAAAN! Shoyu de Cerdo y Ajo (paquete de 3)"},
  "maruka-peyoung-paella-yakisoba": {"zh": "Peyoung 西班牙海鲜饭风味炒面", "ja": "ペヤング パエリア風やきそば", "th": "เพยัง ยากิโซบะรสปาเอย่า", "vi": "Peyoung Mì Xào Vị Paella", "es": "Peyoung Yakisoba Sabor Paella"},
  "sugakiya-shioramen-shinka-ao-togarashi-shio": {"zh": "寿贺喜屋 盐拉面进化监修 青辣椒盐味拉面", "ja": "寿がきや しおらーめん進化監修 青唐辛塩ラーメン", "th": "สุกากิยะ ราเมนซิโอพริกเขียว สไตล์ชิโอราเมนชินกะ", "vi": "Sugakiya Mì Shio Ớt Xanh do Shio Ramen Shinka giám chế", "es": "Sugakiya Ramen Shio con Chile Verde Supervisado por Shio Ramen Shinka"},
  "maruchan-saucy-noods-sweet-cheese-us": {"zh": "Maruchan Saucy Noods 甜奶酪味（美国）", "ja": "マルちゃん ソーシー ヌードルズ スイートチーズ（米国）", "th": "มารุจัง ซอซี่ นูดส์ สวีทชีส (สหรัฐฯ)", "vi": "Maruchan Saucy Noods Phô Mai Ngọt (Mỹ)", "es": "Maruchan Saucy Noods Queso Dulce (EE. UU.)"},
  "maruchan-saucy-noods-spicy-chicken-us": {"zh": "Maruchan Saucy Noods 香辣鸡味（美国）", "ja": "マルちゃん ソーシー ヌードルズ スパイシーチキン（米国）", "th": "มารุจัง ซอซี่ นูดส์ สไปซี่ชิกเกน (สหรัฐฯ)", "vi": "Maruchan Saucy Noods Gà Cay (Mỹ)", "es": "Maruchan Saucy Noods Pollo Picante (EE. UU.)"},
  "indomie-hype-abis-nyemek-jogja-rendang-id": {"zh": "Indomie Hype Abis Mi Nyemek 日惹仁当味（印度尼西亚）", "ja": "インドミー ハイプ アビス ミー ニャメック ジョグジャ レンダン（インドネシア）", "th": "อินโดมี ไฮป์ อาบิส มี ญาเมก โจกจา เรนดัง (อินโดนีเซีย)", "vi": "Indomie Hype Abis Mi Nyemek Jogja Rendang (Indonesia)", "es": "Indomie Hype Abis Mi Nyemek Jogja Rendang (Indonesia)"},
  "mama-spicy-chicken-korean-sauce-th": {"zh": "MAMA 香辣鸡韩式酱味（泰国）", "ja": "ママ スパイシーチキン コリアンソース味（タイ）", "th": "มาม่า บะหมี่แห้ง รสไก่เผ็ดซอสเกาหลี (ไทย)", "vi": "MAMA Mì Trộn Gà Cay Sốt Hàn Quốc (Thái Lan)", "es": "MAMA Fideos Secos Pollo Picante Salsa Coreana (Tailandia)"},
  "unipresident-ramendo-tokunou-tonkotsu-tw": {"zh": "统一 拉面道 特浓豚骨风味（台湾）", "ja": "統一 ラーメン道 特濃豚骨風味（台湾）", "th": "ยูนิเพรสซิเดนท์ ราเมนเต้า โทกุโน ซุปกระดูกหมูเข้มข้น (ไต้หวัน)", "vi": "Uni-President Ramendo Vị Tonkotsu Đậm Đà (Đài Loan)", "es": "Uni-President Ramendo Sabor Tonkotsu Intenso (Taiwán)"},
}

BRANDS = {
  "스가키야": {"zh": "寿贺喜屋", "ja": "寿がきや", "th": "สุกากิยะ", "vi": "Sugakiya", "es": "Sugakiya"},
}

# v52 신규 UI 7키 (ko·en 원문은 app.js S 사전에, 5개 언어는 i18n.js 에 넣는다)
UI = {
  "distP100Title": {"zh": "各国每100克平均", "ja": "国別100gあたり平均", "th": "ค่าเฉลี่ยต่อ 100 กรัมรายประเทศ", "vi": "Trung bình mỗi 100 g theo quốc gia", "es": "Media por 100 g por país"},
  "distP100Note": {"zh": "按有每100克数据的{n}种计算 · 点击国家只看该国", "ja": "100gあたりの情報がある{n}種基準 · 国を押すとその国だけ表示", "th": "อิงจาก {n} รายการที่มีข้อมูลต่อ 100 กรัม · แตะประเทศเพื่อกรองเฉพาะประเทศนั้น", "vi": "Dựa trên {n} món có dữ liệu trên 100 g · nhấn quốc gia để lọc riêng nước đó", "es": "Sobre {n} productos con datos por 100 g · toca un país para filtrar"},
  "distP100All": {"zh": "图鉴整体平均", "ja": "図鑑全体の平均", "th": "ค่าเฉลี่ยรวมของสมุด", "vi": "Trung bình toàn bộ sổ tay", "es": "Media general del catálogo"},
  "distP100Count": {"zh": "{n}种", "ja": "{n}種", "th": "{n} รายการ", "vi": "{n} món", "es": "{n} productos"},
  "distP100KcalLbl": {"zh": "kcal/100g", "ja": "kcal/100g", "th": "kcal/100 ก.", "vi": "kcal/100 g", "es": "kcal/100 g"},
  "distP100NaLbl": {"zh": "mg/100g", "ja": "mg/100g", "th": "mg/100 ก.", "vi": "mg/100 g", "es": "mg/100 g"},
  "distP100NoNa": {"zh": "钠未确认", "ja": "ナトリウム未確認", "th": "โซเดียมไม่ทราบ", "vi": "chưa rõ natri", "es": "sodio n/d"},
}
