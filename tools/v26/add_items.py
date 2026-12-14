# -*- coding: utf-8 -*-
"""v26 신규 11종을 app.js / i18n.js / supabase/seed.sql 에 동시에 넣는다.
데이터는 2026-12-14~15 확인한 판매처·제조사 표기만 사용한다."""
import io, json, re

WEB = "."
ITEMS = [
  dict(id="shin-toomba-big", ko="신라면 툼바 큰사발면", en="Shin Ramyun Toomba Big Bowl",
       brand_ko="농심", brand_en="Nongshim", cat="stir", formats=["cup"],
       poster="images/shin-toomba-big.jpg", posterFrom="농심몰 제품컷", tone="#E2553A",
       taste=dict(heat=4, salt=3, savor=4, nutty=2, sweet=3, body=4, noodle=4, arom=3),
       price=dict(bag=None, cup=1900), released=None,
       desc=dict(
         ko="신라면 툼바를 큰사발로 낸 볶음면. 신라면의 얼큰한 맛에 치즈·크림 풍미를 얹어 물을 거의 남기지 않고 꾸덕하게 비벼 먹는다. 113g 500kcal, 나트륨 1,110mg. CU 1,900원.",
         en="Shin Ramyun Toomba in a big bowl: the familiar Shin heat with a cheese-and-cream finish, stirred thick with almost no water left. 113 g, 500 kcal, 1,110 mg sodium. ₩1,900 at CU.",
         zh="辛拉面通巴的大碗版拌面。保留辛拉面的香辣，加入芝士与奶油风味，几乎不留水，浓稠地拌匀食用。113g、500kcal、钠1,110mg。CU售价1,900韩元。",
         ja="シンラーメン トゥンバの大碗版・汁なし麺。シンラーメンの辛さにチーズとクリームの風味を重ね、水分をほぼ残さず濃厚に和えて食べる。113g・500kcal・ナトリウム1,110mg。CUで1,900ウォン。",
         th="ชินรามยอน ทุมบา ถ้วยใหญ่แบบผัดแห้ง ความเผ็ดของชินรามยอนบวกกลิ่นชีสและครีม ผัดให้ข้นเกือบไม่มีน้ำ 113 กรัม 500 กิโลแคลอรี โซเดียม 1,110 มก. CU 1,900 วอน",
         vi="Shin Ramyun Toomba bản tô lớn dạng mì trộn: vị cay quen của Shin thêm phô mai và kem, trộn đặc gần như cạn nước. 113 g, 500 kcal, natri 1.110 mg. CU 1.900 won.",
         es="Shin Ramyun Toomba en vaso grande y sin caldo: el picante de Shin con queso y crema, salteado hasta quedar espeso y brillante. 113 g, 500 kcal, 1.110 mg de sodio. 1.900 wones en CU."),
       points=dict(ko=["신라면의 얼큰함에 치즈·크림을 더한 꾸덕한 볶음면", "물을 거의 버리지 않아 소스가 진하게 붙는다", "113g 500kcal·나트륨 1,110mg"],
                   en=["Shin heat plus cheese and cream in a thick stir-fried noodle", "Barely any water drained, so the sauce clings hard", "113 g, 500 kcal, 1,110 mg sodium"]),
       reviews=[("툼바러버", 5, 4, "국물 없는 신라면도 이렇게 맛있네요. 치즈 향이 은근히 좋아요.", "Shin without broth really works — the cheese note is subtle and good."),
                ("꾸덕파", 4, 4, "물 조절만 잘하면 진짜 꾸덕해요. 큰사발이라 양도 충분.", "Nail the water and it goes properly thick; the big bowl is filling."),
                ("편의점탐험", 4, 4, "1,900원이면 자주 사게 되는 맛이에요.", "At ₩1,900 this becomes a repeat buy.")]),
  dict(id="baehongdong-big", ko="배홍동 큰사발면", en="Bae Hong Dong Big Bowl",
       brand_ko="농심", brand_en="Nongshim", cat="mix", formats=["cup"],
       poster="images/baehongdong-big.jpg", posterFrom="메가마트 제품컷", tone="#2C7BC0",
       taste=dict(heat=3, salt=3, savor=4, nutty=2, sweet=3, body=3, noodle=3, arom=3),
       price=dict(bag=None, cup=1900), released=None,
       desc=dict(
         ko="배홍동 비빔면의 큰사발. 홍고추·배·동치미로 만든 매콤달콤한 양념장에 김과 참깨 고명을 올려, 끓는 물 2분이면 완성된다. 116g 500kcal, 나트륨 1,190mg. CU·GS25 1,900원.",
         en="The big-bowl version of Bae Hong Dong bibim: a sweet-hot sauce of red chili, pear and dongchimi, finished with seaweed and sesame. Two minutes with boiling water. 116 g, 500 kcal, 1,190 mg sodium. ₩1,900 at CU and GS25.",
         zh="裴洪洞拌面的大碗版。红辣椒、梨和冬치미（萝卜水辛奇）调成的甜辣酱，加上紫菜与芝麻配料，倒入沸水两分钟即可。116g、500kcal、钠1,190mg。CU、GS25售价1,900韩元。",
         ja="ペホンドン ビビン麺の大碗版。赤唐辛子・梨・トンチミで作った甘辛いタレに、海苔とごまをのせ、熱湯2分で完成。116g・500kcal・ナトリウム1,190mg。CU・GS25で1,900ウォン。",
         th="แพฮงดง บิบิมมยอน ถ้วยใหญ่ ซอสหวานเผ็ดจากพริกแดง แพร์ และทงชีมี โรยสาหร่ายและงา ใช้น้ำเดือด 2 นาที 116 กรัม 500 กิโลแคลอรี โซเดียม 1,190 มก. CU และ GS25 1,900 วอน",
         vi="Bae Hong Dong bibim bản tô lớn: sốt cay ngọt từ ớt đỏ, lê và dongchimi, rắc rong biển và mè, chỉ cần nước sôi 2 phút. 116 g, 500 kcal, natri 1.190 mg. CU và GS25 1.900 won.",
         es="Bae Hong Dong bibim en vaso grande: salsa dulce y picante de chile rojo, pera y dongchimi, con alga y sésamo; dos minutos con agua hirviendo. 116 g, 500 kcal, 1.190 mg de sodio. 1.900 wones en CU y GS25."),
       points=dict(ko=["홍고추·배·동치미의 매콤달콤한 양념장", "김·참깨 고명이 고소함을 더한다", "116g 500kcal·나트륨 1,190mg"],
                   en=["Sweet-hot sauce built on red chili, pear and dongchimi", "Seaweed and sesame add a savoury top note", "116 g, 500 kcal, 1,190 mg sodium"]),
       reviews=[("비빔면성애자", 5, 3, "배홍동 특유의 달큰한 맛이 큰사발에도 그대로예요.", "The signature sweet-savoury Bae Hong Dong taste survives the big bowl."),
                ("점심한그릇", 4, 3, "양이 넉넉해서 점심으로 딱이에요.", "Generous portion — a proper lunch."),
                ("매콤이", 4, 3, "맵기는 중간, 김 고명이 은근히 포인트예요.", "Medium heat, and the seaweed topping quietly makes it.")]),
  dict(id="gamjatang-big", ko="감자탕 큰사발면", en="Gamjatang Big Bowl",
       brand_ko="농심", brand_en="Nongshim", cat="soup", formats=["cup"],
       poster="images/gamjatang-big.jpg", posterFrom="농심 브랜드관 제품컷", tone="#E06A1F",
       taste=dict(heat=1, salt=4, savor=4, nutty=3, sweet=1, body=4, noodle=3, arom=3),
       price=dict(bag=None, cup=1900), released="2025-11-27",
       desc=dict(
         ko="돼지고기 육수에 들깻가루를 더한 감자탕 국물에 감자·청경채 건더기를 넣은 큰사발면. 전첨·후첨 스프로 나눠 구수함을 살렸다. 92g 410kcal, 나트륨 1,500mg. 편의점 1,900원.",
         en="A big bowl built on pork-bone gamjatang broth with perilla powder, plus potato and bok choy pieces. Split seasoning sachets keep the roasted, nutty depth. 92 g, 410 kcal, 1,500 mg sodium. ₩1,900 at convenience stores.",
         zh="猪骨汤底加入苏子粉的土豆排骨汤（감자탕）大碗面，放入土豆和青江菜配料。前后两包调料保留浓郁的坚果香。92g、410kcal、钠1,500mg。便利店1,900韩元。",
         ja="豚骨スープにえごま粉を加えたカムジャタン味の大碗麺。じゃがいもと青梗菜の具入りで、前入れ・後入れスープで香ばしさを残す。92g・410kcal・ナトリウム1,500mg。コンビニで1,900ウォン。",
         th="บะหมี่ถ้วยใหญ่รสคัมจาทัง น้ำซุปกระดูกหมูผงงาเกาหลี ใส่ผักกาดเขียวและมันฝรั่ง มีซองปรุงแยกหน้า-หลัง 92 กรัม 410 กิโลแคลอรี โซเดียม 1,500 มก. ร้านสะดวกซื้อ 1,900 วอน",
         vi="Tô lớn vị gamjatang: nước dùng xương heo với bột tía tô, thêm khoai tây và cải thìa. Gói nêm chia trước–sau giữ vị bùi rang. 92 g, 410 kcal, natri 1.500 mg. Cửa hàng tiện lợi 1.900 won.",
         es="Vaso grande con caldo de gamjatang de hueso de cerdo y perilla, con patata y bok choy. Los sobres de sazón separados mantienen el fondo tostado. 92 g, 410 kcal, 1.500 mg de sodio. 1.900 wones en tiendas de conveniencia."),
       points=dict(ko=["돼지고기 육수와 들깻가루의 구수한 국물", "감자·청경채 건더기가 씹는 맛을 준다", "92g 410kcal·나트륨 1,500mg"],
                   en=["Pork-bone broth rounded out with perilla powder", "Potato and bok choy give it something to chew", "92 g, 410 kcal, 1,500 mg sodium"]),
       reviews=[("해장러", 5, 1, "맵지 않고 구수해서 아침에 먹기 좋아요.", "No heat, just deep savoury — good in the morning."),
                ("감자탕팬", 4, 1, "국물이 진해요. 밥 말아 먹으면 딱.", "The broth is deep; pour in rice and it is perfect."),
                ("전자레인지러", 4, 1, "전자레인지로 돌리면 면이 더 쫄깃해요.", "Microwaving makes the noodle springier.")]),
  dict(id="gamja-spicy-big", ko="감자면 매운맛 큰사발면", en="Gamja Noodle Spicy Big Bowl",
       brand_ko="농심", brand_en="Nongshim", cat="soup", formats=["cup"],
       poster=None, posterFrom=None, tone="#B8241C",
       taste=dict(heat=4, salt=4, savor=4, nutty=1, sweet=1, body=3, noodle=3, arom=3),
       price=dict(bag=None, cup=1800), released=None,
       desc=dict(
         ko="감자면에 매운맛을 더한 2025년 겨울 큰사발면. 표고버섯·감자·청경채를 넣은 매운 소고기 샤브샤브 국물에 감자전분 40%를 넣은 쫄깃한 면. 92g 400kcal, 나트륨 1,480mg. GS25 1,800원, 전자레인지 조리 가능.",
         en="A winter 2025 spicy spin on Gamja Noodle: hot beef shabu broth with shiitake, potato and bok choy, over a chewy noodle made with 40% potato starch. 92 g, 400 kcal, 1,480 mg sodium. ₩1,800 at GS25; microwave-ready.",
         zh="2025年冬季推出的土豆面辣味大碗。香菇、土豆、青江菜配上辣牛肉涮锅汤底，面条含40%土豆淀粉，口感弹韧。92g、400kcal、钠1,480mg。GS25售价1,800韩元，可微波加热。",
         ja="カムジャ麺に辛さを加えた2025年冬の大碗。しいたけ・じゃがいも・青梗菜入りの辛い牛しゃぶスープに、じゃがいも澱粉40%の弾力麺。92g・400kcal・ナトリウム1,480mg。GS25で1,800ウォン、電子レンジ調理可。",
         th="คัมจามยอนรสเผ็ดถ้วยใหญ่ฤดูหนาว 2025 น้ำซุปเนื้อชาบูเผ็ดใส่เห็ดชิอิตาเกะ มันฝรั่ง และผักกาดเขียว เส้นเหนียวผสมแป้งมันฝรั่ง 40% 92 กรัม 400 กิโลแคลอรี โซเดียม 1,480 มก. GS25 1,800 วอน ใช้ไมโครเวฟได้",
         vi="Gamja Noodle vị cay bản tô lớn mùa đông 2025: nước dùng bò shabu cay với nấm hương, khoai tây, cải thìa; sợi mì dai pha 40% tinh bột khoai tây. 92 g, 400 kcal, natri 1.480 mg. GS25 1.800 won, dùng được lò vi sóng.",
         es="Gamja Noodle picante en vaso grande, invierno de 2025: caldo picante de shabu de res con shiitake, patata y bok choy, y fideo masticable con 40% de almidón de patata. 92 g, 400 kcal, 1.480 mg de sodio. 1.800 wones en GS25; apto para microondas."),
       points=dict(ko=["매운 소고기 샤브샤브 국물", "감자전분 40%로 쫄깃한 면", "92g 400kcal·나트륨 1,480mg"],
                   en=["Spicy beef shabu broth", "Noodle with 40% potato starch for extra chew", "92 g, 400 kcal, 1,480 mg sodium"]),
       reviews=[("감자면원조", 4, 4, "감자면이 이렇게 매워도 되나 싶지만 국물이 중독적이에요.", "Did not expect Gamja Noodle to be this hot, but the broth hooks you."),
                ("샤브러버", 4, 4, "소고기 샤브 맛이 은근히 살아 있어요.", "The beef shabu note really comes through."),
                ("GS25단골", 3, 4, "전자레인지로 돌리면 확실히 낫습니다.", "Microwave it — noticeably better.")]),
  dict(id="cupnoodle-vietnam", ko="컵누들 베트남쌀국수", en="Cup Noodle Vietnam Rice Noodle",
       brand_ko="오뚜기", brand_en="Ottogi", cat="soup", formats=["cup"],
       poster="images/cupnoodle-vietnam.jpg", posterFrom="마켓컬리 제품컷", tone="#C9A227",
       taste=dict(heat=1, salt=3, savor=3, nutty=1, sweet=1, body=2, noodle=2, arom=3),
       price=dict(bag=None, cup=2000), released=None,
       desc=dict(
         ko="튀기지 않은 쌀면에 쇠고기 육수와 향신료를 더한 컵누들 쌀국수. 47g 140kcal, 나트륨 790mg, 지방 0g. 뜨거운 물만 부으면 된다. CU·GS25·이마트24 2,000원.",
         en="Cup Noodle pho: an unfried rice noodle in beef broth with Vietnamese spices. 47 g, 140 kcal, 790 mg sodium, 0 g fat. Just add hot water. ₩2,000 at CU, GS25 and Emart24.",
         zh="杯面越南米粉：非油炸米面配牛肉汤底与香料。47g、140kcal、钠790mg、脂肪0g。只需加热水。CU、GS25、易买得24售价2,000韩元。",
         ja="カップヌードル ベトナムフォー。揚げていない米麺に牛肉だしとスパイスを合わせた。47g・140kcal・ナトリウム790mg・脂質0g。お湯を注ぐだけ。CU・GS25・イーマート24で2,000ウォン。",
         th="คัพนู้ดเดิล เฝอเวียดนาม เส้นหมี่ข้าวไม่ทอด กับน้ำซุปเนื้อและเครื่องเทศ 47 กรัม 140 กิโลแคลอรี โซเดียม 790 มก. ไขมัน 0 กรัม เติมน้ำร้อนอย่างเดียว CU GS25 และอีมาร์ท24 2,000 วอน",
         vi="Cup Noodle phở Việt: bánh phở không chiên với nước dùng bò và gia vị. 47 g, 140 kcal, natri 790 mg, 0 g chất béo. Chỉ cần nước sôi. CU, GS25 và Emart24 2.000 won.",
         es="Cup Noodle pho vietnamita: fideo de arroz sin freír con caldo de res y especias. 47 g, 140 kcal, 790 mg de sodio, 0 g de grasa. Solo agua caliente. 2.000 wones en CU, GS25 y Emart24."),
       points=dict(ko=["튀기지 않은 쌀면으로 가볍다", "쇠고기 육수와 향신료의 베트남식 국물", "47g 140kcal·지방 0g"],
                   en=["Unfried rice noodle keeps it light", "Beef broth with Vietnamese spice", "47 g, 140 kcal, 0 g fat"]),
       reviews=[("쌀국수러버", 5, 1, "향이 진짜 쌀국수예요. 고수 추가하면 더 좋아요.", "The aroma is proper pho; add coriander if you can."),
                ("가벼운한끼", 4, 1, "140칼로리라 야식으로 부담 없어요.", "140 kcal makes it an easy late-night bowl."),
                ("컵누들덕후", 4, 1, "양은 적지만 국물이 깔끔해요.", "Small portion, but the broth is clean.")]),
  dict(id="light-cupnoodle-yeoldak", ko="저당 컵누들 열닭맛", en="Light & Joy Low-Sugar Cup Noodle Yeoldak",
       brand_ko="오뚜기", brand_en="Ottogi", cat="stir", formats=["cup"],
       poster="images/light-cupnoodle-yeoldak.jpg", posterFrom="오뚜기몰 제품컷", tone="#2E9E6B",
       taste=dict(heat=3, salt=3, savor=3, nutty=1, sweet=2, body=2, noodle=2, arom=2),
       price=dict(bag=None, cup=2000), released=None,
       desc=dict(
         ko="당을 줄인 LIGHT&JOY 컵누들. 건면에 매콤한 닭고기 소스를 비벼 먹는 42g 소컵으로 130kcal, 당류 2g, 나트륨 670mg. CU·GS25·이마트24 2,000원.",
         en="The low-sugar LIGHT&JOY Cup Noodle: a 42 g cup of unfried noodles tossed in a spicy chicken sauce, 130 kcal, 2 g sugars and 670 mg sodium. ₩2,000 at CU, GS25 and Emart24.",
         zh="减糖版LIGHT&JOY杯面。42g小杯，非油炸面拌上香辣鸡肉酱，130kcal、糖类2g、钠670mg。CU、GS25、易买得24售价2,000韩元。",
         ja="糖質を抑えたLIGHT&JOY カップヌードル。ノンフライ麺に辛い鶏ソースを和える42gの小カップで、130kcal・糖類2g・ナトリウム670mg。CU・GS25・イーマート24で2,000ウォン。",
         th="คัพนู้ดเดิล LIGHT&JOY น้ำตาลต่ำ ถ้วยเล็ก 42 กรัม เส้นไม่ทอดคลุกซอสไก่เผ็ด 130 กิโลแคลอรี น้ำตาล 2 กรัม โซเดียม 670 มก. CU GS25 และอีมาร์ท24 2,000 วอน",
         vi="Cup Noodle LIGHT&JOY ít đường: cốc 42 g mì không chiên trộn sốt gà cay, 130 kcal, 2 g đường, natri 670 mg. CU, GS25 và Emart24 2.000 won.",
         es="Cup Noodle LIGHT&JOY bajo en azúcar: vaso de 42 g de fideo sin freír con salsa de pollo picante, 130 kcal, 2 g de azúcares y 670 mg de sodio. 2.000 wones en CU, GS25 y Emart24."),
       points=dict(ko=["130kcal·당류 2g으로 가볍게", "매콤한 닭고기 소스를 비벼 먹는 건면", "42g 소컵·나트륨 670mg"],
                   en=["130 kcal and 2 g sugars", "Unfried noodle tossed in spicy chicken sauce", "42 g cup, 670 mg sodium"]),
       reviews=[("다이어터", 5, 3, "130칼로리인데 매콤해서 만족도가 높아요.", "130 kcal but properly spicy — very satisfying."),
                ("야식러", 4, 3, "양은 적어요. 대신 죄책감도 적어요.", "Small, yes — but so is the guilt."),
                ("닭소스팬", 4, 3, "소스가 생각보다 진해요.", "The sauce is deeper than I expected.")]),
  dict(id="jin-slight-smallcup", ko="진라면 약간매운맛 소컵", en="Jin Ramyun Mild-Hot Small Cup",
       brand_ko="오뚜기", brand_en="Ottogi", cat="soup", formats=["cup"],
       poster="images/jin-slight-smallcup.jpg", posterFrom="마켓컬리 제품컷", tone="#C24A2A",
       taste=dict(heat=2, salt=4, savor=3, nutty=2, sweet=2, body=3, noodle=3, arom=3),
       price=dict(bag=None, cup=1300), released=None,
       desc=dict(
         ko="진라면 매운맛과 순한맛 사이의 약간매운맛을 소컵으로 낸 제품. 65g 280kcal, 나트륨 1,220mg. CU·GS25 1,300원.",
         en="The in-between Jin Ramyun heat — milder than spicy, warmer than mild — in a small cup. 65 g, 280 kcal, 1,220 mg sodium. ₩1,300 at CU and GS25.",
         zh="真拉面在辣味与柔和之间的微辣版本小杯。65g、280kcal、钠1,220mg。CU、GS25售价1,300韩元。",
         ja="ジンラーメンの辛口とマイルドの中間、やや辛を小カップに。65g・280kcal・ナトリウム1,220mg。CU・GS25で1,300ウォン。",
         th="จินรามยอนระดับเผ็ดน้อย อยู่ระหว่างรสเผ็ดกับรสอ่อน ในถ้วยเล็ก 65 กรัม 280 กิโลแคลอรี โซเดียม 1,220 มก. CU และ GS25 1,300 วอน",
         vi="Jin Ramyun vị cay nhẹ, nằm giữa bản cay và bản dịu, dạng cốc nhỏ. 65 g, 280 kcal, natri 1.220 mg. CU và GS25 1.300 won.",
         es="El punto intermedio de Jin Ramyun, más suave que el picante y más cálido que el mild, en vaso pequeño. 65 g, 280 kcal, 1.220 mg de sodio. 1.300 wones en CU y GS25."),
       points=dict(ko=["매운맛과 순한맛 사이의 밸런스", "65g 280kcal로 부담 없는 소컵", "나트륨 1,220mg"],
                   en=["The balance point between spicy and mild", "65 g, 280 kcal — an easy small cup", "1,220 mg sodium"]),
       reviews=[("진순진매사이", 5, 2, "매운맛은 세고 순한맛은 심심할 때 딱이에요.", "Perfect when spicy is too much and mild is too plain."),
                ("소컵러", 4, 2, "양이 적어서 간식으로 좋아요.", "Small enough for a snack."),
                ("국물파", 4, 2, "국물이 진라면 그대로예요.", "The broth is pure Jin Ramyun.")]),
  dict(id="cj-kkudeok-chicken", ko="꾸덕 납작누들 숯불치킨", en="Kkudeok Flat Noodle Charcoal Chicken",
       brand_ko="CJ제일제당", brand_en="CJ CheilJedang", cat="mix", formats=["cup"],
       poster="images/cj-kkudeok-chicken.jpg", posterFrom="편의점 유통 제품컷", tone="#6B4A2F",
       taste=dict(heat=3, salt=4, savor=4, nutty=2, sweet=4, body=4, noodle=4, arom=3),
       price=dict(bag=None, cup=4500), released=None,
       desc=dict(
         ko="우동처럼 넓적한 면에 숯불치킨 소스를 버무린 2026년 CJ 컵라면. 190.5g 365kcal, 나트륨 1,790mg. 끓는 물로 데운 뒤 소스를 비벼 먹는다. CU 4,500원.",
         en="CJ's 2026 cup with wide, udon-style noodles tossed in a charcoal-chicken sauce. 190.5 g, 365 kcal, 1,790 mg sodium. Heat with boiling water, then mix in the sauce. ₩4,500 at CU.",
         zh="CJ 2026年杯面，宽扁乌冬面拌上炭烤鸡酱。190.5g、365kcal、钠1,790mg。加热水泡开后拌酱食用。CU售价4,500韩元。",
         ja="CJの2026年カップ麺。うどんのような平打ち麺に炭火焼きチキンソースを和える。190.5g・365kcal・ナトリウム1,790mg。熱湯で戻してからソースを混ぜる。CUで4,500ウォン。",
         th="บะหมี่ถ้วย CJ ปี 2026 เส้นแบนหนาแบบอุด้งคลุกซอสไก่ย่างถ่าน 190.5 กรัม 365 กิโลแคลอรี โซเดียม 1,790 มก. ใส่น้ำเดือดแล้วคลุกซอส CU 4,500 วอน",
         vi="Cốc mì CJ 2026: sợi mì bản dẹt kiểu udon trộn sốt gà nướng than. 190,5 g, 365 kcal, natri 1.790 mg. Chế nước sôi rồi trộn sốt. CU 4.500 won.",
         es="Vaso de CJ de 2026: fideo ancho tipo udon mezclado con salsa de pollo a la brasa. 190,5 g, 365 kcal, 1.790 mg de sodio. Se hidrata con agua hirviendo y se mezcla la salsa. 4.500 wones en CU."),
       points=dict(ko=["우동처럼 넓적한 면의 씹는 맛", "숯불 향이 살아 있는 달큰한 치킨 소스", "190.5g 365kcal·나트륨 1,790mg"],
                   en=["Wide udon-style noodle with real chew", "Sweet-savoury chicken sauce with a charcoal edge", "190.5 g, 365 kcal, 1,790 mg sodium"]),
       reviews=[("편의점미식가", 5, 3, "4,500원 값어치는 해요. 면이 진짜 우동 같아요.", "Worth the ₩4,500 — the noodle really is udon-like."),
                ("숯불러버", 4, 3, "숯불 향이 은근히 좋아요. 달짝지근합니다.", "That charcoal note is lovely, and it runs sweet."),
                ("양많이", 4, 3, "양이 많아서 한 끼로 충분해요.", "Big enough to be a full meal.")]),
  dict(id="themisik-bibim-cup", ko="더미식 비빔면 컵", en="The Mishik Bibim Cup",
       brand_ko="하림", brand_en="Harim", cat="mix", formats=["cup"],
       poster="images/themisik-bibim-cup.jpg", posterFrom="더미식 공식몰 제품컷", tone="#2E6DB4",
       taste=dict(heat=2, salt=3, savor=4, nutty=3, sweet=3, body=3, noodle=3, arom=3),
       price=dict(bag=None, cup=2400), released=None,
       desc=dict(
         ko="하림 더미식 비빔면의 컵 버전. 130g 490kcal, 나트륨 1,260mg. 끓는 물로 익힌 건면에 양념장과 고명을 비벼 먹는다. 더미식 공식몰 2,400원.",
         en="The cup version of Harim's The Mishik bibim: 130 g, 490 kcal, 1,260 mg sodium. Unfried noodles hydrated with boiling water, then tossed with the sauce and toppings. ₩2,400 at the brand store.",
         zh="하림 The美食拌面的杯装版。130g、490kcal、钠1,260mg。非油炸面用沸水泡开后拌入酱料与配料。品牌官方商城2,400韩元。",
         ja="ハリム「ザ・ミシク」ビビン麺のカップ版。130g・490kcal・ナトリウム1,260mg。ノンフライ麺を熱湯で戻し、タレと具を和える。公式ストアで2,400ウォン。",
         th="บะหมี่คลุก The Mishik ของฮาริม ฉบับถ้วย 130 กรัม 490 กิโลแคลอรี โซเดียม 1,260 มก. เส้นไม่ทอดชงน้ำเดือดแล้วคลุกซอสกับเครื่องเคียง ร้านทางการ 2,400 วอน",
         vi="The Mishik bibim của Harim bản cốc: 130 g, 490 kcal, natri 1.260 mg. Mì không chiên chế nước sôi rồi trộn sốt và topping. Cửa hàng chính hãng 2.400 won.",
         es="Versión en vaso del bibim de Harim The Mishik: 130 g, 490 kcal, 1.260 mg de sodio. Fideo sin freír hidratado con agua hirviendo y mezclado con salsa y toppings. 2.400 wones en la tienda oficial."),
       points=dict(ko=["건면이라 불지 않고 쫄깃하다", "양념장과 고명을 비비는 비빔면", "130g 490kcal·나트륨 1,260mg"],
                   en=["Unfried noodle stays springy, never soggy", "A proper bibim you toss yourself", "130 g, 490 kcal, 1,260 mg sodium"]),
       reviews=[("더미식팬", 5, 2, "봉지보다 컵이 더 편해요. 맛은 그대로.", "The cup is easier than the bag, same taste."),
                ("비빔러", 4, 2, "건면이라 식감이 좋아요.", "The unfried noodle gives a better texture."),
                ("한끼해결", 4, 2, "2,400원이면 납득해요.", "At ₩2,400 it makes sense.")]),
  dict(id="wow-saewoo-smallcup", ko="WOW 새우진짬뽕 소컵", en="WOW Shrimp Jin Jjambbong Small Cup",
       brand_ko="오뚜기", brand_en="Ottogi", cat="soup", formats=["cup"],
       poster="images/wow-saewoo-smallcup.jpg", posterFrom="오뚜기몰 제품컷", tone="#C0392B",
       taste=dict(heat=3, salt=5, savor=4, nutty=1, sweet=1, body=4, noodle=3, arom=3),
       price=dict(bag=None, cup=1900), released=None,
       desc=dict(
         ko="진짬뽕에 새우 건더기를 넣은 WOW 라인의 소컵. 80g 360kcal, 나트륨 1,600mg. CU 1,900원.",
         en="The small cup from Ottogi's WOW line: Jin Jjambbong with extra shrimp pieces. 80 g, 360 kcal, 1,600 mg sodium. ₩1,900 at CU.",
         zh="WOW系列小杯，在真炒码面里加入虾仁配料。80g、360kcal、钠1,600mg。CU售价1,900韩元。",
         ja="WOWシリーズの小カップ。ジンジャンポンに海老の具を加えた。80g・360kcal・ナトリウム1,600mg。CUで1,900ウォン。",
         th="ถ้วยเล็กในไลน์ WOW ของอตโตกิ จินจัมปงใส่กุ้งเพิ่ม 80 กรัม 360 กิโลแคลอรี โซเดียม 1,600 มก. CU 1,900 วอน",
         vi="Cốc nhỏ dòng WOW của Ottogi: Jin Jjambbong thêm tôm. 80 g, 360 kcal, natri 1.600 mg. CU 1.900 won.",
         es="Vaso pequeño de la línea WOW de Ottogi: Jin Jjambbong con más gambas. 80 g, 360 kcal, 1.600 mg de sodio. 1.900 wones en CU."),
       points=dict(ko=["새우 건더기를 더한 진짬뽕", "80g 360kcal 소컵", "나트륨 1,600mg"],
                   en=["Jin Jjambbong with extra shrimp", "80 g, 360 kcal small cup", "1,600 mg sodium"]),
       reviews=[("짬뽕러버", 5, 3, "새우가 진짜 씹혀요. 국물도 진합니다.", "You actually chew shrimp here, and the broth is deep."),
                ("소컵단골", 4, 3, "간식으로 딱 좋은 크기예요.", "Just the right size for a snack."),
                ("짜장파", 4, 3, "짬뽕인데 짜장 같은 구수함도 있어요.", "It is jjambbong but with a jjajang-like savoury depth.")]),
  dict(id="ottogi-chu-ramyeon", ko="추라면 큰컵", en="Chu Ramyun Big Cup",
       brand_ko="오뚜기", brand_en="Ottogi", cat="soup", formats=["cup"],
       poster=None, posterFrom=None, tone="#7A8C2A",
       taste=dict(heat=3, salt=5, savor=4, nutty=1, sweet=1, body=3, noodle=3, arom=3),
       price=dict(bag=None, cup=2000), released=None,
       desc=dict(
         ko="배추·고추·후추를 앞세운 오뚜기의 얼큰한 해장 컵라면. 100g 445kcal, 나트륨 1,790mg. 이마트24 2,000원.",
         en="Ottogi's hangover cup built on cabbage, chili and black pepper. 100 g, 445 kcal, 1,790 mg sodium. ₩2,000 at Emart24.",
         zh="以白菜、辣椒和胡椒为主角的不倒翁解酒杯面。100g、445kcal、钠1,790mg。易买得24售价2,000韩元。",
         ja="白菜・唐辛子・胡椒を効かせたオットギの二日酔い向けカップ麺。100g・445kcal・ナトリウム1,790mg。イーマート24で2,000ウォン。",
         th="บะหมี่ถ้วยแก้แฮงก์ของอตโตกิ ที่ยกกะหล่ำปลี พริก และพริกไทยเป็นพระเอก 100 กรัม 445 กิโลแคลอรี โซเดียม 1,790 มก. อีมาร์ท24 2,000 วอน",
         vi="Cốc mì giải rượu của Ottogi với cải thảo, ớt và tiêu. 100 g, 445 kcal, natri 1.790 mg. Emart24 2.000 won.",
         es="Vaso para la resaca de Ottogi con col, chile y pimienta negra. 100 g, 445 kcal, 1.790 mg de sodio. 2.000 wones en Emart24."),
       points=dict(ko=["배추·고추·후추의 칼칼한 국물", "해장용으로 나온 얼큰한 컵라면", "100g 445kcal·나트륨 1,790mg"],
                   en=["Cabbage, chili and pepper in a sharp broth", "Built as a hangover bowl", "100 g, 445 kcal, 1,790 mg sodium"]),
       reviews=[("해장전문", 4, 3, "속이 확 뚫리는 맛이에요. 아침 해장으로 좋아요.", "It clears your head — good the morning after."),
                ("칼칼이", 4, 3, "후추 향이 은근히 강해요.", "The pepper really comes forward."),
                ("이마트24단골", 3, 3, "2,000원이면 무난한 선택이에요.", "For ₩2,000 it is a solid pick.")]),
]

def js_item(it, order):
    poster = ('    posterUrl:%s,\n    posterFrom:%s,\n' % (json.dumps(it["poster"], ensure_ascii=False), json.dumps(it["posterFrom"], ensure_ascii=False))) if it["poster"] else ''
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
    return ('  {\n    id:%s, name:{ko:%s,en:%s}, brand:{ko:%s,en:%s},\n'
            '    cat:%s, formats:[%s],\n%s'
            '    tone:%s,\n    taste:%s,\n    price:%s,\n%s%s%s  },\n') % (
        json.dumps(it["id"]), json.dumps(it["ko"], ensure_ascii=False), json.dumps(it["en"], ensure_ascii=False),
        json.dumps(it["brand_ko"], ensure_ascii=False), json.dumps(it["brand_en"], ensure_ascii=False),
        json.dumps(it["cat"]), ", ".join(json.dumps(f) for f in it["formats"]), poster,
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
        ",".join(it["formats"]), q(it["poster"]) if it["poster"] else "null", q(it["posterFrom"]) if it["posterFrom"] else "null",
        q(it["tone"]), q(taste), q(price), q(it["desc"]["ko"]), q(it["desc"]["en"]), q(pts),
        q(json.dumps(revs, ensure_ascii=False)), rel, sort_no)

def main():
    app = io.open(WEB + "/app.js", encoding="utf-8").read()
    j = app.index("\n];", app.index("const RAMEN = ["))
    block = "".join(js_item(it, i) for i, it in enumerate(ITEMS))
    app = app[:j+1] + block + app[j+1:]
    io.open(WEB + "/app.js", "w", encoding="utf-8").write(app)

    i18n = io.open(WEB + "/i18n.js", encoding="utf-8").read()
    names = {
      "shin-toomba-big": ("辛拉面 通巴 大碗", "シンラーメン トゥンバ 大碗", "ชินรามยอน ทุมบา ถ้วยใหญ่", "Shin Ramyun Toomba tô lớn", "Shin Ramyun Toomba vaso grande"),
      "baehongdong-big": ("裴洪洞 大碗", "ペホンドン 大碗", "แพฮงดง ถ้วยใหญ่", "Baehongdong tô lớn", "Baehongdong vaso grande"),
      "gamjatang-big": ("土豆排骨汤 大碗", "カムジャタン 大碗", "คัมจาทัง ถ้วยใหญ่", "Gamjatang tô lớn", "Gamjatang vaso grande"),
      "gamja-spicy-big": ("土豆面 辣味 大碗", "カムジャ麺 辛口 大碗", "คัมจามยอน เผ็ด ถ้วยใหญ่", "Mì khoai tây cay tô lớn", "Gamja fideos picantes vaso grande"),
      "cupnoodle-vietnam": ("杯面 越南米粉", "カップヌードル ベトナムフォー", "คัพนู้ดเดิล เฝอเวียดนาม", "Cup Noodle phở Việt", "Cup Noodle fideos vietnamitas"),
      "light-cupnoodle-yeoldak": ("LIGHT&JOY 低糖杯面 辣鸡味", "LIGHT&JOY 低糖カップヌードル ヨルダック味", "LIGHT&JOY คัพนู้ดเดิลน้ำตาลต่ำ รสไก่เผ็ด", "Cup Noodle ít đường vị gà cay", "Cup Noodle bajo en azúcar sabor pollo picante"),
      "jin-slight-smallcup": ("真拉面 微辣 小杯", "ジンラーメン やや辛 小カップ", "จินรามยอน เผ็ดน้อย ถ้วยเล็ก", "Jin Ramyun hơi cay cốc nhỏ", "Jin Ramyun poco picante vaso pequeño"),
      "cj-kkudeok-chicken": ("浓稠扁面 炭烤鸡", "クドク 平打ち麺 炭火焼きチキン", "เส้นแบนเข้มข้น ไก่ย่างถ่าน", "Mì bản dẹt sốt gà nướng", "Fideo plano pollo a la brasa"),
      "themisik-bibim-cup": ("THE美食 拌面 杯", "ザ・ミシク ビビン麺 カップ", "เดอะมิชิก บะหมี่คลุก ถ้วย", "The Mishik mì trộn cốc", "The Mishik fideos mixtos vaso"),
      "wow-saewoo-smallcup": ("WOW 虾仁真炒码面 小杯", "WOW 海老ジンジャンポン 小カップ", "WOW จินจัมปงกุ้ง ถ้วยเล็ก", "WOW Jjambbong tôm cốc nhỏ", "WOW Jjambbong de gambas vaso pequeño"),
      "ottogi-chu-ramyeon": ("Chu Ramyun 大杯", "チュラーメン 大カップ", "ชูรามยอน ถ้วยใหญ่", "Chu Ramyun cốc lớn", "Chu Ramyun vaso grande"),
    }
    add = []
    for k, v in names.items():
        add.append('    "%s":{zh:"%s", ja:"%s", th:"%s", vi:"%s", es:"%s"}' % (k, v[0], v[1], v[2], v[3], v[4]))
    marker = '    "cupnoodle-yeol":{zh:"不倒翁 杯面 热拉面"'
    idx = i18n.index(marker)
    end = i18n.index("\n", i18n.index("}", i18n.index("es:", idx)))
    # names 마지막 항목 줄 끝에 쉼표를 붙이고 새 항목을 이어 넣는다
    line_end = i18n.index("\n", idx)
    i18n = i18n[:line_end] + ",\n" + ",\n".join(add) + i18n[line_end:]
    io.open(WEB + "/i18n.js", "w", encoding="utf-8").write(i18n)

    seed = io.open(WEB + "/supabase/seed.sql", encoding="utf-8").read()
    inserts = "\n".join(seed_item(it, 354 + i) for i, it in enumerate(ITEMS))
    at = seed.index("\ncommit;")
    seed = seed[:at] + "\n" + inserts + seed[at:]
    seed = seed.replace("기본 353종 시드 (v25: 신규 11종 추가)", "기본 364종 시드 (v26: 신규 11종 추가)")
    io.open(WEB + "/supabase/seed.sql", "w", encoding="utf-8").write(seed)
    print("done", len(ITEMS))

main()
