# -*- coding: utf-8 -*-
"""v48 신규 12종 데이터 (2026-12-25 확인분).

국내 2종(노브랜드 X 올디스타코 비리아라면 · 삼양 큰컵 짜짜로니)
+ 일본 5종(명성 차루메라컵 쇼텐 도미다시 쇼유 · 닛신 돈베이 키츠네 소바 ·
에이스콕 하치야 아사히카와 쇼유 대형 · 닛신 U.F.O. BLACK 갈릭마요 블랙 오징어먹물 소야 ·
닛신 BLACK 돈베이 등지방 간장 우동)
+ 해외 5종(미국 마루짱 인스턴트 런치 플레이밍 핫 치킨 · 닛신 컵누들 캔자스시티 BBQ ·
마루짱 소시 누드 스파이시 크리미 치킨 · 태국 마마 OK 로제 하이 프로틴 · 마마 건오징어 수프맛).

중량·열량·나트륨·가격·출시일은 제조사·판매처 공식 페이지와 보도로 확인된 값만 넣는다.
일본 제품 나트륨은 日 영양표시 食塩相当量(g)×393 환산(기존 버전과 같은 방식).
해외(일본 외) 제품은 현지 영양표의 나트륨(mg)을 그대로 쓴다.
확인되지 않은 값(마마 OK 로제·건오징어 수프의 열량·나트륨, 큰컵 짜짜로니 출시일)은 비운다.

가격 필드는 한국 원화만 숫자로 넣는다(엔·달러·바트 등은 설명과 포인트에 표기).
"""

ITEMS = [
  # ---------------------------------------------------------------
  # 국내 2종
  # ---------------------------------------------------------------
  dict(id="nobrand-oldestaco-birria-ramen", ko="노브랜드 올디스타코 비리아라면",
       en="No Brand x Oldies Taco Birria Ramen",
       brand_ko="이마트 노브랜드", brand_en="E-mart No Brand", country="KR", cat="soup", formats=["cup"],
       poster="images/nobrand-oldestaco-birria-ramen.jpg", posterFrom="다누리 카탈로그 제품컷", tone="#C8401F",
       taste=dict(heat=3, salt=4, savor=5, nutty=2, sweet=2, body=4, noodle=4, arom=5),
       price=dict(bag=None, cup=2980), released="2026-06",
       desc=dict(
         ko="노브랜드가 을지로 타코 브랜드 '올디스타코'와 손잡고 2026년 6월 내놓은 용기 라면. 멕시코 할리스코식 소고기 스튜 '비리아'에서 착안해 진한 소고기 육수에 칠리·향신료 풍미와 라임의 신맛을 더했다. 226g 425kcal·나트륨 2,450mg. 이마트 2,980원. 전자레인지 3분.",
         en="A large cup ramyun from No Brand's June 2026 collaboration with the Seoul taco brand Oldies Taco. Inspired by Mexican birria — a slow-cooked beef stew — it gives a deep beef broth a chili-and-spice lift with a squeeze of lime. 226 g, 425 kcal, 2,450 mg sodium. ₩2,980 at E-mart. Three minutes in the microwave.",
         zh="易买得No Brand与首尔塔可品牌Oldies Taco于2026年6月合作推出的杯面。灵感来自墨西哥哈利斯科州牛肉炖菜“比尔里亚”，在浓郁的牛肉汤中加入辣椒、香料风味和青柠的酸味。226克、425千卡、钠2,450毫克。易买得售价2,980韩元。微波炉加热3分钟。",
         ja="イーマートのノーブランドが、ソウルのタコス店「オールディーズタコ」と組んで2026年6月に発売したカップ麺。メキシコ・ハリスコ州の牛肉煮込み「ビリア」に着想を得て、濃厚な牛肉スープにチリとスパイスの風味、ライムの酸味を加えた。226g・425kcal・ナトリウム2,450mg。イーマートで2,980ウォン。電子レンジ3分。",
         th="บะหมี่ถ้วยของโนแบรนด์ที่ร่วมมือกับแบรนด์ทาโกโอลดี้ส์ทาโกจากโซล วางขายมิถุนายน 2026 ได้แรงบันดาลใจจากบีเรีย เนื้อตุ๋นสไตล์ฮาลิสโกของเม็กซิโก น้ำซุปเนื้อเข้มข้นผสานรสเผ็ดเครื่องเทศและความเปรี้ยวของมะนาวฝรั่ง 226 กรัม 425 กิโลแคลอรี โซเดียม 2,450 มก. อีมาร์ท 2,980 วอน ไมโครเวฟ 3 นาที",
         vi="Mì ly của No Brand hợp tác với thương hiệu taco Oldies Taco (Seoul) ra mắt tháng 6/2026. Lấy cảm hứng từ birria — món thịt bò hầm kiểu Jalisco của Mexico — nước dùng thịt bò đậm đà thêm vị ớt, gia vị và chút chua của chanh. 226 g, 425 kcal, natri 2.450 mg. Giá 2.980 won tại E-mart. Quay lò vi sóng 3 phút.",
         es="Un vaso grande de No Brand en colaboración con la marca de tacos de Seúl Oldies Taco (junio de 2026). Inspirado en la birria, un guiso de ternera mexicano, realza el caldo de ternera con chile, especias y un toque ácido de lima. 226 g, 425 kcal, 2.450 mg de sodio. 2.980 wones en E-mart. Tres minutos en el microondas."),
       points=dict(ko=["노브랜드 X 을지로 올디스타코 협업", "소고기 육수 + 칠리·라임의 비리아 스튜 풍미", "226g 425kcal·나트륨 2,450mg, 2,980원"],
                   en=["No Brand x Seoul's Oldies Taco", "Beef broth with chili and lime, birria style", "226 g, 425 kcal, 2,450 mg sodium; ₩2,980"]),
       reviews=[("멕시칸홀릭", 4, 3, "국물이 묵직하고 얼큰한데 라임 신맛이 살짝 돌아요.", "Deep, spicy broth with a light lime tang."),
                ("이마트단골", 4, 2, "2,980원에 이 양이면 한 끼로 든든해요.", "At ₩2,980 this much is a full meal."),
                ("라면탐정", 3, 3, "고수 향을 싫어하면 호불호가 갈릴 수 있어요.", "The herb aroma may split opinions.")]),

  dict(id="samyang-bigcup-jjajjaroni", ko="삼양 큰컵 짜짜로니", en="Samyang Big Cup Jjajjaroni",
       brand_ko="삼양", brand_en="Samyang", country="KR", cat="jjajang", formats=["cup"],
       poster="images/samyang-bigcup-jjajjaroni.jpg", posterFrom="삼양식품 공식몰 제품컷", tone="#5B3A22",
       taste=dict(heat=1, salt=4, savor=4, nutty=4, sweet=4, body=4, noodle=4, arom=2),
       price=dict(bag=None, cup=1400), released=None,
       desc=dict(
         ko="삼양 짜짜로니를 115g 큰컵에 담은 짜장 컵라면. 춘장 향이 진하고 단맛이 절제된 짜장 소스가 쫄깃한 면발에 고루 배어든다. 115g 455kcal·나트륨 1,030mg. CU 1,400원(2026-12).",
         en="Samyang's Jjajjaroni black-bean noodles in a 115 g big cup. A deep chunjang sauce with restrained sweetness coats the springy noodles. 115 g, 455 kcal, 1,030 mg sodium. ₩1,400 at CU (December 2026).",
         zh="把三养炸酱面Jjajjaroni装进115克大杯的炸酱杯面。春酱香气浓郁、甜度克制的炸酱均匀裹住筋道的面条。115克、455千卡、钠1,030毫克。CU售价1,400韩元（2026年12月）。",
         ja="三養のチャチャロニを115gのビッグカップに詰めたジャージャー麺カップ。チュンジャンの香りが濃く甘さを抑えたソースが、コシのある麺によく絡む。115g・455kcal・ナトリウム1,030mg。CUで1,400ウォン（2026年12月）。",
         th="จาจาโรนีของซัมยางในถ้วยใหญ่ 115 กรัม ซอสจาจังหอมถั่วดำเข้มข้นหวานพอดีเคลือบเส้นหนึบ 115 กรัม 455 กิโลแคลอรี โซเดียม 1,030 มก. ราคา 1,400 วอนที่ CU (ธันวาคม 2026)",
         vi="Mì Jjajjaroni của Samyang trong cốc lớn 115 g. Sốt tương đen chunjang đậm hương, ngọt vừa phải phủ đều sợi mì dai. 115 g, 455 kcal, natri 1.030 mg. Giá 1.400 won tại CU (12/2026).",
         es="Los fideos con salsa de judía negra Jjajjaroni de Samyang en un vaso grande de 115 g. Una salsa chunjang intensa y poco dulce cubre unos fideos elásticos. 115 g, 455 kcal, 1.030 mg de sodio. 1.400 wones en CU (diciembre de 2026)."),
       points=dict(ko=["삼양 짜짜로니를 115g 큰컵으로", "진한 춘장 향 + 절제된 단맛", "115g 455kcal·나트륨 1,030mg, 1,400원"],
                   en=["Jjajjaroni in a 115 g big cup", "Deep chunjang aroma, restrained sweetness", "115 g, 455 kcal, 1,030 mg sodium; ₩1,400"]),
       reviews=[("짜장성애자", 4, 1, "큰컵이라 양이 넉넉하고 짜장 향이 진해요.", "Generous portion with a deep black-bean aroma."),
                ("야식러", 4, 2, "물 버리고 비비는 짜장컵 중엔 믿고 먹는 맛.", "A reliable cup jjajang when you drain and mix."),
                ("가성비헌터", 4, 3, "1,400원에 이 양이면 가성비 좋아요.", "Good value at ₩1,400 for this size.")]),

  # ---------------------------------------------------------------
  # 일본 5종 (나트륨은 日 食塩相当量(g)×393 환산)
  # ---------------------------------------------------------------
  dict(id="myojo-charumera-shotens-taidashi-shoyu", ko="명성 차루메라컵 쇼텐 도미다시 쇼유 라멘",
       en="Myojo Charumera Cup Shoten Sea Bream Soy Sauce Ramen",
       brand_ko="명성", brand_en="Myojo", country="JP", cat="soup", formats=["cup"],
       poster="images/myojo-charumera-shotens-taidashi-shoyu.jpg", posterFrom="명성 공식 제품컷(닛신 CDN)", tone="#D23B2E",
       taste=dict(heat=1, salt=4, savor=5, nutty=2, sweet=2, body=4, noodle=4, arom=4),
       price=dict(bag=None, cup=252), released="2026-11-30",
       desc=dict(
         ko="명성 차루메라컵의 2026년 11월 30일 신제품. '차루메라'와 TV 프로그램 '쇼텐'이 함께 60주년을 맞아 내놓은 기념 라면이다. 참돔(鯛) 육수와 간장의 감칠맛에 닭고기·멘마·파를 더한 잔치 국물 스타일. 65g(면 55g) 291kcal·나트륨 1,493mg(식염상당량 3.8g×393 환산). 252엔(세전), 끓는 물 270ml.",
         en="A 30 November 2026 release from Myojo's Charumera Cup: a 60th-anniversary collaboration between Charumera and the TV show 'Shoten'. A festive soy sauce ramen with sea bream (tai) dashi, chicken, menma and scallion. 65 g (55 g noodles), 291 kcal, 1,493 mg sodium (3.8 g salt equivalent × 393). ¥252 before tax, 270 ml boiling water.",
         zh="明星铃铛杯于2026年11月30日上市的新品。为“铃铛杯”与电视节目《笑点》共同迎来60周年而推出的纪念拉面。鲷鱼高汤与酱油的鲜味中加入鸡肉、笋干和葱。65克（面55克）、291千卡、钠1,493毫克（食盐相当量3.8克×393换算）。252日元（税前），沸水270毫升。",
         ja="明星チャルメラカップの2026年11月30日新商品。「チャルメラ」と「笑点」がともに60周年を迎える記念コラボ。鯛だしのふくよかな香りと旨みが広がる縁起の良い鯛だし醤油ラーメン。味付鶏肉・魚肉練り製品・メンマ・ねぎ入り。65g（めん55g）・291kcal・ナトリウム1,493mg（食塩相当量3.8g×393換算）。252円（税別）、熱湯270ml。",
         th="เมียวโจ จารุเมระ คัพ ออกวางขาย 30 พฤศจิกายน 2026 เป็นรุ่นครบรอบ 60 ปีร่วมกับรายการโชเท็น น้ำซุปโชยุหอมมันจากปลาไท่และโชยุ ใส่เนื้อไก่ปรุงรส เม็นมะ และต้นหอม 65 กรัม (เส้น 55 กรัม) 291 กิโลแคลอรี โซเดียม 1,493 มก. (เกลือ 3.8 กรัม × 393) 252 เยน (ก่อนภาษี) น้ำร้อน 270 มล.",
         vi="Sản phẩm mới ngày 30/11/2026 của Myojo Charumera Cup. Phiên bản kỷ niệm 60 năm hợp tác giữa Charumera và chương trình TV 'Shoten': mì vị xì dầu với nước dùng cá tráp (tai) kèm thịt gà, menma và hành lá. 65 g (mì 55 g), 291 kcal, natri 1.493 mg (muối 3,8 g × 393). 252 yên chưa thuế, 270 ml nước sôi.",
         es="Lanzamiento del 30 de noviembre de 2026 de Myojo Charumera Cup. Colaboración por el 60.º aniversario de Charumera y el programa de TV «Shoten»: un ramen festivo de salsa de soja con caldo de dorada (tai), pollo, menma y cebolleta. 65 g (55 g de fideos), 291 kcal, 1.493 mg de sodio (3,8 g de sal × 393). 252 yenes sin impuestos, 270 ml de agua hirviendo."),
       points=dict(ko=["차루메라 X 쇼텐 60주년 기념 라면", "참돔 다시 + 간장, 닭고기·멘마·파", "65g 291kcal·나트륨 1,493mg, 252엔"],
                   en=["Charumera x Shoten 60th anniversary", "Sea bream dashi soy broth with chicken, menma, scallion", "65 g, 291 kcal, 1,493 mg sodium; ¥252"]),
       reviews=[("국물성애자", 4, 4, "도미 향이 은은하게 올라오는 깔끔한 간장 국물.", "A clean soy broth with a gentle sea bream aroma."),
                ("면발탐험가", 4, 3, "차루메라 특유의 부드러운 면이 국물을 잘 머금어요.", "The soft Charumera noodles soak up the broth well."),
                ("일본컵면팬", 4, 4, "쇼텐 60주년 기념이라니 선물용으로도 좋아요.", "A 60th-anniversary tie-in that makes a fun gift.")]),

  dict(id="nissin-donbei-kitsune-soba", ko="닛신 돈베이 키츠네 소바", en="Nissin Donbei Kitsune Soba",
       brand_ko="닛신", brand_en="Nissin", country="JP", cat="soup", formats=["cup"],
       poster="images/nissin-donbei-kitsune-soba.jpg", posterFrom="닛신 공식 제품컷", tone="#1F3A6E",
       taste=dict(heat=1, salt=5, savor=5, nutty=2, sweet=2, body=4, noodle=4, arom=4),
       price=dict(bag=None, cup=248), released="2026-11-30",
       desc=dict(
         ko="닛신 돈베이의 2026년 11월 30일 신제품. 가쓰오와 다시마의 겹다시에 간장을 맞춘 국물에, 부드러운 유부 한 장과 가마보코·파를 올렸다. 산초가 들어간 '이로도리 시치미'가 별첨. 79g(면 61g) 367kcal·나트륨 2,044mg(식염상당량 5.2g×393 환산). 248엔(세전), 끓는 물 350ml.",
         en="A 30 November 2026 release from Nissin's Donbei. A broth of bonito and kelp layered with soy sauce carries a soft, fluffy fried tofu packet, fish cake and scallion; a colourful shichimi with sansho pepper comes separately. 79 g (61 g noodles), 367 kcal, 2,044 mg sodium (5.2 g salt equivalent × 393). ¥248 before tax, 350 ml boiling water.",
         zh="日清どん兵衛于2026年11月30日上市的新品。鲣鱼与昆布双重高汤配酱油的汤底，放上一片松软油豆腐、鱼糕和葱。另附加入山椒的彩色七味粉。79克（面61克）、367千卡、钠2,044毫克（食盐相当量5.2克×393换算）。248日元（税前），沸水350毫升。",
         ja="日清のどん兵衛の2026年11月30日新商品。鰹と昆布の重ねだしに醤油をきかせた上品なつゆに、丸大豆100%使用のふっくらおあげ、カマボコ、ネギをのせ、和山椒をきかせた彩り七味付き。79g（めん61g）・367kcal・ナトリウム2,044mg（食塩相当量5.2g×393換算）。248円（税別）、熱湯350ml。",
         th="นิสชิน ดงเบ รุ่นใหม่ออก 30 พฤศจิกายน 2026 น้ำซุปโชยุจากโบนิโตะและสาหร่ายคอมบุ ใส่ฟองเต้าหู้ทอดชิ้นนุ่ม ลูกชิ้นปลา และต้นหอม พร้อมผงชิชิมิหอมชานโชแยกซอง 79 กรัม (เส้น 61 กรัม) 367 กิโลแคลอรี โซเดียม 2,044 มก. (เกลือ 5.2 กรัม × 393) 248 เยน (ก่อนภาษี) น้ำร้อน 350 มล.",
         vi="Sản phẩm mới ngày 30/11/2026 của Nissin Donbei. Nước dùng kết hợp cá ngừ, rong biển và xì dầu, kèm đậu phụ chiên mềm xốp, chả cá và hành lá; gói shichimi thơm tiêu sansho để riêng. 79 g (mì 61 g), 367 kcal, natri 2.044 mg (muối 5,2 g × 393). 248 yên chưa thuế, 350 ml nước sôi.",
         es="Lanzamiento del 30 de noviembre de 2026 de Nissin Donbei. Caldo de bonito y alga kombu con salsa de soja, con un tierno bloque de tofu frito, pastel de pescado y cebolleta; un shichimi con pimienta sansho va aparte. 79 g (61 g de fideos), 367 kcal, 2.044 mg de sodio (5,2 g de sal × 393). 248 yenes sin impuestos, 350 ml de agua hirviendo."),
       points=dict(ko=["돈베이 2026년 11월 신제품 키츠네 소바", "가쓰오·다시마 겹다시 + 유부·가마보코·파", "79g 367kcal·나트륨 2,044mg, 248엔"],
                   en=["Donbei kitsune soba, new November 2026", "Bonito-kelp double dashi with fried tofu, fish cake, scallion", "79 g, 367 kcal, 2,044 mg sodium; ¥248"]),
       reviews=[("소바러버", 5, 4, "유부가 정말 부드럽고 국물이 깔끔해요.", "The fried tofu is wonderfully soft and the broth clean."),
                ("국물성애자", 4, 4, "별첨 시치미를 넣으면 향이 확 살아나요.", "The separate shichimi really lifts the aroma."),
                ("가벼운한끼", 4, 3, "돈베이 소바는 언제 먹어도 실패 없어요.", "Donbei soba never disappoints.")]),

  dict(id="acecook-hachiya-asahikawa-shoyu-oomori", ko="에이스콕 하치야 아사히카와 쇼유 라멘 대형",
       en="Acecook Hachiya Asahikawa Soy Sauce Ramen Large",
       brand_ko="에이스콕", brand_en="Acecook", country="JP", cat="soup", formats=["cup"],
       poster="images/acecook-hachiya-asahikawa-shoyu-oomori.jpg", posterFrom="에이스콕 공식 보도자료 제품컷", tone="#1F6B45",
       taste=dict(heat=1, salt=5, savor=5, nutty=3, sweet=2, body=5, noodle=4, arom=4),
       price=dict(bag=None, cup=266), released="2026-11-16",
       desc=dict(
         ko="홋카이도 아사히카와의 노포 라멘집 '하치야' 간판 메뉴를 대형 컵면으로 만든 제품. 돼지뼈 베이스에 해물 감칠맛, 고소하게 태운 라드 향을 더한 간장 국물에 돼지고기 차슈와 파를 올렸다. 2026년 11월 16일 홋카이도 한정 출시. 122g(면 90g) 461kcal·나트륨 2,987mg(식염상당량 7.6g×393 환산). 266엔(세전), 끓는 물 500ml.",
         en="A large cup version of the signature bowl from Hachiya, a long-running ramen shop in Asahikawa, Hokkaido. Pork-based soy broth with seafood umami and a toasty burnt-lard aroma, topped with pork chashu and scallion. Released 16 November 2026, Hokkaido only. 122 g (90 g noodles), 461 kcal, 2,987 mg sodium (7.6 g salt equivalent × 393). ¥266 before tax, 500 ml boiling water.",
         zh="把北海道旭川老字号拉面店“蜂屋”的招牌面做成大份杯面。猪骨为底、带海鲜鲜味与焦香猪油香气的酱油汤，配叉烧和葱。2026年11月16日北海道限定上市。122克（面90克）、461千卡、钠2,987毫克（食盐相当量7.6克×393换算）。266日元（税前），沸水500毫升。",
         ja="北海道・旭川の老舗ラーメン店「蜂屋」の看板メニューを大盛りカップにした一杯。ポークベースに魚介の旨みと焦がしラードのコク深い香りをきかせた醤油スープに、焼豚とねぎを加えた。2026年11月16日、北海道限定発売。122g（めん90g）・461kcal・ナトリウム2,987mg（食塩相当量7.6g×393換算）。266円（税別）、熱湯500ml。",
         th="ราเมนถ้วยใหญ่จากเมนูซิกเนเจอร์ของร้านฮาชิยะ ร้านราเมนเก่าแก่ในเมืองอาซาฮิกาวะ ฮอกไกโด น้ำซุปโชยุฐานกระดูกหมูผสานอูมามิอาหารทะเลและกลิ่นน้ำมันหมูเผารมควัน ใส่ชาชูหมูและต้นหอม วางขาย 16 พฤศจิกายน 2026 เฉพาะฮอกไกโด 122 กรัม (เส้น 90 กรัม) 461 กิโลแคลอรี โซเดียม 2,987 มก. (เกลือ 7.6 กรัม × 393) 266 เยน (ก่อนภาษี) น้ำร้อน 500 มล.",
         vi="Phiên bản cốc lớn của món đặc trưng tại Hachiya, quán ramen lâu đời ở Asahikawa, Hokkaido. Nước dùng xì dầu nền xương heo với vị umami hải sản và hương mỡ heo rang cháy, kèm thịt heo chashu và hành lá. Ra mắt 16/11/2026, chỉ bán tại Hokkaido. 122 g (mì 90 g), 461 kcal, natri 2.987 mg (muối 7,6 g × 393). 266 yên chưa thuế, 500 ml nước sôi.",
         es="Versión grande en vaso del plato insignia de Hachiya, una ramenya tradicional de Asahikawa (Hokkaido). Caldo de soja con base de cerdo, umami de marisco y aroma de manteca quemada, con chashu de cerdo y cebolleta. Lanzado el 16 de noviembre de 2026, solo en Hokkaido. 122 g (90 g de fideos), 461 kcal, 2.987 mg de sodio (7,6 g de sal × 393). 266 yenes sin impuestos, 500 ml de agua hirviendo."),
       points=dict(ko=["아사히카와 노포 '하치야' 간판 메뉴", "돼지뼈 + 해물 감칠맛, 태운 라드 향", "122g 461kcal·나트륨 2,987mg, 266엔"],
                   en=["Asahikawa's long-running Hachiya ramen", "Pork base, seafood umami, burnt-lard aroma", "122 g, 461 kcal, 2,987 mg sodium; ¥266"]),
       reviews=[("국물성애자", 5, 5, "국물이 진하고 짜지 않아 끝까지 마시게 돼요.", "Rich but not overly salty — I finish every drop."),
                ("면발탐험가", 4, 4, "대형이라 면이 많고 씹는 맛이 좋아요.", "A big bowl with plenty of satisfying noodles."),
                ("삿포로여행자", 4, 4, "홋카이도 한정이라 여행 기념으로 딱이에요.", "Hokkaido-only, perfect as a souvenir.")]),

  dict(id="nissin-u-f-o-black-garimayo-ikasu", ko="닛신 U.F.O. BLACK 갈릭마요 블랙 오징어먹물 소스 야키소바",
       en="Nissin U.F.O. BLACK Garlic Mayo Black Squid Ink Sauce Yakisoba",
       brand_ko="닛신", brand_en="Nissin", country="JP", cat="stir", formats=["cup"],
       poster="images/nissin-u-f-o-black-garimayo-ikasu.jpg", posterFrom="닛신 공식 제품컷", tone="#1A1A1A",
       taste=dict(heat=2, salt=4, savor=5, nutty=3, sweet=2, body=5, noodle=4, arom=4),
       price=dict(bag=None, cup=248), released="2026-11-16",
       desc=dict(
         ko="닛신 U.F.O.의 BLACK 시리즈 2026년 11월 16일 신제품. 오징어 먹물을 넣은 검은 소스에 마늘 조미료를 더한 면에, 갈릭 마요 소스와 붉은 고추를 올린 볶음 야키소바. 97g(면 85g) 445kcal·나트륨 1,493mg(식염상당량 3.8g×393 환산). 248엔(세전), 뜨거운 물 460ml.",
         en="A 16 November 2026 release in Nissin U.F.O.'s BLACK line. Garlic-seasoned noodles in a black squid-ink sauce come with garlic mayo sauce and red chili: a rich, dark yakisoba. 97 g (85 g noodles), 445 kcal, 1,493 mg sodium (3.8 g salt equivalent × 393). ¥248 before tax, 460 ml hot water.",
         zh="日清U.F.O. BLACK系列于2026年11月16日上市的新品。蒜味调味面条裹上加了墨鱼汁的黑色酱汁，再配蒜香蛋黄酱和红辣椒的浓郁炒面。97克（面85克）、445千卡、钠1,493毫克（食盐相当量3.8克×393换算）。248日元（税前），热水460毫升。",
         ja="日清焼そばBLACK U.F.O.の2026年11月16日新商品。イカスミを加えた黒いソースにガーリック調味料をきかせた麺に、ガリマヨソースと赤唐辛子を添えた濃厚な焼そば。97g（めん85g）・445kcal・ナトリウム1,493mg（食塩相当量3.8g×393換算）。248円（税別）、熱湯460ml。",
         th="นิสชิน U.F.O. BLACK รุ่นใหม่ออก 16 พฤศจิกายน 2026 เส้นปรุงกลิ่นกระเทียมคลุกซอสสีดำจากหมึก ใส่ซอสกระเทียมมายองเนสและพริกแดง ยากิโซบะรสเข้มข้น 97 กรัม (เส้น 85 กรัม) 445 กิโลแคลอรี โซเดียม 1,493 มก. (เกลือ 3.8 กรัม × 393) 248 เยน (ก่อนภาษี) น้ำร้อน 460 มล.",
         vi="Sản phẩm mới ra ngày 16/11/2026 thuộc dòng BLACK của Nissin U.F.O. Sợi mì tẩm tỏi với sốt đen làm từ mực, kèm sốt tỏi mayo và ớt đỏ — món yakisoba đậm đà. 97 g (mì 85 g), 445 kcal, natri 1.493 mg (muối 3,8 g × 393). 248 yên chưa thuế, 460 ml nước sôi.",
         es="Lanzamiento del 16 de noviembre de 2026 de la línea BLACK de Nissin U.F.O. Fideos con sabor a ajo en una salsa negra de tinta de calamar, con salsa de mayonesa al ajo y chile rojo: un yakisoba intenso. 97 g (85 g de fideos), 445 kcal, 1.493 mg de sodio (3,8 g de sal × 393). 248 yenes sin impuestos, 460 ml de agua caliente."),
       points=dict(ko=["U.F.O. BLACK 갈릭마요 오징어먹물 소스", "검은 소스 + 갈릭마요 + 붉은 고추", "97g 445kcal·나트륨 1,493mg, 248엔"],
                   en=["U.F.O. BLACK garlic mayo squid ink", "Black sauce, garlic mayo and red chili", "97 g, 445 kcal, 1,493 mg sodium; ¥248"]),
       reviews=[("야키소바팬", 4, 3, "오징어 먹물 향이 진하고 마요가 부드럽게 감싸요.", "Strong squid-ink aroma, mellowed by the mayo."),
                ("마늘러버", 4, 4, "마늘 향이 생각보다 세서 좋아요.", "The garlic punch is stronger than expected."),
                ("매운맛연구소", 3, 2, "매운맛은 거의 없고 감칠맛 위주예요.", "Barely spicy — mostly savoury depth.")]),

  dict(id="nissin-black-donbei-seabura-shoyu-udon", ko="닛신 BLACK 돈베이 등지방 간장 우동",
       en="Nissin BLACK Donbei Back-Fat Soy Sauce Udon",
       brand_ko="닛신", brand_en="Nissin", country="JP", cat="soup", formats=["cup"],
       poster="images/nissin-black-donbei-seabura-shoyu-udon.jpg", posterFrom="닛신 공식 제품컷", tone="#2B2B2B",
       taste=dict(heat=1, salt=5, savor=5, nutty=3, sweet=2, body=5, noodle=4, arom=4),
       price=dict(bag=None, cup=248), released="2026-11-16",
       desc=dict(
         ko="닛신 'BLACK 돈베이'의 2026년 11월 16일 신제품. 진한 간장에 등지방의 고소함과 마늘 향을 더해 검게 물들인 국물에 유부·계란·파를 올린 우동. 94g(면 63g) 377kcal·나트륨 1,847mg(식염상당량 4.7g×393 환산). 248엔(세전), 끓는 물 360ml.",
         en="A 16 November 2026 release from Nissin's BLACK Donbei line. A jet-black udon broth built on rich soy sauce with back-fat richness and garlic, topped with fried tofu, egg and scallion. 94 g (63 g noodles), 377 kcal, 1,847 mg sodium (4.7 g salt equivalent × 393). ¥248 before tax, 360 ml boiling water.",
         zh="日清“BLACK どん兵衛”于2026年11月16日上市的新品。在浓郁酱油中加入背脂的醇厚与蒜香的乌黑汤底，放上油豆腐、鸡蛋和葱。94克（面63克）、377千卡、钠1,847毫克（食盐相当量4.7克×393换算）。248日元（税前），沸水360毫升。",
         ja="日清のBLACKどん兵衛の2026年11月16日新商品。濃口醤油をベースに背脂のこってり感とニンニクの風味をきかせた真っ黒なつゆに、味付油揚げ・味付卵・ねぎをのせたうどん。94g（めん63g）・377kcal・ナトリウム1,847mg（食塩相当量4.7g×393換算）。248円（税別）、熱湯360ml。",
         th="นิสชิน BLACK ดงเบ รุ่นใหม่ออก 16 พฤศจิกายน 2026 น้ำซุปอุด้งสีดำสนิทจากซีอิ๊วเข้มข้น เพิ่มความมันของมันหมูหลังและกลิ่นกระเทียม ใส่ฟองเต้าหู้ทอด ไข่ และต้นหอม 94 กรัม (เส้น 63 กรัม) 377 กิโลแคลอรี โซเดียม 1,847 มก. (เกลือ 4.7 กรัม × 393) 248 เยน (ก่อนภาษี) น้ำร้อน 360 มล.",
         vi="Sản phẩm mới ngày 16/11/2026 của dòng BLACK Donbei (Nissin). Nước dùng udon đen kịt từ xì dầu đậm, thêm vị béo của mỡ lưng và hương tỏi, kèm đậu phụ chiên, trứng và hành lá. 94 g (mì 63 g), 377 kcal, natri 1.847 mg (muối 4,7 g × 393). 248 yên chưa thuế, 360 ml nước sôi.",
         es="Lanzamiento del 16 de noviembre de 2026 de la línea BLACK Donbei de Nissin. Caldo de udon negro intenso a base de salsa de soja, con grasa de cerdo y ajo, con tofu frito, huevo y cebolleta. 94 g (63 g de fideos), 377 kcal, 1.847 mg de sodio (4,7 g de sal × 393). 248 yenes sin impuestos, 360 ml de agua hirviendo."),
       points=dict(ko=["BLACK 돈베이 등지방 간장 우동", "진한 간장 + 등지방 + 마늘 향", "94g 377kcal·나트륨 1,847mg, 248엔"],
                   en=["BLACK Donbei back-fat soy udon", "Rich soy, back fat and a garlic lift", "94 g, 377 kcal, 1,847 mg sodium; ¥248"]),
       reviews=[("국물성애자", 4, 4, "등지방 때문인지 국물이 아주 고소해요.", "The back fat makes the broth wonderfully rich."),
                ("우동팬", 4, 4, "검은 국물이지만 짜지 않고 마늘 향이 좋아요.", "Dark broth, but not salty, with a nice garlic note."),
                ("면발탐험가", 4, 3, "돈베이 우동면은 부드럽고 국물을 잘 머금어요.", "Soft udon noodles that hold the broth well.")]),

  # ---------------------------------------------------------------
  # 해외 5종 (미국 3 · 태국 2)
  # ---------------------------------------------------------------
  dict(id="maruchan-instant-lunch-flamin-hot-chicken-us", ko="마루짱 인스턴트 런치 플레이밍 핫 치킨 (미국)",
       en="Maruchan Instant Lunch Flamin' Hot Chicken (US)",
       brand_ko="마루짱", brand_en="Maruchan", country="US", cat="soup", formats=["cup"],
       poster="images/maruchan-instant-lunch-flamin-hot-chicken-us.jpg", posterFrom="마루짱 미국 공식 제품컷", tone="#E85D04",
       taste=dict(heat=4, salt=5, savor=4, nutty=2, sweet=2, body=4, noodle=3, arom=4),
       price=dict(bag=None, cup=0.78), released="2026-04-06",
       desc=dict(
         ko="미국 마루짱이 2026년 4월 6일 월마트에서 먼저 내놓은 '인스턴트 런치' 신제품. 치즈 플레이버 치토스 '플레이밍 핫'과 마루짱 치킨 라면을 합친 것으로, 진한 치킨 국물에 매콤한 칠리 열기와 은은한 치즈 풍미를 더했다. 인공색소 무첨가. 64g(2.25oz) 280kcal·나트륨 1,330mg. 미국 Publix $0.78.",
         en="Maruchan USA's new Instant Lunch, launched at Walmart on 6 April 2026. It blends Cheetos Flamin' Hot cheese flavour with Maruchan chicken ramyun: a rich chicken broth with blazing chili heat and a hint of cheese. No artificial dyes or colours. 64 g (2.25 oz), 280 kcal, 1,330 mg sodium. $0.78 at Publix.",
         zh="美国Maruchan于2026年4月6日在沃尔玛率先推出的Instant Lunch新品。把奇多奶酪味“Flamin' Hot”与Maruchan鸡肉拉面结合，浓郁鸡汤中带火辣的辣椒热度和淡淡的奶酪香。无人工色素。64克（2.25盎司）、280千卡、钠1,330毫克。美国Publix售0.78美元。",
         ja="米国マルちゃんが2026年4月6日にウォルマートで先行発売したインスタントランチの新作。チートスのチーズ味「フレイミングホット」とマルちゃんのチキンラーメンを合わせ、濃厚なチキンスープに灼熱のチリの辛さとほのかなチーズの風味を加えた。人工着色料不使用。64g（2.25oz）・280kcal・ナトリウム1,330mg。米国Publixで$0.78。",
         th="มารุจัง สหรัฐฯ วางขายอินสแตนท์ลันช์รุ่นใหม่ที่วอลมาร์ทเมื่อ 6 เมษายน 2026 ผสานรสชีส Cheetos Flamin' Hot กับบะหมี่ไก่ของมารุจัง น้ำซุปไก่เข้มข้น เผ็ดร้อนจากพริกและมีกลิ่นชีสอ่อน ๆ ไม่ใส่สีสังเคราะห์ 64 กรัม (2.25 ออนซ์) 280 กิโลแคลอรี โซเดียม 1,330 มก. Publix $0.78",
         vi="Sản phẩm Instant Lunch mới của Maruchan Mỹ, bán trước tại Walmart từ 6/4/2026. Kết hợp hương phô mai Cheetos Flamin' Hot với mì gà Maruchan: nước dùng gà đậm, vị cay nồng của ớt và chút phô mai. Không phẩm màu nhân tạo. 64 g (2.25 oz), 280 kcal, natri 1.330 mg. Giá $0.78 tại Publix.",
         es="El nuevo Instant Lunch de Maruchan EE. UU., lanzado en Walmart el 6 de abril de 2026. Combina el sabor a queso Flamin' Hot de Cheetos con el ramen de pollo de Maruchan: caldo de pollo intenso con picante de chile y un toque de queso. Sin colorantes artificiales. 64 g (2,25 oz), 280 kcal, 1.330 mg de sodio. 0,78 $ en Publix."),
       points=dict(ko=["마루짱 X 치토스 플레이밍 핫 콜라보", "치킨 국물 + 매콤 칠리 + 체다 치즈 풍미", "64g 280kcal·나트륨 1,330mg, $0.78"],
                   en=["Maruchan x Cheetos Flamin' Hot", "Chicken broth with chili heat and cheddar", "64 g, 280 kcal, 1,330 mg sodium; $0.78"]),
       reviews=[("매운맛연구소", 4, 4, "치토스 향이 나면서 은근히 매워요.", "It smells like Cheetos and packs a sneaky heat."),
                ("미국라면팬", 3, 3, "치즈 향이 강해서 호불호가 갈릴 수 있어요.", "The cheese aroma is strong and may divide people."),
                ("가성비헌터", 4, 4, "0.78달러면 간식으로 부담 없어요.", "At $0.78 it is an easy snack.")]),

  dict(id="nissin-cupnoodles-kansas-city-bbq-us", ko="닛신 컵누들 캔자스시티 BBQ (미국)",
       en="Nissin Cup Noodles Kansas City BBQ (US)",
       brand_ko="닛신", brand_en="Nissin", country="US", cat="soup", formats=["cup"],
       poster="images/nissin-cupnoodles-kansas-city-bbq-us.jpg", posterFrom="닛신 보도사진 크롭(Kansas City BBQ)", tone="#B23A2A",
       taste=dict(heat=1, salt=5, savor=4, nutty=2, sweet=4, body=4, noodle=3, arom=4),
       price=dict(bag=None, cup=1.18), released="2026-06-09",
       desc=dict(
         ko="미국 닛신이 2026년 6월 9일 월마트 한정으로 내놓은 컵누들 한정판. 캔자스시티식 BBQ 소스를 옮겨 토마토 베이스에 마늘·양파·훈연향·돼지고기 풍미를 겹겹이 쌓았다. 4분 조리. 85g(3oz) 380kcal·나트륨 1,280mg. 월마트 $1.18.",
         en="A limited-edition Cup Noodles from Nissin USA, exclusive to Walmart from 9 June 2026. Kansas City-style BBQ in a cup: a tomato-based sauce layered with garlic, onion, a hint of smoke and pork notes. Ready in four minutes. 85 g (3 oz), 380 kcal, 1,280 mg sodium. $1.18 at Walmart.",
         zh="美国日清于2026年6月9日在沃尔玛限时发售的Cup Noodles。把堪萨斯城风味烧烤酱装进杯中：番茄为底的酱汁层层叠加蒜、洋葱、烟熏香和猪肉风味。4分钟即可。85克（3盎司）、380千卡、钠1,280毫克。沃尔玛1.18美元。",
         ja="米国日清が2026年6月9日からウォルマート限定で発売したカップヌードルの限定味。カンザスシティ風BBQソースを再現し、トマトベースにガーリック・オニオン・スモークの香り・ポークの旨みを重ねた。調理4分。85g（3oz）・380kcal・ナトリウム1,280mg。ウォルマートで$1.18。",
         th="คัพนูดเดิลรุ่นจำกัดของนิสชินสหรัฐฯ ขายเฉพาะที่วอลมาร์ทตั้งแต่ 9 มิถุนายน 2026 ซอสบาร์บีคิวสไตล์แคนซัสซิตีในถ้วย ฐานมะเขือเทศผสานกระเทียม หัวหอม กลิ่นควัน และรสหมู ใช้เวลา 4 นาที 85 กรัม (3 ออนซ์) 380 กิโลแคลอรี โซเดียม 1,280 มก. วอลมาร์ท $1.18",
         vi="Phiên bản giới hạn của Cup Noodles (Nissin Mỹ), chỉ bán tại Walmart từ 9/6/2026. Sốt BBQ kiểu Kansas City trong cốc: nền cà chua kết hợp tỏi, hành, hương khói và vị thịt heo. Chế biến 4 phút. 85 g (3 oz), 380 kcal, natri 1.280 mg. Giá $1.18 tại Walmart.",
         es="Edición limitada de Cup Noodles de Nissin EE. UU., exclusiva de Walmart desde el 9 de junio de 2026. BBQ estilo Kansas City en vaso: salsa de tomate con capas de ajo, cebolla, un toque de humo y notas de cerdo. Listo en cuatro minutos. 85 g (3 oz), 380 kcal, 1.280 mg de sodio. 1,18 $ en Walmart."),
       points=dict(ko=["월마트 한정 캔자스시티 BBQ 컵누들", "토마토 베이스 + 마늘·양파·훈연향·돼지고기", "85g 380kcal·나트륨 1,280mg, $1.18"],
                   en=["Walmart-exclusive Kansas City BBQ Cup Noodles", "Tomato base with garlic, onion, smoke and pork", "85 g, 380 kcal, 1,280 mg sodium; $1.18"]),
       reviews=[("바비큐팬", 4, 2, "달콤 새콤한 BBQ 소스 맛이 꽤 잘 살아 있어요.", "The sweet-tangy BBQ sauce comes through well."),
                ("라면탐정", 3, 1, "매운맛은 거의 없고 토마토 산미가 강해요.", "Barely spicy; the tomato tang is strong."),
                ("미국라면팬", 3, 2, "호불호가 갈리지만 한정판이라 한 번은 먹어볼 만해요.", "Divisive, but worth a try for a limited edition.")]),

  dict(id="maruchan-saucy-noods-spicy-creamy-chicken-us", ko="마루짱 소시 누드 스파이시 크리미 치킨 (미국)",
       en="Maruchan Saucy Noods Spicy Creamy Chicken (US)",
       brand_ko="마루짱", brand_en="Maruchan", country="US", cat="stir", formats=["bag"],
       poster="images/maruchan-saucy-noods-spicy-creamy-chicken-us.jpg", posterFrom="마루짱 미국 공식 제품컷", tone="#D94F8A",
       taste=dict(heat=3, salt=5, savor=5, nutty=2, sweet=2, body=5, noodle=4, arom=4),
       price=dict(bag=1.29, cup=None), released="2026-01-15",
       desc=dict(
         ko="미국 마루짱이 2026년 1월 15일 내놓은 볶음면 라인 '소시 누드'의 한 맛. 넓적한 면에 로마노·체다 치즈의 크리미한 소스와 매콤한 치킨 풍미를 입힌 스타일. 93.6g(3.3oz) 410kcal·나트륨 1,290mg. 미국 판매가 $1.29.",
         en="One of the two launch flavours of Maruchan USA's Saucy Noods stir-fry noodle line, out 15 January 2026. Wide noodles coated in a creamy Romano-and-cheddar sauce with savoury, spicy chicken flavour. 93.6 g (3.3 oz), 410 kcal, 1,290 mg sodium. $1.29 in US stores.",
         zh="美国Maruchan于2026年1月15日推出的炒面系列“Saucy Noods”中的一款。宽面裹上罗马诺与切达奶酪的奶油酱，带香辣鸡肉风味。93.6克（3.3盎司）、410千卡、钠1,290毫克。美国售价1.29美元。",
         ja="米国マルちゃんが2026年1月15日に発売した焼きそば風ライン「ソーシー ヌードルズ」の一つ。幅広麺にロマーノとチェダーチーズのクリーミーなソース、スパイシーなチキン風味を絡めた。93.6g（3.3oz）・410kcal・ナトリウム1,290mg。米国販売価格$1.29。",
         th="หนึ่งในสองรสชาติเปิดตัวของラインบะหมี่ผัด Saucy Noods จากมารุจังสหรัฐฯ วางขาย 15 มกราคม 2026 เส้นแบนคลุกซอสครีมชีสโรมาโนและเชดดาร์ รสไก่เผ็ดเข้มข้น 93.6 กรัม (3.3 ออนซ์) 410 กิโลแคลอรี โซเดียม 1,290 มก. ราคา $1.29 ในสหรัฐฯ",
         vi="Một trong hai hương vị ra mắt của dòng mì xào Saucy Noods (Maruchan Mỹ) ngày 15/1/2026. Sợi mì bản rộng phủ sốt kem phô mai Romano và cheddar, vị gà cay đậm. 93,6 g (3.3 oz), 410 kcal, natri 1.290 mg. Giá $1.29 tại Mỹ.",
         es="Uno de los dos sabores de lanzamiento de Saucy Noods, la línea de fideos salteados de Maruchan EE. UU. (15 de enero de 2026). Fideos anchos con salsa cremosa de queso Romano y cheddar y sabor a pollo picante. 93,6 g (3,3 oz), 410 kcal, 1.290 mg de sodio. 1,29 $ en EE. UU."),
       points=dict(ko=["마루짱 신라인 '소시 누드' 볶음면", "로마노·체다 치즈 크리미 소스 + 매콤 치킨", "93.6g 410kcal·나트륨 1,290mg, $1.29"],
                   en=["Maruchan's Saucy Noods stir-fry line", "Creamy Romano-cheddar sauce with spicy chicken", "93.6 g, 410 kcal, 1,290 mg sodium; $1.29"]),
       reviews=[("치즈덕후", 4, 3, "치즈 소스가 꾸덕하고 매운맛이 적당히 올라와요.", "Thick cheesy sauce with a moderate kick."),
                ("야식러", 4, 3, "넓적한 면이라 한 그릇 먹는 느낌이 있어요.", "Wide noodles make it feel like a real bowl."),
                ("라면탐정", 3, 3, "조금 짜고 느끼해서 물이 생각나요.", "A bit salty and rich — you'll want water.")]),

  dict(id="mama-ok-rose-high-protein-th", ko="마마 OK 로제 하이 프로틴 (태국)",
       en="Mama OK ROSE' High Protein (Thailand)",
       brand_ko="마마", brand_en="Mama", country="TH", cat="stir", formats=["bag"],
       poster="images/mama-ok-rose-high-protein-th.jpg", posterFrom="판매처 제품컷(Lotus's)", tone="#B01E45",
       taste=dict(heat=3, salt=4, savor=4, nutty=2, sweet=3, body=4, noodle=4, arom=4),
       price=dict(bag=25, cup=None), released="2026-11-06",
       desc=dict(
         ko="태국 마마가 2026년 11월 6일 내놓은 기능성 로제 라인 'MAMA OK ROSE'의 고단백 버전. 고추장의 매운맛에 토마토 크림의 부드러움을 합친 한국식 로제 소스를 적은 물에 졸여 면에 입혔다. 한 봉지에 단백질 17g. 95g, 25바트. 6개월 한정 판매.",
         en="The high-protein version of MAMA OK ROSE', a functional rosé line from Thailand's Mama launched on 6 November 2026. A Korean-style rosé sauce — gochujang heat softened with tomato cream — is reduced with little water and tossed through the noodles. 17 g of protein per pack. 95 g, ฿25, a six-month limited run.",
         zh="泰国Mama于2026年11月6日推出的功能性玫瑰酱系列“MAMA OK ROSE”的高蛋白版。韩式玫瑰酱把辣椒酱的辣与番茄奶油的柔滑结合，用少量水收汁后拌入面中。每包蛋白质17克。95克，25泰铢，限时销售6个月。",
         ja="タイのママが2026年11月6日に出した機能性ロゼライン「MAMA OK ROSE'」の高たんぱく版。コチュジャンの辛さにトマトクリームのまろやかさを合わせた韓国風ロゼソースを、少ない水で煮詰めて麺に絡めた。1袋たんぱく質17g。95g、฿25。6か月限定販売。",
         th="รุ่นโปรตีนสูงของ MAMA OK ROSE' ไลน์บะหมี่ฟังก์ชันจากมาม่าไทย เปิดตัว 6 พฤศจิกายน 2026 ซอสโรเซ่สไตล์เกาหลี ผสมความเผ็ดของโคชูจังกับความครีมมี่ของครีมมะเขือเทศ ตุ๋นด้วยน้ำน้อยแล้วคลุกเส้น โปรตีน 17 กรัมต่อซอง 95 กรัม ฿25 ขายจำกัด 6 เดือน",
         vi="Phiên bản giàu đạm của MAMA OK ROSE', dòng mì chức năng của Mama Thái Lan ra mắt ngày 6/11/2026. Sốt rosé kiểu Hàn — vị cay gochujang hòa với kem cà chua — được rút nước với ít nước rồi trộn đều vào mì. 17 g đạm mỗi gói. 95 g, ฿25, bán giới hạn 6 tháng.",
         es="La versión alta en proteína de MAMA OK ROSE', la línea funcional de rosé de Mama (Tailandia), lanzada el 6 de noviembre de 2026. Una salsa rosé al estilo coreano —picante de gochujang suavizado con crema de tomate— se reduce con poca agua y se mezcla con los fideos. 17 g de proteína por paquete. 95 g, ฿25, venta limitada a seis meses."),
       points=dict(ko=["마마 OK ROSE 고단백 버전(단백질 17g)", "고추장 매운맛 + 토마토 크림 로제 소스", "95g, 25바트, 6개월 한정"],
                   en=["High-protein MAMA OK ROSE' (17 g protein)", "Gochujang heat with tomato-cream rosé sauce", "95 g, ฿25, six-month limited run"]),
       reviews=[("헬시라면", 4, 3, "닭가슴살 없이도 단백질 17g이라 아침으로 좋아요.", "17 g of protein without chicken — handy for breakfast."),
                ("로제팬", 4, 3, "로제 소스가 꾸덕하고 매운맛은 은은해요.", "Thick rosé sauce with a mild heat."),
                ("태국라면팬", 3, 2, "25바트면 현지 기준으로는 조금 비싼 편이에요.", "At ฿25 it is a little pricey for local noodles.")]),

  dict(id="mama-dried-squid-soup-th", ko="마마 건오징어 수프맛 (태국)",
       en="Mama Dried Squid Soup Flavour (Thailand)",
       brand_ko="마마", brand_en="Mama", country="TH", cat="soup", formats=["bag"],
       poster="images/mama-dried-squid-soup-th.jpg", posterFrom="판매처 제품컷(Lotus's)", tone="#1E6FA8",
       taste=dict(heat=1, salt=4, savor=5, nutty=1, sweet=2, body=3, noodle=4, arom=4),
       price=dict(bag=7, cup=None), released="2026-07",
       desc=dict(
         ko="태국 마마가 2026년 6월 약 10년 만에 내놓은 7바트 저가 라인 신제품. 건새우와 건오징어로 맑은 수프를 내어 담백하고 감칠맛 도는 국물이 특징이다. 60g, 7바트. 편의점 판매는 2026년 7월 말부터.",
         en="One of two new 7-baht budget flavours that Thailand's Mama launched in June 2026 — its first in about a decade. Dried shrimp and dried squid make a light, savoury soup. 60 g, ฿7; in convenience stores from late July 2026.",
         zh="泰国Mama于2026年6月推出的7泰铢平价系列新品，是约十年来首次推出该价位新口味。用干虾和干鱿鱼熬出清淡鲜美的汤。60克，7泰铢。2026年7月底起在便利店销售。",
         ja="タイのママが2026年6月、約10年ぶりに7バーツ帯へ投入した新味の一つ。干しエビと干しイカで澄んだスープを取り、あっさりした旨みに仕上げた。60g、฿7。コンビニ販売は2026年7月下旬から。",
         th="หนึ่งในสองรสชาติใหม่ราคา 7 บาทของมาม่าไทยที่ออกเมื่อมิถุนายน 2026 เป็นรสใหม่ครั้งแรกในรอบราวทศวรรษ น้ำซุปใสหอมจากกุ้งแห้งและปลาหมึกแห้ง รสกลมกล่อม 60 กรัม ฿7 วางขายในร้านสะดวกซื้อตั้งแต่ปลายกรกฎาคม 2026",
         vi="Một trong hai hương vị mới giá 7 baht của Mama Thái Lan ra mắt tháng 6/2026 — lần đầu sau khoảng một thập kỷ. Tôm khô và mực khô nấu nước dùng trong, thanh vị. 60 g, ฿7; bán tại cửa hàng tiện lợi từ cuối tháng 7/2026.",
         es="Uno de los dos nuevos sabores de 7 baht de Mama (Tailandia), lanzados en junio de 2026, los primeros en una década. Gamba seca y calamar seco dan un caldo claro y sabroso. 60 g, ฿7; en tiendas de conveniencia desde finales de julio de 2026."),
       points=dict(ko=["마마 7바트 저가 라인 신제품", "건새우·건오징어로 낸 맑고 담백한 수프", "60g, 7바트, 2026년 7월 말 편의점 판매"],
                   en=["Mama's new 7-baht budget flavour", "Clear, savoury soup of dried shrimp and squid", "60 g, ฿7, convenience stores from late July 2026"]),
       reviews=[("국물성애자", 4, 2, "오징어 향이 은은하고 국물이 깔끔해요.", "A gentle squid aroma and a clean broth."),
                ("태국라면팬", 4, 3, "7바트에 이 맛이면 가성비 최고예요.", "For ฿7 the value is unbeatable."),
                ("라면탐정", 3, 2, "매운맛은 없고 담백한 해물 국물이에요.", "Not spicy — a mild seafood broth.")]),
]

NAMES = {
  "nobrand-oldestaco-birria-ramen": {"zh": "易买得NoBrand × Oldies Taco 比尔里亚拉面", "ja": "イーマートノーブランド × オールディーズタコ ビリアラーメン", "th": "โนแบรนด์ x โอลดี้ส์ทาโก บีเรียราเมน", "vi": "Mì Birria No Brand x Oldies Taco", "es": "Ramen Birria No Brand x Oldies Taco"},
  "samyang-bigcup-jjajjaroni": {"zh": "三养大杯Jjajjaroni炸酱面", "ja": "三養 ビッグカップ チャチャロニ", "th": "ซัมยาง บิ๊กคัพ จาจาโรนี", "vi": "Mì Jjajjaroni cốc lớn Samyang", "es": "Jjajjaroni vaso grande de Samyang"},
  "myojo-charumera-shotens-taidashi-shoyu": {"zh": "明星 铃铛杯 笑点 鲷鱼高汤酱油拉面", "ja": "明星 チャルメラカップ 笑点 鯛だし醤油ラーメン", "th": "เมียวโจ จารุเมระ คัพ โชเท็น ไท่ดาชิ โชยุ ราเมน", "vi": "Mì ly Charumera Shoten Dashi cá tráp vị xì dầu Myojo", "es": "Ramen de salsa de soja con caldo de dorada Charumera Cup Shoten de Myojo"},
  "nissin-donbei-kitsune-soba": {"zh": "日清 どん兵衛 狐狸荞麦面", "ja": "日清のどん兵衛 きつねそば", "th": "นิสชิน ดงเบ คิตสึเนะ โซบะ", "vi": "Mì kiều mạch Kitsune Donbei Nissin", "es": "Soba Kitsune Donbei de Nissin"},
  "acecook-hachiya-asahikawa-shoyu-oomori": {"zh": "Acecook 蜂屋 旭川酱油拉面 大份", "ja": "エースコック 蜂屋 旭川醤油ラーメン 大盛り", "th": "เอซคุก ฮาชิยะ อาซาฮิกาวะ โชยุ ราเมน ใหญ่", "vi": "Mì Hachiya Asahikawa vị xì dầu cỡ lớn Acecook", "es": "Ramen de salsa de soja Asahikawa Hachiya grande de Acecook"},
  "nissin-u-f-o-black-garimayo-ikasu": {"zh": "日清 U.F.O. BLACK 蒜香蛋黄酱黑墨鱼汁炒面", "ja": "日清焼そばBLACK U.F.O. ガリマヨブラックイカスミソース焼そば", "th": "นิสชิน U.F.O. BLACK ยากิโซบะ ซอสหมึกดำกระเทียมมายองเนส", "vi": "Mì xào U.F.O. BLACK sốt mực đen tỏi mayo Nissin", "es": "Yakisoba U.F.O. BLACK con salsa de tinta de calamar y mayonesa de ajo de Nissin"},
  "nissin-black-donbei-seabura-shoyu-udon": {"zh": "日清 BLACK どん兵衛 背脂酱油乌冬面", "ja": "日清のBLACKどん兵衛 背脂醤油黒うどん", "th": "นิสชิน BLACK ดงเบ อุด้งโชยุน้ำมันหมูหลัง", "vi": "Mì udon sốt xì dầu mỡ heo Donbei BLACK Nissin", "es": "Udon de salsa de soja con grasa de cerdo Donbei BLACK de Nissin"},
  "maruchan-instant-lunch-flamin-hot-chicken-us": {"zh": "Maruchan Instant Lunch Flamin' Hot 辣味鸡肉杯面（美国）", "ja": "マルちゃん インスタントランチ フレイミングホット チキン（米国）", "th": "มารุจัง อินสแตนท์ลันช์ เฟลมมิงฮอต ชิกเกน (สหรัฐฯ)", "vi": "Mì ly Instant Lunch Flamin' Hot vị gà Maruchan (Mỹ)", "es": "Sopa instantánea en vaso Instant Lunch Flamin' Hot sabor pollo de Maruchan (EE. UU.)"},
  "nissin-cupnoodles-kansas-city-bbq-us": {"zh": "日清 Cup Noodles 堪萨斯城烧烤味（美国）", "ja": "日清 カップヌードル カンザスシティBBQ（米国）", "th": "นิสชิน คัพนูดเดิล แคนซัสซิตี บาร์บีคิว (สหรัฐฯ)", "vi": "Cup Noodles Kansas City BBQ Nissin (Mỹ)", "es": "Cup Noodles Kansas City BBQ de Nissin (EE. UU.)"},
  "maruchan-saucy-noods-spicy-creamy-chicken-us": {"zh": "Maruchan Saucy Noods 香辣奶油鸡肉炒面（美国）", "ja": "マルちゃん ソーシー ヌードルズ スパイシー クリーミー チキン（米国）", "th": "มารุจัง ซอสซี นูดส์ สไปซี ครีมี ชิกเกน (สหรัฐฯ)", "vi": "Mì xào Saucy Noods Spicy Creamy Chicken Maruchan (Mỹ)", "es": "Fideos salteados Saucy Noods Spicy Creamy Chicken de Maruchan (EE. UU.)"},
  "mama-ok-rose-high-protein-th": {"zh": "MAMA OK ROSE' 高蛋白韩式玫瑰酱拌面（泰国）", "ja": "ママ OK ロゼ ハイプロテイン（タイ）", "th": "มาม่า โอเค โรเซ่ โปรตีนสูง (ไทย)", "vi": "Mì trộn MAMA OK ROSE' giàu đạm (Thái Lan)", "es": "Fideos MAMA OK ROSE' altos en proteína (Tailandia)"},
  "mama-dried-squid-soup-th": {"zh": "MAMA 干鱿鱼汤味（泰国）", "ja": "ママ 干しイカスープ味（タイ）", "th": "มาม่า รสซุปปลาหมึกแห้ง (ไทย)", "vi": "Mì MAMA vị súp mực khô (Thái Lan)", "es": "Fideos MAMA sabor sopa de calamar seco (Tailandia)"},
}

BRANDS = {}

UI = {
  "sortP100Kcal": {"zh": "每100克热量从低到高", "ja": "100gあたりカロリーが低い順", "th": "แคลอรีต่อ 100 กรัมต่ำสุด", "vi": "Ít calo nhất trên 100 g", "es": "Menos kcal por 100 g"},
  "sortP100Na": {"zh": "每100克钠含量从低到高", "ja": "100gあたりナトリウムが少ない順", "th": "โซเดียมต่อ 100 กรัมต่ำสุด", "vi": "Ít natri nhất trên 100 g", "es": "Menos sodio por 100 g"},
}
