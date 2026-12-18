# -*- coding: utf-8 -*-
"""v34 신규 10종을 app.js / i18n.js / supabase/seed.sql 에 동시에 넣고,
기존 5종(신라면 해물&어묵·스낵면 누룽지·맵탱 컵 마늘조개·삼계탕라면·시경픽 육개장칼면)을 보강한다.
값은 2026-12-19 확인분(제조사·판매처 고시, 식약처 식품영양성분DB, 편의점 판매가)만 쓴다.
확인되지 않은 값은 설명에서 빼 NUTRI/가격에서 비운다.
"""
import io, json

WEB = "."

ITEMS = [
  dict(id="nongshim-shin-burger-cup", ko="신라면 햄버거컵", en="Shin Ramyun Burger Cup",
       brand_ko="농심", brand_en="Nongshim", cat="soup", formats=["cup"],
       poster="images/nongshim-shin-burger-cup.jpg", posterFrom="농심 상세페이지 제품컷", tone="#2E7D32",
       taste=dict(heat=3, salt=5, savor=5, nutty=2, sweet=3, body=4, noodle=3, arom=4),
       price=dict(bag=None, cup=1300), released="2025-12-10",
       desc=dict(
         ko="농심이 넷플릭스 애니메이션 '케이팝 데몬 헌터스'에 나오는 라면을 현실로 만든 신라면컵 3종 가운데 조이 버전. 2025년 12월 10일 한정 출시됐다. 체더치즈·토마토·볶음양파·파프리카·치폴레에 훈연 소고기 패티 풍미를 더해 라면과 햄버거를 합친 매콤달콤한 맛을 냈다. 65g 285kcal·나트륨 1,240mg. 편의점 1,300원, 농심몰 1,430원.",
         en="One of three Shin Ramyun cups that Nongshim turned into real products from the Netflix animation KPop Demon Hunters — the Zoey version. A limited run from 10 December 2025. Cheddar, tomato, fried onion, paprika and chipotle with smoked beef-patty flavour give it a sweet-spicy ramen-meets-hamburger taste. 65 g, 285 kcal, 1,240 mg sodium. ₩1,300 at convenience stores, ₩1,430 at Nongshim Mall.",
         zh="农心把奈飞动画《K-Pop：猎魔女团》中出现的拉面变成现实的辛拉面杯3种之一，Zoey（乔伊）版。2025年12月10日限定上市。车达芝士、番茄、炒洋葱、彩椒和奇波雷辣椒加上烟熏牛肉饼风味，做出辛辣微甜的拉面汉堡味。65g、285kcal、钠1,240mg。便利店1,300韩元，农心商城1,430韩元。",
         ja="農心がNetflixアニメ『K-POP：デーモンハンターズ』に出てくるラーメンを現実にした辛ラーメンカップ3種のひとつ、ジョイ版。2025年12月10日に限定発売された。チェダーチーズ、トマト、炒め玉ねぎ、パプリカ、チポトレに燻製ビーフパティの風味を加え、ラーメンとハンバーガーを合わせた甘辛い味に仕上げた。65g・285kcal・ナトリウム1,240mg。コンビニ1,300ウォン、農心モール1,430ウォン。",
         th="หนึ่งในสามถ้วยชินรามยอนที่ 농심ทำออกมาจริงจากอนิเมชัน KPop Demon Hunters บน Netflix — เวอร์ชัน Zoey เปิดตัวแบบจำกัดวันที่ 10 ธันวาคม 2025 ชีสเชดดาร์ มะเขือเทศ หัวหอมผัด พริกหวาน และชิพพ็อตเล่ ผสมกลิ่นเนื้อเบอร์เกอร์รมควัน ให้รสเผ็ดหวานแบบบะหมี่ผสมแฮมเบอร์เกอร์ 65 กรัม 285 กิโลแคลอรี โซเดียม 1,240 มก. ร้านสะดวกซื้อ 1,300 วอน หนองชิมมอลล์ 1,430 วอน",
         vi="Một trong ba cốc Shin Ramyun mà Nongshim biến thành sản phẩm thật từ phim hoạt hình KPop Demon Hunters trên Netflix — phiên bản Zoey. Ra mắt giới hạn ngày 10/12/2025. Phô mai cheddar, cà chua, hành phi, ớt chuông và chipotle cùng hương thịt bò hun khói tạo vị cay ngọt của mì kết hợp hamburger. 65 g, 285 kcal, natri 1.240 mg. Cửa hàng tiện lợi 1.300 won, Nongshim Mall 1.430 won.",
         es="Uno de los tres vasos Shin Ramyun que Nongshim convirtió en producto real a partir de la animación KPop Demon Hunters de Netflix: la versión de Zoey. Edición limitada lanzada el 10 de diciembre de 2025. Queso cheddar, tomate, cebolla frita, pimentón y chipotle con sabor a filete de res ahumado logran un gusto dulce y picante de fideos con hamburguesa. 65 g, 285 kcal, 1.240 mg de sodio. 1.300 wones en tiendas de conveniencia, 1.430 en Nongshim Mall."),
       points=dict(ko=["케이팝 데몬 헌터스 조이 버전 한정판", "체더치즈·치폴레·훈연 소고기 패티 풍미", "65g 285kcal·나트륨 1,240mg, 1,300원"],
                   en=["Limited KPop Demon Hunters Zoey edition", "Cheddar, chipotle and smoked beef patty flavour", "65 g, 285 kcal, 1,240 mg sodium; ₩1,300"]),
       reviews=[("신상헌터", 4, 3, "햄버거 맛이 은근히 진해요. 치즈 향이 먼저 나요.", "The burger flavour is real — cheese comes first."),
                ("케데헌팬", 5, 3, "영화에 나온 그 컵 그대로예요. 조이 캐릭터가 귀여워요.", "It looks just like the cup in the film; Zoey's art is cute."),
                ("라면원리주의", 3, 3, "햄버거라고 하기엔 국물이 밍밍해요. 호기심에 한 번은 먹어볼 만해요.", "As a burger it is thin, but worth one try out of curiosity.")]),
  dict(id="nongshim-shin-spicyqueen-cup", ko="신라면 스파이시퀸컵", en="Shin Ramyun Spicy Queen Cup",
       brand_ko="농심", brand_en="Nongshim", cat="soup", formats=["cup"],
       poster="images/nongshim-shin-spicyqueen-cup.jpg", posterFrom="농심 상세페이지 제품컷", tone="#D32F2F",
       taste=dict(heat=5, salt=5, savor=4, nutty=2, sweet=1, body=4, noodle=3, arom=4),
       price=dict(bag=None, cup=1300), released="2025-12-10",
       desc=dict(
         ko="케이팝 데몬 헌터스 신라면컵 3종 가운데 미라 버전. 2025년 12월 10일 한정 출시됐다. 하늘초·청양고추 등 여러 고추 풍미를 더해 오리지널 신라면컵보다 맵기를 2배 강화했다. 65g 280kcal·나트륨 1,390mg. 편의점 1,300원, 농심몰 1,430원.",
         en="The Mira version of Nongshim's three KPop Demon Hunters Shin Ramyun cups, a limited run from 10 December 2025. Cheoncho, cheongyang chili and other peppers double the heat of the original Shin Ramyun cup. 65 g, 280 kcal, 1,390 mg sodium. ₩1,300 at convenience stores, ₩1,430 at Nongshim Mall.",
         zh="《K-Pop：猎魔女团》辛拉面杯3种中的Mira（米拉）版。2025年12月10日限定上市。加入朝天椒、青阳辣椒等多种辣椒，辣度是原版辛拉面杯的2倍。65g、280kcal、钠1,390mg。便利店1,300韩元，农心商城1,430韩元。",
         ja="『K-POP：デーモンハンターズ』辛ラーメンカップ3種のうちミラ版。2025年12月10日に限定発売された。チョンチョ（空の青唐辛子）やチョンヤン唐辛子など複数の唐辛子風味を加え、通常の辛ラーメンカップの2倍の辛さにした。65g・280kcal・ナトリウム1,390mg。コンビニ1,300ウォン、農心モール1,430ウォン。",
         th="เวอร์ชัน Mira ของชินรามยอนคัพ 3 รสจาก KPop Demon Hunters ของ 농심 เปิดตัวแบบจำกัด 10 ธันวาคม 2025 พริก천초와 청양พริกหลากชนิดเพิ่มความเผ็ดเป็นสองเท่าของชินรามยอนคัพปกติ 65 กรัม 280 กิโลแคลอรี โซเดียม 1,390 มก. ร้านสะดวกซื้อ 1,300 วอน หนองชิมมอลล์ 1,430 วอน",
         vi="Phiên bản Mira trong ba cốc Shin Ramyun KPop Demon Hunters của Nongshim, ra mắt giới hạn ngày 10/12/2025. Ớt thiên thảo, ớt cheongyang và nhiều loại ớt khác nhân đôi độ cay so với Shin Ramyun cup gốc. 65 g, 280 kcal, natri 1.390 mg. Cửa hàng tiện lợi 1.300 won, Nongshim Mall 1.430 won.",
         es="La versión de Mira de los tres vasos Shin Ramyun de KPop Demon Hunters de Nongshim, edición limitada del 10 de diciembre de 2025. Chiles cheoncho, cheongyang y otros duplican el picante del Shin Ramyun cup original. 65 g, 280 kcal, 1.390 mg de sodio. 1.300 wones en tiendas de conveniencia, 1.430 en Nongshim Mall."),
       points=dict(ko=["케이팝 데몬 헌터스 미라 버전 한정판", "하늘초·청양고추로 맵기를 2배 강화", "65g 280kcal·나트륨 1,390mg, 1,300원"],
                   en=["Limited KPop Demon Hunters Mira edition", "Cheoncho and cheongyang chili double the heat", "65 g, 280 kcal, 1,390 mg sodium; ₩1,300"]),
       reviews=[("맵부심", 5, 5, "신라면컵보다 확실히 매워요. 하늘초 향이 좋아요.", "Clearly hotter than the Shin cup; the cheoncho aroma is nice."),
                ("케데헌팬", 4, 4, "미라 캐릭터 패키지가 예뻐요. 맵기는 정말 세요.", "Mira's packaging is lovely — and the heat is strong."),
                ("맵찔이", 2, 5, "스프를 반만 넣어도 매워요. 기본 국물은 신라면 그대로예요.", "Even half the powder is hot; the base is pure Shin.")]),
  dict(id="samyang-maptaeng-cheongyang-small", ko="맵탱 청양고추대파라면 소컵", en="Maeptang Cheongyang Chili & Scallion Small Cup",
       brand_ko="삼양", brand_en="Samyang", cat="soup", formats=["cup"],
       poster="images/samyang-maptaeng-cheongyang-small.jpg", posterFrom="컬리 제품컷", tone="#F47B20",
       taste=dict(heat=4, salt=4, savor=4, nutty=2, sweet=1, body=4, noodle=3, arom=4),
       price=dict(bag=None, cup=1300), released=None,
       desc=dict(
         ko="맵탱 청양고추대파라면을 65g 소컵에 담은 제품. 청양고추의 매운맛과 대파 향이 어우러진 국물 라면이다. 65g 275kcal·나트륨 1,190mg. 편의점 1,300원, 컬리 1,300원.",
         en="Maeptaeng's cheongyang chili and scallion soup noodle in a 65 g small cup: the chili heat meets scallion aroma in a clear broth. 65 g, 275 kcal, 1,190 mg sodium. ₩1,300 at convenience stores and Kurly.",
         zh="把青阳辣椒大葱拉面装进65g小杯的版本。青阳辣椒的辣味与大葱香气融合的汤面。65g、275kcal、钠1,190mg。便利店1,300韩元，Kurly 1,300韩元。",
         ja="メプテン青陽唐辛子ネギラーメンを65gの小カップにした商品。青陽唐辛子の辛さとネギの香りが合わさったスープ麺。65g・275kcal・ナトリウム1,190mg。コンビニ1,300ウォン、Kurly 1,300ウォン。",
         th="เมพแทงบะหมี่รสพริก청양ต้นหอมในถ้วยเล็ก 65 กรัม ความเผ็ดของพริก청양ผสานกับกลิ่นต้นหอมในน้ำซุป 65 กรัม 275 กิโลแคลอรี โซเดียม 1,190 มก. ร้านสะดวกซื้อ 1,300 วอน และ Kurly 1,300 วอน",
         vi="Maeptaeng vị ớt cheongyang hành lá trong cốc nhỏ 65 g: vị cay của ớt cheongyang hòa cùng hương hành lá trong nước dùng. 65 g, 275 kcal, natri 1.190 mg. Cửa hàng tiện lợi 1.300 won, Kurly 1.300 won.",
         es="El fideo de caldo de Maeptaeng con chile cheongyang y cebolleta en un vaso pequeño de 65 g: el picante del chile y el aroma de cebolleta en un caldo claro. 65 g, 275 kcal, 1.190 mg de sodio. 1.300 wones en tiendas de conveniencia y Kurly."),
       points=dict(ko=["청양고추의 매운맛과 대파 향", "110g 큰컵을 65g 소컵으로", "65g 275kcal·나트륨 1,190mg, 1,300원"],
                   en=["Cheongyang chili heat with scallion aroma", "The 110 g cup in a 65 g small size", "65 g, 275 kcal, 1,190 mg sodium; ₩1,300"]),
       reviews=[("대파러버", 4, 4, "국물이 깔끔하면서 매워요. 양은 작아요.", "Clear broth with real heat; the portion is small."),
                ("맵찔이", 3, 4, "작은컵이라 부담 없어요. 청양고추는 은근해요.", "Easy small cup; the cheongyang creeps up."),
                ("편의점탐험", 4, 4, "1,300원이면 간식으로 딱 좋아요.", "At ₩1,300 it is a neat snack.")]),
  dict(id="harim-dokushima-ramen", ko="도쿠시마 라면", en="Tokushima Ramen",
       brand_ko="하림", brand_en="Harim", cat="soup", formats=["cup"],
       poster="images/harim-dokushima-ramen.jpg", posterFrom="세븐일레븐 제품 사진", tone="#1B5E9E",
       taste=dict(heat=2, salt=5, savor=5, nutty=2, sweet=2, body=5, noodle=3, arom=3),
       price=dict(bag=None, cup=2200), released="2025-05-28",
       desc=dict(
         ko="세븐일레븐이 이스타항공·하림과 손잡고 일본 도쿠시마 라멘을 한국식 컵라면으로 재해석해 2025년 5월 28일 내놓은 세븐일레븐 단독 제품. 간장 베이스 소유 라멘에 돼지뼈 육수를 더한 진한 국물에 계란 블록을 넣었고, 도쿠시마 특산품인 청귤 소스를 별첨해 감칠맛을 올린다. 111g 475kcal·나트륨 1,710mg. 2,200원.",
         en="A 7-Eleven exclusive released on 28 May 2025, made with Eastar Jet and Harim: Japanese Tokushima ramen rebuilt as a Korean cup noodle. Soy-based shoyu ramen meets pork-bone broth, with an egg block and a separate sudachi (green citrus) sachet — a Tokushima speciality — to lift the umami. 111 g, 475 kcal, 1,710 mg sodium. ₩2,200.",
         zh="7-ELEVEN与易斯达航空、Harim合作，把日本德岛拉面重新做成韩式杯面，于2025年5月28日推出，为7-ELEVEN独家商品。酱油底汤加猪骨浓汤，放入蛋粒，并另附德岛特产青橘酱提鲜。111g、475kcal、钠1,710mg。2,200韩元。",
         ja="セブンイレブンがイースター航空・ハリムと手を組み、日本の徳島ラーメンを韓国式カップ麺に仕立てて2025年5月28日に出したセブンイレブン限定商品。醤油ベースの豚骨スープに卵ブロックを入れ、徳島名物のすだちソースを別添して旨みを添える。111g・475kcal・ナトリウム1,710mg。2,200ウォン。",
         th="สินค้าเฉพาะเซเว่นอีเลฟเว่น เปิดตัว 28 พฤษภาคม 2025 ร่วมกับ Eastar Jet และ Harim นำราเมนโทกูชิมะของญี่ปุ่นมาทำเป็นบะหมี่ถ้วยเกาหลี น้ำซุปโชยุผสมน้ำซุปกระดูกหมู ใส่ก้อนไข่ และซองน้ำส้มซูดาจิ (청귤) พร้อมแยกต่างหากซึ่งเป็นของขึ้นชื่อโทกูชิมะ 111 กรัม 475 กิโลแคลอรี โซเดียม 1,710 มก. 2,200 วอน",
         vi="Sản phẩm độc quyền của 7-Eleven ra ngày 28/5/2025, hợp tác với Eastar Jet và Harim: ramen Tokushima của Nhật được làm lại thành mì cốc kiểu Hàn. Nước dùng shoyu gốc đậu nành kết hợp nước xương heo, có khối trứng và gói nước tắc xanh (sudachi) riêng — đặc sản Tokushima — để tăng vị umami. 111 g, 475 kcal, natri 1.710 mg. 2.200 won.",
         es="Exclusivo de 7-Eleven lanzado el 28 de mayo de 2025 con Eastar Jet y Harim: el ramen de Tokushima (Japón) rehecho como vaso coreano. Caldo shoyu de soja con caldo de hueso de cerdo, bloque de huevo y un sobre aparte de sudachi (cítrico verde), especialidad de Tokushima, que realza el umami. 111 g, 475 kcal, 1.710 mg de sodio. 2.200 wones."),
       points=dict(ko=["간장 소유 라멘과 돈코츠의 진한 국물", "도쿠시마 특산 청귤 소스 별첨", "111g 475kcal·나트륨 1,710mg, 2,200원"],
                   en=["Shoyu ramen plus rich tonkotsu broth", "A separate sudachi citrus sachet from Tokushima", "111 g, 475 kcal, 1,710 mg sodium; ₩2,200"]),
       reviews=[("일본여행러", 5, 2, "도쿠시마에서 먹어본 맛이 나요. 청귤 소스가 포인트예요.", "Tastes like the bowl I had in Tokushima; the sudachi is the touch."),
                ("국물파", 4, 2, "국물이 진하고 계란이 고소해요.", "Deep broth and a savoury egg block."),
                ("가성비헌터", 3, 2, "2,200원이면 살 만하지만 면은 조금 퍼져요.", "Fair at ₩2,200, though the noodle softens fast.")]),
  dict(id="maruchan-mochi-udon", ko="마루짱 치카라 모찌 우동", en="Maruchan Chikara Mochi Udon",
       brand_ko="마루짱", brand_en="Maruchan", cat="soup", formats=["cup"],
       poster="images/maruchan-mochi-udon.jpg", posterFrom="판매처 제품컷", tone="#D71920",
       taste=dict(heat=1, salt=4, savor=4, nutty=2, sweet=2, body=4, noodle=4, arom=2),
       price=dict(bag=None, cup=3500), released="2025-09-30",
       desc=dict(
         ko="세븐일레븐이 일본 현지 인기 상품을 직소싱해 2025년 9월 30일 들여온 일본 마루짱(동양수산) 컵우동. 뜨거운 물을 부으면 큼직한 모찌가 쫀득하게 늘어나는 것이 특징이다. 109g 424kcal·나트륨 1,850mg. 세븐일레븐 3,500원.",
         en="Japanese Maruchan (Toyo Suisan) cup udon that 7-Eleven import-sourced and brought in on 30 September 2025. Add hot water and a big piece of mochi turns soft and stretchy. 109 g, 424 kcal, 1,850 mg sodium. ₩3,500 at 7-Eleven.",
         zh="7-ELEVEN直接引进日本当地人气商品，于2025年9月30日上架的日本丸酱（东洋水产）杯乌冬。倒入热水后大块麻糬变得软糯拉丝。109g、424kcal、钠1,850mg。7-ELEVEN 3,500韩元。",
         ja="セブンイレブンが日本現地の人気商品を直輸入し、2025年9月30日に導入した日本のマルちゃん（東洋水産）カップうどん。お湯を注ぐと大きなお餅がとろけて伸びる。109g・424kcal・ナトリウム1,850mg。セブンイレブン3,500ウォン。",
         th="มารุจัง (Toyo Suisan) อูด้งถ้วยญี่ปุ่นที่เซเว่นอีเลฟเว่นนำเข้าโดยตรงและวางขาย 30 กันยายน 2025 ใส่น้ำร้อนแล้วโมจิชิ้นโตจะนุ่มหนึบยืด 109 กรัม 424 กิโลแคลอรี โซเดียม 1,850 มก. เซเว่นอีเลฟเว่น 3,500 วอน",
         vi="Udon cốc Maruchan (Toyo Suisan) Nhật Bản do 7-Eleven nhập khẩu trực tiếp, lên kệ ngày 30/9/2025. Rót nước sôi vào, miếng mochi lớn mềm dẻo kéo sợi. 109 g, 424 kcal, natri 1.850 mg. 7-Eleven 3.500 won.",
         es="Udon en vaso Maruchan (Toyo Suisan) de Japón, importado directamente por 7-Eleven y puesto a la venta el 30 de septiembre de 2025. Al añadir agua caliente, un trozo grande de mochi se vuelve blando y elástico. 109 g, 424 kcal, 1.850 mg de sodio. 3.500 wones en 7-Eleven."),
       points=dict(ko=["뜨거운 물에 쫀득하게 늘어나는 큼직한 모찌", "일본 현지 인기 컵우동 직소싱", "109g 424kcal·나트륨 1,850mg, 3,500원"],
                   en=["A big piece of mochi that stretches in hot water", "Import-sourced Japanese convenience-store favourite", "109 g, 424 kcal, 1,850 mg sodium; ₩3,500"]),
       reviews=[("일본편의점러", 5, 1, "일본 세븐에서 먹던 그 맛이에요. 모찌가 진짜 큼직해요.", "Tastes just like the one at 7-Eleven Japan — the mochi is huge."),
                ("우동러버", 4, 1, "국물이 짭짤하고 모찌가 쫄깃해요.", "Salty broth and chewy mochi."),
                ("가성비헌터", 3, 1, "3,500원은 좀 비싸요. 모찌 값이겠죠.", "₩3,500 is pricey — you are paying for the mochi.")]),
  dict(id="doll-chomyeonwang-chili", ko="돌 초면왕 칠리소스맛", en="DOLL Chomyeonwang Chili Sauce",
       brand_ko="돌", brand_en="DOLL", cat="stir", formats=["cup"],
       poster="images/doll-chomyeonwang-chili.jpg", posterFrom="판매처 제품컷", tone="#C62828",
       taste=dict(heat=4, salt=4, savor=4, nutty=2, sweet=2, body=3, noodle=3, arom=3),
       price=dict(bag=None, cup=2500), released="2026-05",
       desc=dict(
         ko="세븐일레븐이 홍콩 컵라면 1위 브랜드 '돌(DOLL)'의 볶음면 '초면왕'을 2026년 5월 국내에 처음 단독 출시한 수입 컵라면. 칠리소스맛은 매콤한 칠리 소스에 볶음면을 비벼 먹는 제품이다. 120g 485kcal. 세븐일레븐 2,500원.",
         en="An imported cup noodle: 7-Eleven brought Hong Kong's top cup-noodle brand DOLL and its stir-fried Chomyeonwang to Korea for the first time in May 2026. The chili-sauce version tosses fried noodles in a hot chili sauce. 120 g, 485 kcal. ₩2,500 at 7-Eleven.",
         zh="7-ELEVEN于2026年5月首次在韩国独家引进香港杯面第一品牌“DOLL（돌）”的炒面“炒面王”。辣椒酱味是拌着香辣辣椒酱吃的炒面。120g、485kcal。7-ELEVEN 2,500韩元。",
         ja="セブンイレブンが香港のカップ麺1位ブランド「DOLL（ドル）」の炒め麺「炒面王」を2026年5月に韓国へ初上陸させた輸入カップ麺。チリソース味は辛いチリソースで炒め麺を和えて食べる。120g・485kcal。セブンイレブン2,500ウォン。",
         th="บะหมี่ถ้วยนำเข้า: เซเว่นอีเลฟเว่นนำแบรนด์บะหมี่ถ้วยอันดับหนึ่งของฮ่องกง DOLL และบะหมี่ผัด Chomyeonwang เข้ามาเกาหลีครั้งแรกเมื่อพฤษภาคม 2026 รสซอสชิลีคลุกบะหมี่ผัดกับซอสชิลีเผ็ด 120 กรัม 485 กิโลแคลอรี เซเว่นอีเลฟเว่น 2,500 วอน",
         vi="Mì cốc nhập khẩu: tháng 5/2026, 7-Eleven lần đầu đưa thương hiệu mì cốc số 1 Hồng Kông DOLL và món mì xào Chomyeonwang về Hàn Quốc. Vị sốt ớt trộn mì xào với sốt ớt cay. 120 g, 485 kcal. 7-Eleven 2.500 won.",
         es="Vaso de fideos importado: en mayo de 2026, 7-Eleven trajo por primera vez a Corea la marca DOLL, líder en vasos de fideos de Hong Kong, y su Chomyeonwang salteado. La versión con salsa de chile mezcla fideos fritos con una salsa picante. 120 g, 485 kcal. 2.500 wones en 7-Eleven."),
       points=dict(ko=["홍콩 컵라면 1위 브랜드 돌(DOLL) 직수입", "매콤한 칠리 소스 볶음면", "120g 485kcal, 2,500원"],
                   en=["Direct import of Hong Kong's top cup-noodle brand DOLL", "Stir-fried noodles in hot chili sauce", "120 g, 485 kcal; ₩2,500"]),
       reviews=[("홍콩여행러", 5, 4, "홍콩에서 먹어본 맛 그대로예요. 칠리 소스가 매콤해요.", "Just like the one in Hong Kong; the chili sauce kicks."),
                ("볶음면팬", 4, 4, "면이 쫄깃하고 짭짤해요. 양은 적편이에요.", "Chewy, savoury noodles; the portion runs small."),
                ("가성비헌터", 3, 4, "2,500원 1+1이면 괜찮은데 정가는 조금 비싸요.", "Fine on 1+1 at ₩2,500; full price is a bit steep.")]),
  dict(id="doll-chomyeonwang-oyster", ko="돌 초면왕 해산물 굴소스맛", en="DOLL Chomyeonwang Seafood Oyster Sauce",
       brand_ko="돌", brand_en="DOLL", cat="stir", formats=["cup"],
       poster="images/doll-chomyeonwang-oyster.jpg", posterFrom="판매처 제품컷", tone="#1565C0",
       taste=dict(heat=2, salt=5, savor=5, nutty=2, sweet=2, body=3, noodle=3, arom=3),
       price=dict(bag=None, cup=2500), released="2026-05",
       desc=dict(
         ko="홍콩 '돌(DOLL)' 초면왕 2종 가운데 해산물 굴소스맛. 2026년 5월 세븐일레븐에서 단독으로 처음 선보인 볶음면 컵라면이다. 120g 505kcal. 세븐일레븐 2,500원.",
         en="The seafood oyster-sauce version of Hong Kong DOLL's Chomyeonwang, one of two flavours that 7-Eleven brought in exclusively in May 2026. A stir-fried cup noodle. 120 g, 505 kcal. ₩2,500 at 7-Eleven.",
         zh="香港“DOLL（돌）”炒面王2种中的海鲜蚝油味。2026年5月由7-ELEVEN独家首次推出的炒面杯面。120g、505kcal。7-ELEVEN 2,500韩元。",
         ja="香港「DOLL（ドル）」炒面王2種のうち海鮮オイスターソース味。2026年5月にセブンイレブンで独占初登場した炒め麺カップ麺。120g・505kcal。セブンイレブン2,500ウォン。",
         th="รสซีฟู้ดน้ำมันหอยของ Chomyeonwang แบรนด์ DOLL ฮ่องกง หนึ่งในสองรสที่เซเว่นอีเลฟเว่นนำเข้ามาแบบเอ็กซ์คลูซีฟครั้งแรกพฤษภาคม 2026 เป็นบะหมี่ถ้วยแบบผัด 120 กรัม 505 กิโลแคลอรี เซเว่นอีเลฟเว่น 2,500 วอน",
         vi="Vị hải sản sốt dầu hào của Chomyeonwang thuộc thương hiệu DOLL Hồng Kông, một trong hai vị 7-Eleven nhập độc quyền lần đầu tháng 5/2026. Mì cốc xào. 120 g, 505 kcal. 7-Eleven 2.500 won.",
         es="La versión de marisco con salsa de ostras del Chomyeonwang de DOLL (Hong Kong), uno de los dos sabores que 7-Eleven trajo en exclusiva en mayo de 2026. Vaso de fideos salteados. 120 g, 505 kcal. 2.500 wones en 7-Eleven."),
       points=dict(ko=["홍콩 컵라면 1위 브랜드 돌(DOLL) 직수입", "해산물과 굴소스의 짭짤한 볶음면", "120g 505kcal, 2,500원"],
                   en=["Direct import of Hong Kong's top cup-noodle brand DOLL", "Savoury stir-fried noodles with seafood and oyster sauce", "120 g, 505 kcal; ₩2,500"]),
       reviews=[("홍콩여행러", 5, 2, "굴소스 향이 진해요. 해산물 볶음면 느낌이에요.", "Strong oyster sauce — tastes like a seafood stir-fry."),
                ("볶음면팬", 4, 2, "칠리맛보다 덜 맵고 짭짤해요. 호불호 없어요.", "Milder than the chili and savoury — easy for anyone."),
                ("가성비헌터", 3, 2, "양이 적어서 한 끼로는 부족해요.", "Too small to be a full meal.")]),
  dict(id="mijungdang-vietnam-rice-noodle", ko="미정당 베트남쌀국수", en="Mijungdang Vietnamese Rice Noodle",
       brand_ko="미정당", brand_en="Mijungdang", cat="soup", formats=["cup"],
       poster="images/mijungdang-vietnam-rice-noodle.jpg", posterFrom="CU 상품 이미지", tone="#6B8E23",
       taste=dict(heat=1, salt=4, savor=4, nutty=2, sweet=1, body=3, noodle=4, arom=2),
       price=dict(bag=None, cup=4900), released="2026-10-12",
       desc=dict(
         ko="CU가 미정당과 함께 2026년 10월 선보인 냉장 베트남 쌀국수. 고기와 대파 토핑, 소스를 함께 담았고 쌀국수 92%의 쌀국수면을 썼다. 231g 355kcal·단백질 13g. CU 4,900원.",
         en="A chilled Vietnamese rice-noodle bowl that CU launched with Mijungdang in October 2026. Meat and scallion toppings and sauce come with rice noodles made of 92% rice. 231 g, 355 kcal, 13 g protein. ₩4,900 at CU.",
         zh="CU与미정당于2026年10月推出的冷藏越南米线。内含肉片、大葱配料和酱汁，米线面含92%大米。231g、355kcal、蛋白质13g。CU 4,900韩元。",
         ja="CUがミジョンダンと2026年10月に発売した冷蔵ベトナムライスヌードル。肉とネギのトッピング、ソースが付き、ライスヌードル92%の麺を使う。231g・355kcal・たんぱく質13g。CU 4,900ウォン。",
         th="ก๋วยเตี๋ยวข้าวเวียดนามแช่เย็นที่ CU เปิดตัวกับ Mijungdang ตุลาคม 2026 มาพร้อมเนื้อวัวและต้นหอม และเส้นข้าว 92% 231 กรัม 355 กิโลแคลอรี โปรตีน 13 กรัม CU 4,900 วอน",
         vi="Bún gạo Việt Nam bảo quản lạnh do CU ra mắt cùng Mijungdang tháng 10/2026. Kèm thịt, hành lá và nước sốt, sợi bún làm từ 92% gạo. 231 g, 355 kcal, protein 13 g. CU 4.900 won.",
         es="Fideos de arroz vietnamitas refrigerados que CU lanzó con Mijungdang en octubre de 2026. Incluye carne, cebolleta y salsa, con fideos de arroz al 92 %. 231 g, 355 kcal, 13 g de proteína. 4.900 wones en CU."),
       points=dict(ko=["쌀국수 92%의 쫄깃한 면", "고기·대파 토핑과 소스가 함께", "231g 355kcal·단백질 13g, 4,900원"],
                   en=["Chewy noodles made of 92% rice", "Meat and scallion toppings plus sauce", "231 g, 355 kcal, 13 g protein; ₩4,900"]),
       reviews=[("베트남러버", 4, 1, "국물이 담백해요. 고기 양이 넉넉해요.", "Clean broth and a generous amount of meat."),
                ("쌀국수러버", 4, 1, "편의점 쌀국수 중에서 면이 진짜 쌀국수예요.", "Among convenience-store rice noodles, this one is the real deal."),
                ("가성비헌터", 3, 1, "4,900원이라 매일은 부담돼요. 맛은 괜찮아요.", "At ₩4,900 it is not an everyday buy, but it tastes good.")]),
  dict(id="samlip-haimyeon-chongqing-malatang", ko="삼립 하이면 충칭식 마라탕면", en="Samlip Haimyeon Chongqing Malatang Noodles",
       brand_ko="삼립", brand_en="SAMLIP", cat="soup", formats=["cup"],
       poster="images/samlip-haimyeon-chongqing-malatang.jpg", posterFrom="판매처 제품컷", tone="#B71C1C",
       taste=dict(heat=4, salt=4, savor=5, nutty=3, sweet=1, body=4, noodle=4, arom=4),
       price=dict(bag=None, cup=8500), released="2026-10-31",
       desc=dict(
         ko="삼립 하이면의 충칭식 마라탕면 2인분(446g). 냉장 숙면으로, CU가 2026년 10월 31일 공식 신상품 목록에 올렸고 8,500원에 판다. 롯데마트에서는 446g 6,980원.",
         en="Samlip Haimyeon Chongqing-style malatang noodles for two (446 g). A chilled fresh noodle; CU listed it among its new products on 31 October 2026 at ₩8,500. Lotte Mart sells the 446 g pack for ₩6,980.",
         zh="三立Haimyeon重庆式麻辣烫面2人份（446g）。冷藏熟面，CU于2026年10月31日列入官方新品，售价8,500韩元。乐天玛特446g售6,980韩元。",
         ja="サムリップ・ハイミョンの重慶式マーラータン麺2人前（446g）。冷蔵熟麺で、CUが2026年10月31日に公式新商品に掲載し8,500ウォンで販売。ロッテマートでは446g 6,980ウォン。",
         th="บะหมี่หม่าล่าทังสไตล์ฉงชิ่งของ Samlip Haimyeon สำหรับ 2 คน (446 กรัม) เป็นเส้นสดแช่เย็น CU ขึ้นทะเบียนสินค้าใหม่ทางการวันที่ 31 ตุลาคม 2026 ราคา 8,500 วอน โลตั้มาร์ท 446 กรัม 6,980 วอน",
         vi="Mì malatang kiểu Trùng Khánh Haimyeon của Samlip cho 2 người (446 g). Mì tươi bảo quản lạnh; CU đưa vào danh sách hàng mới ngày 31/10/2026, giá 8.500 won. Lotte Mart bán gói 446 g giá 6.980 won.",
         es="Fideos malatang estilo Chongqing de Samlip Haimyeon para dos (446 g). Fideos frescos refrigerados; CU lo incluyó entre sus novedades el 31 de octubre de 2026 a 8.500 wones. Lotte Mart vende el paquete de 446 g por 6.980 wones."),
       points=dict(ko=["삼립 하이면의 충칭식 마라탕면 2인분", "냉장 숙면 446g", "CU 8,500원, 롯데마트 6,980원"],
                   en=["Samlip Haimyeon Chongqing malatang for two", "446 g chilled fresh noodles", "₩8,500 at CU, ₩6,980 at Lotte Mart"]),
       reviews=[("마라러버", 4, 4, "마라 향이 진해요. 2인분이라 양도 넉넉해요.", "Deep mala aroma, and two servings is a lot of food."),
                ("냉장면팬", 4, 3, "면이 쫄깃해요. 국물 내기가 조금 번거로워요.", "Chewy noodles; making the broth takes a bit of effort."),
                ("가성비헌터", 3, 4, "CU보다 롯데마트가 싸요. 2인분이면 그럴 만해요.", "Cheaper at Lotte Mart; fair for two servings.")]),
  dict(id="bobae-banjeom-jjamppong-eomuk-cup", ko="보배반점 짬뽕어묵탕컵", en="Bobae Banjeom Jjamppong Fishcake Soup Cup",
       brand_ko="보배반점", brand_en="Bobae Banjeom", cat="soup", formats=["cup"],
       poster="images/bobae-banjeom-jjamppong-eomuk-cup.jpg", posterFrom="판매처 제품컷", tone="#C62828",
       taste=dict(heat=3, salt=5, savor=5, nutty=2, sweet=1, body=4, noodle=2, arom=4),
       price=dict(bag=None, cup=5000), released="2026-03-06",
       desc=dict(
         ko="중식 프랜차이즈 보배반점이 CU와 협업해 2026년 3월 6일 선보인 짬뽕어묵탕. 깊고 진한 짬뽕 국물에 큼직한 어묵을 담았고, 전자레인지로만 조리한다. 329g. CU 5,000원.",
         en="Jjamppong fishcake soup made by Chinese restaurant chain Bobae Banjeom with CU, launched on 6 March 2026. A deep, rich jjamppong broth with big pieces of fishcake, cooked only in the microwave. 329 g. ₩5,000 at CU.",
         zh="中餐连锁“보배반점”与CU合作于2026年3月6日推出的炒码面鱼糕汤。浓郁深厚的炒码面汤配大块鱼糕，只能用微波炉加热。329g。CU 5,000韩元。",
         ja="中華料理チェーンのボベバンジョムがCUと組んで2026年3月6日に出したチャンポンおでん。深いチャンポンスープに大きなかまぼこを入れ、電子レンジだけで調理する。329g。CU 5,000ウォン。",
         th="ซุปจัมปงลูกชิ้นปลาของเครือร้านจีน Bobae Banjeom ร่วมกับ CU เปิดตัว 6 มีนาคม 2026 น้ำซุปจัมปงเข้มข้นพร้อมลูกชิ้นปลาชิ้นใหญ่ ปรุงด้วยไมโครเวฟเท่านั้น 329 กรัม CU 5,000 วอน",
         vi="Súp jjamppong chả cá của chuỗi nhà hàng Trung Hoa Bobae Banjeom hợp tác với CU, ra mắt 6/3/2026. Nước dùng jjamppong đậm đà với chả cá miếng lớn, chỉ nấu bằng lò vi sóng. 329 g. CU 5.000 won.",
         es="Sopa jjamppong con pastel de pescado de la cadena china Bobae Banjeom en colaboración con CU, lanzada el 6 de marzo de 2026. Caldo jjamppong profundo con trozos grandes de pastel de pescado; solo se cocina en microondas. 329 g. 5.000 wones en CU."),
       points=dict(ko=["보배반점 짬뽕 노하우를 담은 진한 국물", "큼직한 어묵을 넉넉하게", "전자레인지 조리, 329g, 5,000원"],
                   en=["Deep jjamppong broth from restaurant chain Bobae Banjeom", "Generous big pieces of fishcake", "Microwave only; 329 g, ₩5,000"]),
       reviews=[("짬뽕러버", 4, 3, "국물이 진짜 짬뽕 같아요. 어묵이 큼직해요.", "The broth really tastes of jjamppong, and the fishcakes are big."),
                ("전자레인지파", 4, 3, "전자레인지로만 되니까 편해요. 양이 많아요.", "Microwave only makes it easy, and it is a big portion."),
                ("가성비헌터", 3, 3, "5,000원이라 자주는 부담돼요. 어묵은 많아요.", "₩5,000 is a lot for often, but the fishcakes are plentiful.")]),
]

NAMES = {
  "nongshim-shin-burger-cup": ("农心 辛拉面 汉堡杯（Zoey版）", "農心 辛ラーメン ハンバーガーカップ（ジョイ版）", "นงชิม ชินราเมยอน แฮมเบอร์เกอร์คัพ (Zoey)", "Shin Ramyun Burger Cup (Zoey) Nongshim", "Shin Ramyun Burger Cup (Zoey) Nongshim"),
  "nongshim-shin-spicyqueen-cup": ("农心 辛拉面 辣妹杯（Mira版）", "農心 辛ラーメン スパイシークイーンカップ（ミラ版）", "นงชิม ชินราเมยอน สไปซีควีนคัพ (Mira)", "Shin Ramyun Spicy Queen Cup (Mira) Nongshim", "Shin Ramyun Spicy Queen Cup (Mira) Nongshim"),
  "samyang-maptaeng-cheongyang-small": ("三养 辣汤 青阳辣椒大葱 小杯", "サムヤン メプテン 青陽唐辛子ネギ 小カップ", "ซัมยาง แมพแทง พริก청양ต้นหอม ถ้วยเล็ก", "Maeptaeng ớt cheongyang hành lá cốc nhỏ Samyang", "Maeptaeng chile cheongyang cebolleta vaso pequeño Samyang"),
  "harim-dokushima-ramen": ("Harim 德岛拉面", "ハリム 徳島ラーメン", "Harim ราเมนโทกูชิมะ", "Ramen Tokushima Harim", "Ramen Tokushima Harim"),
  "maruchan-mochi-udon": ("丸酱 力麻糬乌冬", "マルちゃん 力もちうどん", "มารุจัง ชิคาระโมจิอูด้ง", "Maruchan udon mochi Chikara", "Maruchan udon mochi Chikara"),
  "doll-chomyeonwang-chili": ("DOLL 炒面王 辣椒酱味", "DOLL 炒面王 チリソース味", "DOLL Chomyeonwang ซอสชิลี", "DOLL Chomyeonwang sốt ớt", "DOLL Chomyeonwang salsa de chile"),
  "doll-chomyeonwang-oyster": ("DOLL 炒面王 海鲜蚝油味", "DOLL 炒面王 海鮮オイスターソース味", "DOLL Chomyeonwang ซีฟู้ดน้ำมันหอย", "DOLL Chomyeonwang hải sản sốt dầu hào", "DOLL Chomyeonwang marisco salsa de ostras"),
  "mijungdang-vietnam-rice-noodle": ("米情堂 越南米线", "ミジョンダン ベトナムライスヌードル", "Mijungdang ก๋วยเตี๋ยวข้าวเวียดนาม", "Bún gạo Việt Nam Mijungdang", "Fideos de arroz Vietnam Mijungdang"),
  "samlip-haimyeon-chongqing-malatang": ("三立 Haimyeon 重庆式麻辣烫面", "サムリップ ハイミョン 重慶式マーラータン麺", "Samlip Haimyeon บะหมี่หม่าล่าทังสไตล์ฉงชิ่ง", "Malatang Trùng Khánh Haimyeon Samlip", "Malatang Chongqing Haimyeon Samlip"),
  "bobae-banjeom-jjamppong-eomuk-cup": ("宝贝饭店 炒码面鱼糕汤杯", "ボベバンジョム チャンポンおでんカップ", "Bobae Banjeom ซุปจัมปงลูกชิ้นปลาถ้วย", "Cốc súp jjamppong chả cá Bobae Banjeom", "Vaso sopa jjamppong de pastel de pescado Bobae Banjeom"),
}

BRANDS = {
  "마루짱": ("Maruchan", "マルちゃん", "มารุจัง", "Maruchan", "Maruchan"),
  "돌": ("DOLL", "DOLL", "DOLL", "DOLL", "DOLL"),
  "미정당": ("Mijungdang", "ミジョンダン", "Mijungdang", "Mijungdang", "Mijungdang"),
  "보배반점": ("Bobae Banjeom", "ボベバンジョム", "Bobae Banjeom", "Bobae Banjeom", "Bobae Banjeom"),
}

UI = {
  "pkValue": ("性价比（1,500韩元以下）", "コスパ（1,500ウォン以下）", "คุ้มค่า (ไม่เกิน 1,500 วอน)", "Đáng tiền (≤ 1.500 won)", "Buena relación (≤ 1.500 wones)"),
  "pkLight": ("低卡（400kcal以下）", "低カロリー（400kcal以下）", "แคลอรีต่ำ (ไม่เกิน 400 kcal)", "Ít calo (≤ 400 kcal)", "Baja en calorías (≤ 400 kcal)"),
  "stampTitle": ("制造商集章", "メーカー制覇スタンプ", "สะสมตราผู้ผลิต", "Bộ tem hãng sản xuất", "Sellos por fabricante"),
  "stampSummary": ("{done}/{total}家已通关", "{done}/{total}社 制覇", "ครบ {done}/{total} ราย", "Hoàn thành {done}/{total} hãng", "{done}/{total} completados"),
  "stampHint": ("勾选“吃过”就会积累各制造商的印章", "「食べた」にチェックするとメーカー別のスタンプがたまります", "กดเครื่องหมายเคยกิน (✓) แล้วตราของแต่ละผู้ผลิตจะค่อย ๆ เต็ม", "Đánh dấu đã ăn (✓) để tích tem từng hãng", "Marca «Ya lo probé» (✓) para llenar los sellos de cada fabricante"),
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


def q(s): return "$rm$%s$rm$" % s

def seed_item(it, sort_no):
    taste = "{" + ", ".join('"%s": %d' % (k, it["taste"][k]) for k in ["heat", "salt", "savor", "nutty", "sweet", "body", "noodle", "arom"]) + "}"
    price = '{"bag": %s, "cup": %s}' % (json.dumps(it["price"]["bag"]), json.dumps(it["price"]["cup"]))
    pts = json.dumps({"ko": it["points"]["ko"], "en": it["points"]["en"]}, ensure_ascii=False)
    revs = [{"u": u, "s": s, "sp": sp, "t": {"ko": ko, "en": en}} for u, s, sp, ko, en in it["reviews"]]
    rel = q(it["released"]) if it["released"] else "null"
    poster = q(it["poster"]) if it["poster"] else q("")
    pfrom = q(it["posterFrom"] or "")
    return ("insert into public.ramen_items (id,name_ko,name_en,brand_ko,brand_en,cat,formats,poster_url,poster_from,poster_fit,tone,taste,price,desc_ko,desc_en,points,reviews_seed,released_at,source,sort_no) values ("
            "%s, %s, %s, %s, %s, %s, '{%s}', %s, %s, null, %s, %s::jsonb, %s::jsonb, %s, %s, %s::jsonb, %s::jsonb, %s, 'seed', %d)\n  on conflict (id) do nothing;") % (
        q(it["id"]), q(it["ko"]), q(it["en"]), q(it["brand_ko"]), q(it["brand_en"]), q(it["cat"]),
        ",".join(it["formats"]), poster, pfrom,
        q(it["tone"]), q(taste), q(price), q(it["desc"]["ko"]), q(it["desc"]["en"]), q(pts),
        q(json.dumps(revs, ensure_ascii=False)), rel, sort_no)


def main():
    app = io.open(WEB + "/app.js", encoding="utf-8").read()
    j = app.index("\n];", app.index("const RAMEN = ["))
    block = "".join(js_item(it) for it in ITEMS)
    app = app[:j + 1] + block + app[j + 1:]

    # --- 기존 항목 보강 (exact replacements) ---
    reps = [
      # 신라면 해물&어묵: 영양·가격 확정치 반영
      ('    price:{bag:1500},\n    desc:{ko:"신라면 40주년 한정판. 셰프 에드워드 리와 함께 만든 두 안 가운데 소비자 투표(약 6만명 중 55%)로 뽑힌 해물·어묵 조합으로, 11월 30일부터 2027년 1분기까지 판매된다.",\n          en:"A 40th-anniversary Shin limited edition: the seafood-and-fishcake version that won a 60,000-person vote, developed with chef Edward Lee. On sale from 30 November through Q1 2027."},\n    points:{\n      ko:["신라면 국물에 해물 향과 어묵 건더기","한정판이라 매대에서 보이면 사게 된다"],\n      en:["Shin broth with seafood aroma and fishcake pieces","Limited, so you buy it when you see it"]},',
       '    price:{bag:1900},\n    desc:{ko:"신라면 40주년 한정판. 셰프 에드워드 리와 함께 만든 두 안 가운데 소비자 투표(약 6만명 중 55%)로 뽑힌 해물·어묵 조합이다. 사골·해산물·야채 육수에 신라면의 매운맛과 어묵 풍미를 더했다. 2026년 11월 30일 출시돼 2027년 1분기까지 한정 판매한다. 129g 550kcal·나트륨 1,780mg. 물 500ml에 4분 30초 끓이고 마지막에 대파 풍미유를 넣는다. 편의점 1,900원, 4입 6,150원(봉당 약 1,537원).",\n          en:"A 40th-anniversary Shin limited edition: the seafood-and-fishcake version that won a 60,000-person vote, developed with chef Edward Lee. Beef-bone, seafood and vegetable broth with Shin heat and fishcake savour. On sale from 30 November 2026 through Q1 2027. 129 g, 550 kcal, 1,780 mg sodium. Boil 500 ml for 4 min 30 s and add the scallion oil at the end. ₩1,900 at convenience stores, ₩6,150 for four (about ₩1,537 each)."},\n    points:{\n      ko:["신라면 국물에 해물 향과 어묵 건더기","129g 550kcal·나트륨 1,780mg","편의점 1,900원, 4입 6,150원"],\n      en:["Shin broth with seafood aroma and fishcake pieces","129 g, 550 kcal, 1,780 mg sodium","₩1,900 at convenience stores, ₩6,150 for four"]},'),
      # 스낵면 누룽지: 나트륨 1,740mg·판매가 보강
      ('    desc:{ko:"밥 말아 먹기 좋은 스낵면에 국산 현미 100% 누룽지를 더한 2026년 12월 신제품. 곡물을 부풀리는 팽화 기술로 만든 퍼핑 누룽지라 국물을 빨아 죽처럼 되지 않고 부드럽게 씹힌다. 125g 540kcal, 끓는 물에 2분.",\n          en:"December 2026: Snackmyeon with 100% domestic brown-rice nurungji. The puffed nurungji stays light instead of soaking the broth into porridge; 125 g, 540 kcal, two minutes."},',
       '    desc:{ko:"밥 말아 먹기 좋은 스낵면에 국산 현미 100% 누룽지를 더한 2026년 12월 제품. 곡물을 부풀리는 팽화 기술로 만든 퍼핑 누룽지라 국물을 빨아 죽처럼 되지 않고 부드럽게 씹힌다. 125g 540kcal·나트륨 1,740mg, 끓는 물에 2분. 쿠팡 사전예약 4입 4,980원(봉당 1,245원), 오뚜기몰·롯데마트 4입 5,480원.",\n          en:"December 2026: Snackmyeon with 100% domestic brown-rice nurungji. The puffed nurungji stays light instead of soaking the broth into porridge; 125 g, 540 kcal, 1,740 mg sodium, two minutes. ₩4,980 for four on Coupang pre-order (₩1,245 each); ₩5,480 for four at Ottogi Mall and Lotte Mart."},'),
      # 맵탱 컵 마늘조개라면: 가격 1,300원
      ('    price:{bag:null, cup:null},\n    desc:{ko:"맵탱 마늘조개라면을 65g 컵에 담았다. 마늘 향과 조개 국물이 어우러져 짭짤하고 얼큰하다. 65g 265kcal.",\n          en:"Maeptang garlic clam in a 65 g cup: garlic and clam broth, salty and warm. 65 g, 265 kcal."},',
       '    price:{bag:null, cup:1300},\n    desc:{ko:"맵탱 마늘조개라면을 65g 컵에 담았다. 마늘 향과 조개 국물이 어우러져 짭짤하고 얼큰하다. 65g 265kcal. 편의점·컬리 1,300원.",\n          en:"Maeptang garlic clam in a 65 g cup: garlic and clam broth, salty and warm. 65 g, 265 kcal. ₩1,300 at convenience stores and Kurly."},'),
      # 삼계탕라면: 121g 확인, 수출용 사발면 영양 수치가 봉지면 NUTRI로 읽히지 않게 정리
      ('2026년 12월 15일 기준 CU 편의점 판매가 1,600원이며, 봉지 중량·열량·나트륨은 아직 공개되지 않았다(수출용 사발면은 85g 360kcal·나트륨 1,630mg). 농심몰 판매는 2027년 초 계획이다.",\n          en:"The samgyetang cup sold in Japan first, rebuilt as a bag noodle for Korean kitchens. Deep chicken broth with ginseng aroma, big pieces of garlic, scallion and bok choy, and rice added to the noodle dough for chew. It went on sale in Korea on 14 December 2026 (Yonhap), first in about 60 stores in tourist areas such as Myeongdong, Busan and Jeju. It sells for ₩1,600 at CU as of 15 December 2026; the bag\'s weight, calories and sodium are still unpublished (the export cup is 85 g, 360 kcal, 1,630 mg sodium). Nongshim Mall follows in early 2027."},',
       '2026년 12월 15일 기준 CU 편의점 판매가 1,600원이며, 봉지 1입은 121g(4입 484g)으로 확인됐지만 2026년 12월 19일까지 열량·나트륨은 공개되지 않았다(수출용 사발면의 영양정보는 봉지면과 달라 옮겨 적지 않았다). 농심몰 판매는 2027년 초 계획이다.",\n          en:"The samgyetang cup sold in Japan first, rebuilt as a bag noodle for Korean kitchens. Deep chicken broth with ginseng aroma, big pieces of garlic, scallion and bok choy, and rice added to the noodle dough for chew. It went on sale in Korea on 14 December 2026 (Yonhap), first in about 60 stores in tourist areas such as Myeongdong, Busan and Jeju. It sells for ₩1,600 at CU as of 15 December 2026. The bag is 121 g (484 g for four); calories and sodium were still unpublished as of 19 December 2026. The export cup\'s nutrition is not transferred here. Nongshim Mall follows in early 2027."},'),
      # 시경픽 육개장칼면: 12-19 재확인 + 전자레인지 조리 안내
      ('가격은 3,900원이고, 2026년 12월 17일까지 중량·열량·나트륨은 공개되지 않았다.",',
       '가격은 3,900원이고, 2026년 12월 19일까지 중량·열량·나트륨은 공개되지 않았다. 전자레인지 조리법도 함께 안내한다.",'),
    ]
    for old, new in reps:
        if old not in app:
            raise SystemExit("REPLACE NOT FOUND:\n" + old[:120])
        app = app.replace(old, new, 1)
    io.open(WEB + "/app.js", "w", encoding="utf-8").write(app)

    # --- i18n.js ---
    i18n = io.open(WEB + "/i18n.js", encoding="utf-8").read()
    add = []
    for k, v in NAMES.items():
        add.append('    "%s":{zh:"%s", ja:"%s", th:"%s", vi:"%s", es:"%s"}' % (k, v[0], v[1], v[2], v[3], v[4]))
    anchor = "\n  },\n  brands: {"
    at = i18n.index(anchor)
    i18n = i18n[:at] + ",\n" + ",\n".join(add) + i18n[at:]

    badd = []
    for k, v in BRANDS.items():
        badd.append('    "%s": {zh:"%s", ja:"%s", th:"%s", vi:"%s", es:"%s"}' % (k, v[0], v[1], v[2], v[3], v[4]))
    anchor2 = '\n    "홈플러스": {zh:"Homeplus"'
    at2 = i18n.index(anchor2)
    i18n = i18n[:at2] + ",\n" + ",\n".join(badd) + i18n[at2:]

    uadd = []
    for k, v in UI.items():
        uadd.append('    %s: {zh:"%s", ja:"%s", th:"%s", vi:"%s", es:"%s"},' % (k, v[0], v[1], v[2], v[3], v[4]))
    anchor3 = '    pkLowNa:    {zh:"低钠（1,500mg以下）", ja:"低塩分（1,500mg以下）", th:"โซเดียมต่ำ (≤1,500 มก.)", vi:"Ít natri (≤1.500 mg)", es:"Bajo en sodio (≤1.500 mg)"},\n'
    at3 = i18n.index(anchor3) + len(anchor3)
    i18n = i18n[:at3] + "\n".join(uadd) + "\n" + i18n[at3:]

    old_badge = '    distBadge:  {zh:"突破430种", ja:"430種突破", th:"เกิน 430 ชนิด", vi:"Vượt 430 loại", es:"Más de 430"},'
    new_badge = '    distBadge:  {zh:"突破440种", ja:"440種突破", th:"เกิน 440 ชนิด", vi:"Vượt 440 loại", es:"Más de 440"},'
    if old_badge not in i18n: raise SystemExit("distBadge not found")
    i18n = i18n.replace(old_badge, new_badge, 1)
    io.open(WEB + "/i18n.js", "w", encoding="utf-8").write(i18n)

    # --- seed.sql ---
    seed = io.open(WEB + "/supabase/seed.sql", encoding="utf-8").read()
    inserts = "\n".join(seed_item(it, 432 + i) for i, it in enumerate(ITEMS))
    at = seed.index("\ncommit;")
    upd = [
      "update public.ramen_items set price = $rm${\"bag\": 1900, \"cup\": null}$rm$::jsonb, desc_ko = %s, desc_en = %s, points = %s::jsonb where id = $rm$haemul-eomuk$rm$;" % (
        q(ITEMS[0]["desc"]["ko"]) if False else q("신라면 40주년 한정판. 셰프 에드워드 리와 함께 만든 두 안 가운데 소비자 투표(약 6만명 중 55%)로 뽑힌 해물·어묵 조합이다. 사골·해산물·야채 육수에 신라면의 매운맛과 어묵 풍미를 더했다. 2026년 11월 30일 출시돼 2027년 1분기까지 한정 판매한다. 129g 550kcal·나트륨 1,780mg. 물 500ml에 4분 30초 끓이고 마지막에 대파 풍미유를 넣는다. 편의점 1,900원, 4입 6,150원(봉당 약 1,537원)."),
        q("A 40th-anniversary Shin limited edition: the seafood-and-fishcake version that won a 60,000-person vote, developed with chef Edward Lee. Beef-bone, seafood and vegetable broth with Shin heat and fishcake savour. On sale from 30 November 2026 through Q1 2027. 129 g, 550 kcal, 1,780 mg sodium. Boil 500 ml for 4 min 30 s and add the scallion oil at the end. ₩1,900 at convenience stores, ₩6,150 for four (about ₩1,537 each)."),
        q(json.dumps({"ko": ["신라면 국물에 해물 향과 어묵 건더기", "129g 550kcal·나트륨 1,780mg", "편의점 1,900원, 4입 6,150원"], "en": ["Shin broth with seafood aroma and fishcake pieces", "129 g, 550 kcal, 1,780 mg sodium", "₩1,900 at convenience stores, ₩6,150 for four"]}, ensure_ascii=False))),
      "update public.ramen_items set desc_ko = %s, desc_en = %s where id = $rm$snackmyeon-nurungji$rm$;" % (
        q("밥 말아 먹기 좋은 스낵면에 국산 현미 100% 누룽지를 더한 2026년 12월 제품. 곡물을 부풀리는 팽화 기술로 만든 퍼핑 누룽지라 국물을 빨아 죽처럼 되지 않고 부드럽게 씹힌다. 125g 540kcal·나트륨 1,740mg, 끓는 물에 2분. 쿠팡 사전예약 4입 4,980원(봉당 1,245원), 오뚜기몰·롯데마트 4입 5,480원."),
        q("December 2026: Snackmyeon with 100% domestic brown-rice nurungji. The puffed nurungji stays light instead of soaking the broth into porridge; 125 g, 540 kcal, 1,740 mg sodium, two minutes. ₩4,980 for four on Coupang pre-order (₩1,245 each); ₩5,480 for four at Ottogi Mall and Lotte Mart.")),
      "update public.ramen_items set price = $rm${\"bag\": null, \"cup\": 1300}$rm$::jsonb, desc_ko = %s, desc_en = %s where id = $rm$maptang-cup$rm$;" % (
        q("맵탱 마늘조개라면을 65g 컵에 담았다. 마늘 향과 조개 국물이 어우러져 짭짤하고 얼큰하다. 65g 265kcal. 편의점·컬리 1,300원."),
        q("Maeptang garlic clam in a 65 g cup: garlic and clam broth, salty and warm. 65 g, 265 kcal. ₩1,300 at convenience stores and Kurly.")),
      "update public.ramen_items set desc_ko = %s where id = $rm$nongshim-samgyetang$rm$;" % q("일본 수출용으로 먼저 선보인 삼계탕사발면을 국내 조리 환경에 맞춰 봉지면으로 다시 만든 제품. 진한 닭 육수에 인삼 향을 얹고 마늘·파·청경채 등 큼직한 건더기를 넣었으며, 면 반죽에 쌀을 더해 쫄깃하게 만들었다. 2026년 12월 14일 국내 출시가 확인됐고(연합뉴스), 서울 명동·부산·제주 등 외국인 관광객이 많은 전국 60여 개 매장에 먼저 들어갔다. 2026년 12월 15일 기준 CU 편의점 판매가 1,600원이며, 봉지 1입은 121g(4입 484g)으로 확인됐지만 2026년 12월 19일까지 열량·나트륨은 공개되지 않았다(수출용 사발면의 영양정보는 봉지면과 달라 옮겨 적지 않았다). 농심몰 판매는 2027년 초 계획이다."),
      "update public.ramen_items set desc_ko = %s where id = $rm$segyeong-beef$rm$;" % q("놀면 시리즈 2탄으로 2026년 12월 16일 출시하는 소고기 육개장 칼면. 큼직한 소고기와 숙주·대파를 넣은 특대 동결건조 블록에 두툼하고 쫄깃한 칼국수 면을 썼고, 표고버섯·양배추·대파·청경채 등 채소 건더기를 일반 라면의 두 배로 넣었다. 성시경이 원재료 배합과 10여 차례 블라인드 테스트에 참여했다. 가격은 3,900원이고, 2026년 12월 19일까지 중량·열량·나트륨은 공개되지 않았다. 전자레인지 조리법도 함께 안내한다."),
    ]
    seed = seed[:at] + "\n" + inserts + "\n" + "\n".join(upd) + seed[at:]
    seed = seed.replace("기본 431종 시드 (v33: 신규 10종 추가)", "기본 441종 시드 (v34: 신규 10종 추가)")
    io.open(WEB + "/supabase/seed.sql", "w", encoding="utf-8").write(seed)
    print("done", len(ITEMS))


main()
