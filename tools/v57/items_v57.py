# -*- coding: utf-8 -*-
"""v57 신규 15종 데이터 (2026-12-30 확인분) — 740 → 755종.

국내 5종 (모두 100g당 지표 확보):
  하림 맛나면 (봉지·국물·112g 480kcal·나트륨 1,600mg·1,200원(4입 4,800원)·2025-06 중순)
  더미식 비빔면 맵싹한맛 (봉지·비빔·140g 560kcal·나트륨 1,390mg·2입 4,600원·2024-07-01)
  오뚜기 옛날 쌀국수 멸치맛 (컵·국물·92g 315kcal·나트륨 1,630mg·1,780원(오뚜기몰)·2024-12)
  오뚜기 옛날 쌀국수 김치맛 (컵·국물·92g 310kcal·나트륨 2,050mg·1,780원(오뚜기몰)·2024-12)
  GS25 팔도점보도시락 (큰컵·국물·729g 3,160kcal·나트륨 16,270mg·8,500원·2023-05-31)

일본 5종 (나트륨은 日 食塩相当量(g)×393 환산):
  산포식품 焼豚ラーメン こってり豚骨推し (82g(면 60g) 401kcal·식염 4.8g=1,886mg·252엔 세전·2026-12-07)
  명성 中華三昧タテ型ビッグ 重慶飯店 具だくさん麻辣湯麺 (91g(면 65g) 352kcal·식염 6.8g=2,672mg·328엔 세전·2026-10-26)
  스가키야 麺処井の庄監修 辛めの辛め辛辛魚らーめん (138g(면 75g) 495kcal·식염 6.7g=2,633mg·358엔 세전·2026-10-19)
  로손 海鮮チゲラーメン (64g(면 50g) 296kcal·식염 4.4g=1,729mg·179엔 세후(166엔 세전)·2026-11-03)
  닛신 WAGYUMAFIA ULTRAラ王 WAGYU SEAFOOD FLAVOR (101g(면 75g) 405kcal·식염 5.5g=2,162mg·368엔 세전·2026-10-19)

해외 5종 (중량만 확인되고 열량·나트륨은 미확인 → PER100 제외):
  일도잔×노협진 人蔘雞肉麵 (대만·碗·NT$75·2026-12-02)
  대사형 소혼면포 青花椒蛤蠣風味湯麵 (대만·봉지·107.5g·3입 NT$268·2026-12)
  Jif Hot Honey Peanut Butter 스터프라이 누들 (미국·75g·$1.97~·2026-11)
  Kraft Mac & Cheese Cheesy Ramen Spicy (미국·90g·$2.99·2027년 초 출시 예정)
  MAMA OK ROSE' High Fiber (태국·90g·25바트·2026-11-06)

확인되지 않은 값은 비워 두고 설명에 "미확인"을 적는다.
"""

ITEMS = [
  # ---------------------------------------------------------------
  # 국내 5종
  # ---------------------------------------------------------------
  dict(id="harim-matnamyeon", ko="하림 맛나면",
       en="Harim Matnamyeon",
       brand_ko="하림", brand_en="Harim", country="KR", cat="soup", formats=["bag"],
       poster="images/harim-matnamyeon.jpg", posterFrom="메가마트 제품컷", tone="#F2C21B",
       taste=dict(heat=3, salt=4, savor=4, nutty=2, sweet=1, body=4, noodle=4, arom=3),
       price=dict(bag=1200, cup=None), released="2025-06",
       desc=dict(
         ko="하림이 2025년 6월 중순 조용히 내놓은 저가 봉지 국물라면. 4입 4,800원(봉지당 1,200원)으로 더미식 장인라면의 절반 가격이다. 감자 전분과 타피오카 전분을 배합한 쫄깃한 유탕면에 청경채·파·당근·고추 등 채소 건더기를 넣은 얼큰한 국물이 특징이다. 112g 480kcal·나트륨 1,600mg(100g당 429kcal·1,429mg). 1,200원(4입 4,800원), 끓는 물 500ml 4분 30초.",
         en="A budget bagged soup ramen that Harim slipped onto shelves in mid-June 2025. At ₩4,800 for a four-pack (₩1,200 a bag) it costs half of The Mishi Jangin Ramyun. Chewy fried noodles blended with potato and tapioca starch sit in a spicy broth with bok choy, scallion, carrot and chili flakes. 112 g, 480 kcal, 1,600 mg sodium (429 kcal and 1,429 mg per 100 g). ₩1,200 (4-pack ₩4,800); 500 ml boiling water, 4 min 30 s.",
         zh="Harim于2025年6月中旬悄然推出的低价袋装汤面。4袋4,800韩元（每袋1,200韩元），是The美识匠人拉面的一半价格。加入马铃薯淀粉与木薯淀粉的劲道油炸面，配上青江菜、葱、胡萝卜、辣椒等蔬菜料包的爽辣汤头。112克、480千卡、钠1,600毫克（每100克429千卡、1,429毫克）。1,200韩元（4袋4,800韩元），500毫升沸水煮4分30秒。",
         ja="ハリムが2025年6月中旬に静かに売り出した低価格の袋入りスープ麺。4袋4,800ウォン（1袋1,200ウォン）でTheミシク匠人ラーメンの半額。じゃがいもでん粉とタピオカでん粉を配合したコシのある油揚げ麺に、チンゲン菜・ねぎ・にんじん・唐辛子などの具を入れ、辛口のスープに仕上げた。112g、480kcal、ナトリウム1,600mg（100gあたり429kcal・1,429mg）。1,200ウォン（4袋4,800ウォン）、熱湯500mlで4分30秒。",
         th="บะหมี่ซองน้ำซุปราคาประหยัดที่ฮาริมเปิดตัวเงียบ ๆ กลางเดือนมิถุนายน 2025 แพค 4 ซอง 4,800 วอน (ซองละ 1,200 วอน) ถูกกว่า The Mishi จังอินราเมนครึ่งหนึ่ง เส้นทอดผสมแป้งมันฝรั่งและแป้งมันสำปะหลัง เคี้ยวหนึบ ใส่ผักกวางตุ้ง ต้นหอม แครอท พริก ลงในน้ำซุปเผ็ดร้อน 112 ก. 480 กิโลแคลอรี โซเดียม 1,600 มก. (ต่อ 100 ก. 429 กิโลแคลอรี · 1,429 มก.) 1,200 วอน (4 ซอง 4,800 วอน) น้ำเดือด 500 มล. ต้ม 4 นาที 30 วินาที",
         vi="Mì gói nước dùng giá rẻ mà Harim lặng lẽ tung ra giữa tháng 6/2025. 4 gói 4.800 won (1.200 won/gói), bằng nửa giá The Mishi Jangin Ramyun. Sợi mì chiên dai pha tinh bột khoai tây và bột sắn, ăn kèm cải thìa, hành lá, cà rốt, ớt trong nước dùng cay. 112 g, 480 kcal, natri 1.600 mg (100 g: 429 kcal · 1.429 mg). 1.200 won (4 gói 4.800 won); 500 ml nước sôi, 4 phút 30 giây.",
         es="Ramen económico en bolsa que Harim lanzó discretamente a mediados de junio de 2025. Cuesta 4.800 wones el pack de cuatro (1.200 wones por bolsa), la mitad que el The Mishi Jangin Ramyun. Fideos fritos masticables con almidón de patata y tapioca en un caldo picante con col china, cebolleta, zanahoria y chile. 112 g, 480 kcal, 1.600 mg de sodio (429 kcal y 1.429 mg por 100 g). 1.200 wones (4 bolsas 4.800); 500 ml de agua hirviendo, 4 min 30 s."),
       points=dict(ko=["하림이 2025년 6월 조용히 내놓은 1,200원 저가 라면", "채소 건더기 넉넉한 얼큰한 국물", "112g 480kcal·나트륨 1,600mg, 4입 4,800원"],
                   en=["Harim's quiet ₩1,200 budget ramyun from June 2025", "Generous vegetable flakes in a spicy broth", "112 g, 480 kcal, 1,600 mg sodium; 4-pack ₩4,800"]),
       reviews=[("가성비헌터", 4, 3, "1,200원에 이 정도 국물이면 가성비는 확실해요.", "A broth this good at ₩1,200 is great value."),
                ("채소파", 4, 2, "청경채랑 당근 건더기가 꽤 많이 들어 있어요.", "Plenty of bok choy and carrot flakes inside."),
                ("라면탐정", 3, 3, "더미식보다 훨씬 싼데 맛은 무난한 얼큰함이에요.", "Half the price of The Mishi, with a straightforward spicy kick.")]),

  dict(id="themishi-bibimmyeon-maepssak", ko="더미식 비빔면 맵싹한맛",
       en="The Mishi Bibimmyeon Maepssak (Extra Spicy)",
       brand_ko="하림", brand_en="Harim", country="KR", cat="mix", formats=["bag"],
       poster="images/themishi-bibimmyeon-maepssak.jpg", posterFrom="연합뉴스 보도 제품컷", tone="#B3312A",
       taste=dict(heat=5, salt=4, savor=4, nutty=3, sweet=3, body=4, noodle=4, arom=4),
       price=dict(bag=2300, cup=None), released="2024-07-01",
       desc=dict(
         ko="하림이 2024년 7월 1일 여름 한정으로 내놓은 더미식 비빔면의 매운 버전. 부트졸로키아·하바네로·청양고추·베트남고추 네 가지 고추를 조합한 양념장에 링고추·청양고추 토핑, 김·통깨·계란지단을 더했다. 140g 560kcal·나트륨 1,390mg(100g당 400kcal·993mg). 2입 4,600원(개당 2,300원).",
         en="The spicy summer-limited version of The Mishi Bibimmyeon, launched by Harim on 1 July 2024. Its sauce blends four chilies — bhut jolokia, habanero, cheongyang and Vietnamese chili — with ring pepper and cheongyang pepper toppings, gim, sesame and egg garnish. 140 g, 560 kcal, 1,390 mg sodium (400 kcal and 993 mg per 100 g). Two-pack ₩4,600 (₩2,300 each).",
         zh="Harim于2024年7月1日推出的夏季限定The美识拌面辣味版。酱料混合了鬼椒、哈瓦那辣椒、青阳辣椒、越南辣椒四种辣椒，并加入辣椒圈与青阳辣椒配料、海苔、芝麻和蛋丝。140克、560千卡、钠1,390毫克（每100克400千卡、993毫克）。两袋4,600韩元（每袋2,300韩元）。",
         ja="ハリムが2024年7月1日に夏限定で出したTheミシクビビン麺の辛口版。ブツ・ジョロキア、ハバネロ、青唐辛子、ベトナム唐辛子の4種唐辛子を合わせたタレに、輪切り唐辛子と青唐辛子の具、海苔・いりごま・錦糸卵を加えた。140g、560kcal、ナトリウム1,390mg（100gあたり400kcal・993mg）。2袋4,600ウォン（1袋2,300ウォン）。",
         th="เวอร์ชันเผ็ดของ The Mishi บิบิมมยอนที่ฮาริมออกขายช่วงหน้าร้อน 1 กรกฎาคม 2024 น้ำซอสผสมพริก 4 ชนิด (บุดโจโลเกีย ฮาบาเนโร พริกชองยัง พริกเวียดนาม) ใส่พริกหั่นแว่น พริกชองยัง สาหร่าย งาคั่ว ไข่ฝอย 140 ก. 560 กิโลแคลอรี โซเดียม 1,390 มก. (ต่อ 100 ก. 400 กิโลแคลอรี · 993 มก.) 2 ซอง 4,600 วอน (ซองละ 2,300 วอน)",
         vi="Phiên bản cay của The Mishi Bibimmyeon do Harim bán giới hạn mùa hè từ 1/7/2024. Sốt trộn kết hợp 4 loại ớt — bhut jolokia, habanero, ớt cheongyang và ớt Việt Nam — cùng ớt vòng, ớt cheongyang, rong biển, vừng rang và trứng thái sợi. 140 g, 560 kcal, natri 1.390 mg (100 g: 400 kcal · 993 mg). 2 gói 4.600 won (2.300 won/gói).",
         es="La versión picante de temporada del The Mishi Bibimmyeon, lanzada por Harim el 1 de julio de 2024. La salsa mezcla cuatro chiles —bhut jolokia, habanero, cheongyang y vietnamita— con aros de chile, chile cheongyang, alga, sésamo y huevo en tiras. 140 g, 560 kcal, 1.390 mg de sodio (400 kcal y 993 mg por 100 g). Pack de dos 4.600 wones (2.300 cada uno)."),
       points=dict(ko=["세계 4대 고추 조합의 여름 한정 비빔면", "링고추·김·통깨·계란지단 5가지 토핑", "140g 560kcal·나트륨 1,390mg, 2입 4,600원"],
                   en=["Summer-limited bibimmyeon with a four-chili blend", "Five toppings including ring pepper, gim and egg", "140 g, 560 kcal, 1,390 mg sodium; two-pack ₩4,600"]),
       reviews=[("매운맛연구소", 4, 5, "첫맛은 달콤한데 뒷맛이 확 매워요. 신라면보다 위예요.", "Sweet at first, then seriously hot at the finish — hotter than Shin."),
                ("비빔면덕후", 4, 4, "면이 잘 안 불어서 마지막까지 탱글해요.", "The noodles hold their chew right to the end."),
                ("토핑러", 4, 3, "김과 계란지단 토핑이 꽤 쏠쏠해요.", "The gim and egg toppings add a nice touch.")]),

  dict(id="ottogi-old-rice-noodle-anchovy", ko="오뚜기 옛날 쌀국수 멸치맛",
       en="Ottogi Old-Style Rice Noodle Anchovy",
       brand_ko="오뚜기", brand_en="Ottogi", country="KR", cat="soup", formats=["cup"],
       poster="images/ottogi-old-rice-noodle-anchovy.jpg", posterFrom="G마켓 제품컷(오뚜기몰 공식 이미지)", tone="#2E7D4F",
       taste=dict(heat=1, salt=4, savor=4, nutty=1, sweet=1, body=3, noodle=3, arom=2),
       price=dict(bag=None, cup=1780), released="2024-12",
       desc=dict(
         ko="오뚜기가 2024년 12월 내놓은 '옛날 쌀국수' 컵라면의 멸치맛. 멸치맛 국물에 쌀국수면을 넣은 담백한 컵라면으로 오뚜기몰 정가 1,780원(온라인 최저 1,220원 안팎). 92g 315kcal·나트륨 1,630mg(100g당 342kcal·1,772mg). 1,780원(오뚜기몰).",
         en="The anchovy flavour of Ottogi's Old-Style Rice Noodle cup line, launched in December 2024. Light anchovy broth with rice noodles; ₩1,780 at Ottogi Mall (street price from about ₩1,220). 92 g, 315 kcal, 1,630 mg sodium (342 kcal and 1,772 mg per 100 g).",
         zh="不倒翁2024年12月推出的“古早米粉”杯面鳀鱼味。用鳀鱼汤配米线，口味清爽；不倒翁商城定价1,780韩元（网购最低约1,220韩元）。92克、315千卡、钠1,630毫克（每100克342千卡、1,772毫克）。",
         ja="オットギが2024年12月に発売した「昔の米麺」カップ麺のいりこ味。いりこ風味のあっさりしたスープにライスヌードルを合わせた一杯。オットギモール定価1,780ウォン（ネット最安1,220ウォン前後）。92g、315kcal、ナトリウム1,630mg（100gあたり342kcal・1,772mg）。",
         th="รสปลาเค็มของบะหมี่กึ่งสำเร็จรูปก๋วยเตี๋ยวข้าว 'Old-Style Rice Noodle' ที่อตโตกิออกเดือนธันวาคม 2024 น้ำซุปปลาเค็มกลมกล่อมกับเส้นข้าว ราคาห้างอตโตกิ 1,780 วอน (ออนไลน์เริ่มต้นราว 1,220 วอน) 92 ก. 315 กิโลแคลอรี โซเดียม 1,630 มก. (ต่อ 100 ก. 342 กิโลแคลอรี · 1,772 มก.)",
         vi="Vị cá cơm của dòng mì cốc gạo kiểu xưa nhà Ottogi, ra mắt tháng 12/2024. Nước dùng cá cơm thanh nhẹ với sợi mì gạo. Giá Ottogi Mall 1.780 won (giá ngoài từ khoảng 1.220 won). 92 g, 315 kcal, natri 1.630 mg (100 g: 342 kcal · 1.772 mg).",
         es="Sabor a anchoa de los fideos de arroz clásicos en vaso de Ottogi, lanzados en diciembre de 2024. Caldo ligero de anchoa con fideos de arroz; 1.780 wones en Ottogi Mall (desde unos 1.220 wones en línea). 92 g, 315 kcal, 1.630 mg de sodio (342 kcal y 1.772 mg por 100 g)."),
       points=dict(ko=["오뚜기 옛날 쌀국수 컵라면 멸치맛", "담백한 멸치 국물 + 쌀국수면", "92g 315kcal·나트륨 1,630mg, 1,780원"],
                   en=["Ottogi's Old-Style Rice Noodle cup, anchovy flavour", "Clean anchovy broth with rice noodles", "92 g, 315 kcal, 1,630 mg sodium; ₩1,780"]),
       reviews=[("담백파", 4, 2, "국물이 깔끔하고 부담 없어요.", "A clean, light broth that goes down easy."),
                ("쌀국수러버", 4, 3, "쌀국수면이라 부드럽고 목 넘김이 좋아요.", "The rice noodles are soft and slip down nicely."),
                ("해장러", 3, 2, "속은 편한데 양은 살짝 적어요.", "Gentle on the stomach, though the portion is small.")]),

  dict(id="ottogi-old-rice-noodle-kimchi", ko="오뚜기 옛날 쌀국수 김치맛",
       en="Ottogi Old-Style Rice Noodle Kimchi",
       brand_ko="오뚜기", brand_en="Ottogi", country="KR", cat="soup", formats=["cup"],
       poster="images/ottogi-old-rice-noodle-kimchi.jpg", posterFrom="G마켓 제품컷(오뚜기몰 공식 이미지)", tone="#C0392B",
       taste=dict(heat=3, salt=4, savor=4, nutty=1, sweet=1, body=3, noodle=3, arom=3),
       price=dict(bag=None, cup=1780), released="2024-12",
       desc=dict(
         ko="오뚜기 옛날 쌀국수 컵라면의 김치맛. 매콤한 김치 국물에 쌀국수면을 담은 컵라면으로 오뚜기몰 정가 1,780원(온라인 최저 1,220원 안팎). 92g 310kcal·나트륨 2,050mg(100g당 337kcal·2,228mg). 1,780원(오뚜기몰).",
         en="The kimchi flavour of Ottogi's Old-Style Rice Noodle cup line, launched in December 2024. A spicy kimchi broth with rice noodles; ₩1,780 at Ottogi Mall (from about ₩1,220 online). 92 g, 310 kcal, 2,050 mg sodium (337 kcal and 2,228 mg per 100 g).",
         zh="不倒翁2024年12月推出的“古早米粉”杯面泡菜味。微辣泡菜汤配米线；不倒翁商城定价1,780韩元（网购最低约1,220韩元）。92克、310千卡、钠2,050毫克（每100克337千卡、2,228毫克）。",
         ja="オットギが2024年12月に発売した「昔の米麺」カップ麺のキムチ味。辛口のキムチスープにライスヌードルを合わせた一杯。オットギモール定価1,780ウォン（ネット最安1,220ウォン前後）。92g、310kcal、ナトリウム2,050mg（100gあたり337kcal・2,228mg）。",
         th="รสกิมจิของบะหมี่กึ่งสำเร็จรูปก๋วยเตี๋ยวข้าว 'Old-Style Rice Noodle' ออตโตกิ น้ำซุปกิมจิเผ็ดร้อนกับเส้นข้าว ราคาห้างอตโตกิ 1,780 วอน (ออนไลน์เริ่มต้นราว 1,220 วอน) 92 ก. 310 กิโลแคลอรี โซเดียม 2,050 มก. (ต่อ 100 ก. 337 กิโลแคลอรี · 2,228 มก.)",
         vi="Vị kimchi của dòng mì cốc gạo kiểu xưa nhà Ottogi, ra mắt tháng 12/2024. Nước dùng kimchi cay với sợi mì gạo. Giá Ottogi Mall 1.780 won (từ khoảng 1.220 won trên mạng). 92 g, 310 kcal, natri 2.050 mg (100 g: 337 kcal · 2.228 mg).",
         es="Sabor a kimchi de los fideos de arroz clásicos en vaso de Ottogi, lanzados en diciembre de 2024. Caldo de kimchi picante con fideos de arroz; 1.780 wones en Ottogi Mall (desde unos 1.220 wones en línea). 92 g, 310 kcal, 2.050 mg de sodio (337 kcal y 2.228 mg por 100 g)."),
       points=dict(ko=["오뚜기 옛날 쌀국수 컵라면 김치맛", "매콤한 김치 국물 + 쌀국수면", "92g 310kcal·나트륨 2,050mg, 1,780원"],
                   en=["Ottogi's Old-Style Rice Noodle cup, kimchi flavour", "Spicy kimchi broth with rice noodles", "92 g, 310 kcal, 2,050 mg sodium; ₩1,780"]),
       reviews=[("김치덕후", 4, 3, "김치 국물이 칼칼해서 술안주로도 괜찮아요.", "The tangy kimchi broth works well as a late-night snack."),
                ("쌀국수러버", 4, 3, "국물이 멸치맛보다 진하고 매워요.", "The broth is deeper and spicier than the anchovy version."),
                ("해장러", 3, 2, "나트륨은 좀 있지만 맛은 중독성 있어요.", "A bit high in sodium, but the taste is moreish.")]),

  dict(id="gs25-paldo-jumbo-dosirak", ko="GS25 팔도점보도시락",
       en="GS25 Paldo Jumbo Dosirak",
       brand_ko="GS25", brand_en="GS25", country="KR", cat="soup", formats=["cup"],
       poster="images/gs25-paldo-jumbo-dosirak.jpg", posterFrom="한겨레 보도 사진(GS25 제공)", tone="#1B5FAA",
       taste=dict(heat=2, salt=5, savor=3, nutty=2, sweet=1, body=4, noodle=3, arom=2),
       price=dict(bag=None, cup=8500), released="2023-05-31",
       desc=dict(
         ko="GS25가 2023년 5월 31일 팔도 도시락을 8배로 키워 내놓은 대용량 컵라면. 면 사리 8개, 분말스프 3개, 건더기 2개가 들어가고 끓는 물 2,200ml가 필요하다. 729g 3,160kcal·나트륨 16,270mg(100g당 433kcal·2,232mg·1일 나트륨 기준치 814%). 8,500원.",
         en="A giant cup noodle from GS25 that scales up Paldo Dosirak about eightfold, launched on 31 May 2023. It packs eight noodle blocks, three soup sachets and two flake sachets, and needs 2,200 ml of boiling water. 729 g, 3,160 kcal, 16,270 mg sodium (433 kcal and 2,232 mg per 100 g — 814% of the daily sodium reference). ₩8,500.",
         zh="GS25于2023年5月31日把八道便当面放大约8倍推出的大容量杯面。内含8块面条、3包粉状汤料、2包蔬菜料，需2,200毫升沸水。729克、3,160千卡、钠16,270毫克（每100克433千卡、2,232毫克，为每日钠参考值的814%）。8,500韩元。",
         ja="GS25が2023年5月31日にパルド・ドシラクを約8倍にした大容量カップ麺。麺8玉、粉末スープ3袋、具2袋が入り、熱湯2,200mlが必要。729g、3,160kcal、ナトリウム16,270mg（100gあたり433kcal・2,232mg、1日のナトリウム基準値の814%）。8,500ウォン。",
         th="บะหมี่ก้อนยักษ์จาก GS25 ที่ขยาย พัลโด โทสิรัก ราว 8 เท่า วางขาย 31 พฤษภาคม 2023 ภายในมีเส้น 8 ก้อน ซองซุป 3 ซอง ผัก 2 ซอง ต้องใช้น้ำเดือด 2,200 มล. 729 ก. 3,160 กิโลแคลอรี โซเดียม 16,270 มก. (ต่อ 100 ก. 433 กิโลแคลอรี · 2,232 มก. = 814% ของค่าอ้างอิงโซเดียมต่อวัน) 8,500 วอน",
         vi="Mì hộp khổng lồ của GS25 phóng to Paldo Dosirak khoảng 8 lần, bán từ 31/5/2023. Gồm 8 vắt mì, 3 gói bột súp và 2 gói topping, cần 2.200 ml nước sôi. 729 g, 3.160 kcal, natri 16.270 mg (100 g: 433 kcal · 2.232 mg — 814% giá trị tham chiếu natri hằng ngày). 8.500 won.",
         es="Un vaso de fideos gigante de GS25 que multiplica por ocho el Paldo Dosirak, lanzado el 31 de mayo de 2023. Incluye ocho bloques de fideos, tres sobres de sopa y dos de verduras, y necesita 2.200 ml de agua hirviendo. 729 g, 3.160 kcal, 16.270 mg de sodio (433 kcal y 2.232 mg por 100 g; 814% de la referencia diaria). 8.500 wones."),
       points=dict(ko=["팔도 도시락 8배, 8.5인분 대용량 컵라면", "면 8개·스프 3개·건더기 2개, 물 2,200ml", "729g 3,160kcal·나트륨 16,270mg, 8,500원"],
                   en=["Eight times Paldo Dosirak — an 8.5-serving cup", "8 noodle blocks, 3 soups, 2 toppings; 2,200 ml water", "729 g, 3,160 kcal, 16,270 mg sodium; ₩8,500"]),
       reviews=[("먹방러", 4, 5, "혼자 다 먹으면 정말 배 터져요. 여럿이 나눠 먹기 좋아요.", "Eating it alone is a challenge — great to share."),
                ("짠맛주의", 3, 4, "스프 3개라 국물은 꽤 짜요. 물 양 꼭 지켜야 해요.", "Three soup sachets make it salty — measure the water."),
                ("가성비헌터", 4, 3, "8,500원에 이 양이면 가성비는 좋아요.", "For ₩8,500 the sheer amount is good value.")]),

  # ---------------------------------------------------------------
  # 일본 5종
  # ---------------------------------------------------------------
  dict(id="sanpo-yakibuta-ramen-kotteri-tonkotsu", ko="산포식품 야키부타 라멘 고테리 돈코츠오시",
       en="Sanpo Yakibuta Ramen Kotteri Tonkotsu Oshi",
       brand_ko="산포식품", brand_en="Sanpo Foods", country="JP", cat="soup", formats=["cup"],
       poster="images/sanpo-yakibuta-ramen-kotteri-tonkotsu.jpg", posterFrom="산포식품 공식 제품컷", tone="#1E7B45",
       taste=dict(heat=2, salt=4, savor=5, nutty=3, sweet=1, body=5, noodle=3, arom=3),
       price=dict(bag=None, cup=252), released="2026-12-07",
       desc=dict(
         ko="사가현 산포식품이 2026년 12월 7일 다시 내놓은 '야키부타 라멘(焼豚ラーメン)' 시리즈의 돈코츠 진하게 버전. 포크엑기스와 포크오일 배합을 늘려 돈골의 진한 맛을 강화했고 중세면에 차슈·네기 건더기가 들어간다. 82g(면 60g) 401kcal·나트륨 1,886mg(식염 4.8g×393·100g당 489kcal·2,300mg). 252엔(세전), 3분.",
         en="The rich tonkotsu edition of Sanpo Foods' Yakibuta Ramen line from Saga, re-released on 7 December 2026. More pork extract and pork oil deepen the broth, with medium-thin noodles, chashu and scallion. 82 g (60 g noodles), 401 kcal, 1,886 mg sodium (4.8 g salt × 393; 489 kcal and 2,300 mg per 100 g). ¥252 before tax, 3 minutes.",
         zh="佐贺县三宝食品于2026年12月7日重新推出的“叉烧拉面”系列浓郁豚骨版。增加猪肉提取物与猪油配比，强化豚骨浓香，配中细面、叉烧和葱。82克（面60克）、401千卡、钠1,886毫克（食盐4.8克×393；每100克489千卡、2,300毫克）。252日元（不含税），3分钟。",
         ja="佐賀のサンポー食品が2026年12月7日に再登場させた「焼豚ラーメン」シリーズのこってり豚骨版。ポークエキスとポークオイルの配合を見直し、豚骨の炊き出し感を強化。中細麺に焼豚・ねぎ。82g（めん60g）、401kcal、ナトリウム1,886mg（食塩相当量4.8g×393、100gあたり489kcal・2,300mg）。252円（税別）、3分。",
         th="รุ่นน้ำซุปโทนโกสึเข้มข้นของซีรีส์ Yakibuta Ramen จากซัมโปฟู้ดส์ จ.ซากะ กลับมาอีกครั้ง 7 ธันวาคม 2026 เพิ่มโพร์กเอ็กซ์แทรกต์และโพร์กออยล์ เส้นกลางเล็ก ใส่ชาชูและต้นหอม 82 ก. (เส้น 60 ก.) 401 กิโลแคลอรี โซเดียม 1,886 มก. (เกลือ 4.8 ก. × 393; ต่อ 100 ก. 489 กิโลแคลอรี · 2,300 มก.) 252 เยน (ก่อนภาษี) 3 นาที",
         vi="Phiên bản tonkotsu đậm đà của dòng Yakibuta Ramen nhà Sanpo Foods (Saga), tái phát hành ngày 7/12/2026. Tăng chiết xuất thịt heo và mỡ heo cho nước dùng đậm hơn, sợi mì trung bình nhỏ kèm chashu và hành lá. 82 g (mì 60 g), 401 kcal, natri 1.886 mg (muối 4,8 g × 393; 100 g: 489 kcal · 2.300 mg). 252 yên (chưa thuế), 3 phút.",
         es="La edición de tonkotsu intenso de la línea Yakibuta Ramen de Sanpo Foods (Saga), relanzada el 7 de diciembre de 2026. Más extracto y aceite de cerdo profundizan el caldo, con fideos medianos finos, chashu y cebolleta. 82 g (60 g de fideos), 401 kcal, 1.886 mg de sodio (4,8 g de sal × 393; 489 kcal y 2.300 mg por 100 g). 252 yenes sin impuestos, 3 minutos."),
       points=dict(ko=["산포식품 '야키부타 라멘' 돈코츠 진하게 버전", "돈골 감칠맛 강화 + 차슈·네기", "82g 401kcal·식염 4.8g, 252엔(세전)"],
                   en=["Sanpo's Yakibuta Ramen, extra-rich tonkotsu take", "Deeper pork bone broth with chashu and scallion", "82 g, 401 kcal, 4.8 g salt; ¥252 before tax"]),
       reviews=[("돈코츠러버", 4, 3, "국물이 진하고 돼지뼈 향이 확 올라와요.", "Deep broth with a strong pork-bone aroma."),
                ("큐슈라면팬", 4, 3, "사가현 라멘 특유의 부드러운 돈코츠 맛이에요.", "That soft Kyushu-style tonkotsu flavour."),
                ("라면탐정", 3, 3, "차슈 건더기는 작지만 국물이 알찬 편이에요.", "The chashu is small, but the soup is well built.")]),

  dict(id="myojo-chukazanmai-jukei-hanten-maratanmen", ko="명성 중화삼매 타테형빅 중경호텔 고다쿠산 마라탄멘",
       en="Myojo Chuka Zanmai Tate-gata Big Jukei Hanten Maratanmen",
       brand_ko="명성", brand_en="Myojo", country="JP", cat="soup", formats=["cup"],
       poster="images/myojo-chukazanmai-jukei-hanten-maratanmen.jpg", posterFrom="명성식품 공식 제품컷", tone="#B01E23",
       taste=dict(heat=4, salt=4, savor=5, nutty=2, sweet=2, body=4, noodle=4, arom=5),
       price=dict(bag=None, cup=328), released="2026-10-26",
       desc=dict(
         ko="중화삼매 탄생 45주년 기념작으로, 요코하마 중화가의 사천요리 노포 '중경호텔(重慶飯店)'이 감수한 컵면. 비프 베이스에 적미소·두반장을 더하고 화자오와 고추의 얼얼한 매운맛을 살렸다. 8종 건더기(닭완자·양배추·청경채·당근·표고·계란·숙주·파)와 별첨 화자오 향 조미료가 들어간다. 91g(면 65g) 352kcal·나트륨 2,672mg(식염 6.8g×393·100g당 387kcal·2,936mg). 328엔(세전), 2분, 뜨거운 물 400ml.",
         en="A cup marking Chuka Zanmai's 45th anniversary, supervised by Jukei Hanten — a long-running Sichuan restaurant in Yokohama's Chinatown. Beef-based soup with red miso and doubanjiang gets the tingle of Sichuan pepper and chili. Eight toppings (chicken dumpling, cabbage, bok choy, carrot, shiitake, egg, bean sprouts, scallion) plus a separate Sichuan-pepper aroma packet. 91 g (65 g noodles), 352 kcal, 2,672 mg sodium (6.8 g salt × 393; 387 kcal and 2,936 mg per 100 g). ¥328 before tax, 2 minutes, 400 ml water.",
         zh="纪念中华三昧诞生45周年的杯面，由横滨中华街四川老店“重庆饭店”监制。牛肉底汤加入红味噌与豆瓣酱，突出花椒与辣椒的麻辣。含8种配料（鸡肉丸、卷心菜、青江菜、胡萝卜、香菇、蛋、豆芽、葱）及另附花椒香气调料。91克（面65克）、352千卡、钠2,672毫克（食盐6.8克×393；每100克387千卡、2,936毫克）。328日元（不含税），2分钟，400毫升热水。",
         ja="中華三昧誕生45周年記念作。横浜中華街の四川料理老舗「重慶飯店」監修のカップ麺。ビーフベースに赤味噌と豆板醤を加え、花椒と唐辛子のしびれる辛さをきかせた。8種の具（鶏団子・キャベツ・チンゲン菜・にんじん・しいたけ・卵・もやし・ねぎ）と別添の花椒調味料付き。91g（めん65g）、352kcal、ナトリウム2,672mg（食塩相当量6.8g×393、100gあたり387kcal・2,936mg）。328円（税別）、2分、熱湯400ml。",
         th="คัพฉลองครบรอบ 45 ปีของ Chuka Zanmai ภายใต้การดูแลของ Jukei Hanten ร้านเสฉวนเก่าแก่ในไชน่าทาวน์โยโกฮามา น้ำซุปเนื้อใส่มิโสะแดงและโต้วป้านเจียง หอมชาเสฉวนและพริก 8 ชนิดเครื่องเคียง (ลูกชิ้นไก่ กะหล่ำปลี ผักกวางตุ้ง แครอท เห็ดหอม ไข่ ถั่วงอก ต้นหอม) พร้อมซองเครื่องเทศหอมชาเสฉวนแยก 91 ก. (เส้น 65 ก.) 352 กิโลแคลอรี โซเดียม 2,672 มก. (เกลือ 6.8 ก. × 393; ต่อ 100 ก. 387 กิโลแคลอรี · 2,936 มก.) 328 เยน (ก่อนภาษี) 2 นาที น้ำร้อน 400 มล.",
         vi="Mì cốc kỷ niệm 45 năm Chuka Zanmai, do nhà hàng Tứ Xuyên lâu đời Jukei Hanten ở phố Tàu Yokohama giám sát. Nước dùng thịt bò thêm miso đỏ và đậu tương cay, dậy mùi hạt tiêu Tứ Xuyên và ớt. 8 loại topping (viên thịt gà, bắp cải, cải thìa, cà rốt, nấm hương, trứng, giá đỗ, hành) kèm gói gia vị hạt tiêu riêng. 91 g (mì 65 g), 352 kcal, natri 2.672 mg (muối 6,8 g × 393; 100 g: 387 kcal · 2.936 mg). 328 yên (chưa thuế), 2 phút, 400 ml nước sôi.",
         es="Vaso por el 45.º aniversario de Chuka Zanmai, supervisado por Jukei Hanten, restaurante sichuanés de larga tradición en el barrio chino de Yokohama. Caldo de res con miso rojo y doubanjiang, con el hormigueo de la pimienta de Sichuan y el chile. Ocho ingredientes (albóndiga de pollo, col, col china, zanahoria, shiitake, huevo, brotes de soja, cebolleta) y un sobre aparte de aroma de pimienta. 91 g (65 g de fideos), 352 kcal, 2.672 mg de sodio (6,8 g de sal × 393; 387 kcal y 2.936 mg por 100 g). 328 yenes sin impuestos, 2 minutos, 400 ml de agua."),
       points=dict(ko=["중화삼매 45주년 × 중경호텔 감수 마라탄멘", "비프 베이스 + 적미소·두반장·화자오", "91g 352kcal·식염 6.8g, 328엔(세전)"],
                   en=["Chuka Zanmai 45th anniversary, supervised by Jukei Hanten", "Beef base with red miso, doubanjiang and Sichuan pepper", "91 g, 352 kcal, 6.8 g salt; ¥328 before tax"]),
       reviews=[("마라팬", 4, 4, "화자오 향이 진하고 건더기 8종이 정말 많아요.", "Strong Sichuan pepper aroma and eight generous toppings."),
                ("중화팬", 4, 3, "비프 베이스 국물이 깊고 면이 쫄깃해요.", "Deep beefy broth with springy noodles."),
                ("라면탐정", 4, 4, "365엔대 가격값은 하는 비빅 사이즈예요.", "A big cup that earns its ¥328.")]),

  dict(id="sugakiya-karame-no-karame-karakara-uo", ko="스가키야 신메노카라메 신신우오 라멘",
       en="Sugakiya Karame no Karame Karakara-uo Ramen",
       brand_ko="스가키야", brand_en="Sugakiya", country="JP", cat="soup", formats=["cup"],
       poster="images/sugakiya-karame-no-karame-karakara-uo.jpg", posterFrom="스가키야 공식 제품컷", tone="#151515",
       taste=dict(heat=5, salt=5, savor=5, nutty=3, sweet=2, body=5, noodle=4, arom=4),
       price=dict(bag=None, cup=358), released="2026-10-19",
       desc=dict(
         ko="도쿄 이시가미의 인기점 '멘도코로 이노쇼(麺処井の庄)'가 감수한 '신신우오(辛辛魚)' 시리즈 사상 가장 매운 '카라메노카라메' 버전(신辛 레벨 7.5). 돈코츠·어패류 베이스에 고추를 늘린 매운 오일을 넣고 별첨 특제 매운 어분을 더했다. 138g(면 75g) 495kcal·나트륨 2,633mg(식염 6.7g×393·100g당 359kcal·1,908mg). 358엔(세전), 4분, 뜨거운 물 420ml.",
         en="The hottest entry yet in the Karakara-uo (Shin Shin Uo) series supervised by Tokyo's Inoshō ramen shop — a 'karame no karame' version at spice level 7.5. Pork bone and seafood broth gets extra chili oil and a separate spicy fish powder sachet. 138 g (75 g noodles), 495 kcal, 2,633 mg sodium (6.7 g salt × 393; 359 kcal and 1,908 mg per 100 g). ¥358 before tax, 4 minutes, 420 ml water.",
         zh="由东京石神井人气店“面处井之庄”监制的“辛辛鱼”系列史上最辣版本（辛辛等级7.5）。豚骨与海鲜汤底加入加量辣椒的辣油，并附特制辣鱼粉。138克（面75克）、495千卡、钠2,633毫克（食盐6.7克×393；每100克359千卡、1,908毫克）。358日元（不含税），4分钟，420毫升热水。",
         ja="東京・石神井の「麺処井の庄」監修「辛辛魚」シリーズ史上最も辛い「辛めの辛め」版（辛辛レベル7.5）。豚骨・魚介ベースに唐辛子を増やした辛味オイルを加え、別添の特製辛魚粉付き。138g（めん75g）、495kcal、ナトリウム2,633mg（食塩相当量6.7g×393、100gあたり359kcal・1,908mg）。358円（税別）、4分、熱湯420ml。",
         th="รุ่นเผ็ดที่สุดในซีรีส์ Karakara-uo (Shin Shin Uo) ภายใต้การดูแลของร้าน Inoshō ย่านอิชิกามิ โตเกียว ระดับความเผ็ด 7.5 น้ำซุปโทนโกสึผสมทะเล ใส่น้ำมันพริกเพิ่มและผงปลาเผ็ดสูตรพิเศษแยกซอง 138 ก. (เส้น 75 ก.) 495 กิโลแคลอรี โซเดียม 2,633 มก. (เกลือ 6.7 ก. × 393; ต่อ 100 ก. 359 กิโลแคลอรี · 1,908 มก.) 358 เยน (ก่อนภาษี) 4 นาที น้ำร้อน 420 มล.",
         vi="Phiên bản cay nhất trong dòng Karakara-uo (Shin Shin Uo) do quán Inoshō ở Ishikami, Tokyo giám sát — cấp cay 7,5. Nước dùng xương heo hòa hải sản thêm dầu ớt cay và gói bột cá cay riêng. 138 g (mì 75 g), 495 kcal, natri 2.633 mg (muối 6,7 g × 393; 100 g: 359 kcal · 1.908 mg). 358 yên (chưa thuế), 4 phút, 420 ml nước sôi.",
         es="La versión más picante de la serie Karakara-uo (Shin Shin Uo), supervisada por la ramenya Inoshō de Ishikami (Tokio): nivel de picante 7,5. Caldo de cerdo y marisco con aceite de chile extra y un sobre aparte de polvo de pescado picante. 138 g (75 g de fideos), 495 kcal, 2.633 mg de sodio (6,7 g de sal × 393; 359 kcal y 1.908 mg por 100 g). 358 yenes sin impuestos, 4 minutos, 420 ml de agua."),
       points=dict(ko=["신신우오 역대 최고 매운맛(레벨 7.5)", "돈코츠·어패 + 고추 오일·별첨 매운 어분", "138g 495kcal·식염 6.7g, 358엔(세전)"],
                   en=["Hottest Karakara-uo ever (spice level 7.5)", "Pork-seafood broth with chili oil and spicy fish powder", "138 g, 495 kcal, 6.7 g salt; ¥358 before tax"]),
       reviews=[("매운맛연구소", 5, 5, "정말 맵지만 감칠맛이 살아 있어서 계속 손이 가요.", "Brutally hot, yet the umami keeps you going back."),
                ("스가키야팬", 4, 4, "면이 굵고 쫄깃해서 국물과 잘 어울려요.", "Thick springy noodles match the rich broth."),
                ("위장주의", 3, 5, "맵찔이는 각오해야 해요. 국물 남기면 나트륨이 덜해요.", "Not for the faint-hearted — leave some broth for less sodium.")]),

  dict(id="lawson-kaisen-chige-ramen", ko="로손 해물 치게라멘",
       en="Lawson Kaisen Chige Ramen",
       brand_ko="로손", brand_en="Lawson", country="JP", cat="soup", formats=["cup"],
       poster="images/lawson-kaisen-chige-ramen.jpg", posterFrom="로손 제품컷(hikaku.fun 수록)", tone="#C0392B",
       taste=dict(heat=3, salt=4, savor=4, nutty=1, sweet=1, body=4, noodle=3, arom=3),
       price=dict(bag=None, cup=179), released="2026-11-03",
       desc=dict(
         ko="일청식품이 제조하는 로손 PB '3つ星ローソン' 컵라면. 포크 베이스에 해물의 감칠맛과 김치의 매운맛을 살린 얼큰한 치게 국물이다. 64g(면 50g) 296kcal·나트륨 1,729mg(식염 4.4g×393·100g당 463kcal·2,702mg). 179엔(세후·세전 166엔).",
         en="A Lawson private-brand '3-Star Lawson' cup made by Nissin: a pork-based broth with seafood umami and a gently fiery kimchi chige kick. 64 g (50 g noodles), 296 kcal, 1,729 mg sodium (4.4 g salt × 393; 463 kcal and 2,702 mg per 100 g). ¥179 tax included (¥166 before tax).",
         zh="日清食品为罗森自有品牌“3星罗森”制造的杯面。猪骨底汤加上海鲜鲜味与泡菜的微辣，形成微辣海鲜部队锅风味汤头。64克（面50克）、296千卡、钠1,729毫克（食盐4.4克×393；每100克463千卡、2,702毫克）。179日元（含税，不含税166日元）。",
         ja="日清食品が製造するローソンPB「3つ星ローソン」のカップ麺。ポークベースに海鮮の旨みとキムチの辛みをきかせたピリ辛チゲスープ。64g（めん50g）、296kcal、ナトリウム1,729mg（食塩相当量4.4g×393、100gあたり463kcal・2,702mg）。179円（税込・税別166円）。",
         th="คัพแบรนด์ własny ของลอว์สัน '3-Star Lawson' ผลิตโดยนิสชิน น้ำซุปโพร์กผสมความอร่อยจากทะเลและความเผ็ดของกิมจิแบบชิเก้ 64 ก. (เส้น 50 ก.) 296 กิโลแคลอรี โซเดียม 1,729 มก. (เกลือ 4.4 ก. × 393; ต่อ 100 ก. 463 กิโลแคลอรี · 2,702 มก.) 179 เยน (รวมภาษี, ก่อนภาษี 166 เยน)",
         vi="Mì cốc nhãn riêng '3-Star Lawson' của Lawson do Nissin sản xuất. Nước dùng từ thịt heo kết hợp vị hải sản và độ cay nhẹ của kimchi kiểu chige. 64 g (mì 50 g), 296 kcal, natri 1.729 mg (muối 4,4 g × 393; 100 g: 463 kcal · 2.702 mg). 179 yên (đã gồm thuế, chưa thuế 166 yên).",
         es="Vaso de marca blanca '3-Star Lawson' de Lawson, fabricado por Nissin: caldo de cerdo con umami de marisco y un toque ligeramente picante de kimchi al estilo chige. 64 g (50 g de fideos), 296 kcal, 1.729 mg de sodio (4,4 g de sal × 393; 463 kcal y 2.702 mg por 100 g). 179 yenes con impuestos (166 sin ellos)."),
       points=dict(ko=["로손 PB 3つ星ローソン 해물 치게라멘(일청 제조)", "해물 감칠맛 + 김치 매운맛의 얼큰한 국물", "64g 296kcal·식염 4.4g, 179엔(세후)"],
                   en=["Lawson PB '3-Star Lawson' seafood chige ramen (Nissin-made)", "Seafood umami with a mild kimchi heat", "64 g, 296 kcal, 4.4 g salt; ¥179 tax included"]),
       reviews=[("김치찌개팬", 4, 3, "해물맛이 은은하게 나고 김치 매운맛이 딱 좋아요.", "Subtle seafood note with just-right kimchi heat."),
                ("가성비헌터", 4, 2, "179엔에 이 국물이면 편의점 PB 중 상급이에요.", "For ¥179 this is a strong convenience-store cup."),
                ("매운맛연구소", 3, 2, "맵기는 약한 편이라 매운맛 기대하면 아쉬워요.", "Mild — don't expect real heat.")]),

  dict(id="nissin-wagyumafia-ultra-raoh-seafood", ko="닛신 WAGYUMAFIA ULTRA 라왕 WAGYU SEAFOOD",
       en="Nissin WAGYUMAFIA ULTRA Raoh WAGYU Seafood",
       brand_ko="닛신", brand_en="Nissin", country="JP", cat="soup", formats=["cup"],
       poster="images/nissin-wagyumafia-ultra-raoh-seafood.jpg", posterFrom="닛신식품 공식 제품컷", tone="#1A1A1A",
       taste=dict(heat=2, salt=4, savor=5, nutty=4, sweet=2, body=5, noodle=4, arom=4),
       price=dict(bag=None, cup=368), released="2026-10-19",
       desc=dict(
         ko="고급 와규 다이닝 'WAGYUMAFIA'가 감수한 ULTRA 라왕 2탄. 소 지고유(牛白湯) 베이스에 와규 지방의 고소함, 해산물 감칠맛, 양파 단맛을 더하고 별첨 스파이시 유자 페이스트가 들어간다. 101g(면 75g) 405kcal·나트륨 2,162mg(식염 5.5g×393·100g당 401kcal·2,141mg). 368엔(세전), 뜨거운 물 400ml.",
         en="The second ULTRA Raoh cup supervised by the premium wagyu dining brand WAGYUMAFIA. A beef paitan base brings wagyu fat richness, seafood umami and onion sweetness, with a separate spicy yuzu paste. 101 g (75 g noodles), 405 kcal, 2,162 mg sodium (5.5 g salt × 393; 401 kcal and 2,141 mg per 100 g). ¥368 before tax, 400 ml water.",
         zh="高端和牛餐饮品牌WAGYUMAFIA监制的ULTRA拉王第二弹。牛白汤底加入和牛油脂的香浓、海鲜鲜味与洋葱甜味，并附独立香辣柚子酱。101克（面75克）、405千卡、钠2,162毫克（食盐5.5克×393；每100克401千卡、2,141毫克）。368日元（不含税），400毫升热水。",
         ja="高級和牛ダイニング「WAGYUMAFIA」監修のULTRAラ王第2弾。牛白湯ベースに和牛脂のコク、シーフードのうまみ、たまねぎの甘みを加え、別添のスパイシー柚子ペースト付き。101g（めん75g）、405kcal、ナトリウム2,162mg（食塩相当量5.5g×393、100gあたり401kcal・2,141mg）。368円（税別）、熱湯400ml。",
         th="คัพ ULTRA Raoh รุ่นที่ 2 ภายใต้การดูแลของ WAGYUMAFIA แบรนด์ห้องอาหารวากิวพรีเมียม น้ำซุปเนื้อขาว (ไทปัน) ผสมความมันหอมของวากิว ความอร่อยของทะเล ความหวานของหัวหอม พร้อมยูซุเผ็ดแยกซอง 101 ก. (เส้น 75 ก.) 405 กิโลแคลอรี โซเดียม 2,162 มก. (เกลือ 5.5 ก. × 393; ต่อ 100 ก. 401 กิโลแคลอรี · 2,141 มก.) 368 เยน (ก่อนภาษี) น้ำร้อน 400 มล.",
         vi="Mì cốc ULTRA Raoh thứ hai do thương hiệu nhà hàng wagyu cao cấp WAGYUMAFIA giám sát. Nước dùng thịt bò trắng (paitan) kết hợp độ béo của mỡ wagyu, vị hải sản và vị ngọt hành tây, kèm gói bột yuzu cay riêng. 101 g (mì 75 g), 405 kcal, natri 2.162 mg (muối 5,5 g × 393; 100 g: 401 kcal · 2.141 mg). 368 yên (chưa thuế), 400 ml nước sôi.",
         es="El segundo vaso ULTRA Raoh supervisado por WAGYUMAFIA, marca de alta cocina de wagyu. Base de caldo de res estilo paitan con la untuosidad de la grasa de wagyu, umami de marisco y dulzor de cebolla, más una pasta aparte de yuzu picante. 101 g (75 g de fideos), 405 kcal, 2.162 mg de sodio (5,5 g de sal × 393; 401 kcal y 2.141 mg por 100 g). 368 yenes sin impuestos, 400 ml de agua."),
       points=dict(ko=["WAGYUMAFIA 감수 ULTRA 라왕 2탄", "소 지고유 + 와규 지방 + 해산물·유자 페이스트", "101g 405kcal·식염 5.5g, 368엔(세전)"],
                   en=["WAGYUMAFIA-supervised ULTRA Raoh, second edition", "Beef paitan with wagyu fat, seafood and yuzu paste", "101 g, 405 kcal, 5.5 g salt; ¥368 before tax"]),
       reviews=[("라멘덕후", 4, 4, "국물이 진하고 유자 향이 뒤에서 은은하게 올라와요.", "Rich broth with a gentle yuzu lift at the end."),
                ("면치기장인", 4, 3, "노ンフライ 중세면이라 식감이 좋아요.", "The non-fried noodles have great bite."),
                ("가성비헌터", 3, 3, "397엔 세후는 부담되지만 한 번은 먹어볼 만해요.", "Pricier after tax, but worth trying once.")]),

  # ---------------------------------------------------------------
  # 해외 5종 (중량 외 열량·나트륨 미확인 → PER100 제외)
  # ---------------------------------------------------------------
  dict(id="laoxiezhen-ginseng-chicken-noodle-tw", ko="일도잔×노협진 인삼치킨면",
       en="I-Du-Zan x Lao Xie Zhen Ginseng Chicken Noodle",
       brand_ko="웨이리×노협진", brand_en="Wei Lih x Lao Xie Zhen", country="TW", cat="soup", formats=["cup"],
       poster="images/laoxiezhen-ginseng-chicken-noodle-tw.jpg", posterFrom="제품 실사 컷(바하무트 리뷰)", tone="#D98A1C",
       taste=dict(heat=1, salt=4, savor=5, nutty=1, sweet=1, body=4, noodle=3, arom=3),
       price=dict(bag=None, cup=75), released="2026-12-02",
       desc=dict(
         ko="대만 패밀리마트 전점 독점으로 2026년 12월 2일 출시된 웨이리 '일도잔(一度贊)'과 노협진(老協珍)의 컵라면. 노협진 인삼정 10ml 패킷이 따로 들어가 그대로 마시거나 국물에 넣고, 큼직한 닭고기와 인삼 향이 특징이다. NT$75, 뜨거운 물 5분. 중량·열량·나트륨 미확인.",
         en="A FamilyMart Taiwan exclusive launched on 2 December 2026, teaming Wei Lih's I-Du-Zan line with Lao Xie Zhen. A separate 10 ml ginseng essence sachet can be drunk alone or poured into the soup, alongside a large piece of chicken and a ginseng-scented broth. NT$75, 5 minutes with boiling water. Weight, calories and sodium not confirmed.",
         zh="台湾全家便利商店全店独家、2026年12月2日上市的维力“一度赞”与老协珍联名杯面。另附10毫升老协珍人参精，可直接饮用或加入汤中，配大块鸡肉与参香汤头。NT$75，热水冲泡5分钟。重量、热量、钠未确认。",
         ja="台湾ファミリーマート全店限定で2026年12月2日に発売されたウィリ「一度賛」と老協珍のコラボカップ麺。老協珍の人蔘エキス10mlパックが別添され、そのまま飲むかスープに入れる。大きな鶏肉と人蔘の香りが特徴。NT$75、熱湯5分。内容量・カロリー・ナトリウム未確認。",
         th="คัพความร่วมมือระหว่าง Wei Lih I-Du-Zan กับ Lao Xie Zhen ขายเฉพาะที่ FamilyMart ไต้หวันทุกสาขา ตั้งแต่ 2 ธันวาคม 2026 มีซองยาจีน人参สกัด 10 มล. แยกมา ดื่มตรง ๆ หรือเทลงซุปก็ได้ เนื้อไก่ชิ้นใหญ่และกลิ่นโสม NT$75 แช่น้ำร้อน 5 นาที น้ำหนัก กิโลแคลอรี โซเดียม ยังไม่ยืนยัน",
         vi="Mì cốc hợp tác giữa dòng I-Du-Zan của Wei Lih và Lao Xie Zhen, bán độc quyền tại FamilyMart Đài Loan từ 2/12/2026. Kèm gói tinh chất sâm 10 ml riêng, uống trực tiếp hoặc cho vào nước dùng; có thịt gà miếng lớn và mùi sâm đặc trưng. NT$75, ngâm nước sôi 5 phút. Khối lượng, năng lượng, natri chưa xác nhận.",
         es="Vaso exclusivo de FamilyMart Taiwán, lanzado el 2 de diciembre de 2026, fruto de la colaboración entre la línea I-Du-Zan de Wei Lih y Lao Xie Zhen. Incluye un sobre aparte de 10 ml de esencia de ginseng, que puede beberse solo o verterse en el caldo, con un buen trozo de pollo y aroma a ginseng. NT$75, 5 minutos con agua hirviendo. Peso, calorías y sodio sin confirmar."),
       points=dict(ko=["웨이리 일도잔 × 노협진 인삼정 10ml 컵라면", "패밀리마트 단독, 큼직한 닭고기 + 인삼 향", "NT$75 · 중량·열량·나트륨 미확인"],
                   en=["Wei Lih I-Du-Zan × Lao Xie Zhen with 10 ml ginseng essence", "FamilyMart exclusive; big chicken piece and ginseng aroma", "NT$75; weight, calories and sodium not confirmed"]),
       reviews=[("인삼러버", 4, 3, "인삼정을 국물에 넣으니 향이 확 좋아져요.", "Adding the ginseng sachet lifts the aroma."),
                ("대만편의점", 3, 3, "NT$75면 편의점 컵라면 중 비싼 편이에요.", "At NT$75 it is pricey for a convenience-store cup."),
                ("국물파", 4, 2, "닭고기가 큼직해서 씹는 맛이 있어요.", "The chicken piece is big and meaty.")]),

  dict(id="masterspicy-green-pepper-clam-soup-noodle-tw", ko="대사형 소혼면포 청화자오 바지락 탕면",
       en="Master Spicy Green Sichuan Pepper & Clam Soup Noodles",
       brand_ko="대사형 소혼면포", brand_en="Master Spicy", country="TW", cat="soup", formats=["bag"],
       poster="images/masterspicy-green-pepper-clam-soup-noodle-tw.jpg", posterFrom="PChome 제품컷", tone="#2E6B4F",
       taste=dict(heat=1, salt=4, savor=5, nutty=2, sweet=1, body=4, noodle=4, arom=5),
       price=dict(bag=89, cup=None), released="2026-12",
       desc=dict(
         ko="대만 '대사형 소혼면포'가 2026년 12월 내놓은 첫 퀵쿡 탕면. 바지락 감칠맛에 새우분·가쓰오·버섯 향을 더하고 160℃ 기름에 우린 청·홍화자오 오일을 별첨한다. 2.4mm 일조 비유탕면에 다시마·두부 건더기. 107.5g(면 85g)·3입 NT$268(개당 약 89타이위안, 정가 320). 열량·나트륨 미확인. 4~5분.",
         en="The first quick-cook soup noodle from Taiwan's Master Spicy, launched in December 2026. Clam umami is layered with shrimp powder, bonito and mushroom notes, plus a separate green-and-red Sichuan pepper oil steeped at 160°C. 2.4 mm sun-dried non-fried noodles with kelp and tofu bits. 107.5 g (85 g noodles), three-pack NT$268 (about NT$89 each). Calories and sodium not confirmed. 4–5 minutes.",
         zh="台湾“大师兄销魂面铺”2026年12月推出的首款快煮汤面。蛤蜊鲜味融合虾粉、柴鱼与菇香，另附以160℃热油萃取的青红花椒油。2.4毫米日晒非油炸面，配海带芽与豆腐丁。107.5克（面85克）、3包NT$268（每包约89元，原价320）。热量、钠未确认。煮4~5分钟。",
         ja="台湾「大師兄銷魂麺舖」が2026年12月に出した初のクイック調理スープ麺。あさりの旨みにエビ粉・鰹節・きのこの香りを重ね、160℃の油で抽出した青・赤花椒オイルを別添。2.4mmの天日乾燥ノンフライ麺にわかめと豆腐。107.5g（めん85g）、3袋NT$268（1袋約89台湾ドル、定価320）。カロリー・ナトリウム未確認。4〜5分。",
         th="บะหมี่น้ำซุปกึ่งสำเร็จรูปชามแรกของ Master Spicy ไต้หวัน ออกเดือนธันวาคม 2026 รสหวานสดของหอยลายผสมผงกุ้ง โบนิตโตะ และเห็ด พร้อมน้ำมันชาเสฉวนเขียว-แดงสกัดด้วยน้ำมันร้อน 160°C เส้นไม่ทอดตากแดด 2.4 มม. ใส่สาหร่ายและเต้าหู้ 107.5 ก. (เส้น 85 ก.) 3 ซอง NT$268 (ซองละราว 89 ดอลลาร์ไต้หวัน) กิโลแคลอรี โซเดียม ยังไม่ยืนยัน ต้ม 4-5 นาที",
         vi="Mì nước dùng ăn nhanh đầu tiên của Master Spicy (Đài Loan), ra mắt tháng 12/2026. Vị ngọt của nghêu hòa với bột tôm, cá bào và nấm, kèm dầu hạt tiêu Tứ Xuyên xanh-đỏ chiết xuất ở 160°C. Sợi mì không chiên phơi nắng 2,4 mm, ăn kèm rong biển và đậu phụ. 107,5 g (mì 85 g), 3 gói NT$268 (khoảng 89 TWD/gói). Năng lượng, natri chưa xác nhận. 4–5 phút.",
         es="El primer fideo de sopa de cocción rápida de Master Spicy (Taiwán), lanzado en diciembre de 2026. El umami de la almeja se combina con polvo de gamba, bonito y setas, más un aceite de pimienta de Sichuan verde y roja infusionado a 160 °C. Fideos no fritos secados al sol de 2,4 mm con alga y tofu. 107,5 g (85 g de fideos), tres bolsas NT$268 (unos NT$89 cada una). Calorías y sodio sin confirmar. 4–5 minutos."),
       points=dict(ko=["대사형 소혼면포 첫 퀵쿡 탕면", "바지락·새우분·가쓰오 + 청홍 화자오 오일", "107.5g · 3입 NT$268 · 열량·나트륨 미확인"],
                   en=["Master Spicy's first quick-cook soup noodle", "Clam, shrimp and bonito with green-red Sichuan pepper oil", "107.5 g; 3-pack NT$268; calories and sodium not confirmed"]),
       reviews=[("화자오팬", 4, 4, "청화자오 향이 아주 산뜻하고 맵지 않아 좋아요.", "The green Sichuan pepper aroma is fresh and not heavy on heat."),
                ("바지락러버", 4, 3, "바지락 국물이 진하고 다시마가 씹혀요.", "Deep clam broth with kelp to chew."),
                ("비건주의", 3, 3, "가격은 좀 있지만 면발이 정말 쫄깃해요.", "A bit pricey, but the noodles are excellent.")]),

  dict(id="jif-hot-honey-peanut-butter-noodles-us", ko="Jif 핫 허니 피넛버터 스터프라이 누들 (미국)",
       en="Jif Hot Honey Peanut Butter Stir-Fry Style Noodles (US)",
       brand_ko="Jif", brand_en="Jif", country="US", cat="stir", formats=["cup"],
       poster="images/jif-hot-honey-peanut-butter-noodles-us.jpg", posterFrom="Jif 공식 제품컷", tone="#E87722",
       taste=dict(heat=2, salt=4, savor=4, nutty=5, sweet=4, body=4, noodle=3, arom=3),
       price=dict(bag=None, cup=1.97), released="2026-11",
       desc=dict(
         ko="Jif가 2026년 가을 내놓은 스터프라이 누들 세 번째 맛. 땅콩버터에 꿀과 고추의 매운맛을 더해 달콤·매콤·고소한 소스를 냈고 전자레인지 3분이면 된다. 75g(2.65oz)·단백질 9g. 1.97달러(유통 약 3.50달러). 열량·나트륨 미확인.",
         en="The third flavour of Jif's Stir-Fry Style Noodles line, rolled out in autumn 2026. Peanut butter gets honey and a mild chili burn for a sweet, spicy, nutty sauce, ready in three microwave minutes. 75 g (2.65 oz), 9 g protein. $1.97 (about $3.50 at other retailers). Calories and sodium not confirmed.",
         zh="Jif于2026年秋季推出的炒面系列第三款口味。花生酱加入蜂蜜与辣椒的微辣，做出甜辣香浓的酱汁，微波3分钟即可。75克（2.65盎司）、蛋白质9克。1.97美元（其他渠道约3.50美元）。热量、钠未确认。",
         ja="Jifが2026年秋に投入した「Stir-Fry Style Noodles」の第3の味。ピーナッツバターに蜂蜜と唐辛子の辛みを加えた甘辛コクソースで、電子レンジ3分。75g（2.65oz）、たんぱく質9g。1.97ドル（他店では約3.50ドル）。カロリー・ナトリウム未確認。",
         th="รสที่ 3 ของไลน์ Stir-Fry Style Noodles จาก Jif ออกช่วงฤดูใบไม้ร่วง 2026 เอาซอสถั่วลิสงผสมน้ำผึ้งและพริกเผ็ดเบา ๆ รสหวานเค็มมัน warmed ในไมโครเวฟ 3 นาที 75 ก. (2.65 ออนซ์) โปรตีน 9 ก. 1.97 ดอลลาร์ (ร้านอื่นราว 3.50 ดอลลาร์) กิโลแคลอรี โซเดียม ยังไม่ยืนยัน",
         vi="Hương vị thứ ba trong dòng Stir-Fry Style Noodles của Jif, ra mắt mùa thu 2026. Bơ đậu phộng kết hợp mật ong và vị cay nhẹ tạo sốt ngọt-cay-béo, chỉ cần 3 phút vi sóng. 75 g (2,65 oz), 9 g đạm. 1,97 USD (cửa hàng khác khoảng 3,50 USD). Năng lượng, natri chưa xác nhận.",
         es="El tercer sabor de la línea Stir-Fry Style Noodles de Jif, lanzado en otoño de 2026. La crema de cacahuete se combina con miel y un toque de chile para una salsa dulce, picante y con frutos secos, lista en tres minutos de microondas. 75 g (2,65 oz), 9 g de proteína. 1,97 dólares (unos 3,50 en otros comercios). Calorías y sodio sin confirmar."),
       points=dict(ko=["Jif 스터프라이 누들 세 번째 맛 '핫 허니'", "피넛버터 + 꿀 + 고추의 달콤 매콤 소스", "75g·단백질 9g·$1.97 · 열량·나트륨 미확인"],
                   en=["Jif Stir-Fry Style Noodles, third flavour 'Hot Honey'", "Peanut butter, honey and chili — sweet and spicy", "75 g, 9 g protein, $1.97; calories and sodium not confirmed"]),
       reviews=[("땅콩버터팬", 4, 3, "고소한데 끝에 살짝 매콤해서 중독돼요.", "Nutty with a little heat at the finish — moreish."),
                ("미국라면러", 3, 2, "꿀이 들어가서 단맛이 꽤 강한 편이에요.", "The honey makes it noticeably sweet."),
                ("微波팬", 4, 2, "전자레인지 3분이면 끝이라 편해요.", "Three microwave minutes and it's done.")]),

  dict(id="kraft-cheesy-ramen-spicy-us", ko="크래프트 맥앤치즈 치지 라멘 스파이시 (미국)",
       en="Kraft Mac & Cheese Cheesy Ramen Spicy (US)",
       brand_ko="크래프트", brand_en="Kraft", country="US", cat="stir", formats=["cup"],
       poster="images/kraft-cheesy-ramen-spicy-us.jpg", posterFrom="Kraft 보도자료 제품컷", tone="#1E4E9C",
       taste=dict(heat=3, salt=4, savor=5, nutty=2, sweet=2, body=5, noodle=3, arom=2),
       price=dict(bag=None, cup=2.99), released="2027-04",
       desc=dict(
         ko="크래프트 맥앤치즈가 약 20년 만에 새 카테고리로 2026년 10월 6일 발표한 치지 라멘(Pork·Chicken·Spicy 3종)의 매운맛. 전자레인지 전용 용기로 3분 30초면 되고 인공향료·방부제·색소를 쓰지 않았으며 단백질 9g. 90g(3.2oz), 2.99달러. 2027년 초 전국 출시 예정(보도상 4월). 열량·나트륨 미확인.",
         en="The Spicy variety of Kraft Mac & Cheese Cheesy Ramen — the brand's first new category in nearly 20 years, announced on 6 October 2026 alongside Chicken and Pork. A microwavable bowl ready in 3.5 minutes with no artificial flavours, preservatives or dyes, and 9 g of protein. 90 g (3.2 oz), $2.99. Due nationwide in early 2027 (reports point to April). Calories and sodium not confirmed.",
         zh="卡夫通心粉奶酪近20年来首次进军新品类，于2026年10月6日公布芝士拉面（猪肉、鸡肉、香辣三款），这是其中的香辣味。微波碗装3分30秒即可，无人工香料、防腐剂和色素，蛋白质9克。90克（3.2盎司），2.99美元。预计2027年初全美上市（报道称4月）。热量、钠未确认。",
         ja="クラフト・マカロニ＆チーズが約20年ぶりの新カテゴリーとして2026年10月6日に発表した「Cheesy Ramen」（Pork・Chicken・Spicyの3種）の辛口。電子レンジ容器で3分30秒、人工香料・保存料・着色料不使用、たんぱく質9g。90g（3.2oz）、2.99ドル。2027年初頭に全米発売予定（報道では4月）。カロリー・ナトリウム未確認。",
         th="รสเผ็ดของ Kraft Mac & Cheese Cheesy Ramen ที่เปิดตัวเมื่อ 6 ตุลาคม 2026 เป็นหมวดหมู่ใหม่ครั้งแรกในรอบเกือบ 20 ปี (มี Pork Chicken Spicy) ภาชนะสำหรับไมโครเวฟ 3 นาที 30 วินาที ไม่ใช้วัตถุเจือปนกลิ่น รส สารกันบูด หรือสี โปรตีน 9 ก. 90 ก. (3.2 ออนซ์) 2.99 ดอลลาร์ วางขายทั่วสหรัฐต้นปี 2027 (ข่าวระบุเมษายน) กิโลแคลอรี โซเดียม ยังไม่ยืนยัน",
         vi="Phiên bản cay của Kraft Mac & Cheese Cheesy Ramen — hạng mục mới đầu tiên của hãng sau gần 20 năm, công bố ngày 6/10/2026 cùng Chicken và Pork. Hộp dùng lò vi sóng 3,5 phút, không hương liệu nhân tạo, chất bảo quản hay phẩm màu, 9 g đạm. 90 g (3,2 oz), 2,99 USD. Dự kiến bán toàn quốc đầu năm 2027 (báo chí nói tháng 4). Năng lượng, natri chưa xác nhận.",
         es="La variedad Spicy de Kraft Mac & Cheese Cheesy Ramen, la primera categoría nueva de la marca en casi 20 años, anunciada el 6 de octubre de 2026 junto a Chicken y Pork. Cuenco para microondas listo en 3,5 minutos, sin sabores artificiales, conservantes ni colorantes, con 9 g de proteína. 90 g (3,2 oz), 2,99 dólares. A la venta en todo el país a principios de 2027 (la prensa apunta a abril). Calorías y sodio sin confirmar."),
       points=dict(ko=["크래프트 맥앤치즈 첫 치지 라멘(스파이시)", "전자레인지 3분 30초, 인공첨가물 0", "90g·$2.99·2027년 초 출시 예정 · 열량·나트륨 미확인"],
                   en=["Kraft Mac & Cheese's first cheesy ramen, Spicy", "3.5 microwave minutes, no artificial flavours or dyes", "90 g, $2.99, due early 2027; calories and sodium not confirmed"]),
       reviews=[("치즈덕후", 4, 3, "크래프트 치즈맛에 매운맛이라니 궁금해요.", "Kraft cheese with heat — definitely curious."),
                ("미국라면러", 3, 2, "용기면치곤 가격이 좀 있는 편이에요.", "A bit pricey for an instant bowl."),
                ("微波팬", 4, 2, "전자레인지 3분 30초라는 점이 편해요.", "3.5 minutes in the microwave is handy.")]),

  dict(id="mama-ok-rose-high-fiber-th", ko="마마 OK 로제 하이 파이버 (태국)",
       en="MAMA OK ROSE' High Fiber (Thailand)",
       brand_ko="마마", brand_en="Mama", country="TH", cat="stir", formats=["bag"],
       poster="images/mama-ok-rose-high-fiber-th.jpg", posterFrom="Shopee 제품컷", tone="#E75480",
       taste=dict(heat=2, salt=4, savor=4, nutty=2, sweet=3, body=4, noodle=4, arom=3),
       price=dict(bag=25, cup=None), released="2026-11-06",
       desc=dict(
         ko="태국 마마가 2026년 11월 6일 고단백 버전과 함께 내놓은 기능성 로제 라인의 고섬유질 버전. 고추장 매운맛과 토마토 크림을 합친 한국식 로제 소스를 적은 물에 졸여 면에 입히고 봉지당 식이섬유 10g과 프로바이오틱스가 들어 있다. 90g, 25바트, 6개월 한정. 열량·나트륨 미확인.",
         en="The high-fibre half of MAMA OK ROSE', a functional rosé line from Thailand's Mama launched on 6 November 2026. A Korean-style rosé sauce — gochujang heat softened with tomato cream — is reduced with little water and tossed through the noodles, with 10 g of dietary fibre and probiotics per pack. 90 g, ฿25, a six-month limited run. Calories and sodium not confirmed.",
         zh="泰国Mama于2026年11月6日与高蛋白版一同推出的功能性玫瑰酱系列高纤维版。把辣椒酱的辣与番茄奶油的柔滑结合的韩式玫瑰酱，用少量水收汁后拌入面中；每包含膳食纤维10克和益生菌。90克，25泰铢，限时销售6个月。热量、钠未确认。",
         ja="タイのママが2026年11月6日に高たんぱく版と同時に出した機能性ロゼライン「MAMA OK ROSE'」の高食物繊維版。コチュジャンの辛さにトマトクリームを合わせた韓国風ロゼソースを少ない水で煮詰めて麺に絡め、1袋に食物繊維10gとプロバイオティクスを含む。90g、฿25、6か月限定販売。カロリー・ナトリウム未確認。",
         th="รุ่นไฟเบอร์สูงของ MAMA OK ROSE' ไลน์บะหมี่ฟังก์ชันจากมาม่าไทย เปิดตัว 6 พฤศจิกายน 2026 ซอสโรเซ่สไตล์เกาหลี (โคชูจัง + ครีมมะเขือเทศ) ตุ๋นด้วยน้ำน้อยแล้วคลุกเส้น มีใยอาหาร 10 กรัมและโพรไบโอติกต่อซอง 90 ก. ฿25 ขายจำกัด 6 เดือน กิโลแคลอรี โซเดียม ยังไม่ยืนยัน",
         vi="Phiên bản giàu chất xơ của MAMA OK ROSE', dòng mì chức năng của Mama Thái Lan ra mắt ngày 6/11/2026. Sốt rosé kiểu Hàn — vị cay gochujang hòa với kem cà chua — được rút nước với ít nước rồi trộn đều; mỗi gói có 10 g chất xơ và lợi khuẩn. 90 g, ฿25, bán giới hạn 6 tháng. Năng lượng, natri chưa xác nhận.",
         es="La versión rica en fibra de MAMA OK ROSE', la línea funcional de rosé de Mama (Tailandia), lanzada el 6 de noviembre de 2026. Una salsa rosé al estilo coreano —picante de gochujang suavizado con crema de tomate— se reduce con poca agua y se mezcla con los fideos; cada paquete aporta 10 g de fibra y probióticos. 90 g, ฿25, venta limitada a seis meses. Calorías y sodio sin confirmar."),
       points=dict(ko=["마마 OK ROSE 고섬유질 버전(식이섬유 10g)", "고추장 매운맛 + 토마토 크림 로제 소스", "90g, 25바트, 6개월 한정 · 열량·나트륨 미확인"],
                   en=["High-fibre MAMA OK ROSE' (10 g dietary fibre)", "Gochujang heat with tomato-cream rosé sauce", "90 g, ฿25, six-month limited run; calories and sodium not confirmed"]),
       reviews=[("헬시라면", 4, 3, "로제면인데 식이섬유 10g이라 부담이 덜해요.", "A rosé noodle with 10 g of fibre feels lighter."),
                ("로제팬", 4, 3, "고단백 버전보다 면이 살짝 부드러운 느낌이에요.", "The noodles feel a touch softer than the protein version."),
                ("태국라면팬", 3, 2, "25바트면 현지 기준으로는 조금 비싼 편이에요.", "At ฿25 it is a little pricey for local noodles.")]),
]

NAMES = {
  "harim-matnamyeon": {"zh": "Harim 好味拉面", "ja": "ハリム マンナミョン", "th": "ฮาริม มัตนัมยอน", "vi": "Harim Matnamyeon", "es": "Harim Matnamyeon"},
  "themishi-bibimmyeon-maepssak": {"zh": "The美识 拌面 辣爽味", "ja": "Theミシク ビビン麺 マプサカン味", "th": "เดอะมิชิก บิบิมมยอน รสเผ็ดจัด", "vi": "The Mishi Mì trộn Maepssak", "es": "The Mishi Bibimmyeon Maepssak (extra picante)"},
  "ottogi-old-rice-noodle-anchovy": {"zh": "不倒翁 古早米粉 鳀鱼味", "ja": "オットギ 昔の米麺 いりこ味", "th": "อตโตกิ ก๋วยเตี๋ยวข้าว รสปลาเค็ม", "vi": "Ottogi Phở gạo kiểu xưa vị cá cơm", "es": "Ottogi Fideo de arroz clásico sabor anchoa"},
  "ottogi-old-rice-noodle-kimchi": {"zh": "不倒翁 古早米粉 泡菜味", "ja": "オットギ 昔の米麺 キムチ味", "th": "อตโตกิ ก๋วยเตี๋ยวข้าว รสกิมจิ", "vi": "Ottogi Phở gạo kiểu xưa vị kimchi", "es": "Ottogi Fideo de arroz clásico sabor kimchi"},
  "gs25-paldo-jumbo-dosirak": {"zh": "GS25 八道巨型便当面", "ja": "GS25 パルド ジャンボ弁当ラーメン", "th": "GS25 พัลโด จัมโบ้ โทสิรัก", "vi": "GS25 Paldo Jumbo Dosirak", "es": "GS25 Paldo Jumbo Dosirak"},
  "sanpo-yakibuta-ramen-kotteri-tonkotsu": {"zh": "三宝食品 叉烧拉面 浓郁豚骨", "ja": "サンポー食品 焼豚ラーメン こってり豚骨推し", "th": "ซัมโปヤキブタราเมน โทนโกสึเข้มข้น", "vi": "Sanpo Yakibuta Ramen Kotteri Tonkotsu Oshi", "es": "Sanpo Yakibuta Ramen Kotteri Tonkotsu Oshi"},
  "myojo-chukazanmai-jukei-hanten-maratanmen": {"zh": "明星 中华三昧 大杯 重庆饭店 多料麻辣烫面", "ja": "明星 中華三昧タテ型ビッグ 重慶飯店 具だくさん麻辣湯麺", "th": "เมียวโจ ชูกะซัมไม ทาเทบิ๊ก จูเกฮันเต็น มาลาทัมเมน", "vi": "Myojo Chuka Zanmai Big Jukei Hanten Maratanmen", "es": "Myojo Chuka Zanmai Big Jukei Hanten Maratanmen"},
  "sugakiya-karame-no-karame-karakara-uo": {"zh": "寿贺喜屋 面处井之庄监修 超辣辛辛鱼拉面", "ja": "寿がきや 麺処井の庄監修 辛めの辛め辛辛魚らーめん", "th": "สุกากิยะ คาราเมะโนะคาราเมะ คาราคาราอุโอะราเมน", "vi": "Sugakiya Karame no Karame Karakara-uo Ramen", "es": "Sugakiya Karame no Karame Karakara-uo Ramen"},
  "lawson-kaisen-chige-ramen": {"zh": "罗森 海鲜部队锅拉面", "ja": "ローソン 海鮮チゲラーメン", "th": "ลอว์สัน คาเซ็นชิเก้ราเมน", "vi": "Lawson Hải sản Chige Ramen", "es": "Lawson Kaisen Chige Ramen"},
  "nissin-wagyumafia-ultra-raoh-seafood": {"zh": "日清 WAGYUMAFIA ULTRA拉王 和牛海鲜", "ja": "日清 WAGYUMAFIA ULTRAラ王 WAGYU SEAFOOD FLAVOR", "th": "นิสชิน WAGYUMAFIA ULTRA Raoh วากิวซีฟู้ด", "vi": "Nissin WAGYUMAFIA ULTRA Raoh WAGYU Seafood", "es": "Nissin WAGYUMAFIA ULTRA Raoh WAGYU Seafood"},
  "laoxiezhen-ginseng-chicken-noodle-tw": {"zh": "一度赞×老协珍 人参鸡肉面", "ja": "一度賛×老協珍 人蔘鶏肉麺", "th": "อี้ตู้จั้น×เล่าสิ่วเจิน บะหมี่ไก่โสม", "vi": "I-Du-Zan × Lao Xie Zhen Mì gà sâm", "es": "I-Du-Zan × Lao Xie Zhen Fideos de pollo con ginseng"},
  "masterspicy-green-pepper-clam-soup-noodle-tw": {"zh": "大师兄销魂面铺 青花椒蛤蜊风味汤面", "ja": "大師兄銷魂麺舖 青花椒蛤蠣風味湯麺", "th": "มาสเตอร์สไปซี่ บะหมี่น้ำซุปหอยลายพริกชาเสฉวนเขียว", "vi": "Master Spicy Mì nước nghêu tiêu Tứ Xuyên xanh", "es": "Master Spicy Fideos de sopa de almejas y pimienta verde"},
  "jif-hot-honey-peanut-butter-noodles-us": {"zh": "Jif 热蜂蜜花生酱炒面（美国）", "ja": "Jif ホットハニー ピーナッツバター 焼きそば風ヌードル（米国）", "th": "Jif ฮอตนี้น้ำผึ้งถั่วลิสง บะหมี่ผัด (สหรัฐฯ)", "vi": "Jif Mì xào bơ đậu phộng mật ong cay (Mỹ)", "es": "Jif Fideos salteados de cacahuete y miel picante (EE. UU.)"},
  "kraft-cheesy-ramen-spicy-us": {"zh": "卡夫 芝士通心粉拉面 香辣味（美国）", "ja": "クラフト チーズラーメン スパイシー（米国）", "th": "คราฟต์ มักแอนด์ชีส ชีสซีราเมน รสเผ็ด (สหรัฐฯ)", "vi": "Kraft Mac & Cheese Mì phô mai cay (Mỹ)", "es": "Kraft Mac & Cheese Ramen con queso picante (EE. UU.)"},
  "mama-ok-rose-high-fiber-th": {"zh": "Mama OK 玫瑰酱 高纤维（泰国）", "ja": "ママ OK ROSE' 高食物繊維（タイ）", "th": "MAMA OK ROSE' ไฟเบอร์สูง (ไทย)", "vi": "MAMA OK ROSE' Giàu chất xơ (Thái Lan)", "es": "MAMA OK ROSE' Alto en fibra (Tailandia)"},
}

BRANDS = {
  "산포식품": {"zh": "三宝食品", "ja": "サンポー食品", "th": "ซัมโปฟู้ดส์", "vi": "Sanpo Foods", "es": "Sanpo Foods"},
  "웨이리×노협진": {"zh": "维力×老协珍", "ja": "ウィリ×老協珍", "th": "เวย์ลี×เล่าสิ่วเจิน", "vi": "Wei Lih × Lao Xie Zhen", "es": "Wei Lih × Lao Xie Zhen"},
  "대사형 소혼면포": {"zh": "大师兄销魂面铺", "ja": "大師兄銷魂麺舖", "th": "มาสเตอร์สไปซี่", "vi": "Master Spicy", "es": "Master Spicy"},
  "크래프트": {"zh": "卡夫", "ja": "クラフト", "th": "คราฟต์", "vi": "Kraft", "es": "Kraft"},
}

UI = {}
