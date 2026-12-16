# -*- coding: utf-8 -*-
"""v30 신규 9종을 app.js / i18n.js / supabase/seed.sql 에 동시에 넣는다.
값은 2026-12-17 확인분(에누리 상품정보·제조사 공식몰·세븐일레븐/이마트24 고시·판매처 가격)만 쓴다.
확인되지 않은 나트륨은 설명에 넣지 않아 NUTRI 에서 비운다.
"""
import io, json

WEB = "."

ITEMS = [
  dict(id="ottogi-jin-akyak-cup", ko="진라면 약간매운맛 용기면", en="Jin Ramyun Slightly Spicy Big Cup",
       brand_ko="오뚜기", brand_en="Ottogi", cat="soup", formats=["cup"],
       poster="images/ottogi-jin-akyak-cup.jpg", posterFrom="오뚜기몰 제품컷", tone="#1B4E9B",
       taste=dict(heat=3, salt=4, savor=4, nutty=2, sweet=2, body=4, noodle=3, arom=3),
       price=dict(bag=None, cup=1300), released="2026-06-03",
       desc=dict(
         ko="2025년 봉지면으로 나온 진라면 약간매운맛을 2026년 6월 3일 큰컵 규격으로 낸 제품. 매운맛과 순한맛 사이의 적당한 얼큰함에 진한 소고기 맛을 살렸다. 110g 495kcal·나트륨 1,550mg. 편의점 1,400원, 오뚜기몰 1,380원, 롯데마트 1,300원.",
         en="The bag version of Jin Ramyun Slightly Spicy from 2025 became this big cup on 3 June 2026. The heat sits between Jin's mild and hot, over a deep beef base. 110 g, 495 kcal, 1,550 mg sodium. ₩1,400 at convenience stores, ₩1,380 on Ottogi Mall, ₩1,300 at Lotte Mart.",
         zh="2025年以袋面上市的眞拉面微辣，2026年6月3日推出大杯规格。辣度介于原味与辣味之间，突出浓郁的牛肉味。110g、495kcal、钠1,550mg。便利店1,400韩元，不倒翁商城1,380韩元，乐天玛特1,300韩元。",
         ja="2025年に袋麺で登場したジンラーメン少し辛いの大カップ版（2026年6月3日）。辛口とマイルドの中間の辛さに、濃い牛肉の旨み。110g・495kcal・ナトリウム1,550mg。コンビニ1,400ウォン、オットギモール1,380ウォン、ロッテマート1,300ウォン。",
         th="จินรามยอนเผ็ดน้อยแบบซองออกปี 2025 ต่อยอดเป็นถ้วยใหญ่เมื่อ 3 มิถุนายน 2026 ความเผ็ดอยู่ระหว่างรสอ่อนกับรสเผ็ด พร้อมรสเนื้อวัวเข้มข้น 110 กรัม 495 กิโลแคลอรี โซเดียม 1,550 มก. ร้านสะดวกซื้อ 1,400 วอน ออตโตกิมอลล์ 1,380 วอน ล็อตเตมาร์ท 1,300 วอน",
         vi="Bản gói Jin Ramyun hơi cay (2025) lên cốc lớn ngày 3/6/2026. Độ cay nằm giữa vị dịu và cay, nền thịt bò đậm. 110 g, 495 kcal, natri 1.550 mg. Cửa hàng tiện lợi 1.400 won, Ottogi Mall 1.380 won, Lotte Mart 1.300 won.",
         es="La versión en sobre de Jin Ramyun poco picante (2025) pasó a vaso grande el 3 de junio de 2026. El picante queda entre el suave y el fuerte, sobre una base de res profunda. 110 g, 495 kcal, 1.550 mg de sodio. 1.400 wones en tiendas, 1.380 en Ottogi Mall y 1.300 en Lotte Mart."),
       points=dict(ko=["매운맛·순한맛 사이의 적당한 얼큰함", "진한 소고기 국물에 110g 큰컵", "110g 495kcal·나트륨 1,550mg, 1,300원부터"],
                   en=["Heat between Jin's mild and hot", "Deep beef broth in a 110 g big cup", "110 g, 495 kcal, 1,550 mg sodium; from ₩1,300"]),
       reviews=[("진라면덕후", 5, 2, "봉지 약매보다 국물이 진해요. 큰컵이라 양도 충분해요.", "Deeper broth than the bag version, and the big cup is filling."),
                ("점심러", 4, 2, "1,400원에 이 정도면 회사 점심으로 최고예요.", "At ₩1,400 this is a great office lunch."),
                ("매운맛연구소", 3, 2, "약간매운맛이라기엔 꽤 얼큰해요. 순한맛 파는 분은 주의.", "Plenty hot for 'slightly spicy' — mild fans be careful.")]),
  dict(id="nongshim-shin-cup", ko="신라면컵", en="Shin Ramyun Cup",
       brand_ko="농심", brand_en="Nongshim", cat="soup", formats=["cup"],
       poster="images/nongshim-shin-cup.jpg", posterFrom="에누리 제품컷", tone="#C8202C",
       taste=dict(heat=3, salt=4, savor=4, nutty=2, sweet=2, body=3, noodle=3, arom=3),
       price=dict(bag=None, cup=955), released=None,
       desc=dict(
         ko="신라면을 작은 컵에 담은 클래식 소컵. 굵고 매끄러운 면발과 매콤하고 깔끔한 국물이 그대로다. 65g 300kcal·나트륨 1,290mg. 12개 11,460원(개당 955원).",
         en="The classic small cup of Shin Ramyun: thick, smooth noodles and the same clean, peppery broth. 65 g, 300 kcal, 1,290 mg sodium. ₩11,460 for twelve (₩955 each).",
         zh="把辛拉面装进小杯的经典版本。粗而滑的面条与香辣清爽的汤头原样保留。65g、300kcal、钠1,290mg。12个11,460韩元（每个955韩元）。",
         ja="辛ラーメンを小カップにした定番。太くつるりとした麺と、辛くすっきりしたスープはそのまま。65g・300kcal・ナトリウム1,290mg。12個11,460ウォン（1個955ウォン）。",
         th="ชินรามยอนถ้วยเล็กแบบคลาสสิก เส้นหนาเนียนและน้ำซุปเผ็ดสะอาดเหมือนเดิม 65 กรัม 300 กิโลแคลอรี โซเดียม 1,290 มก. 12 ถ้วย 11,460 วอน (ถ้วยละ 955 วอน)",
         vi="Shin Ramyun cốc nhỏ kinh điển: sợi mì dày mịn và nước dùng cay trong đúng vị gốc. 65 g, 300 kcal, natri 1.290 mg. 12 cốc 11.460 won (955 won/cốc).",
         es="El vaso pequeño clásico de Shin Ramyun: fideo grueso y suave con el mismo caldo limpio y picante. 65 g, 300 kcal, 1.290 mg de sodio. 11.460 wones por doce (955 cada uno)."),
       points=dict(ko=["신라면 그대로의 소컵", "65g 300kcal·나트륨 1,290mg", "12개 11,460원(개당 955원)"],
                   en=["The original Shin Ramyun in a small cup", "65 g, 300 kcal, 1,290 mg sodium", "₩11,460 for twelve (₩955 each)"]),
       reviews=[("소컵파", 5, 3, "한 끼론 부족하지만 간식으로는 딱이에요.", "Not a full meal, but a perfect snack."),
                ("캠퍼", 4, 3, "짐 적게 들고 갈 때 좋아요. 국물이 진해요.", "Great for a light pack; the broth is deep."),
                ("가성비헌터", 4, 3, "개당 955원이면 납득이에요.", "₩955 a cup is fair.")]),
  dict(id="ottogi-jin-sunhan-cup", ko="진라면컵 순한맛", en="Jin Ramyun Mild Cup",
       brand_ko="오뚜기", brand_en="Ottogi", cat="soup", formats=["cup"],
       poster="images/ottogi-jin-sunhan-cup.jpg", posterFrom="에누리 제품컷", tone="#1F5FA8",
       taste=dict(heat=2, salt=4, savor=3, nutty=2, sweet=2, body=3, noodle=3, arom=2),
       price=dict(bag=None, cup=633), released=None,
       desc=dict(
         ko="진라면 순한맛을 작은 컵으로 낸 제품. 고추의 매운 기운을 낮추고 진한 소고기 국물을 살려 매운 것을 잘 못 먹는 사람도 부담 없이 먹는다. 65g 280kcal·나트륨 1,170mg. 15개 9,490원(개당 633원).",
         en="Jin Ramyun Mild in a small cup: the chili is toned down and the beef broth kept deep, so it suits people who avoid heat. 65 g, 280 kcal, 1,170 mg sodium. ₩9,490 for fifteen (₩633 each).",
         zh="眞拉面温和味的小杯版。降低辣椒的辣度、保留浓郁牛肉汤，怕辣的人也能轻松吃。65g、280kcal、钠1,170mg。15个9,490韩元（每个633韩元）。",
         ja="ジンラーメンまろやかの小カップ。唐辛子の辛さを抑え、濃い牛肉スープを残したので辛いものが苦手でも食べやすい。65g・280kcal・ナトリウム1,170mg。15個9,490ウォン（1個633ウォン）。",
         th="จินรามยอนรสอ่อนถ้วยเล็ก ลดความเผ็ดของพริกแต่คงน้ำซุปเนื้อวัวเข้มข้น กินง่ายแม้ไม่ชอบเผ็ด 65 กรัม 280 กิโลแคลอรี โซเดียม 1,170 มก. 15 ถ้วย 9,490 วอน (ถ้วยละ 633 วอน)",
         vi="Jin Ramyun vị dịu cốc nhỏ: giảm độ cay, giữ nước dùng bò đậm nên hợp cả người ăn nhẹ. 65 g, 280 kcal, natri 1.170 mg. 15 cốc 9.490 won (633 won/cốc).",
         es="Jin Ramyun suave en vaso pequeño: menos picante y con caldo de res profundo, apto para quien evita el picante. 65 g, 280 kcal, 1.170 mg de sodio. 9.490 wones por quince (633 cada uno)."),
       points=dict(ko=["매운맛을 낮춘 순한 소컵", "65g 280kcal·나트륨 1,170mg", "15개 9,490원(개당 633원)"],
                   en=["Mild, small and easy", "65 g, 280 kcal, 1,170 mg sodium", "₩9,490 for fifteen (₩633 each)"]),
       reviews=[("순한맛러버", 5, 2, "아이 간식으로 좋아요. 국물이 부드러워요.", "Good for kids — a soft, gentle broth."),
                ("야근러", 4, 2, "밤에 하나 먹기 딱 좋은 양이에요.", "Just the right size for a late-night bite."),
                ("매운맛연구소", 3, 2, "순한맛이라 국물이 조금 심심해요. 후추를 뿌렸어요.", "Mild means a plainer broth — I add pepper.")]),
  dict(id="samyang-matitneun-small", ko="맛있는라면 작은컵", en="Matitneun Ramyun Small Cup",
       brand_ko="삼양", brand_en="Samyang", cat="soup", formats=["cup"],
       poster="images/samyang-matitneun-small.jpg", posterFrom="에누리 제품컷", tone="#D8402F",
       taste=dict(heat=3, salt=4, savor=4, nutty=2, sweet=2, body=3, noodle=3, arom=3),
       price=dict(bag=None, cup=880), released=None,
       desc=dict(
         ko="매운 고추 베이스에 육개장 양념과 콩나물 엑기스를 더한 삼양 맛있는라면의 작은 컵. 국물이 칼칼하고 건더기가 알차다. 65g 285kcal·나트륨 1,210mg. 단품 880원.",
         en="Samyang's Matitneun Ramyun in a small cup: a hot chili base with yukgaejang seasoning and bean-sprout extract. Sharp broth with a generous garnish. 65 g, 285 kcal, 1,210 mg sodium. ₩880 a cup.",
         zh="三养美味拉面的小杯版，辣椒底味加部队汤式调味与豆芽浓缩汁。汤头香辣、配料实在。65g、285kcal、钠1,210mg。单价880韩元。",
         ja="サムヤンおいしいラーメンの小カップ。唐辛子ベースにユッケジャン調味とモヤシエキス。辛く香ばしいスープに具も多め。65g・285kcal・ナトリウム1,210mg。1個880ウォン。",
         th="มัทอิดนึนรามยอนถ้วยเล็กของซัมยาง ฐานพริกเผ็ดกับเครื่องยุกคาเจียงและสารสกัดถั่วงอก น้ำซุปเผ็ดหอม เครื่องแน่น 65 กรัม 285 กิโลแคลอรี โซเดียม 1,210 มก. ถ้วยละ 880 วอน",
         vi="Matitneun Ramyun cốc nhỏ của Samyang: nền ớt cay với gia vị yukgaejang và chiết xuất giá đỗ. Nước dùng cay thơm, topping đầy. 65 g, 285 kcal, natri 1.210 mg. 880 won/cốc.",
         es="Matitneun Ramyun de Samyang en vaso pequeño: base de chile picante con condimento yukgaejang y extracto de brote de soja. Caldo vivo y bien guarnecido. 65 g, 285 kcal, 1.210 mg de sodio. 880 wones."),
       points=dict(ko=["고추·육개장 양념의 칼칼한 국물", "65g 285kcal·나트륨 1,210mg", "단품 880원"],
                   en=["Chili and yukgaejang seasoning", "65 g, 285 kcal, 1,210 mg sodium", "₩880 a cup"]),
       reviews=[("삼양팬", 5, 2, "작은데도 국물이 진해요. 삼양 특유의 향이 좋아요.", "Small but the broth is deep, with that Samyang aroma."),
                ("매운맛연구소", 4, 2, "칼칼한데 부담 없어요. 880원이면 자주 사요.", "Sharp but easy; at ₩880 I buy often."),
                ("소컵파", 3, 2, "면이 얇아서 금방 불어요.", "Thin noodle softens quickly.")]),
  dict(id="nongshim-shin-red-big", ko="신라면 더 레드 큰사발면", en="Shin Ramyun The Red Big Bowl",
       brand_ko="농심", brand_en="Nongshim", cat="soup", formats=["cup"],
       poster="images/nongshim-shin-red-big.jpg", posterFrom="농심몰 제품컷", tone="#B3161F",
       taste=dict(heat=5, salt=4, savor=4, nutty=2, sweet=2, body=4, noodle=4, arom=4),
       price=dict(bag=None, cup=1540), released="2023-12-01",
       desc=dict(
         ko="2023년 12월 신라면의 매운맛을 한 단계 끌어올린 신라면 더 레드의 큰사발면. 고추기름 풍미가 강하고 국물이 칼칼하다. 117g 520kcal·나트륨 1,680mg. 롯데마트 1,540원, 이마트 에브리데이 1,580원, 농심몰 1,870원.",
         en="The big bowl of Shin Ramyun The Red, the hotter Shin that arrived in December 2023. Strong chili-oil aroma and a sharp broth. 117 g, 520 kcal, 1,680 mg sodium. ₩1,540 at Lotte Mart, ₩1,580 at Emart Everyday, ₩1,870 on Nongshim Mall.",
         zh="2023年12月将辛拉面辣度再提高一档的辛拉面 The Red 大碗。辣椒油香气浓、汤头辛辣。117g、520kcal、钠1,680mg。乐天玛特1,540韩元，易买得Everyday1,580韩元，农心商城1,870韩元。",
         ja="2023年12月に辛さを一段上げた辛ラーメン ザ・レッドの大どんぶり。唐辛子油の香りが強く、スープは鋭く辛い。117g・520kcal・ナトリウム1,680mg。ロッテマート1,540ウォン、イーマートエブリデイ1,580ウォン、農心モール1,870ウォン。",
         th="ชามใหญ่ของชินรามยอน เดอะเรด ที่เพิ่มความเผ็ดอีกขั้นเมื่อธันวาคม 2023 กลิ่นน้ำมันพริกแรง น้ำซุปเผ็ดคม 117 กรัม 520 กิโลแคลอรี โซเดียม 1,680 มก. ล็อตเตมาร์ท 1,540 วอน อีมาร์ทเอฟวรี่เดย์ 1,580 วอน นงชิมมอลล์ 1,870 วอน",
         vi="Tô lớn Shin Ramyun The Red — bản cay hơn ra tháng 12/2023. Mùi dầu ớt mạnh, nước dùng cay sắc. 117 g, 520 kcal, natri 1.680 mg. Lotte Mart 1.540 won, Emart Everyday 1.580 won, Nongshim Mall 1.870 won.",
         es="El cuenco grande de Shin Ramyun The Red, la versión más picante de diciembre de 2023. Aroma fuerte a aceite de chile y caldo vivo. 117 g, 520 kcal, 1.680 mg de sodio. 1.540 wones en Lotte Mart, 1.580 en Emart Everyday y 1.870 en Nongshim Mall."),
       points=dict(ko=["고추기름 풍미를 강화한 더 레드", "117g 520kcal·나트륨 1,680mg", "롯데마트 1,540원"],
                   en=["Chili oil turned up", "117 g, 520 kcal, 1,680 mg sodium", "₩1,540 at Lotte Mart"]),
       reviews=[("매운맛연구소", 5, 3, "신라면보다 확실히 매워요. 국물이 칼칼해요.", "Clearly hotter than Shin, with a sharp broth."),
                ("대식가", 4, 3, "117g이라 양이 넉넉해요. 1,540원 값은 해요.", "117 g fills you up; worth ₩1,540."),
                ("국물파", 3, 3, "나트륨 1,680mg이라 국물은 절반만 마셔요.", "1,680 mg of sodium, so I drink half the broth.")]),
  dict(id="harim-mazesoba", ko="하림 마제소바라면", en="Harim Mazesoba Ramyun",
       brand_ko="하림", brand_en="Harim", cat="stir", formats=["bag"],
       poster=None, posterFrom=None, tone="#3B3A38",
       taste=dict(heat=2, salt=4, savor=5, nutty=3, sweet=3, body=4, noodle=4, arom=4),
       price=dict(bag=1245, cup=None), released="2025-11-14",
       desc=dict(
         ko="하림이 홈플러스와 함께 2025년 11월 홈플러스 단독으로 낸 일본식 마제소바 라면. 볶은 양파와 마늘을 더한 특제 간장 소스에 가쓰오부시·새우·참치·다시마를 넣어 감칠맛을 냈고, 파와 구운 김 후레이크를 따로 붙였다. 118g 510kcal·나트륨 1,410mg. 4입 4,980원(봉당 1,245원).",
         en="Harim's Japanese-style mazesoba, a Homeplus exclusive from November 2025. A soy sauce built with roasted onion and garlic gets katsuobushi, shrimp, tuna and kelp for depth, with scallion and toasted seaweed sprinkled at the end. 118 g, 510 kcal, 1,410 mg sodium. ₩4,980 for four (₩1,245 each).",
         zh="哈林与Homeplus合作、2025年11月Homeplus独家推出的日式拌面。酱油酱汁加炒洋葱与大蒜，再放柴鱼、虾、金枪鱼、海带提鲜，另附葱与烤海苔碎。118g、510kcal、钠1,410mg。4包4,980韩元（每包1,245韩元）。",
         ja="ハリムがホームプラスと組み、2025年11月にホームプラス限定で出した和風まぜそば。炒め玉ねぎとニンニクを加えた特製醤油だれに鰹節・エビ・マグロ・昆布で旨みを重ね、ネギと焼き海苔のふりかけを別添。118g・510kcal・ナトリウム1,410mg。4袋4,980ウォン（1袋1,245ウォン）。",
         th="มาเซโซบะญี่ปุ่นของฮาริม ออกเฉพาะโฮมพลัสเมื่อพฤศจิกายน 2025 ซอสโชยุผัดหอมหัวใหญ่กับกระเทียม เติมคัตสึโอะบุชิ กุ้ง ทูน่า และสาหร่ายคอมบุให้กลมกล่อม พร้อมต้นหอมและสาหร่ายย่าง 118 กรัม 510 กิโลแคลอรี โซเดียม 1,410 มก. 4 ซอง 4,980 วอน (ซองละ 1,245 วอน)",
         vi="Mazesoba kiểu Nhật của Harim, độc quyền Homeplus từ 11/2025. Sốt xì dầu với hành tây rang và tỏi, thêm cá bào, tôm, cá ngừ, tảo bẹ cho vị sâu, rắc hành lá và rong biển nướng. 118 g, 510 kcal, natri 1.410 mg. 4 gói 4.980 won (1.245 won/gói).",
         es="Mazesoba japonés de Harim, exclusivo de Homeplus desde noviembre de 2025. Salsa de soja con cebolla asada y ajo, más katsuobushi, gamba, atún y alga kombu, con cebolleta y alga tostada al final. 118 g, 510 kcal, 1.410 mg de sodio. 4.980 wones por cuatro (1.245 cada uno)."),
       points=dict(ko=["볶은 양파·마늘을 더한 특제 간장 소스", "가쓰오부시·새우·참치·다시마의 감칠맛", "118g 510kcal·나트륨 1,410mg, 봉당 1,245원"],
                   en=["Soy sauce with roasted onion and garlic", "Katsuobushi, shrimp, tuna and kelp", "118 g, 510 kcal, 1,410 mg sodium; ₩1,245 a pack"]),
       reviews=[("일식러버", 5, 1, "가쓰오 향이 진해요. 계란 노른자 넣으니 전문점 맛이에요.", "Deep katsuobushi aroma — an egg yolk makes it restaurant-like."),
                ("비빔면러", 4, 1, "국물 없이 비비니 깔끔해요. 파 고명이 좋아요.", "No broth, clean finish, and the scallion garnish works."),
                ("매운맛연구소", 3, 1, "살짝 매콤한 정도예요. 매운 걸 기대하면 심심해요.", "Only mildly spicy — don't expect heat.")]),
  dict(id="seven-takamatsu-udon", ko="정호영 다카마쓰 우동", en="Jeong Hoyoung Takamatsu Udon",
       brand_ko="세븐일레븐", brand_en="7-Eleven", cat="soup", formats=["cup"],
       poster="images/seven-takamatsu-udon.jpg", posterFrom="에누리 제품컷", tone="#2B2B2B",
       taste=dict(heat=1, salt=3, savor=4, nutty=2, sweet=1, body=4, noodle=5, arom=3),
       price=dict(bag=None, cup=2200), released="2026-03-19",
       desc=dict(
         ko="세븐일레븐이 정호영 셰프·오뚜기·진에어와 함께 2026년 3월 내놓은 프리미엄 컵우동. 사누키식 두툼한 우동면에 가쓰오와 멸치로 낸 맑은 국물을 담았다. 100g 430kcal·나트륨 1,670mg. 세븐일레븐 2,200원.",
         en="A premium cup udon 7-Eleven launched in March 2026 with chef Jeong Hoyoung, Ottogi and Jin Air. Thick sanuki-style udon in a clear katsuobushi and anchovy broth. 100 g, 430 kcal, 1,670 mg sodium. ₩2,200 at 7-Eleven.",
         zh="7-ELEVEN与郑浩英厨师、不倒翁、真航空于2026年3月推出的高级杯乌冬。讃岐式粗乌冬配柴鱼与鳀鱼清汤。100g、430kcal、钠1,670mg。7-ELEVEN 2,200韩元。",
         ja="セブン-イレブンがチョン・ホヨンシェフ、オットギ、ジンエアーと2026年3月に発売したプレミアムカップうどん。讃岐式の太いうどんに鰹と煮干しの澄んだだし。100g・430kcal・ナトリウム1,670mg。2,200ウォン。",
         th="อุด้งถ้วยพรีเมียมที่เซเว่น-อีเลฟเว่นออกเมื่อมีนาคม 2026 ร่วมกับเชฟช็องโฮยอง ออตโตกิ และจินแอร์ อุด้งซานุกิเส้นหนาในน้ำซุปคัตสึโอะและปลาไส้ตันใส 100 กรัม 430 กิโลแคลอรี โซเดียม 1,670 มก. 2,200 วอน",
         vi="Udon cốc cao cấp 7-Eleven ra tháng 3/2026 cùng đầu bếp Jeong Hoyoung, Ottogi và Jin Air. Udon sanuki sợi dày trong nước dùng cá bào và cá cơm trong. 100 g, 430 kcal, natri 1.670 mg. 2.200 won.",
         es="Udon en vaso premium que 7-Eleven lanzó en marzo de 2026 con el chef Jeong Hoyoung, Ottogi y Jin Air. Udon sanuki grueso en caldo claro de katsuobushi y anchoa. 100 g, 430 kcal, 1.670 mg de sodio. 2.200 wones."),
       points=dict(ko=["사누키식 두툼한 우동면", "가쓰오·멸치의 맑은 국물", "100g 430kcal·나트륨 1,670mg, 2,200원"],
                   en=["Thick sanuki udon", "Clear katsuobushi and anchovy broth", "100 g, 430 kcal, 1,670 mg sodium; ₩2,200"]),
       reviews=[("우동러버", 5, 2, "면이 진짜 쫄깃해요. 편의점 우동 중 최고예요.", "Properly chewy — the best convenience-store udon."),
                ("해장러", 4, 2, "국물이 맑고 담백해요. 다음 날 아침에 좋아요.", "Clean, light broth — good the morning after."),
                ("가성비헌터", 3, 2, "2,200원은 조금 비싸요. 2+1 할 때 사요.", "₩2,200 is steep; I wait for 2+1.")]),
  dict(id="seven-gyodong-jjamppong", ko="정통강릉 교동짬뽕", en="Jeongtong Gangneung Gyodong Jjamppong",
       brand_ko="세븐일레븐", brand_en="7-Eleven", cat="soup", formats=["cup"],
       poster=None, posterFrom=None, tone="#B02A20",
       taste=dict(heat=3, salt=4, savor=5, nutty=2, sweet=2, body=4, noodle=4, arom=4),
       price=dict(bag=None, cup=2000), released="2026-10-12",
       desc=dict(
         ko="2014년부터 13년 가까이 팔린 세븐일레븐 강릉 교동반점 짬뽕 컵라면을 2026년 10월 12일 리뉴얼한 제품. 국물 베이스를 진하게, 면발을 두툼하게 바꾸고 후추의 얼큰함을 살렸다. 105g 430kcal. 세븐일레븐 2,000원. 나트륨은 포장에 1일 기준치의 90%로만 적혀 있어 mg 값을 비웠다.",
         en="A 2026 renewal of 7-Eleven's Gangneung Gyodangban jjamppong cup, on sale since 2014: a deeper broth base, a thicker noodle and a peppery sting. 105 g, 430 kcal. ₩2,000 at 7-Eleven. Sodium is printed only as 90% of the daily value, so the mg figure is left blank.",
         zh="把2014年起卖了近13年的7-ELEVEN江陵校洞炒码面杯面于2026年10月12日翻新的产品。汤底更浓、面条更粗，突出胡椒的辛辣。105g、430kcal。7-ELEVEN 2,000韩元。钠只标为每日参考值的90%，故未填mg数值。",
         ja="2014年から13年近く売られてきたセブン-イレブンの江陵校洞チャンポンカップを2026年10月12日に刷新。スープを濃く、麺を太くし、胡椒の辛さを強調。105g・430kcal。2,000ウォン。ナトリウムは1日基準値の90%表示のみのためmg値は空欄。",
         th="จัมปงถ้วยคังนึงคโยดงของเซเว่น-อีเลฟเว่นที่ขายมาเกือบ 13 ปีตั้งแต่ 2014 ได้รับการปรับใหม่ 12 ตุลาคม 2026 น้ำซุปเข้มขึ้น เส้นหนาขึ้น เติมความเผ็ดของพริกไทย 105 กรัม 430 กิโลแคลอรี 2,000 วอน โซเดียมระบุเพียง 90% ของเกณฑ์ต่อวัน จึงเว้นค่า มก.",
         vi="Bản làm mới 12/10/2026 của jjamppong cốc Gangneung Gyodong (bán từ 2014): nước dùng đậm hơn, sợi mì dày hơn, thêm vị tiêu cay. 105 g, 430 kcal. 2.000 won. Natri chỉ ghi 90% giá trị hằng ngày nên để trống mg.",
         es="Renovación de octubre de 2026 del jjamppong en vaso Gangneung Gyodong de 7-Eleven (en venta desde 2014): caldo más profundo, fideo más grueso y un toque de pimienta. 105 g, 430 kcal. 2.000 wones. El sodio solo figura como 90% del valor diario, así que los mg quedan en blanco."),
       points=dict(ko=["국물을 진하게 바꾼 2026 리뉴얼", "두툼해진 면과 후추의 얼큰함", "105g 430kcal, 세븐일레븐 2,000원"],
                   en=["A deeper broth in the 2026 renewal", "Thicker noodle and peppery heat", "105 g, 430 kcal; ₩2,000 at 7-Eleven"]),
       reviews=[("짬뽕러버", 4, 2, "국물이 예전보다 진해졌어요. 면도 쫄깃해요.", "Deeper than before, and the noodle has more bite."),
                ("편의점단골", 4, 2, "2,000원에 2+1 하면 좋아요. 후추 향이 살아 있어요.", "Good on 2+1; the pepper really comes through."),
                ("불맛러", 3, 2, "교동반점 특유의 불맛을 기대하면 조금 순해요.", "If you want that wok char, it feels mild.")]),
  dict(id="emart24-yellow-seafood-noodle", ko="옐로우 해물멸치맛 쌀국수", en="Yellow Seafood Anchovy Rice Noodle",
       brand_ko="이마트24", brand_en="Emart24", cat="soup", formats=["cup"],
       poster=None, posterFrom=None, tone="#E0A21A",
       taste=dict(heat=1, salt=4, savor=4, nutty=2, sweet=1, body=3, noodle=3, arom=3),
       price=dict(bag=None, cup=1800), released=None,
       desc=dict(
         ko="이마트24의 가성비 PB '옐로우'에서 나온 해물멸치맛 쌀국수 큰컵(제조 백제). 멸치와 해물로 낸 맑은 국물에 쌀국수 면을 담아 가볍게 먹기 좋다. 98g 355kcal. 이마트24 1,800원. 나트륨은 공개된 표기가 없어 비웠다.",
         en="A big cup of seafood-and-anchovy rice noodles from Emart24's value own brand Yellow (made by Baekje). A clear anchovy and seafood broth over rice noodles — a light bowl. 98 g, 355 kcal. ₩1,800 at Emart24. No sodium figure is published, so it is left blank.",
         zh="易买得24性价比自有品牌Yellow的海鲜鳀鱼味米线大杯（百济制造）。鳀鱼与海鲜清汤配米线，吃起来清爽。98g、355kcal。易买得24 1,800韩元。钠无公开标示，故留空。",
         ja="イーマート24のコスパPB「イエロー」の海鮮煮干し味フォー大カップ（ペクジェ製造）。煮干しと海鮮の澄んだスープにライスヌードル。軽く食べたいときに。98g・355kcal。1,800ウォン。ナトリウムは公開表示がないため空欄。",
         th="ก๋วยเตี๋ยวเส้นข้าวถ้วยใหญ่รสอันโชวี่ทะเลจากแบรนด์Yellowของอีมาร์ท24 (ผลิตโดยแพ็กเจ) น้ำซุปอันโชวี่และ seafood ใสกับเส้นข้าว กินเบา ๆ 98 กรัม 355 กิโลแคลอรี 1,800 วอน ไม่มีประกาศค่าโซเดียมจึงเว้นไว้",
         vi="Phở cốc lớn vị hải sản cá cơm của nhãn Yellow (Emart24, Baekje sản xuất). Nước dùng cá cơm và hải sản trong với bánh phở — nhẹ bụng. 98 g, 355 kcal. 1.800 won. Không công bố natri nên để trống.",
         es="Vaso grande de fideos de arroz sabor marisco y anchoa de la marca económica Yellow de Emart24 (fabricado por Baekje). Caldo claro de anchoa y marisco con fideos de arroz, ligero. 98 g, 355 kcal. 1.800 wones. Sin dato de sodio publicado."),
       points=dict(ko=["멸치·해물로 낸 맑은 국물", "98g 355kcal의 가벼운 큰컵", "이마트24 1,800원"],
                   en=["Clear anchovy and seafood broth", "A light 98 g, 355 kcal big cup", "₩1,800 at Emart24"]),
       reviews=[("쌀국수러버", 4, 2, "국물이 담백해요. 숙주 넣으면 더 좋아요.", "Clean broth — better with bean sprouts."),
                ("다이어터", 4, 2, "355kcal라 밤에도 부담 없어요.", "355 kcal makes it an easy late-night bowl."),
                ("면러버", 3, 2, "쌀국수라 면이 부드러워요. 쫄깃한 맛은 없어요.", "Rice noodles are soft, not chewy.")]),
]

NAMES = {
  "ottogi-jin-akyak-cup": ("真拉面 微辣 大杯", "ジンラーメン 少し辛い 大カップ", "จินรามยอน เผ็ดน้อย ถ้วยใหญ่", "Jin Ramyun hơi cay cốc lớn", "Jin Ramyun poco picante vaso grande"),
  "nongshim-shin-cup": ("辛拉面 小杯", "辛ラーメン 小カップ", "ชินรามยอน ถ้วยเล็ก", "Shin Ramyun cốc nhỏ", "Shin Ramyun vaso pequeño"),
  "ottogi-jin-sunhan-cup": ("真拉面杯 温和味", "ジンラーメン まろやか 小カップ", "จินรามยอน ถ้วยรสอ่อน", "Jin Ramyun cốc vị dịu", "Jin Ramyun vaso suave"),
  "samyang-matitneun-small": ("美味拉面 小杯", "おいしいラーメン 小カップ", "มัทอิดนึนรามยอน ถ้วยเล็ก", "Matitneun Ramyun cốc nhỏ", "Matitneun Ramyun vaso pequeño"),
  "nongshim-shin-red-big": ("辛拉面 The Red 大碗", "辛ラーメン ザ・レッド 大どんぶり", "ชินรามยอน เดอะเรด ชามใหญ่", "Shin Ramyun The Red tô lớn", "Shin Ramyun The Red cuenco grande"),
  "harim-mazesoba": ("Harim 日式拌面", "ハリム まぜそばラーメン", "ฮาริม มาเซโซบะ", "Harim mazesoba", "Harim mazesoba"),
  "seven-takamatsu-udon": ("郑浩英 高松乌冬", "チョン・ホヨン 高松うどん", "ช็องโฮยอง อุด้งทาคามัตสึ", "Jeong Hoyoung udon Takamatsu", "Jeong Hoyoung udon Takamatsu"),
  "seven-gyodong-jjamppong": ("正统江陵 校洞炒码面", "正統江陵 校洞チャンポン", "คังนึง คโยดง จัมปง", "Gangneung Gyodong jjamppong", "Gangneung Gyodong jjamppong"),
  "emart24-yellow-seafood-noodle": ("Yellow 海鲜鳀鱼味米线", "イエロー 海鮮煮干し味フォー", "เยลโล่ ก๋วยเตี๋ยวเส้นข้าว รสอันโชวี่ทะเล", "Yellow phở hải sản cá cơm", "Yellow fideo de arroz marisco y anchoa"),
}


def js_item(it):
    poster = ('    posterUrl:%s,\n    posterFrom:%s,\n' % (json.dumps(it["poster"], ensure_ascii=False), json.dumps(it["posterFrom"], ensure_ascii=False))) if it["poster"] else ""
    taste = "{" + ", ".join("%s:%d" % (k, it["taste"][k]) for k in ["heat", "salt", "savor", "nutty", "sweet", "body", "noodle", "arom"]) + "}"
    price = '{"bag":%s, "cup":%s}' % (json.dumps(it["price"]["bag"]), json.dumps(it["price"]["cup"]))
    d = it["desc"]
    desc = "    desc:{ko:%s,\n          en:%s,\n          zh:%s,\n          ja:%s,\n          th:%s,\n          vi:%s,\n          es:%s},\n" % tuple(json.dumps(d[k], ensure_ascii=False) for k in ["ko", "en", "zh", "ja", "th", "vi", "es"])
    pts = "    points:{\n      ko:[%s],\n      en:[%s]},\n" % (", ".join(json.dumps(x, ensure_ascii=False) for x in it["points"]["ko"]),
                                                        ", ".join(json.dumps(x, ensure_ascii=False) for x in it["points"]["en"]))
    revs = []
    for u, s, sp, ko, en in it["reviews"]:
        revs.append('      {u:%s, s:%d, sp:%d, t:{ko:%s,en:%s}}' % (json.dumps(u, ensure_ascii=False), s, sp, json.dumps(ko, ensure_ascii=False), json.dumps(en, ensure_ascii=False)))
    rev = "    reviews:[\n" + ",\n".join(revs) + "]\n"
    rel = "    releasedAt:%s,\n" % json.dumps(it["released"]) if it["released"] else ""
    return ('  {\n    id:%s, name:{ko:%s,en:%s}, brand:{ko:%s,en:%s},\n'
            '    cat:%s, formats:[%s],\n%s%s'
            '    tone:%s,\n    taste:%s,\n    price:%s,\n%s%s%s  },\n') % (
        json.dumps(it["id"]), json.dumps(it["ko"], ensure_ascii=False), json.dumps(it["en"], ensure_ascii=False),
        json.dumps(it["brand_ko"], ensure_ascii=False), json.dumps(it["brand_en"], ensure_ascii=False),
        json.dumps(it["cat"]), ", ".join(json.dumps(f) for f in it["formats"]), poster, rel,
        json.dumps(it["tone"]), taste, price, desc, pts, rev)


def seed_item(it, sort_no):
    def q(s): return "$rm$%s$rm$" % s
    taste = "{" + ", ".join('"%s": %d' % (k, it["taste"][k]) for k in ["heat", "salt", "savor", "nutty", "sweet", "body", "noodle", "arom"]) + "}"
    price = '{"bag": %s, "cup": %s}' % (json.dumps(it["price"]["bag"]), json.dumps(it["price"]["cup"]))
    pts = json.dumps({"ko": it["points"]["ko"], "en": it["points"]["en"]}, ensure_ascii=False)
    revs = [{"u": u, "s": s, "sp": sp, "t": {"ko": ko, "en": en}} for u, s, sp, ko, en in it["reviews"]]
    rel = q(it["released"]) if it["released"] else "null"
    poster = q(it["poster"]) if it["poster"] else q("")
    pfrom = q(it["posterFrom"] or "")
    pfit = "null"
    return ("insert into public.ramen_items (id,name_ko,name_en,brand_ko,brand_en,cat,formats,poster_url,poster_from,poster_fit,tone,taste,price,desc_ko,desc_en,points,reviews_seed,released_at,source,sort_no) values ("
            "%s, %s, %s, %s, %s, %s, '{%s}', %s, %s, %s, %s, %s::jsonb, %s::jsonb, %s, %s, %s::jsonb, %s::jsonb, %s, 'seed', %d)\n  on conflict (id) do nothing;") % (
        q(it["id"]), q(it["ko"]), q(it["en"]), q(it["brand_ko"]), q(it["brand_en"]), q(it["cat"]),
        ",".join(it["formats"]), poster, pfrom, pfit,
        q(it["tone"]), q(taste), q(price), q(it["desc"]["ko"]), q(it["desc"]["en"]), q(pts),
        q(json.dumps(revs, ensure_ascii=False)), rel, sort_no)


def main():
    app = io.open(WEB + "/app.js", encoding="utf-8").read()
    j = app.index("\n];", app.index("const RAMEN = ["))
    block = "".join(js_item(it) for it in ITEMS)
    app = app[:j + 1] + block + app[j + 1:]
    io.open(WEB + "/app.js", "w", encoding="utf-8").write(app)

    i18n = io.open(WEB + "/i18n.js", encoding="utf-8").read()
    add = []
    for k, v in NAMES.items():
        add.append('    "%s":{zh:"%s", ja:"%s", th:"%s", vi:"%s", es:"%s"}' % (k, v[0], v[1], v[2], v[3], v[4]))
    anchor = "\n  },\n  brands: {"
    at = i18n.index(anchor)
    i18n = i18n[:at] + ",\n" + ",\n".join(add) + i18n[at:]
    io.open(WEB + "/i18n.js", "w", encoding="utf-8").write(i18n)

    seed = io.open(WEB + "/supabase/seed.sql", encoding="utf-8").read()
    inserts = "\n".join(seed_item(it, 395 + i) for i, it in enumerate(ITEMS))
    at = seed.index("\ncommit;")
    seed = seed[:at] + "\n" + inserts + seed[at:]
    seed = seed.replace("기본 394종 시드 (v29: 신규 9종 추가, 하림 간장비빔면 138g·1,450원 보강)",
                        "기본 403종 시드 (v30: 신규 9종 추가)")
    io.open(WEB + "/supabase/seed.sql", "w", encoding="utf-8").write(seed)
    print("done", len(ITEMS))


main()
