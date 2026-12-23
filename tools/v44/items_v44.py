# -*- coding: utf-8 -*-
"""v44 신규 12종 데이터 (2026-12-23 확인분).

국내 1종(풀무원 로스팅 서울칼국수) + 일본 5종(에이스콕 3 · 세븐일레븐 1 · 명성 1)
+ 해외 6종(대만 통일 2 · 필리핀 럭키미 1 · 인도네시아 팝미 1 · 태국 와이와이 1 · 말레이시아 마기 1).
중량·열량·나트륨·가격·출시일은 제조사·판매처 공식 페이지와 보도로 확인된 값만 넣는다.
일본 제품 나트륨은 日 영양표시 食塩相当量(g)×393 환산(기존 버전과 같은 방식).
해외(일본 외) 제품 나트륨은 현지 라벨의 소금(g) 표기를 소금 1g=400mg 나트륨으로 환산하거나
공식 영양표의 나트륨 값을 그대로 쓴다. 확인되지 않은 값은 비운다.
"""

ITEMS = [
  # ---------------------------------------------------------------
  # 국내 1종 — 풀무원 × 서울시
  # ---------------------------------------------------------------
  dict(id="pulmuone-seoul-kalguksu", ko="로스팅 서울칼국수", en="Roasting Seoul Kalguksu",
       brand_ko="풀무원", brand_en="Pulmuone", country="KR", cat="soup", formats=["bag"],
       poster="images/pulmuone-seoul-kalguksu.jpg", posterFrom="DDP 디자인스토어 제품컷", tone="#1E3A6E",
       taste=dict(heat=1, salt=4, savor=4, nutty=2, sweet=1, body=4, noodle=4, arom=4),
       price=dict(bag=1363, cup=None), released="2026-12-15",
       desc=dict(
         ko="서울시와 풀무원이 함께 만든 세 번째 서울 브랜드 라면. 명동 닭칼국수·동대문 닭한마리·남대문·광장시장 멸치칼국수에서 착안해 닭육수와 멸치육수를 로스팅 공법으로 살리고, 튀기지 않은 넓적한 건면을 사용했다. 1개 94.5g(면 80g·분말스프 13.5g·대파건더기 1g) 330kcal·나트륨 1,620mg(100g당 1,714mg 기준). 4입 5,450원(개당 1,363원). 서울마이소울샵·DDP 디자인스토어·광화문 서울마이소울 라운지 판매.",
         en="The third Seoul-brand noodle from the city and Pulmuone, inspired by Myeongdong chicken kalguksu, Dongdaemun dakhanmari and Namdaemun/Gwangjang Market anchovy kalguksu. Roasted chicken and anchovy broths with wide, non-fried dried noodles. 94.5 g per pack (80 g noodles, 13.5 g soup powder, 1 g scallion) 330 kcal, 1,620 mg sodium (1,714 mg per 100 g). ₩5,450 for four (₩1,363 each), at Seoul My Soul Shop, DDP Design Store and the Gwanghwamun Seoul My Soul Lounge.",
         zh="首尔市与圃美多合作的第三款首尔品牌面，灵感来自明洞鸡刀削面、东大门一只鸡巷和南大门·广藏市场鳀鱼刀削面。烤制鸡汤与鳀鱼汤搭配非油炸宽干面。每袋94.5g（面80g、汤粉13.5g、葱1g）330kcal、钠1,620mg（按每100g 1,714mg计）。4袋5,450韩元（每袋1,363韩元），首尔My Soul Shop、DDP设计商店、光化门首尔My Soul Lounge有售。",
         ja="ソウル市とプルムウォンが作った3つ目のソウルブランド麺。明洞の鶏カルグクス、東大門のタッカンマリ横丁、南大門・広蔵市場の煮干しカルグクスに着想し、鶏だしと煮干しだしを焙煎製法で引き出し、揚げていない幅広の乾麺を使った。1袋94.5g（めん80g・粉末スープ13.5g・ねぎ1g）330kcal・ナトリウム1,620mg（100g当たり1,714mg換算）。4個入り5,450ウォン（1個1,363ウォン）。ソウルマイソウルショップ、DDPデザインストア、光化門ソウルマイソウルラウンジで販売。",
         th="บะหมี่แบรนด์โซลลำดับที่ 3 จากความร่วมมือระหว่างกรุงโซลกับพุลมูวอน ได้แรงบันดาลใจจากก๋วยเตี๋ยวไก่เมียงดง กัลกุกซูไก่ของซอยทงแดมุน และก๋วยเตี๋ยวปลาเล็กปลาน้อยตลาดนัมแดมุน·ควังจัง น้ำซุปไก่และปลาเล็กปลาน้อยผ่านกรรมวิธีคั่ว เส้นแห้งแบนไม่ทอด 94.5 กรัมต่อห่อ (เส้น 80 กรัม ผงซุป 13.5 กรัม ต้นหอม 1 กรัม) 330 กิโลแคลอรี โซเดียม 1,620 มก. (ต่อ 100 กรัม 1,714 มก.) 4 ห่อ 5,450 วอน (ห่อละ 1,363 วอน) ขายที่โซลมายโซลช็อป DDP ดีไซน์สโตร์ และเลานจ์โซลมายโซลที่ประตูควังฮวามุน",
         vi="Mì thương hiệu Seoul thứ ba của thành phố Seoul và Pulmuone, lấy cảm hứng từ mì gà cắt tay Myeongdong, dakhanmari Dongdaemun và mì cá cơm chợ Namdaemun·Gwangjang. Nước dùng gà và cá cơm rang, sợi mì khô bản rộng không chiên. 94,5 g mỗi gói (mì 80 g, bột súp 13,5 g, hành lá 1 g) 330 kcal, natri 1.620 mg (1.714 mg/100 g). 4 gói 5.450 won (1.363 won/gói), bán tại Seoul My Soul Shop, DDP Design Store và Seoul My Soul Lounge Gwanghwamun.",
         es="El tercer fideo de la marca Seoul, de la ciudad y Pulmuone, inspirado en el kalguksu de pollo de Myeongdong, el dakhanmari de Dongdaemun y el kalguksu de anchoa de Namdaemun·Gwangjang. Caldos de pollo y anchoa tostados con fideos secos anchos sin freír. 94,5 g por paquete (80 g de fideos, 13,5 g de sopa en polvo, 1 g de cebolleta) 330 kcal, 1.620 mg de sodio (1.714 mg/100 g). 5.450 wones los cuatro (1.363 wones cada uno), en Seoul My Soul Shop, DDP Design Store y el lounge de Gwanghwamun."),
       points=dict(ko=["서울시×풀무원 세 번째 collaboration, 서울 노포 칼국수", "닭육수+멸치육수 로스팅 공법, 튀기지 않은 넓적 건면", "94.5g 330kcal·나트륨 1,620mg, 4입 5,450원"],
                   en=["Seoul x Pulmuone collaboration, old Seoul kalguksu", "Roasted chicken and anchovy broths, wide non-fried noodles", "94.5 g, 330 kcal, 1,620 mg sodium; ₩5,450 for four"]),
       reviews=[("국물성애자", 5, 4, "닭육수에 멸치 향이 더해져 깊고 시원해요.", "Deep chicken broth with a clean anchovy finish."),
                ("라면덕후", 4, 4, "건면이 넓적해서 전문점 칼국수 느낌이 나요.", "Wide dried noodles feel like a noodle shop."),
                ("가성비헌터", 4, 4, "4입 5,450원이면 한 끼로 좋아요.", "Four for ₩5,450 makes an easy meal.")]),

  # ---------------------------------------------------------------
  # 일본 5종
  # ---------------------------------------------------------------
  dict(id="acecook-corn-shio-butter", ko="에이스콕 다테형 노미호스 이파이 콘시오버터 라멘", en="Acecook Nomihosu Ippai Corn Shio Butter Ramen",
       brand_ko="에이스콕", brand_en="Acecook", country="JP", cat="soup", formats=["cup"],
       poster="images/acecook-corn-shio-butter.jpg", posterFrom="에이스콕 공식 제품컷", tone="#F2B300",
       taste=dict(heat=1, salt=4, savor=4, nutty=3, sweet=2, body=4, noodle=3, arom=3),
       price=dict(bag=None, cup=187), released="2026-12-07",
       desc=dict(
         ko="에이스콕 '노미호스 이파이(飲み干す一杯)' 시리즈의 겨울 한정 콘시오버터 라멘. 포크 베이스에 마늘을 더한 크리미한 소금 수프에, 후입 버터형 블록으로 버터 풍미를 더하고 콘과 파를 넣었다. 60g(면 50g) 271kcal·나트륨 1,258mg(식염상당량 3.2g×393 환산). 187엔(세전), 끓는 물 290ml.",
         en="A winter-only corn shio butter ramen from Acecook's Nomihosu Ippai series. A creamy salt soup of pork and garlic, finished with a butter-style block added after steeping, with corn and scallion. 60 g (50 g noodles), 271 kcal, 1,258 mg sodium (3.2 g salt equivalent × 393). ¥187 before tax; 290 ml boiling water.",
         zh="Acecook“飲み干す一杯（喝到一滴不剩的一杯）”系列冬季限定玉米盐味黄油拉面。猪骨加蒜的奶油盐味汤底，后放黄油块增添奶香，配玉米和葱。60g（面50g）、271kcal、钠1,258mg（食盐相当量3.2g×393换算）。187日元（税前），沸水290ml。",
         ja="エースコック「飲み干す一杯」シリーズの冬季限定コーン塩バター味ラーメン。ポークベースにガーリックをきかせたクリーミーな塩スープに、後入れのバター状ブロックでバターの風味を加え、コーンとねぎ入り。60g（めん50g）・271kcal・ナトリウム1,258mg（食塩相当量3.2g×393換算）。187円（税別）、熱湯290ml。",
         th="บะหมี่รสเกลือเนยข้าวโพดรุ่นฤดูหนาวจากซีรีส์ Nomihosu Ippai ของเอสคุก น้ำซุปเกลือครีมมี่จากหมูและกระเทียม เติมบล็อกเนยหลังต้ม ใส่ข้าวโพดและต้นหอม 60 กรัม (เส้น 50 กรัม) 271 กิโลแคลอรี โซเดียม 1,258 มก. (เกลือ 3.2 กรัม × 393) 187 เยน (ก่อนภาษี) น้ำร้อน 290 มล.",
         vi="Mì vị bơ phô mai ngô phiên bản mùa đông thuộc dòng Nomihosu Ippai của Acecook. Nước dùng muối kem từ heo và tỏi, thêm khối bơ sau khi pha, kèm ngô và hành lá. 60 g (mì 50 g), 271 kcal, natri 1.258 mg (muối 3,2 g × 393). 187 yên (chưa thuế), 290 ml nước sôi.",
         es="Ramen de temporada invernal sabor mantequilla de sal con maíz de la serie Nomihosu Ippai de Acecook. Caldo de sal cremoso de cerdo y ajo, terminado con un bloque de mantequilla añadido al servir, con maíz y cebolleta. 60 g (50 g de fideos), 271 kcal, 1.258 mg de sodio (3,2 g de sal × 393). 187 yenes (sin impuestos), 290 ml de agua hirviendo."),
       points=dict(ko=["겨울 한정 후입 버터형 블록", "포크+마늘 크리미한 소금 수프, 콘·파", "60g 271kcal·나트륨 1,258mg, 187엔"],
                   en=["Winter-only butter-style block added after steeping", "Creamy pork-garlic salt soup with corn and scallion", "60 g, 271 kcal, 1,258 mg sodium; ¥187"]),
       reviews=[("국물성애자", 4, 4, "버터가 녹으면서 국물이 확 부드러워져요.", "The butter melts in and rounds out the soup."),
                ("라면덕후", 4, 4, "콘의 단맛과 소금 수프가 잘 어울려요.", "Sweet corn works nicely with the salt broth."),
                ("가성비헌터", 4, 4, "187엔이면 간식으로 딱이에요.", "At ¥187 it is a handy snack.")]),

  dict(id="acecook-asari-shoyu-butter", ko="에이스콕 다테형 노미호스 이파이 아사리다시 쇼유버터 라멘", en="Acecook Nomihosu Ippai Asari Dashi Shoyu Butter Ramen",
       brand_ko="에이스콕", brand_en="Acecook", country="JP", cat="soup", formats=["cup"],
       poster="images/acecook-asari-shoyu-butter.jpg", posterFrom="에이스콕 공식 제품컷", tone="#8B3A2E",
       taste=dict(heat=1, salt=4, savor=5, nutty=2, sweet=2, body=4, noodle=3, arom=4),
       price=dict(bag=None, cup=187), released="2026-12-07",
       desc=dict(
         ko="에이스콕 '노미호스 이파이(飲み干す一杯)' 시리즈 겨울 한정 아사리다시 쇼유버터 라멘. 치킨 베이스에 바지락(아사리) 다시를 더한 간장 수프에 후입 버터형 블록과 파·고추를 넣었다. 60g(면 50g) 266kcal·나트륨 1,454mg(식염상당량 3.7g×393 환산). 187엔(세전), 끓는 물 290ml.",
         en="The winter clam-dashi shoyu butter ramen from Acecook's Nomihosu Ippai series. A chicken-based soy soup with clam dashi, finished with a butter-style block after steeping, plus scallion and chili. 60 g (50 g noodles), 266 kcal, 1,454 mg sodium (3.7 g salt equivalent × 393). ¥187 before tax; 290 ml boiling water.",
         zh="Acecook“飲み干す一杯”系列冬季限定花蛤高汤酱油黄油拉面。鸡肉基底加入花蛤高汤的酱油汤，后放黄油块，配葱和辣椒。60g（面50g）、266kcal、钠1,454mg（食盐相当量3.7g×393换算）。187日元（税前），沸水290ml。",
         ja="エースコック「飲み干す一杯」シリーズ冬季限定のあさりだし醤油バター味ラーメン。チキンベースにあさりだしをきかせた醤油スープに、後入れのバター状ブロック、ねぎ・唐辛子入り。60g（めん50g）・266kcal・ナトリウム1,454mg（食塩相当量3.7g×393換算）。187円（税別）、熱湯290ml。",
         th="บะหมี่รสซีอิ๊วเนยน้ำซุปหอยลายรุ่นฤดูหนาวจาก Nomihosu Ippai ของเอสคุก น้ำซุปซีอิ๊วจากไก่ผสมน้ำซุปหอยลาย เติมบล็อกเนยหลังต้ม ใส่ต้นหอมและพริก 60 กรัม (เส้น 50 กรัม) 266 กิโลแคลอรี โซเดียม 1,454 มก. (เกลือ 3.7 กรัม × 393) 187 เยน (ก่อนภาษี) น้ำร้อน 290 มล.",
         vi="Mì vị bơ nước tương nước dùng nghêu mùa đông của dòng Nomihosu Ippai, Acecook. Nước súp tương từ gà với nước dùng nghêu, thêm khối bơ sau khi pha, hành lá và ớt. 60 g (mì 50 g), 266 kcal, natri 1.454 mg (muối 3,7 g × 393). 187 yên (chưa thuế), 290 ml nước sôi.",
         es="Ramen invernal de mantequilla y soja con caldo de almeja de la serie Nomihosu Ippai de Acecook. Caldo de soja base de pollo con caldo de almeja, terminado con un bloque de mantequilla, cebolleta y guindilla. 60 g (50 g de fideos), 266 kcal, 1.454 mg de sodio (3,7 g de sal × 393). 187 yenes (sin impuestos), 290 ml de agua hirviendo."),
       points=dict(ko=["겨울 한정 후입 버터형 블록", "치킨 베이스 아사리다시 간장 수프", "60g 266kcal·나트륨 1,454mg, 187엔"],
                   en=["Winter-only butter-style block added after steeping", "Chicken-based shoyu soup with clam dashi", "60 g, 266 kcal, 1,454 mg sodium; ¥187"]),
       reviews=[("국물성애자", 4, 4, "바지락 향이 은은하게 올라와요.", "A gentle clam aroma rises from the broth."),
                ("라면덕후", 4, 4, "버터와 간장 조합이 실패 없는 맛이에요.", "Butter and soy is a reliable pairing."),
                ("매운맛헌터", 3, 3, "고추가 살짝 들어가지만 거의 안 매워요.", "A hint of chili, barely hot.")]),

  dict(id="seven-premium-sendai-karamiso", ko="세븐일레븐 7프리미엄 센다이 카라미소 라멘", en="7-Eleven 7 Premium Sendai Spicy Miso Ramen",
       brand_ko="세븐일레븐", brand_en="7-Eleven", country="JP", cat="soup", formats=["cup"],
       poster="images/seven-premium-sendai-karamiso.jpg", posterFrom="세븐일레븐 공식 제품컷", tone="#D9542B",
       taste=dict(heat=3, salt=5, savor=5, nutty=2, sweet=2, body=4, noodle=3, arom=3),
       price=dict(bag=None, cup=224), released="2026-12-22",
       desc=dict(
         ko="세븐일레븐 7프리미엄의 센다이식 매운된장(카라미소) 라멘. 미소를 베이스로 포크와 야채의 감칠맛을 더하고 마늘 풍미, 두반장과 고추의 매운맛을 살렸다. 104g 446kcal·나트륨 2,240mg(식염상당량 5.7g×393 환산). 224엔(세후), 세븐일레븐 단독.",
         en="Sendai-style spicy miso ramen from 7-Eleven's 7 Premium line. Miso base with pork and vegetable savour, garlic aroma and a kick of doubanjiang and chili. 104 g, 446 kcal, 2,240 mg sodium (5.7 g salt equivalent × 393). ¥224 including tax, 7-Eleven only.",
         zh="7-Eleven 7 Premium仙台风辣味噌拉面。味噌基底加上猪骨与蔬菜鲜味、蒜香，以及豆瓣酱和辣椒的辛辣。104g、446kcal、钠2,240mg（食盐相当量5.7g×393换算）。224日元（含税），7-Eleven独家。",
         ja="セブン-イレブン「7プレミアム」の仙台風辛味噌ラーメン。味噌ベースにポークと野菜の旨み、にんにくの風味、豆板醤と唐辛子の辛みをきかせた。104g・446kcal・ナトリウム2,240mg（食塩相当量5.7g×393換算）。224円（税込）、セブン-イレブン限定。",
         th="บะหมี่มิโซะเผ็ดสไตล์เซนไดจาก 7 Premium ของเซเว่นอีเลฟเว่น มิโซะเป็นฐานเพิ่มความกลมกล่อมของหมูและผัก หอมกระเทียม และความเผ็ดจากเต้าหู้ยี้เผ็ดกับพริก 104 กรัม 446 กิโลแคลอรี โซเดียม 2,240 มก. (เกลือ 5.7 กรัม × 393) 224 เยน (รวมภาษี) เฉพาะเซเว่นอีเลฟเว่น",
         vi="Mì miso cay kiểu Sendai của dòng 7 Premium, 7-Eleven. Nền miso với vị đậm của thịt heo và rau củ, hương tỏi, độ cay từ đậu tương ớt và ớt. 104 g, 446 kcal, natri 2.240 mg (muối 5,7 g × 393). 224 yên (đã gồm thuế), độc quyền 7-Eleven.",
         es="Ramen de miso picante estilo Sendai de la línea 7 Premium de 7-Eleven. Base de miso con sabor de cerdo y verduras, aroma de ajo y toque de doubanjiang y guindilla. 104 g, 446 kcal, 2.240 mg de sodio (5,7 g de sal × 393). 224 yenes con impuestos, solo en 7-Eleven."),
       points=dict(ko=["7프리미엄 센다이식 카라미소", "미소+포크·야채 감칠맛, 마늘·두반장·고추", "104g 446kcal·나트륨 2,240mg, 224엔"],
                   en=["7 Premium Sendai-style spicy miso", "Miso with pork and vegetable savour, garlic and chili", "104 g, 446 kcal, 2,240 mg sodium; ¥224"]),
       reviews=[("매운맛헌터", 4, 4, "된장 국물에 매운맛이 깔끔하게 올라와요.", "Clean heat rising through the miso broth."),
                ("국물성애자", 4, 4, "포크 육수가 진해서 국물이 꽤 묵직해요.", "Rich pork base gives the soup real weight."),
                ("라면덕후", 4, 3, "104g이라 한 끼로 든든해요.", "At 104 g it makes a filling meal.")]),

  dict(id="myojo-ippei-chan-yakisoba", ko="명성 잇페이짱 요이세 야키소바", en="Myojo Ippei-chan Yomise no Yakisoba",
       brand_ko="명성", brand_en="Myojo", country="JP", cat="stir", formats=["cup"],
       poster="images/myojo-ippei-chan-yakisoba.jpg", posterFrom="명성식품 공식 제품컷", tone="#1B1B1F",
       taste=dict(heat=1, salt=4, savor=4, nutty=2, sweet=4, body=4, noodle=4, arom=3),
       price=dict(bag=None, cup=252), released="1995-02",
       desc=dict(
         ko="1995년 출시한 명성식품의 대표 컵 야키소바. 향긋한 '요이세(夜店) 소스'에 겨자 향이 살아 있는 겨자마요네즈를 곁들인다. 135g(면 100g) 584kcal·나트륨 1,847mg(식염상당량 4.7g×393 환산). 252엔(세전·2026-10 가격), 2025-07 리뉴얼.",
         en="Myojo's flagship cup yakisoba, launched in 1995. Fragrant 'yomise' street-stall sauce with a mustard mayo sachet. 135 g (100 g noodles), 584 kcal, 1,847 mg sodium (4.7 g salt equivalent × 393). ¥252 before tax (October 2026 price), renewed July 2025.",
         zh="明星食品1995年推出的招牌杯装炒面。香浓的“夜店酱”配带芥末香的芥末蛋黄酱。135g（面100g）、584kcal、钠1,847mg（食盐相当量4.7g×393换算）。252日元（税前，2026年10月价），2025年7月改版。",
         ja="1995年に発売した明星食品の看板カップ焼きそば。香ばしい「夜店ソース」に、からしの刺激が効いたからしマヨネーズをかけて食べる。135g（めん100g）・584kcal・ナトリウム1,847mg（食塩相当量4.7g×393換算）。252円（税別・2026年10月価格）、2025年7月リニューアル。",
         th="บะหมี่ผัดถ้วยรุ่นเรือธงของเมียวโจ ออกวางขายปี 1995 ซอสรสน้ำซอสแผงลอยยามค่ำหอม ๆ พร้อมซองมายองเนสผสมมัสตาร์ด 135 กรัม (เส้น 100 กรัม) 584 กิโลแคลอรี โซเดียม 1,847 มก. (เกลือ 4.7 กรัม × 393) 252 เยน (ก่อนภาษี ราคาเดือนตุลาคม 2026) ปรับปรุงใหม่กรกฎาคม 2025",
         vi="Mì xào cốc chủ lực của Myojo, ra mắt năm 1995. Sốt 'yomise' quầy hàng đêm thơm lừng kèm gói sốt mayonnaise mù tạt. 135 g (mì 100 g), 584 kcal, natri 1.847 mg (muối 4,7 g × 393). 252 yên (chưa thuế, giá tháng 10/2026), làm mới tháng 7/2025.",
         es="Yakisoba en vaso emblemático de Myojo, lanzado en 1995. Salsa 'yomise' de puesto callejero aromática con sobre de mayonesa a la mostaza. 135 g (100 g de fideos), 584 kcal, 1.847 mg de sodio (4,7 g de sal × 393). 252 yenes (sin impuestos, precio de octubre de 2026), renovado en julio de 2025."),
       points=dict(ko=["1995년 출시 명성 대표 컵 야키소바", "요이세 소스 + 겨자마요네즈", "135g 584kcal·나트륨 1,847mg, 252엔"],
                   en=["Myojo's classic cup yakisoba since 1995", "Yomise sauce with mustard mayo", "135 g, 584 kcal, 1,847 mg sodium; ¥252"]),
       reviews=[("라면덕후", 5, 4, "겨자마요를 넣으면 고소함이 확 살아요.", "The mustard mayo adds a big savoury lift."),
                ("국물성애자", 4, 4, "소스가 진해서 면에 착 감겨요.", "A rich sauce that clings to the noodles."),
                ("가성비헌터", 4, 4, "양이 많아서 한 끼로 배불러요.", "Generous portion — filling for a meal.")]),

  dict(id="acecook-supercup-tonkotsu", ko="에이스콕 슈퍼컵 1.5배 돈코츠 라멘", en="Acecook Super Cup 1.5x Tonkotsu Ramen",
       brand_ko="에이스콕", brand_en="Acecook", country="JP", cat="soup", formats=["cup"],
       poster="images/acecook-supercup-tonkotsu.jpg", posterFrom="에이스콕 공식 제품컷", tone="#2F7D3B",
       taste=dict(heat=2, salt=5, savor=5, nutty=3, sweet=1, body=5, noodle=4, arom=4),
       price=dict(bag=None, cup=266), released="2026-09-07",
       desc=dict(
         ko="에이스콕 '슈퍼컵 1.5배'의 돈코츠 라멘. 여러 종류의 포크 엑기스로 만든 돈코츠 수프에 후입 액상스프로 감칠맛을 더하고, 참깨·튀김옥수수·파·목이버섯을 넣었다. 111g(면 90g) 501kcal·나트륨 2,476mg(식염상당량 6.3g×393 환산). 266엔(세전), 2026-09-07 리뉴얼, 끓는 물 520ml.",
         en="Tonkotsu ramen from Acecook's Super Cup 1.5x line. A tonkotsu soup of several pork extracts, finished with a liquid soup sachet, plus sesame, fried corn, scallion and wood ear mushroom. 111 g (90 g noodles), 501 kcal, 2,476 mg sodium (6.3 g salt equivalent × 393). ¥266 before tax, renewed September 7, 2026; 520 ml boiling water.",
         zh="Acecook“Super Cup 1.5倍”豚骨拉面。用多种猪肉提取物做成的豚骨汤，后放液体汤包提味，配芝麻、炸玉米、葱和木耳。111g（面90g）、501kcal、钠2,476mg（食盐相当量6.3g×393换算）。266日元（税前），2026年9月7日改版，沸水520ml。",
         ja="エースコック「スーパーカップ1.5倍」のとんこつラーメン。複数種のポークエキスを使った豚骨スープに後入れの液体スープでコクを加え、ごま・揚げ玉・ねぎ・キクラゲ入り。111g（めん90g）・501kcal・ナトリウム2,476mg（食塩相当量6.3g×393換算）。266円（税別）、2026年9月7日リニューアル、熱湯520ml。",
         th="บะหมี่รสตงกตสึจากซูเปอร์คัพ 1.5 เท่าของเอสคุก น้ำซุปตงกตสึจากสารสกัดหมูหลายชนิด เติมซองน้ำซุปเหลว ใส่sesame ข้าวโพดทอด ต้นหอม และเห็ดหูหนู 111 กรัม (เส้น 90 กรัม) 501 กิโลแคลอรี โซเดียม 2,476 มก. (เกลือ 6.3 กรัม × 393) 266 เยน (ก่อนภาษี) ปรับปรุงใหม่ 7 กันยายน 2026 น้ำร้อน 520 มล.",
         vi="Mì tonkotsu thuộc dòng Super Cup 1.5 lần của Acecook. Nước dùng tonkotsu từ nhiều loại chiết xuất thịt heo, thêm gói nước súp lỏng, vừng, ngô chiên, hành lá và mộc nhĩ. 111 g (mì 90 g), 501 kcal, natri 2.476 mg (muối 6,3 g × 393). 266 yên (chưa thuế), làm mới 7/9/2026; 520 ml nước sôi.",
         es="Ramen tonkotsu de la línea Super Cup 1.5x de Acecook. Caldo tonkotsu de varios extractos de cerdo, terminado con un sobre de caldo líquido, con sésamo, maíz frito, cebolleta y oreja de madera. 111 g (90 g de fideos), 501 kcal, 2.476 mg de sodio (6,3 g de sal × 393). 266 yenes (sin impuestos), renovado el 7 de septiembre de 2026; 520 ml de agua hirviendo."),
       points=dict(ko=["슈퍼컵 1.5배 돈코츠", "여러 포크 엑기스 수프 + 후입 액상스프", "111g 501kcal·나트륨 2,476mg, 266엔"],
                   en=["Super Cup 1.5x tonkotsu", "Multi-pork extract soup with a liquid sachet", "111 g, 501 kcal, 2,476 mg sodium; ¥266"]),
       reviews=[("국물성애자", 5, 5, "국물이 진하고 묵직해서 든든해요.", "Deep, heavy broth that really fills you up."),
                ("라면덕후", 4, 4, "면 양이 많아서 한 끼로 충분해요.", "Plenty of noodles for a full meal."),
                ("매운맛헌터", 3, 2, "거의 안 매워요. 순한 돈코츠예요.", "Hardly spicy — a mild tonkotsu.")]),

  # ---------------------------------------------------------------
  # 해외 6종 — 대만 2 · 필리핀 1 · 인도네시아 1 · 태국 1 · 말레이시아 1
  # ---------------------------------------------------------------
  dict(id="unipresident-manhan-tsaoshao-beef", ko="통일 만한대찬 총사오 뉴러우몐", en="Uni-President Man Han Feast Scallion Beef Noodles",
       brand_ko="통일", brand_en="Uni-President", country="TW", cat="soup", formats=["bag"],
       poster="images/unipresident-manhan-tsaoshao-beef.jpg", posterFrom="판매처 제품컷(統一企業)", tone="#C98A2B",
       taste=dict(heat=2, salt=5, savor=5, nutty=3, sweet=2, body=5, noodle=4, arom=4),
       price=dict(bag=None, cup=None), released="",
       desc=dict(
         ko="대만 통일기업(統一企業)의 프리미엄 비프 누들 '만한대찬 총사오 뉴러우몐(滿漢大餐 蔥燒牛肉麵)'. 직화로 볶아낸 파 향과 사천 두반장·향신료, 진한 소고기 국물이 특징이다. 187g 572kcal·나트륨 2,132mg. 대만 단품 NT$42~55, 3입 NT$119~135.",
         en="Uni-President's premium beef noodle, Man Han Feast Scallion Beef Noodles. Flame-roasted scallion aroma with Sichuan doubanjiang and spices in a rich beef broth. 187 g, 572 kcal, 2,132 mg sodium. NT$42–55 per pack in Taiwan, NT$119–135 for three.",
         zh="台湾统一企业的顶级牛肉面“满汉大餐 葱烧牛肉面”。直火爆香的葱香搭配川味豆瓣酱与香料，牛肉汤头浓郁。187g、572kcal、钠2,132mg。台湾单包新台币42~55元，3包119~135元。",
         ja="台湾・統一企業のプレミアム牛肉麺「満漢大餐 葱焼牛肉麺」。直火で炒めた葱の香りと四川豆板醤・香辛料、濃厚な牛肉スープが特徴。187g・572kcal・ナトリウム2,132mg。台湾で1袋42〜55台湾ドル、3袋119〜135台湾ドル。",
         th="บะหมี่เนื้อพรีเมียม 'หม่านฮั่นต้าชาน ชงซาวนิวโร่วเมี่ยน' ของยูนิเพรสซิเดนท์ไต้หวัน หอมต้นหอมคั่วไฟแรง ผสมเต้าหู้ยี้เผ็ดเสฉวนและเครื่องเทศ น้ำซุปเนื้อเข้มข้น 187 กรัม 572 กิโลแคลอรี โซเดียม 2,132 มก. ไต้หวันซองละ 42–55 ดอลลาร์ไต้หวัน 3 ซอง 119–135",
         vi="Mì bò cao cấp Man Han Feast vị hành phi thịt bò của Uni-President Đài Loan. Hương hành xào lửa lớn cùng đậu tương ớt Tứ Xuyên và gia vị trong nước dùng thịt bò đậm đà. 187 g, 572 kcal, natri 2.132 mg. Đài Loan 42–55 Đài tệ/gói, 119–135 Đài tệ cho 3 gói.",
         es="Fideos premium de res Man Han Feast sabor cebolleta de Uni-President Taiwán. Aroma de cebolleta tostada con doubanjiang de Sichuan y especias en un caldo de res intenso. 187 g, 572 kcal, 2.132 mg de sodio. NT$42–55 por paquete en Taiwán, NT$119–135 por tres."),
       points=dict(ko=["대만 통일기업 프리미엄 비프 누들", "직화 파 향 + 사천 두반장 소고기 국물", "187g 572kcal·나트륨 2,132mg"],
                   en=["Uni-President premium beef noodles", "Roasted scallion with Sichuan chili bean paste", "187 g, 572 kcal, 2,132 mg sodium"]),
       reviews=[("국물성애자", 5, 5, "소고기 국물이 정말 진하고 향이 깊어요.", "A deeply savoury beef broth."),
                ("매운맛헌터", 3, 3, "매운맛은 약하고 파 향이 먼저 와요.", "Mild heat, with scallion up front."),
                ("라면덕후", 4, 4, "면에 국물이 잘 배고 건더기도 푸짐해요.", "The noodles drink up the broth and the toppings are generous.")]),

  dict(id="unipresident-laotan-suancai-beef", ko="통일 라오탄 수안차이 뉴러우몐", en="Uni-President Laotan Suancai Beef Noodles",
       brand_ko="통일", brand_en="Uni-President", country="CN", cat="soup", formats=["bag"],
       poster="images/unipresident-laotan-suancai-beef.jpg", posterFrom="판매처 제품컷", tone="#6C3A9C",
       taste=dict(heat=3, salt=5, savor=5, nutty=1, sweet=2, body=4, noodle=3, arom=4),
       price=dict(bag=None, cup=None), released="",
       desc=dict(
         ko="중국 통일기업의 인기 비프 누들 '라오탄 수안차이 뉴러우몐(老坛酸菜牛肉面)'. 항아리에 절인 채소(수안차이)의 새콤한 맛과 매콤한 소고기 국물이 어울린다. 119g 514kcal·나트륨 2,490mg(100g당 432kcal·소금 5.23g 기준 환산). 중국 5입 10.9~17위안, 桶 120g 4.5~4.9위안.",
         en="Uni-President China's popular beef noodle, Laotan Suancai Beef Noodles. Tangy jar-pickled mustard greens with a spicy beef broth. 119 g, 514 kcal, 2,490 mg sodium (432 kcal and 5.23 g salt per 100 g converted). In China 5 bags CNY 10.9–17; 120 g bowl CNY 4.5–4.9.",
         zh="统一企业的热门牛肉面“老坛酸菜牛肉面”。坛腌酸菜的酸爽与香辣牛肉汤相融。119g、514kcal、钠2,490mg（按每100g 432kcal、盐5.23g换算）。中国5袋装10.9~17元，桶装120g 4.5~4.9元。",
         ja="統一企業の人気牛肉麺「老壇酸菜牛肉面」。壺漬け酸菜の酸味とピリ辛の牛肉スープが合わさる。119g・514kcal・ナトリウム2,490mg（100g当たり432kcal・塩5.23gから換算）。中国で5袋10.9〜17元、桶120g 4.5〜4.9元。",
         th="บะหมี่เนื้อยอดนิยม 'เหลากถานสุยช่ายนิวโร่วเมี่ยน' ของยูนิเพรสซิเดนท์จีน รสเปรี้ยวของผักดองในไหเข้ากับน้ำซุปเนื้อเผ็ด 119 กรัม 514 กิโลแคลอรี โซเดียม 2,490 มก. (คำนวณจาก 432 กิโลแคลอรีและเกลือ 5.23 กรัมต่อ 100 กรัม) จีน 5 ซอง 10.9–17 หยวน ถ้วย 120 กรัม 4.5–4.9 หยวน",
         vi="Mì bò nổi tiếng Laotan Suancai của Uni-President Trung Quốc. Vị chua của cải muối ủ hũ hòa với nước dùng thịt bò cay. 119 g, 514 kcal, natri 2.490 mg (quy đổi từ 432 kcal và 5,23 g muối/100 g). Trung Quốc 5 gói 10,9–17 tệ; tô 120 g 4,5–4,9 tệ.",
         es="Fideos de res populares Laotan Suancai de Uni-President China. Verduras encurtidas en olla con un toque ácido y caldo de res picante. 119 g, 514 kcal, 2.490 mg de sodio (convertido de 432 kcal y 5,23 g de sal por 100 g). En China 5 bolsas CNY 10,9–17; tazón de 120 g CNY 4,5–4,9."),
       points=dict(ko=["중국 통일기업 인기 비프 누들", "항아리 절임 수안차이 새콤함 + 매콤 소고기 국물", "119g 514kcal·나트륨 2,490mg"],
                   en=["Popular Uni-President China beef noodles", "Jar-pickled mustard greens with spicy beef broth", "119 g, 514 kcal, 2,490 mg sodium"]),
       reviews=[("중국라면팬", 5, 4, "산초처럼 새콤한 채소가 국물을 깔끔하게 살려요.", "The tangy pickles keep the broth clean and bright."),
                ("매운맛헌터", 4, 4, "매콤함이 적당히 올라와요.", "A comfortable level of heat."),
                ("라면덕후", 4, 4, "면이 굵고 쫄깃해서 국물과 잘 맞아요.", "Thick, chewy noodles match the broth well.")]),

  dict(id="luckyme-pancit-canton-chilimansi", ko="럭키미 팬싯 칸톤 칠리만시", en="Lucky Me! Pancit Canton Chilimansi",
       brand_ko="럭키미", brand_en="Lucky Me!", country="PH", cat="stir", formats=["bag"],
       poster="images/luckyme-pancit-canton-chilimansi.jpg", posterFrom="럭키미 공식 제품컷", tone="#1E7A45",
       taste=dict(heat=2, salt=4, savor=4, nutty=2, sweet=3, body=3, noodle=4, arom=4),
       price=dict(bag=None, cup=None), released="",
       desc=dict(
         ko="필리핀 럭키미의 볶음면 '팬싯 칸톤' 칠리만시(매운 고추+칼라만시) 맛. 매콤한 고추와 필리핀 라임 칼라만시의 새콤함이 함께 도는 간장 소스에 면을 비벼 먹는다. 80g 361kcal·나트륨 1,069mg. 필리핀 SM마켓 ₱14.75.",
         en="The chili-and-calamansi flavour of Lucky Me!'s stir-fried Pancit Canton. Soy sauce with a spicy chili kick and the sour tang of Philippine calamansi lime. 80 g, 361 kcal, 1,069 mg sodium. ₱14.75 at SM Markets in the Philippines.",
         zh="菲律宾Lucky Me!炒面Pancit Canton的辣椒酸橘（辣椒+菲律宾酸橘）口味。辣味辣椒与菲律宾酸橘的酸味融入酱油酱汁。80g、361kcal、钠1,069mg。菲律宾SM Markets ₱14.75。",
         ja="フィリピン・ラッキーミーの焼きそば「パンシット・カントン」チリマンシ味。唐辛子の辛みとフィリピン産カラマンシー（小さな柑橘）の酸味が効いた醤油ソース。80g・361kcal・ナトリウム1,069mg。フィリピンSMマーケットで14.75ペソ。",
         th="บะหมี่ผัด Pancit Canton รสชิลีมันซี (พริกเผ็ด + มะนาวคาลามันซี) ของลักกี้มี ฟิลิปปินส์ ซอสซีอิ๊วผสมความเผ็ดของพริกและความเปรี้ยวของมะนาวคาลามันซี 80 กรัม 361 กิโลแคลอรี โซเดียม 1,069 มก. ฟิลิปปินส์ SM Markets 14.75 เปโซ",
         vi="Mì xào Pancit Canton vị ớt chanh calamansi của Lucky Me! Philippines. Nước sốt tương với độ cay của ớt và vị chua chanh calamansi Philippines. 80 g, 361 kcal, natri 1.069 mg. ₱14,75 tại SM Markets Philippines.",
         es="Sabor chile y calamansi de los fideos salteados Pancit Canton de Lucky Me! de Filipinas. Salsa de soja con guindilla picante y la acidez de la lima calamansi filipina. 80 g, 361 kcal, 1.069 mg de sodio. ₱14,75 en SM Markets, Filipinas."),
       points=dict(ko=["필리핀 국민 볶음면 칠리만시 맛", "매운 고추 + 칼라만시 라임의 새콤함", "80g 361kcal·나트륨 1,069mg, ₱14.75"],
                   en=["The Philippines' favourite stir-fried noodle, chili-calamansi", "Spicy chili with sour calamansi lime", "80 g, 361 kcal, 1,069 mg sodium; ₱14.75"]),
       reviews=[("라면덕후", 4, 4, "새콤매콤해서 계속 젓가락이 가요.", "Tangy and spicy — keeps you going back."),
                ("매운맛헌터", 3, 4, "매운맛은 은근하지만 라임 향이 좋아요.", "Mild heat with a lovely lime aroma."),
                ("가성비헌터", 5, 5, "필리핀에서는 15페소면 간식으로 최고예요.", "At ₱15 it is the best snack value.")]),

  dict(id="popmie-ayam-bawang", ko="팝미 라사 아얌 바왕", en="Pop Mie Rasa Ayam Bawang",
       brand_ko="팝미", brand_en="Pop Mie", country="ID", cat="soup", formats=["cup"],
       poster="images/popmie-ayam-bawang.jpg", posterFrom="판매처 제품컷(BPTama)", tone="#E43D8C",
       taste=dict(heat=1, salt=4, savor=4, nutty=2, sweet=2, body=3, noodle=3, arom=3),
       price=dict(bag=None, cup=None), released="",
       desc=dict(
         ko="인도네시아 팝미의 컵라면 '라사 아얌 바왕'(마늘 닭고기 맛). 닭고기와 구운 마늘 풍미의 국물에 면이 굵고 쫄깃하다. 75g 330kcal·나트륨 1,320mg. 인도네시아 편의점·마트 Rp 4,390~5,500.",
         en="Pop Mie's cup noodle from Indonesia, Rasa Ayam Bawang (garlic chicken). A chicken and roasted garlic broth with thick, springy noodles. 75 g, 330 kcal, 1,320 mg sodium. Rp 4,390–5,500 at Indonesian convenience stores and supermarkets.",
         zh="印尼Pop Mie杯面“Rasa Ayam Bawang（蒜香鸡肉味）”。鸡肉与烤蒜风味的汤底搭配粗而弹的面条。75g、330kcal、钠1,320mg。印尼便利店·超市Rp 4,390~5,500。",
         ja="インドネシア・Pop Mieのカップ麺「ラサ アヤム バワン（にんにく鶏味）」。鶏と焼きにんにく風味のスープに太めで弾力のある麺。75g・330kcal・ナトリウム1,320mg。インドネシアのコンビニ・スーパーでRp 4,390〜5,500。",
         th="บะหมี่ถ้วย Pop Mie ของอินโดนีเซีย รสอายัมบาวัง (ไก่กระเทียม) น้ำซุปไก่และกระเทียมย่าง เส้นหนาเหนียวนุ่ม 75 กรัม 330 กิโลแคลอรี โซเดียม 1,320 มก. ร้านสะดวกซื้อ·ซูเปอร์มาร์เก็ตอินโดนีเซีย Rp 4,390–5,500",
         vi="Mì cốc Pop Mie của Indonesia vị Ayam Bawang (gà tỏi). Nước dùng gà và tỏi nướng với sợi mì dày dai. 75 g, 330 kcal, natri 1.320 mg. Cửa hàng tiện lợi·siêu thị Indonesia Rp 4.390–5.500.",
         es="Fideos en vaso Pop Mie de Indonesia, sabor Ayam Bawang (pollo ajo). Caldo de pollo y ajo asado con fideos gruesos y tiernos. 75 g, 330 kcal, 1.320 mg de sodio. Rp 4.390–5.500 en tiendas de conveniencia y supermercados de Indonesia."),
       points=dict(ko=["인도네시아 팝미 컵라면", "마늘 닭고기 국물 + 굵고 쫄깃한 면", "75g 330kcal·나트륨 1,320mg, Rp 4,390~"],
                   en=["Indonesian Pop Mie cup noodle", "Garlic chicken broth with thick springy noodles", "75 g, 330 kcal, 1,320 mg sodium; Rp 4,390+"]),
       reviews=[("국물성애자", 4, 3, "마늘 향이 은은하고 국물이 부드러워요.", "Gentle garlic aroma and a soft broth."),
                ("라면덕후", 4, 4, "면이 굵어서 씹는 맛이 있어요.", "Thick noodles with good chew."),
                ("가성비헌터", 4, 4, "5,000루피아 안팎이면 부담 없어요.", "Around Rp 5,000 is an easy buy.")]),

  dict(id="waiwai-tom-yum-shrimp", ko="와이와이 톰얌 쉬림프", en="Wai Wai Tom Yum Shrimp",
       brand_ko="와이와이", brand_en="Wai Wai", country="TH", cat="soup", formats=["bag"],
       poster="images/waiwai-tom-yum-shrimp.jpg", posterFrom="판매처 제품컷(Asian Food Lovers)", tone="#E14B1D",
       taste=dict(heat=4, salt=5, savor=4, nutty=1, sweet=2, body=3, noodle=3, arom=4),
       price=dict(bag=None, cup=None), released="",
       desc=dict(
         ko="태국 와이와이의 인기 봉지면 '톰얌 쉬림프'. 매콤·새콤한 똠얌 수프에 새우 풍미를 입혔고, 끓는 물에 3분이면 된다. 60g 288kcal·나트륨 1,800mg(소금 7.5g/100g 기준 환산). 호주 Woolworths A$0.85, 유럽 €0.57(개당).",
         en="Thailand's popular Wai Wai bag noodle, Tom Yum Shrimp. Hot and sour tom yum soup with shrimp flavour, ready in three minutes. 60 g, 288 kcal, 1,800 mg sodium (7.5 g salt per 100 g converted). A$0.85 at Woolworths Australia, €0.57 each in Europe.",
         zh="泰国Wai Wai人气袋装面“冬阴功虾味”。酸辣冬阴功汤带虾风味，沸水3分钟即可。60g、288kcal、钠1,800mg（按每100g盐7.5g换算）。澳洲Woolworths A$0.85，欧洲€0.57。",
         ja="タイのWai Wai人気袋麺「トムヤムシュリンプ」。辛くて酸っぱいトムヤムスープにエビ風味、熱湯3分。60g・288kcal・ナトリウム1,800mg（100g当たり塩7.5gから換算）。オーストラリアWoolworthsでA$0.85、欧州で1個€0.57。",
         th="บะหมี่ซองยอดนิยมของไวไว ประเทศไทย รสต้มยำกุ้ง ซุปต้มยำเปรี้ยวเผ็ดกลิ่นรสกุ้ง ใช้เวลา 3 นาที 60 กรัม 288 กิโลแคลอรี โซเดียม 1,800 มก. (换算จากเกลือ 7.5 กรัมต่อ 100 กรัม) ออสเตรเลีย Woolworths A$0.85 ยุโรป €0.57 ต่อซอง",
         vi="Mì gói Wai Wai nổi tiếng của Thái Lan, vị Tom Yum tôm. Nước dùng tom yum chua cay hương tôm, chỉ cần 3 phút. 60 g, 288 kcal, natri 1.800 mg (quy đổi từ 7,5 g muối/100 g). Úc Woolworths A$0,85, châu Âu €0,57/gói.",
         es="Fideos en bolsa Wai Wai de Tailandia, sabor Tom Yum Shrimp. Caldo tom yum agripicante con sabor a gamba, listo en tres minutos. 60 g, 288 kcal, 1.800 mg de sodio (convertido de 7,5 g de sal por 100 g). A$0,85 en Woolworths Australia, €0,57 cada uno en Europa."),
       points=dict(ko=["태국 와이와이 인기 봉지면", "매콤·새콤 똠얌 수프 + 새우 풍미", "60g 288kcal·나트륨 1,800mg, A$0.85"],
                   en=["Thailand's popular Wai Wai bag noodle", "Hot-and-sour tom yum soup with shrimp flavour", "60 g, 288 kcal, 1,800 mg sodium; A$0.85"]),
       reviews=[("매운맛헌터", 4, 4, "새콤한 똠얌 향이 확 올라와요.", "Bold, tangy tom yum aroma."),
                ("국물성애자", 4, 4, "국물이 짭짤 새콤해서 중독적이에요.", "Salty-sour broth that keeps you sipping."),
                ("라면덕후", 3, 3, "면은 얇고 금방 익어요.", "Thin noodles that cook in no time.")]),

  dict(id="maggi-kari", ko="마기 까리", en="Maggi Kari",
       brand_ko="마기", brand_en="Maggi", country="MY", cat="soup", formats=["bag"],
       poster="images/maggi-kari.jpg", posterFrom="판매처 제품컷(Lotus's)", tone="#E11B22",
       taste=dict(heat=2, salt=4, savor=4, nutty=2, sweet=2, body=4, noodle=3, arom=4),
       price=dict(bag=None, cup=None), released="",
       desc=dict(
         ko="말레이시아 국민 커리 라면 '마기 까리(2-Minute Kari)'. 12가지 향신료와 고추를 천천히 볶아낸 커리 수프가 진하고 향긋하다. 79g 343kcal·나트륨 1,254mg. 말레이시아 5입 RM4.59~4.99(개당 약 RM0.92~1.00).",
         en="Malaysia's everyday curry noodle, Maggi Kari (2-Minute Kari). A rich, fragrant curry soup slow-cooked with a dozen spices and chili. 79 g, 343 kcal, 1,254 mg sodium. RM4.59–4.99 for five in Malaysia (about RM0.92–1.00 each).",
         zh="马来西亚国民咖喱面“美极咖喱（Maggi Kari）”。用12种香料和辣椒慢炒出的浓郁香浓咖喱汤。79g、343kcal、钠1,254mg。马来西亚5袋装RM4.59~4.99（每袋约RM0.92~1.00）。",
         ja="マレーシアの国民的カレー麺「マギー カリー（2-Minute Kari）」。12種の香辛料と唐辛子をじっくり炒めた濃厚で香り豊かなカレースープ。79g・343kcal・ナトリウム1,254mg。マレーシアで5袋RM4.59〜4.99（1袋約RM0.92〜1.00）。",
         th="บะหมี่กะหรี่ยอดนิยมของมาเลเซีย 'มากี กะรี (2-Minute Kari)' น้ำซุปแกงกะหรี่เข้มข้นหอมเครื่องเทศ 12 ชนิดและพริกคั่วช้า ๆ 79 กรัม 343 กิโลแคลอรี โซเดียม 1,254 มก. มาเลเซีย 5 ซอง RM4.59–4.99 (ซองละประมาณ RM0.92–1.00)",
         vi="Mì cà ri quốc dân của Malaysia, Maggi Kari (2-Minute Kari). Nước dùng cà ri đậm đà thơm lừng rim chậm với 12 loại gia vị và ớt. 79 g, 343 kcal, natri 1.254 mg. Malaysia 5 gói RM4,59–4,99 (khoảng RM0,92–1,00/gói).",
         es="Los fideos al curry de cada día en Malasia, Maggi Kari (2-Minute Kari). Caldo de curry intenso y aromático cocinado lentamente con una docena de especias y guindilla. 79 g, 343 kcal, 1.254 mg de sodio. RM4,59–4,99 los cinco en Malasia (unos RM0,92–1,00 cada uno)."),
       points=dict(ko=["말레이시아 국민 커리 라면", "12가지 향신료·고추를 볶아낸 진한 커리 수프", "79g 343kcal·나트륨 1,254mg, RM4.59/5입"],
                   en=["Malaysia's everyday curry noodle", "Rich curry soup with a dozen spices and chili", "79 g, 343 kcal, 1,254 mg sodium; RM4.59 for five"]),
       reviews=[("국물성애자", 5, 4, "커리 향이 진하고 국물이 꽤 묵직해요.", "Deep curry aroma and a substantial broth."),
                ("매운맛헌터", 3, 3, "매운맛은 약하고 커리 맛이 중심이에요.", "Mild heat with curry leading."),
                ("가성비헌터", 5, 5, "개당 1링깃 안팎이면 가성비 최고예요.", "Around RM1 a pack is great value.")]),
]

# 신규 라면 이름 5개 언어 (zh·ja·th·vi·es) — app.js name.ko/en과 별개로 i18n.names에 들어간다.
NAMES = {
  "pulmuone-seoul-kalguksu": dict(zh="烘焙首尔刀削面", ja="ロースティング ソウルカルグクス", th="บะหมี่กัลกุกซูโซลย่าง", vi="Mì gà cắt tay Seoul nướng", es="Kalguksu Seoul Rostizado"),
  "acecook-corn-shio-butter": dict(zh="Acecook 竖杯 一饮而尽 玉米盐味黄油拉面", ja="エースコック タテ型 飲み干す一杯 コーン塩バター味ラーメン", th="เอซคุก แนวตั้ง โนมิโฮสึ อิปปาย บะหมี่รสเกลือเนยข้าวโพด", vi="Acecook Nomihosu Ippai Mì Bơ Muối Ngô", es="Acecook Nomihosu Ippai Ramen de Sal y Mantequilla con Maíz"),
  "acecook-asari-shoyu-butter": dict(zh="Acecook 竖杯 一饮而尽 花蛤高汤酱油黄油拉面", ja="エースコック タテ型 飲み干す一杯 あさりだし醤油バター味ラーメン", th="เอซคุก แนวตั้ง โนมิโฮสึ อิปปาย บะหมี่รสซีอิ๊วเนยน้ำซุปหอยลาย", vi="Acecook Nomihosu Ippai Mì Bơ Nước Tương Nước Dùng Nghêu", es="Acecook Nomihosu Ippai Ramen de Soja y Mantequilla con Caldo de Almeja"),
  "seven-premium-sendai-karamiso": dict(zh="7-Eleven 7 Premium 仙台风辣味噌拉面", ja="セブン-イレブン 7プレミアム 仙台辛味噌ラーメン", th="เซเว่นอีเลฟเว่น 7 พรีเมียม บะหมี่มิโซะเผ็ดเซนได", vi="7-Eleven 7 Premium Mì Miso Cay Kiểu Sendai", es="7-Eleven 7 Premium Ramen de Miso Picante de Sendai"),
  "myojo-ippei-chan-yakisoba": dict(zh="明星 一平酱夜店炒面", ja="明星 一平ちゃん夜店の焼そば", th="เมียวโจ อิปเปจัง ยากิโซบะแผงลอยยามค่ำ", vi="Myojo Ippei-chan Yakisoba Quầy Đêm", es="Myojo Ippei-chan Yakisoba de Puesto Nocturno"),
  "acecook-supercup-tonkotsu": dict(zh="Acecook Super Cup 1.5倍 豚骨拉面", ja="エースコック スーパーカップ1.5倍 とんこつラーメン", th="เอซคุก ซูเปอร์คัพ 1.5 เท่า บะหมี่ตงกตสึ", vi="Acecook Super Cup 1.5x Mì Tonkotsu", es="Acecook Super Cup 1.5x Ramen Tonkotsu"),
  "unipresident-manhan-tsaoshao-beef": dict(zh="统一 满汉大餐 葱烧牛肉面", ja="統一 満漢大餐 葱焼牛肉麺", th="ยูนิเพรสซิเดนท์ หม่านฮั่นต้าชาน บะหมี่เนื้อต้นหอม", vi="Uni-President Man Han Feast Mì Bò Hành Phi", es="Uni-President Man Han Feast Fideos de Res con Cebolleta"),
  "unipresident-laotan-suancai-beef": dict(zh="统一 老坛酸菜牛肉面", ja="統一 老壇酸菜牛肉面", th="ยูนิเพรสซิเดนท์ เหลากถานสุยช่าย บะหมี่เนื้อผักดอง", vi="Uni-President Laotan Suancai Mì Bò Cải Chua", es="Uni-President Laotan Suancai Fideos de Res con Verduras Encurtidas"),
  "luckyme-pancit-canton-chilimansi": dict(zh="Lucky Me! Pancit Canton 辣椒酸橘味", ja="ラッキーミー パンシット・カントン チリマンシ味", th="ลักกี้มี แปนซิต แคนตอน รสชิลีมันซี", vi="Lucky Me! Pancit Canton Vị Ớt Calamansi", es="Lucky Me! Pancit Canton Sabor Chile y Calamansi"),
  "popmie-ayam-bawang": dict(zh="Pop Mie 蒜香鸡肉味", ja="ポップミー ラサ アヤム バワン（にんにく鶏味）", th="ป๊อปมี รสอายัมบาวัง", vi="Pop Mie Vị Gà Tỏi", es="Pop Mie Sabor Pollo Ajo"),
  "waiwai-tom-yum-shrimp": dict(zh="Wai Wai 冬阴功虾味", ja="Wai Wai トムヤムシュリンプ", th="ไวไว รสต้มยำกุ้ง", vi="Wai Wai Vị Tom Yum Tôm", es="Wai Wai Sabor Tom Yum de Gamba"),
  "maggi-kari": dict(zh="美极咖喱味", ja="マギー カリー", th="มากี กะรี", vi="Maggi Cà Ri", es="Maggi Kari"),
}

# 신규 제조사 4곳 (i18n.brands에 추가)
BRANDS = {
  "통일":   dict(zh="统一", ja="統一", th="ยูนิเพรสซิเดนท์", vi="Uni-President", es="Uni-President"),
  "팝미":   dict(zh="Pop Mie", ja="ポップミー", th="ป๊อปมี", vi="Pop Mie", es="Pop Mie"),
  "와이와이": dict(zh="Wai Wai", ja="Wai Wai", th="ไวไว", vi="Wai Wai", es="Wai Wai"),
  "마기":   dict(zh="美极", ja="マギー", th="มากี", vi="Maggi", es="Maggi"),
}

# v44 빠른 컬렉션 UI 5개 언어 (ko·en은 app.js S에 있음)
UI = {
  "qcLbl":        dict(zh="快捷合集", ja="クイックコレクション", th="คอลเลกชันด่วน", vi="Bộ sưu tập nhanh", es="Colecciones rápidas"),
  "qcNew":        dict(zh="2026新品", ja="2026新作", th="ใหม่ปี 2026", vi="Hàng mới 2026", es="Novedades 2026"),
  "qcLight":      dict(zh="轻食一碗", ja="軽めの一杯", th="มื้อเบา ๆ", vi="Nhẹ bụng", es="Comida ligera"),
  "qcLowNa":      dict(zh="低钠", ja="低塩分", th="โซเดียมต่ำ", vi="Ít natri", es="Bajo en sodio"),
  "qcValue":      dict(zh="1,000韩元以下", ja="1,000ウォン以下", th="ไม่เกิน 1,000 วอน", vi="Dưới 1.000 won", es="Menos de ₩1.000"),
  "qcHot":        dict(zh="超辣", ja="激辛", th="เผ็ดจัด", vi="Rất cay", es="Muy picante"),
  "qcMicro":      dict(zh="微波炉", ja="電子レンジ", th="ไมโครเวฟ", vi="Lò vi sóng", es="Microondas"),
  "qcImport":     dict(zh="进口·海外", ja="輸入・海外", th="นำเข้า·ต่างประเทศ", vi="Nhập khẩu·nước ngoài", es="Importados"),
  "qcApplied":    dict(zh="快捷合集：{name}", ja="クイックコレクション：{name}", th="คอลเลกชันด่วน: {name}", vi="Bộ sưu tập nhanh: {name}", es="Colección rápida: {name}"),
  "qcHint":       dict(zh="一键只看这一主题的拉面", ja="ワンタップでこのテーマのラーメンだけ表示", th="แตะครั้งเดียวดูเฉพาะบะหมี่ธีมนี้", vi="Chạm một lần để chỉ xem mì của chủ đề này", es="Un toque para ver solo los ramen de este tema"),
}
