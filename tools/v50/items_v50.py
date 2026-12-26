# -*- coding: utf-8 -*-
"""v50 신규 12종 데이터 (2026-12-26 확인분).

국내 2종(편의점 인기·미수록):
  오뚜기 컵누들 똠얌꿍 쌀국수 (44g 145kcal·나트륨 750mg, 메가마트몰 1,580원)
  CU 헤이루 라면득템 (110g 465kcal·나트륨 1,850mg, 5입 2,400원=개당 480원, 2021-04-22)
일본 5종(2026-12-14~21 신제품, 나트륨은 日 食塩相当量(g)×393 환산):
  명성 하카타 라멘 和 감수 바리카타 돈코츠 라멘 (12-21, 358엔)
  닛신 컵누들 도미노피자 칠리토마토 (12-14, 248엔)
  닛신 라멘 4대째 이치마루 감수 생강 미소 라멘 (12-21, 308엔)
  에이스콕 타테롱 와카메 반쵸 마늘 간장 라멘 (12-21, 298엔)
  마루짱 미소버터맛 라멘 (12-21, 298엔)
해외 5종:
  농심 K팝 데몬 헌터스 신라면 조이 (미국, 75g 300kcal·1,200mg, $1.68)
  농심 K팝 데몬 헌터스 신라면 조이 버거 히어로 (미국, 95g·1,530mg, $3.49)
  CJ 오야! 미고랭 크리미 뻐다스 (인도네시아, 75g, Rp5,700)
  CJ 오야! 미쿠아 칼두 툴랑 사피 뻐다스 (인도네시아, 67g, Rp4,800)
  대만주×구아이 5향 철판풍 건면 (대만, 49위안)

확인되지 않은 값(열량·나트륨·출시일·가격 등)은 비워 둔다.
"""

ITEMS = [
  # ---------------------------------------------------------------
  # 국내 2종 — 편의점 인기·미수록
  # ---------------------------------------------------------------
  dict(id="ottogi-cupnoodle-tomyum-rice-noodle", ko="오뚜기 컵누들 똠얌꿍 쌀국수",
       en="Ottogi Cup Noodle Tom Yum Kung Rice Noodle",
       brand_ko="오뚜기", brand_en="Ottogi", country="KR", cat="soup", formats=["cup"],
       poster="images/ottogi-cupnoodle-tomyum-rice-noodle.jpg", posterFrom="메가마트몰 제품컷", tone="#1E7D8C",
       taste=dict(heat=3, salt=3, savor=4, nutty=2, sweet=2, body=3, noodle=3, arom=4),
       price=dict(bag=None, cup=1580), released="",
       desc=dict(
         ko="오뚜기 컵누들의 동남아풍 쌀국수. 태국 똠얌꿍의 매콤새콤한 국물에 쫄깃한 쌀국수 면을 담았다. 44g 145kcal·나트륨 750mg. 뜨거운 물만 붓고 3분이면 완성된다. 메가마트몰 1,580원.",
         en="Ottogi's Southeast Asian-style Cup Noodle rice noodle. Chewy rice noodles in a spicy, tangy Thai tom yum kung broth. 44 g, 145 kcal, 750 mg sodium; ready in 3 minutes with hot water. ₩1,580 at Megamart Mall.",
         zh="不倒翁杯面的东南亚风味米线。弹牙米线配泰式冬阴功酸辣汤底。44克、145千卡、钠750毫克，加热水3分钟即可。Megamart商城售价1,580韩元。",
         ja="オットギ カップヌードルの東南アジア風ライスヌードル。タイのトムヤムクンの辛酸っぱいスープに、もちっとしたライスヌードルを合わせた。44g・145kcal・ナトリウム750mg。熱湯を注いで3分。メガマートモールで1,580ウォン。",
         th="เส้นข้าว Cup Noodle สไตล์เอเชียตะวันออกเฉียงใต้ของออตโตกิ เส้นข้าวเหนียวนุ่มในน้ำซุปต้มยำกุ้งรสเปรี้ยวเผ็ดแบบไทย 44 กรัม 145 กิโลแคลอรี โซเดียม 750 มก. ใส่น้ำร้อนรอ 3 นาที ราคา 1,580 วอนที่ Megamart Mall",
         vi="Mì gạo phong cách Đông Nam Á của Cup Noodle Ottogi. Sợi gạo dai trong nước dùng Tom Yum Kung chua cay kiểu Thái. 44 g, 145 kcal, natri 750 mg; pha nước sôi 3 phút. Giá 1.580 won tại Megamart Mall.",
         es="Fideos de arroz de estilo del sudeste asiático de Cup Noodle Ottogi. Fideos de arroz elásticos en un caldo tom yum kung tailandés picante y ácido. 44 g, 145 kcal, 750 mg de sodio; listo en 3 minutos con agua caliente. 1.580 wones en Megamart Mall."),
       points=dict(ko=["오뚜기 컵누들 동남아풍 쌀국수", "똠얌꿍 매콤새콤 국물 + 쌀국수 면", "44g 145kcal·나트륨 750mg, 1,580원"],
                   en=["Ottogi Cup Noodle Southeast Asian rice noodle", "Spicy-tangy tom yum kung broth with rice noodles", "44 g, 145 kcal, 750 mg sodium; ₩1,580"]),
       reviews=[("태국음식팬", 4, 3, "똠얌 향이 은은하게 나고 가볍게 먹기 좋아요.", "A gentle tom yum aroma — nice and light."),
                ("컵누들러버", 4, 2, "쌀국수 면이 쫄깃하고 국물이 칼칼해요.", "Chewy rice noodles with a zingy broth."),
                ("야식단속반", 4, 3, "44g이라 부담 없이 한 컵 비우기 좋아요.", "At 44 g it's an easy guilt-free cup.")]),

  dict(id="cu-heyroo-ramyeon-deuktem", ko="CU 헤이루 라면득템",
       en="CU HEYROO Ramyeon Deuktem",
       brand_ko="CU", brand_en="CU", country="KR", cat="soup", formats=["bag"],
       poster="images/cu-heyroo-ramyeon-deuktem.jpg", posterFrom="파이낸셜뉴스 제품컷", tone="#5B3E96",
       taste=dict(heat=2, salt=4, savor=4, nutty=2, sweet=2, body=3, noodle=3, arom=3),
       price=dict(bag=480, cup=None), released="2021-04-22",
       desc=dict(
         ko="CU가 2021년 4월 22일 내놓은 자체 브랜드(헤이루) 봉지라면. 삼양식품이 생산하고, 쇠고기 국물 맛과 가는 면발, 건파가 들어간 기본형 라면이다. 5입 2,400원(개당 480원)으로 편의점 PB 라면 가운데 저렴한 편이다. 110g 465kcal·나트륨 1,850mg. 끓는 물 450ml에 4분.",
         en="CU's own-brand (HEYROO) bagged ramen, launched on 22 April 2021. Made by Samyang Foods: a no-frills beef-broth ramen with thin noodles and dried scallion. ₩2,400 for a 5-pack (₩480 each), among the cheapest convenience-store private labels. 110 g, 465 kcal, 1,850 mg sodium; 450 ml boiling water for 4 minutes.",
         zh="CU于2021年4月22日推出的自有品牌（HEYROO）袋装拉面。由三养食品生产，牛肉汤底、细面条配干葱，是基础款拉面。5包2,400韩元（每包480韩元），在便利店自有品牌中价格偏低。110克、465千卡、钠1,850毫克，沸水450毫升煮4分钟。",
         ja="CUが2021年4月22日に発売したPB（HEYROO）袋麺。三養食品が製造し、牛肉だしのスープに細めん、乾燥ねぎを入れた基本形のラーメン。5袋2,400ウォン（1袋480ウォン）とコンビニPBラーメンの中でも安い。110g・465kcal・ナトリウム1,850mg。熱湯450mlで4分。",
         th="บะหมี่ซองแบรนด์ของ CU เอง (HEYROO) เปิดตัว 22 เมษายน 2021 ผลิตโดยซัมยาง รสน้ำซุปเนื้อ เส้นบาง ใส่ต้นหอมแห้ง แพ็ก 5 ซอง 2,400 วอน (ซองละ 480 วอน) ถือว่าถูกในกลุ่มบะหมี่ PB ของร้านสะดวกซื้อ 110 กรัม 465 กิโลแคลอรี โซเดียม 1,850 มก. น้ำร้อน 450 มล. ต้ม 4 นาที",
         vi="Mì gói nhãn riêng CU (HEYROO) ra mắt ngày 22/4/2021, do Samyang sản xuất: mì nước dùng vị bò cơ bản, sợi mảnh, hành lá sấy. 5 gói 2.400 won (480 won/gói), thuộc loại rẻ nhất trong mì nhãn riêng của cửa hàng tiện lợi. 110 g, 465 kcal, natri 1.850 mg; 450 ml nước sôi, 4 phút.",
         es="Fideos en bolsa de marca propia de CU (HEYROO), lanzados el 22 de abril de 2021. Fabricados por Samyang Foods: ramen básico de caldo de res con fideos finos y cebolleta seca. 2.400 wones el paquete de 5 (480 wones cada uno), de los más baratos entre las marcas propias de tiendas de conveniencia. 110 g, 465 kcal, 1.850 mg de sodio; 450 ml de agua hirviendo, 4 minutos."),
       points=dict(ko=["CU 자체 브랜드(헤이루) 봉지라면", "삼양식품 생산, 쇠고기 국물 기본형", "110g 465kcal·나트륨 1,850mg, 5입 2,400원(개당 480원)"],
                   en=["CU own-brand (HEYROO) bagged ramen", "Made by Samyang, classic beef broth", "110 g, 465 kcal, 1,850 mg sodium; 5-pack ₩2,400 (₩480 each)"]),
       reviews=[("가성비헌터", 4, 2, "한 봉지 480원이면 이 정도 맛이면 충분해요.", "For ₩480 a bag this is plenty."),
                ("자취요리왕", 3, 3, "스프가 조금 짜서 물 450ml를 꼭 지켜야 해요.", "The soup is a bit salty — stick to 450 ml water."),
                ("편의점신상러", 4, 2, "건파가 들어 있어 옛날 라면 느낌이에요.", "Dried scallion — tastes like old-school ramen.")]),

  # ---------------------------------------------------------------
  # 일본 5종 (2027-01 신제품 — 2026-12-21~25 발표)
  # ---------------------------------------------------------------
  dict(id="nissin-ufo-oomori-bukkkoi-buta-ninniku-shoyu", ko="닛신 야키소바 U.F.O. 대형 붓코이 무국물 돼지마늘 간장",
       en="Nissin Yakisoba U.F.O. Oomori Bukkoi Shirunashi Buta Ninniku Shoyu",
       brand_ko="닛신", brand_en="Nissin", country="JP", cat="stir", formats=["cup"],
       poster="images/nissin-ufo-oomori-bukkkoi-buta-ninniku-shoyu.jpg", posterFrom="닛신 공식 제품컷", tone="#1A1A1A",
       taste=dict(heat=2, salt=4, savor=5, nutty=3, sweet=2, body=5, noodle=5, arom=5),
       price=dict(bag=None, cup=348), released="2027-01-04",
       desc=dict(
         ko="닛신 야키소바 U.F.O.의 대형 무국물 야키소바. 씹는 맛이 강한 굵은 웨이브 면 '신·바쿠와시멘'에 간장과 돼지기름 베이스에 마늘을 세게 살린 '붓코이 농후 간장 소스', 별첨 간 마늘과 굵게 간 흑후추를 섞은 '마늘 페퍼'가 들어 있다. 양배추 건더기. 166g(면 130g) 735kcal·나트륨 2,397mg(식염상당량 6.1g×393 환산). 348엔(세전), 필요한 물 730ml.",
         en="A large soupless yakisoba from Nissin's U.F.O. line. Chewy, thick wavy 'Shin Bakuwashi' noodles with a 'bukkoi' rich soy sauce built on soy and pork fat with heavy garlic, plus a separate garlic-pepper packet of minced garlic and coarse black pepper and cabbage. 166 g (130 g noodles), 735 kcal, 2,397 mg sodium (6.1 g salt equivalent × 393). ¥348 before tax, 730 ml water.",
         zh="日清炒面U.F.O.大份无汤炒面。嚼劲十足的粗波浪“新·爆和面”配以酱油与猪油为底、蒜香浓烈的“浓郁酱油酱汁”，另附蒜末与粗黑胡椒混合的“蒜香胡椒”，配卷心菜。166克（面130克）、735千卡、钠2,397毫克（食盐相当量6.1克×393换算）。348日元（税前），需水730毫升。",
         ja="日清焼そばU.F.O.の大盛汁なし焼そば。噛みごたえのある極太ウェーブ麺「新・爆ワシ麺」に、醤油と豚脂をベースにニンニクをきかせた「ぶっ濃い濃厚醤油だれ」、別添のニンニクミンスと粗びき黒こしょうの「ニンニクペッパー」、キャベツ入り。166g（麺130g）・735kcal・ナトリウム2,397mg（食塩相当量6.1g×393換算）。348円（税別）、必要なお湯730ml。",
         th="ยากิโซบะแห้งถ้วยใหญ่จากนิสชิน U.F.O. เส้นหยิกหนาเหนียว “ชิน บาคุวาชิเมน” ราดด้วยซอสโชยุเข้มข้น “บุคโคอิ” ที่ใช้โชยุและมันหมูเป็นฐานใส่กระเทียมจัด พร้อมซอง “กระเทียมพริกไทย” กระเทียมสับและพริกไทยดำหยาบ และกะหล่ำปลี 166 กรัม (เส้น 130 กรัม) 735 กิโลแคลอรี โซเดียม 2,397 มก. (เกลือ 6.1 กรัม × 393) 348 เยน (ก่อนภาษี) ใช้น้ำ 730 มล.",
         vi="Yakisoba không nước cỡ lớn của Nissin U.F.O. Sợi mì xoăn dày dai 'Shin Bakuwashi' với sốt shoyu đậm 'bukkoi' nền tương và mỡ heo thơm tỏi mạnh, kèm gói 'tiêu tỏi' tỏi băm và tiêu đen thô, bắp cải. 166 g (mì 130 g), 735 kcal, natri 2.397 mg (muối 6,1 g × 393). 348 yên chưa thuế, 730 ml nước.",
         es="Yakisoba sin caldo tamaño grande de la línea U.F.O. de Nissin. Fideos ondulados gruesos y masticables «Shin Bakuwashi» con salsa de soja intensa «bukkoi» a base de soja y grasa de cerdo con mucho ajo, sobre aparte de «pimienta de ajo» con ajo picado y pimienta negra gruesa, y col. 166 g (130 g de fideos), 735 kcal, 2.397 mg de sodio (6,1 g de sal × 393). 348 yenes sin impuestos, 730 ml de agua."),
       points=dict(ko=["닛신 야키소바 U.F.O. 대형 무국물", "굵은 웨이브 면 + 붓코이 마늘간장 + 마늘페퍼", "166g 735kcal·나트륨 2,397mg, 348엔"],
                   en=["Nissin Yakisoba U.F.O. large, soupless", "Thick wavy noodles, rich garlic soy, garlic pepper", "166 g, 735 kcal, 2,397 mg sodium; ¥348"]),
       reviews=[("야키소바팬", 5, 3, "굵은 면이 씹는 맛이 정말 좋아요.", "The thick noodles have great chew."),
                ("마늘러버", 4, 3, "마늘 향이 세고 간장 소스가 진해요.", "Strong garlic and deep soy sauce."),
                ("라면탐정", 4, 4, "물 730ml를 꼭 지켜야 눌어붙지 않아요.", "Use 730 ml water or it dries out.")]),

  dict(id="myojo-wakashachiya-koku-uma-curry-udon", ko="명성 와카샤치야 고쿠아지 카레우동",
       en="Myojo Wakashachiya Koku-uma Curry Udon",
       brand_ko="명성", brand_en="Myojo", country="JP", cat="soup", formats=["cup"],
       poster="images/myojo-wakashachiya-koku-uma-curry-udon.jpg", posterFrom="닛신(명성) 공식 제품컷", tone="#E06A1B",
       taste=dict(heat=2, salt=4, savor=5, nutty=2, sweet=3, body=5, noodle=5, arom=5),
       price=dict(bag=None, cup=358), released="2027-01-11",
       desc=dict(
         ko="나고야 소울푸드 '와카샤치야' 창업 40주년 기념 컵면. 간장 베이스에 가쓰오부시 일본식 육수, 향신료 카레 가루와 붉은 고추, 닭고기와 양파의 감칠맛·단맛을 더해 걸쭉하고 진한 카레 국물을 냈다. 매끈하고 찰진 우동 면에 잘게 부순 유부, 가마보코, 파가 들어 있다. 117g(면 85g). 358엔(세전). 열량·나트륨 미확인.",
         en="A cup noodle marking the 40th anniversary of Nagoya soul-food chain Wakashachiya. A thick, rich curry soup of soy and bonito dashi with curry spices and red chili, plus chicken and onion sweetness; smooth, chewy udon with fried tofu pieces, kamaboko and scallion. 117 g (85 g noodles). ¥358 before tax. Calories and sodium not confirmed.",
         zh="名古屋灵魂美食“若鲱家”创业40周年纪念杯面。酱油底加鲣鱼日式高汤、咖喱香料与红辣椒，并加入鸡肉和洋葱的鲜甜，汤头浓稠醇厚；配爽滑弹牙的乌冬面、油豆腐碎、鱼板和葱。117克（面85克）。358日元（税前）。热量、钠未确认。",
         ja="名古屋のソウルフード「若鯱家」創業40周年記念カップ麺。醤油ベースに鰹節の和風だし、スパイシーなカレー粉と赤唐辛子、鶏やオニオンの旨み・甘みを加えたとろみのある濃厚カレースープに、つるもちのうどん、きざみ揚げ、かまぼこ、ねぎ入り。117g（めん85g）。358円（税別）。カロリー・ナトリウム未確認。",
         th="คัพเมนฉลอง 40 ปี “วาคาชาจิยะ” อาหาร的灵魂ของนาโกย่า น้ำซุปแกงกะหรี่เข้มข้นหนืดจากโชยุกับดาชิโบคัตโอะ เครื่องแกงและพริกแดง เติมความหวานกลมกล่อมจากไก่และหัวหอม ใส่เส้นอุด้งนุ่มหนึบ เต้าหู้ทอดสับ ลูกชิ้นปลา และต้นหอม 117 กรัม (เส้น 85 กรัม) 358 เยน (ก่อนภาษี) แคลอรีและโซเดียมยังไม่ยืนยัน",
         vi="Mì cốc kỷ niệm 40 năm chuỗi Wakashachiya (Nagoya). Nước dùng cà ri sánh đậm nền shoyu và dashi cá bào, thêm bột cà ri, ớt đỏ, vị ngọt thịt gà và hành tây; kèm udon dai mịn, đậu phụ chiên vụn, chả cá và hành lá. 117 g (mì 85 g). 358 yên chưa thuế. Calo và natri chưa xác nhận.",
         es="Vaso de fideos que celebra el 40.º aniversario de Wakashachiya, comida típica de Nagoya. Caldo de curry espeso y rico de soja y dashi de bonito con especias de curry y chile rojo, más dulzor de pollo y cebolla; udon suave y elástico con tofu frito troceado, kamaboko y cebolleta. 117 g (85 g de fideos). 358 yenes sin impuestos. Calorías y sodio sin confirmar."),
       points=dict(ko=["와카샤치야 창업 40주년 기념", "가쓰오 단맛 카레 국물 + 찰진 우동", "117g, 358엔(세전)"],
                   en=["Wakashachiya 40th anniversary cup", "Bonito-dashi curry soup, chewy udon", "117 g, ¥358 before tax"]),
       reviews=[("나고야토박이", 5, 3, "가게 카레우동 맛이 꽤 잘 재현됐어요.", "A solid recreation of the shop's curry udon."),
                ("카레우동팬", 4, 2, "국물이 걸쭉하고 단맛이 있어요.", "Thick soup with a sweet edge."),
                ("라면탐정", 4, 3, "유부와 가마보코가 들어 있어 좋아요.", "Nice fried tofu and kamaboko bits.")]),

  dict(id="acecook-konshin-ippin-tokusei-wantan-miso-oomori", ko="에이스콕 곤신노잇핀 특제 완탕 미소 라멘 대형",
       en="Acecook Konshin no Ippin Special Wonton Miso Ramen Oomori",
       brand_ko="에이스콕", brand_en="Acecook", country="JP", cat="soup", formats=["cup"],
       poster="images/acecook-konshin-ippin-tokusei-wantan-miso-oomori.jpg", posterFrom="에이스콕 공식 제품컷", tone="#3B2A1E",
       taste=dict(heat=1, salt=5, savor=5, nutty=3, sweet=3, body=5, noodle=5, arom=4),
       price=dict(bag=None, cup=308), released="2027-01-18",
       desc=dict(
         ko="에이스콕 '곤신노잇핀(渾身の逸品)' 시리즈 최신작. 2026년 1월 인기작을 극태 굵기로 진화한 다가수 진공 면과 함께 더 푸짐하게 되살렸다. 돼지·닭 베이스에 생강·마늘 향채를 더한 미소 스프에 별첨 액상스프로 구운 차슈 엑기스와 라드 고소함을 올렸고, 완탕·당근·파가 들어 있다. 끓는 물 5분. 308엔(세전). 중량·열량·나트륨 미확인.",
         en="The latest from Acecook's Konshin no Ippin series. A bigger return of the popular January 2026 cup: extra-thick high-hydration vacuum-made noodles in a pork-and-chicken miso soup with ginger and garlic aromatics, finished with a liquid soup packet adding seared chashu extract and lard richness, plus wonton, carrot and scallion. 5 minutes with boiling water. ¥308 before tax. Weight, calories and sodium not confirmed.",
         zh="Acecook“匠心极品”系列最新作。2026年1月人气款升级回归：加粗的多加水真空制面，配猪肉鸡肉底加姜蒜香辛蔬菜的味噌汤，另附液体汤包增添烤叉烧精华与猪油醇香，含云吞、胡萝卜和葱。沸水5分钟。308日元（税前）。重量、热量、钠未确认。",
         ja="エースコック「渾身の逸品」シリーズ最新作。2026年1月の人気商品が極太仕様に進化した多加水真空仕立て麺で、より食べごたえのある一杯に。ポーク・チキンベースにジンジャーやガーリックを加えた味噌スープに、別添液体スープで炙りチャーシューの風味とラードのコクをプラス。ワンタン、人参、ねぎ入り。熱湯5分。308円（税別）。内容量・カロリー・ナトリウム未確認。",
         th="ผลงานล่าสุดจากซีรีส์ “คอนชินโนอิปปิน” ของเอซคุก รุ่นยอดนิยมมกราคม 2026 กลับมาพร้อมเส้นแบบสุญญากาศ含水量สูงที่หนาขึ้น น้ำซุปมิโซะฐานหมูและไก่ผสมขิงและกระเทียม ซองซุปเหลวเพิ่มกลิ่นชาชูย่างและมันหมู ใส่เกี๊ยว แครอท และต้นหอม ใช้เวลาน้ำร้อน 5 นาที 308 เยน (ก่อนภาษี) น้ำหนัก แคลอรี โซเดียมยังไม่ยืนยัน",
         vi="Bản mới nhất dòng Konshin no Ippin của Acecook. Món ăn khách tháng 1/2026 trở lại bản lớn hơn: sợi mì chân không nhiều nước dày hơn, nước dùng miso nền heo-gà thơm gừng tỏi, kèm gói nước dùng lỏng thêm chiết xuất chashu nướng và mỡ heo, cùng hoành thánh, cà rốt, hành lá. Nước sôi 5 phút. 308 yên chưa thuế. Khối lượng, calo, natri chưa xác nhận.",
         es="Lo último de la serie Konshin no Ippin de Acecook. Vuelve, más grande, el popular vaso de enero de 2026: fideos gruesos de alta hidratación hechos al vacío en caldo miso de cerdo y pollo con jengibre y ajo, terminado con un sobre de caldo líquido que añade extracto de chashu asado y grasa de cerdo, con wontón, zanahoria y cebolleta. 5 minutos con agua hirviendo. 308 yenes sin impuestos. Peso, calorías y sodio sin confirmar."),
       points=dict(ko=["에이스콕 '곤신노잇핀' 최신작", "극태 다가수 진공 면 + 완탕 미소", "308엔(세전), 끓는 물 5분"],
                   en=["Acecook Konshin no Ippin latest", "Extra-thick vacuum noodles, wonton miso", "¥308 before tax, 5 minutes"]),
       reviews=[("완탕라멘팬", 4, 4, "완탕 건더기가 큼직해서 좋아요.", "Big wonton pieces — nice."),
                ("미소러버", 4, 4, "미소 국물이 진하고 면이 씹혀요.", "Rich miso soup, chewy noodles."),
                ("라면탐정", 4, 4, "국물이 짜서 물을 조금 더 넣었어요.", "Salty — I added a bit more water.")]),

  dict(id="maruchan-qtta-kankoku-rose-cream", ko="마루짱 QTTA 한국풍 로제 크림맛",
       en="Maruchan QTTA Korean Rose Cream Flavor",
       brand_ko="마루짱", brand_en="Maruchan", country="JP", cat="soup", formats=["cup"],
       poster="images/maruchan-qtta-kankoku-rose-cream.jpg", posterFrom="동양수산 공식 제품컷", tone="#E05A9B",
       taste=dict(heat=3, salt=4, savor=4, nutty=2, sweet=4, body=4, noodle=4, arom=4),
       price=dict(bag=None, cup=236), released="2027-01-11",
       desc=dict(
         ko="동양수산 'MARUCHAN QTTA'의 한국풍 로제 크림 컵면. 돼지고기 감칠맛에 야채 풍미, 마늘·고추 등 향신료를 더한 크리미하고 매콤한 스프에, '모찌토 제법'으로 만든 넓은 면을 맞췄다. 다진 양념 고기·양파 건더기. 77g(면 61g). 236엔(세전). 열량·나트륨 미확인.",
         en="A Korean-style rose cream cup from Toyo Suisan's MARUCHAN QTTA. Creamy, spicy soup of pork umami, vegetables, garlic and chili over wide noodles made by its 'mochitto' method, with seasoned minced meat and onion. 77 g (61 g noodles). ¥236 before tax. Calories and sodium not confirmed.",
         zh="东洋水产“MARUCHAN QTTA”韩式玫瑰奶油杯面。猪肉鲜味加蔬菜、蒜和辣椒等香料的奶油微辣汤底，配“Q弹制法”宽面，含调味肉末和洋葱。77克（面61克）。236日元（税前）。热量、钠未确认。",
         ja="東洋水産「MARUCHAN QTTA」の韓国風ロゼクリーム味。ポークの旨みに野菜の風味、にんにくや唐辛子をきかせたクリーミーで辛いスープに、「もちっと製法」の幅広麺を合わせ、味付挽肉・たまねぎ入り。77g（めん61g）。236円（税別）。カロリー・ナトリウム未確認。",
         th="คัพเมนรสโรเซ่ครีมสไตล์เกาหลีจาก MARUCHAN QTTA ของโทโยซุยซัง น้ำซุปครีมเผ็ดหอมกระเทียมและพริกจากอูมามิหมูและผัก ใส่เส้นกว้างจากกรรมวิธี “โมจิดโตะ” พร้อมเนื้อสับปรุงรสและหัวหอม 77 กรัม (เส้น 61 กรัม) 236 เยน (ก่อนภาษี) แคลอรีและโซเดียมยังไม่ยืนยัน",
         vi="Cốc mì kem hồng phong cách Hàn của MARUCHAN QTTA (Toyo Suisan). Nước dùng kem cay vị umami thịt heo, rau, tỏi và ớt với sợi mì bản rộng kiểu 'mochitto', kèm thịt băm tẩm vị và hành tây. 77 g (mì 61 g). 236 yên chưa thuế. Calo và natri chưa xác nhận.",
         es="Vaso de crema rosé estilo coreano de MARUCHAN QTTA de Toyo Suisan. Caldo cremoso y picante con umami de cerdo, verduras, ajo y chile sobre fideos anchos del método «mochitto», con carne picada sazonada y cebolla. 77 g (61 g de fideos). 236 yenes sin impuestos. Calorías y sodio sin confirmar."),
       points=dict(ko=["MARUCHAN QTTA 한국풍 로제 크림", "크리미·매콤 스프 + 넓은 면", "77g, 236엔(세전)"],
                   en=["MARUCHAN QTTA Korean rose cream", "Creamy spicy soup, wide noodles", "77 g, ¥236 before tax"]),
       reviews=[("로제팬", 4, 3, "달콤매콤하고 크리미해요.", "Sweet, spicy and creamy."),
                ("로제초보", 3, 3, "매운맛은 약한 편이에요.", "The heat is mild."),
                ("라면탐정", 4, 3, "넓은 면이 소스를 잘 머금어요.", "Wide noodles hold the sauce well.")]),

  dict(id="maruchan-shinjun-ya-honjo-kinjiki-tori-chuka", ko="마루짱 신슌야 본점 황금빛 닭 중화소바",
       en="Maruchan Shinjunya Honten Kinjiki Tori Chuka",
       brand_ko="마루짱", brand_en="Maruchan", country="JP", cat="soup", formats=["cup"],
       poster="images/maruchan-shinjun-ya-honjo-kinjiki-tori-chuka.jpg", posterFrom="동양수산 공식 제품컷", tone="#D4A017",
       taste=dict(heat=1, salt=4, savor=5, nutty=2, sweet=2, body=4, noodle=5, arom=5),
       price=dict(bag=None, cup=298), released="2027-01-04",
       desc=dict(
         ko="야마가타현 신조시 인기 라멘점 '신슌야 본점'과 협업한 컵면. 간판 메뉴 '금의 닭 중화소바(金の鶏中華)'를 재현해 닭의 모든 부위 감칠맛을 응축한 맑은 간장 스프에 황금빛 닭기름 향을 올리고, 단단하고 탄력 있는 굵은 면을 맞췄다. 양념 닭깍둑·양념 다진 고기·파, 별첨 특제 기름. 109g(면 85g). 298엔(세전). 열량·나트륨 미확인.",
         en="A cup made with Shinjunya Honten, the popular ramen shop in Shinjo, Yamagata. It recreates the signature 'Kin no Tori Chuka': a clear soy soup condensing umami from every part of the chicken, topped with golden chicken oil, and firm, springy thick noodles, with seasoned chicken dice, seasoned minced meat, scallion and a separate special oil. 109 g (85 g noodles). ¥298 before tax. Calories and sodium not confirmed.",
         zh="与山形县新庄市人气拉面店“新旬屋本店”合作的杯面。再现招牌“金之鸡中华”：凝聚鸡各部位鲜味的清汤酱油底，添金色鸡油香气，配紧实弹牙的粗面，含调味鸡丁、调味肉末、葱和特制油包。109克（面85克）。298日元（税前）。热量、钠未确认。",
         ja="山形県新庄市の人気店「新旬屋本店」とコラボしたカップ麺。看板メニュー「金の鶏中華」を再現し、鶏のあらゆる部位の旨みを凝縮した澄んだ醤油スープに黄金色の鶏油の香りをのせ、硬くコシの強い太麺を合わせた。味付チキンダイス、味付挽肉、ねぎ、特製油付き。109g（めん85g）。298円（税別）。カロリー・ナトリウム未確認。",
         th="คัพเมนร่วมมือกับร้านราเมนดัง “ชินชุนยะ ฮงเท็น” เมืองชินโจ จังหวัดยามางาตะ ถ่ายทอดเมนูซิกเนเจอร์ “คินโนะโทริจูคา” น้ำซุปโชยุใสรวมอูมามิทุกส่วนของไก่ โรยน้ำมันไก่สีทอง เส้นหนาแน่นและเหนียว ใส่เนื้อไก่ปรุงรส เนื้อสับปรุงรส ต้นหอม และน้ำมันพิเศษ 109 กรัม (เส้น 85 กรัม) 298 เยน (ก่อนภาษี) แคลอรีและโซเดียมยังไม่ยืนยัน",
         vi="Mì cốc hợp tác với quán ramen nổi tiếng Shinjunya Honten (Shinjo, Yamagata). Tái hiện món tủ 'Kin no Tori Chuka': nước dùng shoyu trong hội tụ vị ngọt từ mọi phần thịt gà, phủ dầu gà vàng óng, sợi mì dày chắc dai, kèm thịt gà hạt lựu tẩm vị, thịt băm tẩm vị, hành lá và gói dầu đặc biệt. 109 g (mì 85 g). 298 yên chưa thuế. Calo và natri chưa xác nhận.",
         es="Vaso en colaboración con Shinjunya Honten, la popular tienda de ramen de Shinjo, Yamagata. Recrea su plato estrella «Kin no Tori Chuka»: caldo claro de soja que concentra el umami de todas las partes del pollo, con aceite de pollo dorado, fideos gruesos firmes y elásticos, dados de pollo sazonados, carne picada sazonada, cebolleta y aceite especial aparte. 109 g (85 g de fideos). 298 yenes sin impuestos. Calorías y sodio sin confirmar."),
       points=dict(ko=["야마가타 '신슌야 본점' 협업", "맑은 닭 간장 스프 + 황금 닭기름 + 굵은 면", "109g, 298엔(세전)"],
                   en=["Yamagata's Shinjunya Honten collaboration", "Clear chicken soy soup, golden chicken oil, thick noodles", "109 g, ¥298 before tax"]),
       reviews=[("토리추카팬", 5, 3, "닭 향이 맑고 깊어서 좋아요.", "Clean, deep chicken aroma."),
                ("야마가타라멘팬", 4, 2, "국물이 깔끔해서 끝까지 마시게 돼요.", "So clean you finish the bowl."),
                ("라면탐정", 4, 3, "굵은 면이 씹는 맛이 있어요.", "Thick noodles with good chew.")]),

  # ---------------------------------------------------------------
  # 해외 5종 — 미국 2 · 인도네시아 2 · 대만 1
  # ---------------------------------------------------------------
  dict(id="nongshim-kpdh-shin-ramyun-zoey-us", ko="농심 K팝 데몬 헌터스 신라면 조이 (미국)",
       en="Nongshim K-Pop Demon Hunters Shin Ramyun Zoey (US)",
       brand_ko="농심", brand_en="Nongshim", country="US", cat="soup", formats=["cup"],
       poster="images/nongshim-kpdh-shin-ramyun-zoey-us.jpg", posterFrom="인스타카트 제품컷", tone="#2E7D4F",
       taste=dict(heat=4, salt=5, savor=4, nutty=2, sweet=1, body=4, noodle=3, arom=4),
       price=dict(bag=None, cup=1.68), released="",
       desc=dict(
         ko="농심 미국이 넷플릭스 애니 'K팝 데몬 헌터스'와 협업해 낸 신라면 컵의 조이(Zoey) 에디션. 맛은 오리지널 신라면 매운 소고기 국물 그대로이고, 컵에는 조이 아트워크를 입혔다. 75g(2.64oz) 300kcal·나트륨 1,200mg. 상온수로 선까지 채워 전자레인지 1,000W 3분. 월마트 $1.62·인스타카트 $1.68.",
         en="Nongshim USA's Zoey edition of the Shin Ramyun cup, a tie-in with the Netflix animated film K-Pop Demon Hunters. The flavour is the original spicy beef Shin Ramyun; the cup carries Zoey's artwork. 75 g (2.64 oz), 300 kcal, 1,200 mg sodium. Fill to the line with room-temperature water and microwave at 1,000 W for 3 minutes. $1.62 at Walmart, $1.68 on Instacart.",
         zh="农心美国与Netflix动画《K-Pop 猎魔女团》合作推出的辛拉面杯 Zoey 版。味道就是原版辛辣牛肉辛拉面，杯身印有 Zoey 图案。75克（2.64盎司）、300千卡、钠1,200毫克。加常温水至刻度线，微波炉1,000W加热3分钟。沃尔玛1.62美元，Instacart 1.68美元。",
         ja="農心米国がNetflixアニメ『K-POP DEMON HUNTERS』とコラボした辛ラーメンカップのゾイ版。味はオリジナルの辛い牛肉スープのまま、カップにゾイのアートワークをあしらった。75g（2.64oz）・300kcal・ナトリウム1,200mg。常温の水を線まで注ぎ、電子レンジ1,000Wで3分。ウォルマート$1.62、Instacart $1.68。",
         th="ชินรามยอนถ้วยรุ่นโซอี้ของนงชิมสหรัฐฯ ร่วมมือกับภาพยนตร์แอนิเมชัน K-Pop Demon Hunters รสชาติเหมือนชินรามยอนเนื้อเผ็ดต้นตำรับ ถ้วยพิมพ์ลายโซอี้ 75 กรัม (2.64 ออนซ์) 300 กิโลแคลอรี โซเดียม 1,200 มก. เติมน้ำอุณหภูมิห้องถึงขีด ไมโครเวฟ 1,000W 3 นาที วอลมาร์ท $1.62, Instacart $1.68",
         vi="Shin Ramyun Zoey của Nongshim Mỹ hợp tác với phim hoạt hình Netflix K-Pop Demon Hunters. Hương vị là Shin Ramyun thịt bò cay nguyên bản, vỏ cốc in hình Zoey. 75 g (2.64 oz), 300 kcal, natri 1.200 mg. Châm nước nhiệt độ phòng đến vạch, quay lò vi sóng 1.000W 3 phút. Walmart $1,62, Instacart $1,68.",
         es="Edición Zoey del vaso Shin Ramyun de Nongshim EE. UU., en colaboración con la película animada de Netflix K-Pop Demon Hunters. El sabor es el Shin Ramyun picante de res original; el vaso lleva el arte de Zoey. 75 g (2.64 oz), 300 kcal, 1.200 mg de sodio. Llenar hasta la línea con agua a temperatura ambiente y calentar 3 minutos a 1.000 W. 1,62 $ en Walmart, 1,68 $ en Instacart."),
       points=dict(ko=["농심 미국 × 'K팝 데몬 헌터스' 조이 에디션", "오리지널 신라면 매운 소고기 국물", "75g 300kcal·나트륨 1,200mg, $1.68"],
                   en=["Nongshim USA x K-Pop Demon Hunters Zoey edition", "Original Shin Ramyun spicy beef broth", "75 g, 300 kcal, 1,200 mg sodium; $1.68"]),
       reviews=[("K팝팬", 4, 3, "컵 디자인이 예쁘고 맛은 신라면 그대로예요.", "Lovely cup art and the same Shin taste."),
                ("미국아시안마트", 4, 3, "월마트에서 쉽게 사요.", "Easy to find at Walmart."),
                ("라면탐정", 4, 3, "전자레인지 3분이면 먹기 편해요.", "Microwave 3 minutes — very convenient.")]),

  dict(id="nongshim-kpdh-zoey-burger-hero-us", ko="농심 K팝 데몬 헌터스 신라면 조이 버거 히어로 (미국)",
       en="Nongshim K-Pop Demon Hunters Shin Ramyun Zoey Burger Hero (US)",
       brand_ko="농심", brand_en="Nongshim", country="US", cat="soup", formats=["cup"],
       poster="images/nongshim-kpdh-zoey-burger-hero-us.jpg", posterFrom="월드마켓 제품컷", tone="#1E6B45",
       taste=dict(heat=3, salt=5, savor=5, nutty=2, sweet=3, body=4, noodle=3, arom=5),
       price=dict(bag=None, cup=3.49), released="",
       desc=dict(
         ko="농심 미국이 'K팝 데몬 헌터스'와 협업한 조이(Zoey)의 버거 히어로(Burger Hero) 컵. 고기를 넣지 않고 갓 구운 햄버거의 풍미를 살린 매콤한 버거맛 스프에 '인공 햄버거 고기' 건더기, 별첨 스프 두 봉지가 들어간다. 95g(3.35oz), 나트륨 1,530mg. 상온수로 선까지 채워 전자레인지 1,000W 3분 30초. 권장소비자가 $3.49(월드마켓 $3.99). 열량 미확인.",
         en="Zoey's Burger Hero cup from Nongshim USA's K-Pop Demon Hunters collaboration. A spicy burger-flavoured soup that captures a freshly grilled hamburger without any meat, with 'artificial hamburger meat' flakes and two separate broth packets. 95 g (3.35 oz), 1,530 mg sodium. Fill to the line with room-temperature water and microwave at 1,000 W for 3.5 minutes. MSRP $3.49 (World Market $3.99). Calories not confirmed.",
         zh="农心美国与《K-Pop 猎魔女团》合作的 Zoey 汉堡英雄（Burger Hero）杯。不含肉却还原现烤汉堡风味的辛辣汤底，配“人造汉堡肉”粒和两包调料。95克（3.35盎司）、钠1,530毫克。加常温水至刻度线，微波炉1,000W加热3分30秒。建议零售价3.49美元（World Market 3.99美元）。热量未确认。",
         ja="農心米国が『K-POP DEMON HUNTERS』とコラボしたゾイの「バーガーヒーロー」カップ。肉を使わずに焼きたてハンバーガーの風味を表現した辛口バーガー味スープに、「人工ハンバーガー肉」かやくと別添スープ2袋。95g（3.35oz）・ナトリウム1,530mg。常温の水を線まで注ぎ、電子レンジ1,000Wで3分30秒。希望小売価格$3.49（ワールドマーケット$3.99）。カロリーは未確認。",
         th="ถ้วยเบอร์เกอร์ฮีโร่ของโซอี้จากคอลแลป K-Pop Demon Hunters ของนงชิมสหรัฐฯ ซุปเบอร์เกอร์รสเผ็ดที่จำลองรสเบอร์เกอร์ย่างสดโดยไม่ใส่เนื้อ พร้อมเนื้อเบอร์เกอร์เทียมและซองซุปแยก 2 ซอง 95 กรัม (3.35 ออนซ์) โซเดียม 1,530 มก. เติมน้ำถึงขีด ไมโครเวฟ 1,000W 3.5 นาที ราคาแนะนำ $3.49 (World Market $3.99) แคลอรีไม่ยืนยัน",
         vi="Cốc Burger Hero của Zoey trong cộng tác K-Pop Demon Hunters của Nongshim Mỹ. Nước dùng vị burger cay tái hiện hamburger mới nướng mà không dùng thịt, kèm 'thịt burger nhân tạo' và hai gói nước dùng riêng. 95 g (3.35 oz), natri 1.530 mg. Châm nước đến vạch, quay lò vi sóng 1.000W 3,5 phút. Giá đề xuất $3,49 (World Market $3,99). Calo chưa xác nhận.",
         es="Vaso Burger Hero de Zoey en la colaboración K-Pop Demon Hunters de Nongshim EE. UU. Caldo sabor hamburguesa picante que reproduce una hamburguesa recién asada sin carne, con trocitos de «carne de hamburguesa artificial» y dos sobres de caldo aparte. 95 g (3.35 oz), 1.530 mg de sodio. Llenar hasta la línea y calentar 3,5 minutos a 1.000 W. PVP 3,49 $ (World Market 3,99 $). Calorías no confirmadas."),
       points=dict(ko=["농심 미국 × 'K팝 데몬 헌터스' 조이 버거 히어로", "고기 없이 구운 햄버거 풍미의 매콤 스프", "95g·나트륨 1,530mg, $3.49"],
                   en=["Nongshim USA x K-Pop Demon Hunters Zoey Burger Hero", "Meat-free grilled hamburger flavour, spicy", "95 g, 1,530 mg sodium; $3.49"]),
       reviews=[("버거라면팬", 4, 3, "햄버거 냄새가 진짜 나서 신기해요.", "It really smells like a burger — surprising."),
                ("K팝팬", 4, 2, "컵 디자인이 귀엽고 소장할 만해요.", "Cute cup — worth keeping."),
                ("라면탐정", 3, 3, "국물이 조금 짜고 열량은 안 적혀 있어요.", "A bit salty; no calories listed.")]),

  dict(id="cj-ohya-mi-goreng-creamy-pedas-id", ko="CJ 오야! 미고랭 크리미 뻐다스 (인도네시아)",
       en="CJ Ohya! Mi Goreng Creamy Pedas (Indonesia)",
       brand_ko="CJ제일제당", brand_en="CJ CheilJedang", country="ID", cat="stir", formats=["bag"],
       poster="images/cj-ohya-mi-goreng-creamy-pedas-id.jpg", posterFrom="ASTRO 제품컷", tone="#D63384",
       taste=dict(heat=3, salt=4, savor=4, nutty=2, sweet=3, body=4, noodle=4, arom=3),
       price=dict(bag=5700, cup=None), released="2026-12",
       desc=dict(
         ko="CJ푸드 인도네시아가 2026년 12월 새로 선보인 한국식 인스턴트 라면 브랜드 '오야!(Ohya!)'의 볶음면. 부드러운 크림 소스에 매콤함을 더한 '크리미 뻐다스(Creamy Pedas)'로, 쫄깃한 면에 진한 소스가 잘 붙는다. 75g. 알파마트·인도마레·ASTRO에서 판매. Rp5,700(정상가, ASTRO 세일 Rp4,500). 열량·나트륨 미확인.",
         en="The stir-fried noodle of Ohya!, CJ Foods Indonesia's Korean-inspired instant noodle brand launched in December 2026. 'Creamy Pedas' pairs a smooth creamy sauce with a spicy kick that clings to the springy noodles. 75 g. Sold at Alfamart, Indomaret and ASTRO. Rp5,700 (regular; Rp4,500 on ASTRO sale). Calories and sodium not confirmed.",
         zh="CJ食品印尼公司于2026年12月推出的韩式方便面新品牌“Ohya!”的炒面。“Creamy Pedas”在顺滑奶油酱中加入辣味，酱汁紧裹弹牙面条。75克。Alfamart、Indomaret及ASTRO有售。Rp5,700（正常价，ASTRO特价Rp4,500）。热量、钠未确认。",
         ja="CJフーズ・インドネシアが2026年12月に立ち上げた韓国風インスタント麺ブランド「Ohya!」の焼きそば。なめらかなクリームソースに辛みを加えた「クリーミー・プダス」で、濃厚なソースがもちもち麺によく絡む。75g。アルファマート、インドマレット、ASTROで販売。Rp5,700（通常価格、ASTROセールRp4,500）。カロリー・ナトリウム未確認。",
         th="บะหมี่ผัดของแบรนด์ Ohya! แบรนด์บะหมี่กึ่งสำเร็จรูปสไตล์เกาหลีของ CJ Foods อินโดนีเซีย เปิดตัวธันวาคม 2026 “ครีมมี่เปดัส” ซอสครีมนุ่มผสมความเผ็ด เกาะเส้นหนึบ 75 กรัม วางขายที่ Alfamart, Indomaret และ ASTRO ราคา Rp5,700 (ปกติ, ลด ASTRO Rp4,500) แคลอรีและโซเดียมยังไม่ยืนยัน",
         vi="Mì xào của Ohya! — thương hiệu mì ăn liền phong cách Hàn của CJ Foods Indonesia ra mắt tháng 12/2026. 'Creamy Pedas' kết hợp sốt kem mịn với vị cay, bám đều sợi mì dai. 75 g. Bán tại Alfamart, Indomaret và ASTRO. Rp5.700 (giá thường; giảm còn Rp4.500 tại ASTRO). Calo và natri chưa xác nhận.",
         es="Fideos salteados de Ohya!, la marca de fideos instantáneos de inspiración coreana que CJ Foods Indonesia lanzó en diciembre de 2026. «Creamy Pedas» combina una salsa cremosa y suave con un toque picante que se adhiere a los fideos elásticos. 75 g. A la venta en Alfamart, Indomaret y ASTRO. Rp5.700 (normal; Rp4.500 en oferta ASTRO). Calorías y sodio sin confirmar."),
       points=dict(ko=["CJ푸드 인도네시아 새 브랜드 '오야!'", "크리미 소스 + 매운맛 볶음면", "75g, Rp5,700(정상가)"],
                   en=["CJ Foods Indonesia's new brand Ohya!", "Creamy sauce with a spicy kick, stir-fried noodle", "75 g, Rp5,700 regular"]),
       reviews=[("인도네시아라면팬", 4, 3, "크리미하면서 매콤한 맛이 중독성이 있어요.", "Creamy and spicy — quite addictive."),
                ("K라면수입러", 4, 2, "한국 라면 느낌이 나는 볶음면이에요.", "A stir-fried noodle with a Korean feel."),
                ("라면탐정", 3, 3, "영양정보는 아직 확인되지 않았어요.", "Nutrition info is not confirmed yet.")]),

  dict(id="cj-ohya-mi-kuah-kaldu-tulang-sapi-pedas-id", ko="CJ 오야! 미쿠아 칼두 툴랑 사피 뻐다스 (인도네시아)",
       en="CJ Ohya! Mi Kuah Kaldu Tulang Sapi Pedas (Indonesia)",
       brand_ko="CJ제일제당", brand_en="CJ CheilJedang", country="ID", cat="soup", formats=["bag"],
       poster="images/cj-ohya-mi-kuah-kaldu-tulang-sapi-pedas-id.jpg", posterFrom="ASTRO 제품컷", tone="#D96B1E",
       taste=dict(heat=4, salt=4, savor=5, nutty=2, sweet=1, body=5, noodle=4, arom=4),
       price=dict(bag=4800, cup=None), released="2026-12",
       desc=dict(
         ko="CJ푸드 인도네시아의 새 라면 브랜드 '오야!'의 국물면. 진하고 묵직한 소고기뼈 육수에 매콤한 고추 향을 더해 얼큰하고 개운한 맛을 냈다. 67g. 알파마트·인도마레·ASTRO에서 판매. Rp4,800(정상가, ASTRO 세일 Rp3,800). 열량·나트륨 미확인.",
         en="The soup noodle of Ohya!, CJ Foods Indonesia's new Korean-inspired instant noodle brand. A rich, heavy beef-bone broth with a warm chilli kick, savoury and refreshing. 67 g. Sold at Alfamart, Indomaret and ASTRO. Rp4,800 (regular; Rp3,800 on ASTRO sale). Calories and sodium not confirmed.",
         zh="CJ食品印尼公司新品牌“Ohya!”的汤面。浓郁醇厚的牛骨汤加入辣椒香，香辣爽口。67克。Alfamart、Indomaret及ASTRO有售。Rp4,800（正常价，ASTRO特价Rp3,800）。热量、钠未确认。",
         ja="CJフーズ・インドネシアの新ブランド「Ohya!」の汁麺。濃厚でコクのある牛骨スープに唐辛子の辛みを加え、ピリッとさわやかな味わいに仕上げた。67g。アルファマート、インドマレット、ASTROで販売。Rp4,800（通常価格、ASTROセールRp3,800）。カロリー・ナトリウム未確認。",
         th="บะหมี่น้ำของ Ohya! แบรนด์ใหม่ของ CJ Foods อินโดนีเซีย น้ำซุปกระดูกวัวเข้มข้นกลมกล่อม เติมความเผ็ดของพริก ให้รสเผ็ดร้อนสดชื่น 67 กรัม วางขายที่ Alfamart, Indomaret และ ASTRO ราคา Rp4,800 (ปกติ, ลด ASTRO Rp3,800) แคลอรีและโซเดียมยังไม่ยืนยัน",
         vi="Mì nước của Ohya! — thương hiệu mới của CJ Foods Indonesia. Nước dùng xương bò đậm đà, thêm vị cay ấm của ớt, vừa cay vừa thanh. 67 g. Bán tại Alfamart, Indomaret và ASTRO. Rp4.800 (giá thường; giảm còn Rp3,800 tại ASTRO). Calo và natri chưa xác nhận.",
         es="Fideos con caldo de Ohya!, la nueva marca de CJ Foods Indonesia. Un caldo de hueso de res rico y contundente con un toque cálido de chile, sabroso y refrescante. 67 g. A la venta en Alfamart, Indomaret y ASTRO. Rp4.800 (normal; Rp3.800 en oferta ASTRO). Calorías y sodio sin confirmar."),
       points=dict(ko=["CJ푸드 인도네시아 새 브랜드 '오야!'", "소고기뼈 육수 + 매콤한 고추", "67g, Rp4,800(정상가)"],
                   en=["CJ Foods Indonesia's new brand Ohya!", "Beef-bone broth with chilli heat", "67 g, Rp4,800 regular"]),
       reviews=[("인도네시아라면팬", 4, 4, "국물이 진하고 칼칼해서 좋아요.", "Rich and nicely spicy broth."),
                ("K라면수입러", 4, 3, "사발면보다 진한 국물이에요.", "A deeper broth than the usual cup noodle."),
                ("라면탐정", 3, 4, "영양정보는 아직 확인되지 않았어요.", "Nutrition info is not confirmed yet.")]),

  dict(id="taiwan-ttl-guai-five-spice-teppan-dry-noodle", ko="대만주×구아이 5향 철판풍 건면",
       en="TTL x Kuai Kuai Five-Spice Teppan Dry Noodle",
       brand_ko="대만주×구아이", brand_en="TTL x Kuai Kuai", country="TW", cat="stir", formats=["cup"],
       poster="images/taiwan-ttl-guai-five-spice-teppan-dry-noodle.jpg", posterFrom="ETtoday 보도사진 크롭(컵면)", tone="#E0A800",
       taste=dict(heat=2, salt=4, savor=5, nutty=3, sweet=2, body=4, noodle=4, arom=5),
       price=dict(bag=None, cup=49), released="2026-11",
       desc=dict(
         ko="대만 편의점 패밀리마트 전점 단독 판매하는 컵 건면. 국민 스낵 '구아이(乖乖)'의 간판인 5향(五香) 맛을 건면에 담고, 대만주(台酒)가 만든 요리용 진(極琴酒) 패킷을 함께 넣었다. 리쿰키 굴소스·흑후추소스로 철판 볶음의 불맛을 냈고, 면에는 땅콩버터·새우장·감초 등이 들어간다. NT$49. 중량·열량·나트륨 미확인.",
         en="A dry noodle cup sold exclusively at FamilyMart stores in Taiwan. The five-spice flavour of the cult snack Kuai Kuai is turned into dry noodles, with a cooking gin packet from Taiwan Tobacco & Liquor (TTL). Lee Kum Kee oyster sauce and black pepper sauce give a teppan-seared flavour, with peanut butter, shrimp paste and liquorice in the seasoning. NT$49. Net weight, calories and sodium not confirmed.",
         zh="台湾全家便利商店全店独家销售的杯装干面。把国民零食“乖乖”招牌的五香味做成干面，并附上台酒特制的料理琴酒包。以李锦记素蚝油、黑胡椒酱呈现铁板焦香，酱料里含花生酱、虾酱、甘草等。NT$49。重量、热量、钠未确认。",
         ja="台湾のファミリーマート全店限定で販売するカップ乾麺。国民的スナック「乖乖（クアイクアイ）」の看板・五香味を乾麺にし、台湾煙酒（台酒）特製の料理用ジン包みを添えた。李錦記のオイスターソースと黒こしょうソースで鉄板の香ばしさを出し、ピーナッツバター・エビ醤・甘草などが入る。NT$49。内容量・カロリー・ナトリウム未確認。",
         th="บะหมี่แห้งถ้วยกึ่งสำเร็จรูป ขายเฉพาะFamilymartทั่วไต้หวัน รสห้าสมุนไพรเอกลักษณ์ของขนม “กัวไก” พร้อมซองจินสำหรับปรุงอาหารจากไต้หวันทูแบคโค (TTL) ซอสหอยนางรมและซอสพริกไทยดำลีกुमกีให้กลิ่นกระทะร้อน ใส่เนยถั่ว กะปิ และชะเอม NT$49 น้ำหนัก แคลอรี โซเดียมยังไม่ยืนยัน",
         vi="Mì khô đựng cốc bán độc quyền tại FamilyMart Đài Loan. Vị ngũ vị của snack 'Kuai Kuai' được làm thành mì khô, kèm gói rượu gin nấu ăn của TTL. Sốt hàu Lee Kum Kee và sốt tiêu đen tạo hương áp chảo, nước sốt có bơ đậu phộng, mắm tôm, cam thảo. NT$49. Khối lượng, calo, natri chưa xác nhận.",
         es="Vaso de fideos secos exclusivo de las tiendas FamilyMart de Taiwán. El sabor a cinco especias del snack de culto Kuai Kuai se convierte en fideos secos, con un sobre de ginebra para cocinar de Taiwan Tobacco & Liquor (TTL). La salsa de ostras Lee Kum Kee y la de pimienta negra dan sabor a plancha, con mantequilla de cacahuete, pasta de gambas y regaliz. NT$49. Peso, calorías y sodio sin confirmar."),
       points=dict(ko=["대만 패밀리마트 단독 컵 건면", "'구아이' 5향 맛 + 대만주 요리용 진 패킷", "NT$49, 중량·열량·나트륨 미확인"],
                   en=["FamilyMart Taiwan exclusive dry noodle cup", "Kuai Kuai five-spice flavour + TTL cooking gin", "NT$49; weight, calories and sodium unconfirmed"]),
       reviews=[("대만과자팬", 4, 3, "구아이 5향 냄새가 그대로 나서 신기해요.", "It really smells like Kuai Kuai five-spice."),
                ("건면러버", 4, 2, "면이 탱글하고 소스가 짭짤달콤해요.", "Springy noodles with a savoury-sweet sauce."),
                ("라면탐정", 3, 3, "진 패킷은 향만 살짝 더하는 정도예요.", "The gin packet just adds a faint aroma.")]),
]

NAMES = {
  "ottogi-cupnoodle-tomyum-rice-noodle": {"zh": "不倒翁 杯面 冬阴功汤 米线", "ja": "オットギ カップヌードル トムヤムクン ライスヌードル", "th": "ออตโตกิ คัพนูดเดิล ทอมยำกุ้ง เส้นข้าว", "vi": "Mì gạo Tom Yum Kung Cup Noodle Ottogi", "es": "Fideos de arroz Tom Yum Kung Cup Noodle de Ottogi"},
  "cu-heyroo-ramyeon-deuktem": {"zh": "CU HEYROO 实惠拉面", "ja": "CU HEYROO お得ラーメン", "th": "บะหมี่ซอง CU HEYROO รุ่นคุ้มค่า", "vi": "Mì gói tiết kiệm CU HEYROO", "es": "Fideos económicos CU HEYROO"},
  "nissin-ufo-oomori-bukkkoi-buta-ninniku-shoyu": {"zh": "日清 炒面 U.F.O. 大盛 浓郁 无汤猪肉蒜香酱油", "ja": "日清焼そばU.F.O.大盛 ぶっ濃い 汁なし豚ニンニク醤油", "th": "นิสชิน ยากิโซบะ U.F.O. ใหญ่พิเศษ บุคโคอิ หมู-กระเทียม โชยุแห้ง", "vi": "Nissin Yakisoba U.F.O. Oomori Bukkoi Thịt Heo Tỏi Shoyu Không Nước", "es": "Nissin Yakisoba U.F.O. Oomori Bukkoi Cerdo y Ajo Shoyu Sin Caldo"},
  "myojo-wakashachiya-koku-uma-curry-udon": {"zh": "明星 若鲱家 浓郁咖喱乌冬面", "ja": "明星 若鯱家 コク旨カレーうどん", "th": "เมียวโจ วาคาชาจิยะ คุ้มเข้ม ข้าวเหนียวแกงกะหรี่", "vi": "Mì udon cà ri đậm đà Wakashachiya Myojo", "es": "Udon al curry Wakashachiya de Myojo"},
  "acecook-konshin-ippin-tokusei-wantan-miso-oomori": {"zh": "Acecook 匠心极品 特制云吞味噌拉面 大份", "ja": "エースコック 渾身の逸品 特製ワンタンみそラーメン 大盛り", "th": "เอซคุก คอนชินโนอิปปิน ราเมนมิโซะเกี๊ยวพิเศษ ใหญ่พิเศษ", "vi": "Mì miso hoành thánh đặc biệt Konshin no Ippin Oomori Acecook", "es": "Ramen miso con wontón especial Konshin no Ippin Oomori de Acecook"},
  "maruchan-qtta-kankoku-rose-cream": {"zh": "Maruchan QTTA 韩式玫瑰奶油味", "ja": "マルちゃん MARUCHAN QTTA 韓国風ロゼクリーム味", "th": "มารุจัง MARUCHAN QTTA รสโรเซ่ครีมสไตล์เกาหลี", "vi": "Maruchan QTTA vị kem hồng phong cách Hàn Quốc", "es": "Maruchan QTTA sabor crema rosé estilo coreano"},
  "maruchan-shinjun-ya-honjo-kinjiki-tori-chuka": {"zh": "Maruchan 新旬屋本店 金色鸡中华面", "ja": "マルちゃん 新旬屋本店 金色の鶏中華", "th": "มารุจัง ชินชุนยะ ฮงเท็น ทอริจูกะ ทองคำ", "vi": "Maruchan Shinjunya Honten Tori Chuka vàng kim", "es": "Maruchan Shinjunya Honten Tori Chuka dorado"},
  "nongshim-kpdh-shin-ramyun-zoey-us": {"zh": "农心 K-Pop 猎魔女团 辛拉面 Zoey（美国）", "ja": "農心 K-POP DEMON HUNTERS 辛ラーメン ゾイ（米国）", "th": "นงชิม K-Pop Demon Hunters ชินรามยอน โซอี้ (สหรัฐฯ)", "vi": "Shin Ramyun Zoey K-Pop Demon Hunters Nongshim (Mỹ)", "es": "Shin Ramyun Zoey K-Pop Demon Hunters de Nongshim (EE. UU.)"},
  "nongshim-kpdh-zoey-burger-hero-us": {"zh": "农心 K-Pop 猎魔女团 辛拉面 Zoey 汉堡英雄（美国）", "ja": "農心 K-POP DEMON HUNTERS 辛ラーメン ゾイ バーガーヒーロー（米国）", "th": "นงชิม K-Pop Demon Hunters ชินรามยอน โซอี้ เบอร์เกอร์ฮีโร่ (สหรัฐฯ)", "vi": "Shin Ramyun Zoey Burger Hero K-Pop Demon Hunters Nongshim (Mỹ)", "es": "Shin Ramyun Zoey Burger Hero K-Pop Demon Hunters de Nongshim (EE. UU.)"},
  "cj-ohya-mi-goreng-creamy-pedas-id": {"zh": "CJ Ohya! 炒面 奶油辣味（印度尼西亚）", "ja": "CJ Ohya! ミーゴレン クリーミースパイシー（インドネシア）", "th": "CJ Ohya! มี่โกเร็ง ครีมมี่เผ็ด (อินโดนีเซีย)", "vi": "Mì xào Ohya! Creamy Pedas của CJ (Indonesia)", "es": "Mi goreng Ohya! Creamy Pedas de CJ (Indonesia)"},
  "cj-ohya-mi-kuah-kaldu-tulang-sapi-pedas-id": {"zh": "CJ Ohya! 辣味牛骨汤面（印度尼西亚）", "ja": "CJ Ohya! ミークア カルドゥ トゥラン サピ プダス（インドネシア）", "th": "CJ Ohya! มี่กัวห์ น้ำซุปกระดูกวัวเผ็ด (อินโดนีเซีย)", "vi": "Mì nước Ohya! Nước dùng xương bò cay của CJ (Indonesia)", "es": "Sopa Ohya! Caldo de hueso de res picante de CJ (Indonesia)"},
  "taiwan-ttl-guai-five-spice-teppan-dry-noodle": {"zh": "台酒×乖乖 5香鐵板風味乾麵", "ja": "台酒×乖乖 5香鉄板風味乾麺", "th": "ไต้หวันทูแบคโค×กัวไก บะหมี่แห้งรสห้าสมุนไพรกระทะร้อน", "vi": "Mì khô ngũ vị teppan TTL × Kuai Kuai", "es": "Fideos secos cinco especias teppan TTL × Kuai Kuai"},
}

BRANDS = {
  "대만주×구아이": {"zh": "台酒×乖乖", "ja": "台酒×乖乖", "th": "ไต้หวันทูแบคโค×กัวไก", "vi": "TTL × Kuai Kuai", "es": "TTL × Kuai Kuai"},
}

UI = {
  "pkP100KcalLow": {"zh": "每100克低热量", "ja": "100gあたり低カロリー", "th": "แคลอรีต่ำต่อ 100 กรัม", "vi": "Ít calo trên 100 g", "es": "Bajo en calorías por 100 g"},
  "pkP100NaLow": {"zh": "每100克低钠", "ja": "100gあたり低ナトリウム", "th": "โซเดียมต่ำต่อ 100 กรัม", "vi": "Ít natri trên 100 g", "es": "Bajo en sodio por 100 g"},
  "pkP100Tip": {"zh": "每100克350千卡以下", "ja": "100gあたり350kcal以下", "th": "ไม่เกิน 350 กิโลแคลอรีต่อ 100 กรัม", "vi": "Tối đa 350 kcal/100 g", "es": "350 kcal o menos por 100 g"},
  "pkP100NaTip": {"zh": "每100克1,200毫克以下", "ja": "100gあたり1,200mg以下", "th": "ไม่เกิน 1,200 มก. ต่อ 100 กรัม", "vi": "Tối đa 1.200 mg/100 g", "es": "1.200 mg o menos por 100 g"},
}

DIST_BADGE = {
  "ko": "650종 돌파", "en": "Past 650",
  "zh": "突破650种", "ja": "650種突破", "th": "เกิน 650 ชนิด", "vi": "Vượt 650 loại", "es": "Más de 650",
}
