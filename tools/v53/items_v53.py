# -*- coding: utf-8 -*-
"""v53 신규 13종 데이터 (2026-12-28 확인분).

국내 3종(오뚜기 저당 라인 2 + 세븐일레븐 한일 신상 1):
  오뚜기 LIGHT&JOY 당을 줄인 컵누들 로제맛 (51g 155kcal·나트륨 790mg·1,680원·2026-05-18)
  오뚜기 LIGHT&JOY 당을 줄인 컵누들 매콤찜닭맛 (45g 135kcal·나트륨 500mg·1,680원·2026-05-18)
  한일 진한 사골 떡칼국수 (세븐일레븐·2026-12-20 공식 목록 등록·4,700원·2인 500g·열량/나트륨 미확인)
일본 5종(2026-11~2027-01 신제품, 나트륨은 日 食塩相当量(g)×393 환산):
  마루짱 がんばれ!受験生 いりこだしうどん (76g(면 66g) 335kcal·염분 4.5g=1,769mg·248엔·2027-01-01)
  마루짱 がんばれ!受験生 麺づくり いりこだし醤油 (92g(면 65g) 291kcal·염분 5.1g=2,004mg·248엔·2027-01-01)
  에이스콕 타테롱 わかめ番長 にんにくしょうゆ味ラーメン (97g(면 70g) 373kcal·염분 7.0g=2,751mg·298엔·2026-12-21)
  산요식품 ほたて日和監修 ほたてチャウダー味ヌードル (99g(면 70g) 432kcal·염분 5.6g=2,201mg·288엔·2026-12-01·패밀리마트 한정)
  산요식품 サッポロ一番 Ramen翡翠監修 地鶏だし塩らーめん (92g(면 70g) 427kcal·염분 5.7g=2,240mg·288엔·2026-11-03·로손 한정)
해외 5종:
  닛신 컵누들 텍사스 BBQ (미국·85g 380kcal·1,320mg·$1.18·2026-06-09·월마트 한정)
  닛신 컵누들 레몬 페퍼 윙 (미국·85g 380kcal·1,230mg·$1.18·2026-01-21·월마트 한정)
  마루짱 골드 스파이시 크리미 치킨 (미국·94.6g 360kcal·1,720mg·약 $2.40·2026-04·출시일 미확인)
  통일 大補帖 煸薑麻油雞細麵 (대만·204g 573kcal·2,077mg·NT$89·2026-04·출시일 미확인)
  인도미 하입 아비스 미 냐멕 방라데세 카리 (인도네시아·80g 380kcal·1,010mg·Rp3,200·2025-06-01)

확인되지 않은 값(열량·나트륨·중량·출시일 등)은 비워 둔다.
"""

ITEMS = [
  # ---------------------------------------------------------------
  # 국내 3종
  # ---------------------------------------------------------------
  dict(id="ottogi-light-cupnoodle-rose", ko="오뚜기 LIGHT&JOY 당을 줄인 컵누들 로제맛",
       en="Ottogi LIGHT&JOY Reduced-Sugar Cup Noodle Rosé",
       brand_ko="오뚜기", brand_en="Ottogi", country="KR", cat="stir", formats=["cup"],
       poster="images/ottogi-light-cupnoodle-rose.jpg", posterFrom="이마트 에브리데이 제품컷", tone="#E0603A",
       taste=dict(heat=3, salt=3, savor=3, nutty=1, sweet=2, body=2, noodle=2, arom=2),
       price=dict(bag=None, cup=1680), released="2026-05-18",
       desc=dict(
         ko="LIGHT&JOY 라인의 '당을 줄인 컵누들' 로제맛. 2026년 5월 18일 정식 출시(5월 11~14일 사전예약). 기존 컵누들 로제맛보다 당 함량을 30% 이상, 칼로리를 15kcal 낮추고 느끼함은 덜어 깔끔한 매운맛을 더한 매콤 꾸덕한 로제떡볶이 맛이다. 기름에 튀기지 않은 녹두 당면 컵면으로 전자레인지 조리도 된다. 51g 155kcal·나트륨 790mg(40%). 이마트 에브리데이·롯데마트 제타 1,680원(온라인 최저 1,580원).",
         en="The Rosé flavour of LIGHT&JOY's Reduced-Sugar Cup Noodle, officially launched on 18 May 2026 (pre-orders 11–14 May). Against the original Cup Noodle Rosé it cuts sugars by over 30% and 15 kcal, with less richness and a cleaner heat for a spicy, gooey rosé tteokbokki taste. Unfried mung-bean glass noodles in a cup; microwave-safe too. 51 g, 155 kcal, 790 mg sodium (40%). ₩1,680 at Emart Everyday and Lotte Mart Zetta (from ₩1,580 online).",
         zh="LIGHT&JOY系列的减糖杯面玫瑰味。2026年5月18日正式上市（5月11日至14日预售）。与原版杯面玫瑰味相比糖类减少30%以上、热量降低15千卡，减少油腻并增加清爽辣味，呈现香辣浓稠的玫瑰炒年糕风味。非油炸绿豆粉丝杯面，也可微波炉加热。51克、155千卡、钠790毫克（40%）。易买得Everyday与乐天玛特Zetta售价1,680韩元（线上最低1,580韩元）。",
         ja="LIGHT&JOY「糖質を抑えたカップヌードル」ロゼ味。2026年5月18日正式発売（5月11〜14日予約販売）。既存のカップヌードルロゼ味より糖類30%以上・15kcal減で、しつこさを抑えてすっきりした辛さを加えた、辛口で濃厚なロゼトッポッキ味。ノンフライの緑豆春雨カップ麺で電子レンジ調理も可能。51g・155kcal・ナトリウム790mg（40%）。イーマートエブリデイ・ロッテマートゼッタで1,680ウォン（オンライン最安1,580ウォン）。",
         th="รสโรเซ่ของคัพนู้ดเดิลลดน้ำตาล LIGHT&JOY เปิดตัวอย่างเป็นทางการ 18 พฤษภาคม 2026 (พรีออเดอร์ 11–14 พฤษภาคม) เทียบกับรสโรเซ่เดิมลดน้ำตาลมากกว่า 30% แคลอรีลง 15 กิโลแคลอรี ลดความมันและเพิ่มความเผ็ดสะอาด รสต๊อกบกกีโรเซ่เผ็ดเข้มข้น เส้นถั่วเขียวไม่ทอด 51 กรัม 155 กิโลแคลอรี โซเดียม 790 มก. (40%) อีมาร์ทเอฟเวอร์เดย์และโลตต์มาร์ทเซตตา 1,680 วอน (ออนไลน์ต่ำสุด 1,580 วอน)",
         vi="Vị Rosé của Cup Noodle giảm đường LIGHT&JOY, ra mắt chính thức ngày 18/5/2026 (đặt trước 11–14/5). So với vị Rosé gốc, giảm hơn 30% đường và 15 kcal, bớt béo và thêm vị cay trong trẻo cho hương vị tteokbokki sốt rosé cay đặc sánh. Mì miến đậu xanh không chiên, dùng được lò vi sóng. 51 g, 155 kcal, natri 790 mg (40%). Giá 1.680 won tại Emart Everyday và Lotte Mart Zetta (thấp nhất 1.580 won online).",
         es="El sabor Rosé del Cup Noodle Reducido en Azúcar de LIGHT&JOY, lanzado oficialmente el 18 de mayo de 2026 (reservas del 11 al 14 de mayo). Frente al Cup Noodle Rosé original reduce los azúcares más de un 30% y 15 kcal, con menos pesadez y un picante más limpio para un sabor a tteokbokki rosé picante y cremoso. Fideos de judía mungo sin freír, aptos para microondas. 51 g, 155 kcal, 790 mg de sodio (40%). 1.680 wones en Emart Everyday y Lotte Mart Zetta (desde 1.580 wones en línea)."),
       points=dict(ko=["오뚜기 LIGHT&JOY 당을 줄인 컵누들 로제맛, 2026-05-18 출시", "당 30% 이상·15kcal 낮춘 로제떡볶이 맛", "51g 155kcal·나트륨 790mg, 1,680원"],
                   en=["LIGHT&JOY Reduced-Sugar Cup Noodle Rosé, 2026-05-18", "Over 30% less sugar, 15 kcal less; rosé tteokbokki taste", "51 g, 155 kcal, 790 mg sodium; ₩1,680"]),
       reviews=[("로제러버", 4, 2, "당이 줄어도 꾸덕한 로제 맛이 살아 있어요.", "Still creamy and rosé even with less sugar."),
                ("저당헌터", 4, 2, "155kcal라 밤에 부담이 적어요.", "Only 155 kcal — easy at night."),
                ("컵누들단골", 3, 2, "양은 적은데 맛은 진해요.", "Small portion but rich flavour.")]),

  dict(id="ottogi-light-cupnoodle-jjimdak", ko="오뚜기 LIGHT&JOY 당을 줄인 컵누들 매콤찜닭맛",
       en="Ottogi LIGHT&JOY Reduced-Sugar Cup Noodle Spicy Jjimdak",
       brand_ko="오뚜기", brand_en="Ottogi", country="KR", cat="stir", formats=["cup"],
       poster="images/ottogi-light-cupnoodle-jjimdak.jpg", posterFrom="이마트 에브리데이 제품컷", tone="#C0392B",
       taste=dict(heat=4, salt=3, savor=3, nutty=1, sweet=2, body=2, noodle=2, arom=2),
       price=dict(bag=None, cup=1680), released="2026-05-18",
       desc=dict(
         ko="LIGHT&JOY 라인의 '당을 줄인 컵누들' 매콤찜닭맛. 2026년 5월 18일 정식 출시(5월 11~14일 사전예약). 기존 컵누들 매콤찜닭맛보다 당 함량을 50% 이상, 칼로리를 10kcal 낮추고 매콤함을 강화한 안동찜닭 양념 당면 맛이다. 기름에 튀기지 않은 녹두 당면 컵면으로 전자레인지 조리도 된다. 45g 135kcal·나트륨 500mg(25%). 이마트 에브리데이·롯데마트 제타 1,680원(온라인 1,180원~).",
         en="The Spicy Jjimdak flavour of LIGHT&JOY's Reduced-Sugar Cup Noodle, officially launched on 18 May 2026 (pre-orders 11–14 May). Against the original it cuts sugars by over 50% and 10 kcal, with a hotter kick — Andong jjimdak seasoning on glass noodles. Unfried mung-bean noodles in a cup; microwave-safe too. 45 g, 135 kcal, 500 mg sodium (25%). ₩1,680 at Emart Everyday and Lotte Mart Zetta (from ₩1,180 online).",
         zh="LIGHT&JOY系列的减糖杯面香辣炖鸡味。2026年5月18日正式上市（5月11日至14日预售）。与原版香辣炖鸡味相比糖类减少50%以上、热量降低10千卡，并加强辣味，呈现安东炖鸡酱汁裹粉丝的味道。非油炸绿豆粉丝杯面，也可微波炉加热。45克、135千卡、钠500毫克（25%）。易买得Everyday与乐天玛特Zetta售价1,680韩元（线上1,180韩元起）。",
         ja="LIGHT&JOY「糖質を抑えたカップヌードル」辛口チムダク味。2026年5月18日正式発売（5月11〜14日予約販売）。既存の辛口チムダク味より糖類50%以上・10kcal減で辛さを強化した、安東チムダクの味付け春雨風。ノンフライの緑豆春雨カップ麺で電子レンジ調理も可能。45g・135kcal・ナトリウム500mg（25%）。イーマートエブリデイ・ロッテマートゼッタで1,680ウォン（オンライン1,180ウォン〜）。",
         th="รสจิมดักเผ็ดของคัพนู้ดเดิลลดน้ำตาล LIGHT&JOY เปิดตัว 18 พฤษภาคม 2026 (พรีออเดอร์ 11–14 พฤษภาคม) เทียบกับรสเดิมลดน้ำตาลมากกว่า 50% แคลอรีลง 10 กิโลแคลอรี เพิ่มความเผ็ด รสซอสจิมดักอันดงคลุกเส้นแก้ว เส้นถั่วเขียวไม่ทอด 45 กรัม 135 กิโลแคลอรี โซเดียม 500 มก. (25%) อีมาร์ทเอฟเวอร์เดย์และโลตต์มาร์ทเซตตา 1,680 วอน (ออนไลน์ 1,180 วอนขึ้นไป)",
         vi="Vị Jjimdak cay của Cup Noodle giảm đường LIGHT&JOY, ra mắt chính thức ngày 18/5/2026 (đặt trước 11–14/5). So với vị gốc, giảm hơn 50% đường và 10 kcal, cay hơn — sốt gà hầm Andong trộn miến. Mì miến đậu xanh không chiên, dùng được lò vi sóng. 45 g, 135 kcal, natri 500 mg (25%). Giá 1.680 won tại Emart Everyday và Lotte Mart Zetta (từ 1.180 won online).",
         es="El sabor Jjimdak Picante del Cup Noodle Reducido en Azúcar de LIGHT&JOY, lanzado oficialmente el 18 de mayo de 2026 (reservas del 11 al 14 de mayo). Frente al original reduce los azúcares más de un 50% y 10 kcal, con más picante: aliño de jjimdak de Andong sobre fideos translúcidos. Fideos de judía mungo sin freír, aptos para microondas. 45 g, 135 kcal, 500 mg de sodio (25%). 1.680 wones en Emart Everyday y Lotte Mart Zetta (desde 1.180 wones en línea)."),
       points=dict(ko=["오뚜기 LIGHT&JOY 당을 줄인 컵누들 매콤찜닭맛, 2026-05-18 출시", "당 50% 이상·10kcal 낮추고 매콤함 강화", "45g 135kcal·나트륨 500mg, 1,680원"],
                   en=["LIGHT&JOY Reduced-Sugar Cup Noodle Spicy Jjimdak, 2026-05-18", "Over 50% less sugar, 10 kcal less, hotter", "45 g, 135 kcal, 500 mg sodium; ₩1,680"]),
       reviews=[("찜닭팬", 4, 3, "안동찜닭 양념 맛이 꽤 나요.", "Really tastes like Andong jjimdak sauce."),
                ("다이어터", 4, 2, "135kcal에 500mg이면 부담 없어요.", "135 kcal and 500 mg sodium — light."),
                ("매운초보", 3, 2, "맵기가 은근히 셉니다.", "Spicier than it looks.")]),

  dict(id="hanil-jinhan-sagol-tteokkalguksu", ko="한일 진한 사골 떡칼국수",
       en="Hanil Rich Bone-Broth Tteok-Kalguksu",
       brand_ko="한일식품", brand_en="Hanil Foods", country="KR", cat="soup", formats=["cup"],
       poster="images/hanil-jinhan-sagol-tteokkalguksu.jpg", posterFrom="편의점도감 제품컷(세븐일레븐 공식)", tone="#C0392B",
       taste=dict(heat=1, salt=4, savor=4, nutty=1, sweet=1, body=4, noodle=4, arom=2),
       price=dict(bag=None, cup=4700), released="2026-12-20",
       desc=dict(
         ko="세븐일레븐이 2026년 12월 20일 공식 상품 목록에 올린 한일식품 간편식. 진한 사골 국물에 떡과 칼국수 면을 넣은 2인용 용기 제품(제품컷 표기 2인 500g)으로 4,700원이다. 중량·열량·나트륨은 확인되지 않았다.",
         en="A Hanil Foods meal tub listed on 7-Eleven's official product list on 20 December 2026. Rich bone-broth tteok-kalguksu with rice cakes and knife-cut noodles, a two-serving container (2 servings, 500 g on the pack), ₩4,700. Weight, calories and sodium unconfirmed.",
         zh="韩一食品的方便食品，2026年12月20日登上7-Eleven官方商品目录。浓浓牛骨汤中加入年糕与刀削面的两人份桶装产品（包装标示2人份500克），售价4,700韩元。重量、热量与钠未确认。",
         ja="2026年12月20日にセブン-イレブンの公式商品一覧に掲載されたハニル食品の簡便食。濃厚な牛骨スープに餅とカルグクス麺を入れた2人前容器（パッケージ表記2人前500g）、4,700ウォン。内容量・カロリー・ナトリウム未確認。",
         th="อาหารพร้อมรับประทานของฮานิลฟู้ดส์ ขึ้นทะเบียนในรายการสินค้าทางการของเซเว่นอีเลฟเว่นเมื่อ 20 ธันวาคม 2026 เป็นต็อกกุกซูน้ำซุปกระดูกวัวเข้มข้นใส่แป้งต็อกและเส้นมีดสำหรับ 2 ที่ (ฉลากระบุ 2 ที่ 500 กรัม) ราคา 4,700 วอน น้ำหนัก แคลอรี และโซเดียมยังไม่ยืนยัน",
         vi="Sản phẩm tiện lợi của Hanil Foods, được niêm yết trong danh mục chính thức của 7-Eleven ngày 20/12/2026. Tteok-kalguksu nước dùng xương hầm đậm đà với bánh gạo và mì cắt sợi, hộp 2 phần (nhãn ghi 2 phần 500 g), giá 4.700 won. Khối lượng, calo và natri chưa xác nhận.",
         es="Plato preparado de Hanil Foods incluido en la lista oficial de 7-Eleven el 20 de diciembre de 2026. Tteok-kalguksu en caldo de hueso intenso con pastelitos de arroz y fideos de cuchillo, envase para dos raciones (500 g para 2 en el envase), 4.700 wones. Peso, calorías y sodio sin confirmar."),
       points=dict(ko=["세븐일레븐 2026-12-20 공식 목록 등록", "한일식품 진한 사골 떡칼국수 2인 500g", "4,700원 · 열량·나트륨 미확인"],
                   en=["Listed by 7-Eleven on 2026-12-20", "Hanil rich bone-broth tteok-kalguksu, 2 servings 500 g", "₩4,700; calories and sodium unconfirmed"]),
       reviews=[("사골덕후", 4, 3, "국물이 진하고 떡이 쫄깃해요.", "Deep broth with chewy rice cakes."),
                ("칼국수파", 4, 2, "2인이면 둘이 먹기 딱 좋아요.", "Two servings is just right for two."),
                ("한끼찾기", 3, 2, "4,700원이면 무난한 한 끼예요.", "A fair meal at ₩4,700.")]),

  # ---------------------------------------------------------------
  # 일본 5종
  # ---------------------------------------------------------------
  dict(id="maruchan-ganbare-jukensei-iriko-udon", ko="마루짱 감바레! 수험생 이리코 다시 우동",
       en="Maruchan Ganbare! Examinees Iriko-Dashi Udon",
       brand_ko="마루짱", brand_en="Maruchan", country="JP", cat="soup", formats=["cup"],
       poster="images/maruchan-ganbare-jukensei-iriko-udon.jpg", posterFrom="동양수산 보도자료 PDF 내장 제품컷", tone="#E8578B",
       taste=dict(heat=1, salt=4, savor=4, nutty=1, sweet=2, body=3, noodle=4, arom=2),
       price=dict(bag=None, cup=248), released="2027-01-01",
       desc=dict(
         ko="마루짱 'がんばれ!受験生' 시리즈 18회차 상품. 2027년 1월 1일 발매, 248엔(세전). 올해 주제 'いりこで入校'에 맞춰 멸치(이리코) 다시에 가쓰오·다시마 감칠맛을 더한 간장 국물 우동이다. 76g(면 66g) 335kcal·나트륨 1,769mg(식염상당량 4.5g×393 환산). 5분.",
         en="The 18th year of Maruchan's Ganbare! Examinees series, out 1 January 2027 at ¥248 before tax. Under this year's theme 'iriko for entrance', an udon in a soy broth of dried-sardine (iriko) stock with bonito and kelp. 76 g (66 g noodles), 335 kcal, 1,769 mg sodium (4.5 g salt equivalent × 393). 5 minutes.",
         zh="Maruchan“加油！考生”系列第18弹，2027年1月1日上市，248日元（税前）。围绕今年主题“用小鱼干入学”，以沙丁鱼干高汤加入鲣鱼与昆布鲜味的酱油汤乌冬面。76克（面66克）、335千卡、钠1,769毫克（食盐相当量4.5克×393换算）。5分钟。",
         ja="マルちゃん「がんばれ！受験生」シリーズ18回目。2027年1月1日発売、248円（税別）。今年のテーマ「いりこで入校」に合わせ、いりこ出汁にかつお・昆布のうまみを合わせた醤油つゆのうどん。76g（めん66g）・335kcal・ナトリウム1,769mg（食塩相当量4.5g×393換算）。5分。",
         th="รุ่นที่ 18 ของซีรีส์ Ganbare! Examinees จากมารุจัง วางขาย 1 มกราคม 2027 ราคา 248 เยนก่อนภาษี ธีมปีนี้ 'อิริโกะเพื่อการสอบเข้า' อูด้งในน้ำซุปโชยุจากน้ำปลาเล็กตากแห้ง (อิริโกะ) ผสมรสปลาโบนิโตและสาหร่ายเคลป์ 76 กรัม (เส้น 66 กรัม) 335 กิโลแคลอรี โซเดียม 1,769 มก. (เกลือ 4.5 กรัม×393) 5 นาที",
         vi="Phần thứ 18 trong dòng Ganbare! Examinees của Maruchan, ra mắt 1/1/2027 giá 248 yên chưa thuế. Với chủ đề năm nay 'iriko để đỗ đạt', mì udon trong nước dùng tương từ cá cơm khô (iriko) kết hợp cá bào và tảo bẹ. 76 g (mì 66 g), 335 kcal, natri 1.769 mg (muối tương đương 4,5 g × 393). 5 phút.",
         es="La 18.ª edición de la serie Ganbare! Examinees de Maruchan, a la venta el 1 de enero de 2027 por 248 yenes sin impuestos. Con el tema de este año 'iriko para entrar', un udon en caldo de soja con caldo de anchoa seca (iriko), bonito y alga kelp. 76 g (66 g de fideos), 335 kcal, 1.769 mg de sodio (4,5 g de sal equivalente × 393). 5 minutos."),
       points=dict(ko=["がんばれ!受験生 시리즈 18회차, 2027-01-01·248엔", "이리코 다시 + 가쓰오·다시마 간장 우동", "76g 335kcal·나트륨 1,769mg(식염 4.5g 환산)"],
                   en=["Ganbare! Examinees 18th year, 2027-01-01, ¥248", "Iriko stock + bonito & kelp soy udon", "76 g, 335 kcal, 1,769 mg sodium (4.5 g salt eq.)"]),
       reviews=[("수험생엄마", 4, 2, "합격 기원으로 아이에게 사 줬어요.", "Bought it for my kid as a luck charm."),
                ("멸치육수파", 4, 3, "국물이 깔끔하고 감칠맛이 좋아요.", "Clean broth with nice umami."),
                ("우동덕후", 4, 2, "면이 굵고 부드러워요.", "Thick and soft udon noodles.")]),

  dict(id="maruchan-ganbare-jukensei-iriko-shoyu", ko="마루짱 감바레! 수험생 멘즈쿠리 이리코 다시 쇼유 라멘",
       en="Maruchan Ganbare! Examinees Mendukuri Iriko-Dashi Shoyu Ramen",
       brand_ko="마루짱", brand_en="Maruchan", country="JP", cat="soup", formats=["cup"],
       poster="images/maruchan-ganbare-jukensei-iriko-shoyu.jpg", posterFrom="동양수산 보도자료 PDF 내장 제품컷", tone="#E0447C",
       taste=dict(heat=1, salt=4, savor=4, nutty=1, sweet=2, body=3, noodle=4, arom=3),
       price=dict(bag=None, cup=248), released="2027-01-01",
       desc=dict(
         ko="마루짱 'がんばれ!受験生' 시리즈의 논프라이 면 '멘즈쿠리' 간장 라멘. 2027년 1월 1일 발매, 248엔(세전). 멸치(이리코) 다시에 가쓰오·고등어(사바부시) 감칠맛을 더한 어패류 간장 스프에 차슈풍 다진 고기·나루토·파. 92g(면 65g) 291kcal·나트륨 2,004mg(식염상당량 5.1g×393 환산). 4분.",
         en="The non-fried Mendukuri noodle in Maruchan's Ganbare! Examinees series, out 1 January 2027 at ¥248 before tax. A seafood soy broth of dried-sardine (iriko) stock with bonito and mackerel flakes, topped with seasoned minced meat, naruto fishcake and green onion. 92 g (65 g noodles), 291 kcal, 2,004 mg sodium (5.1 g salt equivalent × 393). 4 minutes.",
         zh="Maruchan“加油！考生”系列的非油炸面“面づくり”酱油拉面。2027年1月1日上市，248日元（税前）。沙丁鱼干高汤加入鲣鱼与青花鱼干的鱼介酱油汤，配调味肉末、鱼板与葱。92克（面65克）、291千卡、钠2,004毫克（食盐相当量5.1克×393换算）。4分钟。",
         ja="マルちゃん「がんばれ！受験生」シリーズのノンフライ麺「麺づくり」醤油ラーメン。2027年1月1日発売、248円（税別）。いりこ出汁にかつお・さばぶしのうまみを加えた魚介醤油スープに、味付挽肉・なると・ねぎ。92g（めん65g）・291kcal・ナトリウム2,004mg（食塩相当量5.1g×393換算）。4分。",
         th="เส้นไม่ทอด Mendukuri ในซีรีส์ Ganbare! Examinees จากมารุจัง วางขาย 1 มกราคม 2027 ราคา 248 เยนก่อนภาษี น้ำซุปโชยุอาหารทะเลจากปลาเล็กตากแห้งผสมปลาโบนิโตและปลาแมคเคอเรล ใส่เนื้อสับปรุงรส ปลานารุโตะ และต้นหอม 92 กรัม (เส้น 65 กรัม) 291 กิโลแคลอรี โซเดียม 2,004 มก. (เกลือ 5.1 กรัม×393) 4 นาที",
         vi="Sợi mì không chiên Mendukuri trong dòng Ganbare! Examinees của Maruchan, ra mắt 1/1/2027 giá 248 yên chưa thuế. Nước dùng tương hải sản từ cá cơm khô (iriko), cá bào và vụn cá thu, thêm thịt băm nêm, chả cá naruto và hành lá. 92 g (mì 65 g), 291 kcal, natri 2.004 mg (muối tương đương 5,1 g × 393). 4 phút.",
         es="El fideo sin freír Mendukuri de la serie Ganbare! Examinees de Maruchan, a la venta el 1 de enero de 2027 por 248 yenes sin impuestos. Caldo de soja de marisco con anchoa seca (iriko), bonito y virutas de caballa, con carne picada sazonada, naruto y cebolleta. 92 g (65 g de fideos), 291 kcal, 2.004 mg de sodio (5,1 g de sal equivalente × 393). 4 minutos."),
       points=dict(ko=["がんばれ!受験生 멘즈쿠리, 2027-01-01·248엔", "논프라이 면 + 이리코·가쓰오·사바부시 간장 스프", "92g 291kcal·나트륨 2,004mg(식염 5.1g 환산)"],
                   en=["Ganbare! Examinees Mendukuri, 2027-01-01, ¥248", "Non-fried noodles + iriko, bonito & mackerel soy broth", "92 g, 291 kcal, 2,004 mg sodium (5.1 g salt eq.)"]),
       reviews=[("논프라이파", 4, 3, "면이 쫄깃하고 국물이 깔끔해요.", "Springy noodles and a clean broth."),
                ("수험생덕후", 4, 2, "1월 1일에 꼭 찾아볼 거예요.", "Will look for it on New Year's Day."),
                ("간장러버", 4, 2, "잔치국수 같은 따뜻한 맛이에요.", "Warm taste like banquet noodles.")]),

  dict(id="acecook-tatelong-wakame-bancho-ninniku-shoyu", ko="에이스콕 타테롱 와카메番長 니니쿠 쇼유 라멘",
       en="Acecook Tatelong Wakame Bancho Garlic Shoyu Ramen",
       brand_ko="에이스콕", brand_en="Acecook", country="JP", cat="soup", formats=["cup"],
       poster="images/acecook-tatelong-wakame-bancho-ninniku-shoyu.jpg", posterFrom="에이스콕 공식 제품컷", tone="#D8B21C",
       taste=dict(heat=2, salt=5, savor=4, nutty=1, sweet=1, body=4, noodle=4, arom=3),
       price=dict(bag=None, cup=298), released="2026-12-21",
       desc=dict(
         ko="1983년생 '와카메라멘' 시리즈에서 나온 '와카메番長(두목)' 신제품. 2026년 12월 21일 발매, 298엔(세전·세븐일레븐 322엔). 컵을 덮는 넉넉한 미역에 돼지고기 베이스·마늘 강한 간장 스프에 별도 액상스프로 어패류 향을 더했다. 97g(면 70g) 373kcal·나트륨 2,751mg(식염상당량 7.0g×393 환산). 3분.",
         en="A new 'Wakame Bancho' (boss) release from the Wakame Ramen series born in 1983. Out 21 December 2026 at ¥298 before tax (¥322 at 7-Eleven). A cup topped with plenty of wakame seaweed in a pork-based, garlicky soy broth with a separate seafood liquid sachet. 97 g (70 g noodles), 373 kcal, 2,751 mg sodium (7.0 g salt equivalent × 393). 3 minutes.",
         zh="1983年诞生的“裙带菜拉面”系列新作“裙带菜番长”。2026年12月21日上市，298日元（税前、7-Eleven 322日元）。满满裙带菜盖住杯口，猪骨基底加蒜味浓口酱油汤，附海鲜风味液体汤包。97克（面70克）、373千卡、钠2,751毫克（食盐相当量7.0克×393换算）。3分钟。",
         ja="1983年生まれの「わかめラーメン」から生まれた「わかめ番長」新商品。2026年12月21日発売、298円（税別・セブン-イレブン322円）。カップ一面を覆うたっぷりのわかめに、ポークベースににんにくをしっかり利かせた醤油スープ、別添の液体スープで魚介の風味を加えた。97g（めん70g）・373kcal・ナトリウム2,751mg（食塩相当量7.0g×393換算）。3分。",
         th="สินค้าใหม่ 'วากาเมะบันโจ' จากซีรีส์วากาเมะราเมนที่เกิดปี 1983 วางขาย 21 ธันวาคม 2026 ราคา 298 เยนก่อนภาษี (เซเว่นอีเลฟเว่น 322 เยน) สาหร่ายวากาเมะเต็มถ้วยกับซุปรสโชยุฐานหมูหอมกระเทียมเข้มข้น เสริมซองน้ำซุปเหลวรสอาหารทะเล 97 กรัม (เส้น 70 กรัม) 373 กิโลแคลอรี โซเดียม 2,751 มก. (เกลือ 7.0 กรัม×393) 3 นาที",
         vi="Sản phẩm mới 'Wakame Bancho' từ dòng Wakame Ramen ra đời năm 1983, bán từ 21/12/2026 giá 298 yên chưa thuế (7-Eleven 322 yên). Rong biển wakame phủ kín cốc trong nước dùng tương đậm vị tỏi và thịt heo, kèm gói nước dùng lỏng hương hải sản. 97 g (mì 70 g), 373 kcal, natri 2.751 mg (muối tương đương 7,0 g × 393). 3 phút.",
         es="Nuevo 'Wakame Bancho' de la serie Wakame Ramen nacida en 1983, a la venta el 21 de diciembre de 2026 por 298 yenes sin impuestos (322 yenes en 7-Eleven). Wakame abundante cubre la taza sobre un caldo de soja con base de cerdo y mucho ajo, más un sobre de caldo líquido de marisco. 97 g (70 g de fideos), 373 kcal, 2.751 mg de sodio (7,0 g de sal equivalente × 393). 3 minutos."),
       points=dict(ko=["와카메라멘 '와카메番長' 신제품, 2026-12-21·298엔", "컵을 덮는 미역 + 마늘 강한 간장 스프", "97g 373kcal·나트륨 2,751mg(식염 7.0g 환산)"],
                   en=["Wakame Ramen's Wakame Bancho, 2026-12-21, ¥298", "Wakame covering the cup + garlicky soy broth", "97 g, 373 kcal, 2,751 mg sodium (7.0 g salt eq.)"]),
       reviews=[("미역러버", 5, 3, "미역이 정말 많이 들어 있어요.", "So much wakame in here."),
                ("마늘덕후", 4, 3, "마늘 향이 강해서 국물이 진해요.", "Strong garlic makes the broth bold."),
                ("짠맛주의", 3, 2, "염분이 7g이라 국물은 절반만.", "7 g of salt — drink half the broth.")]),

  dict(id="sanyo-hotate-biyori-hotate-chowder-noodle", ko="호타테비요리 감수 호타테 차우더 누들",
       en="Sanyo Foods Hotate Biyori Supervised Scallop Chowder Noodle",
       brand_ko="산요식품", brand_en="Sanyo Foods", country="JP", cat="soup", formats=["cup"],
       poster="images/sanyo-hotate-biyori-hotate-chowder-noodle.jpg", posterFrom="패밀리마트 제품컷", tone="#E7B54A",
       taste=dict(heat=1, salt=4, savor=5, nutty=1, sweet=2, body=4, noodle=3, arom=4),
       price=dict(bag=None, cup=288), released="2026-12-01",
       desc=dict(
         ko="패밀리마트 한정. 도쿄 아키하바라 라멘집 'Tokyo Style Noodle 호타테비요리'가 감수한 컵면 4번째 제품. 2026년 12월 1일 발매, 288엔(세후·세전 267엔). 가리비(홋카이도산)의 감칠맛에 바지락을 겹치고 야채 단맛과 전지분유의 고소함을 더한 클램 차우더식 크리미 스프에 검은 후추. 99g(면 70g) 432kcal·나트륨 2,201mg(식염상당량 5.6g×393 환산). 4분.",
         en="FamilyMart exclusive. The fourth cup noodle supervised by Tokyo Akihabara's ramen shop Tokyo Style Noodle Hotate Biyori. Out 1 December 2026 at ¥288 with tax (¥267 before tax). A clam-chowder-style creamy soup layering scallop (from Hokkaido) and clam with vegetable sweetness and whole-milk richness, finished with black pepper. 99 g (70 g noodles), 432 kcal, 2,201 mg sodium (5.6 g salt equivalent × 393). 4 minutes.",
         zh="全家便利店限定。东京秋叶原拉面店“Tokyo Style Noodle ほたて日和”监修的第4款杯面。2026年12月1日上市，288日元（含税、税前267日元）。扇贝（北海道产）鲜味叠加花蛤，加上蔬菜甜味与全脂奶粉醇厚的蛤蜊浓汤式奶油汤，撒黑胡椒。99克（面70克）、432千卡、钠2,201毫克（食盐相当量5.6克×393换算）。4分钟。",
         ja="ファミリーマート限定。東京・秋葉原のラーメン店「Tokyo Style Noodle ほたて日和」が監修するカップ麺の第4弾。2026年12月1日発売、288円（税込・税別267円）。帆立（北海道産）の旨みにあさりを重ね、野菜の甘みと全粉乳のコクを合わせたクラムチャウダー風クリーミースープに黒コショウ。99g（めん70g）・432kcal・ナトリウム2,201mg（食塩相当量5.6g×393換算）。4分。",
         th="ขายเฉพาะที่แฟมิลี่มาร์ท คัพเมนลำดับที่ 4 ที่ร้านราเมน Tokyo Style Noodle Hotate Biyori ย่านอากิฮาบาระ โตเกียว ควบคุมรส วางขาย 1 ธันวาคม 2026 ราคา 288 เยนรวมภาษี (267 เยนก่อนภาษี) ซุปครีมสไตล์ชาวเดอร์หอยชั้นดีจากรสหอยเชลล์ (ฮอกไกโด) และหอยตลับ ผสมความหวานผักกับความมันของนมผงทั้งตัว โรยพริกไทยดำ 99 กรัม (เส้น 70 กรัม) 432 กิโลแคลอรี โซเดียม 2,201 มก. (เกลือ 5.6 กรัม×393) 4 นาที",
         vi="Độc quyền tại FamilyMart. Ly mì thứ tư do quán ramen Tokyo Style Noodle Hotate Biyori ở Akihabara giám chế. Ra mắt 1/12/2026 giá 288 yên đã thuế (267 yên chưa thuế). Nước dùng kem kiểu chowder nghêu với vị sò điệp (Hokkaido) hòa quyện ngao, vị ngọt rau củ và sữa nguyên kem, rắc tiêu đen. 99 g (mì 70 g), 432 kcal, natri 2.201 mg (muối tương đương 5,6 g × 393). 4 phút.",
         es="Exclusivo de FamilyMart. La cuarta taza supervisada por el restaurante de ramen Tokyo Style Noodle Hotate Biyori de Akihabara. A la venta el 1 de diciembre de 2026 por 288 yenes con impuestos (267 yenes sin impuestos). Crema de caldo estilo clam chowder con vieira (de Hokkaido) y almeja, dulzor de verduras y leche entera, con pimienta negra. 99 g (70 g de fideos), 432 kcal, 2.201 mg de sodio (5,6 g de sal equivalente × 393). 4 minutos."),
       points=dict(ko=["패밀리마트 한정 호타테비요리 감수 4탄, 2026-12-01·288엔", "가리비+바지락 클램 차우더식 크리미 스프", "99g 432kcal·나트륨 2,201mg(식염 5.6g 환산)"],
                   en=["FamilyMart-only Hotate Biyori No.4, 2026-12-01, ¥288", "Scallop + clam clam-chowder creamy soup", "99 g, 432 kcal, 2,201 mg sodium (5.6 g salt eq.)"]),
       reviews=[("차우더팬", 4, 3, "스프가 진하고 조개 향이 좋아요.", "Rich soup with a lovely shellfish aroma."),
                ("가리비덕후", 4, 2, "검은 후추가 깔끔하게 마무리해요.", "Black pepper gives a clean finish."),
                ("라멘투어", 4, 2, "점심에 딱 좋은 부드러운 맛.", "A mild, easy lunch.")]),

  dict(id="sanyo-sapporo-ichiban-ramen-hisui-jidori-shio", ko="삿포로이치방 Ramen翡翠 감수 지도리 다시 시오 라멘",
       en="Sapporo Ichiban Ramen Hisui Supervised Jidori-Dashi Shio Ramen",
       brand_ko="산요식품", brand_en="Sanyo Foods", country="JP", cat="soup", formats=["cup"],
       poster="images/sanyo-sapporo-ichiban-ramen-hisui-jidori-shio.jpg", posterFrom="로손 제품컷", tone="#2E7D32",
       taste=dict(heat=1, salt=4, savor=4, nutty=1, sweet=1, body=4, noodle=4, arom=4),
       price=dict(bag=None, cup=288), released="2026-11-03",
       desc=dict(
         ko="로손 한정. 도쿄 아카사카 라멘집 'Ramen翡翠'가 감수한 '지도리(地鶏) 다시 시오 라멘'을 재현한 컵면. 2026년 11월 3일 발매, 288엔(세후). 고밀도 제법의 스트레이트 면에 닭 기름을 띄운 치킨 베이스 소금 스프—어분·홋카이도산 가리비 조미료·사과 주스·어장·다시마·표고·굴 엑기스가 들어간다. 92g(면 70g) 427kcal·나트륨 2,240mg(식염상당량 5.7g×393 환산). 3분.",
         en="Lawson exclusive. A cup recreating the Jidori-Dashi Shio Ramen supervised by Tokyo Akasaka's ramen shop Ramen Hisui. Out 3 November 2026 at ¥288 with tax. High-density straight noodles in a chicken-based salt broth with chicken oil, holding fish powder, Hokkaido scallop seasoning, apple juice, fish sauce, kelp, shiitake and oyster extract. 92 g (70 g noodles), 427 kcal, 2,240 mg sodium (5.7 g salt equivalent × 393). 3 minutes.",
         zh="罗森限定。再现东京赤坂拉面店“Ramen翡翠”监修“地鸡高汤盐拉面”的杯面。2026年11月3日上市，288日元（含税）。高密度制法直条面，鸡油浮面的鸡汤盐味汤，含鱼粉、北海道扇贝调味、苹果汁、鱼露、昆布、香菇与牡蛎提取物。92克（面70克）、427千卡、钠2,240毫克（食盐相当量5.7克×393换算）。3分钟。",
         ja="ローソン限定。東京・赤坂のラーメン店「Ramen翡翠」が監修した「地鶏だし塩らーめん」を再現したカップ麺。2026年11月3日発売、288円（税込）。高密度製法のストレート麺に、鶏油を浮かせたチキンベースの塩スープ（魚粉・北海道産ほたて調味料・りんご果汁・魚醤・こんぶ・しいたけ・かきエキス）。92g（めん70g）・427kcal・ナトリウム2,240mg（食塩相当量5.7g×393換算）。3分。",
         th="ขายเฉพาะที่ลอว์สัน บะหมี่ถ้วยที่จำลองเมนู 'จิโดริ ดาชิ ชิโอ ราเมน' ที่ควบคุมโดยร้านราเมน Ramen Hisui ย่านอากาซากะ โตเกียว วางขาย 3 พฤศจิกายน 2026 ราคา 288 เยนรวมภาษี เส้นตรงสูตรความหนาแน่นสูง ในน้ำซุปเกลือฐานไก่ที่มีน้ำมันไก่ลอยหน้า ใส่ผงปลา เครื่องปรุงหอยเชลล์ฮอกไกโด น้ำแอปเปิล น้ำปลา สาหร่ายเคลป์ เห็ดหอม และน้ำสกัดหอยนางรม 92 กรัม (เส้น 70 กรัม) 427 กิโลแคลอรี โซเดียม 2,240 มก. (เกลือ 5.7 กรัม×393) 3 นาที",
         vi="Độc quyền tại Lawson. Ly mì tái hiện món Jidori-Dashi Shio Ramen do quán Ramen Hisui ở Akasaka, Tokyo giám chế. Ra mắt 3/11/2026 giá 288 yên đã thuế. Sợi mì thẳng công nghệ mật độ cao trong nước dùng muối gà có dầu gà nổi, gồm bột cá, gia vị sò điệp Hokkaido, nước ép táo, nước mắm, tảo bẹ, nấm hương và chiết xuất hàu. 92 g (mì 70 g), 427 kcal, natri 2.240 mg (muối tương đương 5,7 g × 393). 3 phút.",
         es="Exclusivo de Lawson. Taza que recrea el Jidori-Dashi Shio Ramen supervisado por el restaurante Ramen Hisui de Akasaka, Tokio. A la venta el 3 de noviembre de 2026 por 288 yenes con impuestos. Fideos rectos de alta densidad en caldo salado de pollo con aceite de pollo, polvo de pescado, condimento de vieira de Hokkaido, zumo de manzana, salsa de pescado, kelp, shiitake y extracto de ostra. 92 g (70 g de fideos), 427 kcal, 2.240 mg de sodio (5,7 g de sal equivalente × 393). 3 minutos."),
       points=dict(ko=["로손 한정 Ramen翡翠 감수 지도리 다시 시오, 2026-11-03·288엔", "고밀도 스트레이트 면 + 닭·가리비·굴 감칠맛 소금 스프", "92g 427kcal·나트륨 2,240mg(식염 5.7g 환산)"],
                   en=["Lawson-only Ramen Hisui jidori shio, 2026-11-03, ¥288", "High-density straight noodles + chicken, scallop & oyster shio broth", "92 g, 427 kcal, 2,240 mg sodium (5.7 g salt eq.)"]),
       reviews=[("시오러버", 4, 3, "닭 기름 향이 고급스러워요.", "The chicken-oil aroma feels refined."),
                ("아카사카팬", 4, 3, "복합 다시가 진짜 라멘집 느낌이에요.", "Layered dashi really tastes like a ramen shop."),
                ("면발탐험", 4, 2, "고밀도 면이 씹는 맛이 좋아요.", "High-density noodles have great bite.")]),

  # ---------------------------------------------------------------
  # 해외 5종
  # ---------------------------------------------------------------
  dict(id="nissin-cup-noodles-texas-bbq-us", ko="닛신 컵누들 텍사스 BBQ (미국)",
       en="Nissin Cup Noodles Texas BBQ (US)",
       brand_ko="닛신", brand_en="Nissin", country="US", cat="stir", formats=["cup"],
       poster="images/nissin-cup-noodles-texas-bbq-us.jpg", posterFrom="닛신 미국 공식 제품컷", tone="#7B3F2A",
       taste=dict(heat=2, salt=4, savor=4, nutty=1, sweet=2, body=3, noodle=3, arom=4),
       price=dict(bag=None, cup=1.18), released="2026-06-09",
       desc=dict(
         ko="미국 닛신의 여름 한정 컵누들. 2026년 6월 9일 월마트 전국 매장과 walmart.com에서 한정 판매를 시작했다(재고 소진 시 종료), $1.18. 텍사스 바비큐의 소금·굵은 후추·마늘 드라이 러브 향을 살린 소스형(국물 없는) 면. 85g 380kcal·나트륨 1,320mg. 전자레인지 4분.",
         en="Nissin USA's limited summer Cup Noodles. Launched 9 June 2026 exclusively at Walmart stores and walmart.com while supplies last, $1.18. Sauce-style (no broth) noodles built on the salt, cracked black pepper and garlic of a Texas dry rub. 85 g, 380 kcal, 1,320 mg sodium. 4 minutes in the microwave.",
         zh="美国Nissin夏季限定杯面。2026年6月9日在沃尔玛全美门店与walmart.com限量开售（售完为止），$1.18。以德州烧烤的盐、粗黑胡椒与大蒜干腌香料制作的酱拌型（无汤）面。85克、380千卡、钠1,320毫克。微波炉4分钟。",
         ja="米国ニッシンの夏季限定カップヌードル。2026年6月9日にウォルマート全店とwalmart.comで数量限定発売（在庫がなくなり次第終了）、$1.18。テキサスBBQの塩・粗びき黒コショウ・ガーリックのドライラブ風味のソース仕立て（汁なし）。85g・380kcal・ナトリウム1,320mg。電子レンジ4分。",
         th="คัพนูดเดิลรุ่นฤดูร้อนแบบจำกัดของนิสชินสหรัฐฯ เริ่มขาย 9 มิถุนายน 2026 เฉพาะที่วอลมาร์ตทั่วประเทศและ walmart.com จนกว่าจะหมด ราคา $1.18 เส้นแบบซอส (ไม่มีน้ำซุป) รสเกลือ พริกไทยดำหยาบ และกระเทียมแบบดรายรับเท็กซัส 85 กรัม 380 กิโลแคลอรี โซเดียม 1,320 มก. ไมโครเวฟ 4 นาที",
         vi="Cup Noodles bản giới hạn mùa hè của Nissin Mỹ. Bán ra ngày 9/6/2026 độc quyền tại Walmart toàn quốc và walmart.com đến khi hết hàng, giá $1.18. Mì dạng sốt (không nước dùng) mang vị muối, tiêu đen xay thô và tỏi của ướp khô Texas BBQ. 85 g, 380 kcal, natri 1.320 mg. Lò vi sóng 4 phút.",
         es="Cup Noodles limitado de verano de Nissin EE. UU. Lanzado el 9 de junio de 2026 en exclusiva en tiendas Walmart y walmart.com hasta agotar existencias, $1,18. Fideos con salsa (sin caldo) basados en sal, pimienta negra gruesa y ajo de un dry rub de Texas. 85 g, 380 kcal, 1.320 mg de sodio. 4 minutos en microondas."),
       points=dict(ko=["미국 닛신 텍사스 BBQ 한정판, 2026-06-09·$1.18", "소금·굵은 후추·마늘 드라이 러브 소스형 면", "85g 380kcal·나트륨 1,320mg, 전자레인지 4분"],
                   en=["Nissin USA Texas BBQ limited edition, 2026-06-09, $1.18", "Salt, cracked pepper, garlic dry-rub sauce noodles", "85 g, 380 kcal, 1,320 mg sodium; microwave 4 min"]),
       reviews=[("바비큐팬", 4, 2, "훈연 향이 제대로 나요.", "Real smoky barbecue aroma."),
                ("US라면투어", 4, 2, "국물 없이 비벼 먹는 스타일이에요.", "A no-broth mixed noodle."),
                ("후추덕후", 4, 2, "후추와 마늘이 강해서 좋아요.", "Bold black pepper and garlic.")]),

  dict(id="nissin-cup-noodles-lemon-pepper-wings-us", ko="닛신 컵누들 레몬 페퍼 윙 (미국)",
       en="Nissin Cup Noodles Lemon Pepper Wings (US)",
       brand_ko="닛신", brand_en="Nissin", country="US", cat="stir", formats=["cup"],
       poster="images/nissin-cup-noodles-lemon-pepper-wings-us.jpg", posterFrom="닛신 미국 공식 제품컷", tone="#E0B84A",
       taste=dict(heat=2, salt=4, savor=3, nutty=1, sweet=2, body=2, noodle=3, arom=4),
       price=dict(bag=None, cup=1.18), released="2026-01-21",
       desc=dict(
         ko="2026년 1월 21일 월마트에서 한정 판매를 시작한 컵누들 '윙' 시리즈(스파이시 버팔로 랜치·레몬 페퍼·갈릭 파르메산) 중 하나. 1월 14일 예약판매 후 온라인 판매를 시작했고 매장에는 1월 말 들어왔다. 레몬 산미와 갈은 후추, 마늘·양파 향이 어우러진 소스형 면. 85g 380kcal·나트륨 1,230mg. $1.18.",
         en="One of the Cup Noodles 'Wings' trio (Spicy Buffalo with Ranch, Lemon Pepper, Garlic Parmesan) that went on limited sale at Walmart on 21 January 2026, after pre-orders on 14 January and with store rollout in late January. Sauce-style noodles with lemon tang, cracked black pepper and garlic-onion notes. 85 g, 380 kcal, 1,230 mg sodium. $1.18.",
         zh="2026年1月21日在沃尔玛限量开售的杯面“鸡翅”系列（香辣水牛城牧场、柠檬胡椒、蒜香帕玛森）之一。1月14日预约后线上开售，1月底进入门店。清爽柠檬酸味与粗黑胡椒、大蒜洋葱香结合的酱拌型面。85克、380千卡、钠1,230毫克。$1.18。",
         ja="2026年1月21日にウォルマートで数量限定発売が始まったカップヌードル「ウィング」シリーズ（スパイシーバッファローランチ・レモンペッパー・ガーリックパルメザン）の一つ。1月14日予約販売後にオンライン販売を開始、1月末に店頭へ。レモンの酸味と粗びき黒コショウ、ガーリック・オニオンの香りのソース仕立て。85g・380kcal・ナトリウム1,230mg。$1.18。",
         th="หนึ่งในซีรีส์ 'Wings' ของคัพนูดเดิล (สไปซี่บัฟฟาโล่ราดช์, เลมอนเปปเปอร์, การ์ลิกพาร์เมซาน) ที่เริ่มขายแบบจำกัดที่沃尔มาร์ต 21 มกราคม 2026 หลังพรีออเดอร์ 14 มกราคม และเข้าชั้นวางปลายเดือน เส้นแบบซอส รสมะนาวเปรี้ยว พริกไทยดำหยาบ และกระเทียมหอมหัวใหญ่ 85 กรัม 380 กิโลแคลอรี โซเดียม 1,230 มก. $1.18",
         vi="Một trong bộ ba Cup Noodles 'Wings' (Spicy Buffalo with Ranch, Lemon Pepper, Garlic Parmesan) bán giới hạn tại Walmart từ 21/1/2026, sau đợt đặt trước ngày 14/1 và lên kệ hàng cuối tháng 1. Mì dạng sốt với vị chanh chua, tiêu đen xay thô và hương tỏi-hành tây. 85 g, 380 kcal, natri 1.230 mg. Giá $1.18.",
         es="Uno de la trío Cup Noodles 'Wings' (Spicy Buffalo with Ranch, Lemon Pepper, Garlic Parmesan) que salió a la venta limitada en Walmart el 21 de enero de 2026, tras las reservas del 14 de enero y con llegada a tiendas a finales de enero. Fideos con salsa de limón, pimienta negra gruesa y toques de ajo y cebolla. 85 g, 380 kcal, 1.230 mg de sodio. $1,18."),
       points=dict(ko=["미국 닛신 컵누들 윙 시리즈 레몬 페퍼, 2026-01-21·$1.18", "레몬 산미 + 갈은 후추 + 마늘·양파", "85g 380kcal·나트륨 1,230mg"],
                   en=["Cup Noodles Wings Lemon Pepper, 2026-01-21, $1.18", "Lemon tang + cracked pepper + garlic onion", "85 g, 380 kcal, 1,230 mg sodium"]),
       reviews=[("레몬팬", 4, 2, "레몬 향이 상큼해서 산뜻해요.", "Fresh lemon aroma makes it bright."),
                ("후추덕후", 4, 2, "후추가 뒤에서 톡 쏘는 게 좋아요.", "Pepper kicks in at the end nicely."),
                ("윙시리즈", 4, 2, "세 가지 중 제일 호평이에요.", "The best reviewed of the trio.")]),

  dict(id="maruchan-gold-spicy-creamy-chicken-us", ko="마루짱 골드 스파이시 크리미 치킨 (미국)",
       en="Maruchan Gold Spicy Creamy Chicken (US)",
       brand_ko="마루짱", brand_en="Maruchan", country="US", cat="soup", formats=["bag"],
       poster="images/maruchan-gold-spicy-creamy-chicken-us.jpg", posterFrom="마루짱 미국 공식 제품컷", tone="#E0407C",
       taste=dict(heat=3, salt=4, savor=4, nutty=2, sweet=1, body=4, noodle=4, arom=3),
       price=dict(bag=2.40, cup=None), released="",
       desc=dict(
         ko="미국 마루짱 프리미엄 라인 'Gold'의 신제품. 2026년 4월 미국에서 선보였고(정확한 출시일 미확인) 아마존에서 먼저 판매를 시작했다. 크리미한 치킨 스프에 별도 칠리 참깨유를 더했고, 공기 건조 프리미엄 면을 쓴다. 94.6g 360kcal·나트륨 1,720mg(2인분 기준, 1인분 47.3g 180kcal·860mg). 온라인 최저 약 $2.40(아마존 5입 $11.99).",
         en="A new flavour in Maruchan USA's premium Gold line, introduced in April 2026 (exact date unconfirmed) and sold first on Amazon. A creamy chicken broth with a separate sachet of chili sesame oil and premium air-dried noodles. 94.6 g, 360 kcal, 1,720 mg sodium (two servings: 47.3 g, 180 kcal, 860 mg each). From about $2.40 online (Amazon 5-pack $11.99).",
         zh="美国Maruchan高端系列“Gold”的新口味。2026年4月在美国推出（具体日期未确认），先在亚马逊开售。奶油鸡肉汤配单独的红辣椒芝麻油包，使用风干高级面。94.6克、360千卡、钠1,720毫克（两人份基准，每份47.3克、180千卡、860毫克）。线上最低约$2.40（亚马逊5包$11.99）。",
         ja="米国マルちゃんのプレミアムライン「Gold」の新味。2026年4月に米国で登場（発売日未確認）し、まずアマゾンで販売開始。クリーミーなチキンスープに別添のチリごま油を加え、エアードライのプレミアム麺を使用。94.6g・360kcal・ナトリウム1,720mg（2人前基準、1人前47.3g・180kcal・860mg）。オンライン最安 約$2.40（アマゾン5袋$11.99）。",
         th="รสใหม่ในライン Gold พรีเมียมของมารุจังสหรัฐฯ เปิดตัวในสหรัฐฯ เมษายน 2026 (วันวางขายยังไม่ยืนยัน) และเริ่มขายที่อเมริกาก่อน ซุปไก่ครีมมี่กับซองน้ำมันพริกงาแยก และเส้นพรีเมียมอบลมแห้ง 94.6 กรัม 360 กิโลแคลอรี โซเดียม 1,720 มก. (2 ที่ ต่อที่ 47.3 กรัม 180 กิโลแคลอรี 860 มก.) ออนไลน์ราคาต่ำสุดประมาณ $2.40 (อเมริกา 5 ซอง $11.99)",
         vi="Hương vị mới trong dòng cao cấp Gold của Maruchan Mỹ, ra mắt tháng 4/2026 (ngày chính xác chưa xác nhận) và bán trên Amazon trước. Nước dùng gà kem với gói dầu mè ớt riêng, sợi mì cao cấp sấy gió. 94,6 g, 360 kcal, natri 1.720 mg (2 phần: 47,3 g, 180 kcal, 860 mg mỗi phần). Giá online từ khoảng $2.40 (Amazon 5 gói $11,99).",
         es="Un nuevo sabor de la línea premium Gold de Maruchan EE. UU., presentado en abril de 2026 (fecha exacta sin confirmar) y vendido primero en Amazon. Caldo cremoso de pollo con un sobre aparte de aceite de sésamo y chile, y fideos premium secados al aire. 94,6 g, 360 kcal, 1.720 mg de sodio (dos raciones: 47,3 g, 180 kcal, 860 mg cada una). Desde unos $2,40 en línea (Amazon 5 paquetes $11,99)."),
       points=dict(ko=["미국 마루짱 Gold 라인 신제품, 2026-04·온라인 약 $2.40", "크리미 치킨 스프 + 별도 칠리 참깨유", "94.6g 360kcal·나트륨 1,720mg(2인분)"],
                   en=["Maruchan USA Gold new flavour, 2026-04, from about $2.40", "Creamy chicken broth + separate chili sesame oil", "94.6 g, 360 kcal, 1,720 mg sodium (two servings)"]),
       reviews=[("Gold팬", 4, 3, "면이 쫄깃하고 국물이 진해요.", "Chewy noodles with a rich broth."),
                ("칠리덕후", 4, 2, "칠리 참깨유가 향을 확 살려줘요.", "The chili sesame oil really lifts it."),
                ("가성비헌터", 4, 2, "한 봉에 두 인분이라 나눠 먹기 좋아요.", "Two servings per pack — easy to share.")]),

  dict(id="unipresident-dabutie-bianjiang-mayouji-tw", ko="통일 大補帖 煸薑麻油雞細麵 (대만)",
       en="Uni-President 大補帖 Ginger-Sautéed Sesame Oil Chicken Thin Noodles (Taiwan)",
       brand_ko="통일", brand_en="Uni-President", country="TW", cat="soup", formats=["cup"],
       poster="images/unipresident-dabutie-bianjiang-mayouji-tw.jpg", posterFrom="만가복(統一) 판매처 제품컷", tone="#B03A2E",
       taste=dict(heat=1, salt=4, savor=5, nutty=3, sweet=2, body=5, noodle=3, arom=4),
       price=dict(bag=None, cup=89), released="",
       desc=dict(
         ko="통일(統一) '大補帖' 시리즈가 2026년 4월 내놓은 보양식 스타일 컵면(출시일 미확인). 두텁게 썬 닭고기와 생강을 참기름에 볶아 넣고 새송이버섯을 더한 진한 닭·사골 육수에 1mm 가는 면. 204g 573kcal·나트륨 2,077mg. NT$89(7-ELEVEN·커스메드 판매).",
         en="A tonic-style bowl from Uni-President's 大補帖 line, launched in April 2026 (date unconfirmed). Thick-sliced chicken and ginger sautéed in sesame oil with king oyster mushroom in a rich chicken-bone broth over 1 mm thin noodles. 204 g, 573 kcal, 2,077 mg sodium. NT$89 at 7-ELEVEN and Cosmed.",
         zh="统一“大补帖”系列2026年4月推出的养生风格杯面（上市日期未确认）。厚切鸡肉与姜片以麻油慢煸，加入杏鲍菇，搭配浓郁鸡汤与1毫米细面。204克、573千卡、钠2,077毫克。NT$89（7-ELEVEN、康是美销售）。",
         ja="統一「大補帖」シリーズが2026年4月に発売した滋養系カップ麺（発売日未確認）。厚切り鶏肉と生姜を胡麻油で炒め、エリンギを加えた濃厚な鶏・牛骨スープに1mmの細麺。204g・573kcal・ナトリウム2,077mg。NT$89（7-ELEVEN・康是美で販売）。",
         th="บะหมี่ถ้วยสไตล์โทนิคจากซีรีส์ 大補帖 ของยูนิเพรสซิเดนท์ เปิดตัวเมษายน 2026 (วันวางขายยังไม่ยืนยัน) เนื้อไก่หั่นหน้ากับขิงผัดน้ำมันงาใส่เห็ดออรินจิในน้ำซุปกาไก่และกระดูกเข้มข้น เส้นบาง 1 มม. 204 กรัม 573 กิโลแคลอรี โซเดียม 2,077 มก. NT$89 (ขายที่ 7-ELEVEN และคอสเมด)",
         vi="Tô mì kiểu bồi bổ từ dòng 大補帖 của Uni-President, ra mắt tháng 4/2026 (ngày chưa xác nhận). Thịt gà thái dày và gừng phi dầu mè cùng nấm đùi gà trong nước dùng gà xương hầm đậm đà với sợi mì mảnh 1 mm. 204 g, 573 kcal, natri 2.077 mg. Giá NT$89 (bán tại 7-ELEVEN và Cosmed).",
         es="Tazón tipo reconstituyente de la línea 大補帖 de Uni-President, lanzado en abril de 2026 (fecha sin confirmar). Pollo en lonchas gruesas y jengibre salteados en aceite de sésamo con seta ostra en un caldo intenso de pollo y hueso con fideos finos de 1 mm. 204 g, 573 kcal, 2.077 mg de sodio. NT$89 en 7-ELEVEN y Cosmed."),
       points=dict(ko=["통일 大補帖 煸薑麻油雞細麵, 2026-04·NT$89", "참기름에 볶은 생강·두툼한 닭고기 + 새송이버섯", "204g 573kcal·나트륨 2,077mg"],
                   en=["Uni-President 大補帖 ginger sesame-oil chicken, 2026-04, NT$89", "Ginger & thick chicken sautéed in sesame oil + king oyster", "204 g, 573 kcal, 2,077 mg sodium"]),
       reviews=[("대만라면팬", 4, 3, "국물이 진하고 닭고기가 큼직해요.", "Rich broth with large chicken pieces."),
                ("참기름러버", 4, 3, "생강 참기름 향이 고소해요.", "Fragrant ginger-sesame oil aroma."),
                ("가성비헌터", 4, 2, "NT$89이면 한 끼로 든든해요.", "Filling as a meal at NT$89.")]),

  dict(id="indomie-hype-abis-nyemek-banglahdese-kari-id", ko="인도미 하입 아비스 미 냐멕 방라데세 카리 (인도네시아)",
       en="Indomie Hype Abis Mi Nyemek Banglahdes'e Curry (Indonesia)",
       brand_ko="인도미", brand_en="Indomie", country="ID", cat="stir", formats=["bag"],
       poster="images/indomie-hype-abis-nyemek-banglahdese-kari-id.jpg", posterFrom="인도푸드 공식 제품컷", tone="#E07B2A",
       taste=dict(heat=3, salt=4, savor=4, nutty=2, sweet=2, body=4, noodle=4, arom=4),
       price=dict(bag=3200, cup=None), released="2025-06-01",
       desc=dict(
         ko="인도미 '하입 아비스' 라인의 미 냐멕 방라데세 카리. 메단의 미 방라데세 원조 '와르콥 아겜 세뉴움 케타와'와 협업해 2025년 6월 1일 출시했다. 끓는 물 12큰술만 남겨 국물을 졸인 냐멕 스타일에 커리 향신료를 더했다. 80g 380kcal·나트륨 1,010mg(67%). Rp3,200~3,589.",
         en="Indomie Hype Abis Mi Nyemek Banglahdes'e Curry, made with Warkop Agem Senyum Ketawa in Medan, the pioneer of Mi Banglahdes'e, and launched on 1 June 2025. A nyemek style left with 12 tablespoons of boiling water, seasoned with curry spices. 80 g, 380 kcal, 1,010 mg sodium (67%). Rp3,200–3,589.",
         zh="Indomie“Hype Abis”系列的Mi Nyemek Banglahdes'e咖喱味。与棉兰Mi Banglahdes'e元祖“Warkop Agem Senyum Ketawa”合作开发，2025年6月1日上市。只留12勺开水让汤汁收浓的Nyemek风格，加入咖喱香料。80克、380千卡、钠1,010毫克（67%）。Rp3,200~3,589。",
         ja="インドミー「ハイプ アビス」ラインのミー ニャメック バンラデセ カレー。メダンのミー・バンラデセ元祖「ワルコップ アゲム スニュム クタワ」と協業し、2025年6月1日発売。熱湯12さじ分だけ残して煮詰めるニャメック風にカレー香辛料を加えた。80g・380kcal・ナトリウム1,010mg（67%）。Rp3,200〜3,589。",
         th="Indomie Hype Abis Mi Nyemek Banglahdes'e รสกะหรี่ พัฒนาร่วมกับ Warkop Agem Senyum Ketawa เมืองเมดาน ต้นตำรับ Mi Banglahdes'e เปิดตัว 1 มิถุนายน 2025 เส้นสไตล์ nyemek ที่เหลือน้ำร้อนเพียง 12 ช้อนโต๊ะ ปรุงด้วยเครื่องเทศกะหรี่ 80 กรัม 380 กิโลแคลอรี โซเดียม 1,010 มก. (67%) ราคา Rp3,200–3,589",
         vi="Indomie Hype Abis Mi Nyemek Banglahdes'e vị cà ri, hợp tác với Warkop Agem Senyum Ketawa ở Medan, nơi khai sinh Mi Banglahdes'e, ra mắt 1/6/2025. Kiểu nyemek chỉ chừa 12 thìa nước sôi, nêm gia vị cà ri. 80 g, 380 kcal, natri 1.010 mg (67%). Giá Rp3.200–3.589.",
         es="Indomie Hype Abis Mi Nyemek Banglahdes'e sabor curry, creado con Warkop Agem Senyum Ketawa de Medan, pionero del Mi Banglahdes'e, y lanzado el 1 de junio de 2025. Estilo nyemek al que solo se le dejan 12 cucharadas de agua hirviendo, sazonado con especias de curry. 80 g, 380 kcal, 1.010 mg de sodio (67%). Rp3.200–3.589."),
       points=dict(ko=["인도미 하입 아비스 미 냐멕 방라데세 카리, 2025-06-01", "끓는 물 12큰술 냐멕 스타일 + 커리 향신료", "80g 380kcal·나트륨 1,010mg, Rp3,200~3,589"],
                   en=["Indomie Hype Abis Mi Nyemek Banglahdes'e Curry, 2025-06-01", "12-spoon nyemek style + curry spices", "80 g, 380 kcal, 1,010 mg sodium; Rp3,200–3,589"]),
       reviews=[("인도미팬", 4, 3, "국물이 걸쭉하고 커리 향이 진해요.", "Thick broth with bold curry aroma."),
                ("카레덕후", 4, 3, "커리 향신료가 한국 입맛에도 잘 맞아요.", "Curry spices suit Korean palates too."),
                ("세계라면투어", 4, 2, "메단 원조와 협업한 맛이라 특별해요.", "Special because it's made with the Medan original.")]),
]

NAMES = {
  "ottogi-light-cupnoodle-rose": {"zh": "不倒翁 LIGHT&JOY 减糖杯面 玫瑰味", "ja": "オットギ LIGHT&JOY 糖質を抑えたカップヌードル ロゼ味", "th": "ออตโตกิ LIGHT&JOY คัพนู้ดเดิลลดน้ำตาล รสโรเซ่", "vi": "Ottogi LIGHT&JOY Cup Noodle Giảm Đường Vị Rosé", "es": "Ottogi LIGHT&JOY Cup Noodle Reducido en Azúcar Rosé"},
  "ottogi-light-cupnoodle-jjimdak": {"zh": "不倒翁 LIGHT&JOY 减糖杯面 香辣炖鸡味", "ja": "オットギ LIGHT&JOY 糖質を抑えたカップヌードル 辛口チムダク味", "th": "ออตโตกิ LIGHT&JOY คัพนู้ดเดิลลดน้ำตาล รสจิมดักเผ็ด", "vi": "Ottogi LIGHT&JOY Cup Noodle Giảm Đường Vị Jjimdak Cay", "es": "Ottogi LIGHT&JOY Cup Noodle Reducido en Azúcar Jjimdak Picante"},
  "hanil-jinhan-sagol-tteokkalguksu": {"zh": "韩一 浓醇牛骨年糕刀削面", "ja": "ハニル 濃厚牛骨トックカルグクス", "th": "ฮานิล ต็อกกุกซูน้ำซุปกระดูกวัวเข้มข้น", "vi": "Hanil Tteok-Kalguksu Nước Dùng Xương Đậm Đà", "es": "Hanil Tteok-Kalguksu de Caldo de Hueso Intenso"},
  "maruchan-ganbare-jukensei-iriko-udon": {"zh": "Maruchan 加油！考生 小鱼干高汤乌冬面", "ja": "マルちゃん がんばれ！受験生 いりこだしうどん", "th": "มารุจัง Ganbare! Examinees อูด้งน้ำซุปอิริโกะ", "vi": "Maruchan Ganbare! Examinees Udon Nước Dùng Cá Cơm Khô", "es": "Maruchan Ganbare! Examinees Udon con Caldo de Anchoa Seca"},
  "maruchan-ganbare-jukensei-iriko-shoyu": {"zh": "Maruchan 加油！考生 面づくり 小鱼干高汤酱油拉面", "ja": "マルちゃん がんばれ！受験生 麺づくり いりこだし醤油", "th": "มารุจัง Ganbare! Examinees เม็นดึคุริ ราเมนโชยุน้ำซุปอิริโกะ", "vi": "Maruchan Ganbare! Examinees Mendukuri Mì Shoyu Nước Dùng Cá Cơm Khô", "es": "Maruchan Ganbare! Examinees Mendukuri Ramen Shoyu con Caldo de Anchoa Seca"},
  "acecook-tatelong-wakame-bancho-ninniku-shoyu": {"zh": "Acecook 长杯 裙带菜番长 蒜香酱油拉面", "ja": "エースコック タテロング わかめ番長 にんにくしょうゆ味ラーメン", "th": "เอซคุก ทาเทลอง วากาเมะบันโจ ราเมนโชยุกระเทียม", "vi": "Acecook Tatelong Wakame Bancho Mì Shoyu Tỏi", "es": "Acecook Tatelong Wakame Bancho Ramen Shoyu con Ajo"},
  "sanyo-hotate-biyori-hotate-chowder-noodle": {"zh": "三洋食品 ほたて日和监修 扇贝浓汤面", "ja": "サンヨー食品 ほたて日和監修 ほたてチャウダー味ヌードル", "th": "ซันโยฟู้ดส์ Hotate Biyori ควบคุมรส คัพนู้ดเดิลซุปหอยเชลล์ครีม", "vi": "Sanyo Foods Hotate Biyori Giám Chế Mì Súp Sò Điệp Kem", "es": "Sanyo Foods Hotate Biyori Supervisado Fideos Cremosos de Vieira"},
  "sanyo-sapporo-ichiban-ramen-hisui-jidori-shio": {"zh": "三洋食品 札幌一番 Ramen翡翠监修 地鸡高汤盐拉面", "ja": "サンヨー食品 サッポロ一番 Ramen翡翠監修 地鶏だし塩らーめん", "th": "ซันโยฟู้ดส์ ซัปโปโรอิจิบัง Ramen Hisui ควบคุมรส ราเมนซิโอ้น้ำซุปไก่พื้นเมือง", "vi": "Sanyo Foods Sapporo Ichiban Ramen Hisui Giám Chế Mì Shio Nước Dùng Gà Địa Phương", "es": "Sanyo Foods Sapporo Ichiban Ramen Hisui Supervisado Ramen Shio de Pollo de Corral"},
  "nissin-cup-noodles-texas-bbq-us": {"zh": "日清 杯面 德州烧烤味（美国）", "ja": "日清 カップヌードル テキサスBBQ（米国）", "th": "นิสชิน คัพนูดเดิล เท็กซัสบาร์บีคิว (สหรัฐฯ)", "vi": "Nissin Cup Noodles Texas BBQ (Mỹ)", "es": "Nissin Cup Noodles Texas BBQ (EE. UU.)"},
  "nissin-cup-noodles-lemon-pepper-wings-us": {"zh": "日清 杯面 柠檬胡椒鸡翅味（美国）", "ja": "日清 カップヌードル レモンペッパーウィング（米国）", "th": "นิสชิน คัพนูดเดิล เลมอนเปปเปอร์วิงส์ (สหรัฐฯ)", "vi": "Nissin Cup Noodles Cánh Gà Tiêu Chanh (Mỹ)", "es": "Nissin Cup Noodles Alitas Pimienta y Limón (EE. UU.)"},
  "maruchan-gold-spicy-creamy-chicken-us": {"zh": "Maruchan Gold 香辣奶油鸡味（美国）", "ja": "マルちゃん ゴールド スパイシークリーミーチキン（米国）", "th": "มารุจัง โกลด์ สไปซี่ครีมมี่ชิกเกน (สหรัฐฯ)", "vi": "Maruchan Gold Gà Kem Cay (Mỹ)", "es": "Maruchan Gold Pollo Cremoso Picante (EE. UU.)"},
  "unipresident-dabutie-bianjiang-mayouji-tw": {"zh": "统一 大补帖 煸姜麻油鸡细面（台湾）", "ja": "統一 大補帖 煸薑胡麻油鶏細麺（台湾）", "th": "ยูนิเพรสซิเดนท์ 大補帖 บะหมี่เส้นเล็กไก่น้ำมันงาขิง (ไต้หวัน)", "vi": "Uni-President 大補帖 Mì Sợi Nhỏ Gà Dầu Mè Gừng (Đài Loan)", "es": "Uni-President 大補帖 Fideos Finos de Pollo con Aceite de Sésamo y Jengibre (Taiwán)"},
  "indomie-hype-abis-nyemek-banglahdese-kari-id": {"zh": "Indomie Hype Abis Mi Nyemek Banglahdese 咖喱味（印度尼西亚）", "ja": "インドミー ハイプ アビス ミー ニャメック バンラデセ カレー（インドネシア）", "th": "อินโดมี ไฮป์ อาบิส มี ญาเมก บังลาเดเซ กะหรี่ (อินโดนีเซีย)", "vi": "Indomie Hype Abis Mi Nyemek Banglahdese Vị Cà Ri (Indonesia)", "es": "Indomie Hype Abis Mi Nyemek Banglahdese Curry (Indonesia)"},
}

BRANDS = {}

# v53 신규 UI 키: 상세 시트 '같은 국가 평균 대비' 줄 라벨
UI = {
  "p100CtryLabel": {"zh": "与{c}平均值相比", "ja": "{c}の平均と比較", "th": "เทียบค่าเฉลี่ย{c}", "vi": "So với trung bình {c}", "es": "Frente a la media de {c}"},
}
