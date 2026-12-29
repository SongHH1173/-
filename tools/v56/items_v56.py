# -*- coding: utf-8 -*-
"""v56 신규 12종 데이터 (2026-12-29 확인분).

국내 3종:
  CU 치트키 진한멸치칼국수 (CU·컵·국물·2,100원·2027-01-06 출시 예정·중량/열량/나트륨 미확인)
  세븐셀렉트 오징어 얼라이브 매콤볶음면 (세븐일레븐·팔도 제조·컵·107g 430kcal·나트륨 1,220mg·1,900원·2025-10)
  GS25 틈새비김면 (GS25·점보 용기·942g 4,085kcal·나트륨 12,920mg·16,800원·2024-04-18)
일본 5종(나트륨은 日 食塩相当量(g)×393 환산):
  7프리미엄 中華蕎麦とみ田 감수 豚まぜそば (세븐일레븐·컵·750kcal·식염 6.7g=2,633mg·268엔 세전·2026-12-08 재발매·총중량 미확인)
  7프리미엄 すみれオールスターズ ムラナカの一杯 味噌ラーメン (야마다이·컵·163g(면 65g) 523kcal·식염 9.2g=3,616mg·600엔 세전·2026-08-02)
  7프리미엄 にんにく醤油まぜそば (세븐일레븐·컵·163g(면 130g) 750kcal·식염 6.4g=2,515mg·248엔 세전·2027-01-06 재발매)
  マルちゃん 田中商店 辛オニ濃厚豚骨 (마루짱·컵·108g(면 75g) 494kcal·식염 6.0g=2,358mg·248엔 세전·2027-01-11 재발매)

해외 5종:
  농심 Bowl Noodle Spicy Chipotle & Shrimp (미국·86g 390kcal·나트륨 1,820mg·$1.99·2026-09)
  농심 Bowl Noodle Spicy Cheese (미국·86g 380kcal·나트륨 1,830mg·$1.99·2026-09)
  維力 杯麵 清燉牛肉風味 (대만·56g 258kcal·나트륨 1,462mg·NT$20·출시일 미확인)
  味丹 隨緣 碗麵 麻奶鍋湯麵 (대만·108g 517kcal·나트륨 2,205mg·NT$39·출시일 미확인)
  維力 杯麵 酸辣蝦風味 (대만·58g 267kcal·나트륨 1,579mg·NT$20·출시일 미확인)

확인되지 않은 값(중량·열량·나트륨·출시일 등)은 비워 둔다.
"""

ITEMS = [
  # ---------------------------------------------------------------
  # 국내 3종
  # ---------------------------------------------------------------
  dict(id="cu-cheatkey-myeolchi-kalguksu", ko="CU 치트키 진한멸치칼국수",
       en="CU Cheat Key Rich Anchovy Kalguksu",
       brand_ko="CU", brand_en="CU", country="KR", cat="soup", formats=["cup"],
       poster="images/cu-cheatkey-myeolchi-kalguksu.jpg", posterFrom="BGF리테일 보도자료 제품컷", tone="#1D4E89",
       taste=dict(heat=3, salt=4, savor=4, nutty=2, sweet=1, body=4, noodle=5, arom=3),
       price=dict(bag=None, cup=2100), released="2027-01-06",
       desc=dict(
         ko="CU의 차별화 라면 시리즈 '치트키' 4번째 제품으로 2027년 1월 6일 출시 예정. 후첨 분말에 멸치를 3% 함유하고 청양고추를 더해 깊고 칼칼한 멸치칼국수 국물을 냈다. 2,100원. 2027년 1월 한 달간 치트키 4종 50% 할인(포켓CU QR·우리카드)과 2+1 행사가 예정돼 있다. 중량·열량·나트륨은 확인되지 않아 미확인.",
         en="The fourth entry in CU's Cheat Key ramyun line, due 6 January 2027. A finishing powder with 3% anchovy plus cheongyang chili gives a deep, clean-spicy anchovy kalguksu broth. ₩2,100. A 50% discount on all four Cheat Key products (Pocket CU QR, Woori Card) and a 2+1 deal run through January 2027. Weight, calories and sodium are not yet published (unconfirmed).",
         zh="CU差异化拉面系列“Cheat Key”的第4款，预计2027年1月6日上市。后加粉末含3%鳀鱼并加入青阳辣椒，汤底浓郁鲜辣。2,100韩元。2027年1月全月将有4款Cheat Key半价活动（Pocket CU二维码·友利卡）及2+1活动。重量、热量、钠含量尚未公开（未确认）。",
         ja="CUの差別化ラーメンシリーズ「チートキー」の第4弾で、2027年1月6日発売予定。後入れ粉末にいりこを3%使用し青唐辛子を加え、深くピリ辛ないりこカルグクス風スープに仕上げた。2,100ウォン。2027年1月中はチートキー4品が50%割引（ポケットCU QR・ウリカード）と2+1セールを実施予定。内容量・熱量・ナトリウムは未公開（未確認）。",
         th="สินค้าชิ้นที่ 4 ในซีรีส์บะหมี่ 'Cheat Key' ของ CU กำหนดวางขาย 6 มกราคม 2027 ผงปรุงที่ใส่ปลาไส้ตัน 3% และพริกชองยัง ให้ซุปคัลกุกซูปลาไส้ตันเข้มข้นและเผ็ดสะอาด ราคา 2,100 วอน เดือนมกราคม 2027 มีส่วนลด 50% สำหรับ Cheat Key 4 รายการ (สแกน QR Pocket CU จ่ายด้วยบัตร Woori) และโปร 2+1 น้ำหนัก พลังงาน โซเดียม ยังไม่เปิดเผย (ไม่ยืนยัน).",
         vi="Sản phẩm thứ 4 trong dòng mì 'Cheat Key' của CU, dự kiến ra mắt ngày 6/1/2027. Gói bột nêm sau khi nấu chứa 3% cá cơm và thêm ớt cheongyang, tạo nước dùng kalguksu cá cơm đậm và cay thanh. Giá 2.100 won. Tháng 1/2027 có ưu đãi giảm 50% cho 4 sản phẩm Cheat Key (QR Pocket CU, thẻ Woori) và mua 2 tặng 1. Khối lượng, năng lượng, natri chưa công bố (chưa xác nhận).",
         es="El cuarto producto de la línea de ramen Cheat Key de CU, previsto para el 6 de enero de 2027. Un polvo final con un 3% de anchoa y chile cheongyang da un caldo de kalguksu de anchoa profundo y picante limpio. 2.100 wones. En enero de 2027 hay un 50% de descuento en los cuatro Cheat Key (QR Pocket CU, tarjeta Woori) y una promoción 2+1. Peso, calorías y sodio aún no publicados (sin confirmar)."),
       points=dict(ko=["CU 치트키 진한멸치칼국수, 2027-01-06 출시 예정", "멸치 3% 후첨 분말 + 청양고추", "2,100원 · 중량·열량·나트륨 미확인"],
                   en=["CU Cheat Key Rich Anchovy Kalguksu, due 2027-01-06", "Finishing powder with 3% anchovy + cheongyang chili", "₩2,100; weight, calories, sodium not yet published"]),
       reviews=[("멸치국물", 4, 3, "멸치 3% 후첨 분말이라 국물이 진할 것 같아요.", "A 3% anchovy finishing powder should make a deep broth."),
                ("칼칼파", 4, 3, "청양고추 들어간 멸치칼국수라니 기대돼요.", "Anchovy kalguksu with cheongyang chili sounds promising."),
                ("CU헌터", 4, 3, "1월 6일 나오면 바로 사먹어 볼게요.", "I'll grab it as soon as it lands on Jan 6.")]),

  dict(id="seven-select-squid-alive-bokkeum-myeon", ko="세븐셀렉트 오징어 얼라이브 매콤볶음면",
       en="7-Select Squid Alive Spicy Stir-fry Noodles",
       brand_ko="세븐일레븐", brand_en="7-Eleven", country="KR", cat="stir", formats=["cup"],
       poster="images/seven-select-squid-alive-bokkeum-myeon.jpg", posterFrom="제품 실사 컷(리뷰 블로그)", tone="#E8662A",
       taste=dict(heat=4, salt=4, savor=4, nutty=2, sweet=2, body=4, noodle=4, arom=4),
       price=dict(bag=None, cup=1900), released="2025-10",
       desc=dict(
         ko="세븐일레븐이 롯데리아 '오징어 얼라이브' 버거와 협업해 2025년 10월 내놓은 매콤볶음면(팔도 제조). 매운맛과 블랙페퍼 풍미에 오징어 어묵 후레이크를 넣었고, 액상스프를 별첨한다. 107g 430kcal·나트륨 1,220mg(100g당 402kcal·1,140mg). 1,900원, 끓는 물 3분 30초.",
         en="A spicy stir-fry cup noodle from 7-Eleven's October 2025 tie-up with Lotteria's Squid Alive burger (made by Paldo). Chili heat and black pepper with squid fish-cake flakes and a separate liquid sauce. 107 g, 430 kcal, 1,220 mg sodium (402 kcal, 1,140 mg per 100 g). ₩1,900, 3 min 30 s.",
         zh="7-Eleven与Lotteria“鱿鱼Alive”汉堡合作、于2025年10月推出的辣味拌面（八道制造）。辣味与黑胡椒风味中加入鱿鱼鱼糕碎，附液态酱包。107克、430千卡、钠1,220毫克（每100克402千卡、1,140毫克）。1,900韩元，沸水3分30秒。",
         ja="セブン-イレブンがロッテリアの「イカアライブ」バーガーとコラボし2025年10月に発売した辛口拌麺（パルドー製造）。辛味と黒胡椒の風味にイカかまぼこフレークを加え、液体ソースが別添。107g・430kcal・ナトリウム1,220mg（100gあたり402kcal・1,140mg）。1,900ウォン、熱湯3分30秒。",
         th="บะหมี่ผัดรสเผ็ดที่เซเว่นอีเลฟเว่นเปิดตัวเดือนตุลาคม 2025 จากความร่วมมือกับเบอร์เกอร์ 'Squid Alive' ของลอตเตเรีย (ผลิตโดย Paldo) รสเผ็ดและพริกไทยดำพร้อมเกล็ดลูกชิ้นปลาหมึก และซอสเหลวแยกซอง 107 กรัม 430 กิโลแคลอรี โซเดียม 1,220 มก. (ต่อ 100 กรัม 402 กิโลแคลอรี 1,140 มก.) 1,900 วอน น้ำเดือด 3 นาที 30 วินาที",
         vi="Mì trộn cốc cay ra mắt tháng 10/2025 từ sự hợp tác của 7-Eleven với burger 'Squid Alive' của Lotteria (Paldo sản xuất). Vị cay và tiêu đen với vụn chả cá mực, sốt lỏng đóng gói riêng. 107 g, 430 kcal, natri 1.220 mg (100 g: 402 kcal, 1.140 mg). 1.900 won, nước sôi 3 phút 30 giây.",
         es="Fideos fritos picantes en vaso lanzados por 7-Eleven en octubre de 2025 en colaboración con la hamburguesa Squid Alive de Lotteria (fabricados por Paldo). Picante y pimienta negra con escamas de pastel de pescado de calamar y salsa líquida aparte. 107 g, 430 kcal, 1.220 mg de sodio (402 kcal, 1.140 mg por 100 g). 1.900 wones, 3 min 30 s."),
       points=dict(ko=["세븐셀렉트 오징어 얼라이브 매콤볶음면, 2025-10·1,900원", "롯데리아 오징어 얼라이브 버거 협업(팔도 제조)", "107g 430kcal·나트륨 1,220mg, 끓는 물 3분 30초"],
                   en=["7-Select Squid Alive Spicy Stir-fry Noodles, 2025-10, ₩1,900", "Lotteria Squid Alive burger tie-up (made by Paldo)", "107 g, 430 kcal, 1,220 mg sodium; 3 min 30 s"]),
       reviews=[("햄버거라면", 4, 3, "오징어 튀김 버거 맛이 볶음면으로 나오다니 신기해요.", "A squid burger flavour turned into stir-fry noodles — fun idea."),
                ("오징어파", 4, 3, "오징어 어묵 후레이크가 씹히는 게 좋아요.", "Nice chewy bites of squid fish-cake flakes."),
                ("세븐PB", 4, 3, "1,900원에 이 정도 매운맛이면 괜찮아요.", "Solid heat for ₩1,900.")]),

  dict(id="gs25-teumsae-bigim-myeon", ko="GS25 틈새비김면",
       en="GS25 Teumsae Bigim Myeon (Jumbo Bibim Noodles)",
       brand_ko="GS25", brand_en="GS25", country="KR", cat="mix", formats=["cup"],
       poster="images/gs25-teumsae-bigim-myeon.jpg", posterFrom="GS리테일 보도자료 제품컷(크롭)", tone="#2E7D32",
       taste=dict(heat=4, salt=4, savor=4, nutty=3, sweet=3, body=3, noodle=4, arom=3),
       price=dict(bag=None, cup=16800), released="2024-04-18",
       desc=dict(
         ko="GS25 점보라면 시리즈 4탄으로 2024년 4월 18일 정식 출시한 8인분 용기 비빔면. 팔도비빔면 소스 1개와 틈새라면 소스 1개, 비비고 직화참기름김(전장김) 1개를 각각 따로 동봉해 기호대로 비벼 먹는다. 942g 4,085kcal·나트륨 12,920mg(100g당 434kcal·1,372mg·1일 나트륨 기준치 646%). 용기 가로 34cm·세로 28cm·높이 9cm, 끓는 물 2.2L. 16,800원.",
         en="The fourth entry in GS25's jumbo noodle series, officially launched 18 April 2024: an eight-serving tub of bibim noodles. Paldo Bibimmyeon sauce, Teumsae ramyun sauce and a sheet of Bibigo grilled-sesame seaweed come separately so you can mix to taste. 942 g, 4,085 kcal, 12,920 mg sodium (434 kcal, 1,372 mg per 100 g; 646% of the daily sodium reference). Tub 34×28×9 cm, 2.2 L boiling water. ₩16,800.",
         zh="GS25巨无霸拉面系列第4弹，2024年4月18日正式上市的8人份碗装拌面。八道拌面酱1包、Teumsae拉面酱1包与Bibigo直火香油紫菜（整张）1片分别独立包装，可按喜好拌匀。942克、4,085千卡、钠12,920毫克（每100克434千卡、1,372毫克，为每日钠参考值的646%）。容器34×28×9厘米，沸水2.2升。16,800韩元。",
         ja="GS25のジャンボラーメンシリーズ第4弾として2024年4月18日に正式発売された8人前の容器ビビン麺。パルドビビン麺ソース1袋、トゥムセラーメンソース1袋、ビビゴ直火ごま油海苔（全型）1枚がそれぞれ別添され、好みで混ぜて食べる。942g・4,085kcal・ナトリウム12,920mg（100gあたり434kcal・1,372mg、1日のナトリウム目安の646%）。容器34×28×9cm、熱湯2.2L。16,800ウォン。",
         th="บะหมี่คลุกในถ้วยแบบ 8 ที่สำหรับรับประทาน ในซีรีส์บะหมี่ยักษ์ของ GS25 ลำดับที่ 4 เปิดตัวเต็มรูปแบบ 18 เมษายน 2024 ซอส Paldo Bibimmyeon 1 ซอง ซอสทึมแซราเมียน 1 ซอง และสาหร่ายงาคั่วบิบิโก 1 แผ่น แยกซองให้คลุกตามชอบ 942 กรัม 4,085 กิโลแคลอรี โซเดียม 12,920 มก. (ต่อ 100 กรัม 434 กิโลแคลอรี 1,372 มก. คิดเป็น 646% ของเกณฑ์โซเดียมต่อวัน) ถ้วย 34×28×9 ซม. น้ำเดือด 2.2 ลิตร 16,800 วอน",
         vi="Mì trộn 8 phần ăn trong hộp cỡ lớn, sản phẩm thứ 4 trong dòng mì khổng lồ của GS25, chính thức bán từ 18/4/2024. Sốt Paldo Bibimmyeon, sốt mì Teumsae và một lá rong biển rang dầu mè Bibigo đóng riêng để trộn theo khẩu vị. 942 g, 4.085 kcal, natri 12.920 mg (100 g: 434 kcal, 1.372 mg; 646% ngưỡng natri hằng ngày). Hộp 34×28×9 cm, nước sôi 2,2 L. 16.800 won.",
         es="El cuarto de la serie de fideos gigantes de GS25, lanzado oficialmente el 18 de abril de 2024: una cubeta de fideos bibim para ocho personas. La salsa Paldo Bibimmyeon, la salsa Teumsae y una hoja de alga con aceite de sésamo Bibigo van por separado para mezclar al gusto. 942 g, 4.085 kcal, 12.920 mg de sodio (434 kcal, 1.372 mg por 100 g; 646% de la referencia diaria). Cubeta 34×28×9 cm, 2,2 L de agua hirviendo. 16.800 wones."),
       points=dict(ko=["GS25 틈새비김면, 2024-04-18·16,800원", "8인분 점보 용기(942g)·팔도비빔면 소스+틈새라면 소스+김", "4,085kcal·나트륨 12,920mg(1일 기준치 646%)"],
                   en=["GS25 Teumsae Bigim Myeon, 2024-04-18, ₩16,800", "8-serving jumbo tub (942 g) with Bibimmyeon + Teumsae sauces + seaweed", "4,085 kcal, 12,920 mg sodium (646% daily reference)"]),
       reviews=[("점보도전", 4, 4, "8인분에 1만 6,800원이면 인당 2,100원꼴이네요.", "Eight servings for ₩16,800 is about ₩2,100 each."),
                ("비빔면러버", 4, 4, "틈새 소스와 비빔면 소스를 반반 섞으니 매콤새콤해요.", "Half Teumsae sauce, half Bibim sauce is spicy and tangy."),
                ("김싸서", 4, 4, "전장김에 싸 먹으니 맛이 확 살아요.", "Wrapping it in the full seaweed sheet really lifts the taste.")]),

  # ---------------------------------------------------------------
  # 일본 5종
  # ---------------------------------------------------------------
  dict(id="seven-premium-tomita-buta-mazesoba", ko="7프리미엄 中華蕎麦とみ田 감수 豚まぜそば",
       en="7-Premium Chuka Soba Tomita-supervised Pork Maze-soba",
       brand_ko="세븐일레븐", brand_en="7-Eleven", country="JP", cat="stir", formats=["cup"],
       poster="images/seven-premium-tomita-buta-mazesoba.jpg", posterFrom="세븐일레븐 공식 제품컷", tone="#8B5E3C",
       taste=dict(heat=2, salt=4, savor=5, nutty=2, sweet=2, body=5, noodle=5, arom=4),
       price=dict(bag=None, cup=268), released="2026-12-08",
       desc=dict(
         ko="세븐일레븐 PB '7프리미엄'이 2026년 12월 8일 재발매한 중화소바 토미타 감수 돈마제소바(2025년 판매 후 재등장). 750kcal·나트륨 2,633mg(식염 6.7g×393). 극태면 130g을 사용하고 농후한 돈코츠 쇼유 다레와 생니쿤, 별첨 후리카케를 더했다. 268엔(세전·세후 289.44엔). 총 중량은 확인되지 않아 미확인.",
         en="Seven-Eleven's 7-Premium Chuka Soba Tomita-supervised pork maze-soba, re-released on 8 December 2026 after a 2025 run. 750 kcal, 6.7 g salt equivalent (2,633 mg sodium). Extra-thick 130 g noodles with rich tonkotsu-shoyu tare, fresh garlic and a separate topping packet. ¥268 before tax (¥289.44 incl.). Total weight not published (unconfirmed).",
         zh="7-Eleven PB“7-Premium”于2026年12月8日重新发售的中华荞麦 富田监修猪肉拌面（2025年销售后再度登场）。750千卡、食盐相当量6.7克（钠2,633毫克）。采用130克极粗面，配浓厚豚骨酱油酱汁、生蒜和另附撒料。268日元（税前，含税289.44日元）。总重量未公开（未确认）。",
         ja="セブン-イレブンのPB「7プレミアム」が2026年12月8日に再発売した中華蕎麦とみ田監修の豚まぜそば（2025年の販売後に再登場）。750kcal・食塩相当量6.7g（ナトリウム2,633mg）。極太麺130gに濃厚な豚骨醤油だれ、生ニンニク、別添ふりかけを合わせた。268円（税別・税込289.44円）。総内容量は未公開（未確認）。",
         th="บะหมี่แห้งคลุกเนื้อหมูที่รับรองโดย Chuka Soba Tomita ของ 7-Premium เซเว่นอีเลฟเว่น วางขายอีกครั้ง 8 ธันวาคม 2026 (เคยขายในปี 2025) 750 กิโลแคลอรี เกลือ 6.7 กรัม (โซเดียม 2,633 มก.) เส้นหนาพิเศษ 130 กรัม กับซอสโทนโกสึโชยุเข้มข้น กระเทียมสด และผงโรยแยกซอง 268 เยนก่อนภาษี (289.44 เยนรวมภาษี) น้ำหนักรวมไม่เปิดเผย (ไม่ยืนยัน)",
         vi="Mì trộn khô thịt heo do Chuka Soba Tomita giám sát của 7-Premium (7-Eleven), tái phát hành ngày 8/12/2026 (từng bán năm 2025). 750 kcal, muối tương đương 6,7 g (natri 2.633 mg). Sợi mì siêu dày 130 g với sốt tonkotsu shoyu đậm, tỏi tươi và gói rắc riêng. 268 yên chưa thuế (289,44 yên gồm thuế). Tổng khối lượng chưa công bố (chưa xác nhận).",
         es="Maze-soba de cerdo supervisado por Chuka Soba Tomita de 7-Premium (7-Eleven), relanzado el 8 de diciembre de 2026 tras su venta en 2025. 750 kcal, 6,7 g de sal equivalente (2.633 mg de sodio). Fideos extragruesos de 130 g con tare tonkotsu-shoyu intenso, ajo fresco y sobre de topping aparte. 268 yenes sin impuestos (289,44 con IVA). Peso total no publicado (sin confirmar)."),
       points=dict(ko=["7프리미엄 中華蕎麦とみ田 감수 豚まぜそば, 2026-12-08 재발매·268엔(세전)", "극태면 130g + 농후 돈코츠 쇼유 다레 + 생니쿤", "750kcal·식염 6.7g(2,633mg) · 총중량 미확인"],
                   en=["7-Premium Tomita pork maze-soba, re-released 2026-12-08, ¥268 before tax", "130 g extra-thick noodles + rich tonkotsu-shoyu tare + fresh garlic", "750 kcal, 6.7 g salt (2,633 mg); total weight not published"]),
       reviews=[("豚骨醤油", 4, 5, "豚骨醤油だれが太麺にしっかり絡みます。", "The tonkotsu-shoyu tare clings well to the thick noodles."),
                ("生ニンニク", 4, 5, "生ニンニクを混ぜるとパンチが一気に増します。", "Mixing in the fresh garlic really boosts the punch."),
                ("まぜそば派", 4, 4, "750kcalの食べ応え、極太麺のワシワシ感がいい。", "750 kcal of substance with a satisfying wavy thick noodle.")]),

  dict(id="seven-premium-sumire-allstars-miso", ko="7프리미엄 すみれオールスターズ ムラナカの一杯 味噌ラーメン",
       en="Sumire All Stars Muranaka no Ippai Miso Ramen",
       brand_ko="야마다이", brand_en="Yamadai", country="JP", cat="soup", formats=["cup"],
       poster="images/seven-premium-sumire-allstars-miso.jpg", posterFrom="제품 실사 컷(캡프멘 리뷰)", tone="#B3591B",
       taste=dict(heat=1, salt=5, savor=5, nutty=3, sweet=2, body=5, noodle=5, arom=4),
       price=dict(bag=None, cup=600), released="2026-08-02",
       desc=dict(
         ko="삿포로 미소라멘 명점 'すみれ'와 제자들 'すみれオールスターズ'의 컵라면(야마다이 제조, 세븐일레븐 판매). 돼지뼈 베이스의 농후한 미소 스프에 볶음풍 기름, 양파·참깨·마늘·생강·산초를 더했고 노ンフ라이 태면 65g에 레토르트 차슈·멘마, 콩나물·다진 고기·파 건더기를 넣었다. 163g(면 65g) 523kcal·나트륨 3,616mg(식염 9.2g×393·100g당 321kcal·2,218mg). 600엔(세전·세후 648엔). 2027년 1월 6일 세븐일레븐 판매 목록에 다시 올랐다.",
         en="A cup ramen from Sapporo miso ramen legend Sumire and its disciples' group Sumire All Stars (made by Yamadai, sold at 7-Eleven). A rich pork-bone miso broth with wok-fried oil, onion, sesame, garlic, ginger and sansho, non-fried thick noodles 65 g, retort chashu and menma, plus bean sprouts, minced meat and green onion. 163 g (65 g noodles), 523 kcal, 9.2 g salt equivalent (3,616 mg sodium; 321 kcal, 2,218 mg per 100 g). ¥600 before tax (¥648 incl.). Back in Seven-Eleven listings on 6 January 2027.",
         zh="札幌味噌拉面名店“すみれ”与弟子们组成的“すみれオールスターズ”推出的杯面（山田井制造，7-Eleven销售）。豚骨底浓厚味噌汤加炒香油脂、洋葱、芝麻、大蒜、生姜和山椒，配65克非油炸粗面，以及软包叉烧、笋干、豆芽、肉末和葱花。163克（面65克）、523千卡、食盐相当量9.2克（钠3,616毫克，每100克321千卡、2,218毫克）。600日元（税前，含税648日元）。2027年1月6日再次出现在7-Eleven销售列表。",
         ja="札幌味噌ラーメンの名店「すみれ」とその弟子たち「すみれオールスターズ」のカップ麺（ヤマダイ製造、セブン-イレブン販売）。豚骨ベースの濃厚味噌スープに炒め風味の油、玉ねぎ・すりごま・ニンニク・生姜・山椒を効かせ、ノンフライ太麺65gにレトルトチャーシュー・メンマ、もやし・挽肉・ねぎを加えた。163g（めん65g）・523kcal・食塩相当量9.2g（ナトリウム3,616mg、100gあたり321kcal・2,218mg）。600円（税別・税込648円）。2027年1月6日にセブン-イレブンの販売リストへ再登場。",
         th="บะหมี่ถ้วยจากตำนานมิโซราเมนซัปโปโร 'Sumire' และกลุ่มลูกศิษย์ 'Sumire All Stars' (ผลิตโดย Yamadai ขายที่เซเว่นอีเลฟเว่น) น้ำซุปมิโซะกระดูกหมูเข้มข้นใส่น้ำมันผัด หอมหัวใหญ่ งา กระเทียม ขิง ซานโช เส้นไม่อัดน้ำมันหนา 65 กรัม กับชาชูและเม็นมะบรรจุรีทอร์ต ถั่วงอก หมูสับ ต้นหอม 163 กรัม (เส้น 65 กรัม) 523 กิโลแคลอรี เกลือ 9.2 กรัม (โซเดียม 3,616 มก. ต่อ 100 กรัม 321 กิโลแคลอรี 2,218 มก.) 600 เยนก่อนภาษี (648 เยนรวมภาษี) กลับเข้าสู่รายการขายเซเว่นอีเลฟเว่น 6 มกราคม 2027",
         vi="Mì cốc từ huyền thoại mì miso Sapporo 'Sumire' và nhóm học trò 'Sumire All Stars' (Yamadai sản xuất, bán tại 7-Eleven). Nước dùng miso xương heo đậm với dầu xào, hành tây, vừng, tỏi, gừng, sansho; sợi mì dày không chiên 65 g, chashu và menma đóng gói retort, thêm giá đỗ, thịt băm, hành lá. 163 g (mì 65 g), 523 kcal, muối tương đương 9,2 g (natri 3.616 mg; 100 g: 321 kcal, 2.218 mg). 600 yên chưa thuế (648 yên gồm thuế). Trở lại danh sách bán của 7-Eleven ngày 6/1/2027.",
         es="Ramen en vaso de la leyenda del miso ramen de Sapporo Sumire y su grupo de discípulos Sumire All Stars (fabricado por Yamadai, vendido en 7-Eleven). Caldo de miso con base de cerdo, aceite salteado, cebolla, sésamo, ajo, jengibre y sansho; fideos gruesos sin freír de 65 g, chashu y menma en retort, brotes de soja, carne picada y cebolleta. 163 g (65 g de fideos), 523 kcal, 9,2 g de sal equivalente (3.616 mg de sodio; 321 kcal, 2.218 mg por 100 g). 600 yenes sin impuestos (648 con IVA). Vuelve a las listas de 7-Eleven el 6 de enero de 2027."),
       points=dict(ko=["すみれオールスターズ ムラナカの一杯 味噌ラーメン, 600엔(세전)·2026-08-02", "야마다이 제조·노ンフ라이 태면 65g·レ토르트 차슈·멘마", "163g 523kcal·식염 9.2g(3,616mg)"],
                   en=["Sumire All Stars Muranaka no Ippai Miso Ramen, ¥600 before tax, 2026-08-02", "Made by Yamadai; non-fried 65 g noodles, retort chashu and menma", "163 g, 523 kcal, 9.2 g salt (3,616 mg)"]),
       reviews=[("純すみ系", 4, 5, "생강과 산초 향이 확 살아 있는 미소 스프예요.", "The miso broth really pops with ginger and sansho."),
                ("600円", 4, 4, "600엔은 비싸지만 차슈·멘마까지 들어 있어요.", "¥600 is steep, but it includes chashu and menma."),
                ("노ンフライ", 4, 4, "노ンフ라이 태면의 쫄깃함이 좋아요.", "Love the chew of the non-fried thick noodles.")]),

  dict(id="seven-premium-ninniku-shoyu-mazesoba", ko="7프리미엄 にんにく醤油まぜそば",
       en="7-Premium Garlic Shoyu Maze-soba",
       brand_ko="세븐일레븐", brand_en="7-Eleven", country="JP", cat="stir", formats=["cup"],
       poster="images/seven-premium-ninniku-shoyu-mazesoba.jpg", posterFrom="세븐일레븐 공식 제품컷", tone="#C9A227",
       taste=dict(heat=2, salt=5, savor=5, nutty=2, sweet=2, body=5, noodle=4, arom=5),
       price=dict(bag=None, cup=248), released="2027-01-06",
       desc=dict(
         ko="세븐일레븐 PB '7프리미엄'의 니니쿠 쇼유 마제소바(닛신 제조). 2026년 9월 22일 첫 출시 뒤 2027년 1월 6일 재판매한다. 163g(면 130g) 750kcal·나트륨 2,515mg(식염 6.4g×393·100g당 460kcal·1,543mg). 극태면에 마늘을 넣은 특제 다레, 마늘칩 후리카케, 별첨 갈릭마요를 더했다. 248엔(세전·세후 268엔). 5분.",
         en="Seven-Eleven's 7-Premium garlic shoyu maze-soba (made by Nissin). First released 22 September 2026 and re-released 6 January 2027. 163 g (130 g noodles), 750 kcal, 6.4 g salt equivalent (2,515 mg sodium; 460 kcal, 1,543 mg per 100 g). Extra-thick noodles with a garlic-loaded special tare, garlic-chip topping and a separate garlic mayo. ¥248 before tax (¥268 incl.). 5 minutes.",
         zh="7-Eleven PB“7-Premium”大蒜酱油拌面（日清制造）。2026年9月22日首次上市后于2027年1月6日再售。163克（面130克）、750千卡、食盐相当量6.4克（钠2,515毫克，每100克460千卡、1,543毫克）。极粗面配加蒜特制酱汁、蒜片撒料和另附蒜香蛋黄酱。248日元（税前，含税268日元）。5分钟。",
         ja="セブン-イレブンPB「7プレミアム」のにんにく醤油まぜそば（日清食品製造）。2026年9月22日の初発売後、2027年1月6日に再販売。163g（めん130g）・750kcal・食塩相当量6.4g（ナトリウム2,515mg、100gあたり460kcal・1,543mg）。極太麺にニンニク入り特製だれ、ニンニクチップふりかけ、別添ガーリックマヨを合わせた。248円（税別・税込268円）。5分。",
         th="บะหมี่แห้งคลุกโชยูกระเทียมของ 7-Premium เซเว่นอีเลฟเว่น (ผลิตโดยนิชชิน) เปิดตัวครั้งแรก 22 กันยายน 2026 และกลับมาขายอีกครั้ง 6 มกราคม 2027 163 กรัม (เส้น 130 กรัม) 750 กิโลแคลอรี เกลือ 6.4 กรัม (โซเดียม 2,515 มก. ต่อ 100 กรัม 460 กิโลแคลอรี 1,543 มก.) เส้นหนาพิเศษกับซอสพิเศษใส่กระเทียม ผงเกล็ดกระเทียม และมายองเนสกระเทียมแยกซอง 248 เยนก่อนภาษี (268 เยนรวมภาษี) 5 นาที",
         vi="Mì trộn khô tỏi shoyu của 7-Premium (7-Eleven, Nissin sản xuất). Ra mắt lần đầu 22/9/2026, bán lại ngày 6/1/2027. 163 g (mì 130 g), 750 kcal, muối tương đương 6,4 g (natri 2.515 mg; 100 g: 460 kcal, 1.543 mg). Sợi mì siêu dày với sốt đặc biệt thêm tỏi, vụn tỏi rắc và sốt mayonnaise tỏi riêng. 248 yên chưa thuế (268 yên gồm thuế). 5 phút.",
         es="Maze-soba de shoyu y ajo de 7-Premium (7-Eleven, fabricado por Nissin). Estrenado el 22 de septiembre de 2026 y relanzado el 6 de enero de 2027. 163 g (130 g de fideos), 750 kcal, 6,4 g de sal equivalente (2.515 mg de sodio; 460 kcal, 1.543 mg por 100 g). Fideos extragruesos con tare especial con ajo, topping de láminas de ajo y mayonesa de ajo aparte. 248 yenes sin impuestos (268 con IVA). 5 minutos."),
       points=dict(ko=["7프리미엄 にんにく醤油まぜそば, 2027-01-06 재판매·248엔(세전)", "극태면 130g·마늘 다레·마늘칩 후리카케·별첨 갈릭마요", "163g 750kcal·식염 6.4g(2,515mg)"],
                   en=["7-Premium Garlic Shoyu Maze-soba, re-released 2027-01-06, ¥248 before tax", "130 g extra-thick noodles, garlic tare, garlic chips and garlic mayo", "163 g, 750 kcal, 6.4 g salt (2,515 mg)"]),
       reviews=[("ガーリック", 4, 5, "ガーリックマヨをかけると濃厚さが倍増します。", "The garlic mayo doubles the richness."),
                ("大盛", 4, 4, "麺130gはやっぱり食べ応えがあります。", "130 g of noodles is a proper big portion."),
                ("夜食", 4, 4, "黒胡椒とニンニクでクセになる味。", "Black pepper and garlic make it addictive.")]),

  dict(id="maruchan-tanakashoten-karaoni-tonkotsu", ko="마루짱 田中商店 辛오니 농후 돈코츠",
       en="Maruchan Tanakashoten Kara-oni Rich Tonkotsu",
       brand_ko="마루짱", brand_en="Maruchan", country="JP", cat="soup", formats=["cup"],
       poster="images/maruchan-tanakashoten-karaoni-tonkotsu.jpg", posterFrom="제품 실사 컷(캡프멘 리뷰)", tone="#B3261E",
       taste=dict(heat=4, salt=4, savor=5, nutty=2, sweet=1, body=5, noodle=4, arom=3),
       price=dict(bag=None, cup=248), released="2027-01-11",
       desc=dict(
         ko="도쿄 아다치구의 돈코츠 명점 '博多長浜らーめん 田中商店'가 감수한 세븐일레븐 한정 컵라면(동양수산 제조)으로 2027년 1월 11일 재발매. 간장 양념 다진 고기 토핑 '赤オニ(카라오니)'를 이미지한 매콤한 농후 돈코츠 스프에 극세면 75g, 별첨 특제 스프. 108g(면 75g) 494kcal·나트륨 2,358mg(식염 6.0g×393·100g당 457kcal·2,183mg). 248엔(세전·세후 268엔). 2분.",
         en="A 7-Eleven-exclusive cup ramen supervised by Tokyo Adachi-ku tonkotsu shop Hakata Nagahama Ramen Tanakashoten (made by Toyo Suisan), re-released 11 January 2027. Rich spicy tonkotsu broth inspired by its 'kara-oni' chili-minced-meat topping, with 75 g extra-thin noodles and a separate special soup sachet. 108 g (75 g noodles), 494 kcal, 6.0 g salt equivalent (2,358 mg sodium; 457 kcal, 2,183 mg per 100 g). ¥248 before tax (¥268 incl.). 2 minutes.",
         zh="东京足立区豚骨名店“博多长浜らーめん 田中商店”监修的7-Eleven限定杯面（东洋水产制造），2027年1月11日再发售。以招牌辣味肉末配料“赤鬼”为灵感的辛辣浓厚豚骨汤，配75克极细面及另附特制汤包。108克（面75克）、494千卡、食盐相当量6.0克（钠2,358毫克，每100克457千卡、2,183毫克）。248日元（税前，含税268日元）。2分钟。",
         ja="東京・足立区のとんこつ名店「博多長浜らーめん 田中商店」監修のセブン-イレブン限定カップ麺（東洋水産製造）。2027年1月11日再発売。名物トッピング「赤オニ（辛子挽肉）」をイメージした旨辛の濃厚とんこつスープに極細麺75g、別添特製スープ。108g（めん75g）・494kcal・食塩相当量6.0g（ナトリウム2,358mg、100gあたり457kcal・2,183mg）。248円（税別・税込268円）。2分。",
         th="บะหมี่ถ้วยเฉพาะเซเว่นอีเลฟเว่น รับรองโดยร้านโทนโกสึชื่อดังย่านอาดาจิ โตเกียว 'Hakata Nagahama Ramen Tanakashoten' (ผลิตโดยโทโยซุยซัง) กลับมาขาย 11 มกราคม 2027 น้ำซุปโทนโกสึเข้มข้นเผ็ดแรง แรงบันดาลใจจากท็อปปิ้ง 'คาราโอนิ' เนื้อสับพริก กับเส้นเล็กพิเศษ 75 กรัม และซองซุปพิเศษแยก 108 กรัม (เส้น 75 กรัม) 494 กิโลแคลอรี เกลือ 6.0 กรัม (โซเดียม 2,358 มก. ต่อ 100 กรัม 457 กิโลแคลอรี 2,183 มก.) 248 เยนก่อนภาษี (268 เยนรวมภาษี) 2 นาที",
         vi="Mì cốc độc quyền 7-Eleven do quán tonkotsu nổi tiếng Hakata Nagahama Ramen Tanakashoten (Adachi, Tokyo) giám sát (Toyo Suisan sản xuất), tái bán ngày 11/1/2027. Nước dùng tonkotsu đậm cay lấy cảm hứng từ topping 'kara-oni' (thịt băm cay), sợi mì siêu nhỏ 75 g và gói nước dùng đặc biệt riêng. 108 g (mì 75 g), 494 kcal, muối tương đương 6,0 g (natri 2.358 mg; 100 g: 457 kcal, 2.183 mg). 248 yên chưa thuế (268 yên gồm thuế). 2 phút.",
         es="Ramen en vaso exclusivo de 7-Eleven supervisado por la famosa tienda de tonkotsu Hakata Nagahama Ramen Tanakashoten de Adachi, Tokio (fabricado por Toyo Suisan), relanzado el 11 de enero de 2027. Caldo tonkotsu rico y picante inspirado en su topping kara-oni de carne picada con chile, con fideos extradelgados de 75 g y sobre de sopa especial aparte. 108 g (75 g de fideos), 494 kcal, 6,0 g de sal equivalente (2.358 mg de sodio; 457 kcal, 2.183 mg por 100 g). 248 yenes sin impuestos (268 con IVA). 2 minutos."),
       points=dict(ko=["마루짱 田中商店 辛오니 농후 돈코츠, 2027-01-11 재발매·248엔(세전)", "세븐일레븐 한정·동양수산 제조·별첨 특제 스프", "108g(면 75g) 494kcal·식염 6.0g(2,358mg)"],
                   en=["Maruchan Tanakashoten Kara-oni Rich Tonkotsu, re-released 2027-01-11, ¥248 before tax", "7-Eleven exclusive, made by Toyo Suisan, separate special soup", "108 g (75 g noodles), 494 kcal, 6.0 g salt (2,358 mg)"]),
       reviews=[("赤オニ", 5, 4, "赤オニの辛子挽肉の旨辛さがスープに溶けます。", "The spicy kara-oni minced meat heat spreads through the soup."),
                ("とんこつ", 4, 4, "臭みが少なく飲みやすい豚骨スープです。", "A clean tonkotsu broth that's easy to drink."),
                ("極細麺", 4, 4, "2分で戻る極細麺がしっかりスープを持ち上げます。", "The 2-minute extra-thin noodles carry the broth well.")]),

  dict(id="weilih-cup-noodle-hot-sour-shrimp-tw", ko="維力 杯麵 酸辣蝦風味 (대만)",
       en="Wei Lih Cup Noodle Hot & Sour Shrimp Flavor (Taiwan)",
       brand_ko="웨이리", brand_en="Wei Lih", country="TW", cat="soup", formats=["cup"],
       poster="images/weilih-cup-noodle-hot-sour-shrimp-tw.jpg", posterFrom="全聯 제품컷", tone="#E8611A",
       taste=dict(heat=4, salt=5, savor=4, nutty=2, sweet=2, body=4, noodle=3, arom=4),
       price=dict(bag=None, cup=20), released="",
       desc=dict(
         ko="대만 웨이리(維力)의 작은 컵면 '杯麵' 시리즈 산라새우(酸辣蝦) 맛. 레몬그라스·갈랑갈·마늘·생강 등 남양 향신료와 새우 향에 산미를 더한 국물이다. 58g 267kcal·나트륨 1,579mg(100g당 460kcal·2,723mg). 全聯 20타이위안. 출시일은 확인되지 않아 미확인(2026년 10월 판매 확인).",
         en="Wei Lih's small-cup 'Cup Noodle' in a hot-and-sour shrimp flavour. Lemongrass, galangal, garlic and ginger give a Southeast Asian aroma with shrimp and a sour, spicy broth. 58 g, 267 kcal, 1,579 mg sodium (460 kcal, 2,723 mg per 100 g). NT$20 at PXMart. Release date not confirmed; on sale as of October 2026.",
         zh="维力小杯面“杯麵”系列的酸辣虾风味。香茅、南姜、大蒜、生姜等南洋香料配上虾香，汤头酸辣开胃。58克、267千卡、钠1,579毫克（每100克460千卡、2,723毫克）。全联20元新台币。上市日期未确认（2026年10月确认在售）。",
         ja="台湾・維力（ウェイリー）の小型カップ麺「杯麺」シリーズの酸辣蝦味。レモングラス・ガランガル・ニンニク・生姜など東南アジア系スパイスと海老の香りに酸味を加えたスープ。58g・267kcal・ナトリウム1,579mg（100gあたり460kcal・2,723mg）。全聯で20台湾ドル。発売日は未確認（2026年10月に販売確認）。",
         th="บะหมี่ถ้วยเล็กซีรีส์ 'Cup Noodle' ของ Wei Lih ไต้หวัน รสกุ้งเปรี้ยวเผ็ด (酸辣蝦) ตะไคร้ ข่า กระเทียม ขิง และเครื่องเทศเอเชียตะวันออกเฉียงใต้ ผสมกลิ่นกุ้งและรสเปรี้ยวเผ็ด 58 กรัม 267 กิโลแคลอรี โซเดียม 1,579 มก. (ต่อ 100 กรัม 460 กิโลแคลอรี 2,723 มก.) 20 ดอลลาร์ไต้หวันที่ PXMart ไม่ยืนยันวันวางขาย (พบขายตุลาคม 2026)",
         vi="Mì cốc nhỏ 'Cup Noodle' của Wei Lih (Đài Loan) vị tôm chua cay. Sả, riềng, tỏi, gừng và gia vị Đông Nam Á hòa cùng hương tôm và vị chua cay. 58 g, 267 kcal, natri 1.579 mg (100 g: 460 kcal, 2.723 mg). 20 Đài tệ tại PXMart. Ngày ra mắt chưa xác nhận (thấy bán từ tháng 10/2026).",
         es="Fideo en vaso pequeño 'Cup Noodle' de Wei Lih (Taiwán) sabor camarón agridulce y picante. Citronela, galanga, ajo y jengibre dan un aroma del sudeste asiático con camarón y un caldo ácido y picante. 58 g, 267 kcal, 1.579 mg de sodio (460 kcal, 2.723 mg por 100 g). 20 dólares taiwaneses en PXMart. Fecha de lanzamiento sin confirmar (a la venta en octubre de 2026)."),
       points=dict(ko=["維力 杯麵 酸辣蝦風味, 58g·NT$20(全聯)", "레몬그라스·갈랑갈 등 남양 향신료+새우·산미 국물", "58g 267kcal·나트륨 1,579mg · 출시일 미확인"],
                   en=["Wei Lih Cup Noodle Hot & Sour Shrimp Flavor, 58 g, NT$20 at PXMart", "Lemongrass, galangal and other SE Asian spices with shrimp and sour heat", "58 g, 267 kcal, 1,579 mg sodium; release date not confirmed"]),
       reviews=[("酸辣蝦", 4, 3, "レモングラスの香りと海老の酸辣スープが個性的です。", "Lemongrass aroma with a sour-spicy shrimp broth is distinctive."),
                ("小腹", 4, 3, "58gだから小腹が空いた時にちょうどいい。", "58 g is just right for a small craving."),
                ("コスパ", 4, 3, "20元でこの酸辣感はお得です。", "That sour-spicy kick for NT$20 is a steal.")]),

  # ---------------------------------------------------------------
  # 해외 4종
  # ---------------------------------------------------------------
  dict(id="nongshim-bowl-noodle-chipotle-shrimp-us", ko="농심 볼누들 스파이시 치폴레 슈림프 (미국)",
       en="Nongshim Bowl Noodle Spicy Chipotle & Shrimp (US)",
       brand_ko="농심", brand_en="Nongshim", country="US", cat="soup", formats=["cup"],
       poster="images/nongshim-bowl-noodle-chipotle-shrimp-us.jpg", posterFrom="농심 미국 공식 제품컷", tone="#7B2D8E",
       taste=dict(heat=4, salt=5, savor=4, nutty=2, sweet=2, body=4, noodle=4, arom=4),
       price=dict(bag=None, cup=1.99), released="2026-09",
       desc=dict(
         ko="농심 미국법인이 2026년 9월 새 용기 디자인과 함께 선보인 볼누들 신제품. 훈연 할라피뇨(치폴레)의 매운맛과 새우 베이스 국물, 블랙페퍼가 특징이다. 1볼 86g 390kcal·나트륨 1,820mg(100g당 453kcal·2,116mg). H Mart 1.59달러(정상 1.99달러), 온라인 약 1.99달러.",
         en="A new Nongshim Bowl Noodle flavour that arrived with the line's redesigned packaging in September 2026. Smoky chipotle (smoked jalapeño) heat with a shrimp-based broth and black pepper. 86 g bowl, 390 kcal, 1,820 mg sodium (453 kcal, 2,116 mg per 100 g). $1.59 at H Mart (regular $1.99), about $1.99 online.",
         zh="农心美国法人于2026年9月随新容器设计推出的Bowl Noodle新品。以烟熏哈拉佩尼奥（Chipotle）辣味、虾味汤底和黑胡椒为特色。每碗86克、390千卡、钠1,820毫克（每100克453千卡、2,116毫克）。H Mart 1.59美元（原价1.99美元），线上约1.99美元。",
         ja="農心米国法人が2026年9月、容器デザイン刷新とともに発売したボウルヌードルの新味。燻製ハラペーニョ（チポトレ）の辛味と海老ベースのスープ、黒胡椒が特徴。1ボウル86g・390kcal・ナトリウム1,820mg（100gあたり453kcal・2,116mg）。H Martで1.59ドル（通常1.99ドル）、オンラインで約1.99ドル。",
         th="รสใหม่ของ Nongshim Bowl Noodle ที่เปิดตัวพร้อมดีไซน์ถ้วยใหม่เดือนกันยายน 2026 ความเผ็ดของชิโปเตล (ฮาลาเปญโญรมควัน) กับน้ำซุปฐานกุ้งและพริกไทยดำ 1 ชาม 86 กรัม 390 กิโลแคลอรี โซเดียม 1,820 มก. (ต่อ 100 กรัม 453 กิโลแคลอรี 2,116 มก.) H Mart 1.59 ดอลลาร์ (ปกติ 1.99 ดอลลาร์) ออนไลน์ราว 1.99 ดอลลาร์",
         vi="Hương vị mới của Nongshim Bowl Noodle ra mắt cùng thiết kế cốc mới vào tháng 9/2026. Vị cay của ớt chipotle hun khói (jalapeño hun khói) cùng nước dùng hải sản tôm và tiêu đen. 1 cốc 86 g, 390 kcal, natri 1.820 mg (100 g: 453 kcal, 2.116 mg). H Mart 1,59 USD (giá thường 1,99 USD), mua online khoảng 1,99 USD.",
         es="Nuevo sabor de Nongshim Bowl Noodle llegado con el rediseño del envase en septiembre de 2026. Picante de chipotle (jalapeño ahumado) en caldo base de camarón con pimienta negra. 1 bol de 86 g, 390 kcal, 1.820 mg de sodio (453 kcal, 2.116 mg por 100 g). 1,59 dólares en H Mart (normal 1,99), unos 1,99 en línea."),
       points=dict(ko=["농심 볼누들 스파이시 치폴레 & 슈림프, 2026-09 미국·$1.99", "훈연 할라피뇨+새우 국물, 새 용기 디자인", "86g 390kcal·나트륨 1,820mg"],
                   en=["Nongshim Bowl Noodle Spicy Chipotle & Shrimp, 2026-09 US, $1.99", "Smoked chipotle heat + shrimp broth, redesigned bowl", "86 g, 390 kcal, 1,820 mg sodium"]),
       reviews=[("チポトレ", 4, 4, "燻製ハラペーニョの香りと海老の旨みが合います。", "Smoky jalapeño aroma works well with the shrimp umami."),
                ("辛口", 4, 4, "米国のボウルヌードルの中ではしっかり辛い方です。", "On the spicier side for a US bowl noodle."),
                ("お手頃", 4, 4, "1.99ドルでこの量なら満足です。", "Good value at $1.99 for this size.")]),

  dict(id="nongshim-bowl-noodle-spicy-cheese-us", ko="농심 볼누들 스파이시 치즈 (미국)",
       en="Nongshim Bowl Noodle Spicy Cheese (US)",
       brand_ko="농심", brand_en="Nongshim", country="US", cat="soup", formats=["cup"],
       poster="images/nongshim-bowl-noodle-spicy-cheese-us.jpg", posterFrom="농심 미국 공식 제품컷", tone="#E0B020",
       taste=dict(heat=4, salt=5, savor=4, nutty=2, sweet=2, body=4, noodle=4, arom=3),
       price=dict(bag=None, cup=1.99), released="2026-09",
       desc=dict(
         ko="농심 미국법인이 2026년 9월 새 용기 디자인과 함께 내놓은 볼누들 신제품. 매운맛에 체더 치즈 풍미를 더한 국물이다. 1볼 86g 380kcal·나트륨 1,830mg(100g당 442kcal·2,128mg). 온라인 약 1.99달러(아마존 12입 번들 판매).",
         en="Another new Nongshim Bowl Noodle flavour from the September 2026 packaging refresh. Chili heat with cheddar cheese flavour in the broth. 86 g bowl, 380 kcal, 1,830 mg sodium (442 kcal, 2,128 mg per 100 g). About $1.99 online (sold in 12-packs on Amazon).",
         zh="农心美国法人于2026年9月随新容器设计推出的另一款Bowl Noodle新品。辣味中融入切达奶酪风味的汤底。每碗86克、380千卡、钠1,830毫克（每100克442千卡、2,128毫克）。线上约1.99美元（亚马逊12入装销售）。",
         ja="農心米国法人が2026年9月の容器リニューアルとともに発売したボウルヌードルの新味。辛味にチェダーチーズ風味を加えたスープ。1ボウル86g・380kcal・ナトリウム1,830mg（100gあたり442kcal・2,128mg）。オンラインで約1.99ドル（Amazonでは12個パック販売）。",
         th="รสใหม่อีกหนึ่งของ Nongshim Bowl Noodle จากดีไซน์ถ้วยใหม่เดือนกันยายน 2026 ความเผ็ดกับรสชีดาร์ในน้ำซุป 1 ชาม 86 กรัม 380 กิโลแคลอรี โซเดียม 1,830 มก. (ต่อ 100 กรัม 442 กิโลแคลอรี 2,128 มก.) ออนไลน์ราว 1.99 ดอลลาร์ (ขายแพ็ก 12 ชามบน Amazon)",
         vi="Thêm một hương vị Nongshim Bowl Noodle mới từ đợt làm mới bao bì tháng 9/2026. Vị cay kết hợp hương phô mai cheddar trong nước dùng. 1 cốc 86 g, 380 kcal, natri 1.830 mg (100 g: 442 kcal, 2.128 mg). Khoảng 1,99 USD online (bán theo lốc 12 cốc trên Amazon).",
         es="Otro sabor nuevo de Nongshim Bowl Noodle del rediseño de septiembre de 2026. Picante con sabor a queso cheddar en el caldo. 1 bol de 86 g, 380 kcal, 1.830 mg de sodio (442 kcal, 2.128 mg por 100 g). Unos 1,99 dólares en línea (se vende en packs de 12 en Amazon)."),
       points=dict(ko=["농심 볼누들 스파이시 치즈, 2026-09 미국·약 $1.99", "매운맛+체더 치즈 풍미 국물", "86g 380kcal·나트륨 1,830mg"],
                   en=["Nongshim Bowl Noodle Spicy Cheese, 2026-09 US, about $1.99", "Chili heat + cheddar cheese broth", "86 g, 380 kcal, 1,830 mg sodium"]),
       reviews=[("チーズ", 4, 4, "チェダーのコクが辛味をまろやかにします。", "The cheddar richness softens the heat."),
                ("米国味", 4, 4, "韓国の辛ラーメンよりマイルドなチーズ味。", "A cheesier, milder take than Korean spicy ramen."),
                ("夜食", 4, 4, "お湯4分で手軽に食べられます。", "Ready in 4 minutes of hot water.")]),

  dict(id="weilih-cup-noodle-stewed-beef-tw", ko="維力 杯麵 清燉牛肉風味 (대만)",
       en="Wei Lih Cup Noodle Stewed Beef Flavor (Taiwan)",
       brand_ko="웨이리", brand_en="Wei Lih", country="TW", cat="soup", formats=["cup"],
       poster="images/weilih-cup-noodle-stewed-beef-tw.jpg", posterFrom="全聯 제품컷", tone="#4C8C4A",
       taste=dict(heat=1, salt=4, savor=4, nutty=2, sweet=2, body=4, noodle=3, arom=3),
       price=dict(bag=None, cup=20), released="",
       desc=dict(
         ko="대만 웨이리(維力)의 작은 컵면 '杯麵' 시리즈 청돈우육(맑은 소고기탕) 맛. 담백하고 순한 소고기 국물에 작은 56g 용량으로 간식용이다. 56g 258kcal·나트륨 1,462mg(100g당 461kcal·2,611mg). 全聯 20타이위안. 출시일은 확인되지 않아 미확인(2026년 10월 판매 확인).",
         en="Wei Lih's small-cup 'Cup Noodle' in a clear stewed beef flavour. A light, gentle beef broth in a snack-sized 56 g cup. 56 g, 258 kcal, 1,462 mg sodium (461 kcal, 2,611 mg per 100 g). NT$20 at PXMart. Release date not confirmed; on sale as of October 2026.",
         zh="维力小杯面“杯麵”系列的清炖牛肉风味。清爽温和的牛肉汤，56克小容量适合当点心。56克、258千卡、钠1,462毫克（每100克461千卡、2,611毫克）。全联20元新台币。上市日期未确认（2026年10月确认在售）。",
         ja="台湾・維力（ウェイリー）の小型カップ麺「杯麺」シリーズの清燉牛肉味。あっさりやさしい牛肉スープで、56gのスナックサイズ。56g・258kcal・ナトリウム1,462mg（100gあたり461kcal・2,611mg）。全聯で20台湾ドル。発売日は未確認（2026年10月に販売確認）。",
         th="บะหมี่ถ้วยเล็กซีรีส์ 'Cup Noodle' ของ Wei Lih ไต้หวัน รสเนื้อตุ๋นน้ำใส น้ำซุปเนื้อรสเบา อ่อนโยน ขนาด 56 กรัม เหมาะเป็นของว่าง 56 กรัม 258 กิโลแคลอรี โซเดียม 1,462 มก. (ต่อ 100 กรัม 461 กิโลแคลอรี 2,611 มก.) 20 ดอลลาร์ไต้หวันที่ PXMart ไม่ยืนยันวันวางขาย (พบขายตุลาคม 2026)",
         vi="Mì cốc nhỏ 'Cup Noodle' của Wei Lih (Đài Loan) vị bò hầm thanh đạm. Nước dùng bò nhẹ nhàng, cốc nhỏ 56 g dùng như bữa phụ. 56 g, 258 kcal, natri 1.462 mg (100 g: 461 kcal, 2.611 mg). 20 Đài tệ tại PXMart. Ngày ra mắt chưa xác nhận (thấy bán từ tháng 10/2026).",
         es="Fideo en vaso pequeño 'Cup Noodle' de Wei Lih (Taiwán) sabor ternera estofada clara. Caldo de ternera suave y ligero en un vaso pequeño de 56 g para picar. 56 g, 258 kcal, 1.462 mg de sodio (461 kcal, 2.611 mg por 100 g). 20 dólares taiwaneses en PXMart. Fecha de lanzamiento sin confirmar (a la venta en octubre de 2026)."),
       points=dict(ko=["維力 杯麵 清燉牛肉風味, 56g·NT$20(全聯)", "맑고 담백한 소고기 국물·작은 간식용 컵", "56g 258kcal·나트륨 1,462mg · 출시일 미확인"],
                   en=["Wei Lih Cup Noodle Stewed Beef Flavor, 56 g, NT$20 at PXMart", "Light, gentle beef broth in a small snack cup", "56 g, 258 kcal, 1,462 mg sodium; release date not confirmed"]),
       reviews=[("清燉", 4, 2, "あっさりした牛肉スープで飲みやすいです。", "A light beef broth that goes down easy."),
                ("小腹", 4, 2, "56gだから小腹が空いた時にちょうどいい。", "56 g is just right for a small craving."),
                ("コスパ", 4, 2, "20元でこの味ならお得です。", "Tasty for NT$20.")]),

  dict(id="vedan-suiyuan-mala-milk-hotpot-noodle-tw", ko="味丹 隨緣 碗麵 麻奶鍋湯麵 (대만)",
       en="Vedan Sui Yuan Mala Milk Hot Pot Noodles (Taiwan)",
       brand_ko="웨이단", brand_en="Vedan", country="TW", cat="soup", formats=["cup"],
       poster="images/vedan-suiyuan-mala-milk-hotpot-noodle-tw.jpg", posterFrom="全聯 제품컷", tone="#E0662A",
       taste=dict(heat=3, salt=5, savor=4, nutty=3, sweet=2, body=5, noodle=4, arom=4),
       price=dict(bag=None, cup=39), released="",
       desc=dict(
         ko="대만 웨이단(味丹)의 채식 라면 브랜드 '隨緣' 마라 밀크(麻奶) 전골맛 큰碗. 귀리 분말과 두유 분말을 넣어 마라의 얼얼함과 고소한 크림 같은 국물을 냈다. 전제품(全素)이며 3분. 108g 517kcal·나트륨 2,205mg(100g당 479kcal·2,042mg). 단품 39타이위안(全聯 29~31타이위안). 출시일은 확인되지 않아 미확인(2026년 상반기 출시).",
         en="The mala milk hot-pot flavour from Vedan's vegetarian Sui Yuan line, a large bowl. Oat powder and soy milk powder give the numbing mala heat a creamy, nutty body. Vegan, 3 minutes. 108 g, 517 kcal, 2,205 mg sodium (479 kcal, 2,042 mg per 100 g). NT$39 single (NT$29–31 at PXMart). Release date not confirmed; launched in the first half of 2026.",
         zh="味丹素食泡面品牌“随缘”的麻辣奶香（麻奶）锅汤面大碗。加入燕麦粉与豆浆粉，让花椒麻辣多了浓郁奶香。全素，3分钟。108克、517千卡、钠2,205毫克（每100克479千卡、2,042毫克）。单碗39元新台币（全联29~31元）。上市日期未确认（2026年上半年推出）。",
         ja="台湾・味丹（ウェイダン）のベジタリアン麺ブランド「隨緣」の麻奶（マラ milk）鍋湯麺・大碗。オーツ粉と豆乳パウダーで、花椒のしびれにコクのあるクリーミーなスープ。全素、3分。108g・517kcal・ナトリウム2,205mg（100gあたり479kcal・2,042mg）。1碗39台湾ドル（全聯29〜31台湾ドル）。発売日は未確認（2026年上半期発売）。",
         th="บะหมี่ถ้วยใหญ่รสหม่าล่านม (Mala milk) จากแบรนด์มังสวิรัติ Sui Yuan ของเว่ยตัน ไต้หวัน ผงข้าวโอ๊ตและผงนมถั่วเหลืองให้ความมันกลมกล่อมกับความชาหม่าล้า มังสวิรัติล้วน 3 นาที 108 กรัม 517 กิโลแคลอรี โซเดียม 2,205 มก. (ต่อ 100 กรัม 479 กิโลแคลอรี 2,042 มก.) ถ้วยละ 39 ดอลลาร์ไต้หวัน (PXMart 29–31) ไม่ยืนยันวันวางขาย (เปิดตัวครึ่งปีแรก 2026)",
         vi="Vị lẩu mala sữa (麻奶) của dòng mì chay Sui Yuan thuộc Vedan (Đài Loan), cốc lớn. Bột yến mạch và bột sữa đậu nành tạo nước dùng cay tê mala nhưng béo ngậy. Thuần chay, 3 phút. 108 g, 517 kcal, natri 2.205 mg (100 g: 479 kcal, 2.042 mg). 39 Đài tệ một cốc (PXMart 29–31). Ngày ra mắt chưa xác nhận (ra mắt nửa đầu 2026).",
         es="Sabor de olla mala con leche (麻奶) de la línea vegetariana Sui Yuan de Vedan (Taiwán), vaso grande. Polvo de avena y de leche de soja añaden cremosidad al picante de la pimienta de Sichuan. Vegano, 3 minutos. 108 g, 517 kcal, 2.205 mg de sodio (479 kcal, 2.042 mg por 100 g). 39 dólares taiwaneses por vaso (29–31 en PXMart). Fecha de lanzamiento sin confirmar; salió en el primer semestre de 2026."),
       points=dict(ko=["味丹 隨緣 碗麵 麻奶鍋湯麵, 108g·NT$39", "귀리·두유 분말로 마라의 얼얼함+크리미한 국물·全素", "108g 517kcal·나트륨 2,205mg · 출시일 미확인"],
                   en=["Vedan Sui Yuan Mala Milk Hot Pot Noodles, 108 g, NT$39", "Oat and soy milk powders: mala heat with a creamy finish; vegan", "108 g, 517 kcal, 2,205 mg sodium; release date not confirmed"]),
       reviews=[("麻奶", 4, 4, "花椒のしびれと豆乳のコクが癖になります。", "Sichuan pepper tingle with soy milk richness is addictive."),
                ("素食", 4, 4, "全素なのにコクがあって満足感があります。", "Surprisingly rich for a vegan bowl."),
                ("スープ", 4, 4, "3分で濃厚なスープが楽しめます。", "A thick, flavourful broth in just 3 minutes.")]),
]

# 신규 제조사 없음(모두 기존 제조사: CU·세븐일레븐·GS25·야마다이·마루짱·명성·농심·웨이리·웨이단)
BRANDS = {}

NAMES = {
  "cu-cheatkey-myeolchi-kalguksu": dict(zh="CU Cheat Key 浓醇鳀鱼刀削面", ja="CU チートキー 濃厚いりこカルグクス", th="CU Cheat Key คัลกุกซูปลาไส้ตันเข้มข้น", vi="CU Cheat Key Kalguksu cá cơm đậm", es="CU Cheat Key Kalguksu de anchoa intenso"),
  "seven-select-squid-alive-bokkeum-myeon": dict(zh="7-Select 鱿鱼Alive 辣味拌面", ja="セブンセレクト イカアライブ辛口拌麺", th="7-Select บะหมี่ผัดเผ็ด Squid Alive", vi="7-Select Mì trộn cay Squid Alive", es="7-Select Fideos fritos picantes Squid Alive"),
  "gs25-teumsae-bigim-myeon": dict(zh="GS25 Teumsae 拌海苔面（巨无霸）", ja="GS25 トゥムセビギム麺（ジャンボ）", th="GS25 ทึมแซบีกیمมยอน (จัมโบ้)", vi="GS25 Mì trộn Teumsae Bigim (cỡ lớn)", es="GS25 Fideos bibim Teumsae Bigim (gigante)"),
  "seven-premium-tomita-buta-mazesoba": dict(zh="7-Premium 中华荞麦 富田监修 猪肉拌面", ja="7プレミアム 中華蕎麦とみ田監修 豚まぜそば", th="7-Premium บะหมี่แห้งคลุกเนื้อหมู รับรองโดย Tomita", vi="7-Premium Mì trộn khô thịt heo Tomita giám sát", es="7-Premium Maze-soba de cerdo supervisado por Tomita"),
  "seven-premium-sumire-allstars-miso": dict(zh="7-Premium すみれAll Stars 村中一杯 味噌拉面", ja="7プレミアム すみれオールスターズ ムラナカの一杯 味噌ラーメン", th="7-Premium ซูมิเรออลสตาร์ บะหมี่น้ำมิโซะ", vi="7-Premium Sumire All Stars Mì miso Muranaka", es="7-Premium Sumire All Stars Ramen de miso Muranaka"),
  "seven-premium-ninniku-shoyu-mazesoba": dict(zh="7-Premium 大蒜酱油拌面", ja="7プレミアム にんにく醤油まぜそば", th="7-Premium บะหมี่แห้งคลุกโชยูกระเทียม", vi="7-Premium Mì trộn khô tỏi shoyu", es="7-Premium Maze-soba de ajo y shoyu"),
  "maruchan-tanakashoten-karaoni-tonkotsu": dict(zh="Maruchan 田中商店 辛鬼 浓厚豚骨", ja="マルちゃん 田中商店 辛オニ濃厚豚骨", th="Maruchan ทานากะโชเท็น คาราโอนิ โทนโกสึเข้มข้น", vi="Maruchan Tanakashoten Kara-oni Tonkotsu đậm", es="Maruchan Tanakashoten Kara-oni Tonkotsu intenso"),
  "weilih-cup-noodle-hot-sour-shrimp-tw": dict(zh="维力 杯面 酸辣虾风味（台湾）", ja="維力 杯麺 酸辣蝦風味（台湾）", th="Wei Lih บะหมี่ถ้วย รสกุ้งเปรี้ยวเผ็ด (ไต้หวัน)", vi="Wei Lih Mì cốc vị tôm chua cay (Đài Loan)", es="Wei Lih Cup Noodle sabor camarón agridulce y picante (Taiwán)"),
  "nongshim-bowl-noodle-chipotle-shrimp-us": dict(zh="农心 Bowl Noodle 香辣烟熏辣椒虾味（美国）", ja="農心 ボウルヌードル スパイシーチポトレシュリンプ（米国）", th="Nongshim Bowl Noodle รสชิโปเตลกุ้งเผ็ด (สหรัฐฯ)", vi="Nongshim Bowl Noodle Tôm chipotle cay (Mỹ)", es="Nongshim Bowl Noodle Camarón chipotle picante (EE. UU.)"),
  "nongshim-bowl-noodle-spicy-cheese-us": dict(zh="农心 Bowl Noodle 香辣芝士（美国）", ja="農心 ボウルヌードル スパイシーチーズ（米国）", th="Nongshim Bowl Noodle รสชีสเผ็ด (สหรัฐฯ)", vi="Nongshim Bowl Noodle Phô mai cay (Mỹ)", es="Nongshim Bowl Noodle Queso picante (EE. UU.)"),
  "weilih-cup-noodle-stewed-beef-tw": dict(zh="维力 杯面 清炖牛肉风味（台湾）", ja="維力 杯麺 清燉牛肉風味（台湾）", th="Wei Lih บะหมี่ถ้วย รสเนื้อตุ๋นน้ำใส (ไต้หวัน)", vi="Wei Lih Mì cốc vị bò hầm thanh đạm (Đài Loan)", es="Wei Lih Cup Noodle sabor ternera estofada (Taiwán)"),
  "vedan-suiyuan-mala-milk-hotpot-noodle-tw": dict(zh="味丹 随缘 碗面 麻奶锅汤面（台湾）", ja="味丹 隨緣 碗麺 麻奶鍋湯麺（台湾）", th="Vedan Sui Yuan บะหมี่ถ้วย รสหม่าล่านมหม้อไฟ (ไต้หวัน)", vi="Vedan Sui Yuan Mì cốc vị lẩu mala sữa (Đài Loan)", es="Vedan Sui Yuan Vaso de fideos sabor olla mala con leche (Taiwán)"),
}

# v56 UI 키 2개(7개국어: ko·en은 app.js, zh·ja·th·vi·es는 여기)
UI = {
  "t5P100Avg": dict(zh="TOP 5 每100克平均", ja="TOP 5 100gあたり平均", th="เฉลี่ยต่อ 100 กรัมของ TOP 5", vi="Trung bình trên 100 g của TOP 5", es="Promedio por 100 g de tu TOP 5"),
  "t5P100Base": dict(zh="按 TOP 5 中有每100克数据的 {n} 款计", ja="TOP 5のうち100gデータのある{n}品で算出", th="คิดจาก {n} รายการใน TOP 5 ที่มีข้อมูลต่อ 100 กรัม", vi="tính trên {n} món trong TOP 5 có dữ liệu mỗi 100 g", es="sobre {n} de tu TOP 5 con datos por 100 g"),
}
