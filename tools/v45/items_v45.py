# -*- coding: utf-8 -*-
"""v45 신규 12종 데이터 (2026-12-24 확인분).

국내 2종(CU 치트키 튀김폭탄 튀김우동 · 한일 진한 고기짬뽕)
+ 일본 6종(산요식품 · 명성 2 · 에이스콕 · 마루짱 · 야마다이)
+ 해외 4종(인도네시아 인도미 · 싱가포르 프리마테이스트 · 홍콩 닛신 · 미국 마루짱).

중량·열량·나트륨·가격·출시일은 제조사·판매처 공식 페이지와 보도로 확인된 값만 넣는다.
일본 제품 나트륨은 日 영양표시 食塩相当量(g)×393 환산(기존 버전과 같은 방식).
해외(일본 외) 제품은 현지 영양표의 나트륨(mg)을 그대로 쓴다.
확인되지 않은 값은 비운다. 국내 신상 2종은 중량·열량·나트륨이 아직 공개되지 않았다.
"""

ITEMS = [
  # ---------------------------------------------------------------
  # 국내 2종 — CU 2026-12-21 신상
  # ---------------------------------------------------------------
  dict(id="cu-cheatkey-fried-udon", ko="CU 치트키 튀김폭탄 튀김우동", en="CU Cheat Key Tempura Bomb Udon",
       brand_ko="CU", brand_en="CU", country="KR", cat="soup", formats=["cup"],
       poster="images/cu-cheatkey-fried-udon.jpg", posterFrom="CU 제품컷(신메뉴)", tone="#E85D04",
       taste=dict(heat=2, salt=4, savor=4, nutty=3, sweet=2, body=4, noodle=3, arom=3),
       price=dict(bag=None, cup=2200), released="2026-12-21",
       desc=dict(
         ko="CU가 선보인 '치트키' 시리즈의 튀김우동. 튀김의 고소한 풍미가 국물에 스며든 묵직한 국물 카레우동으로, 씹는 맛이 있는 튀김과 진한 카레 국물이 특징이다. 2026년 12월 21일 CU 신상품, 2,200원. 중량·열량·나트륨은 아직 공개되지 않았다.",
         en="Tempura udon from CU's Cheat Key line: a hearty curry udon whose savoury fried topping soaks into the broth. A CU new arrival on December 21, 2026 at ₩2,200. Weight, calories and sodium have not been published yet.",
         zh="CU“Cheat Key”系列的炸物乌冬面。炸物的香浓风味渗入汤中，是浓郁的咖喱乌冬，配有有嚼劲的炸物和浓厚咖喱汤。2026年12月21日CU新上架，2,200韩元。重量、热量和钠尚未公开。",
         ja="CUの「チートキー」シリーズの天ぷらうどん。揚げ物の香ばしさがスープにしみた濃厚なカレーうどん。2026年12月21日CU新発売、2,200ウォン。内容量・カロリー・ナトリウムは未公開。",
         th="อุด้งเทมปุระจากซีรีส์ Cheat Key ของ CU อุด้งน้ำซุปแกงกะหรี่เข้มข้นที่ความหอมมันของของทอดซึมลงไปในน้ำซุป ออกวางขายที่ CU 21 ธันวาคม 2026 ราคา 2,200 วอน ยังไม่เปิดเผยน้ำหนัก แคลอรี และโซเดียม",
         vi="Udon tempura thuộc dòng Cheat Key của CU — mì udon cà ri đậm đà với lớp tempura giòn tan thấm vào nước dùng. Lên kệ tại CU ngày 21/12/2026, giá 2.200 won. Trọng lượng, calo và natri chưa được công bố.",
         es="Udon tempura de la línea Cheat Key de CU: un udon al curry contundente con el sabor del frito impregnado en el caldo. A la venta en CU desde el 21 de diciembre de 2026 por 2.200 wones. Peso, calorías y sodio aún no publicados."),
       points=dict(ko=["CU 치트키 시리즈 신상, 묵직한 국물 카레우동", "고소한 튀김 풍미가 국물에 스며든 구성", "2026-12-21 출시, CU 2,200원"],
                   en=["New in CU's Cheat Key line — hearty curry udon", "Savoury fried topping melted into the broth", "Released Dec 21, 2026; ₩2,200 at CU"]),
       reviews=[("국물성애자", 5, 4, "튀김 고소함이 카레 국물에 잘 어울려요.", "The fried aroma suits the curry broth."),
                ("라면덕후", 4, 3, "국물 카레우동이라 한 끼가 든든해요.", "Hearty curry udon for a full meal."),
                ("가성비헌터", 4, 4, "2,200원이면 튀김까지 들어가 가성비 좋아요.", "At ₩2,200 with tempura it is good value.")]),

  dict(id="hanil-jinhan-gogi-jjamppong", ko="한일 진한 고기짬뽕", en="Hanil Rich Meat Jjamppong",
       brand_ko="한일식품", brand_en="Hanil Foods", country="KR", cat="soup", formats=["cup"],
       poster="images/hanil-jinhan-gogi-jjamppong.jpg", posterFrom="CU 제품컷(편의점 모아보기)", tone="#9E1B12",
       taste=dict(heat=3, salt=5, savor=5, nutty=2, sweet=1, body=5, noodle=4, arom=4),
       price=dict(bag=None, cup=5900), released="2026-12-21",
       desc=dict(
         ko="한일식품이 CU에 선보인 용기면 '진한 고기짬뽕'. 깊고 진한 고기 육수에 고기와 채소를 넉넉히 담은 짬뽕이다. 2026년 12월 21일 CU 신상품, 5,900원. 중량·열량·나트륨은 아직 공개되지 않았다.",
         en="A noodle bowl from Hanil Foods for CU: a rich meat jjamppong with a deep, hearty meat broth and generous meat and vegetables. A CU new arrival on December 21, 2026 at ₩5,900. Weight, calories and sodium have not been published yet.",
         zh="韩一食品为CU推出的碗装面“浓郁肉片海鲜汤面（炒码面）”。浓郁肉汤里加入足量的肉和蔬菜。2026年12月21日CU新上架，5,900韩元。重量、热量和钠尚未公开。",
         ja="ハニル食品がCUに届けた容器麺「濃厚肉チャンポン」。深く濃厚な肉だしに肉と野菜をたっぷり入れたチャンポン。2026年12月21日CU新発売、5,900ウォン。内容量・カロリー・ナトリウムは未公開。",
         th="บะหมี่ถ้วยจากฮานิลสำหรับ CU จัมปงเนื้อเข้มข้นในน้ำซุปเนื้อเข้มข้นพร้อมเนื้อและผักเต็มคำ ออกที่ CU 21 ธันวาคม 2026 ราคา 5,900 วอน ยังไม่เปิดเผยน้ำหนัก แคลอรี และโซเดียม",
         vi="Mì ăn liền dạng hộp của Hanil Foods dành cho CU: jjamppong thịt đậm đà với nước dùng thịt sâu vị cùng nhiều thịt và rau. Ra mắt tại CU ngày 21/12/2026, giá 5,900 won. Trọng lượng, calo và natri chưa được công bố.",
         es="Plato de fideos de Hanil Foods para CU: un jjamppong de carne con caldo profundo y abundante carne y verduras. Llegó a CU el 21 de diciembre de 2026 por 5.900 wones. Peso, calorías y sodio aún no publicados."),
       points=dict(ko=["한일식품×CU 용기면 신상", "진하고 깊은 고기 육수 짬뽕", "2026-12-21 출시, CU 5,900원"],
                   en=["New Hanil Foods noodle bowl at CU", "Deep, rich meat-broth jjamppong", "Released Dec 21, 2026; ₩5,900 at CU"]),
       reviews=[("국물성애자", 5, 4, "고기 육수가 진해서 국물이 든든해요.", "A deep meat broth that fills you up."),
                ("라면덕후", 4, 4, "고기와 채소가 넉넉해서 한 끼로 좋아요.", "Plenty of meat and vegetables for a meal."),
                ("매운맛헌터", 4, 3, "짬뽕 특유의 칼칼함이 살아 있어요.", "The familiar bold jjamppong kick is there.")]),

  # ---------------------------------------------------------------
  # 일본 6종 (2026-11~12 발매, 나트륨은 日 食塩相当量(g)×393 환산)
  # ---------------------------------------------------------------
  dict(id="sapporo-misogin-miso-butter-corn", ko="사포로이치방 삿포로라멘 미소긴 감수 미소버터풍 콘 라멘", en="Sapporo Ichiban Sapporo Ramen Misogin Miso Butter Style Corn Ramen",
       brand_ko="산요식품", brand_en="Sanyo Foods", country="JP", cat="soup", formats=["cup"],
       poster="images/sapporo-misogin-miso-butter-corn.jpg", posterFrom="판매처 제품컷(사포로이치방·로손)", tone="#F2B300",
       taste=dict(heat=2, salt=5, savor=4, nutty=3, sweet=3, body=4, noodle=4, arom=4),
       price=dict(bag=None, cup=288), released="2026-12-01",
       desc=dict(
         ko="산요식품이 삿포로 인기 라멘점 '삿포로라멘 미소긴'의 감수를 받아 만든 로손 한정 미소버터풍 콘 라멘. 올해는 콘 양을 산요식품 사상 최대로 늘리고 수프의 버터 풍미를 다듬었다. 101g(면 70g) 445kcal·나트륨 2,201mg(식염상당량 5.6g×393 환산). 288엔(세후·세전 267엔), 끓는 물 410ml·5분.",
         en="Lawson-only miso butter-style corn ramen made by Sanyo Foods under the supervision of Sapporo's popular ramen shop Sapporo Ramen Misogin. This year's edition boosts the corn to the largest amount in Sanyo's history and refines the butter aroma of the soup. 101 g (70 g noodles), 445 kcal, 2,201 mg sodium (5.6 g salt equivalent × 393). ¥288 including tax (¥267 before tax), 410 ml boiling water, 5 minutes.",
         zh="三养食品在札幌人气拉面店“札幌拉面 味噌吟”监修下推出的罗森限定味噌黄油风味玉米拉面。今年把玉米量增至三养史上最多，并调整了汤的黄油香气。101g（面70g）、445kcal、钠2,201mg（食盐相当量5.6g×393换算）。288日元（含税，税前267日元），沸水410ml、5分钟。",
         ja="サンヨー食品が札幌の人気ラーメン店「札幌ラーメン みそ吟」監修で作ったローソン限定の味噌バター風コーンラーメン。今年はコーンをサンヨー食品史上最大量に増やし、スープのバター風味を改良した。101g（めん70g）・445kcal・ナトリウム2,201mg（食塩相当量5.6g×393換算）。288円（税込・税別267円）、熱湯410ml・5分。",
         th="ราเมงรสซุปมิโซะกลิ่นเนยข้าวโพดที่ซันโยฟู้ดส์ทำร่วมกับร้านราเมงชื่อดังในซัปโปโร 'มิโซะงิน' ขายเฉพาะรอว์สัน ปีนี้เพิ่มปริมาณข้าวโพดมากที่สุดในประวัติศาสตร์ซันโยและปรับกลิ่นเนยของน้ำซุป 101 กรัม (เส้น 70 กรัม) 445 กิโลแคลอรี โซเดียม 2,201 มก. (เกลือ 5.6 กรัม × 393) 288 เยน (รวมภาษี ก่อนภาษี 267 เยน) น้ำร้อน 410 มล. 5 นาที",
         vi="Mì hương bơ miso ngô do Sanyo Foods làm dưới sự giám sát của quán ramen nổi tiếng Sapporo Ramen Misogin, bán độc quyền tại Lawson. Năm nay lượng ngô được tăng đến mức cao nhất trong lịch sử Sanyo và hương bơ của nước dùng được tinh chỉnh. 101 g (mì 70 g), 445 kcal, natri 2.201 mg (muối 5,6 g × 393). 288 yên (đã gồm thuế, chưa thuế 267 yên), 410 ml nước sôi, 5 phút.",
         es="Ramen de miso con aroma a mantequilla y maíz, hecho por Sanyo Foods bajo la supervisión del popular local de Sapporo 'Sapporo Ramen Misogin', solo en Lawson. Este año lleva la mayor cantidad de maíz de la historia de Sanyo y una aroma de mantequilla más fina en el caldo. 101 g (70 g de fideos), 445 kcal, 2.201 mg de sodio (5,6 g de sal × 393). 288 yenes con impuestos (267 sin impuestos), 410 ml de agua hirviendo, 5 minutos."),
       points=dict(ko=["로손 한정, 삿포로 '미소긴' 감수", "산요식품 사상 최대량 콘, 다듬어진 버터 풍미", "101g 445kcal·나트륨 2,201mg, 288엔"],
                   en=["Lawson-only, supervised by Misogin in Sapporo", "Sanyo's largest-ever corn topping, refined butter aroma", "101 g, 445 kcal, 2,201 mg sodium; ¥288"]),
       reviews=[("국물성애자", 4, 4, "고소한 미소에 버터 향이 은은하게 돌아요.", "Savory miso with a gentle butter aroma."),
                ("라면덕후", 4, 4, "콘이 정말 많이 들어 있어요.", "Seriously generous with the corn."),
                ("가성비헌터", 4, 4, "288엔에 이 정도면 만족해요.", "At ¥288 it delivers.")]),

  dict(id="myojo-charumera-fugu-shio", ko="명성 차루메라컵 쇼텐 복어다시 소금 라멘", en="Myojo Charumera Cup Shoten Fugu Dashi Shio Ramen",
       brand_ko="명성", brand_en="Myojo", country="JP", cat="soup", formats=["cup"],
       poster="images/myojo-charumera-fugu-shio.jpg", posterFrom="명성식품 공식 제품컷", tone="#1F6FB2",
       taste=dict(heat=1, salt=4, savor=4, nutty=1, sweet=1, body=3, noodle=3, arom=4),
       price=dict(bag=None, cup=252), released="2026-11-30",
       desc=dict(
         ko="명성 차루메라와 TV 프로그램 '쇼텐'의 60주년 기념 콜라보 컵라면. 복어다시의 향과 감칠맛을 살린 '복(福)이 온다' 염원의 소금 라멘이다. 68g(면 55g) 300kcal·나트륨 1,690mg(식염상당량 4.3g×393 환산). 252엔(세전), 끓는 물 270ml.",
         en="A 60th-anniversary collaboration cup between Myojo Charumera and the TV show Shoten. A lucky 'fugu brings fortune' salt ramen built on the aroma and umami of fugu dashi. 68 g (55 g noodles), 300 kcal, 1,690 mg sodium (4.3 g salt equivalent × 393). ¥252 before tax, 270 ml boiling water.",
         zh="明星呼噜面与电视节目《笑点》的60周年纪念合作杯面。以河豚高汤的香气和鲜味打造的“福来”盐味拉面。68g（面55g）、300kcal、钠1,690mg（食盐相当量4.3g×393换算）。252日元（税前），沸水270ml。",
         ja="明星チャルメラとテレビ番組「笑点」の60周年記念コラボカップ麺。ふぐだしの香りと旨みをきかせた「福来たる」縁起の塩ラーメン。68g（めん55g）・300kcal・ナトリウム1,690mg（食塩相当量4.3g×393換算）。252円（税別）、熱湯270ml。",
         th="บะหมี่ถ้วยคอลแลปครบรอบ 60 ปีระหว่างเมียวโจ จารุเมระ กับรายการโชเท็น ราเมงเกลือที่เน้นกลิ่นและอูมามิของน้ำซุปปลาปักเป้า 68 กรัม (เส้น 55 กรัม) 300 กิโลแคลอรี โซเดียม 1,690 มก. (เกลือ 4.3 กรัม × 393) 252 เยน (ก่อนภาษี) น้ำร้อน 270 มล.",
         vi="Mì cốc hợp tác kỷ niệm 60 năm giữa Myojo Charumera và chương trình Shoten. Ramen vị muối với hương thơm và vị umami của nước dùng cá nóc — món 'cá nóc mang may mắn'. 68 g (mì 55 g), 300 kcal, natri 1.690 mg (muối 4,3 g × 393). 252 yên (chưa thuế), 270 ml nước sôi.",
         es="Taza colaborativa del 60.º aniversario entre Myojo Charumera y el programa Shoten. Ramen de sal con el aroma y umami del caldo de pez globo, visto como amuleto de buena suerte. 68 g (55 g de fideos), 300 kcal, 1.690 mg de sodio (4,3 g de sal × 393). 252 yenes sin impuestos, 270 ml de agua hirviendo."),
       points=dict(ko=["차루메라×쇼텐 60주년 콜라보", "복어다시 향·감칠맛의 소금 라멘", "68g 300kcal·나트륨 1,690mg, 252엔"],
                   en=["Charumera × Shoten 60th anniversary", "Salt ramen with fugu dashi aroma and umami", "68 g, 300 kcal, 1,690 mg sodium; ¥252"]),
       reviews=[("국물성애자", 4, 4, "복어 육수 향이 깔끔하게 퍼져요.", "A clean fugu-dashi aroma."),
                ("라면덕후", 4, 3, "담백한 소금맛이라 부담이 없어요.", "Light salt broth, easy to finish."),
                ("가성비헌터", 4, 4, "기념 컵라면치고 252엔이 착해요.", "A fair ¥252 for a commemorative cup.")]),

  dict(id="acecook-sakebishio-miso", ko="에이스콕 마루고토 사케노 우마미 사케비시오 미소라멘", en="Acecook Marugoto Sake no Umami Sakebishio Miso Ramen",
       brand_ko="에이스콕", brand_en="Acecook", country="JP", cat="soup", formats=["cup"],
       poster="images/acecook-sakebishio-miso.jpg", posterFrom="에이스콕 공식 제품컷", tone="#E4572E",
       taste=dict(heat=1, salt=4, savor=5, nutty=2, sweet=2, body=4, noodle=4, arom=4),
       price=dict(bag=None, cup=298), released="2026-11-30",
       desc=dict(
         ko="연어를 통째로 발효·숙성한 어장 '사케비시오(鮭醤)'를 더한 에이스콕의 미소라멘. 포크 베이스에 여러 종류의 미소를 배합하고 별첨 액상스프로 연어의 감칠맛을 살렸다. 양배추·당근·콘·파 토핑, 굵은 면은 5분 삶아 먹는다. 92g(면 70g) 386kcal·나트륨 1,808mg(식염상당량 4.6g×393 환산). 298엔(세전), 끓는 물 440ml.",
         en="Acecook's miso ramen with sakebishio, a fish sauce made by fermenting and ageing whole salmon. Pork-based miso soup blended with several miso types, finished with a separate liquid sachet that spreads salmon umami. Cabbage, carrot, corn and scallion toppings; thick noodles, 5 minutes. 92 g (70 g noodles), 386 kcal, 1,808 mg sodium (4.6 g salt equivalent × 393). ¥298 before tax, 440 ml boiling water.",
         zh="Acecook把整条鲑鱼发酵熟成的鱼酱“鲑鱼酱”加入味噌拉面。猪骨基底配多种味噌，另附液体汤包带出鲑鱼的鲜味。配卷心菜、胡萝卜、玉米和葱，粗面5分钟。92g（面70g）、386kcal、钠1,808mg（食盐相当量4.6g×393换算）。298日元（税前），沸水440ml。",
         ja="鮭をまるごと発酵・熟成させた魚醤「鮭醤」を加えたエースコックの味噌ラーメン。ポークベースに複数の味噌を配合し、別添の液体スープで鮭の旨みを広げた。キャベツ・人参・コーン・ねぎ入り、太めん5分。92g（めん70g）・386kcal・ナトリウム1,808mg（食塩相当量4.6g×393換算）。298円（税別）、熱湯440ml。",
         th="ราเมงมิโซะของเอสคุกที่ใส่ 'สาเกบิชิโอะ' น้ำปลาที่หมักและบ่มจากปลาแซลมอนทั้งตัว น้ำซุปมิโซะฐานหมูผสมมิโซะหลายชนิด เติมซองน้ำซุปเหลวแยกเพื่อเพิ่มอูมามิปลาแซลมอน ใส่กะหล่ำปลี แคร์รอต ข้าวโพด ต้นหอม เส้นหนา 5 นาที 92 กรัม (เส้น 70 กรัม) 386 กิโลแคลอรี โซเดียม 1,808 มก. (เกลือ 4.6 กรัม × 393) 298 เยน (ก่อนภาษี) น้ำร้อน 440 มล.",
         vi="Ramen miso của Acecook với sakebishio — nước mắm làm từ cá hồi nguyên con lên men và ủ chín. Nước dùng miso nền thịt heo pha nhiều loại miso, thêm gói nước dùng lỏng riêng để lan tỏa vị umami cá hồi. Topping bắp cải, cà rốt, ngô, hành lá; mì sợi dày, 5 phút. 92 g (mì 70 g), 386 kcal, natri 1.808 mg (muối 4,6 g × 393). 298 yên (chưa thuế), 440 ml nước sôi.",
         es="Ramen de miso de Acecook con sakebishio, una salsa de pescado hecha fermentando y madurando salmón entero. Caldo de miso base de cerdo con varias clases de miso, terminado con un sobre líquido aparte que expande el umami del salmón. Col, zanahoria, maíz y cebolleta; fideos gruesos, 5 minutos. 92 g (70 g de fideos), 386 kcal, 1.808 mg de sodio (4,6 g de sal × 393). 298 yenes sin impuestos, 440 ml de agua hirviendo."),
       points=dict(ko=["통연어 발효 어장 '사케비시오' 사용", "포크 베이스 미소 수프+별첨 액상스프", "92g 386kcal·나트륨 1,808mg, 298엔"],
                   en=["Made with sakebishio, fermented whole-salmon fish sauce", "Pork-based miso soup with a separate liquid sachet", "92 g, 386 kcal, 1,808 mg sodium; ¥298"]),
       reviews=[("국물성애자", 5, 4, "연어 어장의 감칠맛이 미소랑 잘 어울려요.", "Salmon fish sauce gives the miso real depth."),
                ("라면덕후", 4, 4, "액상스프를 넣으면 향이 확 살아나요.", "The liquid sachet wakes the aroma right up."),
                ("매운맛헌터", 3, 2, "안 매운 미소라 매운맛은 없어요.", "A gentle miso with no heat.")]),

  dict(id="maruchan-kogane-tanuki-soba", ko="마루짱 황금빛 다누키소바 데카모리", en="Maruchan Koganeno Tanuki Tsusoba Dekamori",
       brand_ko="마루짱", brand_en="Maruchan", country="JP", cat="soup", formats=["cup"],
       poster="images/maruchan-kogane-tanuki-soba.jpg", posterFrom="도요수산 공식 제품컷", tone="#D4A017",
       taste=dict(heat=1, salt=5, savor=4, nutty=2, sweet=2, body=4, noodle=4, arom=3),
       price=dict(bag=None, cup=298), released="2026-12-07",
       desc=dict(
         ko="가쓰오부시와 다시마 육수가 베이스인 츠유에 큰 새우 튀김(다누키)과 잘게 썬 유부(키츠네)를 함께 넣은 연말연시 대형 컵소바. 메밀가루를 넣은 굵은 면 100g, 총 148g. 729kcal·나트륨 2,908mg(식염상당량 7.4g×393 환산). 298엔(세전).",
         en="A big year-end cup soba with both a large shrimp tempura (tanuki) and seasoned fried tofu (kitsune) in a bonito-and-kelp broth. Thick soba noodles with buckwheat flour, 100 g noodles, 148 g total. 729 kcal, 2,908 mg sodium (7.4 g salt equivalent × 393). ¥298 before tax.",
         zh="以柴鱼和昆布高汤为底，同时放入大块炸虾天妇罗（狸）和切碎油豆腐（狐）的年末年始大份杯荞麦面。加入荞麦粉的粗面100g，共148g。729kcal、钠2,908mg（食盐相当量7.4g×393换算）。298日元（税前）。",
         ja="かつお節と昆布だしのつゆに、大判の小えび天ぷら（たぬき）ときざみ油揚げ（きつね）を合わせた年末年始向けの大盛カップそば。そば粉入りの太いそば100g、合計148g。729kcal・ナトリウム2,908mg（食塩相当量7.4g×393換算）。298円（税別）。",
         th="โซบะถ้วยใหญ่สำหรับช่วงสิ้นปีที่มีทั้งเทมปุระกุ้งชิ้นใหญ่ (ทานุกิ) และเต้าหู้ทอดหั่น (คิตสึเนะ) ในน้ำซุปสาหร่ายและปลาโอแห้ง เส้นโซบะหนาผสมแป้งบักวีต 100 กรัม น้ำหนักรวม 148 กรัม 729 กิโลแคลอรี โซเดียม 2,908 มก. (เกลือ 7.4 กรัม × 393) 298 เยน (ก่อนภาษี)",
         vi="Soba cốc cỡ lớn cho dịp cuối năm với cả tempura tôm lớn (tanuki) và đậu phụ chiên thái nhỏ (kitsune) trong nước dùng cá bào và tảo bẹ. Sợi soba dày có bột kiều mạch 100 g, tổng 148 g. 729 kcal, natri 2.908 mg (muối 7,4 g × 393). 298 yên (chưa thuế).",
         es="Soba en taza tamaño grande de fin de año con un gran tempura de gambas (tanuki) y tofu frito sazonado (kitsune) en caldo de bonito y alga kombu. Fideos soba gruesos con harina de trigo sarraceno, 100 g de fideos, 148 g en total. 729 kcal, 2.908 mg de sodio (7,4 g de sal × 393). 298 yenes sin impuestos."),
       points=dict(ko=["연말연시 대형 컵소바, 다누키+키츠네", "메밀가루 넣은 굵은 면 100g", "148g 729kcal·나트륨 2,908mg, 298엔"],
                   en=["Big year-end cup soba with tanuki and kitsune", "Thick buckwheat-blend noodles, 100 g", "148 g, 729 kcal, 2,908 mg sodium; ¥298"]),
       reviews=[("국물성애자", 5, 4, "새우 튀김과 유부를 한 번에 즐겨요.", "Shrimp tempura and fried tofu in one bowl."),
                ("라면덕후", 4, 4, "양이 정말 많아서 한 그릇으로 배 불러요.", "Huge portion — one cup fills you up."),
                ("가성비헌터", 4, 4, "298엔에 148g이면 가성비 최고예요.", "148 g for ¥298 is great value.")]),

  dict(id="myojo-bakuabura-haitoku-aburasoba", ko="명성 바쿠아부라 하이토쿠 아부라소바", en="Myojo Bakuabura Haitoku Aburasoba",
       brand_ko="명성", brand_en="Myojo", country="JP", cat="stir", formats=["cup"],
       poster="images/myojo-bakuabura-haitoku-aburasoba.jpg", posterFrom="판매처 제품컷(오리콘)", tone="#1B1B1F",
       taste=dict(heat=2, salt=4, savor=5, nutty=3, sweet=2, body=5, noodle=5, arom=5),
       price=dict(bag=None, cup=324), released="2026-12-08",
       desc=dict(
         ko="명성식품이 로손 '금단의 배덕 페어'를 위해 만든 대형 컵 아부라소바. 히트작 '붓부카'보다 오일 양을 늘렸다는 등심(背脂) 기름의 감칠맛과 강한 마늘·생강 향이 특징이다. 양배추와 간 돼지고기, 로스트 마늘 후리카케를 넣었다. 169g(면 130g) 790kcal·나트륨 2,397mg(식염상당량 6.1g×393 환산). 324엔(세후·세전 300엔), 로손 한정(나추럴로손 제외).",
         en="A big cup aburasoba Myojo made for Lawson's 'Forbidden Indulgence Fair'. Pork back-fat oil, claimed to exceed the hit 'Bubuka', with strong garlic and ginger aroma, cabbage, minced pork and roasted garlic furikake. 169 g (130 g noodles), 790 kcal, 2,397 mg sodium (6.1 g salt equivalent × 393). ¥324 including tax (¥300 before tax), Lawson only (excluding Natural Lawson).",
         zh="明星食品为罗森“禁断背德节”打造的大份杯装油拌面。背脂油量号称超过热门“ぶぶか”，带强烈蒜香和姜香，配卷心菜、碎猪肉和烤蒜撒料。169g（面130g）、790kcal、钠2,397mg（食盐相当量6.1g×393换算）。324日元（含税，税前300日元），罗森限定（不含Natural Lawson）。",
         ja="明星食品がローソン「禁断の背徳フェア」のために作った大盛カップ油そば。ヒット作「ぶぶか」を上回るオイル量をうたう背脂のコクと、ガーリック・ジンジャーの香りが特徴。キャベツ・味付豚肉・ローストガーリックのふりかけ入り。169g（めん130g）・790kcal・ナトリウム2,397mg（食塩相当量6.1g×393換算）。324円（税込・税別300円）、ローソン限定（ナチュラルローソン除く）。",
         th="อับราโซบะถ้วยใหญ่ที่เมียวโจทำเพื่องาน 'งานปาร์ตี้ความฟุ่มเฟือยต้องห้าม' ของรอว์สัน ใช้น้ำมันมันหมูหลัง (เซโอะโบะ) ที่อ้างว่ามากกว่าซีรีส์ดัง 'บุบุกะ' หอมกระเทียมและขิงชัด ใส่กะหล่ำปลี หมูสับ และผงกระเทียมคั่ว 169 กรัม (เส้น 130 กรัม) 790 กิโลแคลอรี โซเดียม 2,397 มก. (เกลือ 6.1 กรัม × 393) 324 เยน (รวมภาษี ก่อนภาษี 300 เยน) เฉพาะรอว์สัน (ไม่รวม Natural Lawson)",
         vi="Aburasoba cốc lớn Myojo làm cho 'Hội chợ phóng túng cấm kỵ' của Lawson. Dầu mỡ lưng heo, được quảng cáo nhiều hơn món 'Bubuka' nổi tiếng, với hương tỏi và gừng mạnh, bắp cải, thịt heo băm và rắc tỏi nướng. 169 g (mì 130 g), 790 kcal, natri 2.397 mg (muối 6,1 g × 393). 324 yên (đã gồm thuế, chưa thuế 300 yên), chỉ bán tại Lawson (trừ Natural Lawson).",
         es="Aburasoba en taza grande que Myojo creó para la 'Feria de los excesos prohibidos' de Lawson. Aceite de grasa de cerdo, anunciado como superior al exitoso 'Bubuka', con fuerte aroma de ajo y jengibre, col, cerdo picado y furikake de ajo asado. 169 g (130 g de fideos), 790 kcal, 2.397 mg de sodio (6,1 g de sal × 393). 324 yenes con impuestos (300 sin impuestos), exclusivo de Lawson (salvo Natural Lawson)."),
       points=dict(ko=["로손 '금단의 배덕 페어' 한정", "'붓부카'를 넘는 등심 오일+마늘·생강 향", "169g 790kcal·나트륨 2,397mg, 324엔"],
                   en=["Lawson 'Forbidden Indulgence Fair' exclusive", "More back-fat oil than Bubuka, strong garlic and ginger", "169 g, 790 kcal, 2,397 mg sodium; ¥324"]),
       reviews=[("라면덕후", 5, 5, "등심 기름과 마늘이 정말 진해요.", "The back fat and garlic hit hard."),
                ("매운맛헌터", 4, 3, "맵지는 않고 고소한 마늘 향이 강해요.", "Not spicy, just bold roasted garlic."),
                ("가성비헌터", 4, 4, "면 130g 대용량이라 배불러요.", "A 130 g noodle load — very filling.")]),

  dict(id="yamadai-sugomen-sugoi-shoyu", ko="야마다이 뉴터치 스고멘 스고이 라멘 쇼유", en="Yamadai New Touch Sugomen Sugoi Ramen Shoyu",
       brand_ko="야마다이", brand_en="Yamadai", country="JP", cat="soup", formats=["cup"],
       poster="images/yamadai-sugomen-sugoi-shoyu.jpg", posterFrom="야마다이 공식 제품컷", tone="#3B2A1A",
       taste=dict(heat=1, salt=5, savor=5, nutty=2, sweet=2, body=4, noodle=4, arom=4),
       price=dict(bag=None, cup=308), released="2026-12-07",
       desc=dict(
         ko="야마다이 '뉴터치 스고멘' 25주년 기념 한정판. 삿포로 '스미레' 창업자 무라나카씨의 '무라나카라멘연구소'가 감수한 간장라멘으로, 깊은 간장 수프에 중화냄비에 볶은 듯한 향을 입혔다. 비유탕 굵은 면, 차슈·숙주·파·멘마 토핑. 125g(면 65g) 414kcal·나트륨 2,869mg(식염상당량 7.3g×393 환산). 308엔(세전), 끓는 물 430ml·5분.",
         en="A limited 25th-anniversary edition of Yamadai's New Touch Sugomen. A shoyu ramen supervised by Murayama of Sapporo's Sumire founder fame at Murayama Ramen Laboratory, with a deep soy broth carrying a wok-roasted aroma. Non-fried thick noodles with chashu, bean sprouts, scallion and menma. 125 g (65 g noodles), 414 kcal, 2,869 mg sodium (7.3 g salt equivalent × 393). ¥308 before tax, 430 ml boiling water, 5 minutes.",
         zh="Yamadai“New Touch 凄面”25周年限定版。由札幌“すみれ”创始人村中氏创办的“村中拉面研究所”监修的酱油拉面，浓郁酱油汤带锅炒香气。非油炸粗面，配叉烧、豆芽、葱和笋干。125g（面65g）、414kcal、钠2,869mg（食盐相当量7.3g×393换算）。308日元（税前），沸水430ml、5分钟。",
         ja="ヤマダイ「ニュータッチ 凄麺」25周年記念限定品。札幌「すみれ」創業者の村中氏が店で鍋を振る「ムラナカラーメン研究所」監修の醤油ラーメンで、深い醤油スープに中華鍋で炒めたような香ばしい香りを付けた。ノンフライ太麺、チャーシュー・もやし・ねぎ・メンマ入り。125g（めん65g）・414kcal・ナトリウム2,869mg（食塩相当量7.3g×393換算）。308円（税別）、熱湯430ml・5分。",
         th="รุ่นลิมิเต็ดครบรอบ 25 ปีของนิวทัช สึโกเม็นจากยามาได ราเมงโชยุที่กำกับโดยมูรานากะแห่งห้องทดลองราเมงムラナカะ (ผู้ก่อตั้งซูมิเระ ซัปโปโปโร) น้ำซุปโชยุเข้มข้นหอมเหมือนผัดในกระทะ เส้นหนาไม่ทอด ใส่ชาชู ถั่วงอก ต้นหอม และเม็นมะ 125 กรัม (เส้น 65 กรัม) 414 กิโลแคลอรี โซเดียม 2,869 มก. (เกลือ 7.3 กรัม × 393) 308 เยน (ก่อนภาษี) น้ำร้อน 430 มล. 5 นาที",
         vi="Phiên bản giới hạn kỷ niệm 25 năm dòng New Touch Sugomen của Yamadai. Ramen xì dầu do Murayama — người sáng lập Sumire ở Sapporo — giám sát qua Murayama Ramen Laboratory, nước dùng xì dầu đậm với hương thơm như rang chảo. Mì dày không chiên với chashu, giá đỗ, hành lá và menma. 125 g (mì 65 g), 414 kcal, natri 2.869 mg (muối 7,3 g × 393). 308 yên (chưa thuế), 430 ml nước sôi, 5 phút.",
         es="Edición limitada del 25.º aniversario de New Touch Sugomen de Yamadai. Ramen de soja supervisado por Murayama (fundador de Sumire en Sapporo) en Murayama Ramen Laboratory, con caldo de soja profundo y aroma a wok. Fideos gruesos sin freír con chashu, brotes de soja, cebolleta y menma. 125 g (65 g de fideos), 414 kcal, 2.869 mg de sodio (7,3 g de sal × 393). 308 yenes sin impuestos, 430 ml de agua hirviendo, 5 minutos."),
       points=dict(ko=["스고멘 25주년 기념 한정판", "삿포로 '스미레' 창업자 감수 간장라멘", "125g 414kcal·나트륨 2,869mg, 308엔"],
                   en=["Sugomen 25th anniversary limited edition", "Shoyu ramen supervised by Sumire's founder", "125 g, 414 kcal, 2,869 mg sodium; ¥308"]),
       reviews=[("국물성애자", 5, 4, "볶은 듯한 간장 향이 정말 좋아요.", "That wok-roasted soy aroma is wonderful."),
                ("라면덕후", 4, 4, "비유탕 굵은 면이 쫄깃해요.", "The non-fried thick noodles are chewy."),
                ("가성비헌터", 4, 4, "125g에 이 맛이면 308엔이 아깝지 않아요.", "125 g at ¥308 is money well spent.")]),

  # ---------------------------------------------------------------
  # 해외 4종 — 인도네시아 · 싱가포르 · 홍콩 · 미국
  # ---------------------------------------------------------------
  dict(id="indomie-mi-goreng-satay", ko="인도미 미고랭 사테", en="Indomie Mi Goreng Satay",
       brand_ko="인도미", brand_en="Indomie", country="ID", cat="stir", formats=["bag"],
       poster="images/indomie-mi-goreng-satay.jpg", posterFrom="인도미 공식 제품컷", tone="#E11B22",
       taste=dict(heat=2, salt=3, savor=5, nutty=5, sweet=3, body=4, noodle=4, arom=4),
       price=dict(bag=None, cup=None), released="",
       desc=dict(
         ko="인도네시아 인도미 미고랭 시리즈의 사테(땅콩 소스) 맛. 치킨 사테에서 착안한 고소한 땅콩 소스와 향긋한 향신료를 볶아낸 면에 버무린다. 80g 1봉. 호주 Coles 영양표 기준 1봉 조리 후 170g 374kcal·나트륨 721mg. 영국 아시안 쿡숍 £0.55.",
         en="Satay (peanut sauce) flavour from Indonesia's Indomie Mi Goreng line. Stir-fried noodles tossed in a rich peanut sauce and fragrant spices inspired by chicken satay. 80 g per pack. 374 kcal and 721 mg sodium per prepared serving (170 g) per Coles Australia. £0.55 at the Asian Cookshop in the UK.",
         zh="印度尼西亚营多炒面系列的沙爹（花生酱）口味。受鸡肉沙爹启发，把炒面拌入浓郁花生酱与香料。每包80g。按澳大利亚Coles营养表，1包煮熟后170g含374kcal、钠721mg。英国Asian Cookshop售价£0.55。",
         ja="インドネシアのインドミー ミーゴレンシリーズ、サテ（ピーナッツソース）味。鶏サテに着想を得た濃厚なピーナッツソースと香り高いスパイスを炒め麺に絡める。1袋80g。オーストラリアColesの栄養表で調理後1袋170gあたり374kcal・ナトリウム721mg。英国Asian Cookshopで£0.55。",
         th="รสสะเต๊ะ (ซอสถั่วลิสง) จากซีรีส์อินโดมี มีโกเร็งของอินโดนีเซีย เส้นผัดคลุกซอสถั่วลิสงเข้มข้นและเครื่องเทศหอม ได้แรงบันดาลใจจากสะเต๊ะไก่ 80 กรัมต่อซอง 374 กิโลแคลอรี โซเดียม 721 มก. ต่อซองที่ปรุงแล้ว 170 กรัม ตามฉลาก Coles ออสเตรเลีย ราคา £0.55 ที่ Asian Cookshop สหราชอาณาจักร",
         vi="Hương satay (sốt đậu phộng) trong dòng Mi Goreng của Indomie Indonesia. Mì xào trộn với sốt đậu phộng đậm đà và gia vị thơm lấy cảm hứng từ satay gà. 80 g mỗi gói. Theo bảng dinh dưỡng Coles Úc, mỗi gói sau khi nấu 170 g có 374 kcal và 721 mg natri. Giá £0,55 tại Asian Cookshop (Anh).",
         es="Sabor satay (salsa de cacahuete) de la línea Mi Goreng de Indomie (Indonesia). Fideos salteados con una salsa de cacahuete y especias aromáticas inspiradas en el satay de pollo. 80 g por paquete. Según la tabla de Coles Australia, 374 kcal y 721 mg de sodio por ración preparada de 170 g. £0,55 en Asian Cookshop (Reino Unido)."),
       points=dict(ko=["인도미 미고랭 사테(땅콩 소스) 맛", "고소한 땅콩 소스+향신료, 끓는 물에 익혀 비빔", "80g·374kcal·나트륨 721mg, £0.55"],
                   en=["Indomie Mi Goreng Satay (peanut sauce)", "Rich peanut sauce and spices, boil then toss", "80 g, 374 kcal, 721 mg sodium; £0.55"]),
       reviews=[("라면덕후", 5, 4, "땅콩 소스 향이 진해서 한 번쯤 찾게 돼요.", "Bold peanut sauce that keeps you coming back."),
                ("매운맛헌터", 3, 3, "거의 안 매워요. 고소함 위주예요.", "Barely spicy — it is all about the nutty sauce."),
                ("가성비헌터", 4, 4, "£0.55면 간식으로 부담 없어요.", "At £0.55 it is an easy snack.")]),

  dict(id="prima-taste-chilli-crab-lamian", ko="프리마테이스트 싱가포르 칠리크랩 라미엔", en="Prima Taste Singapore Chilli Crab LaMian",
       brand_ko="프리마테이스트", brand_en="Prima Taste", country="SG", cat="stir", formats=["bag"],
       poster="images/prima-taste-chilli-crab-lamian.jpg", posterFrom="프리마테이스트 공식 제품컷", tone="#B71C1C",
       taste=dict(heat=3, salt=4, savor=5, nutty=2, sweet=4, body=4, noodle=5, arom=4),
       price=dict(bag=None, cup=None), released="",
       desc=dict(
         ko="싱가포르 프리마테이스트의 프리미엄 비유탕 건면 '라미엔' 칠리크랩 맛. 달콤·매콤·새콤한 칠리크랩 소스에 게·새우 육수, 토마토, 계란을 더했다. 1입 160g(4입 640g) 573kcal·나트륨 1,598mg(NTUC 페어프라이스 영양표). 싱가포르 공식몰 4입 S$9.91(1입 약 S$2.48).",
         en="Premium steamed, air-dried LaMian from Singapore's Prima Taste in chilli crab flavour. Sweet, spicy and tangy chilli crab sauce with crab and prawn stock, tomato and egg. 160 g per pack (640 g for four), 573 kcal and 1,598 mg sodium per pack (NTUC FairPrice label). S$9.91 for four on the official Singapore store (about S$2.48 each).",
         zh="新加坡百胜厨的优质蒸制风干拉面“辣椒螃蟹”口味。甜辣微酸辣椒螃蟹酱加入蟹虾高汤、番茄和鸡蛋。每包160g（4包640g），每包573kcal、钠1,598mg（NTUC FairPrice营养表）。新加坡官方商城4包S$9.91（每包约S$2.48）。",
         ja="シンガポールのプリマテイストのプレミアム蒸し乾燥麺「ラミアン」チリクラブ味。甘辛く酸味のあるチリクラブソースにカニ・エビだし、トマト、卵を加えた。1袋160g（4袋640g）、1袋573kcal・ナトリウム1,598mg（NTUC FairPriceの栄養表）。シンガポール公式ストアで4袋S$9.91（1袋約S$2.48）。",
         th="ลาเมียนเส้นแห้งอบไอน้ำพรีเมียมของพรีม่าทาสต์จากสิงคโปร์ รสปูผัดพริก ซอสปูผัดพริกหวานเผ็ดเปรี้ยวใส่น้ำซุปปูและกุ้ง มะเขือเทศ และไข่ 160 กรัมต่อซอง (4 ซอง 640 กรัม) 573 กิโลแคลอรี โซเดียม 1,598 มก. ต่อซอง (ฉลาก NTUC FairPrice) ร้านทางการสิงคโปร์ 4 ซอง S$9.91 (ซองละประมาณ S$2.48)",
         vi="LaMian hấp sấy khô cao cấp của Prima Taste (Singapore) vị cua sốt ớt. Sốt cua sốt ớt chua cay ngọt với nước dùng cua và tôm, cà chua và trứng. 160 g mỗi gói (4 gói 640 g), 573 kcal và natri 1.598 mg mỗi gói (nhãn NTUC FairPrice). Cửa hàng chính thức Singapore bán 4 gói S$9,91 (khoảng S$2,48 mỗi gói).",
         es="LaMian al vapor y secados al aire premium de Prima Taste (Singapur) sabor cangrejo al chili. Salsa de cangrejo al chili dulce, picante y ácida con caldo de cangrejo y gambas, tomate y huevo. 160 g por paquete (640 g los cuatro), 573 kcal y 1.598 mg de sodio por paquete (etiqueta de NTUC FairPrice). S$9,91 los cuatro en la tienda oficial de Singapur (unos S$2,48 cada uno)."),
       points=dict(ko=["프리마테이스트 프리미엄 비유탕 건면 라미엔", "달콤·매콤·새콤 칠리크랩 소스+게·새우 육수", "160g 573kcal·나트륨 1,598mg, S$9.91/4입"],
                   en=["Prima Taste premium air-dried LaMian", "Sweet, spicy, tangy chilli crab sauce with seafood stock", "160 g, 573 kcal, 1,598 mg sodium; S$9.91/4"]),
       reviews=[("국물성애자", 5, 4, "소스에 게 향이 진해서 진짜 칠리크랩 같아요.", "The crab stock makes it taste like real chilli crab."),
                ("라면덕후", 5, 5, "면이 쫄깃하고 소스가 확 붙어요.", "Chewy noodles that hold the sauce well."),
                ("가성비헌터", 3, 3, "프리미엄이라 값은 좀 있어요.", "It is premium, so it costs a bit more.")]),

  dict(id="nissin-demae-iccho-big-cup-sesame-oil", ko="닛신 출전일정 빅컵 참기름", en="Nissin Demae Iccho Big Cup Sesame Oil Flavour",
       brand_ko="닛신", brand_en="Nissin", country="HK", cat="soup", formats=["cup"],
       poster="images/nissin-demae-iccho-big-cup-sesame-oil.jpg", posterFrom="닛신 홍콩 공식 제품컷", tone="#C8102E",
       taste=dict(heat=1, salt=5, savor=4, nutty=3, sweet=2, body=3, noodle=3, arom=5),
       price=dict(bag=None, cup=None), released="",
       desc=dict(
         ko="홍콩 닛신의 대형 컵 '출전일정 빅컵' 참기름 맛. 간장 국물 수프에 참기름과 돼지고기·계란·채소 건더기를 더했고, 별첨 참기름 팩을 먹기 전에 넣는다. 100g 445kcal·나트륨 1,960mg(닛신 홍콩 공식 영양표). 끓는 물 3분.",
         en="Hong Kong Nissin's Demae Iccho Big Cup in sesame oil flavour. Soy broth with sesame oil, pork, egg and vegetables, finished with a separate sesame oil sachet. 100 g, 445 kcal, 1,960 mg sodium (Nissin Hong Kong official label). 3 minutes with boiling water.",
         zh="香港日清出前一丁大杯麻油味。酱油汤底配麻油、猪肉、鸡蛋和蔬菜，另附麻油包。100g、445kcal、钠1,960mg（日清香港官方营养表）。沸水3分钟。",
         ja="香港日清の出前一丁 大盛りBIG ごま油味。醤油スープにごま油、豚肉・卵・野菜の具材を加え、別添のごま油小袋を仕上げに入れる。100g・445kcal・ナトリウム1,960mg（日清香港公式栄養表）。熱湯3分。",
         th="เดมาเอะ อิจโจ บิ๊กคัพของนิสชินฮ่องกง รสน้ำมันงา น้ำซุปซีอิ๊วใส่น้ำมันงา หมู ไข่ และผัก พร้อมซองน้ำมันง่าแยก 100 กรัม 445 กิโลแคลอรี โซเดียม 1,960 มก. (ฉลากทางการนิสชินฮ่องกง) น้ำร้อน 3 นาที",
         vi="Demae Iccho Big Cup của Nissin Hồng Kông vị dầu mè. Nước dùng xì dầu có dầu mè, thịt heo, trứng và rau, thêm gói dầu mè riêng. 100 g, 445 kcal, natri 1.960 mg (nhãn chính thức Nissin Hồng Kông). Nước sôi 3 phút.",
         es="Demae Iccho Big Cup de Nissin Hong Kong sabor aceite de sésamo. Caldo de soja con aceite de sésamo, cerdo, huevo y verduras, con sobre de aceite de sésamo aparte. 100 g, 445 kcal, 1.960 mg de sodio (etiqueta oficial de Nissin Hong Kong). 3 minutos con agua hirviendo."),
       points=dict(ko=["홍콩 닛신 출전일정 대형 컵 참기름 맛", "간장 수프+별첨 참기름 팩, 돼지고기·계란·채소", "100g 445kcal·나트륨 1,960mg, 3분"],
                   en=["Hong Kong Nissin Demae Iccho Big Cup, sesame oil", "Soy broth with a separate sesame oil sachet", "100 g, 445 kcal, 1,960 mg sodium; 3 minutes"]),
       reviews=[("국물성애자", 5, 4, "마지막에 참기름 넣으면 향이 확 올라와요.", "The sesame sachet at the end lifts the aroma."),
                ("라면덕후", 4, 4, "홍콩 출전일정 특유의 간장 맛이에요.", "That classic Hong Kong soy broth."),
                ("가성비헌터", 4, 4, "대형 컵이라 양이 넉넉해요.", "A big cup with a generous portion.")]),

  dict(id="maruchan-ramen-chicken-us", ko="마루짱 라멘 누들 수프 치킨맛", en="Maruchan Ramen Noodle Soup Chicken Flavor",
       brand_ko="마루짱", brand_en="Maruchan", country="US", cat="soup", formats=["bag"],
       poster="images/maruchan-ramen-chicken-us.jpg", posterFrom="마루짱 미국 공식 제품컷", tone="#F4C300",
       taste=dict(heat=1, salt=4, savor=3, nutty=2, sweet=1, body=3, noodle=3, arom=3),
       price=dict(bag=None, cup=None), released="",
       desc=dict(
         ko="미국 마루짱의 기본 봉지 라멘 '라멘 누들 수프 치킨맛'. 치킨 수프에 면을 끓는 물에 3분 익히는 간편한 봉지면이다. 1봉 85g(3oz) 370kcal·나트륨 1,520mg(2인분 기준·1인분 190kcal·760mg, 미국 공식 영양표). 월마트 12입 $3.58(개당 약 $0.30, 2026-12-14).",
         en="America's everyday Maruchan bag ramen, Ramen Noodle Soup Chicken Flavor. Noodles cooked in chicken broth in three minutes. 85 g (3 oz) per pack, 370 kcal and 1,520 mg sodium (two servings; 190 kcal and 760 mg each, US official label). $3.58 for a 12-pack at Walmart (about $0.30 each, Dec 14, 2026).",
         zh="美国Maruchan的经典袋装拉面“鸡肉味拉面汤面”。鸡肉汤面用沸水3分钟即可。每包85g(3oz)、370kcal、钠1,520mg（2人份，每份190kcal·760mg，美国官方营养表）。沃尔玛12包装$3.58（每包约$0.30，2026-12-14）。",
         ja="米国マルちゃんの定番袋麺「ラーメン ヌードルスープ チキン味」。鶏だしで麺を熱湯3分で煮る手軽な袋麺。1袋85g（3oz）370kcal・ナトリウム1,520mg（2人分、1人分190kcal・760mg、米国公式栄養表）。ウォルマート12袋$3.58（1袋約$0.30、2026年12月14日）。",
         th="บะหมี่ซองพื้นฐานของมารุจังสหรัฐฯ รสไก่ ต้มเส้นในน้ำซุปไก่ 3 นาที 85 กรัม (3 ออนซ์) 370 กิโลแคลอรี โซเดียม 1,520 มก. (2 ที่ ต่อที่ 190 กิโลแคลอรี 760 มก. ฉลากทางการสหรัฐฯ) วอลมาร์ท 12 ซอง $3.58 (ซองละประมาณ $0.30, 14 ธ.ค. 2026)",
         vi="Mì gói quen thuộc của Maruchan Mỹ — Ramen Noodle Soup vị gà. Nấu mì trong nước dùng gà 3 phút. 85 g (3 oz) mỗi gói, 370 kcal và natri 1.520 mg (2 khẩu phần, mỗi phần 190 kcal và 760 mg, nhãn chính thức Mỹ). Walmart bán 12 gói $3,58 (khoảng $0,30/gói, 14/12/2026).",
         es="El ramen en bolsa de todos los días de Maruchan en EE. UU., Ramen Noodle Soup sabor pollo. Fideos cocidos en caldo de pollo en tres minutos. 85 g (3 oz) por paquete, 370 kcal y 1.520 mg de sodio (dos porciones; 190 kcal y 760 mg cada una, etiqueta oficial de EE. UU.). $3,58 el paquete de 12 en Walmart (unos $0,30 cada uno, 14 de diciembre de 2026)."),
       points=dict(ko=["미국 마루짱 기본 봉지 라멘 치킨맛", "끓는 물 3분, 85g(3oz)", "370kcal·나트륨 1,520mg, 월마트 12입 $3.58"],
                   en=["America's everyday Maruchan bag ramen, chicken", "Three minutes, 85 g (3 oz)", "370 kcal, 1,520 mg sodium; $3.58/12 at Walmart"]),
       reviews=[("라면덕후", 4, 3, "간단하고 담백한 기본 치킨 라멘이에요.", "Simple, clean chicken ramen."),
                ("가성비헌터", 5, 4, "개당 $0.30이면 정말 저렴해요.", "At $0.30 a pack it is a steal."),
                ("매운맛헌터", 2, 1, "전혀 안 매워요. 순한 치킨 맛이에요.", "Not spicy at all — mild chicken.")]),
]

# i18n.js names: id -> zh/ja/th/vi/es
NAMES = {
  "cu-cheatkey-fried-udon": dict(zh="CU Cheat Key 轰炸天妇罗乌冬面", ja="CU チートキー 天ぷら爆弾うどん",
      th="CU ชีทคีย์ อุด้งเทมปุระระเบิด", vi="CU Cheat Key Udon Tempura Bom", es="CU Cheat Key Udon Tempura Bomba"),
  "hanil-jinhan-gogi-jjamppong": dict(zh="韩一 浓郁肉片海鲜汤面", ja="ハニル 濃厚肉チャンポン",
      th="ฮานิล จัมปงเนื้อเข้มข้น", vi="Hanil Jjamppong Thịt Đậm Vị", es="Hanil Jjamppong de Carne Intenso"),
  "sapporo-misogin-miso-butter-corn": dict(zh="札幌一番 札幌拉面 味噌吟监修 味噌黄油风味玉米拉面",
      ja="サッポロ一番 札幌ラーメンみそ吟監修 味噌バター風コーンラーメン",
      th="ซัปโปโรอิชิบัง ราเมง รสซุปมิโซะเนยข้าวโพด มิโซะงิน",
      vi="Sapporo Ichiban Ramen Miso Bơ Kiểu Ngô Misogin",
      es="Sapporo Ichiban Ramen Miso Mantequilla Estilo Maíz Misogin"),
  "myojo-charumera-fugu-shio": dict(zh="明星 呼噜面杯 笑点 河豚高汤盐味拉面", ja="明星 チャルメラカップ 笑点 ふぐだし塩ラーメン",
      th="เมียวโจ จารุเมระ คัพ โชเท็น ราเมงเกลือน้ำซุปปลาปักเป้า",
      vi="Myojo Charumera Cup Shoten Ramen Vị Muối Nước Dùng Cá Nóc",
      es="Myojo Charumera Cup Shoten Ramen de Sal Caldo de Pez Globo"),
  "acecook-sakebishio-miso": dict(zh="Acecook 整条鲑鱼的鲜味 鲑鱼酱味噌拉面", ja="エースコック まるごと鮭の旨み 鮭醤味噌ラーメン",
      th="เอสคุก ราเมงมิโซะน้ำปลาแซลมอนทั้งตัว", vi="Acecook Ramen Miso Mắm Cá Hồi Nguyên Con",
      es="Acecook Ramen de Miso con Salsa de Salmón Entero"),
  "maruchan-kogane-tanuki-soba": dict(zh="Maruchan 黄金色狸猫天妇罗荞麦面 大盛", ja="マルちゃん 黄金色のたぬきつそば でか盛",
      th="มารุจัง โซบะทานุกิสีทอง เมนูพิเศษ", vi="Maruchan Soba Tanuki Màu Vàng Cỡ Lớn",
      es="Maruchan Soba Tanuki Dorado Tamaño Grande"),
  "myojo-bakuabura-haitoku-aburasoba": dict(zh="明星 爆脂 背德油拌面", ja="明星 爆脂 背徳油そば",
      th="เมียวโจ บาคุอาบุระ ไฮโตคุ อับราโซบะ", vi="Myojo Bakuabura Haitoku Aburasoba", es="Myojo Bakuabura Haitoku Aburasoba"),
  "yamadai-sugomen-sugoi-shoyu": dict(zh="Yamadai 牛太奇 凄面 超厉害拉面 酱油", ja="ヤマダイ ニュータッチ 凄麺 スゴイラーメン とにかくスゴイ醤油味",
      th="ยามาได นิวทัช สึโกเม็น ราเมง สึโกอิ รสโชยุ", vi="Yamadai New Touch Sugomen Ramen Sugoi Vị Xì Dầu",
      es="Yamadai New Touch Sugomen Ramen Sugoi Sabor Soya"),
  "indomie-mi-goreng-satay": dict(zh="营多 炒面 沙爹味", ja="インドミー ミーゴレン サテ味",
      th="อินโดมี มีโกเร็ง รสสะเต๊ะ", vi="Indomie Mì Xào Satay", es="Indomie Mi Goreng Satay"),
  "prima-taste-chilli-crab-lamian": dict(zh="百胜厨 新加坡辣椒螃蟹拉面", ja="プリマテイスト シンガポール チリクラブ ラミアン",
      th="พรีม่าทาสต์ สิงคโปร์ ปูผัดพริก ลาเมียน", vi="Prima Taste Singapore LaMian Cua Sốt Ớt",
      es="Prima Taste Singapur LaMian Cangrejo al Chili"),
  "nissin-demae-iccho-big-cup-sesame-oil": dict(zh="日清 出前一丁 大杯麻油味", ja="日清 出前一丁 大盛りBIG ごま油味",
      th="นิสชิน เดมาเอะ อิจโจ บิ๊กคัพ รสน้ำมันงา", vi="Nissin Demae Iccho Big Cup Vị Dầu Mè",
      es="Nissin Demae Iccho Big Cup Sabor Aceite de Sésamo"),
  "maruchan-ramen-chicken-us": dict(zh="Maruchan 鸡肉味即食拉面", ja="マルちゃん ラーメン ヌードルスープ チキン味（米国）",
      th="มารุจัง ราเมง นูดเดิลซุป รสไก่", vi="Maruchan Mì Ramen Noodle Soup Vị Gà",
      es="Maruchan Sopa de Fideos Ramen Sabor Pollo"),
}

# i18n.js brands: new brand only
BRANDS = {
  "야마다이": dict(zh="Yamadai", ja="ヤマダイ", th="ยามาได", vi="Yamadai", es="Yamadai"),
}

# i18n.js UI keys: v45 도감 분포 확장
UI = {
  "distHeat": dict(zh="辣度分布", ja="辛さの内訳", th="การกระจายความเผ็ด", vi="Phân bố độ cay", es="Reparto de picante"),
  "distCountry": dict(zh="国家分布", ja="国別の内訳", th="การกระจายตามประเทศ", vi="Phân bố theo quốc gia", es="Reparto por país"),
}

# i18n.js countries: add US
COUNTRIES = {"US": dict(zh="美国", ja="アメリカ", th="สหรัฐอเมริกา", vi="Hoa Kỳ", es="Estados Unidos")}
