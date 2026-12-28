# -*- coding: utf-8 -*-
"""v55 신규 13종 데이터 (2026-12-29 확인분).

국내 3종:
  오뚜기 진한 장칼제비 2인 (냉장 생면·467g·100g당 257kcal·962mg·오뚜기몰 8,980원)
  더미식 장인라면 맵싸한맛 컵 (126g 495kcal·나트륨 1,570mg·2,800원·2024-11-06)
  오뚜기 컵누들 짜슐랭 (41g 165kcal·나트륨 370mg·1,680원·2026-05-12)
일본 5종(나트륨은 日 食塩相当量(g)×393 환산):
  패미마루 야사이 탄탄멘 (명성·91g(면 70g) 332kcal·식염 5.9g=2,319mg·221엔·2026-12-08)
  7프리미엄 라유니쿠소바 (세븐일레븐/슈에쓰·67g(면 50g) 315kcal·식염 3.9g=1,533mg·168엔·2026-12-08)
  이케모리 소바 구로 카쿠메이 소바 (야마다이·107g(면 60g) 312kcal·식염 5.4g=2,122mg·330엔·2026-11-20)
  패미마루 준렌 감수 카오리 쇼유 라멘 (산요식품·104g(면 70g) 454kcal·식염 6.5g=2,555mg·267엔·2026-11-24)
  로손오리지널 키츠네 우동 50% 증량 (101g(면 90g) 440kcal·식염 4.6g=1,808mg·179엔·2026-11-24)
해외 5종:
  金車漢寶 噶瑪蘭威士忌牛肉麵 (대만·203g 535kcal·나트륨 2,298mg·NT$99·2026-12-10)
  味丹 双響泡 濃厚蔥醬牛肉湯麵 (대만·NT$35·2026-10-28·열량/나트륨 미확인)
  Pop Mie 고렝 카베 이조 컵 (인도네시아·75g·Rp6,500·2026-12·열량/나트륨 미확인)
  CJ Ohya! 미고랭 아얌 뻐다스 (인도네시아·75g·Rp5,700·2026-12·열량/나트륨 미확인)
  維力 素飄香 香菜蘿蔔風味麵 (대만·80g×5입·NT$71·2026-11-17·열량/나트륨 미확인)

확인되지 않은 값(열량·나트륨 등)은 비워 둔다.
"""

ITEMS = [
  # ---------------------------------------------------------------
  # 국내 3종
  # ---------------------------------------------------------------
  dict(id="ottogi-jinhan-jang-kaljebi-2p", ko="오뚜기 진한 장칼제비 2인",
       en="Ottogi Rich Jang Kaljebi (2 servings)",
       brand_ko="오뚜기", brand_en="Ottogi", country="KR", cat="soup", formats=["bag"],
       poster="images/ottogi-jinhan-jang-kaljebi-2p.jpg", posterFrom="오뚜기몰 공식 제품컷", tone="#E5B93C",
       taste=dict(heat=2, salt=4, savor=4, nutty=2, sweet=1, body=4, noodle=5, arom=3),
       price=dict(bag=8980, cup=None), released="",
       desc=dict(
         ko="오뚜기의 2인용 냉장 생면 장칼제비. 구수한 장(된장) 국물에 쫄깃한 생면 칼국수와 수제비를 함께 담아 끓여 먹는 제품이다. 467g(2인), 1인분 233.5g 600kcal·나트륨 2,246mg(100g당 257kcal·962mg). 오뚜기몰 8,980원, 롯데마트 9,480원.",
         en="Ottogi's chilled fresh-noodle jang kaljebi for two. Chewy fresh kalguksu noodles and sujebi come together in a savoury soybean-paste (jang) broth. 467 g for two; 600 kcal and 2,246 mg sodium per 233.5 g serving (257 kcal, 962 mg per 100 g). ₩8,980 at Ottogi Mall, ₩9,480 at Lotte Mart.",
         zh="不倒翁的双人份冷藏生面大酱刀削面疙瘩。在醇香的大酱汤里同时放入筋道的生面刀削面和面疙瘩一起煮食。467克（2人份），每份233.5克600千卡、钠2,246毫克（每100克257千卡、962毫克）。不倒翁商城8,980韩元，乐天玛特9,480韩元。",
         ja="オットギの2人前冷蔵生麺ジャンカルジェビ。香ばしいジャン（味噌）スープに、もちもちの生麺カルグクスとすいとんを一緒に入れて煮る商品。467g（2人前）、1人前233.5gで600kcal・ナトリウム2,246mg（100gあたり257kcal・962mg）。オットギモール8,980ウォン、ロッテマート9,480ウォン。",
         th="จังคัลเจบีเส้นสดแช่เย็นสำหรับ 2 ที่ของออตโตกิ เส้นคัลกุกซูสดเหนียวนุ่มกับเกี๊ยวแป้งในน้ำซุปเต้าเจี้ยวหอมกลมกล่อม 467 กรัม (2 ที่) ต่อที่ 233.5 กรัม 600 กิโลแคลอรี โซเดียม 2,246 มก. (ต่อ 100 กรัม 257 กิโลแคลอรี 962 มก.) ออตโตกิมอล 8,980 วอน, ลอตเต้มาร์ท 9,480 วอน",
         vi="Jang kaljebi sợi tươi ướp lạnh 2 phần của Ottogi. Sợi mì kalguksu tươi dai và bánh bột sujebi hòa quyện trong nước dùng tương đậu nành (jang) đậm đà. 467 g (2 phần); mỗi phần 233,5 g: 600 kcal, natri 2.246 mg (100 g: 257 kcal, 962 mg). Giá 8.980 won tại Ottogi Mall, 9.480 won tại Lotte Mart.",
         es="Jang kaljebi de fideos frescos refrigerados para dos de Ottogi. Fideos kalguksu frescos y sujebi en un sabroso caldo de pasta de soja (jang). 467 g para dos; 600 kcal y 2.246 mg de sodio por ración de 233,5 g (257 kcal, 962 mg por 100 g). 8.980 wones en Ottogi Mall, 9.480 wones en Lotte Mart."),
       points=dict(ko=["오뚜기 진한 장칼제비 2인, 467g 냉장 생면", "구수한 된장 국물 + 칼국수면·수제비", "1인분 600kcal·나트륨 2,246mg, 8,980원"],
                   en=["Ottogi Rich Jang Kaljebi 2 servings, 467 g chilled fresh noodles", "Savoury soybean-paste broth + kalguksu and sujebi", "600 kcal, 2,246 mg sodium per serving; ₩8,980"]),
       reviews=[("된장러버", 4, 2, "국물이 구수하고 수제비가 쫄깃해요.", "Savoury broth with chewy sujebi."),
                ("2인분요리", 4, 2, "둘이 끓여 먹기 딱 좋은 양이에요.", "Just right for two to boil up."),
                ("면발연구소", 4, 3, "생면이라 면이 확실히 다르네요.", "Fresh noodles make a real difference.")]),

  dict(id="mishi-mapssa-cup", ko="더미식 장인라면 맵싸한맛 컵",
       en="The Mishi Jangin Ramyun Tangy-Hot Cup",
       brand_ko="하림", brand_en="Harim", country="KR", cat="soup", formats=["cup"],
       poster="images/mishi-mapssa-cup.jpg", posterFrom="하림 보도자료 제품컷", tone="#B2231F",
       taste=dict(heat=5, salt=4, savor=4, nutty=2, sweet=1, body=4, noodle=4, arom=4),
       price=dict(bag=None, cup=2800), released="2024-11-06",
       desc=dict(
         ko="하림이 2024년 11월 6일 내놓은 더미식 장인라면 맵싸한맛의 용기면. 부트졸로키아·하바네로·청양고추·베트남고추 등 세계 4대 고추와 페페론치노로 스코빌 8,000SHU의 맑은 고추 매운맛을 냈고, 20시간 우린 사골·쇠고기 육수에 얇은 건면을 넣었다. 126g 495kcal·나트륨 1,570mg(100g당 393kcal·1,246mg). 정가 2,800원(할인 1,400원), 전자레인지 1분 40초.",
         en="The cup version of Harim's The Mishi Jangin Ramyun Tangy-Hot, launched 6 November 2024. Four of the world's hottest peppers — bhut jolokia, habanero, cheongyang and Vietnamese chili — plus peperoncino give a clean 8,000 SHU heat, in a 20-hour beef-and-bone broth with thin air-dried noodles. 126 g, 495 kcal, 1,570 mg sodium (393 kcal, 1,246 mg per 100 g). List price ₩2,800 (₩1,400 on sale); microwave 1 min 40 s.",
         zh="Harim于2024年11月6日推出的The美食匠人拉面香辣爽口杯面。以断魂椒、哈瓦那辣椒、青阳辣椒、越南辣椒等世界四大辣椒加上佩佩罗奇诺辣椒，带来8,000SHU的清爽辣椒辛辣；汤底为熬制20小时的牛骨与牛肉汤，配细干面。126克、495千卡、钠1,570毫克（每100克393千卡、1,246毫克）。定价2,800韩元（折扣价1,400韩元），微波炉1分40秒。",
         ja="ハリムが2024年11月6日に発売したTheミシク匠人ラーメン・ピリ辛爽やか味のカップ麺。ブート・ジョロキア、ハバネロ、青唐辛子、ベトナム唐辛子の世界四大唐辛子にペペロンチーノを加え、8,000SHUのすっきりした唐辛子の辛さに仕上げた。20時間煮出した牛骨・牛肉スープに細めの乾麺。126g・495kcal・ナトリウム1,570mg（100gあたり393kcal・1,246mg）。定価2,800ウォン（セール1,400ウォン）、電子レンジ1分40秒。",
         th="เวอร์ชันถ้วยของ The Mishi จังอินราเมน รสเผ็ดซ่า ของฮาริม เปิดตัว 6 พฤศจิกายน 2024 พริกที่เผ็ดที่สุด 4 ชนิดของโลก — บุตกาโลเกีย ฮาบาเนโร พริกชองยัง และพริกเวียดนาม — พร้อมเปปเปอโรンチีโนให้ความเผ็ดสะอาด 8,000 SHU ในน้ำซุปกระดูกและเนื้อวัวเคี่ยว 20 ชั่วโมง เส้นแห้งบาง 126 กรัม 495 กิโลแคลอรี โซเดียม 1,570 มก. (ต่อ 100 กรัม 393 กิโลแคลอรี 1,246 มก.) ราคาปกติ 2,800 วอน (ลด 1,400 วอน) ไมโครเวฟ 1 นาที 40 วินาที",
         vi="Bản cốc của The Mishi Jangin Ramyun vị cay sảng khoái của Harim, ra mắt 6/11/2024. Bốn loại ớt cay nhất thế giới — bhut jolokia, habanero, cheongyang và ớt Việt — cùng peperoncino tạo vị cay sạch 8.000 SHU, trong nước dùng xương và thịt bò ninh 20 giờ với mì khô sợi mảnh. 126 g, 495 kcal, natri 1.570 mg (100 g: 393 kcal, 1.246 mg). Giá niêm yết 2.800 won (giảm 1.400 won); lò vi sóng 1 phút 40 giây.",
         es="La versión en vaso de The Mishi Jangin Ramyun picante y refrescante de Harim, lanzada el 6 de noviembre de 2024. Cuatro de los chiles más picantes del mundo —bhut jolokia, habanero, cheongyang y chile vietnamita— más peperoncino dan un picante limpio de 8.000 SHU, en un caldo de hueso y ternera cocido 20 horas con fideos secos finos. 126 g, 495 kcal, 1.570 mg de sodio (393 kcal, 1.246 mg por 100 g). Precio de lista 2.800 wones (1.400 en oferta); microondas 1 min 40 s."),
       points=dict(ko=["하림 더미식 장인라면 맵싸한맛 컵, 2024-11-06 출시", "세계 4대 고추+페페론치노, 스코빌 8,000SHU", "126g 495kcal·나트륨 1,570mg, 2,800원"],
                   en=["Harim The Mishi Jangin Ramyun Tangy-Hot Cup, 2024-11-06", "Four world-hot peppers + peperoncino, 8,000 SHU", "126 g, 495 kcal, 1,570 mg sodium; ₩2,800"]),
       reviews=[("매운맛순례", 5, 5, "고추의 깔끔한 매운맛이라 국물이 맑게 맵네요.", "A clean chili heat that stays bright in the broth."),
                ("건면파", 4, 4, "얇은 건면에 국물이 잘 배어요.", "Thin dried noodles soak up the broth well."),
                ("전자레인지족", 4, 4, "1분 40초면 끝나니까 편해요.", "Done in 1 min 40 s in the microwave.")]),

  dict(id="ottogi-cupnoodle-jjasullang", ko="오뚜기 컵누들 짜슐랭",
       en="Ottogi Cup Noodle Jjasullang",
       brand_ko="오뚜기", brand_en="Ottogi", country="KR", cat="jjajang", formats=["cup"],
       poster="images/ottogi-cupnoodle-jjasullang.jpg", posterFrom="오뚜기몰 공식 제품컷", tone="#3E5C2E",
       taste=dict(heat=1, salt=3, savor=4, nutty=3, sweet=4, body=3, noodle=3, arom=3),
       price=dict(bag=None, cup=1680), released="2026-05-12",
       desc=dict(
         ko="오뚜기가 2026년 5월 12일 '컵누들 짜장맛'을 리뉴얼해 선보인 컵누들 짜슐랭. 기름에 튀기지 않은 녹두·감자당면에 고온 로스팅한 춘장과 파·양파 풍미유로 진한 짜장 풍미를 냈다. 41g 165kcal·나트륨 370mg(100g당 402kcal·902mg). 전자레인지 조리 가능. 이마트에브리데이 1,680원, 메가마트 1,700원, 올리브영 1,500원.",
         en="Ottogi Cup Noodle Jjasullang, the May 2026 renewal of its Cup Noodle jjajang. Unfried mung-bean and potato glass noodles with high-temperature roasted chunjang and green-onion/onion flavoured oil for a rich jjajang taste. 41 g, 165 kcal, 370 mg sodium (402 kcal, 902 mg per 100 g). Microwave-safe. ₩1,680 at Emart Everyday, ₩1,700 at MegaMart, ₩1,500 at Olive Young.",
         zh="不倒翁于2026年5月12日将“杯面炸酱味”改版后推出的杯面炸酱面。用不经油炸的绿豆·土豆粉丝，配高温炒制的春酱与葱·洋葱香油，呈现浓郁炸酱风味。41克、165千卡、钠370毫克（每100克402千卡、902毫克）。可微波加热。易买得Everyday 1,680韩元，MegaMart 1,700韩元，Olive Young 1,500韩元。",
         ja="オットギが2026年5月12日に「カップヌードル ジャージャン味」をリニューアルして発売したカップヌードル チャシュルレン。油で揚げない緑豆・ジャガイモ春雨に、高温でローストした春醤とねぎ・玉ねぎ風味油を合わせて濃厚なジャージャン風味に仕上げた。41g・165kcal・ナトリウム370mg（100gあたり402kcal・902mg）。電子レンジ調理可。イーマートエブリデイ1,680ウォン、メガマート1,700ウォン、オリーブヤング1,500ウォン。",
         th="ออตโตกิ คัพนู้ดเดิล จัสซุลแลง เวอร์ชันปรับปรุงใหม่เดือนพฤษภาคม 2026 ของคัพนู้ดเดิลรสจาจัง เส้นวุ้นเส้นถั่วเขียวและมันฝรั่งไม่อัดน้ำมัน กับซอสจุนจังคั่วไฟแรงและน้ำมันหอมต้นหอมหัวหอม รสจาจังเข้มข้น 41 กรัม 165 กิโลแคลอรี โซเดียม 370 มก. (ต่อ 100 กรัม 402 กิโลแคลอรี 902 มก.) ไมโครเวฟได้ อีมาร์ทเอฟรี่เดย์ 1,680 วอน, เมก้ามาร์ท 1,700 วอน, Olive Young 1,500 วอน",
         vi="Ottogi Cup Noodle Jjasullang, bản làm mới tháng 5/2026 của Cup Noodle vị jjajang. Miến đậu xanh và khoai tây không chiên, sốt chunjang rang nhiệt độ cao cùng dầu hương hành lá, hành tây cho vị jjajang đậm. 41 g, 165 kcal, natri 370 mg (100 g: 402 kcal, 902 mg). Dùng được lò vi sóng. 1.680 won tại Emart Everyday, 1.700 won tại MegaMart, 1.500 won tại Olive Young.",
         es="Ottogi Cup Noodle Jjasullang, la renovación de mayo de 2026 de su Cup Noodle al jjajang. Fideos de vidrio de judía mungo y patata sin freír, con chunjang tostado a alta temperatura y aceite aromático de cebolla y cebolleta para un sabor jjajang intenso. 41 g, 165 kcal, 370 mg de sodio (402 kcal, 902 mg por 100 g). Apto para microondas. 1.680 wones en Emart Everyday, 1.700 en MegaMart, 1.500 en Olive Young."),
       points=dict(ko=["오뚜기 컵누들 짜슐랭, 2026-05-12 리뉴얼", "튀기지 않은 녹두·감자당면 + 로스팅 춘장", "41g 165kcal·나트륨 370mg, 1,680원"],
                   en=["Ottogi Cup Noodle Jjasullang, renewed 2026-05-12", "Unfried glass noodles + roasted chunjang", "41 g, 165 kcal, 370 mg sodium; ₩1,680"]),
       reviews=[("당면파", 4, 1, "컵누들 특유의 쫄깃한 당면이 좋아요.", "Love the chewy glass noodles of Cup Noodle."),
                ("짜장한그릇", 4, 1, "165kcal인데 짜장 맛이 꽤 진해요.", "Only 165 kcal but the jjajang taste is rich."),
                ("야식다이어터", 4, 1, "밤에 부담 없이 먹기 좋아요.", "A guilt-free late-night option.")]),

  # ---------------------------------------------------------------
  # 일본 5종
  # ---------------------------------------------------------------
  dict(id="famima-yasai-tantanmen", ko="패미마루 야사이 탄탄멘 (野菜たっぷりタンメン)",
       en="Famimaru Yasai Tappuri Tanmen",
       brand_ko="명성", brand_en="Myojo", country="JP", cat="soup", formats=["cup"],
       poster="images/famima-yasai-tantanmen.jpg", posterFrom="패밀리마트 공식 제품컷", tone="#5B8C3A",
       taste=dict(heat=1, salt=4, savor=4, nutty=1, sweet=2, body=4, noodle=4, arom=3),
       price=dict(bag=None, cup=221), released="2026-12-08",
       desc=dict(
         ko="패밀리마트 PB '패미마루'가 2026년 12월 8일 선보인 야채 탄탄멘(명성 제조). 치킨·포크 베이스에 후추가 살짝 도는 국물, 탄력 있는 노ンフライ면에 양배추·부추·당근·목이버섯을 가득 넣었다. 91g(면 70g) 332kcal·나트륨 2,319mg(식염 5.9g×393·100g당 365kcal·2,548mg). 221엔(세전·세금 포함 238엔). 390ml, 3분.",
         en="FamilyMart's Famimaru vegetable tanmen, released 8 December 2026 (made by Myojo). A peppery chicken-and-pork broth with firm non-fried noodles loaded with cabbage, chives, carrot and wood ear mushroom. 91 g (70 g noodles), 332 kcal, 2,319 mg sodium (5.9 g salt equivalent × 393; 365 kcal, 2,548 mg per 100 g). ¥221 before tax (¥238 incl.). 390 ml, 3 minutes.",
         zh="全家便利店PB“Famimaru”于2026年12月8日推出的蔬菜汤面（明星食品制造）。鸡汤与猪骨汤底带胡椒香，配弹韧的非油炸面，加入大量卷心菜、韭菜、胡萝卜和木耳。91克（面70克）、332千卡、钠2,319毫克（食盐相当量5.9克×393，每100克365千卡、2,548毫克）。221日元（税前，含税238日元）。390毫升，3分钟。",
         ja="ファミリーマートのPB「ファミマル」が2026年12月8日に発売した野菜タンメン（明星食品製造）。チキン・ポークベースにペッパーをきかせたスープ、しっかりした硬さのノンフライ麺にキャベツ・ニラ・人参・きくらげをたっぷり入れた。91g（めん70g）・332kcal・ナトリウム2,319mg（食塩相当量5.9g×393、100gあたり365kcal・2,548mg）。221円（税別・税込238円）。390ml、3分。",
         th="บะหมี่ต้มผัก Famimaru ของฟามิลี่มาร์ท วางขาย 8 ธันวาคม 2026 (ผลิตโดยเมียวโจ) น้ำซุปไก่และหมูหอมพริกไทย กับเส้นไม่อัดน้ำมันเนื้อแน่น ใส่กะหล่ำปลี กุยช่าย แครอท และเห็ดหูหนูดำเยอะ 91 กรัม (เส้น 70 กรัม) 332 กิโลแคลอรี โซเดียม 2,319 มก. (เกลือ 5.9 กรัม×393 ต่อ 100 กรัม 365 กิโลแคลอรี 2,548 มก.) 221 เยนก่อนภาษี (รวมภาษี 238 เยน) น้ำ 390 มล. 3 นาที",
         vi="Mì nước rau củ Famimaru của FamilyMart, ra mắt 8/12/2026 (Myojo sản xuất). Nước dùng từ gà và heo có chút tiêu, với mì không chiên dai mình cùng bắp cải, hẹ, cà rốt và mộc nhĩ đen đầy đặn. 91 g (mì 70 g), 332 kcal, natri 2.319 mg (muối tương đương 5,9 g × 393; 100 g: 365 kcal, 2.548 mg). 221 yên chưa thuế (238 yên đã thuế). 390 ml, 3 phút.",
         es="Tanmen de verduras Famimaru de FamilyMart, a la venta el 8 de diciembre de 2026 (fabricado por Myojo). Caldo de pollo y cerdo con pimienta, fideos sin freír firmes y abundante repollo, cebollino, zanahoria y oreja de madera. 91 g (70 g de fideos), 332 kcal, 2.319 mg de sodio (5,9 g de sal equivalente × 393; 365 kcal, 2.548 mg por 100 g). 221 yenes sin impuestos (238 con impuestos). 390 ml, 3 minutos."),
       points=dict(ko=["패미마루 야사이 탄탄멘, 2026-12-08·221엔(세전)", "치킨·포크+후추 국물, 노ンフ라이면", "91g(면 70g) 332kcal·식염 5.9g(2,319mg)"],
                   en=["Famimaru Yasai Tanmen, 2026-12-08, ¥221 before tax", "Chicken-pork pepper broth, non-fried noodles", "91 g (70 g noodles), 332 kcal, 5.9 g salt (2,319 mg)"]),
       reviews=[("野菜不足", 4, 1, "야채가 정말 많이 들어 있어요.", "Really packed with vegetables."),
                ("노ンフライ派", 4, 1, "면이 탄력 있어서 좋아요.", "The noodles have a nice bite."),
                ("패미마루", 4, 1, "선술집 식당 라면 느낌이에요.", "Tastes like a casual Chinese diner tanmen.")]),

  dict(id="seven-premium-rayu-niku-soba", ko="세븐프리미엄 라유니쿠소바 (ラー油肉そば)",
       en="Seven Premium Rayu Niku Soba",
       brand_ko="세븐일레븐", brand_en="7-Eleven", country="JP", cat="soup", formats=["cup"],
       poster="images/seven-premium-rayu-niku-soba.jpg", posterFrom="세븐프리미엄 공식 제품컷", tone="#B22222",
       taste=dict(heat=3, salt=4, savor=4, nutty=2, sweet=2, body=4, noodle=4, arom=4),
       price=dict(bag=None, cup=168), released="2026-12-08",
       desc=dict(
         ko="세븐일레븐 PB '세븐프리미엄'이 2026년 12월 8일 내놓은 라유니쿠소바(제조는 도요수산 계열 주에쓰). 가쓰오·곤부 다시에 표고버섯 풍미를 더한 화풍 국물에 사천고추의 매운맛과 향을 더한 라유 특제유를 별첨한다. 소바분을 넣은 중간 굵기 면에 양념 돼지고기·고추·파. 67g(면 50g) 315kcal·나트륨 1,533mg(식염 3.9g×393·100g당 470kcal·2,288mg). 168엔(세전·세금 포함 181.44엔). 320ml, 3분.",
         en="Seven-Eleven's Seven Premium Rayu Niku Soba, released 8 December 2026 (made by Shuei of the Toyo Suisan group). A Japanese-style broth of bonito and kelp dashi with shiitake, finished with a separate special chili oil carrying Sichuan-pepper heat and aroma. Medium noodles with buckwheat flour, seasoned pork, chili and green onion. 67 g (50 g noodles), 315 kcal, 1,533 mg sodium (3.9 g salt equivalent × 393; 470 kcal, 2,288 mg per 100 g). ¥168 before tax (¥181.44 incl.). 320 ml, 3 minutes.",
         zh="7-Eleven PB“7-Premium”于2026年12月8日推出的辣油肉荞麦面（东洋水产系秀悦制造）。鲣鱼·昆布高汤加香菇风味，附赠带四川花椒香辣的辣油特制油。加了荞麦粉的中粗面配调味猪肉、辣椒与大葱。67克（面50克）、315千卡、钠1,533毫克（食盐相当量3.9克×393，每100克470千卡、2,288毫克）。168日元（税前，含税181.44日元）。320毫升，3分钟。",
         ja="セブン-イレブンのPB「セブンプレミアム」が2026年12月8日に発売したラー油肉そば（製造は東洋水産系・秀悦）。かつお・昆布だしにしいたけの旨みを加えた和風つゆに、四川唐辛子の辛みと香りをきかせたラー油入り特製油を別添。そば粉を練り込んだ中細麺に味付豚肉・唐辛子・ねぎ。67g（めん50g）・315kcal・ナトリウム1,533mg（食塩相当量3.9g×393、100gあたり470kcal・2,288mg）。168円（税別・税込181.44円）。320ml、3分。",
         th="เซเว่นพรีเมียม ราดน้ำมันพริกเนื้อโซบะ ของเซเว่น-อีเลฟเว่น วางขาย 8 ธันวาคม 2026 (ผลิตโดยชูเอ็ตสึในเครือโทโยซุยซัง) น้ำซุปดาชิปลาโบนิและสาหร่ายคมบุผสมรสเห็ดหอม ราดน้ำมันพริกพิเศษแยกซองหอมเผ็ดพริกเสฉวน เส้นโซบะปานกลางผสมแป้งบักวีต เนื้อหมูปรุงรส พริก ต้นหอม 67 กรัม (เส้น 50 กรัม) 315 กิโลแคลอรี โซเดียม 1,533 มก. (เกลือ 3.9 กรัม×393 ต่อ 100 กรัม 470 กิโลแคลอรี 2,288 มก.) 168 เยนก่อนภาษี (รวม 181.44 เยน) น้ำ 320 มล. 3 นาที",
         vi="Seven Premium Rayu Niku Soba của Seven-Eleven, ra mắt 8/12/2026 (Shuei thuộc tập đoàn Toyo Suisan sản xuất). Nước dùng dashi cá ngừ, tảo bẹ thêm hương nấm hương, kèm gói dầu ớt đặc biệt thơm cay kiểu Tứ Xuyên. Mì cỡ vừa pha bột kiều mạch, thịt heo nêm, ớt và hành lá. 67 g (mì 50 g), 315 kcal, natri 1.533 mg (muối tương đương 3,9 g × 393; 100 g: 470 kcal, 2.288 mg). 168 yên chưa thuế (181,44 yên đã thuế). 320 ml, 3 phút.",
         es="Seven Premium Rayu Niku Soba de Seven-Eleven, a la venta el 8 de diciembre de 2026 (fabricado por Shuei del grupo Toyo Suisan). Caldo japonés de dashi de bonito y alga kombu con shiitake, con un aceite de chili especial aparte de aroma y picante de pimienta de Sichuan. Fideos medianos con harina de trigo sarraceno, cerdo sazonado, chili y cebolleta. 67 g (50 g de fideos), 315 kcal, 1.533 mg de sodio (3,9 g de sal equivalente × 393; 470 kcal, 2.288 mg por 100 g). 168 yenes sin impuestos (181,44 con impuestos). 320 ml, 3 minutos."),
       points=dict(ko=["세븐프리미엄 라유니쿠소바, 2026-12-08·168엔(세전)", "가쓰오·곤부 다시 + 별첨 라유 특제유", "67g(면 50g) 315kcal·식염 3.9g(1,533mg)"],
                   en=["Seven Premium Rayu Niku Soba, 2026-12-08, ¥168 before tax", "Bonito-kelp dashi + separate chili oil", "67 g (50 g noodles), 315 kcal, 3.9 g salt (1,533 mg)"]),
       reviews=[("소바파", 4, 3, "가쓰오 국물에 라유 향이 딱 좋아요.", "Bonito broth with just the right chili-oil aroma."),
                ("세븐단골", 4, 2, "168엔에 이 퀄리티면 만족이에요.", "Great quality for ¥168."),
                ("국물러버", 4, 3, "고추 매운맛이 은은하게 돌아요.", "A gentle chili heat comes through.")]),

  dict(id="ikemori-kuro-kakumei-soba", ko="이케모리 소바 구로 카쿠메이 소바 (池森そば 黒革命そば)",
       en="Ikemori Soba Kuro Kakumei Soba",
       brand_ko="야마다이", brand_en="Yamadai", country="JP", cat="soup", formats=["cup"],
       poster="images/ikemori-kuro-kakumei-soba.jpg", posterFrom="제품 실사(쿠프멘 블로그)", tone="#161616",
       taste=dict(heat=2, salt=5, savor=4, nutty=2, sweet=3, body=4, noodle=4, arom=4),
       price=dict(bag=None, cup=330), released="2026-11-20",
       desc=dict(
         ko="DEEN 이케모리 슈이치가 감수한 '이케모리 소바'의 노ンフライ 컵 소바(야마다이 제조·나가노팩토리 판매). 2026년 11월 20일 출시한 2탄으로, 이바라키 '히타치아키소바' 분 20%를 넣은 노ンフ라이 중간 굵기 면에 진한 간장 국물, 참깨기름과 흑후추의 향을 더했다. 107g(면 60g) 312kcal·나트륨 2,122mg(식염 5.4g×393·100g당 292kcal·1,983mg). 330엔(세전·세금 포함 356엔). 430ml, 5분.",
         en="Ikemori Soba Kuro Kakumei Soba, a non-fried cup soba supervised by DEEN's Shuichi Ikemori (made by Yamadai, sold by Nagano Factory). Launched 20 November 2026 as the second round: non-fried medium noodles with 20% Hitachi Aki buckwheat flour, a deep soy broth lifted with sesame oil and black pepper. 107 g (60 g noodles), 312 kcal, 2,122 mg sodium (5.4 g salt equivalent × 393; 292 kcal, 1,983 mg per 100 g). ¥330 before tax (¥356 incl.). 430 ml, 5 minutes.",
         zh="DEEN池森秀一监修的“池森荞麦”非油炸杯荞麦面（山田工业制造，长野工厂销售）。作为2026年11月20日上市的第二弹，用加入20%茨城“常陆秋荞麦”粉的非油炸中细面，配浓厚酱油汤底，带芝麻油与黑胡椒香。107克（面60克）、312千卡、钠2,122毫克（食盐相当量5.4克×393，每100克292千卡、1,983毫克）。330日元（税前，含税356日元）。430毫升，5分钟。",
         ja="DEENの池森秀一さんが監修する「池森そば」のノンフライカップそば（ヤマダイ製造・ナガノファクトリー販売）。2026年11月20日発売の第2弾で、茨城「常陸秋そば」粉を20%使ったノンフライ中細麺に濃口しょうゆつゆ、ごま油と黒胡椒の香りをきかせた。107g（めん60g）・312kcal・ナトリウム2,122mg（食塩相当量5.4g×393、100gあたり292kcal・1,983mg）。330円（税別・税込356円）。430ml、5分。",
         th="อิเคโมริ โซบะ คุโระ คาคุเมย์ โซบะ เส้นโซบะถ้วยไม่อัดน้ำมัน กำกับโดยชูอิจิ อิเคโมริ แห่ง DEEN (ผลิตโดยยามาได ขายโดยนานาโนะแฟคทอรี่) เปิดตัว 20 พฤศจิกายน 2026 รุ่นที่ 2 เส้นขนาดกลางไม่อัดน้ำมันผสมแป้งบักวีตฮิตาชิอากิ 20% น้ำซุปโชยุเข้มข้นหอมน้ำมันงาและพริกไทยดำ 107 กรัม (เส้น 60 กรัม) 312 กิโลแคลอรี โซเดียม 2,122 มก. (เกลือ 5.4 กรัม×393 ต่อ 100 กรัม 292 กิโลแคลอรี 1,983 มก.) 330 เยนก่อนภาษี (รวม 356 เยน) น้ำ 430 มล. 5 นาที",
         vi="Ikemori Soba Kuro Kakumei Soba, soba cốc không chiên do Shuichi Ikemori (DEEN) giám tuyển (Yamadai sản xuất, Nagano Factory phân phối). Ra mắt 20/11/2026: mì không chiên cỡ vừa pha 20% bột kiều mạch Hitachi Aki, nước dùng nước tương đậm đà thơm dầu mè và tiêu đen. 107 g (mì 60 g), 312 kcal, natri 2.122 mg (muối tương đương 5,4 g × 393; 100 g: 292 kcal, 1.983 mg). 330 yên chưa thuế (356 yên đã thuế). 430 ml, 5 phút.",
         es="Ikemori Soba Kuro Kakumei Soba, soba en vaso sin freír supervisado por Shuichi Ikemori (DEEN) (fabricado por Yamadai, distribuido por Nagano Factory). Lanzado el 20 de noviembre de 2026: fideos medianos sin freír con un 20% de harina de trigo sarraceno Hitachi Aki, caldo de soja intenso con aceite de sésamo y pimienta negra. 107 g (60 g de fideos), 312 kcal, 2.122 mg de sodio (5,4 g de sal equivalente × 393; 292 kcal, 1.983 mg por 100 g). 330 yenes sin impuestos (356 con impuestos). 430 ml, 5 minutos."),
       points=dict(ko=["이케모리 소바 구로 카쿠메이 소바, 2026-11-20·330엔(세전)", "노ンフ라이 면, 히타치아키소바분 20%", "107g(면 60g) 312kcal·식염 5.4g(2,122mg)"],
                   en=["Ikemori Soba Kuro Kakumei Soba, 2026-11-20, ¥330 before tax", "Non-fried noodles, 20% Hitachi Aki buckwheat", "107 g (60 g noodles), 312 kcal, 5.4 g salt (2,122 mg)"]),
       reviews=[("소바애호가", 4, 2, "참깨기름 향과 흑후추가 독특해요.", "Sesame oil aroma and black pepper stand out."),
                ("노ンフライ", 5, 2, "면 향이 살아 있고 국물이 진해요.", "The noodle aroma is alive and the broth deep."),
                ("DEEN팬", 5, 2, "이케모리 씨 이름값 하는 컵소바예요.", "A cup soba worthy of Ikemori's name.")]),

  dict(id="famima-junren-kaori-shoyu-ramen", ko="패미마루 준렌 감수 카오리 쇼유 라멘 (純連監修 香味正油ラーメン)",
       en="Famimaru Junren Supervised Aromatic Shoyu Ramen",
       brand_ko="산요식품", brand_en="Sanyo Foods", country="JP", cat="soup", formats=["cup"],
       poster="images/famima-junren-kaori-shoyu-ramen.jpg", posterFrom="패밀리마트 공식 제품컷", tone="#2E2A26",
       taste=dict(heat=2, salt=4, savor=5, nutty=2, sweet=2, body=5, noodle=4, arom=4),
       price=dict(bag=None, cup=267), released="2026-11-24",
       desc=dict(
         ko="패밀리마트 PB '패미마루'가 2026년 11월 24일 내놓은 삿포로 명점 '준렌(純連)' 감수 라멘(산요식품 제조). 까맣게 탄 라드 향미유를 더한 진한 쇼유 스프에 굵은 노ンフ라이 탄력면, 차슈칩·멘마·숙주. 104g(면 70g) 454kcal·나트륨 2,555mg(식염 6.5g×393·100g당 437kcal·2,457mg). 267엔(세전·세금 포함 288엔). 4분.",
         en="FamilyMart's Famimaru ramen supervised by Sapporo's famous Junren (made by Sanyo Foods), released 24 November 2026. A dark, rich shoyu broth lifted with burnt-lard aroma oil, thick springy fried noodles, chashu chips, menma and bean sprouts. 104 g (70 g noodles), 454 kcal, 2,555 mg sodium (6.5 g salt equivalent × 393; 437 kcal, 2,457 mg per 100 g). ¥267 before tax (¥288 incl.). 4 minutes.",
         zh="全家便利店PB“Famimaru”于2026年11月24日推出的札幌名店“纯连”监修拉面（三洋食品制造）。加入焦香猪油调味油的浓厚黑色酱油汤，配粗弹油炸面、叉烧碎、筍干与豆芽。104克（面70克）、454千卡、钠2,555毫克（食盐相当量6.5克×393，每100克437千卡、2,457毫克）。267日元（税前，含税288日元）。4分钟。",
         ja="ファミリーマートのPB「ファミマル」が2026年11月24日に発売した札幌の名店「純連（じゅんれん）」監修ラーメン（サンヨー食品製造）。焦がしラードの香味油をきかせた真っ黒な濃厚しょうゆスープに、太めで縮れのある油揚げ麺、チャーシューチップ・メンマ・もやし。104g（めん70g）・454kcal・ナトリウム2,555mg（食塩相当量6.5g×393、100gあたり437kcal・2,457mg）。267円（税別・税込288円）。4分。",
         th="ราเมง Famimaru กำกับโดยร้านดังจุนเร็นแห่งซัปโปโร ของฟามิลี่มาร์ท วางขาย 24 พฤศจิกายน 2026 (ผลิตโดยซันโยฟู้ดส์) น้ำซุปโชยุเข้มข้นสีดำหอมน้ำมันหมูคั่ว เส้นทอดหนาและเหนียว ใส่ชาชูชิ้น มัมมะ และถั่วงอก 104 กรัม (เส้น 70 กรัม) 454 กิโลแคลอรี โซเดียม 2,555 มก. (เกลือ 6.5 กรัม×393 ต่อ 100 กรัม 437 กิโลแคลอรี 2,457 มก.) 267 เยนก่อนภาษี (รวม 288 เยน) 4 นาที",
         vi="Ramen Famimaru do FamilyMart giám tuyển bởi quán nổi tiếng Junren ở Sapporo (Sanyo Foods sản xuất), ra mắt 24/11/2026. Nước dùng shoyu đen đậm đà thêm dầu mỡ lợn cháy thơm, mì chiên sợi to dai, chashu, menma và giá đỗ. 104 g (mì 70 g), 454 kcal, natri 2.555 mg (muối tương đương 6,5 g × 393; 100 g: 437 kcal, 2.457 mg). 267 yên chưa thuế (288 yên đã thuế). 4 phút.",
         es="Ramen Famimaru de FamilyMart supervisado por el famoso Junren de Sapporo (fabricado por Sanyo Foods), a la venta el 24 de noviembre de 2026. Caldo shoyu oscuro e intenso con aceite aromático de grasa de cerdo tostada, fideos gruesos y elásticos, chashu, menma y brotes de soja. 104 g (70 g de fideos), 454 kcal, 2.555 mg de sodio (6,5 g de sal equivalente × 393; 437 kcal, 2.457 mg por 100 g). 267 yenes sin impuestos (288 con impuestos). 4 minutos."),
       points=dict(ko=["패미마루 준렌 감수 카오리 쇼유 라멘, 2026-11-24·267엔(세전)", "까맣게 탄 라드 향미유의 진한 쇼유 스프", "104g(면 70g) 454kcal·식염 6.5g(2,555mg)"],
                   en=["Famimaru Junren Aromatic Shoyu Ramen, 2026-11-24, ¥267 before tax", "Dark shoyu broth with burnt-lard aroma oil", "104 g (70 g noodles), 454 kcal, 6.5 g salt (2,555 mg)"]),
       reviews=[("삿포로스타일", 5, 2, "라드 향이 진해서 라멘집 느낌이에요.", "The lard aroma is rich, like a ramen shop."),
                ("쇼유파", 4, 2, "국물이 진하고 면이 굵어요.", "Deep broth with thick noodles."),
                ("패밀마트", 4, 2, "288엔에 이 퀄리티면 좋아요.", "Great quality for ¥288.")]),

  dict(id="lawson-kitsune-udon-150", ko="로손오리지널 키츠네 우동 50% 증량",
       en="Lawson Original Kitsune Udon (50% More Noodles)",
       brand_ko="로손", brand_en="Lawson", country="JP", cat="soup", formats=["cup"],
       poster="images/lawson-kitsune-udon-150.jpg", posterFrom="로손 공식 제품컷", tone="#2F6B3A",
       taste=dict(heat=1, salt=4, savor=4, nutty=1, sweet=3, body=4, noodle=4, arom=3),
       price=dict(bag=None, cup=179), released="2026-11-24",
       desc=dict(
         ko="로손이 2026년 11월 24일 '盛りすぎ! 챌린지'로 내놓은 키츠네 우동 50% 증량판. 면 중량을 1.5배(90g)로 늘리고 다진 유부와 겹다시 국물을 올렸다. 101g(면 90g) 440kcal·나트륨 1,808mg(식염 4.6g×393·100g당 436kcal·1,790mg). 179엔(세금 포함). 470ml, 5분.",
         en="Lawson's kitsune udon with 50% more noodles, part of its 'Mori-sugi Challenge' on 24 November 2026. Noodle weight raised to 1.5× (90 g), with plenty of shredded fried tofu and a layered dashi broth. 101 g (90 g noodles), 440 kcal, 1,808 mg sodium (4.6 g salt equivalent × 393; 436 kcal, 1,790 mg per 100 g). ¥179 incl. tax. 470 ml, 5 minutes.",
         zh="Lawson于2026年11月24日在“盛过头！挑战”中推出的油豆腐乌冬面增量版。面量增至1.5倍（90克），配大量切碎油豆腐与重叠高汤。101克（面90克）、440千卡、钠1,808毫克（食盐相当量4.6克×393，每100克436千卡、1,790毫克）。179日元（含税）。470毫升，5分钟。",
         ja="ローソンが2026年11月24日の「盛りすぎ！チャレンジ」で発売した、きつねうどんの麺量50%増量版。麺重量を1.5倍（90g）に増やし、たっぷりの刻み揚げと重ねだしのつゆを合わせた。101g（めん90g）・440kcal・ナトリウム1,808mg（食塩相当量4.6g×393、100gあたり436kcal・1,790mg）。179円（税込）。470ml、5分。",
         th="อุด้งคิตสึเนะของลอว์สัน เพิ่มเส้น 50% ในแคมเปญ 'โมริซุกิ!' วางขาย 24 พฤศจิกายน 2026 เพิ่มน้ำหนักเส้นเป็น 1.5 เท่า (90 กรัม) ใส่เต้าหู้ทอดซอยเยอะและน้ำซุปดาชิซ้อนรส 101 กรัม (เส้น 90 กรัม) 440 กิโลแคลอรี โซเดียม 1,808 มก. (เกลือ 4.6 กรัม×393 ต่อ 100 กรัม 436 กิโลแคลอรี 1,790 มก.) 179 เยนรวมภาษี น้ำ 470 มล. 5 นาที",
         vi="Udon kitsune của Lawson, bản tăng 50% mì trong chương trình 'Mori-sugi! Challenge' ngày 24/11/2026. Trọng lượng mì tăng lên 1,5 lần (90 g), nhiều đậu hũ chiên thái nhỏ và nước dùng dashi xếp tầng. 101 g (mì 90 g), 440 kcal, natri 1.808 mg (muối tương đương 4,6 g × 393; 100 g: 436 kcal, 1.790 mg). 179 yên đã thuế. 470 ml, 5 phút.",
         es="Udon kitsune de Lawson con un 50% más de fideos, dentro del 'Mori-sugi! Challenge' del 24 de noviembre de 2026. Peso de fideos aumentado a 1,5 veces (90 g), con abundante tofu frito en tiras y caldo dashi en capas. 101 g (90 g de fideos), 440 kcal, 1.808 mg de sodio (4,6 g de sal equivalente × 393; 436 kcal, 1.790 mg por 100 g). 179 yenes con impuestos. 470 ml, 5 minutos."),
       points=dict(ko=["로손 키츠네 우동 50% 증량, 2026-11-24·179엔", "면 중량 1.5배(90g) + 다진 유부·겹다시", "101g(면 90g) 440kcal·식염 4.6g(1,808mg)"],
                   en=["Lawson Kitsune Udon 50% more noodles, 2026-11-24, ¥179", "1.5× noodle weight (90 g) + fried tofu, layered dashi", "101 g (90 g noodles), 440 kcal, 4.6 g salt (1,808 mg)"]),
       reviews=[("유부좋아", 4, 1, "유부가 넉넉하고 면이 많아요.", "Plenty of fried tofu and lots of noodles."),
                ("국물파", 4, 1, "다시 국물이 깔끔하고 달큰해요.", "Clean, gently sweet dashi broth."),
                ("가성비", 4, 1, "179엔에 이 양이면 훌륭해요.", "This much for ¥179 is a steal.")]),

  # ---------------------------------------------------------------
  # 해외 5종
  # ---------------------------------------------------------------
  dict(id="kingcar-kavalan-whisky-beef-noodle-tw", ko="金車漢寶 噶瑪蘭威士忌紅燒牛肉麵 (대만)",
       en="King Car HanBao Kavalan Whisky Braised Beef Noodles (Taiwan)",
       brand_ko="킹카 한바오", brand_en="King Car HanBao", country="TW", cat="soup", formats=["cup"],
       poster="images/kingcar-kavalan-whisky-beef-noodle-tw.jpg", posterFrom="金車漢寶 보도자료 제품컷", tone="#9E1B1B",
       taste=dict(heat=1, salt=4, savor=5, nutty=1, sweet=2, body=5, noodle=4, arom=4),
       price=dict(bag=None, cup=99), released="2026-12-10",
       desc=dict(
         ko="대만 金車(킹카) 한바오가 2026년 12월 내놓은 카발란 위스키 홍샤오 뉴러우몐. 카발란 싱글몰트 위스키(噶瑪蘭珍選No.1)를 독립酒包로 넣어 취향대로 더할 수 있고, 우족·소고기 고형분 42g이 들어간 진한 홍샤오 국물에 7도 압연 면발을 썼다. 203g 535kcal·나트륨 2,298mg. NT$99(全聯에서 89元). 5분. 알코올 0.5% 미만.",
         en="King Car's HanBao Kavalan Whisky Braised Beef Noodles, launched in Taiwan in December 2026. A separate sachet of Kavalan Single Malt (No.1 Select) lets you add as much whisky aroma as you like, alongside a rich braised-beef broth with 42 g of beef and tendon solids and seven-pass rolled noodles. 203 g, 535 kcal, 2,298 mg sodium. NT$99 (NT$89 at PX Mart). 5 minutes. Under 0.5% alcohol.",
         zh="金车汉宝于2026年12月推出的噶玛兰威士忌红烧牛肉面。附赠噶玛兰珍选No.1单一麦芽威士忌独立酒包，可按喜好添加；浓郁红烧汤底含牛筋·牛肉固形物42克，面条经七道压延工法。203克、535千卡、钠2,298毫克。NT$99（全联特价89元）。5分钟。酒精含量低于0.5%。",
         ja="金車（キングカー）漢寶が2026年12月に台湾で発売したカバラン・ウイスキー紅焼牛肉麺。カバラン・シングルモルト（珍選No.1）の独立酒包みを好みで加えられ、牛すじ・牛肉の固形分42g入りの濃厚な紅焼スープに七道圧延の麺。203g・535kcal・ナトリウム2,298mg。NT$99（PXマート89元）。5分。アルコール0.5%未満。",
         th="บะหมี่เนื้อตุ๋นรสวิสกี้คาวาลันของคิงคาร์ ฮั่นเป่า เปิดตัวในไต้หวันธันวาคม 2026 แถมซองวิสกี้คาวาลันซิงเกิลมอลต์ (珍選 No.1) แยกให้เติมตามชอบ น้ำซุปเนื้อตุ๋นเข้มข้นมีเนื้อและเอ็น 42 กรัม เส้นผ่านการรีด 7 ขั้น 203 กรัม 535 กิโลแคลอรี โซเดียม 2,298 มก. NT$99 (PX Mart 89 เหรียญ) 5 นาที แอลกอฮอล์ต่ำกว่า 0.5%",
         vi="Mì bò kho vị whisky Kavalan của King Car HanBao, ra mắt tại Đài Loan tháng 12/2026. Kèm gói whisky Kavalan Single Malt (No.1 Select) riêng để thêm tùy thích, nước dùng bò kho đậm đà với 42 g thịt bò và gân, mì cán 7 lần. 203 g, 535 kcal, natri 2.298 mg. NT$99 (PX Mart 89 Đài tệ). 5 phút. Cồn dưới 0,5%.",
         es="Fideos de ternera estofada con whisky Kavalan de King Car HanBao, lanzados en Taiwán en diciembre de 2026. Incluye un sobre aparte de Kavalan Single Malt (No.1 Select) para añadir al gusto, con un caldo intenso de ternera estofada y 42 g de ternera y tendón, fideos laminados siete veces. 203 g, 535 kcal, 2.298 mg de sodio. NT$99 (NT$89 en PX Mart). 5 minutos. Menos de 0,5% de alcohol."),
       points=dict(ko=["金車漢寶 噶瑪蘭威士忌紅燒牛肉麵, 2026-12·NT$99", "카발란 싱글몰트 독립酒包 + 우족·소고기 42g", "203g 535kcal·나트륨 2,298mg"],
                   en=["King Car HanBao Kavalan Whisky Beef Noodles, 2026-12, NT$99", "Separate Kavalan single-malt sachet + 42 g beef and tendon", "203 g, 535 kcal, 2,298 mg sodium"]),
       reviews=[("위스키러버", 4, 1, "술 향이 은은하게 퍼져서 색달라요.", "A subtle whisky aroma makes it unusual."),
                ("대만라면", 4, 1, "고기가 큼직해서 든든해요.", "Big chunks of meat make it filling."),
                ("야식왕", 4, 1, "99元 값어치를 하는 한 그릇이에요.", "A bowl worth the NT$99.")]),

  dict(id="vedan-shuangxiangpao-scallion-beef-noodle-tw", ko="味丹 双響泡 濃厚蔥醬牛肉湯麵 (대만)",
       en="Vedan Shuangxiangpao Rich Scallion-Sauce Beef Noodle Soup (Taiwan)",
       brand_ko="웨이단", brand_en="Vedan", country="TW", cat="soup", formats=["cup"],
       poster="images/vedan-shuangxiangpao-scallion-beef-noodle-tw.jpg", posterFrom="웨이단 공식 제품컷", tone="#C8232C",
       taste=dict(heat=2, salt=4, savor=5, nutty=1, sweet=2, body=5, noodle=4, arom=4),
       price=dict(bag=None, cup=35), released="2026-10-28",
       desc=dict(
         ko="대만 웨이단(味丹)이 3년 만에 내놓은 쌍향포 신제품. 붉은 간장 '蔥醬(총장)' 향과 홍샤오 소고기 국물을 합친 진한 국물에 약간의 매운맛을 더했고, 쌍향포 특유의 '두 덩이 면(雙塊麵)'으로 양을 넉넉히 담았다. NT$35, 2026년 10월 28일 7-ELEVEN 선 출시 후 11~12월 全聯·大全聯 등으로 확대. 중량·열량·나트륨 미확인.",
         en="Vedan's first new Shuangxiangpao flavour in three years. A rich broth joining red-braised scallion sauce and beef soup with a gentle kick of heat, and the brand's signature 'two blocks of noodles' for a hearty portion. NT$35; first at 7-ELEVEN from 28 October 2026, then PX Mart and other channels in November–December. Weight, calories and sodium not confirmed.",
         zh="台湾味丹睽违三年推出的双响泡新口味。融合红烧葱酱香气与红烧牛肉汤头，带微微辣感，延续招牌“双块面”的扎实份量。NT$35，2026年10月28日7-ELEVEN抢先上市，11~12月拓展至全联、大全联等通路。重量、热量、钠未确认。",
         ja="台湾・味丹が3年ぶりに発売した双響泡の新商品。紅焼葱醤の香りと紅焼牛肉スープを合わせた濃厚スープにほのかな辛みを加え、名物の「2枚麺」で食べ応えを出した。NT$35、2026年10月28日にセブン-イレブンで先行発売され、11〜12月にPXマートなどへ拡大。内容量・カロリー・ナトリウム未確認。",
         th="รสชาติใหม่ของซวงเซี่ยงเพาจากเวดาน ไต้หวัน ในรอบ 3 ปี น้ำซุปเข้มข้นผสมซอสหอมใหญ่ตุ๋นแดงกับน้ำซุปเนื้อตุ๋น เผ็ดเล็กน้อย เส้นปั้นก้อนคู่ 2 ก้อนเอกลักษณ์ NT$35 วางขายที่ 7-ELEVEN 28 ตุลาคม 2026 แล้วขยายไป PX Mart ฯลฯ พฤศจิกายน–ธันวาคม น้ำหนัก แคลอรี โซเดียมยังไม่ยืนยัน",
         vi="Hương vị Shuangxiangpao mới sau 3 năm của Vedan (Đài Loan). Nước dùng đậm kết hợp sốt hành lá kho đỏ và nước dùng bò kho, thêm chút cay; đi kèm đặc trưng 'hai khối mì'. NT$35, bán trước tại 7-ELEVEN từ 28/10/2026, mở rộng ra PX Mart tháng 11–12. Trọng lượng, calo, natri chưa xác nhận.",
         es="Primer sabor nuevo de Shuangxiangpao de Vedan (Taiwán) en tres años. Caldo intenso que une salsa de cebolleta estofada y sopa de ternera con un leve toque picante, con los emblemáticos 'dos bloques de fideos'. NT$35; primero en 7-ELEVEN desde el 28 de octubre de 2026 y luego en PX Mart en noviembre–diciembre. Peso, calorías y sodio sin confirmar."),
       points=dict(ko=["味丹 双響泡 濃厚蔥醬牛肉湯麵, 2026-10-28·NT$35", "총장(蔥醬)×홍샤오 소고기 국물, 두 덩이 면", "중량·열량·나트륨 미확인"],
                   en=["Vedan Shuangxiangpao Scallion Beef Noodle Soup, 2026-10-28, NT$35", "Scallion sauce × braised beef broth, two noodle blocks", "Weight, calories, sodium not confirmed"]),
       reviews=[("대만편의점", 4, 2, "국물이 생각보다 진하고 매콤해요.", "The broth is richer and spicier than expected."),
                ("면두덩이", 4, 1, "양이 많아서 배불러요.", "Plenty of noodles — very filling."),
                ("총장마니아", 4, 2, "오향 파향이 확실히 나요.", "The scallion aroma really comes through.")]),

  dict(id="popmie-goreng-cabe-ijo-cup-id", ko="팝미 고렝 카베 이조 컵 (인도네시아)",
       en="Pop Mie Goreng Cabe Ijo Cup (Indonesia)",
       brand_ko="팝미", brand_en="Pop Mie", country="ID", cat="stir", formats=["cup"],
       poster="images/popmie-goreng-cabe-ijo-cup-id.jpg", posterFrom="판매처 제품컷(JavaNese Taste)", tone="#1F7A3D",
       taste=dict(heat=4, salt=4, savor=4, nutty=1, sweet=2, body=3, noodle=3, arom=4),
       price=dict(bag=None, cup=6500), released="2026-12",
       desc=dict(
         ko="인도푸드가 내놓은 팝미 컵 고렝 카베 이조. 인도미 고렝 카베 이조의 향을 팝미 컵으로 옮긴 제품으로, 청양고추(카베 이조) 소스의 매콤함과 간장·마늘 풍미가 특징이다. 75g, 3분. 고추분이 따로 들어 있어 매운 정도를 조절할 수 있다. Rp6,500(인도마렛 행사 2개 Rp9,200). 2026년 11월 BPOM 승인·12월 판매. 열량·나트륨 미확인.",
         en="Pop Mie Cup Goreng Cabe Ijo from Indofood, bringing the flavour of Indomie Goreng Cabe Ijo into a Pop Mie cup. Spicy green-chili sauce with soy and garlic notes, with a separate chili powder sachet to adjust the heat. 75 g, 3 minutes. Rp6,500 (Indomaret promo: 2 for Rp9,200). BPOM-approved November 2026, on sale December. Calories and sodium not confirmed.",
         zh="Indofood推出的Pop Mie 青辣椒炒面杯，把Indomie青辣椒炒面的风味装进Pop Mie杯中。青辣椒酱香辣，带酱油与蒜香，附独立辣椒粉可调节辣度。75克，3分钟。Rp6,500（Indomaret优惠2个Rp9,200）。2026年11月获BPOM批准，12月上市。热量、钠未确认。",
         ja="インドフードのポップミー 青唐辛子焼きそばカップ。インドミー炒め青唐辛子の味をポップミーカップに移した商品で、青唐辛子ソースの辛みとしょうゆ・にんにく風味が特徴。75g、3分。唐辛子粉が別添で辛さを調整できる。Rp6,500（インドマレット特売2個Rp9,200）。2026年11月BPOM承認・12月販売。カロリー・ナトリウム未確認。",
         th="ป๊อปมี ก๋วยเตี๋ยวผัดพริกเขียวถ้วยจากอินโดฟู้ด นำรสชาติอินโดมีผัดพริกเขียวมาใส่ถ้วยป๊อปมี ซอสพริกเขียวเผ็ดหอมซีอิ๊วและกระเทียม แถมพริกป่นแยกให้ปรับความเผ็ด 75 กรัม 3 นาที Rp6,500 (โปร Indomaret 2 ถ้วย Rp9,200) ผ่าน BPOM พฤศจิกายน 2026 วางขายธันวาคม แคลอรีและโซเดียมยังไม่ยืนยัน",
         vi="Pop Mie Goreng Cabe Ijo của Indofood, đưa hương vị Indomie Goreng Cabe Ijo vào cốc Pop Mie. Sốt ớt xanh cay nồng với hương nước tương và tỏi, kèm gói ớt bột riêng để điều chỉnh độ cay. 75 g, 3 phút. Rp6.500 (khuyến mãi Indomaret: 2 cốc Rp9.200). BPOM duyệt tháng 11/2026, bán tháng 12. Calo và natri chưa xác nhận.",
         es="Pop Mie Cup Goreng Cabe Ijo de Indofood, que lleva el sabor de Indomie Goreng Cabe Ijo a un vaso Pop Mie. Salsa de chile verde picante con notas de soja y ajo, con sobre aparte de chile en polvo para ajustar el picante. 75 g, 3 minutos. Rp6.500 (promoción Indomaret: 2 por Rp9.200). Aprobado por BPOM en noviembre de 2026, a la venta en diciembre. Calorías y sodio sin confirmar."),
       points=dict(ko=["팝미 고렝 카베 이조 컵, 2026-12·Rp6,500", "인도미 카베 이조 맛을 컵으로, 3분", "75g, 열량·나트륨 미확인"],
                   en=["Pop Mie Goreng Cabe Ijo Cup, 2026-12, Rp6,500", "Indomie Cabe Ijo flavour in a cup, 3 minutes", "75 g; calories, sodium not confirmed"]),
       reviews=[("인도네시아픽", 4, 4, "국물 없이 비벼 먹는 게 깔끔해요.", "Draining and tossing makes it clean to eat."),
                ("매운컵", 4, 4, "고추분 빼면 순한 편이에요.", "Leave out the chili powder and it's mild."),
                ("야식탐험가", 4, 3, "면이 가늘어서 금방 익어요.", "Thin noodles cook quickly.")]),

  dict(id="cj-ohya-mi-goreng-ayam-pedas-id", ko="CJ 오야! 미고랭 아얌 뻐다스 (인도네시아)",
       en="CJ Ohya! Mi Goreng Ayam Pedas (Indonesia)",
       brand_ko="CJ제일제당", brand_en="CJ CheilJedang", country="ID", cat="stir", formats=["bag"],
       poster="images/cj-ohya-mi-goreng-ayam-pedas-id.jpg", posterFrom="ASTRO 제품컷", tone="#1F6B3A",
       taste=dict(heat=4, salt=4, savor=4, nutty=2, sweet=3, body=4, noodle=4, arom=3),
       price=dict(bag=5700, cup=None), released="2026-12",
       desc=dict(
         ko="CJ푸드 인도네시아의 한국식 인스턴트 브랜드 '오야!(Ohya!)'의 볶음면 '미고랭 아얌 뻐다스(Fire Blast Chicken Noodle)'. 매콤한 닭고기 양념에 고추기름 별첨을 더한 한국식 매운 볶음면이다. 75g, 끓는 물 3분 후 비벼 먹는다. Rp5,700(정상가, ASTRO 할인 Rp4,500). 2026년 12월 출시. 열량·나트륨 미확인.",
         en="Mi Goreng Ayam Pedas (Fire Blast Chicken Noodle), a stir-fried noodle from CJ Foods Indonesia's Korean-inspired Ohya! brand. A spicy chicken seasoning with a separate chili-oil sachet for a Korean-style hot fry noodle. 75 g, boil 3 minutes and toss. Rp5,700 (regular; Rp4,500 on ASTRO sale). Launched December 2026. Calories and sodium not confirmed.",
         zh="CJ食品印尼的韩式方便面品牌“Ohya!”的炒面“Mi Goreng Ayam Pedas（火辣鸡肉）”。辛辣鸡肉调味料另附辣椒油，是韩式辣炒面。75克，沸水煮3分钟后拌食。Rp5,700（正常价，ASTRO特价Rp4,500）。2026年12月上市。热量、钠未确认。",
         ja="CJフーズ・インドネシアの韓国風インスタント麺ブランド「Ohya!」の焼きそば「ミーゴレン アヤム プダス（Fire Blast Chicken Noodle）」。辛い鶏味付けに唐辛子油を別添した韓国風の辛口焼きそば。75g、熱湯で3分煮て和える。Rp5,700（通常価格、ASTROセールRp4,500）。2026年12月発売。カロリー・ナトリウム未確認。",
         th="มีโกระเรง อายัม เปดัส (Fire Blast Chicken Noodle) บะหมี่ผัดของแบรนด์ Ohya! สไตล์เกาหลีจาก CJ Foods อินโดนีเซีย เครื่องปรุงไก่เผ็ดพร้อมน้ำมันพริกแยกซอง แบบผัดเผ็ดเกาหลี 75 กรัม ต้มน้ำเดือด 3 นาทีแล้วคลุก Rp5,700 (ปกติ, ลด ASTRO Rp4,500) เปิดตัวธันวาคม 2026 แคลอรีและโซเดียมยังไม่ยืนยัน",
         vi="Mi Goreng Ayam Pedas (Fire Blast Chicken Noodle), mì xào của thương hiệu Ohya! phong cách Hàn của CJ Foods Indonesia. Gia vị gà cay kèm gói dầu ớt riêng, kiểu mì xào cay Hàn Quốc. 75 g, luộc 3 phút rồi trộn. Rp5.700 (giá thường; giảm còn Rp4.500 tại ASTRO). Ra mắt tháng 12/2026. Calo và natri chưa xác nhận.",
         es="Mi Goreng Ayam Pedas (Fire Blast Chicken Noodle), fideos salteados de Ohya!, la marca de inspiración coreana de CJ Foods Indonesia. Condimento de pollo picante con sobre aparte de aceite de chili, al estilo coreano. 75 g, hervir 3 minutos y mezclar. Rp5.700 (normal; Rp4.500 en oferta ASTRO). Lanzado en diciembre de 2026. Calorías y sodio sin confirmar."),
       points=dict(ko=["CJ 오야! 미고랭 아얌 뻐다스, 2026-12·Rp5,700", "한국식 매운 닭고기 볶음면 + 고추기름 별첨", "75g, 열량·나트륨 미확인"],
                   en=["CJ Ohya! Mi Goreng Ayam Pedas, 2026-12, Rp5,700", "Korean-style spicy chicken fry noodle + chili oil", "75 g; calories, sodium not confirmed"]),
       reviews=[("K푸드팬", 4, 4, "불닭보다 덜 맵고 감칠맛이 있어요.", "Less hot than Buldak with a savoury edge."),
                ("인도네시아유학", 4, 4, "고추기름 향이 확실히 나요.", "The chili-oil aroma really stands out."),
                ("면치기", 4, 3, "3분이면 끝나서 간편해요.", "Done in three minutes — easy.")]),

  dict(id="weilih-supiaoxiang-coriander-radish-noodle-tw", ko="維力 素飄香 香菜蘿蔔風味麵 (대만)",
       en="Wei Lih Supiaoxiang Coriander & Radish Noodle (Taiwan)",
       brand_ko="웨이리", brand_en="Wei Lih", country="TW", cat="soup", formats=["bag"],
       poster="images/weilih-supiaoxiang-coriander-radish-noodle-tw.jpg", posterFrom="PChome 제품컷", tone="#8BA35A",
       taste=dict(heat=1, salt=3, savor=4, nutty=2, sweet=2, body=3, noodle=4, arom=5),
       price=dict(bag=None, cup=None), released="2026-11-17",
       desc=dict(
         ko="대만 웨이리 '素飄香' 라인의 신제품 香菜蘿蔔風味麵(고수·무 맛). 청량한 무 국물에 고수 실물과 후추 향을 더한 全素(비건) 인스턴트면이다. 80g×5입, 5입 NT$71(全聯·PChome 65元). 2026년 11월 17일 출시. 열량·나트륨 미확인.",
         en="The coriander-and-radish flavour from Wei Lih's Supiaoxiang line in Taiwan. A vegan instant noodle with a sweet, clean radish broth, real coriander and a peppery note. 80 g × 5 packs; NT$71 for 5 (NT$65 at PChome). Launched 17 November 2026. Calories and sodium not confirmed.",
         zh="台湾维力“素飘香”系列的香菜萝卜风味面。清甜萝卜汤底加入真实香菜与胡椒辛香的全素方便面。80克×5包装，5入NT$71（PChome 65元）。2026年11月17日上市。热量、钠未确认。",
         ja="台湾・維力「素飄香」シリーズの香菜大根風味麺。すっきり甘い大根スープに本物の香菜と胡椒の香りを加えた完全菜食（ヴィーガン）インスタント麺。80g×5袋、5袋NT$71（PChome 65元）。2026年11月17日発売。カロリー・ナトリウム未確認。",
         th="บะหมี่รสผักชีหัวไชเท้าจากไลน์ Supiaoxiang ของเวยลี่ ไต้หวัน บะหมี่กึ่งสำเร็จรูปเจ (วีแกน) น้ำซุปหัวไชเท้าหวานกลมใส ใส่ผักชีจริงและพริกไทย 80 กรัม×5 ซอง NT$71 (PChome 65 เหรียญ) เปิดตัว 17 พฤศจิกายน 2026 แคลอรีและโซเดียมยังไม่ยืนยัน",
         vi="Hương rau mùi và củ cải từ dòng Supiaoxiang của Wei Lih (Đài Loan). Mì ăn liền thuần chay với nước dùng củ cải ngọt thanh, rau mùi thật và chút tiêu. 80 g × 5 gói; NT$71/5 (PChome 65 Đài tệ). Ra mắt 17/11/2026. Calo và natri chưa xác nhận.",
         es="Sabor cilantro y rábano de la línea Supiaoxiang de Wei Lih (Taiwán). Fideos instantáneos veganos con un caldo dulce de rábano, cilantro real y un toque de pimienta. 80 g × 5; NT$71 por 5 (NT$65 en PChome). Lanzado el 17 de noviembre de 2026. Calorías y sodio sin confirmar."),
       points=dict(ko=["維力 素飄香 香菜蘿蔔風味麵, 2026-11-17·80g×5입 NT$71", "무 국물 + 고수 실물, 全素(비건)", "열량·나트륨 미확인"],
                   en=["Wei Lih Supiaoxiang Coriander & Radish Noodle, 2026-11-17, 80 g×5, NT$71", "Radish broth + real coriander, vegan", "Calories, sodium not confirmed"]),
       reviews=[("고수러버", 5, 1, "고수 향이 진해서 좋아요!", "The coriander aroma is strong in a good way."),
                ("비건생활", 4, 1, "국물이 담백하고 깔끔해요.", "Clean, light broth."),
                ("대만수입", 4, 1, "색다른 맛이라 가끔 생각나요.", "Unusual flavour I keep coming back to.")]),
]


NAMES = {
  "ottogi-jinhan-jang-kaljebi-2p": dict(zh="不倒翁 浓郁大酱刀削面疙瘩 (2人份)", ja="オットギ 濃厚ジャンカルジェビ (2人前)", th="ออตโตกิ จังคัลเจบีเข้มข้น (2 ที่)", vi="Ottogi Jang Kaljebi đậm đà (2 phần)", es="Ottogi Jang Kaljebi intenso (2 raciones)"),
  "mishi-mapssa-cup": dict(zh="The美食 匠人拉面 香辣爽口杯面", ja="Theミシク 匠人ラーメン ピリ辛爽やかカップ", th="The Mishi จังอินราเมน รสเผ็ดซ่า คัพ", vi="The Mishi Jangin Ramyun vị cay sảng khoái (cốc)", es="The Mishi Jangin Ramyun picante y refrescante (vaso)"),
  "ottogi-cupnoodle-jjasullang": dict(zh="不倒翁 杯面 炸酱面", ja="オットギ カップヌードル チャシュルレン", th="ออตโตกิ คัพนู้ดเดิล จาจัง จัสซุลแลง", vi="Ottogi Cup Noodle Jjasullang", es="Ottogi Cup Noodle Jjasullang"),
  "famima-yasai-tantanmen": dict(zh="FamilyMart 满满蔬菜汤面", ja="ファミマル 野菜たっぷりタンメン", th="ฟามิมารุ บะหมี่ต้มผักเยอะ", vi="Famimaru Mì nước rau củ đầy đặn", es="Famimaru Fideos con verduras abundantes"),
  "seven-premium-rayu-niku-soba": dict(zh="7-Premium 辣油肉荞麦面", ja="7プレミアム ラー油肉そば", th="7 พรีเมียม โซบะเนื้อราดน้ำมันพริก", vi="7-Premium Soba thịt sốt dầu ớt", es="7-Premium Soba de carne con aceite de chili"),
  "ikemori-kuro-kakumei-soba": dict(zh="池森荞麦 黑革命荞麦面", ja="池森そば 黒革命そば", th="อิเคโมริ โซบะ คุโระ คาคุเมย์ โซบะ", vi="Ikemori Soba Kuro Kakumei Soba", es="Ikemori Soba Kuro Kakumei Soba"),
  "famima-junren-kaori-shoyu-ramen": dict(zh="FamilyMart 纯连监修 香浓酱油拉面", ja="ファミマル 純連監修 香味正油ラーメン", th="ฟามิมารุ ราเมงโชยุหอม เข้มข้น (จุนเร็น)", vi="Famimaru Ramen shoyu thơm (Junren)", es="Famimaru Ramen shoyu aromático (Junren)"),
  "lawson-kitsune-udon-150": dict(zh="Lawson 油豆腐乌冬 (面量1.5倍)", ja="ローソンオリジナル きつねうどん 50%増量", th="ลอว์สัน อุด้งคิตสึเนะ (เพิ่มเส้น 50%)", vi="Lawson Udon kitsune (tăng 50% mì)", es="Lawson Udon kitsune (50% más fideos)"),
  "kingcar-kavalan-whisky-beef-noodle-tw": dict(zh="金车汉宝 噶玛兰威士忌红烧牛肉面", ja="キングカー 漢寶 カバラン ウイスキー紅焼牛肉麺", th="คิงคาร์ ฮั่นเป่า บะหมี่เนื้อตุ๋นรสวิสกี้คาวาลัน", vi="King Car HanBao Mì bò kho vị whisky Kavalan", es="King Car HanBao Fideos de ternera estofada con whisky Kavalan"),
  "vedan-shuangxiangpao-scallion-beef-noodle-tw": dict(zh="味丹 双响泡 浓厚葱酱牛肉汤面", ja="ヴェダン 双響泡 濃厚葱醤牛肉湯麺", th="เวดาน ซวงเซี่ยงเพา บะหมี่น้ำเนื้อซอสหอมใหญ่เข้มข้น", vi="Vedan Shuangxiangpao Mì nước bò sốt hành đậm đà", es="Vedan Shuangxiangpao Sopa de fideos con ternera y salsa de cebolleta"),
  "popmie-goreng-cabe-ijo-cup-id": dict(zh="Pop Mie 青辣椒炒面杯", ja="ポップミー 青唐辛子焼きそばカップ", th="ป๊อปมี ก๋วยเตี๋ยวผัดพริกเขียวถ้วย", vi="Pop Mie Mì xào ớt xanh (cốc)", es="Pop Mie Fideos salteados con chile verde (vaso)"),
  "cj-ohya-mi-goreng-ayam-pedas-id": dict(zh="CJ Ohya! 火辣鸡肉炒面", ja="CJ オヤ! ミーゴレン アヤム プダス", th="CJ โอย่า! มีโกระเรง อายัม เปดัส", vi="CJ Ohya! Mì xào gà cay", es="CJ Ohya! Fideos salteados de pollo picante"),
  "weilih-supiaoxiang-coriander-radish-noodle-tw": dict(zh="维力 素飘香 香菜萝卜风味面", ja="ウェイリ 素飄香 香菜大根風味麺", th="เวยลี่ ซูเพียวเซียง บะหมี่รสผักชีหัวไชเท้า", vi="Wei Lih Supiaoxiang Mì vị rau mùi củ cải", es="Wei Lih Supiaoxiang Fideos sabor cilantro y rábano"),
}

BRANDS = {
  "킹카 한바오": dict(zh="金车汉宝", ja="キングカー 漢寶", th="คิงคาร์ ฮั่นเป่า", vi="King Car HanBao", es="King Car HanBao"),
  "웨이단": dict(zh="味丹", ja="ヴェダン", th="เวดาน", vi="Vedan", es="Vedan"),
  "로손": dict(zh="Lawson", ja="ローソン", th="ลอว์สัน", vi="Lawson", es="Lawson"),
}

UI = {
  "pkP100Badge": dict(ko="100g당", en="per 100 g", zh="每100克", ja="100gあたり", th="ต่อ 100 กรัม", vi="Mỗi 100 g", es="Por 100 g"),
}
