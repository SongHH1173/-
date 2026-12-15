# -*- coding: utf-8 -*-
"""v28 신규 11종을 app.js / i18n.js / supabase/seed.sql 에 동시에 넣는다.
값은 2026-08~12 판매처·식약처 DB·제조사 보도자료에서 확인한 것만 쓴다.
"""
import io, json

WEB = "."

ITEMS = [
  dict(id="ottogi-chamkkaeran-bokki", ko="콕콕콕 참깨란볶이", en="Ottogi Kokkokkok Chamkkaeran Bokki",
       brand_ko="오뚜기", brand_en="Ottogi", cat="stir", formats=["cup"],
       poster="images/ottogi-chamkkaeran.jpg", posterFrom="오뚜기몰 제품컷", tone="#1F7A4D",
       taste=dict(heat=3, salt=2, savor=5, nutty=5, sweet=3, body=4, noodle=3, arom=3),
       price=dict(bag=None, cup=2300), released=None,
       desc=dict(
         ko="참깨라면의 고소함을 볶음면으로 옮긴 2026년 8월 신제품. 노른자 풍미를 담은 별첨 계란맛 소스를 넣어 꾸덕하게 비벼 먹는다. 110g 500kcal·나트륨 880mg. 편의점 2,300원, 오뚜기몰 2,380원.",
         en="An August 2026 stir-fried spin on Chamkkae Ramyun, finished with a separate egg-yolk sauce for a thick, nutty bite. 110 g, 500 kcal, 880 mg sodium. ₩2,300 at convenience stores, ₩2,380 on Ottogi Mall.",
         zh="把芝麻拉面的浓香做成拌炒面的2026年8月新品。另附蛋黄风味鸡蛋酱，拌得浓稠。110g、500kcal、钠880mg。便利店2,300韩元，不倒翁商城2,380韩元。",
         ja="ゴマラーメンの香ばしさを炒め麺にした2026年8月の新商品。黄身風味の別添たまごソースで濃厚に和える。110g・500kcal・ナトリウム880mg。コンビニ2,300ウォン、オットギモール2,380ウォン。",
         th="บะหมี่ผัดรุ่นใหม่เดือนสิงหาคม 2026 ที่ยกความหอมของชัมเกรามยอนมา พร้อมซอสไข่แดงแยกซองให้คลุกได้ข้น 110 กรัม 500 กิโลแคลอรี โซเดียม 880 มก. ร้านสะดวกซื้อ 2,300 วอน ออตโตกิมอล 2,380 วอน",
         vi="Mì trộn ra mắt tháng 8/2026 lấy vị bùi của Chamkkae Ramyun, thêm sốt lòng đỏ trứng riêng để trộn đặc. 110 g, 500 kcal, natri 880 mg. Cửa hàng tiện lợi 2.300 won, Ottogi Mall 2.380 won.",
         es="Versión salteada de Chamkkae Ramyun lanzada en agosto de 2026, con una salsa aparte de yema de huevo que la deja espesa. 110 g, 500 kcal, 880 mg de sodio. 2.300 wones en tiendas de conveniencia, 2.380 en Ottogi Mall."),
       points=dict(ko=["참깨·계란 풍미가 살아 있는 꾸덕한 볶음면", "전자레인지 4분(1,000W) 복작복작 조리", "110g 500kcal·나트륨 880mg"],
                   en=["Thick stir-fried noodles built on sesame and egg yolk", "Four minutes in a 1,000 W microwave", "110 g, 500 kcal, 880 mg sodium"]),
       reviews=[("참깨러버", 4, 3, "참깨라면의 고소함이 볶음면에서도 살아 있어요. 계란 소스가 포인트.", "The sesame depth survives the stir-fry; the egg sauce makes it."),
                ("꾸덕파", 4, 3, "물을 적게 넣고 돌리면 진짜 꾸덕해져요. 2,300원 값은 해요.", "Less water in the microwave and it goes properly thick. Worth ₩2,300."),
                ("야식탐험가", 4, 3, "볶음면인데 나트륨이 880mg이라 부담이 덜해요.", "A stir-fried cup with only 880 mg sodium — lighter than expected.")]),
  dict(id="harim-hula", ko="하림 훌라면", en="Harim Hula Ramyun",
       brand_ko="하림", brand_en="Harim", cat="soup", formats=["bag"],
       poster="images/harim-hula.jpg", posterFrom="더미식 공식몰 제품컷", tone="#C81E28",
       taste=dict(heat=3, salt=4, savor=4, nutty=2, sweet=1, body=4, noodle=3, arom=3),
       price=dict(bag=1060, cup=None), released="2026-06-19",
       desc=dict(
         ko="하와이 H마트에서 먼저 팔린 뒤 2026년 6월 19일 국내에 정식 출시된 봉지면. 소고기·닭 육수로 낸 진한 국물과 닭육수로 반죽한 면이 특징이다. 112g 485kcal·나트륨 1,750mg. 4입 4,230원(개당 약 1,060원).",
         en="First sold at H Mart in Hawaii, then launched in Korea on 19 June 2026. Deep beef-and-chicken broth with noodles kneaded in chicken stock. 112 g, 485 kcal, 1,750 mg sodium. Four-pack from ₩4,230 (about ₩1,060 each).",
         zh="先在美国夏威夷H Mart上市，2026年6月19日在韩国正式推出的袋面。牛骨与鸡骨熬出的浓汤，面里和了鸡汤。112g、485kcal、钠1,750mg。4包4,230韩元（每包约1,060韩元）。",
         ja="ハワイのHマートで先に売られ、2026年6月19日に韓国で正式発売された袋麺。牛と鶏の出汁の濃いスープに、鶏出汁で練った麺。112g・485kcal・ナトリウム1,750mg。4袋4,230ウォン（1袋約1,060ウォン）。",
         th="ซองที่ขายที่ H Mart ฮาวายก่อน แล้วเข้าตลาดเกาหลีอย่างเป็นทางการเมื่อ 19 มิถุนายน 2026 น้ำซุปเนื้อวัวและไก่เข้มข้น เส้นนวดด้วยน้ำซุปไก่ 112 กรัม 485 กิโลแคลอรี โซเดียม 1,750 มก. 4 ซอง 4,230 วอน (ซองละประมาณ 1,060 วอน)",
         vi="Bán gói bán tại H Mart Hawaii trước, rồi chính thức về Hàn Quốc ngày 19/6/2026. Nước dùng bò và gà đậm, sợi mì nhào với nước luộc gà. 112 g, 485 kcal, natri 1.750 mg. 4 gói 4.230 won (khoảng 1.060 won/gói).",
         es="Primero se vendió en H Mart de Hawái y llegó a Corea el 19 de junio de 2026. Caldo profundo de res y pollo con fideos amasados en caldo de pollo. 112 g, 485 kcal, 1.750 mg de sodio. Cuatro unidades desde 4.230 wones (unos 1.060 cada una)."),
       points=dict(ko=["소고기·닭 육수의 진한 국물", "닭육수로 반죽한 쫄깃한 면", "112g 485kcal·나트륨 1,750mg"],
                   en=["Deep beef-and-chicken broth", "Noodles kneaded in chicken stock", "112 g, 485 kcal, 1,750 mg sodium"]),
       reviews=[("하와이교포", 4, 3, "H마트에서 먹던 그 맛이에요. 국물이 확실히 진해요.", "The same taste I had at H Mart — the broth is properly deep."),
                ("가성비헌터", 4, 3, "4입 4,230원이면 장인라면보다 훨씬 싸요.", "At ₩4,230 for four it undercuts the premium lines by a lot."),
                ("국물파", 4, 3, "매운맛은 중간, 국물에 밥 말면 든든해요.", "Medium heat, and rice in the broth makes a full meal.")]),
  dict(id="harim-hula-cup", ko="하림 훌라면 컵", en="Harim Hula Ramyun Cup",
       brand_ko="하림", brand_en="Harim", cat="soup", formats=["cup"],
       poster="images/harim-hula-cup.jpg", posterFrom="에누리 제품컷", tone="#D93B2B",
       taste=dict(heat=3, salt=4, savor=4, nutty=2, sweet=1, body=4, noodle=2, arom=3),
       price=dict(bag=None, cup=2100), released=None,
       desc=dict(
         ko="훌라면을 큰컵으로 담은 용기면. 같은 소고기·닭 육수 국물에 가는 유탕면을 썼다. 102g 445kcal·나트륨 1,570mg. 편의점 2,100원.",
         en="The big-cup Hula Ramyun: the same beef-and-chicken broth with a thin fried noodle. 102 g, 445 kcal, 1,570 mg sodium. ₩2,100 at convenience stores.",
         zh="把胡拉面装进大杯的杯面。同样的牛骨鸡汤，配上细油炸面。102g、445kcal、钠1,570mg。便利店2,100韩元。",
         ja="フラーメンの大カップ版。同じ牛と鶏のスープに細めの油揚げ麺。102g・445kcal・ナトリウム1,570mg。コンビニ2,100ウォン。",
         th="ฮูลารามยอนถ้วยใหญ่ น้ำซุปเนื้อวัวและไก่เหมือนกัน ใช้เส้นทอดเส้นเล็ก 102 กรัม 445 กิโลแคลอรี โซเดียม 1,570 มก. ร้านสะดวกซื้อ 2,100 วอน",
         vi="Hula Ramyun bản cốc lớn: cùng nước dùng bò-gà với sợi mì chiên nhỏ. 102 g, 445 kcal, natri 1.570 mg. Cửa hàng tiện lợi 2.100 won.",
         es="Hula Ramyun en vaso grande: el mismo caldo de res y pollo con un fideo frito fino. 102 g, 445 kcal, 1.570 mg de sodio. 2.100 wones en tiendas de conveniencia."),
       points=dict(ko=["봉지와 같은 소고기·닭 육수 국물", "가는 유탕면으로 4분 조리", "102g 445kcal·나트륨 1,570mg"],
                   en=["Same beef-and-chicken broth as the bag", "Thin fried noodle, four minutes", "102 g, 445 kcal, 1,570 mg sodium"]),
       reviews=[("편의점탐험", 3, 3, "국물은 좋은데 2,100원은 조금 비싸요.", "Good broth, but ₩2,100 is a little steep."),
                ("야식탐험가", 4, 3, "2+1 행사할 때 사면 괜찮아요. 국물이 진해요.", "Worth it on a 2+1 — the broth is deep."),
                ("매운맛연구소", 3, 3, "맵기는 신라면보다 약해요. 무난한 편.", "Milder than Shin; easy going down.")]),
  dict(id="maeil-double-beef", ko="따블라면 얼큰소고기맛", en="Double Ramyun Spicy Beef",
       brand_ko="매일식품", brand_en="Maeil Foods", cat="soup", formats=["cup"],
       poster="images/maeil-double-beef.jpg", posterFrom="이마트24 제품컷", tone="#E2431C",
       taste=dict(heat=4, salt=4, savor=4, nutty=2, sweet=1, body=4, noodle=3, arom=3),
       price=dict(bag=None, cup=2000), released=None,
       desc=dict(
         ko="면 두 개를 넣은 대용량 컵라면. 얼큰한 소고기 육수에 고춧가루 향을 더했고, 190g 840kcal·나트륨 4,148mg으로 한 끼 이상의 양이다. 이마트24 2,000원.",
         en="A double-noodle cup: spicy beef broth with chili, 190 g and 840 kcal (4,148 mg sodium) — more than one meal. ₩2,000 at Emart24.",
         zh="放两团面的大容量杯面。香辣牛肉汤加辣椒粉香，190g、840kcal、钠4,148mg，超过一餐的量。易买得24 2,000韩元。",
         ja="麺2玉入りの大容量カップ。辛い牛肉スープに唐辛子の香り。190g・840kcal・ナトリウム4,148mgで一食以上。イーマート24 2,000ウォン。",
         th="ถ้วยใหญ่ที่ใส่เส้นสองก้อน น้ำซุปเนื้อวัวเผ็ดหอมพริกป่น 190 กรัม 840 กิโลแคลอรี โซเดียม 4,148 มก. มากกว่าหนึ่งมื้อ อีมาร์ท24 2,000 วอน",
         vi="Cốc cỡ lớn với hai vắt mì: nước dùng bò cay thơm ớt bột, 190 g và 840 kcal (4.148 mg natri) — hơn một bữa. Emart24 2.000 won.",
         es="Vaso grande con dos porciones de fideo: caldo de res picante con chile, 190 g y 840 kcal (4.148 mg de sodio), más de una comida. 2.000 wones en Emart24."),
       points=dict(ko=["면 2개가 들어간 대용량", "얼큰한 소고기 육수에 고춧가루 향", "190g 840kcal·나트륨 4,148mg"],
                   en=["Two noodle blocks in one cup", "Spicy beef broth with chili", "190 g, 840 kcal, 4,148 mg sodium"]),
       reviews=[("대식가", 4, 4, "두 명이 나눠 먹어도 될 양이에요. 국물도 칼칼해요.", "Enough for two — and the broth has a proper kick."),
                ("야식탐험가", 3, 4, "나트륨이 4,148mg이라 국물은 남기는 게 좋아요.", "4,148 mg of sodium, so leave some broth behind."),
                ("가성비헌터", 4, 4, "2,000원에 이 양이면 가성비는 최고예요.", "₩2,000 for this much is the best value around.")]),
  dict(id="maeil-double-jjajang", ko="따블라면 짜장", en="Double Ramyun Jjajang",
       brand_ko="매일식품", brand_en="Maeil Foods", cat="jjajang", formats=["cup"],
       poster="images/maeil-double-jjajang.jpg", posterFrom="이마트24 제품컷", tone="#3A2A22",
       taste=dict(heat=1, salt=4, savor=4, nutty=2, sweet=3, body=4, noodle=3, arom=2),
       price=dict(bag=None, cup=2350), released=None,
       desc=dict(
         ko="면 두 개를 넣은 대용량 짜장 컵라면. 춘장 소스의 달고 고소한 맛이 중심이고, 232g 1,000kcal·나트륨 2,432mg. 이마트24 2,350원.",
         en="A double-noodle jjajang cup with a sweet-savoury chunjang sauce. 232 g, 1,000 kcal, 2,432 mg sodium. ₩2,350 at Emart24.",
         zh="放两团面的大容量炸酱杯面。以春酱酱料的甜香为主，232g、1,000kcal、钠2,432mg。易买得24 2,350韩元。",
         ja="麺2玉入りの大容量ジャジャンカップ。チュンジャンソースの甘く香ばしい味。232g・1,000kcal・ナトリウム2,432mg。イーマート24 2,350ウォン。",
         th="ถ้วยจาจังใหญ่สองก้อนเส้น ซอสชุนจังหวานมัน 232 กรัม 1,000 กิโลแคลอรี โซเดียม 2,432 มก. อีมาร์ท24 2,350 วอน",
         vi="Cốc jjajang cỡ lớn hai vắt mì, sốt chunjang ngọt bùi. 232 g, 1.000 kcal, natri 2.432 mg. Emart24 2.350 won.",
         es="Vaso de jjajang con dos porciones de fideo y salsa chunjang dulce y sabrosa. 232 g, 1.000 kcal, 2.432 mg de sodio. 2.350 wones en Emart24."),
       points=dict(ko=["면 2개가 들어간 대용량", "춘장 소스의 달고 고소한 맛", "232g 1,000kcal·나트륨 2,432mg"],
                   en=["Two noodle blocks in one cup", "Sweet-savoury chunjang sauce", "232 g, 1,000 kcal, 2,432 mg sodium"]),
       reviews=[("짜장러", 4, 1, "양이 정말 많아요. 2~3분 불렸다 먹으면 더 좋다는 후기도 있어요.", "Huge portion — some say letting it sit two or three minutes improves it."),
                ("대식가", 4, 1, "1,000kcal라 한 끼로는 확실해요.", "At 1,000 kcal this is definitely a meal."),
                ("가성비헌터", 3, 1, "2,350원이면 납득해요. 다만 나트륨은 높아요.", "₩2,350 is fair, though sodium runs high.")]),
  dict(id="ottogi-bunsik-kim", ko="분식집 김라면", en="Bunsikjip Gim Ramyun",
       brand_ko="오뚜기", brand_en="Ottogi", cat="soup", formats=["cup"],
       poster="images/ottogi-bunsik-kim.jpg", posterFrom="CU 상품 이미지", tone="#F2C21B",
       taste=dict(heat=1, salt=4, savor=4, nutty=3, sweet=1, body=3, noodle=3, arom=2),
       price=dict(bag=None, cup=2000), released=None,
       desc=dict(
         ko="분식집 김라면을 용기면으로 낸 제품. 멸치 육수에 김가루를 듬뿍 올린 담백한 국물이 중심이고, 100g 450kcal·나트륨 1,540mg. CU 2,000원.",
         en="The snack-shop seaweed noodle as a cup: a light anchovy broth piled with shredded laver. 100 g, 450 kcal, 1,540 mg sodium. ₩2,000 at CU.",
         zh="把小吃店的紫菜拉面做成杯面。鳀鱼汤上撒满紫菜，口味清爽。100g、450kcal、钠1,540mg。CU 2,000韩元。",
         ja="粉食店の海苔ラーメンをカップに。煮干しスープに海苔をたっぷりのせた淡麗な味。100g・450kcal・ナトリウム1,540mg。CU 2,000ウォン。",
         th="บะหมี่สาหร่ายสไตล์ร้านบุนซิกในถ้วย น้ำซุปปลาเล็กปลาน้อยโรยสาหร่ายเต็ม 100 กรัม 450 กิโลแคลอรี โซเดียม 1,540 มก. CU 2,000 วอน",
         vi="Mì rong biển kiểu quán bunsik dạng cốc: nước dùng cá cơm thanh với rong biển rắc đầy. 100 g, 450 kcal, natri 1.540 mg. CU 2.000 won.",
         es="El fideo de alga de los puestos coreanos en vaso: caldo ligero de anchoa con alga picada por encima. 100 g, 450 kcal, 1.540 mg de sodio. 2.000 wones en CU."),
       points=dict(ko=["멸치 육수에 김가루를 듬뿍", "맵지 않아 아이도 먹기 좋은 담백한 국물", "100g 450kcal·나트륨 1,540mg"],
                   en=["Anchovy broth with plenty of laver", "Mild enough for kids", "100 g, 450 kcal, 1,540 mg sodium"]),
       reviews=[("분식러", 4, 1, "분식집 김라면 그 맛이에요. 매운 게 부담스러울 때 좋아요.", "Tastes like the snack shop version — perfect when you want no heat."),
                ("아이엄마", 4, 1, "맵지 않아서 아이가 잘 먹어요.", "Not spicy, so my kid finishes it."),
                ("국물파", 3, 1, "담백한데 조금 밋밋할 수 있어요. 후추를 추천.", "Clean but a little plain — add pepper.")]),
  dict(id="kimzzi-myeon", ko="김찌면", en="Kimjjimyeon Kimchi Jjigae Ramyun",
       brand_ko="이마트24", brand_en="Emart24", cat="soup", formats=["cup"],
       poster="images/kimzzi-myeon.jpg", posterFrom="이마트24 제품컷", tone="#B31217",
       taste=dict(heat=3, salt=4, savor=4, nutty=2, sweet=2, body=4, noodle=3, arom=3),
       price=dict(bag=None, cup=2200), released="2026-09-01",
       desc=dict(
         ko="건조 김치 대신 김치 원물을 레토르트 파우치에 담은 김치찌개 라면. 동치미 엑기스를 넣은 액상소스로 칼칼하고 맑은 국물을 낸다. 140g 480kcal·나트륨 1,840mg. 이마트24 2,200원.",
         en="A kimchi-jjigae cup that uses real kimchi in a retort pouch instead of dried flakes, with dongchimi extract in the liquid base for a clean, sharp broth. 140 g, 480 kcal, 1,840 mg sodium. ₩2,200 at Emart24.",
         zh="用蒸煮袋装的真泡菜代替干泡菜碎的泡菜汤拉面。液体酱里加了萝卜水辛奇浓缩液，汤头爽辣清亮。140g、480kcal、钠1,840mg。易买得24 2,200韩元。",
         ja="乾燥キムチの代わりに本物のキムチをレトルトパウチに入れたキムチチゲ麺。トンチミエキスの液体ソースで澄んだ辛さ。140g・480kcal・ナトリウム1,840mg。イーマート24 2,200ウォン。",
         th="บะหมี่กิมจีชิเกที่ใช้กิมจิจริงในซองรีทอร์ตแทนกิมจิอบแห้ง ซอสเหลวผสมน้ำทงชีมีให้รสเผ็ดสะอาด 140 กรัม 480 กิโลแคลอรี โซเดียม 1,840 มก. อีมาร์ท24 2,200 วอน",
         vi="Mì kimchi jjigae dùng kimchi thật trong túi retort thay vì kimchi sấy, sốt lỏng có nước dongchimi cho vị cay trong. 140 g, 480 kcal, natri 1.840 mg. Emart24 2.200 won.",
         es="Vaso de kimchi jjigae con kimchi real en bolsa retortable en vez de escamas secas, y extracto de dongchimi en la salsa para un caldo limpio y picante. 140 g, 480 kcal, 1.840 mg de sodio. 2.200 wones en Emart24."),
       points=dict(ko=["김치 원물을 레토르트 파우치에", "동치미 엑기스로 맑고 칼칼한 국물", "140g 480kcal·나트륨 1,840mg"],
                   en=["Real kimchi in a retort pouch", "Dongchimi extract keeps the broth clean and sharp", "140 g, 480 kcal, 1,840 mg sodium"]),
       reviews=[("김치덕후", 4, 3, "김치 원물이 씹혀서 좋아요. 오모리보다 맑은 타입이에요.", "You can chew the actual kimchi — cleaner than Omori."),
                ("전자레인지러", 4, 3, "1분 30초면 끝이라 아침에 좋아요.", "Ninety seconds and it is done — great in the morning."),
                ("국물파", 4, 3, "칼칼한데 텁텁하지 않아 끝까지 먹게 돼요.", "Sharp without being heavy — I finish the bowl.")]),
  dict(id="emart24-ttangs-budae", ko="땅스 부대찌개라면", en="Ttangs Budae Jjigae Ramyun",
       brand_ko="이마트24", brand_en="Emart24", cat="soup", formats=["cup"],
       poster="images/emart24-ttangs-budae.jpg", posterFrom="이마트24 제품컷", tone="#E23A2E",
       taste=dict(heat=3, salt=4, savor=4, nutty=2, sweet=2, body=4, noodle=3, arom=3),
       price=dict(bag=None, cup=1800), released="2026-08-21",
       desc=dict(
         ko="부대찌개 전문점 땅스와 이마트24가 손잡고 2026년 8월 21일 내놓은 컵라면(제조 하림). 사골 육수에 햄·소시지 건더기를 넣었고, 110g 470kcal·나트륨 1,800mg. 1,800원.",
         en="A cup made with the budae-jjigae chain Ttangs, launched 21 August 2026 (produced by Harim): beef-bone broth with ham and sausage pieces. 110 g, 470 kcal, 1,800 mg sodium. ₩1,800.",
         zh="与部队锅专门店Ttangs合作、2026年8月21日推出的杯面（Harim制造）。牛骨汤里加了火腿和香肠配料，110g、470kcal、钠1,800mg。1,800韩元。",
         ja="プデチゲ専門店トゥンスとイーマート24が組んだ2026年8月21日発売のカップ麺（ハリム製造）。牛骨スープにハム・ソーセージ具材。110g・470kcal・ナトリウム1,800mg。1,800ウォン。",
         th="ถ้วยที่ร่วมกับร้านพูแดชิเก ทังซึ ออกเมื่อ 21 สิงหาคม 2026 (ผลิตโดยฮาริม) น้ำซุปกระดูกวัวใส่แฮมและไส้กรอก 110 กรัม 470 กิโลแคลอรี โซเดียม 1,800 มก. 1,800 วอน",
         vi="Cốc hợp tác với chuỗi budae jjigae Ttangs, ra ngày 21/8/2026 (Harim sản xuất): nước dùng xương bò với thịt nguội và xúc xích. 110 g, 470 kcal, natri 1.800 mg. 1.800 won.",
         es="Vaso hecho con la cadena de budae jjigae Ttangs, lanzado el 21 de agosto de 2026 (fabricado por Harim): caldo de hueso de res con jamón y salchicha. 110 g, 470 kcal, 1.800 mg de sodio. 1.800 wones."),
       points=dict(ko=["사골 육수에 햄·소시지 건더기", "전자레인지 2분(1,000W)", "110g 470kcal·나트륨 1,800mg"],
                   en=["Beef-bone broth with ham and sausage", "Two minutes in a 1,000 W microwave", "110 g, 470 kcal, 1,800 mg sodium"]),
       reviews=[("부대찌개러버", 4, 3, "햄 향이 진해요. 부대찌개 맛은 나는데 조금 짜요.", "Strong ham aroma — tastes of budae jjigae, but salty."),
                ("편의점탐험", 4, 3, "1,800원이면 납득. 2+1 하면 자주 사게 돼요.", "Fair at ₩1,800, and a 2+1 makes it a habit."),
                ("국물파", 3, 3, "깔끔한 편이라 특색을 기대하면 조금 밋밋해요.", "Clean rather than bold — don't expect a punch.")]),
  dict(id="emart24-daebak-bulgmat", ko="대박각 불맛짬뽕라면", en="Daebakgak Bulmat Jjamppong Ramyun",
       brand_ko="이마트24", brand_en="Emart24", cat="soup", formats=["cup"],
       poster="images/emart24-daebak-bulgmat.jpg", posterFrom="이마트24 제품컷", tone="#E86A17",
       taste=dict(heat=3, salt=4, savor=5, nutty=2, sweet=2, body=4, noodle=3, arom=4),
       price=dict(bag=None, cup=1800), released="2026-08-29",
       desc=dict(
         ko="일산 중식당 대박각과 협업한 짬뽕 컵라면. 고기 육수에 직화 불맛을 더하고 후레이크를 넉넉히 넣었다. 104g 450kcal·나트륨 1,800mg. 이마트24 1,800원.",
         en="A jjamppong cup made with the Ilsan Chinese restaurant Daebakgak: meat broth with a direct-fire char and generous garnish. 104 g, 450 kcal, 1,800 mg sodium. ₩1,800 at Emart24.",
         zh="与一山中餐厅大朴阁合作的炒码面杯面。肉汤加直火焦香，配料丰富。104g、450kcal、钠1,800mg。易买得24 1,800韩元。",
         ja="一山の中華食堂デバクカクと組んだチャンポンカップ。肉スープに直火の香ばしさ、具材もたっぷり。104g・450kcal・ナトリウム1,800mg。イーマート24 1,800ウォン。",
         th="ถ้วยจัมปงร่วมกับร้านอาหารจีนแดบักกัก ย่านอิลซัน น้ำซุปเนื้อแต่งกลิ่นไฟแรงและเครื่องเคียงแน่น 104 กรัม 450 กิโลแคลอรี โซเดียม 1,800 มก. อีมาร์ท24 1,800 วอน",
         vi="Cốc jjamppong hợp tác với nhà hàng Hoa Daebakgak ở Ilsan: nước dùng thịt có mùi lửa trực tiếp và topping đầy. 104 g, 450 kcal, natri 1.800 mg. Emart24 1.800 won.",
         es="Vaso de jjamppong con el restaurante chino Daebakgak de Ilsan: caldo de carne con toque de fuego directo y buena guarnición. 104 g, 450 kcal, 1.800 mg de sodio. 1.800 wones en Emart24."),
       points=dict(ko=["직화 불맛을 더한 고기 육수", "넉넉한 후레이크", "104g 450kcal·나트륨 1,800mg"],
                   en=["Meat broth with a direct-fire char", "Generous garnish", "104 g, 450 kcal, 1,800 mg sodium"]),
       reviews=[("짬뽕러버", 4, 3, "불맛이 확 살아 있어요. 1,800원 짜리 중엔 괜찮아요.", "The char is unmistakable — good for ₩1,800."),
                ("중식덕후", 3, 3, "국물은 좋은데 나트륨이 1,800mg이라 조심해야 해요.", "Good broth, but 1,800 mg of sodium means go easy."),
                ("편의점탐험", 4, 3, "전자레인지 2분이면 완성이라 회사에서 먹기 좋아요.", "Two minutes in the microwave — handy at work.")]),
  dict(id="emart24-daebak-gochu", ko="대박각 고추짜장라면", en="Daebakgak Gochu Jjajang Ramyun",
       brand_ko="이마트24", brand_en="Emart24", cat="jjajang", formats=["cup"],
       poster="images/emart24-daebak-gochu.jpg", posterFrom="이마트24 제품컷", tone="#7A2E1E",
       taste=dict(heat=3, salt=3, savor=4, nutty=3, sweet=3, body=4, noodle=3, arom=3),
       price=dict(bag=None, cup=1800), released="2026-08-28",
       desc=dict(
         ko="대박각의 고추짜장을 컵라면으로 옮긴 제품. 진한 짜장 소스에 청양고추를 더해 매콤하다. 106g 460kcal·나트륨 1,240mg. 이마트24 1,800원.",
         en="Daebakgak's chili jjajang as a cup: a thick black-bean sauce sharpened with cheongyang chili. 106 g, 460 kcal, 1,240 mg sodium. ₩1,800 at Emart24.",
         zh="把大朴阁的辣椒炸酱做成杯面。浓炸酱酱料加青阳辣椒，香辣够味。106g、460kcal、钠1,240mg。易买得24 1,800韩元。",
         ja="デバクカクのコチュジャジャンをカップに。濃いジャジャンソースにチョンヤン唐辛子。106g・460kcal・ナトリウム1,240mg。イーマート24 1,800ウォン。",
         th="จาจังพริกของแดบักกักในถ้วย ซอสจาจังเข้มข้นเติมพริกชองยาง 106 กรัม 460 กิโลแคลอรี โซเดียม 1,240 มก. อีมาร์ท24 1,800 วอน",
         vi="Jjajang cay của Daebakgak dạng cốc: sốt đậu đen đậm thêm ớt cheongyang. 106 g, 460 kcal, natri 1.240 mg. Emart24 1.800 won.",
         es="El jjajang picante de Daebakgak en vaso: salsa espesa de alubia negra con chile cheongyang. 106 g, 460 kcal, 1.240 mg de sodio. 1.800 wones en Emart24."),
       points=dict(ko=["진한 짜장 소스에 청양고추", "국물을 따라내고 비비는 조리", "106g 460kcal·나트륨 1,240mg"],
                   en=["Thick black-bean sauce with cheongyang chili", "Drain and mix to finish", "106 g, 460 kcal, 1,240 mg sodium"]),
       reviews=[("짜장러", 4, 3, "청양고추 향이 은근히 매워요. 짜장인데 깔끔해요.", "The cheongyang heat sneaks up — clean for a jjajang."),
                ("매운맛연구소", 3, 3, "맵기는 중간. 소스가 면에 잘 붙어요.", "Medium heat, and the sauce clings well."),
                ("가성비헌터", 4, 3, "나트륨 1,240mg이면 짜장 중엔 낮은 편이에요.", "1,240 mg sodium is low for a jjajang cup.")]),
  dict(id="samlip-haimyeon-onmyeon", ko="삼립 하이면 안동식 얼큰 온면", en="SAMLIP Haimyeon Andong Spicy Onmyeon",
       brand_ko="삼립", brand_en="SAMLIP", cat="soup", formats=["cup"],
       poster="images/samlip-haimyeon-onmyeon.jpg", posterFrom="이마트24 제품컷", tone="#D8451E",
       taste=dict(heat=3, salt=4, savor=4, nutty=2, sweet=1, body=3, noodle=4, arom=4),
       price=dict(bag=None, cup=3800), released="2026-01-21",
       desc=dict(
         ko="1974년부터 이어진 삼립 하이면의 온면을 컵으로 낸 2026년 1월 제품. 고춧가루에 튀긴 마늘·파·흑후추를 더해 얼큰하고 칼칼하다. 192g 346kcal·나트륨 1,530mg. 편의점 3,800원.",
         en="SAMLIP's Haimyeon onmyeon, a noodle line running since 1974, in a cup (January 2026). Chili powder with fried garlic, scallion and black pepper makes it hot and clean. 192 g, 346 kcal, 1,530 mg sodium. ₩3,800 at convenience stores.",
         zh="把1974年延续至今的三立海面温面做成杯面的2026年1月产品。辣椒粉加炸蒜、葱和黑胡椒，香辣清亮。192g、346kcal、钠1,530mg。便利店3,800韩元。",
         ja="1974年から続くサムリプ「ハイミョン」の温麺をカップにした2026年1月の商品。唐辛子に揚げニンニク・ネギ・黒胡椒で辛くすっきり。192g・346kcal・ナトリウム1,530mg。コンビニ3,800ウォン。",
         th="อนมยอนของไฮมยอน ซัมลิป ที่มีมาตั้งแต่ปี 1974 ออกเป็นถ้วยเมื่อมกราคม 2026 พริกป่นกับกระเทียมเจียว ต้นหอม และพริกไทยดำ เผ็ดสะอาด 192 กรัม 346 กิโลแคลอรี โซเดียม 1,530 มก. ร้านสะดวกซื้อ 3,800 วอน",
         vi="Onmyeon Haimyeon của SAMLIP (dòng từ 1974) ra bản cốc tháng 1/2026. Ớt bột với tỏi phi, hành lá và tiêu đen cho vị cay trong. 192 g, 346 kcal, natri 1.530 mg. Cửa hàng tiện lợi 3.800 won.",
         es="El onmyeon Haimyeon de SAMLIP (una línea desde 1974) en vaso, enero de 2026. Chile en polvo con ajo frito, cebolleta y pimienta negra: picante y limpio. 192 g, 346 kcal, 1.530 mg de sodio. 3.800 wones en tiendas de conveniencia."),
       points=dict(ko=["튀긴 마늘·파·흑후추의 향", "기름에 튀기지 않은 숙면", "192g 346kcal·나트륨 1,530mg"],
                   en=["Fried garlic, scallion and black pepper", "Steamed noodle, not fried", "192 g, 346 kcal, 1,530 mg sodium"]),
       reviews=[("해장러", 4, 3, "칼칼해서 해장에 좋아요. 면이 우동처럼 굵어요.", "Sharp enough for a hangover, and the noodle is udon-thick."),
                ("온면러버", 4, 3, "3,800원은 비싸지만 2+1 하면 자주 사요.", "₩3,800 is steep, but the 2+1 makes it regular."),
                ("국물파", 4, 3, "나트륨 1,530mg인데도 국물이 깔끔해요.", "Clean broth for 1,530 mg of sodium.")]),
]


def js_item(it):
    poster = '    posterUrl:%s,\n    posterFrom:%s,\n' % (json.dumps(it["poster"], ensure_ascii=False), json.dumps(it["posterFrom"], ensure_ascii=False))
    taste = "{" + ", ".join("%s:%d" % (k, it["taste"][k]) for k in ["heat","salt","savor","nutty","sweet","body","noodle","arom"]) + "}"
    price = '{"bag":%s, "cup":%s}' % (json.dumps(it["price"]["bag"]), json.dumps(it["price"]["cup"]))
    d = it["desc"]
    desc = "    desc:{ko:%s,\n          en:%s,\n          zh:%s,\n          ja:%s,\n          th:%s,\n          vi:%s,\n          es:%s},\n" % tuple(json.dumps(d[k], ensure_ascii=False) for k in ["ko","en","zh","ja","th","vi","es"])
    pts = "    points:{\n      ko:[%s],\n      en:[%s]},\n" % (", ".join(json.dumps(x, ensure_ascii=False) for x in it["points"]["ko"]),
                                                        ", ".join(json.dumps(x, ensure_ascii=False) for x in it["points"]["en"]))
    revs = []
    for u,s,sp,ko,en in it["reviews"]:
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
    taste = "{" + ", ".join('"%s": %d' % (k, it["taste"][k]) for k in ["heat","salt","savor","nutty","sweet","body","noodle","arom"]) + "}"
    price = '{"bag": %s, "cup": %s}' % (json.dumps(it["price"]["bag"]), json.dumps(it["price"]["cup"]))
    pts = json.dumps({"ko": it["points"]["ko"], "en": it["points"]["en"]}, ensure_ascii=False)
    revs = [{"u":u,"s":s,"sp":sp,"t":{"ko":ko,"en":en}} for u,s,sp,ko,en in it["reviews"]]
    rel = q(it["released"]) if it["released"] else "null"
    return ("insert into public.ramen_items (id,name_ko,name_en,brand_ko,brand_en,cat,formats,poster_url,poster_from,poster_fit,tone,taste,price,desc_ko,desc_en,points,reviews_seed,released_at,source,sort_no) values ("
            "%s, %s, %s, %s, %s, %s, '{%s}', %s, %s, null, %s, %s::jsonb, %s::jsonb, %s, %s, %s::jsonb, %s::jsonb, %s, 'seed', %d)\n  on conflict (id) do nothing;") % (
        q(it["id"]), q(it["ko"]), q(it["en"]), q(it["brand_ko"]), q(it["brand_en"]), q(it["cat"]),
        ",".join(it["formats"]), q(it["poster"]), q(it["posterFrom"]),
        q(it["tone"]), q(taste), q(price), q(it["desc"]["ko"]), q(it["desc"]["en"]), q(pts),
        q(json.dumps(revs, ensure_ascii=False)), rel, sort_no)


NAMES = {
  "ottogi-chamkkaeran-bokki": ("Kok Kok Kok 芝麻炒面", "コッコッコッ ゴマ炒め麺", "คกคกคก บะหมี่ผัดงา", "Kok Kok Kok mì trộn mè", "Kok Kok Kok fideo salteado de sésamo"),
  "harim-hula": ("Harim 呼啦面", "ハリム フラーメン", "ฮาริม ฮูลารามยอน", "Harim Hula Ramyun", "Harim Hula Ramyun"),
  "harim-hula-cup": ("Harim 呼啦面 杯", "ハリム フラーメン カップ", "ฮาริม ฮูลารามยอน ถ้วย", "Harim Hula Ramyun cốc", "Harim Hula Ramyun vaso"),
  "maeil-double-beef": ("双倍拉面 香辣牛肉", "ダブルラーメン 辛口牛肉", "ดับเบิลรามยอน เนื้อวัวเผ็ด", "Double Ramyun bò cay", "Double Ramyun res picante"),
  "maeil-double-jjajang": ("双倍拉面 炸酱", "ダブルラーメン ジャジャン", "ดับเบิลรามยอน จาจัง", "Double Ramyun jjajang", "Double Ramyun jjajang"),
  "ottogi-bunsik-kim": ("小吃店 紫菜拉面", "粉食屋 海苔ラーメン", "บะหมี่สาหร่ายร้านบุนซิก", "Mì rong biển quán bunsik", "Fideo de alga de puesto"),
  "kimzzi-myeon": ("金渍面", "キムチ面", "กิมจีมยอน", "Kimjjimyeon", "Kimjjimyeon"),
  "emart24-ttangs-budae": ("Ttangs 部队锅拉面", "トゥンス プデチゲ麺", "ทังซึ พูแดชิเก", "Ttangs budae jjigae", "Ttangs budae jjigae"),
  "emart24-daebak-bulgmat": ("大朴阁 火味炒码面", "デバクカク 火香チャンポン", "แดบักกัก จัมปงกลิ่นไฟ", "Daebakgak jjamppong lửa", "Daebakgak jjamppong al fuego"),
  "emart24-daebak-gochu": ("大朴阁 辣椒炸酱面", "デバクカク 唐辛子ジャジャン", "แดบักกัก จาจังพริก", "Daebakgak jjajang ớt", "Daebakgak jjajang de chile"),
  "samlip-haimyeon-onmyeon": ("三立 海面 安东式香辣温面", "サムリプ ハイミョン 安東式辛口温麺", "ซัมลิป ไฮมยอน อนมยอนเผ็ดอันดง", "SAMLIP Haimyeon onmyeon cay", "SAMLIP Haimyeon onmyeon picante"),
}


def main():
    app = io.open(WEB + "/app.js", encoding="utf-8").read()
    j = app.index("\n];", app.index("const RAMEN = ["))
    block = "".join(js_item(it) for it in ITEMS)
    app = app[:j+1] + block + app[j+1:]
    io.open(WEB + "/app.js", "w", encoding="utf-8").write(app)

    i18n = io.open(WEB + "/i18n.js", encoding="utf-8").read()
    add = []
    for k, v in NAMES.items():
        add.append('    "%s":{zh:"%s", ja:"%s", th:"%s", vi:"%s", es:"%s"}' % (k, v[0], v[1], v[2], v[3], v[4]))
    anchor = "\n  },\n  brands: {"
    at = i18n.index(anchor)
    i18n = i18n[:at] + ",\n" + ",\n".join(add) + i18n[at:]
    i18n = i18n.replace('    "청정원": {zh:"清净园", ja:"チョンジョンウォン", th:"ชองจองวอน", vi:"Chungjungone", es:"Chungjungone"}',
                        '    "청정원": {zh:"清净园", ja:"チョンジョンウォン", th:"ชองจองวอน", vi:"Chungjungone", es:"Chungjungone"},\n'
                        '    "매일식품": {zh:"每日食品", ja:"メイル食品", th:"แมอิลฟู้ดส์", vi:"Maeil Foods", es:"Maeil Foods"},\n'
                        '    "삼립": {zh:"三立", ja:"サムリプ", th:"ซัมลิป", vi:"SAMLIP", es:"SAMLIP"}')
    io.open(WEB + "/i18n.js", "w", encoding="utf-8").write(i18n)

    seed = io.open(WEB + "/supabase/seed.sql", encoding="utf-8").read()
    inserts = "\n".join(seed_item(it, 375 + i) for i, it in enumerate(ITEMS))
    at = seed.index("\ncommit;")
    seed = seed[:at] + "\n" + inserts + seed[at:]
    seed = seed.replace("기본 374종 시드 (v27: 신규 10종 추가)", "기본 385종 시드 (v28: 신규 11종 추가)")
    io.open(WEB + "/supabase/seed.sql", "w", encoding="utf-8").write(seed)
    print("done", len(ITEMS))


main()
