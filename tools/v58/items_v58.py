# -*- coding: utf-8 -*-
"""v58 신규 14종 데이터 (2026-12-30 확인분) — 755 → 769종.

국내 4종 (모두 100g당 지표 확보):
  오뚜기 오라면 (봉지·국물·120g 515kcal·나트륨 1,720mg·봉지당 약 531원(코스트코 32입 16,990원)·2019-09-09 '오!라면' 출시, 2025 포장 '오라면')
  오뚜기 짜장면 (봉지·짜장·135g 585kcal·나트륨 1,050mg·845원(4입 3,380원)·2019-05)
  오뚜기 오동통면 용기 (컵·국물·100g 415kcal·나트륨 1,550mg·1,230원(6개 7,380원)·출시일 미확인)
  오뚜기 스낵면 컵 (컵·국물·62g 260kcal·나트륨 1,360mg·1,080원(오뚜기몰)·출시일 미확인)

일본 5종 (세븐일레븐 '7프리미엄' PB·닛신식품 제조·나트륨은 日 食塩相当量(g)×393 환산):
  7PG 飯田商店 わんたん入りしょうゆらぁ麺 (151g(면 85g) 509kcal·식염 7.6g=2,987mg·328엔 세전·2025-02-11)
  7P 蒙古タンメン中本 辛旨味噌 (122g(면 85g) 542kcal·식염 6.2g=2,437mg·240엔 세전·2019-10-29 리뉴얼)
  7PG 山頭火 旭川とんこつ塩 (133g(면 80g) 513kcal·식염 7.0g=2,751mg·328엔 세전·2024-09-16)
  7PG 一風堂 赤丸新味 博多とんこつ (129g(면 75g) 493kcal·식염 8.0g=3,144mg·328엔 세전·2024-08-12)
  7PG すみれ 札幌濃厚みそ (145g(면 80g) 579kcal·식염 8.1g=3,183mg·328엔 세전·2024-08-12)

해외 5종:
  Paldo ARIH Modern Noodle Doenjang Butter (미국·봉지·볶음·130g·나트륨 1,420mg·열량 미확인·4입 $8.8~11.99·2026-10-28)
  Sun Noodle Jiro Style Garlic Shoyu (미국·냉장 생면 봉지·국물·258g 530kcal·1,880mg·$4.39~6.59·출시일 미확인)
  Nissin Thai Signature Spicy Basil Stir Fried Dry (태국·봉지·볶음·66g 300kcal·1,360mg·฿10·2026-11)
  乖乖×台酒 5香鐵板風味乾麵 (대만·컵(碗)·볶음·NT$49·2026-11-25·중량·열량·나트륨 미확인)
  MAMA Cup Tom Saep (태국·컵·국물·60g·나트륨 1,460mg·열량 미확인·฿12.50·출시일 미확인)

확인되지 않은 값은 비워 두고 설명에 "미확인"을 적는다.
"""

ITEMS = [
  # ---------------------------------------------------------------
  # 국내 4종
  # ---------------------------------------------------------------
  dict(id="ottogi-oramyeon", ko="오뚜기 오라면",
       en="Ottogi O'Ramyeon",
       brand_ko="오뚜기", brand_en="Ottogi", country="KR", cat="soup", formats=["bag"],
       poster="images/ottogi-oramyeon.jpg", posterFrom="제품 실사 컷(온라인 판매처)", tone="#C8A24A",
       taste=dict(heat=1, salt=4, savor=4, nutty=2, sweet=1, body=3, noodle=3, arom=2),
       price=dict(bag=531, cup=None), released="2019-09-09",
       desc=dict(
         ko="오뚜기가 2019년 9월 9일 '오!라면'으로 출시해 가성비 라면으로 자리 잡은 봉지 국물라면. 2025년 포장에는 '오라면'으로 표기된다. 감자전분을 넣은 쫄깃한 유탕면에 야채액기스로 낸 진한 국물이 기본이다. 120g 515kcal·나트륨 1,720mg(100g당 429kcal·1,433mg). 코스트코 32입 16,990원(봉지당 약 531원).",
         en="A budget bagged soup ramen that Ottogi launched as O! Ramyeon on 9 September 2019, now labelled O'Ramyeon on 2025 packaging. Chewy fried noodles with potato starch sit in a deep broth made with vegetable extract. 120 g, 515 kcal, 1,720 mg sodium (429 kcal and 1,433 mg per 100 g). ₩16,990 for a 32-pack at Costco (about ₩531 a bag).",
         zh="不倒翁于2019年9月9日以“O!拉面”上市、如今2025年包装写作“O拉面”的高性价比袋装汤面。加入马铃薯淀粉的劲道油炸面配以蔬菜提取物熬出的浓郁汤头。120克、515千卡、钠1,720毫克（每100克429千卡、1,433毫克）。好市多32袋装16,990韩元（每袋约531韩元）。",
         ja="オットギが2019年9月9日に「オ!ラミョン」として発売し、2025年のパッケージでは「オラミョン」表記になったコスパ重視の袋入りスープ麺。じゃがいもでん粉入りのコシのある油揚げ麺に、野菜エキスの濃いスープ。120g、515kcal、ナトリウム1,720mg（100gあたり429kcal・1,433mg）。コストコ32袋16,990ウォン（1袋約531ウォン）。",
         th="บะหมี่ซองน้ำซุปคุ้มราคาที่อตโตกิเปิดตัวในชื่อ O! Ramyeon เมื่อ 9 กันยายน 2019 และบนซองปี 2025 ใช้ชื่อ O'Ramyeon เส้นทอดผสมแป้งมันฝรั่งเคี้ยวหนึบในน้ำซุปเข้มข้นจากผัก 120 ก. 515 กิโลแคลอรี โซเดียม 1,720 มก. (ต่อ 100 ก. 429 กิโลแคลอรี · 1,433 มก.) คอสต์โก 32 ซอง 16,990 วอน (ซองละราว 531 วอน)",
         vi="Mì gói nước dùng giá tốt mà Ottogi ra mắt ngày 9/9/2019 với tên O! Ramyeon, trên bao bì năm 2025 in là O'Ramyeon. Sợi mì chiên dai có tinh bột khoai tây trong nước dùng đậm vị chiết xuất rau củ. 120 g, 515 kcal, natri 1.720 mg (100 g: 429 kcal · 1.433 mg). Costco 32 gói 16.990 won (khoảng 531 won/gói).",
         es="Ramen económico en bolsa que Ottogi lanzó como O! Ramyeon el 9 de septiembre de 2019 y que en el envase de 2025 figura como O'Ramyeon. Fideos fritos masticables con almidón de patata en un caldo intenso de extracto de verduras. 120 g, 515 kcal, 1.720 mg de sodio (429 kcal y 1.433 mg por 100 g). 16.990 wones el pack de 32 en Costco (unos 531 wones por bolsa)."),
       points=dict(ko=["오뚜기 가성비 봉지라면(2019년 '오!라면', 현 포장 '오라면')", "감자전분 쫄깃면 + 야채액기스 진한 국물", "120g 515kcal·나트륨 1,720mg, 봉지당 약 531원"],
                   en=["Ottogi's budget bagged ramyun (O! Ramyeon in 2019, O'Ramyeon now)", "Potato-starch chewy noodles in a deep vegetable-extract broth", "120 g, 515 kcal, 1,720 mg sodium; about ₩531 a bag"]),
       reviews=[("가성비헌터", 4, 2, "코스트코에서 사면 봉지당 500원대라 부담이 없어요.", "At Costco it costs around ₩500 a bag — easy on the wallet."),
                ("기본파", 4, 2, "자극적이지 않고 라면 본연의 국물 맛이 나요.", "Not flashy — just a straightforward classic broth."),
                ("면발러버", 4, 2, "감자전분이 들어가서인지 면이 부드럽고 쫄깃해요.", "The potato starch gives the noodles a soft, springy bite.")]),

  dict(id="ottogi-jjajangmyeon", ko="오뚜기 짜장면",
       en="Ottogi Jjajangmyeon",
       brand_ko="오뚜기", brand_en="Ottogi", country="KR", cat="jjajang", formats=["bag"],
       poster="images/ottogi-jjajangmyeon.jpg", posterFrom="메가마트 제품컷", tone="#3B2A1E",
       taste=dict(heat=1, salt=4, savor=4, nutty=2, sweet=3, body=4, noodle=4, arom=3),
       price=dict(bag=845, cup=None), released="2019-05",
       desc=dict(
         ko="오뚜기가 2019년 5월 내놓은 봉지 짜장라면. 직화로 볶아 향을 살린 짜장 소스와 감자전분을 넣은 굵은 면이 특징이다. 135g 585kcal·나트륨 1,050mg(100g당 433kcal·778mg). 메가마트 4입 3,380원(봉지당 845원).",
         en="A bagged jjajang ramen that Ottogi released in May 2019. Thick noodles with potato starch come with a flame-roasted black bean sauce. 135 g, 585 kcal, 1,050 mg sodium (433 kcal and 778 mg per 100 g). ₩3,380 for a four-pack at Megamart (₩845 a bag).",
         zh="不倒翁2019年5月推出的袋装炸酱面。加入马铃薯淀粉的粗面配以直火炒制、香气浓郁的炸酱。135克、585千卡、钠1,050毫克（每100克433千卡、778毫克）。MegaMart四袋装3,380韩元（每袋845韩元）。",
         ja="オットギが2019年5月に発売した袋入りジャジャン麺。直火で炒めて香りを出したジャジャンソースと、じゃがいもでん粉入りの太麺。135g、585kcal、ナトリウム1,050mg（100gあたり433kcal・778mg）。メガマート4袋3,380ウォン（1袋845ウォン）。",
         th="บะหมี่ซอสถั่วดำแบบซองที่อตโตกิออกเมื่อพฤษภาคม 2019 เส้นหนึบผสมแป้งมันฝรั่งกับซอสถั่วดำคั่วไฟแรง 135 ก. 585 กิโลแคลอรี โซเดียม 1,050 มก. (ต่อ 100 ก. 433 กิโลแคลอรี · 778 มก.) เมก้ามาร์ท 4 ซอง 3,380 วอน (ซองละ 845 วอน)",
         vi="Mì tương đen dạng gói do Ottogi ra mắt tháng 5/2019. Sợi mì dày có tinh bột khoai tây ăn cùng sốt tương đen rang lửa mạnh. 135 g, 585 kcal, natri 1.050 mg (100 g: 433 kcal · 778 mg). Megamart 4 gói 3.380 won (845 won/gói).",
         es="Fideos jjajang en bolsa que Ottogi lanzó en mayo de 2019. Fideos gruesos con almidón de patata con salsa de judía negra tostada a fuego vivo. 135 g, 585 kcal, 1.050 mg de sodio (433 kcal y 778 mg por 100 g). 3.380 wones el pack de cuatro en Megamart (845 wones por bolsa)."),
       points=dict(ko=["오뚜기 2019년 5월 출시 봉지 짜장라면", "직화 볶음 짜장 소스 + 감자전분 굵은 면", "135g 585kcal·나트륨 1,050mg, 845원"],
                   en=["Ottogi's bagged jjajang ramen from May 2019", "Flame-roasted black bean sauce with thick potato-starch noodles", "135 g, 585 kcal, 1,050 mg sodium; ₩845"]),
       reviews=[("짜장팬", 4, 2, "불맛이 은은하게 나서 기름진 맛이 덜해요.", "A subtle roasted note keeps it from tasting greasy."),
                ("가성비헌터", 4, 2, "4입 3,380원이면 짜장라면 중 가성비가 좋아요.", "₩3,380 for four is good value among jjajang noodles."),
                ("면발러버", 4, 3, "면이 굵어서 씹는 맛이 좋고 소스가 잘 묻어요.", "Thick noodles chew nicely and hold the sauce.")]),

  dict(id="ottogi-odongtongmyeon-cup", ko="오뚜기 오동통면 용기",
       en="Ottogi Odongtongmyeon Cup",
       brand_ko="오뚜기", brand_en="Ottogi", country="KR", cat="soup", formats=["cup"],
       poster="images/ottogi-odongtongmyeon-cup.jpg", posterFrom="제품 실사 컷(온라인 판매처)", tone="#8B2E1F",
       taste=dict(heat=2, salt=4, savor=4, nutty=1, sweet=1, body=3, noodle=4, arom=2),
       price=dict(bag=None, cup=1230), released=None,
       desc=dict(
         ko="오뚜기 오동통면의 용기 버전(100g). 통통한 면발과 다시마를 넣은 시원한 국물이 특징이다. 100g 415kcal·나트륨 1,550mg(100g당 415kcal·1,550mg). 6개 7,380원(개당 1,230원). 출시일 미확인.",
         en="The cup version of Ottogi Odongtongmyeon (100 g). Plump noodles in a clean broth with kelp. 100 g, 415 kcal, 1,550 mg sodium (415 kcal and 1,550 mg per 100 g). ₩7,380 for six (₩1,230 each). Release date not confirmed.",
         zh="不倒翁“乌冬乌冬面”的杯装版（100克）。饱满劲道的面条配以加入海带的清爽汤头。100克、415千卡、钠1,550毫克（每100克415千卡、1,550毫克）。六杯7,380韩元（每杯1,230韩元）。上市日期未确认。",
         ja="オットギ「オドントンミョン」のカップ版（100g）。ぷっくりした麺と昆布を入れた澄んだスープ。100g、415kcal、ナトリウム1,550mg（100gあたり415kcal・1,550mg）。6個7,380ウォン（1個1,230ウォン）。発売日は未確認。",
         th="เวอร์ชันถ้วยของอตโตกิ โอดงตงมยอน (100 ก.) เส้นอวบหนึบในน้ำซุปใสใส่สาหร่าย 100 ก. 415 กิโลแคลอรี โซเดียม 1,550 มก. (ต่อ 100 ก. 415 กิโลแคลอรี · 1,550 มก.) 6 ถ้วย 7,380 วอน (ถ้วยละ 1,230 วอน) วันที่วางจำหน่ายยังไม่ยืนยัน",
         vi="Phiên bản ly của Ottogi Odongtongmyeon (100 g). Sợi mì mập mạp trong nước dùng thanh có rong biển. 100 g, 415 kcal, natri 1.550 mg (100 g: 415 kcal · 1.550 mg). 6 ly 7.380 won (1.230 won/ly). Ngày ra mắt chưa xác nhận.",
         es="La versión en vaso de Ottogi Odongtongmyeon (100 g). Fideos rollizos en un caldo claro con alga kombu. 100 g, 415 kcal, 1.550 mg de sodio (415 kcal y 1.550 mg por 100 g). 7.380 wones por seis (1.230 cada uno). Fecha de lanzamiento sin confirmar."),
       points=dict(ko=["오뚜기 오동통면 용기면 100g", "통통한 면발 + 다시마 들어간 시원한 국물", "100g 415kcal·나트륨 1,550mg, 개당 1,230원"],
                   en=["Ottogi Odongtongmyeon cup, 100 g", "Plump noodles and a clean kelp broth", "100 g, 415 kcal, 1,550 mg sodium; ₩1,230"]),
       reviews=[("국물파", 4, 2, "다시마 국물이 시원해서 마지막까지 마시게 돼요.", "The kelp broth is so clean you finish every drop."),
                ("면발러버", 4, 3, "용기라도 면이 오동통해서 만족스러워요.", "Even in a cup, the noodles stay plump and satisfying."),
                ("가성비헌터", 4, 2, "1,230원이면 큰컵 중 평범하게 가성비 좋아요.", "At ₩1,230 it is solid value for a big cup.")]),

  dict(id="ottogi-snackmyeon-cup", ko="오뚜기 스낵면 컵",
       en="Ottogi Snackmyeon Cup",
       brand_ko="오뚜기", brand_en="Ottogi", country="KR", cat="soup", formats=["cup"],
       poster="images/ottogi-snackmyeon-cup.jpg", posterFrom="오뚜기몰 제품컷", tone="#F2B705",
       taste=dict(heat=2, salt=4, savor=4, nutty=1, sweet=1, body=3, noodle=3, arom=2),
       price=dict(bag=None, cup=1080), released=None,
       desc=dict(
         ko="오뚜기 스낵면의 소컵(62g). '밥 말아먹을 때 맛있는 라면'이라는 콘셉트의 담백한 국물과 얇은 면이 특징이다. 62g 260kcal·나트륨 1,360mg(100g당 419kcal·2,194mg). 오뚜기몰 1,080원. 출시일 미확인.",
         en="The small cup of Ottogi Snackmyeon (62 g), pitched as a light broth noodle that goes well with rice. Thin noodles in a clean soup. 62 g, 260 kcal, 1,360 mg sodium (419 kcal and 2,194 mg per 100 g). ₩1,080 at Ottogi Mall. Release date not confirmed.",
         zh="不倒翁“零食面”的小杯版（62克），主打“配饭吃更香的拉面”概念，汤头清淡、面条细。62克、260千卡、钠1,360毫克（每100克419千卡、2,194毫克）。不倒翁商城1,080韩元。上市日期未确认。",
         ja="オットギ「スネッミョン」の小カップ（62g）。「ご飯にかけて食べるとおいしいラーメン」をうたうあっさりスープと細麺。62g、260kcal、ナトリウム1,360mg（100gあたり419kcal・2,194mg）。オットギモール1,080ウォン。発売日は未確認。",
         th="ถ้วยเล็กของอตโตกิ สแน็กมยอน (62 ก.) จุดขายเป็นบะหมี่น้ำซุปเบา ๆ ที่กินกับข้าวอร่อย เส้นบางในน้ำซุปใส 62 ก. 260 กิโลแคลอรี โซเดียม 1,360 มก. (ต่อ 100 ก. 419 กิโลแคลอรี · 2,194 มก.) อตโตกิมอลล์ 1,080 วอน วันที่วางจำหน่ายยังไม่ยืนยัน",
         vi="Ly nhỏ của Ottogi Snackmyeon (62 g), được giới thiệu là mì nước thanh ăn kèm cơm rất ngon. Sợi mì mảnh trong nước dùng trong. 62 g, 260 kcal, natri 1.360 mg (100 g: 419 kcal · 2.194 mg). Ottogi Mall 1.080 won. Ngày ra mắt chưa xác nhận.",
         es="El vaso pequeño de Ottogi Snackmyeon (62 g), presentado como un fideo de caldo suave ideal para acompañar arroz. Fideos finos en un caldo limpio. 62 g, 260 kcal, 1.360 mg de sodio (419 kcal y 2.194 mg por 100 g). 1.080 wones en Ottogi Mall. Fecha de lanzamiento sin confirmar."),
       points=dict(ko=["오뚜기 스낵면 소컵 62g", "'밥 말아먹을 때 맛있는' 담백한 국물 + 얇은 면", "62g 260kcal·나트륨 1,360mg, 1,080원"],
                   en=["Ottogi Snackmyeon small cup, 62 g", "Light broth and thin noodles made for pairing with rice", "62 g, 260 kcal, 1,360 mg sodium; ₩1,080"]),
       reviews=[("밥도둑", 4, 2, "국물이 담백해서 밥 말아 먹기 딱 좋아요.", "The clean broth is perfect for pouring over rice."),
                ("작은컵팬", 3, 2, "62g이라 간식으로 먹기 좋은 양이에요.", "At 62 g it is a nice snack-sized portion."),
                ("라면탐정", 3, 2, "맛은 무난하고 나트륨은 살짝 높은 편이에요.", "A straightforward taste, though sodium runs a bit high.")]),

  # ---------------------------------------------------------------
  # 일본 5종 (세븐일레븐 7프리미엄 PB)
  # ---------------------------------------------------------------
  dict(id="seven-premium-iidashoten-wantan-shoyu", ko="7프리미엄 飯田商店 완탕 쇼유 라멘",
       en="7 Premium Iidashoten Wontan Shoyu Ramen",
       brand_ko="세븐일레븐", brand_en="7-Eleven", country="JP", cat="soup", formats=["cup"],
       poster="images/seven-premium-iidashoten-wantan-shoyu.jpg", posterFrom="세븐일레븐 공식 제품컷", tone="#B89B5E",
       taste=dict(heat=1, salt=4, savor=5, nutty=3, sweet=1, body=5, noodle=4, arom=4),
       price=dict(bag=None, cup=328), released="2025-02-11",
       desc=dict(
         ko="세븐일레븐 PB '7프리미엄'에서 2025년 2월 11일 내놓은 라멘 명가 '飯田商店(이이다쇼텐)' 감수 컵라면. 닛신식품이 제조한다. 간장 베이스에 닭·돼지·해물의 감칠맛을 더한 국물에 차슈·멘마·네기와 완탕 3개가 들어간다. 151g(면 85g) 509kcal·나트륨 2,987mg(식염 7.6g×393·100g당 337kcal·1,978mg). 328엔(세전, 세후 354.24엔), 5분.",
         en="A 7-Eleven private-brand '7 Premium' cup supervised by the ramen shop Iidashoten, launched on 11 February 2025 and made by Nissin. A shoyu base layered with chicken, pork and seafood umami, with chashu, menma, scallion and three wontons. 151 g (85 g noodles), 509 kcal, 2,987 mg sodium (7.6 g salt × 393; 337 kcal and 1,978 mg per 100 g). ¥328 before tax (¥354.24 with tax), 5 minutes.",
         zh="7-Eleven自有品牌“7 Premium”于2025年2月11日推出的拉面名店“饭田商店”监制杯面，由日清食品制造。酱油底汤融合鸡肉、猪肉与海鲜鲜味，配叉烧、笋干、葱及3个馄饨。151克（面85克）、509千卡、钠2,987毫克（食盐7.6克×393；每100克337千卡、1,978毫克）。328日元（不含税，含税354.24日元），5分钟。",
         ja="セブン-イレブンPB「7プレミアム」から2025年2月11日に発売されたラーメン名店「飯田商店」監修のカップ麺。日清食品製造。醤油ベースに鶏・豚・魚介のうまみを重ねたスープに、焼豚・メンマ・ねぎとワンタン3個。151g（めん85g）、509kcal、ナトリウム2,987mg（食塩相当量7.6g×393、100gあたり337kcal・1,978mg）。328円（税別、税込354.24円）、5分。",
         th="คัพแบรนด์ 7 Premium ของเซเว่นอีเลฟเว่น ภายใต้การดูแลของร้านราเมนชื่อดัง อีดะโชเท็น วางขาย 11 กุมภาพันธ์ 2025 ผลิตโดยนิสชิน น้ำซุปโชยุผสมความอร่อยของไก่ หมู และทะเล ใส่ชาชู เม็นมะ ต้นหอม และเกี๊ยว 3 ชิ้น 151 ก. (เส้น 85 ก.) 509 กิโลแคลอรี โซเดียม 2,987 มก. (เกลือ 7.6 ก. × 393; ต่อ 100 ก. 337 กิโลแคลอรี · 1,978 มก.) 328 เยน (ก่อนภาษี, รวมภาษี 354.24 เยน) 5 นาที",
         vi="Mì cốc nhãn riêng 7 Premium của 7-Eleven do tiệm ramen Iidashoten giám sát, bán từ 11/2/2025, do Nissin sản xuất. Nước dùng shoyu kết hợp vị ngọt của gà, heo và hải sản, kèm chashu, menma, hành lá và 3 viên hoành thánh. 151 g (mì 85 g), 509 kcal, natri 2.987 mg (muối 7,6 g × 393; 100 g: 337 kcal · 1.978 mg). 328 yên (chưa thuế, có thuế 354,24 yên), 5 phút.",
         es="Vaso de marca blanca 7 Premium de 7-Eleven supervisado por el famoso restaurante Iidashoten, lanzado el 11 de febrero de 2025 y fabricado por Nissin. Base de shoyu con umami de pollo, cerdo y marisco, con chashu, menma, cebolleta y tres wantanes. 151 g (85 g de fideos), 509 kcal, 2.987 mg de sodio (7,6 g de sal × 393; 337 kcal y 1.978 mg por 100 g). 328 yenes sin impuestos (354,24 con ellos), 5 minutos."),
       points=dict(ko=["세븐일레븐 7프리미엄 × 飯田商店 감수(닛신 제조)", "닭·돼지·해물 감칠맛 쇼유 국물 + 완탕 3개", "151g 509kcal·식염 7.6g, 328엔(세전)"],
                   en=["7-Eleven 7 Premium × Iidashoten (made by Nissin)", "Chicken, pork and seafood shoyu broth with three wontons", "151 g, 509 kcal, 7.6 g salt; ¥328 before tax"]),
       reviews=[("라멘덕후", 5, 3, "완탕이 3개나 들어 있어서 한 컵인데도 푸짐해요.", "Three wontons make it feel generous for a single cup."),
                ("쇼유팬", 4, 2, "간장 향이 깔끔하고 닭·돼지 국물이 진해요.", "Clean soy aroma with a deep chicken-and-pork broth."),
                ("가성비헌터", 3, 2, "328엔은 편의점 컵 중 비싼 편이지만 값은 해요.", "¥328 is steep for a convenience cup, but it delivers.")]),

  dict(id="seven-premium-moukotanmen-nakamoto-karashibi-miso", ko="7프리미엄 몽골탄멘나카모토 카라시비 미소",
       en="7 Premium Mouko Tanmen Nakamoto Karashibi Miso",
       brand_ko="세븐일레븐", brand_en="7-Eleven", country="JP", cat="soup", formats=["cup"],
       poster="images/seven-premium-moukotanmen-nakamoto-karashibi-miso.jpg", posterFrom="세븐일레븐 공식 제품컷", tone="#C8102E",
       taste=dict(heat=4, salt=5, savor=5, nutty=2, sweet=1, body=5, noodle=3, arom=4),
       price=dict(bag=None, cup=240), released="2019-10-29",
       desc=dict(
         ko="세븐일레븐 PB '7프리미엄'의 인기 컵라면. 도쿄라멘 명가 '몽골탄멘 나카모토' 감수로, 2008년 11월 26일에 첫 출시되고 2019년 10월 29일 리뉴얼됐다. 닛신식품이 제조한다. 돼지고기·닭고기 베이스에 미소와 고추의 매운맛을 더하고 별첨 '辛旨오일'이 들어간다. 122g(면 85g) 542kcal·나트륨 2,437mg(식염 6.2g×393·100g당 444kcal·1,998mg). 240엔(세전, 세후 259.20엔), 5분, 뜨거운 물 400ml.",
         en="A hit 7-Eleven '7 Premium' cup supervised by Tokyo's Mouko Tanmen Nakamoto. First sold on 26 November 2008 and renewed on 29 October 2019, it is made by Nissin. A pork and chicken base with miso and chili heat, plus a separate karashibi chili oil. 122 g (85 g noodles), 542 kcal, 2,437 mg sodium (6.2 g salt × 393; 444 kcal and 1,998 mg per 100 g). ¥240 before tax (¥259.20 with tax), 5 minutes, 400 ml water.",
         zh="7-Eleven自有品牌“7 Premium”的人气杯面，由东京拉面名店“蒙古汤面中本”监制，2008年11月26日首次上市、2019年10月29日改版，日清食品制造。猪骨与鸡骨底汤加入味噌和辣椒的辣味，另附“辛旨油”。122克（面85克）、542千卡、钠2,437毫克（食盐6.2克×393；每100克444千卡、1,998毫克）。240日元（不含税，含税259.20日元），5分钟，热水400毫升。",
         ja="セブン-イレブンPB「7プレミアム」の人気カップ麺。東京ラーメン名店「蒙古タンメン中本」監修で、2008年11月26日初発売、2019年10月29日リニューアル。日清食品製造。豚・鶏ベースに味噌と唐辛子の辛みを加え、別添の「辛旨オイル」付き。122g（めん85g）、542kcal、ナトリウム2,437mg（食塩相当量6.2g×393、100gあたり444kcal・1,998mg）。240円（税別、税込259.20円）、5分、熱湯400ml。",
         th="คัพยอดนิยมของ 7-Eleven 7 Premium ภายใต้การดูแลของร้านราเมนโตเกียว มองโกลทันเมน นากาโมโตะ เริ่มขาย 26 พฤศจิกายน 2008 ปรับสูตร 29 ตุลาคม 2019 ผลิตโดยนิสชิน น้ำซุปหมูและไก่ใส่มิโสะและพริกเผ็ด พร้อมน้ำมันพริกคาราชิบิแยกซอง 122 ก. (เส้น 85 ก.) 542 กิโลแคลอรี โซเดียม 2,437 มก. (เกลือ 6.2 ก. × 393; ต่อ 100 ก. 444 กิโลแคลอรี · 1,998 มก.) 240 เยน (ก่อนภาษี, รวมภาษี 259.20 เยน) 5 นาที น้ำร้อน 400 มล.",
         vi="Mì cốc bán chạy của 7-Eleven 7 Premium do quán Mouko Tanmen Nakamoto (Tokyo) giám sát. Ra mắt lần đầu 26/11/2008, đổi mới 29/10/2019, do Nissin sản xuất. Nước dùng heo và gà thêm miso và ớt cay, kèm gói dầu ớt karashibi riêng. 122 g (mì 85 g), 542 kcal, natri 2.437 mg (muối 6,2 g × 393; 100 g: 444 kcal · 1.998 mg). 240 yên (chưa thuế, có thuế 259,20 yên), 5 phút, 400 ml nước sôi.",
         es="Vaso popular de la marca blanca 7 Premium de 7-Eleven, supervisado por el restaurante tokiota Mouko Tanmen Nakamoto. Se vendió por primera vez el 26 de noviembre de 2008 y se renovó el 29 de octubre de 2019; lo fabrica Nissin. Base de cerdo y pollo con miso y picante de chile, más un aceite karashibi aparte. 122 g (85 g de fideos), 542 kcal, 2.437 mg de sodio (6,2 g de sal × 393; 444 kcal y 1.998 mg por 100 g). 240 yenes sin impuestos (259,20 con ellos), 5 minutos, 400 ml de agua."),
       points=dict(ko=["세븐일레븐 7프리미엄 × 몽골탄멘 나카모토 (2008년 첫 출시)", "미소·고추의 매운맛 + 별첨 辛旨오일", "122g 542kcal·식염 6.2g, 240엔(세전)"],
                   en=["7-Eleven 7 Premium × Mouko Tanmen Nakamoto (first sold 2008)", "Miso and chili heat with a separate karashibi oil", "122 g, 542 kcal, 6.2 g salt; ¥240 before tax"]),
       reviews=[("매운맛연구소", 4, 4, "맵기는 있지만 미소 감칠맛이 받쳐 줘서 계속 먹게 돼요.", "Spicy, yet the miso richness keeps you coming back."),
                ("나카모토팬", 5, 4, "가게 국물을 꽤 잘 살렸어요. 별첨 오일이 포인트예요.", "It captures the shop's broth well — the extra oil is key."),
                ("위장주의", 3, 4, "나트륨이 높아서 국물은 절반만 마시는 편이에요.", "High in sodium — I only drink half the broth.")]),

  dict(id="seven-premium-santoka-asahikawa-tonkotsu-shio", ko="7프리미엄 산토카 아사히카와 돈코츠 시오",
       en="7 Premium Santoka Asahikawa Tonkotsu Shio",
       brand_ko="세븐일레븐", brand_en="7-Eleven", country="JP", cat="soup", formats=["cup"],
       poster="images/seven-premium-santoka-asahikawa-tonkotsu-shio.jpg", posterFrom="세븐일레븐 공식 제품컷", tone="#1F4E79",
       taste=dict(heat=1, salt=4, savor=5, nutty=2, sweet=1, body=5, noodle=4, arom=3),
       price=dict(bag=None, cup=328), released="2024-09-16",
       desc=dict(
         ko="세븐일레븐 PB '7프리미엄'에서 2024년 9월 16일 리뉴얼된 아사히카와 라멘 명가 '山頭火(산토카)' 감수 컵라면. 닛신식품이 제조한다. 돼지고기·닭고기 육수에 소금·된장을 맞춘 돈코츠 소금 국물과 차슈·네기 등 건더기가 들어간다. 133g(면 80g) 513kcal·나트륨 2,751mg(식염 7.0g×393·100g당 386kcal·2,068mg). 328엔(세전), 4분, 뜨거운 물 450ml.",
         en="The 7-Eleven '7 Premium' cup supervised by the Asahikawa ramen shop Santoka, renewed on 16 September 2024 and made by Nissin. A pork and chicken tonkotsu shio broth balanced with salt and miso, with chashu and scallion. 133 g (80 g noodles), 513 kcal, 2,751 mg sodium (7.0 g salt × 393; 386 kcal and 2,068 mg per 100 g). ¥328 before tax, 4 minutes, 450 ml water.",
         zh="7-Eleven自有品牌“7 Premium”于2024年9月16日改版的旭川拉面名店“山头火”监制杯面，日清食品制造。猪骨与鸡骨汤以盐和味噌调味，配叉烧、葱等配料。133克（面80克）、513千卡、钠2,751毫克（食盐7.0克×393；每100克386千卡、2,068毫克）。328日元（不含税），4分钟，热水450毫升。",
         ja="セブン-イレブンPB「7プレミアム」から2024年9月16日にリニューアルされた旭川ラーメン名店「山頭火」監修のカップ麺。日清食品製造。豚・鶏スープに塩と味噌を合わせた豚骨塩スープに、焼豚・ねぎなどの具。133g（めん80g）、513kcal、ナトリウム2,751mg（食塩相当量7.0g×393、100gあたり386kcal・2,068mg）。328円（税別）、4分、熱湯450ml。",
         th="คัพ 7 Premium ของเซเว่นอีเลฟเว่น ภายใต้การดูแลของร้านราเมนอาซาฮิกาวะ ซันโตกะ ปรับสูตร 16 กันยายน 2024 ผลิตโดยนิสชิน น้ำซุปโทนโกสึชิโอะจากหมูและไก่ปรุงด้วยเกลือและมิโสะ ใส่ชาชูและต้นหอม 133 ก. (เส้น 80 ก.) 513 กิโลแคลอรี โซเดียม 2,751 มก. (เกลือ 7.0 ก. × 393; ต่อ 100 ก. 386 กิโลแคลอรี · 2,068 มก.) 328 เยน (ก่อนภาษี) 4 นาที น้ำร้อน 450 มล.",
         vi="Mì cốc 7 Premium của 7-Eleven do quán ramen Santoka ở Asahikawa giám sát, đổi mới ngày 16/9/2024, do Nissin sản xuất. Nước dùng tonkotsu shio từ heo và gà cân bằng muối và miso, kèm chashu và hành lá. 133 g (mì 80 g), 513 kcal, natri 2.751 mg (muối 7,0 g × 393; 100 g: 386 kcal · 2.068 mg). 328 yên (chưa thuế), 4 phút, 450 ml nước sôi.",
         es="Vaso 7 Premium de 7-Eleven supervisado por el restaurante de Asahikawa Santoka, renovado el 16 de septiembre de 2024 y fabricado por Nissin. Caldo tonkotsu shio de cerdo y pollo equilibrado con sal y miso, con chashu y cebolleta. 133 g (80 g de fideos), 513 kcal, 2.751 mg de sodio (7,0 g de sal × 393; 386 kcal y 2.068 mg por 100 g). 328 yenes sin impuestos, 4 minutos, 450 ml de agua."),
       points=dict(ko=["세븐일레븐 7프리미엄 × 山頭火 감수(닛신 제조)", "돈코츠 소금 국물 + 차슈·네기 건더기", "133g 513kcal·식염 7.0g, 328엔(세전)"],
                   en=["7-Eleven 7 Premium × Santoka (made by Nissin)", "Tonkotsu shio broth with chashu and scallion", "133 g, 513 kcal, 7.0 g salt; ¥328 before tax"]),
       reviews=[("삿포로라면팬", 4, 3, "돼지뼈 맛이 진하지만 소금 국물이라 깔끔해요.", "Rich pork bone yet clean thanks to the salt broth."),
                ("산토카팬", 4, 3, "가게 라멘의 느낌이 꽤 잘 살아 있어요.", "It captures the shop's ramen quite well."),
                ("가성비헌터", 3, 2, "328엔이지만 건더기와 국물 수준이 높아요.", "¥328, but the broth and toppings are a cut above.")]),

  dict(id="seven-premium-ippudo-akamaru-shinmi", ko="7프리미엄 입푸도 아카마루신미 하카타 돈코츠",
       en="7 Premium Ippudo Akamaru Shinmi Hakata Tonkotsu",
       brand_ko="세븐일레븐", brand_en="7-Eleven", country="JP", cat="soup", formats=["cup"],
       poster="images/seven-premium-ippudo-akamaru-shinmi.jpg", posterFrom="세븐일레븐 공식 제품컷", tone="#C0392B",
       taste=dict(heat=2, salt=5, savor=5, nutty=2, sweet=1, body=5, noodle=4, arom=4),
       price=dict(bag=None, cup=328), released="2024-08-12",
       desc=dict(
         ko="세븐일레븐 PB '7프리미엄'에서 2024년 8월 12일 리뉴얼된 하카타 돈코츠 명가 '一風堂(입푸도)' 감수 컵라면. 닛신식품이 제조한다. 입푸도의 대표 메뉴 '赤丸新味'를 컵으로 옮긴 돼지뼈 국물에 차슈·네기 건더기가 들어간다. 129g(면 75g) 493kcal·나트륨 3,144mg(식염 8.0g×393·100g당 382kcal·2,437mg). 328엔(세전), 3분.",
         en="The 7-Eleven '7 Premium' cup supervised by the Hakata tonkotsu shop Ippudo, renewed on 12 August 2024 and made by Nissin. It recreates Ippudo's signature Akamaru Shinmi in a cup, with a pork bone broth, chashu and scallion. 129 g (75 g noodles), 493 kcal, 3,144 mg sodium (8.0 g salt × 393; 382 kcal and 2,437 mg per 100 g). ¥328 before tax, 3 minutes.",
         zh="7-Eleven自有品牌“7 Premium”于2024年8月12日改版的博多豚骨名店“一风堂”监制杯面，日清食品制造。把一风堂招牌“赤丸新味”做成杯面，猪骨汤配叉烧、葱。129克（面75克）、493千卡、钠3,144毫克（食盐8.0克×393；每100克382千卡、2,437毫克）。328日元（不含税），3分钟。",
         ja="セブン-イレブンPB「7プレミアム」から2024年8月12日にリニューアルされた博多豚骨名店「一風堂」監修のカップ麺。日清食品製造。一風堂の看板「赤丸新味」をカップにした豚骨スープに、焼豚・ねぎ。129g（めん75g）、493kcal、ナトリウム3,144mg（食塩相当量8.0g×393、100gあたり382kcal・2,437mg）。328円（税別）、3分。",
         th="คัพ 7 Premium ของเซเว่นอีเลฟเว่น ภายใต้การดูแลของร้านโทนโกสึฮากาตะ อิปปูโด ปรับสูตร 12 สิงหาคม 2024 ผลิตโดยนิสชิน นำเมนูซิกเนเจอร์ อาคามารุชินมิ มาทำเป็นคัพ น้ำซุปกระดูกหมู ใส่ชาชูและต้นหอม 129 ก. (เส้น 75 ก.) 493 กิโลแคลอรี โซเดียม 3,144 มก. (เกลือ 8.0 ก. × 393; ต่อ 100 ก. 382 กิโลแคลอรี · 2,437 มก.) 328 เยน (ก่อนภาษี) 3 นาที",
         vi="Mì cốc 7 Premium của 7-Eleven do quán tonkotsu Hakata Ippudo giám sát, đổi mới ngày 12/8/2024, do Nissin sản xuất. Tái hiện món đặc trưng Akamaru Shinmi của Ippudo với nước dùng xương heo, chashu và hành lá. 129 g (mì 75 g), 493 kcal, natri 3.144 mg (muối 8,0 g × 393; 100 g: 382 kcal · 2.437 mg). 328 yên (chưa thuế), 3 phút.",
         es="Vaso 7 Premium de 7-Eleven supervisado por el restaurante tonkotsu de Hakata Ippudo, renovado el 12 de agosto de 2024 y fabricado por Nissin. Recrea el Akamaru Shinmi de Ippudo con caldo de hueso de cerdo, chashu y cebolleta. 129 g (75 g de fideos), 493 kcal, 3.144 mg de sodio (8,0 g de sal × 393; 382 kcal y 2.437 mg por 100 g). 328 yenes sin impuestos, 3 minutos."),
       points=dict(ko=["세븐일레븐 7프리미엄 × 一風堂 赤丸新味(닛신 제조)", "하카타 돈코츠 국물 + 차슈·네기", "129g 493kcal·식염 8.0g, 328엔(세전)"],
                   en=["7-Eleven 7 Premium × Ippudo Akamaru Shinmi (made by Nissin)", "Hakata tonkotsu broth with chashu and scallion", "129 g, 493 kcal, 8.0 g salt; ¥328 before tax"]),
       reviews=[("돈코츠러버", 4, 3, "돼지뼈 국물이 진하고 3분이면 먹을 수 있어요.", "Deep pork bone broth, ready in just 3 minutes."),
                ("입푸도팬", 4, 3, "가게 아카마루신미 맛이 나름 잘 살아 있어요.", "It does a decent job of recreating Akamaru Shinmi."),
                ("짠맛주의", 3, 4, "나트륨 3,144mg이라 국물은 남기는 게 좋아요.", "At 3,144 mg sodium, leave some broth behind.")]),

  dict(id="seven-premium-sumire-sapporo-nokomiso", ko="7프리미엄 스미레 삿포로 농후 미소",
       en="7 Premium Sumire Sapporo Nokomiso",
       brand_ko="세븐일레븐", brand_en="7-Eleven", country="JP", cat="soup", formats=["cup"],
       poster="images/seven-premium-sumire-sapporo-nokomiso.jpg", posterFrom="세븐일레븐 공식 제품컷", tone="#7A3E1D",
       taste=dict(heat=2, salt=5, savor=5, nutty=3, sweet=2, body=5, noodle=4, arom=4),
       price=dict(bag=None, cup=328), released="2024-08-12",
       desc=dict(
         ko="세븐일레븐 PB '7프리미엄'에서 2024년 8월 12일 리뉴얼된 삿포로 미소라멘 명가 'すみれ(스미레)' 감수 컵라면. 닛신식품이 제조한다. 돼지고기·채소의 감칠맛이 도는 농후한 미소 국물에 차슈·네기 등 건더기가 들어간다. 145g(면 80g) 579kcal·나트륨 3,183mg(식염 8.1g×393·100g당 399kcal·2,195mg). 328엔(세전), 5분, 뜨거운 물 500ml.",
         en="The 7-Eleven '7 Premium' cup supervised by the Sapporo miso ramen shop Sumire, renewed on 12 August 2024 and made by Nissin. A rich miso broth with pork and vegetable depth, topped with chashu and scallion. 145 g (80 g noodles), 579 kcal, 3,183 mg sodium (8.1 g salt × 393; 399 kcal and 2,195 mg per 100 g). ¥328 before tax, 5 minutes, 500 ml water.",
         zh="7-Eleven自有品牌“7 Premium”于2024年8月12日改版的札幌味噌拉面名店“纯”监制杯面，日清食品制造。猪肉与蔬菜鲜味浓郁的味噌汤，配叉烧、葱等配料。145克（面80克）、579千卡、钠3,183毫克（食盐8.1克×393；每100克399千卡、2,195毫克）。328日元（不含税），5分钟，热水500毫升。",
         ja="セブン-イレブンPB「7プレミアム」から2024年8月12日にリニューアルされた札幌味噌ラーメン名店「すみれ」監修のカップ麺。日清食品製造。豚と野菜のうまみが効いた濃厚味噌スープに、焼豚・ねぎ。145g（めん80g）、579kcal、ナトリウム3,183mg（食塩相当量8.1g×393、100gあたり399kcal・2,195mg）。328円（税別）、5分、熱湯500ml。",
         th="คัพ 7 Premium ของเซเว่นอีเลฟเว่น ภายใต้การดูแลของร้านมิโสะซัปโปโร สุมิเระ ปรับสูตร 12 สิงหาคม 2024 ผลิตโดยนิสชิน น้ำซุปมิโสะเข้มข้นจากหมูและผัก ใส่ชาชูและต้นหอม 145 ก. (เส้น 80 ก.) 579 กิโลแคลอรี โซเดียม 3,183 มก. (เกลือ 8.1 ก. × 393; ต่อ 100 ก. 399 กิโลแคลอรี · 2,195 มก.) 328 เยน (ก่อนภาษี) 5 นาที น้ำร้อน 500 มล.",
         vi="Mì cốc 7 Premium của 7-Eleven do quán miso ramen Sumire ở Sapporo giám sát, đổi mới ngày 12/8/2024, do Nissin sản xuất. Nước dùng miso đậm đà từ heo và rau củ, kèm chashu và hành lá. 145 g (mì 80 g), 579 kcal, natri 3.183 mg (muối 8,1 g × 393; 100 g: 399 kcal · 2.195 mg). 328 yên (chưa thuế), 5 phút, 500 ml nước sôi.",
         es="Vaso 7 Premium de 7-Eleven supervisado por el restaurante de miso de Sapporo Sumire, renovado el 12 de agosto de 2024 y fabricado por Nissin. Caldo intenso de miso con fondo de cerdo y verduras, con chashu y cebolleta. 145 g (80 g de fideos), 579 kcal, 3.183 mg de sodio (8,1 g de sal × 393; 399 kcal y 2.195 mg por 100 g). 328 yenes sin impuestos, 5 minutos, 500 ml de agua."),
       points=dict(ko=["세븐일레븐 7프리미엄 × すみれ 감수(닛신 제조)", "농후 미소 국물 + 차슈·네기", "145g 579kcal·식염 8.1g, 328엔(세전)"],
                   en=["7-Eleven 7 Premium × Sumire (made by Nissin)", "Rich miso broth with chashu and scallion", "145 g, 579 kcal, 8.1 g salt; ¥328 before tax"]),
       reviews=[("미소팬", 4, 3, "국물이 꾸덕하고 진해서 마지막까지 맛있어요.", "Thick, rich broth that stays tasty to the last sip."),
                ("삿포로라면팬", 4, 3, "삿포로 미소라멘 특유의 진함이 잘 살아 있어요.", "It nails that rich Sapporo miso character."),
                ("가성비헌터", 3, 3, "328엔이지만 145g에 579kcal라 한 끼는 돼요.", "¥328, but 145 g and 579 kcal make a full meal.")]),

  # ---------------------------------------------------------------
  # 해외 5종
  # ---------------------------------------------------------------
  dict(id="arih-modern-noodle-doenjang-butter-us", ko="아리 모던누들 된장버터 (미국)",
       en="ARIH Modern Noodle Doenjang Butter (US)",
       brand_ko="팔도", brand_en="Paldo", country="US", cat="stir", formats=["bag"],
       poster="images/arih-modern-noodle-doenjang-butter-us.jpg", posterFrom="Weee 판매처 제품컷", tone="#D9B56B",
       taste=dict(heat=1, salt=5, savor=5, nutty=5, sweet=2, body=4, noodle=4, arom=3),
       price=dict(bag=2.19, cup=None), released="2026-10-28",
       desc=dict(
         ko="팔도와 하이브가 합작한 미국 전용 라인 'ARIH 모던누들'의 8번째 맛. 2026년 10월 28일 공개돼 월마트에서 독점 판매한다. 한국 된장에 땅콩버터·버터·체다 치즈 분말을 더한 크리미 볶음면으로 넓은 페투치니식 면을 쓴다. 130g·나트륨 1,420mg. 열량은 미확인. 4입 약 8.8~11.99달러(개당 약 2.19~3.00달러).",
         en="The eighth flavour of ARIH Modern Noodles, the US-first line from the Paldo and HYBE joint venture. Revealed on 28 October 2026 and sold exclusively at Walmart. A creamy tossed noodle that combines Korean doenjang with peanut butter, butter and cheddar cheese powder on wide fettuccine-style noodles. 130 g, 1,420 mg sodium. Calories not confirmed. About $8.8–11.99 for a four-pack (roughly $2.19–3.00 each).",
         zh="八道与HYBE合资、面向美国市场的ARIH Modern Noodle系列第8款口味。2026年10月28日公开，沃尔玛独家销售。把韩国大酱与花生酱、黄油、切达奶酪粉结合的奶油拌面，使用宽扁的意式宽面。130克、钠1,420毫克。热量未确认。4袋约8.8~11.99美元（每袋约2.19~3.00美元）。",
         ja="パルドとHYBEの合弁による米国専用ライン「ARIHモダンヌードル」の8番目の味。2026年10月28日に発表され、ウォルマート限定販売。韓国のテンジャンにピーナッツバター・バター・チェダーチーズパウダーを合わせたクリーミーな混ぜ麺で、幅広のフェットチーネ風麺を使う。130g、ナトリウム1,420mg。カロリーは未確認。4袋約8.8〜11.99ドル（1袋約2.19〜3.00ドル）。",
         th="รสที่ 8 ของ ARIH Modern Noodle ไลน์สำหรับตลาดสหรัฐจากบริษัทร่วมทุนปัลโดและ HYBE เปิดตัว 28 ตุลาคม 2026 ขายเฉพาะที่วอลมาร์ต เป็นบะหมี่คลุกซอสครีมี่ผสมเดนจังเกาหลี เนยถั่ว เนย และผงชีสเชดดาร์ ใช้เส้นแบนกว้างแบบเฟตตูชินี 130 ก. โซเดียม 1,420 มก. กิโลแคลอรี ยังไม่ยืนยัน แพค 4 ซองราว 8.8-11.99 ดอลลาร์ (ซองละราว 2.19-3.00 ดอลลาร์)",
         vi="Hương vị thứ 8 của ARIH Modern Noodle, dòng dành riêng cho thị trường Mỹ của liên doanh Paldo và HYBE. Công bố ngày 28/10/2026, bán độc quyền tại Walmart. Mì trộn sốt kem kết hợp tương đậu nành Hàn Quốc với bơ đậu phộng, bơ và bột phô mai cheddar trên sợi mì rộng kiểu fettuccine. 130 g, natri 1.420 mg. Năng lượng chưa xác nhận. 4 gói khoảng 8,8–11,99 USD (khoảng 2,19–3,00 USD/gói).",
         es="El octavo sabor de ARIH Modern Noodle, la línea para EE. UU. de la empresa conjunta de Paldo y HYBE. Presentado el 28 de octubre de 2026 y vendido en exclusiva en Walmart. Fideos anchos estilo fetuccini con una salsa cremosa que mezcla doenjang coreano con crema de cacahuete, mantequilla y queso cheddar en polvo. 130 g, 1.420 mg de sodio. Calorías sin confirmar. Unos 8,8–11,99 dólares el pack de cuatro (2,19–3,00 por unidad)."),
       points=dict(ko=["ARIH 모던누들 8번째 맛 '된장버터'(2026-10-28)", "된장 + 땅콩버터·버터·체다 치즈 크리미 볶음면", "130g·나트륨 1,420mg·열량 미확인·4입 $8.8~11.99"],
                   en=["ARIH Modern Noodle's eighth flavour, Doenjang Butter (28 Oct 2026)", "Doenjang, peanut butter, butter and cheddar creamy tossed noodles", "130 g, 1,420 mg sodium; calories not confirmed; 4-pack $8.8–11.99"]),
       reviews=[("피넛버터팬", 5, 2, "된장 향에 땅콩버터 고소함이 어울려 재미있는 맛이에요.", "Fermented soybean paste and peanut butter make a surprisingly good pair."),
                ("아리팬", 4, 2, "미국에서만 팔아서 아쉽지만 면발은 역시 좋아요.", "Shame it is US-only, but the noodles are excellent."),
                ("짠맛주의", 3, 2, "나트륨이 1,420mg이라 조금 짜게 느껴질 수 있어요.", "At 1,420 mg sodium it can taste quite salty.")]),

  dict(id="sun-noodle-jiro-style-garlic-shoyu-us", ko="Sun Noodle 지로 스타일 갈릭 쇼유 (미국)",
       en="Sun Noodle Jiro Style Garlic Shoyu (US)",
       brand_ko="선 누들", brand_en="Sun Noodle", country="US", cat="soup", formats=["bag"],
       poster="images/sun-noodle-jiro-style-garlic-shoyu-us.jpg", posterFrom="Sun Noodle 공식 제품컷", tone="#1A1A1A",
       taste=dict(heat=1, salt=5, savor=5, nutty=3, sweet=1, body=5, noodle=5, arom=5),
       price=dict(bag=6.59, cup=None), released=None,
       desc=dict(
         ko="미국 Sun Noodle이 만드는 냉장 생면 키트. 도쿄의 지로계 라멘집에서 영감을 받은 굵은 생면과 돼지고기 감칠맛이 도는 마늘 간장 수프가 1인분으로 들어 있다. 258g 530kcal·나트륨 1,880mg(100g당 205kcal·729mg). 면을 6분 삶아 수프를 붓고 양배추·숙주·마늘을 올려 먹는다. 4.39~6.59달러. 출시일 미확인.",
         en="A refrigerated fresh-noodle kit from Sun Noodle in the US. One serving of extra-thick fresh noodles inspired by Tokyo's Jiro-style ramen shops plus a garlic shoyu soup with pork richness. 258 g, 530 kcal, 1,880 mg sodium (205 kcal and 729 mg per 100 g). Boil the noodles for 6 minutes, add the soup and top with cabbage, bean sprouts and garlic. $4.39–6.59. Release date not confirmed.",
         zh="美国Sun Noodle的冷藏生面套装。受东京二郎系拉面店启发的粗生面，配以带猪肉鲜味的大蒜酱油汤，1人份。258克、530千卡、钠1,880毫克（每100克205千卡、729毫克）。面条煮6分钟，加入汤并铺上卷心菜、豆芽和蒜。4.39~6.59美元。上市日期未确认。",
         ja="米国Sun Noodleの冷蔵生麺キット。東京の二郎系ラーメン店に着想を得た極太生麺と、豚のうまみが効いたにんにく醤油スープの1人前。258g、530kcal、ナトリウム1,880mg（100gあたり205kcal・729mg）。麺を6分ゆでてスープを注ぎ、キャベツ・もやし・にんにくをのせる。4.39〜6.59ドル。発売日は未確認。",
         th="ชุดเส้นสดแช่เย็นจาก Sun Noodle สหรัฐฯ เส้นสดหนาพิเศษ 1 เสิร์ฟ ได้แรงบันดาลใจจากร้านราเมนสไตล์จิโรโตเกียว พร้อมน้ำซุปโชยุกระเทียมมีกลิ่นหมู 258 ก. 530 กิโลแคลอรี โซเดียม 1,880 มก. (ต่อ 100 ก. 205 กิโลแคลอรี · 729 มก.) ต้มเส้น 6 นาที ใส่น้ำซุปและโปะกะหล่ำปลี ถั่วงอก กระเทียม 4.39-6.59 ดอลลาร์ วันที่วางจำหน่ายยังไม่ยืนยัน",
         vi="Bộ mì tươi để lạnh của Sun Noodle (Mỹ). Một suất mì tươi sợi cực dày lấy cảm hứng từ quán ramen kiểu Jiro ở Tokyo cùng nước dùng shoyu tỏi đậm vị thịt heo. 258 g, 530 kcal, natri 1.880 mg (100 g: 205 kcal · 729 mg). Luộc mì 6 phút, thêm nước dùng và topping bắp cải, giá đỗ, tỏi. 4,39–6,59 USD. Ngày ra mắt chưa xác nhận.",
         es="Kit de fideos frescos refrigerados de Sun Noodle (EE. UU.). Una ración de fideos frescos extragruesos inspirados en las ramenyerías estilo Jiro de Tokio con un caldo shoyu al ajo con fondo de cerdo. 258 g, 530 kcal, 1.880 mg de sodio (205 kcal y 729 mg por 100 g). Hervir los fideos 6 minutos, añadir el caldo y cubrir con col, brotes de soja y ajo. 4,39–6,59 dólares. Fecha de lanzamiento sin confirmar."),
       points=dict(ko=["미국 Sun Noodle 냉장 생면 키트(1인분)", "지로계 굵은 생면 + 돼지 감칠맛 마늘 쇼유 수프", "258g 530kcal·나트륨 1,880mg, $4.39~6.59"],
                   en=["US Sun Noodle refrigerated fresh-noodle kit (1 serving)", "Jiro-style thick fresh noodles with garlic shoyu pork broth", "258 g, 530 kcal, 1,880 mg sodium; $4.39–6.59"]),
       reviews=[("생면러버", 5, 3, "생면이라 식감이 확실히 다르고 국물이 진해요.", "Fresh noodles make all the difference — and the broth is rich."),
                ("지로팬", 4, 3, "마늘 향이 강해서 좋아요. 양배추 숙주를 얹으면 더 좋아요.", "Big garlic hit; even better with cabbage and sprouts."),
                ("가성비헌터", 3, 2, "6달러대라 부담이 있지만 생면 값은 해요.", "Around $6 is pricey, though worth it for fresh noodles.")]),

  dict(id="nissin-thai-signature-spicy-basil-dry-th", ko="닛신 타이 시그니처 팟 카파오 볶음면 (태국)",
       en="Nissin Thai Signature Spicy Basil Stir-Fried Dry Noodles (Thailand)",
       brand_ko="닛신", brand_en="Nissin", country="TH", cat="stir", formats=["bag"],
       poster="images/nissin-thai-signature-spicy-basil-dry-th.jpg", posterFrom="닛신 태국 공식 제품컷", tone="#2E8B57",
       taste=dict(heat=4, salt=4, savor=5, nutty=2, sweet=1, body=4, noodle=4, arom=5),
       price=dict(bag=10, cup=None), released="2026-11",
       desc=dict(
         ko="닛신 태국이 2026년 11월 내놓은 'Nissin Thai Signature' 시리즈의 팟 카파오(바질볶음) 건식 볶음면. 홀리바질·다진 돼지고기 향 오일과 고춧가루가 들어가 태국식 팟 카파오 맛을 낸다. 66g 300kcal·나트륨 1,360mg(100g당 455kcal·2,061mg). Lotus's 1개 10바트(5입 44바트), 4분.",
         en="The Pad Kaphrao dry stir-fried noodle in Nissin Thailand's Nissin Thai Signature series, launched in November 2026. Holy basil and minced pork flavoured oil with chili powder recreates Thai pad kaphrao. 66 g, 300 kcal, 1,360 mg sodium (455 kcal and 2,061 mg per 100 g). ฿10 each at Lotus's (five-pack ฿44), 4 minutes.",
         zh="日清泰国于2026年11月推出的Nissin Thai Signature系列打抛（罗勒炒）干拌面。含圣罗勒与猪肉碎风味油及辣椒粉，还原泰式打抛味。66克、300千卡、钠1,360毫克（每100克455千卡、2,061毫克）。Lotus's单包10泰铢（5包44泰铢），煮4分钟。",
         ja="ニッシンタイが2026年11月に発売した「Nissin Thai Signature」シリーズのガパオ（バジル炒め）風乾麺。ホーリーバジルと豚ひき肉風味の油に唐辛子粉を合わせ、タイ風ガパオを再現。66g、300kcal、ナトリウム1,360mg（100gあたり455kcal・2,061mg）。Lotus'sで1袋10バーツ（5袋44バーツ）、4分。",
         th="บะหมี่แห้งผัดกะเพราแซ่บในซีรีส์ Nissin Thai Signature ของนิสชินไทย ออกเดือนพฤศจิกายน 2026 น้ำมันกลิ่นกะเพราหมูสับกับผงพริกให้รสกะเพราแบบไทย 66 ก. 300 กิโลแคลอรี โซเดียม 1,360 มก. (ต่อ 100 ก. 455 กิโลแคลอรี · 2,061 มก.) Lotus's ซองละ 10 บาท (5 ซอง 44 บาท) ต้ม 4 นาที",
         vi="Mì khô trộn vị Pad Kaphrao trong dòng Nissin Thai Signature của Nissin Thái Lan, ra mắt tháng 11/2026. Dầu hương húng quế và thịt heo băm cùng bột ớt tái hiện vị pad kaphrao kiểu Thái. 66 g, 300 kcal, natri 1.360 mg (100 g: 455 kcal · 2.061 mg). 10 baht/gói tại Lotus's (5 gói 44 baht), 4 phút.",
         es="Fideos secos salteados sabor Pad Kaphrao de la serie Nissin Thai Signature de Nissin Tailandia, lanzados en noviembre de 2026. Aceite aromatizado con albahaca sagrada y cerdo picado más chile en polvo recrean el pad kaphrao tailandés. 66 g, 300 kcal, 1.360 mg de sodio (455 kcal y 2.061 mg por 100 g). 10 baht cada uno en Lotus's (pack de cinco 44 baht), 4 minutos."),
       points=dict(ko=["닛신 태국 'Thai Signature' 팟 카파오 건식 볶음면(2026-11)", "홀리바질·다진 돼지고기 풍미 오일 + 고춧가루", "66g 300kcal·나트륨 1,360mg, 10바트"],
                   en=["Nissin Thailand Thai Signature Pad Kaphrao dry noodles (Nov 2026)", "Holy basil and minced pork oil with chili powder", "66 g, 300 kcal, 1,360 mg sodium; ฿10"]),
       reviews=[("태국라면팬", 4, 4, "바질 향이 진하고 매운맛이 딱 태국 현지 스타일이에요.", "Strong basil aroma and a properly Thai level of heat."),
                ("볶음면러버", 4, 3, "면이 탱글하고 물을 버리는 방식이라 편해요.", "Springy noodles, and draining water makes it easy."),
                ("매운맛연구소", 3, 4, "맵찔이에겐 좀 매울 수 있어요.", "Might be too hot for low-spice eaters.")]),

  dict(id="kuaikuai-ttl-wuxiang-teppan-dry-noodle-tw", ko="콰이콰이×타이완주 5향 철판풍 건면 (대만)",
       en="Kuai Kuai × TTL Five-Spice Teppan Dry Noodles (Taiwan)",
       brand_ko="콰이콰이×타이완주", brand_en="Kuai Kuai × TTL", country="TW", cat="stir", formats=["cup"],
       poster="images/kuaikuai-ttl-wuxiang-teppan-dry-noodle-tw.jpg", posterFrom="PopDaily 제품 실사컷", tone="#F4C430",
       taste=dict(heat=2, salt=5, savor=4, nutty=3, sweet=2, body=4, noodle=4, arom=4),
       price=dict(bag=None, cup=49), released="2026-11-25",
       desc=dict(
         ko="대만 국민과자 '乖乖(콰이콰이)'와 대만주류공사(台酒)가 2026년 11월 25일 패밀리마트 전점 독점으로 내놓은 건면(碗). 오향(五香) 과자 맛을 바탕으로 리쥔지(李錦記) 굴소스·흑후추 소스에 철판 향을 더했고, 조리용 진(琴)주 패킷이 별첨된다. 건더기는 당근·두부·옥수수. NT$49. 중량·열량·나트륨 미확인.",
         en="A dry noodle bowl exclusive to FamilyMart Taiwan from 25 November 2026, teaming the snack brand Kuai Kuai with Taiwan Tobacco & Liquor. Built on the five-spice flavour of Kuai Kuai snacks with Lee Kum Kee oyster sauce and black pepper teppan-style sauce, plus a separate gin sachet. Toppings include carrot, tofu and corn. NT$49. Weight, calories and sodium not confirmed.",
         zh="台湾国民零食“乖乖”与台湾菸酒公司（台酒）于2026年11月25日在全家便利商店全店独家推出的干面（碗装）。以五香乖乖风味为底，结合李锦记素蚝油与黑胡椒酱的铁板酱香，另附料理琴酒包。配料有胡萝卜、豆腐和玉米。NT$49。重量、热量、钠未确认。",
         ja="台湾の国民的スナック「乖乖」と台湾菸酒（台酒）が2026年11月25日にファミリーマート全店限定で発売した乾麺（碗）。五香スナックの風味を土台に、李錦記オイスターソースと黒胡椒の鉄板風ソースを合わせ、料理用ジン包みを別添。具はにんじん・豆腐・とうもろこし。NT$49。内容量・カロリー・ナトリウム未確認。",
         th="บะหมี่แห้งแบบถ้วยขายเฉพาะที่ FamilyMart ไต้หวันทุกสาขา ตั้งแต่วันที่ 25 พฤศจิกายน 2026 จากความร่วมมือของขนม กัวกัว กับ Taiwan Tobacco & Liquor รสเครื่องห้าเทศน์ของขนมกัวกัว ผสมซอสหอยนางรมลีกุมคีและซอสพริกไทยดำสไตล์กระทะร้อน พร้อมซองจินสำหรับปรุงแยก ใส่แครอท เต้าหู้ ข้าวโพด NT$49 น้ำหนัก กิโลแคลอรี โซเดียม ยังไม่ยืนยัน",
         vi="Mì khô dạng tô bán độc quyền tại FamilyMart Đài Loan từ 25/11/2026, hợp tác giữa hãng bánh Kuai Kuai và Taiwan Tobacco & Liquor. Lấy hương ngũ vị của bánh Kuai Kuai làm nền, thêm dầu hào Lee Kum Kee và sốt tiêu đen kiểu teppan, kèm gói rượu gin nấu ăn riêng. Topping có cà rốt, đậu phụ, bắp. NT$49. Khối lượng, năng lượng, natri chưa xác nhận.",
         es="Tazón de fideos secos exclusivo de FamilyMart Taiwán desde el 25 de noviembre de 2026, que une la marca de snacks Kuai Kuai con Taiwan Tobacco & Liquor. Sobre el sabor cinco especias de Kuai Kuai añade salsa de ostras Lee Kum Kee y salsa de pimienta negra al estilo teppan, más un sobre de ginebra para cocinar. Lleva zanahoria, tofu y maíz. NT$49. Peso, calorías y sodio sin confirmar."),
       points=dict(ko=["乖乖×台酒 5향 철판풍 건면(패밀리마트 독점·2026-11-25)", "오향 과자 맛 + 이금기 굴소스·흑후추 철판 소스 + 진주 패킷", "NT$49 · 중량·열량·나트륨 미확인"],
                   en=["Kuai Kuai × Taiwan Tobacco & Liquor five-spice teppan dry noodles (FamilyMart exclusive, 25 Nov 2026)", "Five-spice snack flavour with Lee Kum Kee oyster sauce, black pepper and a gin sachet", "NT$49; weight, calories and sodium not confirmed"]),
       reviews=[("과자덕후", 4, 3, "오향 과자 맛이 그대로 나서 신기하고 궁금해요.", "It really tastes like the snack — curious and fun."),
                ("대만편의점", 3, 3, "진주 패킷이 들어가서 술 냄새가 살짝 나요.", "The gin sachet leaves a faint boozy note."),
                ("건면팬", 4, 2, "볶은 듯한 향이 강해요. 다만 조금 짜다는 평이 많아요.", "Strong wok-like aroma, though many find it salty.")]),

  dict(id="mama-cup-tom-saep-th", ko="마마 컵 똠쌥 (태국)",
       en="Mama Cup Tom Saep (Thailand)",
       brand_ko="마마", brand_en="Mama", country="TH", cat="soup", formats=["cup"],
       poster="images/mama-cup-tom-saep-th.jpg", posterFrom="TOPS 판매처 제품컷", tone="#E03C31",
       taste=dict(heat=4, salt=4, savor=4, nutty=2, sweet=2, body=4, noodle=3, arom=5),
       price=dict(bag=None, cup=12.5), released=None,
       desc=dict(
         ko="태국 마마의 이산(동북부)식 똠쌥(ต้มแซ่บ) 맛 컵라면(60g). 고춧가루와 볶은 쌀가루(카우콰)가 들어간 매콤 새콤한 국물이 특징이다. 나트륨 1,460mg, 열량은 미확인. TOPS 12.50바트(맥스마켓 14바트, 7-Eleven 6개 72바트). 출시일 미확인.",
         en="Mama's Isan-style Tom Saep cup noodle from Thailand (60 g). A hot and tangy broth with crushed chili and roasted rice powder. 1,460 mg sodium; calories not confirmed. ฿12.50 at TOPS (฿14 at Maxmarket; ฿72 for six at 7-Eleven). Release date not confirmed.",
         zh="泰国Mama的伊森（东北）风味冬阴功酸辣（Tom Saep）杯面（60克）。汤头加入辣椒粉与炒米粉，酸辣开胃。钠1,460毫克，热量未确认。TOPS 12.50泰铢（Maxmarket 14泰铢，7-Eleven 6杯72泰铢）。上市日期未确认。",
         ja="タイのママ「トムセープ」味カップ麺（60g）。イサーン（東北）風の辛く酸っぱいスープに、唐辛子粉と炒り米粉。ナトリウム1,460mg、カロリーは未確認。TOPS 12.50バーツ（Maxmarket 14バーツ、7-Eleven 6個72バーツ）。発売日は未確認。",
         th="มาม่าคัพรสต้มแซ่บ สไตล์อีสาน (60 ก.) น้ำซุปเผ็ดเปรี้ยวใส่น้ำพริกป่นและข้าวคั่ว โซเดียม 1,460 มก. กิโลแคลอรี ยังไม่ยืนยัน TOPS 12.50 บาท (แมกซ์มาร์เก็ต 14 บาท, 7-Eleven 6 ถ้วย 72 บาท) วันที่วางจำหน่ายยังไม่ยืนยัน",
         vi="Mì ly vị Tom Saep kiểu Isan (đông bắc Thái Lan) của Mama, 60 g. Nước dùng cay chua với bột ớt và bột gạo rang. Natri 1.460 mg, năng lượng chưa xác nhận. TOPS 12,50 baht (Maxmarket 14 baht; 7-Eleven 6 ly 72 baht). Ngày ra mắt chưa xác nhận.",
         es="Vaso de fideos Mama sabor Tom Saep al estilo Isan de Tailandia (60 g). Caldo picante y ácido con chile molido y polvo de arroz tostado. 1.460 mg de sodio; calorías sin confirmar. 12,50 baht en TOPS (14 baht en Maxmarket; 72 baht por seis en 7-Eleven). Fecha de lanzamiento sin confirmar."),
       points=dict(ko=["마마 컵 똠쌥(이산식 매콤새콤) 60g", "고춧가루·볶은 쌀가루 들어간 얼큰한 국물", "나트륨 1,460mg·열량 미확인·12.50바트"],
                   en=["Mama Cup Tom Saep (Isan-style hot and tangy), 60 g", "Fiery broth with crushed chili and roasted rice powder", "1,460 mg sodium; calories not confirmed; ฿12.50"]),
       reviews=[("태국라면팬", 4, 4, "똠얌보다 더 얼큰하고 새콤한 이산 스타일이에요.", "Spicier and tangier than tom yum — proper Isan style."),
                ("해장러", 4, 3, "60g이라 가볍게 속 풀기 좋아요.", "At 60 g it is a light bowl for settling the stomach."),
                ("매운맛연구소", 3, 4, "맵기는 꽤 있는 편이에요. 국물이 자극적이에요.", "Fairly spicy with a punchy broth.")]),
]

NAMES = {
  "ottogi-oramyeon": {"zh": "不倒翁 O拉面", "ja": "オットギ オラミョン", "th": "อตโตกิ โอราเมียน", "vi": "Ottogi O'Ramyeon", "es": "Ottogi O'Ramyeon"},
  "ottogi-jjajangmyeon": {"zh": "不倒翁 炸酱面", "ja": "オットギ ジャジャンミョン", "th": "อตโตกิ จาจังมยอน", "vi": "Ottogi Mì tương đen Jjajang", "es": "Ottogi Fideos Jjajang"},
  "ottogi-odongtongmyeon-cup": {"zh": "不倒翁 乌冬乌冬面 杯装", "ja": "オットギ オドントンミョン カップ", "th": "อตโตกิ โอดงตงมยอน ถ้วย", "vi": "Ottogi Mì ly Odongtongmyeon", "es": "Ottogi Fideos Odongtongmyeon (vaso)"},
  "ottogi-snackmyeon-cup": {"zh": "不倒翁 零食面 小杯", "ja": "オットギ スネッミョン カップ", "th": "อตโตกิ สแน็กมยอน คัพ", "vi": "Ottogi Mì ly Snackmyeon", "es": "Ottogi Fideos Snackmyeon (vaso)"},
  "seven-premium-iidashoten-wantan-shoyu": {"zh": "7 Premium 饭田商店 馄饨酱油拉面", "ja": "7プレミアム 飯田商店 わんたん入りしょうゆらぁ麺", "th": "7 พรีเมียม อีดะโชเท็น บะหมี่โชยุเกี๊ยว", "vi": "7 Premium Iidashoten Mì Shoyu kèm hoành thánh", "es": "7 Premium Iidashoten Ramen Shoyu con wantán"},
  "seven-premium-moukotanmen-nakamoto-karashibi-miso": {"zh": "7 Premium 蒙古汤面中本 辛旨味噌", "ja": "7プレミアム 蒙古タンメン中本 辛旨味噌", "th": "7 พรีเมียม มองโกลทันเมน นากาโมโตะ คาราชิบิมิโซะ", "vi": "7 Premium Mông Cổ Tanmen Nakamoto Miso cay", "es": "7 Premium Mouko Tanmen Nakamoto Miso Picante"},
  "seven-premium-santoka-asahikawa-tonkotsu-shio": {"zh": "7 Premium 山头火 旭川豚骨盐味", "ja": "7プレミアム 山頭火 旭川とんこつ塩", "th": "7 พรีเมียม ซันโตกะ อาซาฮิกาวะ โทนโกสึชิโอะ", "vi": "7 Premium Santoka Tonkotsu muối Asahikawa", "es": "7 Premium Santoka Asahikawa Tonkotsu Sal"},
  "seven-premium-ippudo-akamaru-shinmi": {"zh": "7 Premium 一风堂 赤丸新味 博多豚骨", "ja": "7プレミアム 一風堂 赤丸新味 博多とんこつ", "th": "7 พรีเมียม อิปปูโด อาคามารุชินมิ ฮากาตะโทนโกสึ", "vi": "7 Premium Ippudo Akamaru Shinmi Tonkotsu Hakata", "es": "7 Premium Ippudo Akamaru Shinmi Tonkotsu Hakata"},
  "seven-premium-sumire-sapporo-nokomiso": {"zh": "7 Premium 纯 札幌浓厚味噌", "ja": "7プレミアム すみれ 札幌濃厚みそ", "th": "7 พรีเมียม สุมิเระ ซัปโปโร มิโซะเข้มข้น", "vi": "7 Premium Sumire Miso đậm đà Sapporo", "es": "7 Premium Sumire Sapporo Miso Intenso"},
  "arih-modern-noodle-doenjang-butter-us": {"zh": "ARIH 现代面 大酱黄油（美国）", "ja": "ARIH モダンヌードル テンジャンバター（米国）", "th": "ARIH โมเดิร์นนู้ดเดิล เดนจังบัตเตอร์ (สหรัฐฯ)", "vi": "ARIH Modern Noodle Sốt tương đậu nành bơ (Mỹ)", "es": "ARIH Modern Noodle Doenjang con mantequilla (EE. UU.)"},
  "sun-noodle-jiro-style-garlic-shoyu-us": {"zh": "Sun Noodle 二郎系蒜香酱油拉面（美国）", "ja": "Sun Noodle 二郎系にんにく醤油（米国）", "th": "Sun Noodle บะหมี่โชยุกระเทียมสไตล์จิโร (สหรัฐฯ)", "vi": "Sun Noodle Ramen Shoyu tỏi kiểu Jiro (Mỹ)", "es": "Sun Noodle Ramen Shoyu al ajo estilo Jiro (EE. UU.)"},
  "nissin-thai-signature-spicy-basil-dry-th": {"zh": "日清 Thai Signature 香辣打抛干拌面（泰国）", "ja": "日清 タイシグネチャー 辛口ガパオ焼きそば（タイ）", "th": "นิสชิน ไทยซิกเนเจอร์ ผัดกะเพราแซ่บแห้ง (ไทย)", "vi": "Nissin Thai Signature Mì trộn Pad Kaphrao cay (Thái Lan)", "es": "Nissin Thai Signature Fideos secos Pad Kaphrao picante (Tailandia)"},
  "kuaikuai-ttl-wuxiang-teppan-dry-noodle-tw": {"zh": "乖乖×台酒 五香铁板风味干面（台湾）", "ja": "乖乖×台湾菸酒 五香鉄板風味乾麺（台湾）", "th": "กัวกัว×ไต้หวันทู ก๋วยเตี๋ยวแห้งรสห้าสมุนไพรกระทะร้อน (ไต้หวัน)", "vi": "Kuai Kuai × TTL Mì khô ngũ vị sốt teppan (Đài Loan)", "es": "Kuai Kuai × TTL Fideos secos cinco especias al teppan (Taiwán)"},
  "mama-cup-tom-saep-th": {"zh": "MAMA 杯面 冬阴功酸辣味（泰国）", "ja": "ママ カップ トムセープ（タイ）", "th": "มาม่า คัพ รสต้มแซ่บ (ไทย)", "vi": "Mama Ly Tom Saep cay chua (Thái Lan)", "es": "Mama Vaso Tom Saep picante y ácido (Tailandia)"},
}

BRANDS = {
  "선 누들": {"zh": "Sun Noodle", "ja": "サンヌードル", "th": "ซันนูดเดิล", "vi": "Sun Noodle", "es": "Sun Noodle"},
  "콰이콰이×타이완주": {"zh": "乖乖×台湾菸酒", "ja": "乖乖×台湾菸酒", "th": "กัวกัว×ไต้หวันทู", "vi": "Kuai Kuai × TTL", "es": "Kuai Kuai × TTL"},
}

UI = {}
