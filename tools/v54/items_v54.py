# -*- coding: utf-8 -*-
"""v54 신규 13종 데이터 (2026-12-28 확인분).

국내 3종:
  미정당 크림카레 납작당면 (CU·냉장 납작당면·270g 635kcal·나트륨 1,661mg·4,900원·2026-09-09)
  오뚜기 가락생우동 2인 (냉장 생면 우동·341g·1인분 170.5g 440kcal·2,690mg·8,480원·2025-10-16)
  오뚜기 칼칼한 짬뽕칼제비 2인 (냉장 칼국수+수제비·433g·1인분 216.5g 600kcal·2,480mg·9,480원·2025-12-15)
일본 5종(2026-12~2027-01 신제품·재발매, 나트륨은 日 食塩相当量(g)×393 환산):
  삿포로이치방 구제후쿠 상점 감수 마이니치 다시 와풍 카레우동 (64g(면 50g) 281kcal·식염 4.2g=1,651mg·248엔·2026-12-14)
  닛신 컵누들 白味噌 (83g 405kcal·식염 5.1g=2,004mg·248엔·2027-01-11·2026년 1월 발매판 규격)
  닛신 돈베이 紅生姜天そば (87g(면 61g)·248엔·2027-01-18·열량/나트륨 미확인)
  마루짱 감바레! 수험생 오레노시오 이리코 다시 시오 야키소바 (105g(면 90g)·248엔·2027-01-01·열량/나트륨 미확인)
  명성 잇페이짱 요이세 야키소바 간사이풍 오코노미야키 소스맛 (122g(면 90g) 546kcal·식염 4.3g=1,690mg·252엔·2027-01 중순 리뉴얼)
해외 5종:
  삼양 불닭 타코 (미국·135g 520kcal·1,650mg·$1.60·2025-09-08 공식 소개)
  Jif 피넛버터 스터프라이 누들 (미국·75g 330kcal·960mg·$1.97·2026-03)
  Jif 패드타이 스터프라이 누들 (미국·75g 330kcal·1,040mg·$2.19·2026-09)
  윰윰 수드덷 스크램블 에그 슈림프 펫 소스 (태국·75g·฿11·2026-12·열량/나트륨 미확인)
  윰윰 수드덷 포크립 BBQ (태국·75g·฿11·2026-12·열량/나트륨 미확인)

확인되지 않은 값(열량·나트륨 등)은 비워 둔다.
"""

ITEMS = [
  # ---------------------------------------------------------------
  # 국내 3종
  # ---------------------------------------------------------------
  dict(id="mijungdang-cream-curry-napjak-dangmyeon", ko="미정당 크림카레 납작당면",
       en="Mijungdang Cream Curry Flat Glass Noodles",
       brand_ko="미정당", brand_en="Mijungdang", country="KR", cat="stir", formats=["cup"],
       poster="images/mijungdang-cream-curry-napjak-dangmyeon.jpg", posterFrom="판매처 제품컷(CU)", tone="#E8896B",
       taste=dict(heat=3, salt=3, savor=4, nutty=3, sweet=2, body=4, noodle=5, arom=4),
       price=dict(bag=None, cup=4900), released="2026-09-09",
       desc=dict(
         ko="경주 미정당이 CU에 내놓은 냉장 납작당면 컵. 쫄깃한 납작당면에 매콤 꾸덕한 크림카레 소스를 버무린 제품으로, 소스와 당면을 넣고 물 120ml를 부어 전자레인지 6~7분 돌리면 완성된다. 270g 635kcal·나트륨 1,661mg(100g당 235kcal·615mg). 2026년 9월 9일 출시, CU 4,900원. 남은 소스에 밥이나 삼각김밥을 비벼 먹는 조합도 인기다.",
         en="A chilled flat glass-noodle cup from Gyeongju's Mijungdang, sold at CU. Chewy flat glass noodles coated in a spicy, thick cream-curry sauce; add the sauce and noodles, pour in 120 ml of water and microwave for 6–7 minutes. 270 g, 635 kcal, 1,661 mg sodium (235 kcal, 615 mg per 100 g). Launched 9 September 2026, ₩4,900 at CU. Mixing leftover sauce with rice or a triangle kimbap is a popular way to finish it.",
         zh="庆州美井堂在CU上架的冷藏宽粉杯面。筋道的宽粉拌上香辣浓稠的奶油咖喱酱，放入酱料和宽粉，加水120毫升，微波炉加热6~7分钟即可。270克、635千卡、钠1,661毫克（每100克235千卡、615毫克）。2026年9月9日上市，CU售价4,900韩元。用剩余酱汁拌饭或三角饭团也很受欢迎。",
         ja="慶州ミジョンダンがCUで販売する冷蔵の平打ち春雨カップ。もちもちの平打ち春雨に辛く濃厚なクリームカレーソースを絡めた商品で、ソースと春雨に水120mlを加え、電子レンジで6〜7分温めると完成。270g・635kcal・ナトリウム1,661mg（100gあたり235kcal・615mg）。2026年9月9日発売、CUで4,900ウォン。残ったソースにご飯や三角キンパを混ぜて食べる組み合わせも人気。",
         th="ถ้วยวุ้นเส้นแบนแช่เย็นจากมิจองดัง เมืองคยองจู ขายที่ CU วุ้นเส้นแบนเหนียวนุ่มคลุกซอสครีมกะหรี่เผ็ดเข้มข้น ใส่ซอสและวุ้นเส้น เติมน้ำ 120 มล. ไมโครเวฟ 6–7 นาที 270 กรัม 635 กิโลแคลอรี โซเดียม 1,661 มก. (ต่อ 100 กรัม 235 กิโลแคลอรี 615 มก.) วางขาย 9 กันยายน 2026 ที่ CU ราคา 4,900 วอน นิยมนำซอสที่เหลือคลุกข้าวหรือข้าวปั้นสามเหลี่ยม",
         vi="Ly miến dẹt ướp lạnh của Mijungdang (Gyeongju) bán tại CU. Miến dẹt dai trộn sốt cà ri kem cay đậm đặc; cho sốt và miến vào, thêm 120 ml nước, quay lò vi sóng 6–7 phút. 270 g, 635 kcal, natri 1.661 mg (mỗi 100 g: 235 kcal, 615 mg). Ra mắt 9/9/2026, giá 4.900 won tại CU. Sốt còn lại thường được trộn cơm hoặc cơm nắm tam giác.",
         es="Vaso refrigerado de fideos anchos de vidrio de Mijungdang (Gyeongju), vendido en CU. Fideos anchos y elásticos con salsa cremosa de curry picante y espesa; añadir la salsa y los fideos, 120 ml de agua y calentar 6–7 minutos en microondas. 270 g, 635 kcal, 1.661 mg de sodio (235 kcal, 615 mg por 100 g). Lanzado el 9 de septiembre de 2026, 4.900 wones en CU. Mezclar la salsa sobrante con arroz o un kimbap triangular es muy popular."),
       points=dict(ko=["미정당 크림카레 납작당면, CU 4,900원·2026-09-09 출시", "쫄깃한 납작당면 + 매콤 꾸덕 크림카레, 전자레인지 6~7분", "270g 635kcal·나트륨 1,661mg(100g당 235kcal·615mg)"],
                   en=["Mijungdang Cream Curry Flat Glass Noodles, CU ₩4,900, 2026-09-09", "Chewy flat glass noodles + spicy thick cream curry; microwave 6–7 min", "270 g, 635 kcal, 1,661 mg sodium (235 kcal, 615 mg per 100 g)"]),
       reviews=[("미정당팬", 4, 3, "납작당면이 쫄깃하고 크림카레가 진해요.", "Chewy noodles with rich cream curry."),
                ("카레덕후", 4, 3, "매콤하면서 꾸덕해서 밥 비벼 먹기 좋아요.", "Spicy and thick — great with rice."),
                ("CU헌터", 4, 2, "냉장 코너에서 찾아야 해요.", "Look for it in the chilled section.")]),

  dict(id="ottogi-garak-saeng-udon-2p", ko="오뚜기 가락생우동 2인",
       en="Ottogi Garak Fresh Udon (2 servings)",
       brand_ko="오뚜기", brand_en="Ottogi", country="KR", cat="soup", formats=["bag"],
       poster="images/ottogi-garak-saeng-udon-2p.jpg", posterFrom="메가마트몰 제품컷", tone="#E8B420",
       taste=dict(heat=2, salt=4, savor=4, nutty=1, sweet=2, body=4, noodle=5, arom=3),
       price=dict(bag=8480, cup=None), released="2025-10-16",
       desc=dict(
         ko="오뚜기가 2025년 10월 16일 내놓은 2인용 냉장 생면 우동. 얇고 부드러운 생면에 유부·쑥갓·대파·김·고춧가루 고명을 넉넉히 올리고, 별첨 고춧가루로 매운맛을 조절하는 한식 스타일 우동이다. 341g(1인분 170.5g×2), 1인분 170.5g 440kcal·나트륨 2,690mg(100g당 258kcal·1,578mg). 메가마트몰 8,480원, 쿠팡 8,320원.",
         en="Ottogi's two-serving chilled fresh-noodle udon, launched 16 October 2025. Thin, soft fresh noodles topped generously with fried tofu, garland chrysanthemum, green onion, seaweed and chili flakes, with extra chili powder on the side to adjust the heat — a Korean-style udon. 341 g (170.5 g × 2 servings), 440 kcal and 2,690 mg sodium per serving (258 kcal, 1,578 mg per 100 g). ₩8,480 at MegaMart Mall, ₩8,320 on Coupang.",
         zh="不倒翁2025年10月16日推出的双人份冷藏生面乌冬。细软生面配油豆腐、茼蒿、大葱、海苔与辣椒粉，附赠辣椒粉可调节辣度，是韩式风味乌冬。341克（每份170.5克×2），每份170.5克440千卡、钠2,690毫克（每100克258千卡、1,578毫克）。MegaMart Mall售价8,480韩元，Coupang 8,320韩元。",
         ja="オットギが2025年10月16日に発売した2人前の冷蔵生麺うどん。細く柔らかい生麺に油揚げ・春菊・ねぎ・海苔・唐辛子の具をたっぷりのせ、別添の唐辛子粉で辛さを調整する韓国風うどん。341g（1人前170.5g×2）、1人前170.5gで440kcal・ナトリウム2,690mg（100gあたり258kcal・1,578mg）。メガマートモール8,480ウォン、クーパン8,320ウォン。",
         th="อูด้งเส้นสดแช่เย็นสำหรับ 2 ที่ของออตโตกิ เปิดตัว 16 ตุลาคม 2025 เส้นสดนุ่มบาง ใส่เต้าหู้ทอด ผักตั้งโอ๋ ต้นหอม สาหร่าย และพริกป่น พร้อมพริกป่นแยกให้ปรับความเผ็ด รสสไตล์เกาหลี 341 กรัม (170.5 กรัม × 2 ที่) ต่อที่ 440 กิโลแคลอรี โซเดียม 2,690 มก. (ต่อ 100 กรัม 258 กิโลแคลอรี 1,578 มก.) เมก้ามาร์ทมอล 8,480 วอน, คูปัง 8,320 วอน",
         vi="Udon sợi tươi ướp lạnh 2 phần của Ottogi, ra mắt 16/10/2025. Sợi tươi mỏng mềm với đậu hũ chiên, cải cúc, hành lá, rong biển và ớt bột, kèm gói ớt riêng để chỉnh độ cay — phong cách Hàn Quốc. 341 g (170,5 g × 2 phần), mỗi phần 440 kcal, natri 2.690 mg (100 g: 258 kcal, 1.578 mg). MegaMart 8.480 won, Coupang 8.320 won.",
         es="Udon de fideos frescos refrigerados para dos personas de Ottogi, lanzado el 16 de octubre de 2025. Fideos frescos finos y suaves con abundante tofu frito, crisantemo, cebolleta, alga y chili en copos, con chili aparte para ajustar el picante: estilo coreano. 341 g (170,5 g × 2 raciones), 440 kcal y 2.690 mg de sodio por ración (258 kcal, 1.578 mg por 100 g). 8.480 wones en MegaMart Mall, 8.320 wones en Coupang."),
       points=dict(ko=["오뚜기 가락생우동 2인, 2025-10-16 출시·8,480원", "얇고 부드러운 생면 + 유부·쑥갓·김 고명, 별첨 고춧가루", "341g 2인(1인분 440kcal·나트륨 2,690mg)"],
                   en=["Ottogi Garak Fresh Udon 2 servings, 2025-10-16, ₩8,480", "Thin soft fresh noodles + tofu, greens, seaweed; chili on the side", "341 g for two (440 kcal, 2,690 mg sodium per serving)"]),
       reviews=[("우동러버", 4, 3, "생면이 정말 부드럽고 국물이 시원해요.", "Soft fresh noodles with a clean broth."),
                ("고명부자", 4, 2, "유부랑 쑥갓 고명이 넉넉해요.", "Generous tofu and greens toppings."),
                ("2인가구", 4, 2, "둘이서 먹기 딱 좋은 양이에요.", "Just right for two.")]),

  dict(id="ottogi-kkalkkal-jjamppong-kaljebi-2p", ko="오뚜기 칼칼한 짬뽕칼제비 2인",
       en="Ottogi Spicy Jjamppong Kaljebi (2 servings)",
       brand_ko="오뚜기", brand_en="Ottogi", country="KR", cat="soup", formats=["bag"],
       poster="images/ottogi-kkalkkal-jjamppong-kaljebi-2p.jpg", posterFrom="오뚜기몰 공식 제품컷", tone="#D94A2B",
       taste=dict(heat=4, salt=4, savor=5, nutty=1, sweet=1, body=4, noodle=5, arom=4),
       price=dict(bag=9480, cup=None), released="2025-12-15",
       desc=dict(
         ko="오뚜기가 2025년 12월 15일 출시한 2인용 냉장 칼제비. 쫀득한 생면 칼국수와 수제비에 시원한 해물 육수, 별첨 향미유로 짬뽕의 불맛과 깊은 풍미를 살리고 미역·맛살 고명을 넣었다. 433g(1인분 216.5g×2), 1인분 216.5g 600kcal·나트륨 2,480mg(100g당 277kcal·1,146mg). 오뚜기몰 9,480원, 컬리 6,980원.",
         en="Ottogi's two-serving chilled kaljebi, launched 15 December 2025. Chewy fresh kalguksu noodles and sujebi dumplings in a cool seafood broth, finished with a separate aromatic oil for jjamppong's smoky depth and topped with seaweed and crab stick. 433 g (216.5 g × 2 servings), 600 kcal and 2,480 mg sodium per serving (277 kcal, 1,146 mg per 100 g). ₩9,480 at Ottogi Mall, ₩6,980 at Kurly.",
         zh="不倒翁2025年12月15日推出的双人份冷藏刀削面疙瘩。劲道生面刀削面与面疙瘩配清爽海鲜汤，附赠香辣油带来炒码面的锅气与浓郁风味，加海带与蟹味棒。433克（每份216.5克×2），每份216.5克600千卡、钠2,480毫克（每100克277千卡、1,146毫克）。不倒翁商城9,480韩元，Kurly 6,980韩元。",
         ja="オットギが2025年12月15日に発売した2人前の冷蔵カルチェビ。もちもちの生麺カルグクスとすいとんに、さっぱりした海鮮スープと別添の香り油でチャンポンの香ばしさと深いコクを加え、わかめ・カニカマをのせた。433g（1人前216.5g×2）、1人前216.5gで600kcal・ナトリウム2,480mg（100gあたり277kcal・1,146mg）。オットギモール9,480ウォン、Kurly 6,980ウォン。",
         th="คัลเจบีแช่เย็นสำหรับ 2 ที่ของออตโตกิ เปิดตัว 15 ธันวาคม 2025 เส้นสดคัลกุกซูเหนียวและเกี๊ยวแป้งใส่น้ำซุปซีฟู้ดสดชื่น พร้อมน้ำมันหอมแยกให้กลิ่นไหม้และรสลึกแบบจัมปง ใส่สาหร่ายและปูอัด 433 กรัม (216.5 กรัม × 2 ที่) ต่อที่ 600 กิโลแคลอรี โซเดียม 2,480 มก. (ต่อ 100 กรัม 277 กิโลแคลอรี 1,146 มก.) ออตโตกิมอล 9,480 วอน, Kurly 6,980 วอน",
         vi="Kaljebi ướp lạnh 2 phần của Ottogi, ra mắt 15/12/2025. Sợi kalguksu tươi dai và bánh bột sujebi trong nước dùng hải sản thanh mát, thêm gói dầu thơm riêng cho hương vị jjamppong ám khói, rong biển và thanh cua. 433 g (216,5 g × 2 phần), mỗi phần 600 kcal, natri 2.480 mg (100 g: 277 kcal, 1.146 mg). Ottogi Mall 9.480 won, Kurly 6.980 won.",
         es="Kaljebi refrigerado para dos de Ottogi, lanzado el 15 de diciembre de 2025. Fideos kalguksu frescos y elásticos con sujebi en caldo fresco de marisco, aceite aromático aparte para el toque ahumado del jjamppong, algas y palito de cangrejo. 433 g (216,5 g × 2 raciones), 600 kcal y 2.480 mg de sodio por ración (277 kcal, 1.146 mg por 100 g). 9.480 wones en Ottogi Mall, 6.980 wones en Kurly."),
       points=dict(ko=["오뚜기 칼칼한 짬뽕칼제비 2인, 2025-12-15 출시·9,480원", "생면 칼국수+수제비, 해물 육수·별첨 향미유·미역·맛살", "433g 2인(1인분 600kcal·나트륨 2,480mg)"],
                   en=["Ottogi Spicy Jjamppong Kaljebi 2 servings, 2025-12-15, ₩9,480", "Fresh kalguksu + sujebi, seafood broth, aromatic oil, seaweed & crab stick", "433 g for two (600 kcal, 2,480 mg sodium per serving)"]),
       reviews=[("짬뽕덕후", 4, 3, "불향이 살아 있어서 짬뽕 같아요.", "Smoky aroma really tastes like jjamppong."),
                ("수제비팬", 4, 3, "칼국수랑 수제비 식감이 둘 다 좋아요.", "Great textures from both noodles and sujebi."),
                ("매운초보", 3, 2, "국물이 꽤 칼칼해요.", "The broth is quite spicy.")]),

  # ---------------------------------------------------------------
  # 일본 5종
  # ---------------------------------------------------------------
  dict(id="sanyo-kuzefuku-mainichi-dashi-wafu-curry-udon", ko="삿포로이치방 구제후쿠 상점 감수 마이니치 다시 와풍 카레우동",
       en="Sapporo Ichiban Kuze Fuku Shoten Supervised Mainichi Dashi Japanese Curry Udon",
       brand_ko="산요식품", brand_en="Sanyo Foods", country="JP", cat="soup", formats=["cup"],
       poster="images/sanyo-kuzefuku-mainichi-dashi-wafu-curry-udon.jpg", posterFrom="산요식품 공식 제품컷", tone="#D98A1E",
       taste=dict(heat=3, salt=4, savor=5, nutty=1, sweet=3, body=4, noodle=4, arom=4),
       price=dict(bag=None, cup=248), released="2026-12-14",
       desc=dict(
         ko="산요식품이 2026년 12월 14일 선보인 '삿포로이치방' 컵 우동. 잡화점 구제후쿠 상점의 '매일 다시' 분말을 베이스로 가고시마산 흑돼지 엑기스와 카레 스파이스로 만든 와풍 카레우동 국물에 쫄깃한 우동면, 양념 돼지고기·대파 건더기. 64g(면 50g) 281kcal·나트륨 1,651mg(식염상당량 4.2g×393 환산, 100g당 439kcal·2,580mg). 248엔(세전). 5분.",
         en="A Sapporo Ichiban cup udon from Sanyo Foods, out 14 December 2026. A Japanese-style curry udon broth built on Kuze Fuku Shoten's 'Mainichi Dashi' powder with Kagoshima black pork extract and curry spices, with chewy udon noodles, seasoned pork and green onion. 64 g (50 g noodles), 281 kcal, 1,651 mg sodium (4.2 g salt equivalent × 393; 439 kcal, 2,580 mg per 100 g). ¥248 before tax. 5 minutes.",
         zh="三洋食品于2026年12月14日推出的“札幌一番”杯乌冬。以杂货店久世福商店的“每日高汤”粉末为底，加入鹿儿岛黑猪精华与咖喱香料的和风咖喱乌冬汤，配筋道乌冬面、调味猪肉与葱。64克（面50克）、281千卡、钠1,651毫克（食盐相当量4.2克×393换算，每100克439千卡、2,580毫克）。248日元（税前）。5分钟。",
         ja="サンヨー食品が2026年12月14日に発売した「サッポロ一番」のカップうどん。雑貨店・久世福商店の「毎日だし」粉末をベースに、鹿児島県産黒豚エキスとカレースパイスを合わせた和風カレーうどんつゆに、つるっともっちりしたうどん麺、味付豚肉・ねぎ。64g（めん50g）・281kcal・ナトリウム1,651mg（食塩相当量4.2g×393換算、100gあたり439kcal・2,580mg）。248円（税別）。5分。",
         th="อูด้งถ้วยซัปโปโรอิจิบังของซันโยฟู้ดส์ วางขาย 14 ธันวาคม 2026 น้ำซุปอูด้งกะหรี่สไตล์ญี่ปุ่นจากผง 'ไมนิจิ ดาชิ' ของร้านคุเซฟุกุโชเต็น ผสมน้ำสกัดหมูดำคาโกชิมะและเครื่องเทศกะหรี่ เส้นอูด้งเหนียวนุ่ม เนื้อหมูปรุงรส ต้นหอม 64 กรัม (เส้น 50 กรัม) 281 กิโลแคลอรี โซเดียม 1,651 มก. (เกลือ 4.2 กรัม×393 ต่อ 100 กรัม 439 กิโลแคลอรี 2,580 มก.) 248 เยนก่อนภาษี 5 นาที",
         vi="Udon ly Sapporo Ichiban của Sanyo Foods, bán từ 14/12/2026. Nước dùng udon cà ri kiểu Nhật từ bột 'Mainichi Dashi' của cửa hàng Kuze Fuku Shoten, thêm chiết xuất thịt heo đen Kagoshima và gia vị cà ri, sợi udon dai mềm, thịt heo nêm và hành lá. 64 g (mì 50 g), 281 kcal, natri 1.651 mg (muối tương đương 4,2 g × 393; 100 g: 439 kcal, 2.580 mg). 248 yên chưa thuế. 5 phút.",
         es="Udon en vaso Sapporo Ichiban de Sanyo Foods, a la venta el 14 de diciembre de 2026. Caldo de udon al curry estilo japonés a base del polvo 'Mainichi Dashi' de la tienda Kuze Fuku Shoten, con extracto de cerdo negro de Kagoshima y especias de curry, fideos udon elásticos, cerdo sazonado y cebolleta. 64 g (50 g de fideos), 281 kcal, 1.651 mg de sodio (4,2 g de sal equivalente × 393; 439 kcal, 2.580 mg por 100 g). 248 yenes sin impuestos. 5 minutos."),
       points=dict(ko=["삿포로이치방 구제후쿠 상점 감수 와풍 카레우동, 2026-12-14·248엔", "매일 다시+가고시마 흑돼지 엑기스+카레 스파이스", "64g 281kcal·나트륨 1,651mg(식염 4.2g 환산)"],
                   en=["Sapporo Ichiban Kuze Fuku Shoten curry udon, 2026-12-14, ¥248", "Mainichi Dashi + Kagoshima black pork + curry spices", "64 g, 281 kcal, 1,651 mg sodium (4.2 g salt eq.)"]),
       reviews=[("다시러버", 4, 3, "가쓰오 다시 향이 깊고 카레가 부드러워요.", "Deep bonito dashi with a mellow curry."),
                ("카레우동팬", 4, 3, "토렴한 국물이 우동과 잘 어울려요.", "Thick curry broth clings to the udon nicely."),
                ("구제후쿠팬", 4, 2, "돼지고기 건더기가 제법 들어 있어요.", "A decent amount of pork bits.")]),

  dict(id="nissin-cupnoodle-shiromiso", ko="닛신 컵누들 白味噌 (시로미소)",
       en="Nissin Cup Noodle White Miso",
       brand_ko="닛신", brand_en="Nissin", country="JP", cat="soup", formats=["cup"],
       poster="images/nissin-cupnoodle-shiromiso.jpg", posterFrom="닛신 공식 제품컷", tone="#D9B36A",
       taste=dict(heat=2, salt=5, savor=4, nutty=2, sweet=3, body=4, noodle=4, arom=3),
       price=dict(bag=None, cup=248), released="2027-01-11",
       desc=dict(
         ko="닛신이 2027년 1월 11일 다시 내놓는 겨울 한정 '컵누들 白味噌(시로미소)'. 단맛이 있는 3종 흰된장을 베이스로 고기 된장 풍미를 더하고 생강 향을 포인트로 넣은 부드럽고 진한 국물이다. 83g(면 60g) 405kcal·나트륨 2,004mg(식염상당량 5.1g×393 환산, 2026년 1월 발매판 제품 표기 기준). 248엔(세전). 대두단백 돼지고기 다짐육 '나조니쿠'·양배추·당근·대파·생강. 3분.",
         en="Nissin's winter-limited Cup Noodle White Miso, returning on 11 January 2027. A mild, rich broth built on three sweet white misos with meaty miso savouriness and a touch of ginger aroma. 83 g (60 g noodles), 405 kcal, 2,004 mg sodium (5.1 g salt equivalent × 393, per the January 2026 edition's label). ¥248 before tax. Toppings: soy-protein pork mince 'nazoniku', cabbage, carrot, green onion and ginger. 3 minutes.",
         zh="日清于2027年1月11日再次推出的冬季限定“杯面 白味噌”。以三种带甜味的白味噌为底，加入肉味噌鲜香并以生姜香气点缀的柔和浓郁汤头。83克（面60克）、405千卡、钠2,004毫克（食盐相当量5.1克×393换算，按2026年1月发售版标示）。248日元（税前）。配料：大豆蛋白猪肉末“谜肉”、卷心菜、胡萝卜、大葱、生姜。3分钟。",
         ja="日清が2027年1月11日に再発売する冬季限定「カップヌードル 白味噌」。甘みのある3種の白味噌をベースに肉味噌の風味を加え、生姜の香りをアクセントにしたまろやかで濃厚なスープ。83g（めん60g）・405kcal・ナトリウム2,004mg（食塩相当量5.1g×393換算、2026年1月発売版の製品表示による）。248円（税別）。具材は大豆たん白入り豚ミンチ「謎肉」・キャベツ・ニンジン・ネギ・生姜。3分。",
         th="คัพนู้ดเดิล ซุปมิโสะขาว (ชิโรมิโสะ) รุ่นฤดูหนาวแบบจำกัดของนิสชิน กลับมาขาย 11 มกราคม 2027 น้ำซุปนุ่มเข้มข้นจากมิโสะขาว 3 ชนิดที่มีความหวาน เพิ่มรสเนื้อและกลิ่นขิง 83 กรัม (เส้น 60 กรัม) 405 กิโลแคลอรี โซเดียม 2,004 มก. (เกลือ 5.1 กรัม×393 ตามฉลากรุ่นมกราคม 2026) 248 เยนก่อนภาษี ใส่อาหาร: เนื้อหมูเทียมจากโปรตีนถั่วเหลือง กะหล่ำปลี แครอท ต้นหอม ขิง 3 นาที",
         vi="Cup Noodle vị miso trắng (shiromiso) phiên bản mùa đông giới hạn của Nissin, trở lại ngày 11/1/2027. Nước dùng dịu đậm từ 3 loại miso trắng ngọt, thêm vị miso thịt và hương gừng. 83 g (mì 60 g), 405 kcal, natri 2.004 mg (muối tương đương 5,1 g × 393, theo nhãn bản tháng 1/2026). 248 yên chưa thuế. Nhân: thịt heo băm từ đạm đậu nành 'nazoniku', bắp cải, cà rốt, hành lá, gừng. 3 phút.",
         es="Cup Noodle Miso Blanco de temporada invernal de Nissin, que vuelve el 11 de enero de 2027. Caldo suave e intenso con tres misos blancos dulces, sabrosidad de miso con carne y un toque de jengibre. 83 g (60 g de fideos), 405 kcal, 2.004 mg de sodio (5,1 g de sal equivalente × 393, según la etiqueta de la edición de enero de 2026). 248 yenes sin impuestos. Ingredientes: carne de cerdo picada de proteína de soja 'nazoniku', col, zanahoria, cebolleta y jengibre. 3 minutos."),
       points=dict(ko=["닛신 컵누들 白味噌 재발매, 2027-01-11·248엔", "3종 흰된장+생강 향, 나조니쿠·양배추·대파", "83g 405kcal·나트륨 2,004mg(식염 5.1g 환산)"],
                   en=["Nissin Cup Noodle White Miso returns, 2027-01-11, ¥248", "Three white misos + ginger aroma; nazoniku, cabbage, green onion", "83 g, 405 kcal, 2,004 mg sodium (5.1 g salt eq.)"]),
       reviews=[("시로미소파", 4, 3, "부드럽고 단맛 있는 된장 국물이 좋아요.", "Mild, slightly sweet miso broth."),
                ("생강팬", 4, 2, "생강 향이 은은하게 올라와요.", "Gentle ginger aroma comes through."),
                ("겨울한정", 4, 2, "辛味噌이랑 번갈아 먹게 돼요.", "I alternate it with the spicy miso.")]),

  dict(id="nissin-donbei-benishoga-tenso", ko="닛신 돈베이 紅生姜天そば (홍생강튀김 소바)",
       en="Nissin Donbei Beni-Shoga Tempura Soba",
       brand_ko="닛신", brand_en="Nissin", country="JP", cat="soup", formats=["cup"],
       poster="images/nissin-donbei-benishoga-tenso.jpg", posterFrom="닛신 공식 제품컷", tone="#C2185B",
       taste=dict(heat=2, salt=4, savor=4, nutty=1, sweet=2, body=3, noodle=4, arom=3),
       price=dict(bag=None, cup=248), released="2027-01-18",
       desc=dict(
         ko="닛신이 2027년 1월 18일 내놓는 절분 시즌 한정 컵소바. 가쓰오 다시와 환두대두 간장이 어우러진 깊은 국물에 매콤 새콤한 붉은 홍생강 튀김(紅生姜天)과 파를 올렸다. 87g(면 61g), 248엔(세전). 열량·나트륨은 발매 전까지 확인되지 않았다. 3분.",
         en="Nissin's Setsubun-season limited cup soba, out 18 January 2027. Deep bonito-dashi and whole-soybean soy sauce broth topped with a red pickled-ginger tempura (beni-shoga ten) that brings tartness and heat, plus green onion. 87 g (61 g noodles), ¥248 before tax. Calories and sodium unconfirmed before launch. 3 minutes.",
         zh="日清于2027年1月18日推出的节分季限定杯荞麦面。鲣鱼高汤与丸大豆酱油调成的醇厚汤头，配酸辣红生姜天妇罗与葱。87克（面61克）、248日元（税前）。上市前热量与钠未确认。3分钟。",
         ja="日清が2027年1月18日に発売する節分シーズン限定のカップそば。かつおだしと丸大豆醤油が調和した深い味わいのつゆに、ピリッとした辛さと酸味が際立つ真っ赤な紅生姜天とねぎをのせた。87g（めん61g）、248円（税別）。カロリー・ナトリウムは発売前まで未確認。3分。",
         th="บะหมี่ถ้วยโซบะรุ่นจำกัดเทศกาลเซ็ตสึบุนของนิสชิน วางขาย 18 มกราคม 2027 น้ำซุปปลาโบนิโตและซีอิ๊วถั่วเหลืองทั้งเมล็ดอันลึกซึ้ง ใส่เทมปุระขิงดองแดง (เบนิโชกะเท็น) เปรี้ยวเผ็ดและต้นหอม 87 กรัม (เส้น 61 กรัม) 248 เยนก่อนภาษี แคลอรีและโซเดียมยังไม่ยืนยันก่อนวางขาย 3 นาที",
         vi="Soba ly giới hạn mùa Setsubun của Nissin, bán từ 18/1/2027. Nước dùng cá bào và nước tương đậu nành nguyên hạt đậm đà, thêm tempura gừng đỏ muối chua (beni-shoga ten) chua cay và hành lá. 87 g (mì 61 g), 248 yên chưa thuế. Calo và natri chưa xác nhận trước khi ra mắt. 3 phút.",
         es="Soba en vaso limitado de temporada Setsubun de Nissin, a la venta el 18 de enero de 2027. Caldo profundo de bonito y salsa de soja de haba entera con tempura de jengibre rojo encurtido (beni-shoga ten), ácido y picante, y cebolleta. 87 g (61 g de fideos), 248 yenes sin impuestos. Calorías y sodio sin confirmar antes del lanzamiento. 3 minutos."),
       points=dict(ko=["닛신 돈베이 紅生姜天そば, 2027-01-18·248엔", "가쓰오 다시 + 홍생강 튀김 + 파", "87g(면 61g) · 열량·나트륨 미확인"],
                   en=["Nissin Donbei Beni-Shoga Tempura Soba, 2027-01-18, ¥248", "Bonito dashi + red pickled-ginger tempura + green onion", "87 g (61 g noodles); calories and sodium unconfirmed"]),
       reviews=[("절분팬", 4, 3, "홍생강 튀김의 새콤매콤함이 국물에 퍼져요.", "The tangy, spicy ginger tempura spreads through the broth."),
                ("소바러버", 4, 2, "가쓰오 국물이 깔끔하고 좋아요.", "Clean bonito broth."),
                ("시즌한정", 4, 2, "매년 이맘때 기다려요.", "I wait for it every year around this time.")]),

  dict(id="maruchan-ganbare-jukensei-orenoshio-iriko-yakisoba", ko="마루짱 감바레! 수험생 오레노시오 이리코 다시 시오 야키소바",
       en="Maruchan Ganbare! Examinees Orenoshio Iriko-Dashi Shio Yakisoba",
       brand_ko="마루짱", brand_en="Maruchan", country="JP", cat="stir", formats=["cup"],
       poster="images/maruchan-ganbare-jukensei-orenoshio-iriko-yakisoba.jpg", posterFrom="동양수산 보도자료 제품컷", tone="#E0528A",
       taste=dict(heat=2, salt=4, savor=4, nutty=1, sweet=2, body=3, noodle=4, arom=3),
       price=dict(bag=None, cup=248), released="2027-01-01",
       desc=dict(
         ko="마루짱 'がんばれ!受験生' 시리즈 18회차의 소금 야키소바. 2027년 1월 1일 발매, 248엔(세전). 1분이면 되살아나는 탄력 강한 가는 면에 포크 감칠맛을 베이스로 이리코(멸치) 다시를 살린 소금 소스, 양념 다진 고기·달걀 건더기. 105g(면 90g). 열량·나트륨은 발매 전까지 확인되지 않았다.",
         en="The salt yakisoba of the 18th year of Maruchan's Ganbare! Examinees series. Out 1 January 2027 at ¥248 before tax. Firm thin noodles that rehydrate in one minute, with a pork-based salt sauce lifted by iriko (dried sardine) stock, seasoned minced meat and egg. 105 g (90 g noodles). Calories and sodium unconfirmed before launch.",
         zh="Maruchan“加油！考生”系列第18弹的盐味炒面。2027年1月1日上市，248日元（税前）。1分钟即可复水的劲道细面，猪骨鲜味为底加入小鱼干高汤的盐味酱汁，配调味肉末与鸡蛋。105克（面90克）。上市前热量与钠未确认。",
         ja="マルちゃん「がんばれ！受験生」シリーズ18回目の塩焼そば。2027年1月1日発売、248円（税別）。1分で戻るコシの強い細麺に、ポークのうまみをベースにいりこ出汁を利かせた塩味ソース、味付挽肉・たまご。105g（めん90g）。カロリー・ナトリウムは発売前まで未確認。",
         th="ยาเกโซบะรสเกลือรุ่นที่ 18 ในซีรีส์ Ganbare! Examinees ของมารุจัง วางขาย 1 มกราคม 2027 ราคา 248 เยนก่อนภาษี เส้นเล็กเหนียวคืนตัวใน 1 นาที ซอสเกลือฐานหมูหอมน้ำซุปรายเล็กตากแห้ง (อิริโกะ) ใส่เนื้อสับปรุงรสและไข่ 105 กรัม (เส้น 90 กรัม) แคลอรีและโซเดียมยังไม่ยืนยันก่อนวางขาย",
         vi="Yakisoba vị muối của năm thứ 18 dòng Ganbare! Examinees của Maruchan. Bán từ 1/1/2027 giá 248 yên chưa thuế. Sợi mì nhỏ dai, nở lại trong 1 phút, sốt muối vị thịt heo đậm cùng nước dùng cá cơm khô (iriko), thịt băm nêm và trứng. 105 g (mì 90 g). Calo và natri chưa xác nhận trước khi ra mắt.",
         es="Yakisoba de sal de la 18.ª edición de la serie Ganbare! Examinees de Maruchan. A la venta el 1 de enero de 2027 por 248 yenes sin impuestos. Fideos finos y firmes que se rehidratan en un minuto, con salsa de sal base de cerdo y caldo de anchoa seca (iriko), carne picada sazonada y huevo. 105 g (90 g de fideos). Calorías y sodio sin confirmar antes del lanzamiento."),
       points=dict(ko=["마루짱 감바레! 수험생 오레노시오 소금 야키소바, 2027-01-01·248엔", "1분 복원 가는 면 + 이리코 다시 소금 소스", "105g(면 90g) · 열량·나트륨 미확인"],
                   en=["Maruchan Ganbare! Examinees Orenoshio Shio Yakisoba, 2027-01-01, ¥248", "One-minute thin noodles + iriko-dashi salt sauce", "105 g (90 g noodles); calories and sodium unconfirmed"]),
       reviews=[("수험생응원", 4, 2, "합격 기원으로 매년 사요.", "I buy it every year for good luck."),
                ("소금야키소바", 4, 3, "멸치 향이 은은하고 담백해요.", "Light and savoury with a hint of sardine."),
                ("간식러버", 4, 2, "1분이면 돼서 편해요.", "Ready in just one minute.")]),

  dict(id="myojo-ippei-chan-kansai-okonomiyaki-yakisoba", ko="명성 잇페이짱 요이세 야키소바 간사이풍 오코노미야키 소스맛",
       en="Myojo Ippei-chan Yomise no Yakisoba Kansai-Style Okonomiyaki Sauce",
       brand_ko="명성", brand_en="Myojo", country="JP", cat="stir", formats=["cup"],
       poster="images/myojo-ippei-chan-kansai-okonomiyaki-yakisoba.jpg", posterFrom="명성 공식 제품컷", tone="#D4552B",
       taste=dict(heat=2, salt=4, savor=4, nutty=1, sweet=3, body=4, noodle=4, arom=4),
       price=dict(bag=None, cup=252), released="2027-01",
       desc=dict(
         ko="명성이 2027년 1월 중순 리뉴얼 발매하는 간사이풍 오코노미야키 소스맛 잇페이짱 야키소바. 양파를 반죽에 넣은 쫀득한 중태면에 우스터소스·토마토케첩·가쓰오·다시마 감칠맛의 달콤하고 진한 소스, 별첨 마요네즈, 홍생강·가쓰오부시·아오사 후리카케를 올린다. 122g(면 90g) 546kcal·나트륨 1,690mg(식염상당량 4.3g×393 환산). 252엔(세전). 끓는 물 550ml.",
         en="Myojo's Kansai-style okonomiyaki sauce Ippei-chan Yakisoba, renewed in mid-January 2027. Chewy medium-thick noodles kneaded with onion, a sweet rich sauce of Worcestershire, ketchup, bonito and kelp, separate mayonnaise, and a furikake of red pickled ginger, bonito flakes and green laver. 122 g (90 g noodles), 546 kcal, 1,690 mg sodium (4.3 g salt equivalent × 393). ¥252 before tax. 550 ml boiling water.",
         zh="明星于2027年1月中旬焕新上市的关西风大阪烧酱味一平酱炒面。面中加入洋葱的软糯中粗面，配伍斯特酱、番茄酱、鲣鱼与昆布鲜味的甜浓酱汁，附蛋黄酱，撒红生姜、鲣鱼花与青海苔。122克（面90克）、546千卡、钠1,690毫克（食盐相当量4.3克×393换算）。252日元（税前）。热水550毫升。",
         ja="明星が2027年1月中旬にリニューアル発売する関西風お好み焼ソース味の一平ちゃん焼そば。玉ねぎ練り込みのもっちり中太麺に、ウスターソース・トマトケチャップ・かつお・昆布のうまみの甘く濃いソース、別添マヨネーズ、紅しょうが・かつお節・あおさのふりかけ。122g（めん90g）・546kcal・ナトリウム1,690mg（食塩相当量4.3g×393換算）。252円（税別）。熱湯550ml。",
         th="ยาเกโซบะอิปเปจัง รสซอสโอโคโนมิยากิแบบคันไซ ของเมียวโจ ปรับปรุงใหม่กลางมกราคม 2027 เส้นกลางหนานุ่มผสมหัวหอม ซอสรสหวานเข้มจากวูสเตอร์ ซอสมะเขือเทศ รสปลาโบนิโตและสาหร่ายเคลป์ มายองเนสแยก ซอสโรยหน้าขิงดองแดง ปลาโบนิโตแห้ง และสาหร่ายอาโอสะ 122 กรัม (เส้น 90 กรัม) 546 กิโลแคลอรี โซเดียม 1,690 มก. (เกลือ 4.3 กรัม×393) 252 เยนก่อนภาษี น้ำร้อน 550 มล.",
         vi="Yakisoba Ippei-chan vị sốt okonomiyaki kiểu Kansai của Myojo, làm mới giữa tháng 1/2027. Sợi dày vừa dai nhồi hành tây, sốt ngọt đậm từ giấm Worcestershire, tương cà, cá bào và tảo bẹ, mayonnaise riêng, rắc gừng đỏ, cá bào khô và rong biển xanh. 122 g (mì 90 g), 546 kcal, natri 1.690 mg (muối tương đương 4,3 g × 393). 252 yên chưa thuế. 550 ml nước sôi.",
         es="Yakisoba Ippei-chan sabor salsa okonomiyaki estilo Kansai de Myojo, renovado a mediados de enero de 2027. Fideos medianos gruesos y elásticos amasados con cebolla, salsa dulce e intensa de Worcestershire, kétchup, bonito y kelp, mayonesa aparte y furikake de jengibre rojo, copos de bonito y alga verde. 122 g (90 g de fideos), 546 kcal, 1.690 mg de sodio (4,3 g de sal equivalente × 393). 252 yenes sin impuestos. 550 ml de agua hirviendo."),
       points=dict(ko=["명성 잇페이짱 간사이풍 오코노미야키 소스맛 리뉴얼, 2027-01 중순·252엔", "양파 반죽 중태면 + 달콤 진한 소스·별첨 마요", "122g 546kcal·나트륨 1,690mg(식염 4.3g 환산)"],
                   en=["Myojo Ippei-chan Kansai okonomiyaki sauce renewal, mid-2027-01, ¥252", "Onion-kneaded noodles + sweet rich sauce & mayo", "122 g, 546 kcal, 1,690 mg sodium (4.3 g salt eq.)"]),
       reviews=[("간사이팬", 4, 3, "달콤한 소스에 마요가 잘 어울려요.", "Sweet sauce pairs great with mayo."),
                ("오코노미러버", 4, 2, "오코노미야키 맛이 꽤 나요.", "Really tastes like okonomiyaki."),
                ("잇페이팬", 4, 2, "후리카케가 향을 살려줘요.", "The furikake lifts the aroma.")]),

  # ---------------------------------------------------------------
  # 해외 5종
  # ---------------------------------------------------------------
  dict(id="samyang-buldak-taco-us", ko="삼양 불닭 타코 (미국)",
       en="Samyang Buldak Taco Spicy Ramen (US)",
       brand_ko="삼양", brand_en="Samyang", country="US", cat="stir", formats=["bag"],
       poster="images/samyang-buldak-taco-us.jpg", posterFrom="불닭 공식 미국 제품컷", tone="#E8641C",
       taste=dict(heat=3, salt=4, savor=4, nutty=2, sweet=2, body=4, noodle=4, arom=4),
       price=dict(bag=1.60, cup=None), released="2025-09-08",
       desc=dict(
         ko="미국 한정으로 판매하는 삼양 불닭볶음면 타코맛. 구운 쿠민·오레가노·칠리·토마토로 멕시코 타코 풍미를 살린 불닭으로, 원조 불닭보다 매운맛이 부드럽다(열기 3/5). 135g 520kcal·나트륨 1,650mg(100g당 385kcal·1,222mg). 2025년 7월 타깃 매장에서 먼저 목격되었고 9월 8일 공식 소개됐다. 크로거 5입 $7.99(개당 $1.60), 온라인 최저 $1.20. 끓는 물에 5분 30초 삶아 물을 버리고 소스·분말·건더기를 비빈다.",
         en="Samyang's US-exclusive Buldak Taco. Toasted cumin, oregano, chili and tomato bring Mexican taco flavour to a gentler Buldak heat (3/5). 135 g, 520 kcal, 1,650 mg sodium (385 kcal, 1,222 mg per 100 g). First spotted at Target in July 2025 and officially introduced on 8 September 2025. Kroger 5-pack $7.99 ($1.60 each), from $1.20 online. Boil 5 minutes 30 seconds, drain, then mix in the sauce, powder and flakes.",
         zh="三养在美国限定销售的火鸡面塔可味。以烤孜然、牛至、辣椒和番茄带出墨西哥塔可风味，辣度比原版火鸡面温和（辣度3/5）。135克、520千卡、钠1,650毫克（每100克385千卡、1,222毫克）。2025年7月在Target门店率先现身，9月8日官方介绍。Kroger 5包装$7.99（每包$1.60），线上最低$1.20。沸水煮5分30秒后倒掉水，拌入酱料、粉包和配料。",
         ja="米国限定で販売するサンヤンのブルダック タコ味。焙煎クミン・オレガノ・チリ・トマトでメキシコ風タコの味わいを出し、オリジナルより辛さはマイルド（辛さ3/5）。135g・520kcal・ナトリウム1,650mg（100gあたり385kcal・1,222mg）。2025年7月にターゲットで最初に発見され、9月8日に公式紹介。クローガー5袋$7.99（1袋$1.60）、オンライン最安$1.20。5分30秒ゆでて湯切りし、ソース・粉・具を混ぜる。",
         th="บูลดัก รสทาโก้ ขายเฉพาะสหรัฐฯ ของซัมยาง รสผักชี คัมมิน ยี่หร่า ออริกาโน พริก และมะเขือเทศแบบทาโก้เม็กซิโก เผ็ดน้อยกว่าบูลดักดั้งเดิม (ระดับ 3/5) 135 กรัม 520 กิโลแคลอรี โซเดียม 1,650 มก. (ต่อ 100 กรัม 385 กิโลแคลอรี 1,222 มก.) พบครั้งแรกที่ Target กรกฎาคม 2025 และเปิดตัวอย่างเป็นทางการ 8 กันยายน 2025 Kroger 5 ห่อ $7.99 (ห่อละ $1.60) ออนไลน์ต่ำสุด $1.20 ต้ม 5 นาที 30 วินาที เทน้ำออก แล้วคลุกซอส ผง และเครื่อง",
         vi="Buldak vị taco độc quyền tại Mỹ của Samyang. Cumin rang, oregano, ớt và cà chua mang hương vị taco Mexico với độ cay nhẹ hơn bản gốc (3/5). 135 g, 520 kcal, natri 1.650 mg (100 g: 385 kcal, 1.222 mg). Xuất hiện lần đầu tại Target tháng 7/2025, giới thiệu chính thức ngày 8/9/2025. Kroger 5 gói $7.99 ($1,60/gói), online từ $1,20. Luộc 5 phút 30 giây, chắt nước rồi trộn sốt, bột và rau sấy.",
         es="Buldak Taco exclusivo de EE. UU. de Samyang. Comino tostado, orégano, chili y tomate aportan el sabor del taco mexicano con un picante más suave que el Buldak original (3/5). 135 g, 520 kcal, 1.650 mg de sodio (385 kcal, 1.222 mg por 100 g). Visto por primera vez en Target en julio de 2025 y presentado oficialmente el 8 de septiembre de 2025. Kroger 5 paquetes $7,99 ($1,60 cada uno), desde $1,20 en línea. Hervir 5 minutos 30 segundos, escurrir y mezclar la salsa, el polvo y los tropezones."),
       points=dict(ko=["삼양 불닭 타코 (미국 한정), 2025-09-08 공식 소개·개당 $1.60", "구운 쿠민·오레가노·토마토 타코 소스, 덜 매운 불닭", "135g 520kcal·나트륨 1,650mg"],
                   en=["Samyang Buldak Taco (US exclusive), 2025-09-08, $1.60 each", "Toasted cumin, oregano, tomato taco sauce; gentler heat", "135 g, 520 kcal, 1,650 mg sodium"]),
       reviews=[("불닭마니아", 4, 3, "쿠민 향이 진해서 타코 맛이 나요.", "Strong cumin gives a real taco flavour."),
                ("US라면투어", 4, 2, "원조보다 덜 매워서 먹기 편해요.", "Milder than the original, easy to eat."),
                ("멕시칸팬", 4, 2, "토마토 건더기가 씹히는 재미가 있어요.", "Nice little tomato bits in the flakes.")]),

  dict(id="jif-peanut-butter-ramen-us", ko="Jif 피넛버터 스터프라이 누들 (미국)",
       en="Jif Peanut Butter Stir-Fry Style Noodles (US)",
       brand_ko="Jif", brand_en="Jif", country="US", cat="stir", formats=["cup"],
       poster="images/jif-peanut-butter-ramen-us.jpg", posterFrom="Jif 공식 제품컷", tone="#E04A35",
       taste=dict(heat=1, salt=4, savor=4, nutty=5, sweet=2, body=4, noodle=4, arom=3),
       price=dict(bag=None, cup=1.97), released="2026-03",
       desc=dict(
         ko="미국 Jif(스머커)가 2026년 봄 내놓은 땅콩버터 스터프라이 스타일 누들. 땅콩가루와 땅콩버터 시즈닝으로 고소하고 짭짤한 소스형(국물 없는) 라면이다. 75g(2.65oz) 330kcal·나트륨 960mg(100g당 440kcal·1,280mg). 전자레인지 3분(물 약 5oz) 또는 끓는 물 4분. 달러트리 약 $1.50, 코스트코 6입 $7.99(개당 $1.33), 인스타카트 $1.97, 하이비 $2.49, 레일리스 $2.69. 베트남 제조.",
         en="Jif's (J.M. Smucker) peanut butter Stir-Fry Style Noodles, launched in spring 2026 in the US. Sauce-style (no broth) ramen made savoury with peanut flour and peanut butter seasoning. 75 g (2.65 oz), 330 kcal, 960 mg sodium (440 kcal, 1,280 mg per 100 g). Microwave 3 minutes (about 5 oz water) or boiling water 4 minutes. About $1.50 at Dollar Tree, Costco 6-pack $7.99 ($1.33 each), Instacart $1.97, Hy-Vee $2.49, Raley's $2.69. Made in Vietnam.",
         zh="美国Jif（斯马克）2026年春季推出的花生酱炒面式杯面。用花生粉与花生酱调味，咸香浓郁的无汤拌面。75克（2.65盎司）、330千卡、钠960毫克（每100克440千卡、1,280毫克）。微波炉3分钟（约5盎司水）或沸水4分钟。Dollar Tree约$1.50，Costco 6杯$7.99（每杯$1.33），Instacart $1.97，Hy-Vee $2.49，Raley's $2.69。越南制造。",
         ja="米国Jif（J.M.スモーカー）が2026年春に発売したピーナッツバター味の炒め麺スタイル・ヌードル。ピーナッツ粉とピーナッツバター調味料で香ばしく塩味の効いた汁なし麺。75g（2.65oz）・330kcal・ナトリウム960mg（100gあたり440kcal・1,280mg）。電子レンジ3分（水約5oz）または熱湯4分。ダラーツリー約$1.50、コストコ6個$7.99（1個$1.33）、インスタカート$1.97、ハイビー$2.49、レイリーズ$2.69。ベトナム製。",
         th="บะหมี่กึ่งสำเร็จรูปสไตล์ผัดของ Jif (J.M. Smucker) สหรัฐฯ เปิดตัวฤดูใบไม้ผลิ 2026 เส้นแบบซอส (ไม่มีน้ำซุป) ปรุงรสด้วยแป้งถั่วลิสงและผงปรุงรสเนยถั่ว หอมมันเค็ม 75 กรัม (2.65 ออนซ์) 330 กิโลแคลอรี โซเดียม 960 มก. (ต่อ 100 กรัม 440 กิโลแคลอรี 1,280 มก.) ไมโครเวฟ 3 นาที (น้ำประมาณ 5 ออนซ์) หรือน้ำเดือด 4 นาที Dollar Tree ประมาณ $1.50, Costco 6 ถ้วย $7.99 (ถ้วยละ $1.33), Instacart $1.97, Hy-Vee $2.49, Raley's $2.69 ผลิตในเวียดนาม",
         vi="Mì kiểu xào vị bơ đậu phộng của Jif (J.M. Smucker), ra mắt tại Mỹ mùa xuân 2026. Mì dạng sốt (không nước dùng) đậm đà từ bột đậu phộng và gia vị bơ đậu phộng. 75 g (2,65 oz), 330 kcal, natri 960 mg (100 g: 440 kcal, 1.280 mg). Lò vi sóng 3 phút (khoảng 5 oz nước) hoặc nước sôi 4 phút. Dollar Tree khoảng $1,50, Costco 6 hộp $7,99 ($1,33/hộp), Instacart $1,97, Hy-Vee $2,49, Raley's $2,69. Sản xuất tại Việt Nam.",
         es="Fideos estilo salteado con sabor a mantequilla de cacahuete de Jif (J.M. Smucker), lanzados en EE. UU. en la primavera de 2026. Fideos con salsa (sin caldo) sabrosos gracias a harina de cacahuete y condimento de mantequilla de cacahuete. 75 g (2,65 oz), 330 kcal, 960 mg de sodio (440 kcal, 1.280 mg por 100 g). Microondas 3 minutos (unos 5 oz de agua) o agua hirviendo 4 minutos. Unos $1,50 en Dollar Tree, Costco 6 unidades $7,99 ($1,33 cada una), Instacart $1,97, Hy-Vee $2,49, Raley's $2,69. Fabricado en Vietnam."),
       points=dict(ko=["Jif 피넛버터 스터프라이 누들, 2026 봄 출시·$1.50~2.69", "고소·짭짤 땅콩버터 소스형(국물 없음)", "75g 330kcal·나트륨 960mg, 전자레인지 3분"],
                   en=["Jif Peanut Butter Stir-Fry Style Noodles, spring 2026, $1.50–2.69", "Savoury peanut-butter sauce-style (no broth)", "75 g, 330 kcal, 960 mg sodium; microwave 3 min"]),
       reviews=[("땅콩버터팬", 4, 3, "고소하고 짭짤해서 중독성이 있어요.", "Savoury and nutty — oddly addictive."),
                ("신기한맛", 4, 2, "라면에 땅콩버터 조합이 의외로 잘 어울려요.", "Peanut butter and ramen work surprisingly well."),
                ("가성비헌터", 4, 2, "코스트코에선 개당 $1.33이라 가성비 좋아요.", "At Costco it's $1.33 each — great value.")]),

  dict(id="jif-pad-thai-ramen-us", ko="Jif 패드타이 스터프라이 누들 (미국)",
       en="Jif Pad Thai Stir-Fry Style Noodles (US)",
       brand_ko="Jif", brand_en="Jif", country="US", cat="stir", formats=["cup"],
       poster="images/jif-pad-thai-ramen-us.jpg", posterFrom="Jif 공식 제품컷", tone="#2F7D4E",
       taste=dict(heat=2, salt=4, savor=4, nutty=4, sweet=3, body=4, noodle=4, arom=4),
       price=dict(bag=None, cup=2.19), released="2026-09",
       desc=dict(
         ko="미국 Jif가 2026년 9월 선보인 패드타이맛 스터프라이 스타일 누들. 땅콩버터에 타마린드·라임·피시소스의 새콤한 맛을 더한 소스형 라면이다. 75g(2.65oz) 330kcal·나트륨 1,040mg(100g당 440kcal·1,387mg). 전자레인지 3분 또는 끓는 물 4분. 프레시마켓·하이비 $2.19, 세이프웨이 $2.99. 베트남 제조.",
         en="Jif's Pad Thai-flavoured Stir-Fry Style Noodles, launched in September 2026 in the US. Sauce-style ramen with peanut butter given a tangy edge of tamarind, lime and fish sauce. 75 g (2.65 oz), 330 kcal, 1,040 mg sodium (440 kcal, 1,387 mg per 100 g). Microwave 3 minutes or boiling water 4 minutes. Fresh Market and Hy-Vee $2.19, Safeway $2.99. Made in Vietnam.",
         zh="美国Jif于2026年9月推出的泰式炒河粉味炒面式杯面。花生酱中加入罗望子、青柠与鱼露的酸香，呈酱拌型无汤面。75克（2.65盎司）、330千卡、钠1,040毫克（每100克440千卡、1,387毫克）。微波炉3分钟或沸水4分钟。Fresh Market与Hy-Vee $2.19，Safeway $2.99。越南制造。",
         ja="米国Jifが2026年9月に発売したパッタイ味の炒め麺スタイル・ヌードル。ピーナッツバターにタマリンド・ライム・魚醤の酸味を加えた汁なし麺。75g（2.65oz）・330kcal・ナトリウム1,040mg（100gあたり440kcal・1,387mg）。電子レンジ3分または熱湯4分。フレッシュマーケット・ハイビー$2.19、セーフウェイ$2.99。ベトナム製。",
         th="บะหมี่กึ่งสำเร็จรูปสไตล์ผัดรสผัดไทยของ Jif สหรัฐฯ เปิดตัวกันยายน 2026 เส้นแบบซอส เนยถั่วลิสงผสมมะขาม มะนาว และน้ำปลา ให้รสเปรี้ยว 75 กรัม (2.65 ออนซ์) 330 กิโลแคลอรี โซเดียม 1,040 มก. (ต่อ 100 กรัม 440 กิโลแคลอรี 1,387 มก.) ไมโครเวฟ 3 นาที หรือน้ำเดือด 4 นาที Fresh Market และ Hy-Vee $2.19, Safeway $2.99 ผลิตในเวียดนาม",
         vi="Mì kiểu xào vị Pad Thái của Jif, ra mắt tại Mỹ tháng 9/2026. Mì dạng sốt với bơ đậu phộng hòa cùng vị chua của me, chanh và nước mắm. 75 g (2,65 oz), 330 kcal, natri 1.040 mg (100 g: 440 kcal, 1.387 mg). Lò vi sóng 3 phút hoặc nước sôi 4 phút. Fresh Market và Hy-Vee $2,19, Safeway $2,99. Sản xuất tại Việt Nam.",
         es="Fideos estilo salteado sabor Pad Thai de Jif, lanzados en EE. UU. en septiembre de 2026. Fideos con salsa de mantequilla de cacahuete con el toque ácido de tamarindo, lima y salsa de pescado. 75 g (2,65 oz), 330 kcal, 1.040 mg de sodio (440 kcal, 1.387 mg por 100 g). Microondas 3 minutos o agua hirviendo 4 minutos. Fresh Market y Hy-Vee $2,19, Safeway $2,99. Fabricado en Vietnam."),
       points=dict(ko=["Jif 패드타이 스터프라이 누들, 2026-09 출시·$2.19", "땅콩버터 + 타마린드·라임·피시소스 새콤 소스", "75g 330kcal·나트륨 1,040mg"],
                   en=["Jif Pad Thai Stir-Fry Style Noodles, 2026-09, $2.19", "Peanut butter + tamarind, lime & fish sauce tang", "75 g, 330 kcal, 1,040 mg sodium"]),
       reviews=[("패드타이팬", 4, 3, "새콤한 맛이 있어서 진짜 패드타이 같아요.", "The tang makes it taste like real pad thai."),
                ("땅콩버터팬", 4, 2, "고소함이 살아 있고 짜지 않아요.", "Nutty and not too salty."),
                ("US라면투어", 4, 2, "신선한 패드타이를 라면으로 옮긴 느낌.", "Tastes like pad thai turned into instant noodles.")]),

  dict(id="yumyum-sooded-scramble-egg-shrimp-dry-th", ko="윰윰 수드덷 스크램블 에그 슈림프 펫 소스 (태국)",
       en="Yum Yum Sood-Ded Scrambled Egg Shrimp Fat Sauce Dry Noodles (Thailand)",
       brand_ko="윰윰", brand_en="Yum Yum", country="TH", cat="stir", formats=["bag"],
       poster="images/yumyum-sooded-scramble-egg-shrimp-dry-th.jpg", posterFrom="아지노모토 태국 공식 제품컷", tone="#F2A8B8",
       taste=dict(heat=1, salt=3, savor=5, nutty=3, sweet=2, body=4, noodle=5, arom=4),
       price=dict(bag=11, cup=None), released="2026-12",
       desc=dict(
         ko="태국 아지노모토 윰윰 '수드덷' 시리즈의 신제품 건식 볶음면. 굵고 탱글한 면을 끓는 물에 4분 삶아 물을 버리고 진한 소스에 비벼 먹는다. 부드러운 스크램블 에그에 새우 지방(헤드팻) 소스 향을 더했다. 75g, ฿11(7-Eleven·Big C 등). 건강선택 마크(저나트륨 관리) 표기. 열량·나트륨은 확인되지 않았다.",
         en="A new dry stir-fried noodle in Ajinomoto Thailand's Yum Yum Sood-Ded line. Thick, springy noodles boiled for 4 minutes, drained and mixed with a rich sauce — creamy scrambled egg layered with aromatic shrimp fat sauce. 75 g, ฿11 at 7-Eleven, Big C and supermarkets. Carries the healthier-choice mark for controlled sodium. Calories and sodium not confirmed.",
         zh="泰国味之素Yum Yum“Sood-Ded”系列的新款干拌面。粗壮弹牙的面条沸水煮4分钟后沥干，拌入浓郁酱汁，滑嫩炒蛋中带有虾油（虾脂）香气。75克，11泰铢（7-Eleven、Big C等）。带有控制钠的健康选择标志。热量与钠未确认。",
         ja="タイのアジノモト「ヤムヤム スードデッド」シリーズの新作汁なし麺。太く弾力のある麺を沸騰湯で4分ゆでて湯切りし、濃厚なソースと和える。なめらかなスクランブルエッグにエビの脂（シュリンプファット）ソースの香りを加えた。75g、11バーツ（7-Eleven・Big Cなど）。ナトリウム管理のヘルシーチョイス・マーク付き。カロリー・ナトリウムは未確認。",
         th="บะหมี่กึ่งสำเร็จรูปแบบแห้งรุ่นใหม่ในซีรีส์ยำยำ สูตรเด็ด ของอายิโนะโมะโต๊ะ ประเทศไทย เส้นใหญ่เหนียวนุ่ม ต้มในน้ำเดือด 4 นาที เทน้ำออก แล้วคลุกซอสเข้มข้น ไข่ข้นนุ่มผสมกลิ่นซอสมันกุ้ง 75 กรัม ราคา 11 บาท (เซเว่นอีเลฟเว่น, Big C ฯลฯ) มีเครื่องหมายทางเลือกเพื่อสุขภาพ (ควบคุมปริมาณโซเดียม) แคลอรีและโซเดียมยังไม่ยืนยัน",
         vi="Mì khô kiểu trộn mới trong dòng Yum Yum Sood-Ded của Ajinomoto Thái Lan. Sợi mì to dai luộc 4 phút, chắt nước rồi trộn sốt đậm đặc — trứng bác mềm quyện hương sốt mỡ tôm. 75 g, 11 baht (7-Eleven, Big C...). Có nhãn lựa chọn lành mạnh (kiểm soát natri). Calo và natri chưa xác nhận.",
         es="Fideo seco estilo salteado de la línea Yum Yum Sood-Ded de Ajinomoto Tailandia. Fideos gruesos y elásticos hervidos 4 minutos, escurridos y mezclados con una salsa intensa: huevo revuelto suave con aroma de salsa de grasa de gamba. 75 g, 11 baht (7-Eleven, Big C, etc.). Lleva la marca de elección saludable por control de sodio. Calorías y sodio sin confirmar."),
       points=dict(ko=["윰윰 수드덷 스크램블 에그 슈림프 펫 소스, 2026-12·฿11", "굵고 탱글한 건식 볶음면, 4분 조리", "75g · 열량·나트륨 미확인"],
                   en=["Yum Yum Sood-Ded Scrambled Egg Shrimp Fat Sauce, 2026-12, ฿11", "Thick springy dry noodles, 4-minute cook", "75 g; calories and sodium unconfirmed"]),
       reviews=[("태국라면팬", 4, 3, "새우 지방 향이 진하고 면이 탱글해요.", "Rich shrimp-fat aroma with springy noodles."),
                ("에그러버", 4, 2, "스크램블 에그 소스가 부드러워요.", "The scrambled egg sauce is creamy."),
                ("편의점투어", 4, 2, "7-Eleven에서 쉽게 볼 수 있어요.", "Easy to find at 7-Eleven.")]),

  dict(id="yumyum-sooded-pork-ribs-bbq-dry-th", ko="윰윰 수드덷 포크립 BBQ (태국)",
       en="Yum Yum Sood-Ded Pork Ribs BBQ Dry Noodles (Thailand)",
       brand_ko="윰윰", brand_en="Yum Yum", country="TH", cat="stir", formats=["bag"],
       poster="images/yumyum-sooded-pork-ribs-bbq-dry-th.jpg", posterFrom="아지노모토 태국 공식 제품컷", tone="#5B3A2E",
       taste=dict(heat=2, salt=3, savor=5, nutty=2, sweet=3, body=4, noodle=5, arom=4),
       price=dict(bag=11, cup=None), released="2026-12",
       desc=dict(
         ko="태국 윰윰 '수드덷' 드라이 시리즈 신제품. 굵고 쫄깃한 면에 구운 돼지갈비 향과 여러 스파이스가 어우러진 바비큐 소스를 버무린 볶음면이다. 끓는 물 4분 삶아 물을 버리고 비벼 먹는다. 75g, ฿11(7-Eleven·Big C 등). 건강선택 마크(저나트륨 관리) 표기. 열량·나트륨은 확인되지 않았다.",
         en="A new dry noodle in Thailand's Yum Yum Sood-Ded line. Thick, chewy noodles tossed in a barbecue sauce rich with grilled pork-rib aroma and spices; boil 4 minutes, drain and mix. 75 g, ฿11 at 7-Eleven, Big C and supermarkets. Carries the healthier-choice mark for controlled sodium. Calories and sodium not confirmed.",
         zh="泰国Yum Yum“Sood-Ded”干面系列新品。粗壮筋道的面条拌入融合烤猪肋排香气与多种香料的烧烤酱；沸水煮4分钟后沥干拌匀。75克，11泰铢（7-Eleven、Big C等）。带有控制钠的健康选择标志。热量与钠未确认。",
         ja="タイ「ヤムヤム スードデッド」汁なしシリーズの新作。太くもちもちの麺に、焼いた豚スペアリブの香りとスパイスが溶け込んだBBQソースを和えた汁なし麺。沸騰湯で4分ゆでて湯切りし混ぜる。75g、11バーツ（7-Eleven・Big Cなど）。ナトリウム管理のヘルシーチョイス・マーク付き。カロリー・ナトリウムは未確認。",
         th="บะหมี่แห้งรุ่นใหม่ในซีรีส์ยำยำ สูตรเด็ด ของไทย เส้นใหญ่เหนียวคลุกซอสบาร์บีคิวหอมกลิ่นซี่โครงหมูย่างและเครื่องเทศหลากชนิด ต้มน้ำเดือด 4 นาที เทน้ำออกแล้วคลุก 75 กรัม ราคา 11 บาท (เซเว่นอีเลฟเว่น, Big C ฯลฯ) มีเครื่องหมายทางเลือกเพื่อสุขภาพ (ควบคุมปริมาณโซเดียม) แคลอรีและโซเดียมยังไม่ยืนยัน",
         vi="Mì khô mới trong dòng Yum Yum Sood-Ded của Thái Lan. Sợi mì to dai trộn sốt BBQ đậm hương sườn heo nướng và gia vị; luộc 4 phút, chắt nước rồi trộn. 75 g, 11 baht (7-Eleven, Big C...). Có nhãn lựa chọn lành mạnh (kiểm soát natri). Calo và natri chưa xác nhận.",
         es="Fideo seco nuevo de la línea Yum Yum Sood-Ded de Tailandia. Fideos gruesos y elásticos con salsa barbacoa llena de aroma a costilla de cerdo asada y especias; hervir 4 minutos, escurrir y mezclar. 75 g, 11 baht (7-Eleven, Big C, etc.). Lleva la marca de elección saludable por control de sodio. Calorías y sodio sin confirmar."),
       points=dict(ko=["윰윰 수드덷 포크립 BBQ, 2026-12·฿11", "구운 돼지갈비 향 바비큐 소스, 굵고 쫄깃한 면", "75g · 열량·나트륨 미확인"],
                   en=["Yum Yum Sood-Ded Pork Ribs BBQ, 2026-12, ฿11", "Grilled pork-rib barbecue sauce on thick chewy noodles", "75 g; calories and sodium unconfirmed"]),
       reviews=[("바비큐팬", 4, 3, "돼지갈비 향이 꽤 진해요.", "Strong grilled pork-rib aroma."),
                ("태국라면팬", 4, 2, "달콤짭짤한 소스가 면에 잘 배요.", "Sweet-savoury sauce coats the noodles well."),
                ("저나트륨", 4, 2, "저나트륨 마크가 붙어 있어요.", "It has a controlled-sodium mark.")]),
]

NAMES = {
  "mijungdang-cream-curry-napjak-dangmyeon": {"zh": "美井堂 奶油咖喱宽粉", "ja": "ミジョンダン クリームカレー平打ち春雨", "th": "มิจองดัง วุ้นเส้นแบนซอสครีมกะหรี่", "vi": "Mijungdang Miến Dẹt Sốt Cà Ri Kem", "es": "Mijungdang Fideos Anchos de Vidrio con Curry Cremoso"},
  "ottogi-garak-saeng-udon-2p": {"zh": "不倒翁 韩式鲜面乌冬（2人份）", "ja": "オットギ カラク生うどん 2人前", "th": "ออตโตกิ อูด้งเส้นสดการัก (2 ที่)", "vi": "Ottogi Udon Sợi Tươi Garak (2 phần)", "es": "Ottogi Udon Fresco Garak (2 raciones)"},
  "ottogi-kkalkkal-jjamppong-kaljebi-2p": {"zh": "不倒翁 香辣炒码面片汤（2人份）", "ja": "オットギ カルカルチャンポンカルチェビ 2人前", "th": "ออตโตกิ คัลเจบีจัมปงเผ็ด (2 ที่)", "vi": "Ottogi Kaljebi Jjamppong Cay (2 phần)", "es": "Ottogi Kaljebi Jjamppong Picante (2 raciones)"},
  "sanyo-kuzefuku-mainichi-dashi-wafu-curry-udon": {"zh": "三洋食品 札幌一番 久世福商店监修 “每日高汤” 和风咖喱乌冬", "ja": "サッポロ一番 久世福商店監修 「毎日だし」で仕上げた 和風カレーうどん", "th": "ซันโยฟู้ดส์ ซัปโปโรอิจิบัง อูด้งกะหรี่วาฟุ ควบคุมโดยคุเซฟุกุโชเต็น", "vi": "Sanyo Foods Sapporo Ichiban Udon Cà Ri Kiểu Nhật Kuzefuku Shoten Giám Chế", "es": "Sanyo Foods Sapporo Ichiban Udon al Curry Japonés Supervisado por Kuze Fuku Shoten"},
  "nissin-cupnoodle-shiromiso": {"zh": "日清 杯面 白味噌", "ja": "日清 カップヌードル 白味噌", "th": "นิสชิน คัพนู้ดเดิล ซุปมิโสะขาว", "vi": "Nissin Cup Noodle Miso Trắng", "es": "Nissin Cup Noodle Miso Blanco"},
  "nissin-donbei-benishoga-tenso": {"zh": "日清 どん兵衛 红姜天妇罗荞麦面", "ja": "日清のどん兵衛 紅生姜天そば", "th": "นิสชิน ดงเบย์ โซบะเทมปุระขิงดองแดง", "vi": "Nissin Donbei Soba Tempura Gừng Đỏ", "es": "Nissin Donbei Soba con Tempura de Jengibre Rojo"},
  "maruchan-ganbare-jukensei-orenoshio-iriko-yakisoba": {"zh": "Maruchan 加油！考生 我的盐 小鱼干高汤盐味炒面", "ja": "マルちゃん がんばれ！受験生 俺の塩 いりこだし塩焼そば", "th": "มารุจัง Ganbare! Examinees Ore no Shio ยาเกโซบะรสเกลือน้ำซุปอิริโกะ", "vi": "Maruchan Ganbare! Examinees Orenoshio Yakisoba Muối Cá Cơm Khô", "es": "Maruchan Ganbare! Examinees Orenoshio Yakisoba de Sal con Caldo de Anchoa"},
  "myojo-ippei-chan-kansai-okonomiyaki-yakisoba": {"zh": "明星 一平酱 关西风大阪烧酱味炒面", "ja": "明星 一平ちゃん夜店の焼そば 関西風お好み焼ソース味", "th": "เมียวโจ อิปเปจัง ยาเกโซบะ รสซอสโอโคโนมิยากิแบบคันไซ", "vi": "Myojo Ippei-chan Yakisoba Sốt Okonomiyaki Kiểu Kansai", "es": "Myojo Ippei-chan Yakisoba Salsa Okonomiyaki Estilo Kansai"},
  "samyang-buldak-taco-us": {"zh": "三养 火鸡面 塔可味（美国）", "ja": "サンヤン ブルダック タコ味（米国）", "th": "ซัมยาง บูลดัก ทาโก้ (สหรัฐฯ)", "vi": "Samyang Buldak Taco (Mỹ)", "es": "Samyang Buldak Taco (EE. UU.)"},
  "jif-peanut-butter-ramen-us": {"zh": "Jif 花生酱炒面式杯面（美国）", "ja": "Jif ピーナッツバター 炒め麺スタイル・ヌードル（米国）", "th": "Jif บะหมี่สไตล์ผัดเนยถั่ว (สหรัฐฯ)", "vi": "Jif Mì Kiểu Xào Bơ Đậu Phộng (Mỹ)", "es": "Jif Fideos Estilo Salteado con Mantequilla de Cacahuete (EE. UU.)"},
  "jif-pad-thai-ramen-us": {"zh": "Jif 泰式炒河粉味炒面式杯面（美国）", "ja": "Jif パッタイ味 炒め麺スタイル・ヌードル（米国）", "th": "Jif บะหมี่สไตล์ผัดรสผัดไทย (สหรัฐฯ)", "vi": "Jif Mì Kiểu Xào Vị Pad Thái (Mỹ)", "es": "Jif Fideos Estilo Salteado Sabor Pad Thai (EE. UU.)"},
  "yumyum-sooded-scramble-egg-shrimp-dry-th": {"zh": "Yum Yum Sood-Ded 滑蛋虾油干拌面（泰国）", "ja": "ヤムヤム スードデッド スクランブルエッグ・シュリンプファットソース（タイ）", "th": "ยำยำ สูตรเด็ด ไข่ข้นซอสมันกุ้ง แบบแห้ง (ไทย)", "vi": "Yum Yum Sood-Ded Mì Khô Trứng Bác Sốt Mỡ Tôm (Thái Lan)", "es": "Yum Yum Sood-Ded Fideos Secos Huevo Revuelto con Salsa de Grasa de Gamba (Tailandia)"},
  "yumyum-sooded-pork-ribs-bbq-dry-th": {"zh": "Yum Yum Sood-Ded 烤猪肋排烧烤味干拌面（泰国）", "ja": "ヤムヤム スードデッド ポークリブBBQ（タイ）", "th": "ยำยำ สูตรเด็ด ซี่โครงหมูบาร์บีคิว แบบแห้ง (ไทย)", "vi": "Yum Yum Sood-Ded Mì Khô Sườn Heo BBQ (Thái Lan)", "es": "Yum Yum Sood-Ded Fideos Secos Costilla de Cerdo BBQ (Tailandia)"},
}

BRANDS = {
  "Jif": {"zh": "Jif", "ja": "Jif", "th": "Jif", "vi": "Jif", "es": "Jif"},
  "윰윰": {"zh": "养养", "ja": "ヤムヤム", "th": "ยำยำ", "vi": "Yum Yum", "es": "Yum Yum"},
}

# v54 신규 UI 키: 도감 필터 결과 100g당 평균 요약 줄
UI = {
  "listSumCount": {"zh": "当前 {n} 种", "ja": "現在 {n}種", "th": "ขณะนี้ {n} รายการ", "vi": "Hiện có {n} món", "es": "Mostrando {n}"},
  "listSumAvg": {"zh": "每100克平均", "ja": "100gあたり平均", "th": "เฉลี่ยต่อ 100 กรัม", "vi": "Trung bình mỗi 100 g", "es": "Media por 100 g"},
  "listSumBase": {"zh": "基于{n}种100克数据", "ja": "100gデータ{n}種基準", "th": "จากข้อมูลต่อ 100 กรัม {n} รายการ", "vi": "trên {n} món có dữ liệu 100 g", "es": "sobre {n} productos con datos por 100 g"},
}
