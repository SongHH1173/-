# -*- coding: utf-8 -*-
"""v37 신규 13종 데이터 (2026-12-20 확인분).

국내 6종(편의점 신상·미등록 인기 품목) + 해외 7종(일본 4·중국 1·대만 1·필리핀 1).
중량·열량·나트륨은 제조사·판매처·식약처 DB·현지 영양표시에서 확인된 값만 넣는다.
확인되지 않은 값(출시일·가격·나트륨 등)은 비운다.
"""

ITEMS = [
  # ---------------------------------------------------------------
  # 국내 (6종)
  # ---------------------------------------------------------------
  dict(id="chilgab-buldak-jjolmyeon-cup", ko="칠갑 불닭쫄면 컵", en="Chilgab Buldak Jjolmyeon Cup",
       brand_ko="칠갑농산", brand_en="Chilgab Nongsan", country="KR", cat="mix", formats=["cup"],
       poster="images/chilgab-buldak-jjolmyeon-cup.jpg", posterFrom="CU 제품컷", tone="#C72C2C",
       taste=dict(heat=4, salt=3, savor=3, nutty=2, sweet=4, body=3, noodle=5, arom=3),
       price=dict(bag=None, cup=3900), released=None,
       desc=dict(
         ko="CU에서 3,900원에 판매 중인 칠갑농산의 불닭쫄면 컵. 쫄깃한 쫄면에 매콤달콤한 불닭 양념을 비벼 먹는다. 칠갑농산이 만든 편의점용 쫄면 용기 제품이다.",
         en="Chilgab Nongsan's Buldak Jjolmyeon cup, sold at CU for ₩3,900. Chewy jjolmyeon noodles tossed in a sweet-hot buldak-style sauce.",
         zh="七甲农产专为便利店推出的火鸡辣味筋面杯，CU 售价3,900韩元。Q弹的筋面拌上甜辣火鸡酱。",
         ja="チルガプ農産がコンビニ向けに作ったプルダク風チョルミョンカップ。CUで3,900ウォン。コシのあるチョルミョンに甘辛いプルダク風ソースを絡めて食べる。",
         th="บะหมี่จ็อลมยอนซอสพุลดักถ้วยของชิลกับนงซาน ขายที่ CU 3,900 วอน เส้นจ็อลมยอนเหนียวนุ่มคลุกซอสพุลดักหวานเผ็ด",
         vi="Cốc mì jjolmyeon sốt buldak của Chilgab Nongsan, bán tại CU giá 3.900 won. Sợi jjolmyeon dai trộn sốt buldak cay ngọt.",
         es="Vaso de fideos jjolmyeon al estilo buldak de Chilgab Nongsan, a 3.900 wones en CU. Fideos jjolmyeon tiernos con salsa buldak dulce y picante."),
       points=dict(ko=["CU 판매 3,900원", "쫄긴 쫄면 + 매콤달콤 불닭 양념", "칠갑농산 제조"],
                   en=["₩3,900 at CU", "Chewy jjolmyeon with sweet-hot buldak sauce", "Made by Chilgab Nongsan"]),
       reviews=[("매운맛연구소", 4, 4, "쫄면 식감이 살아 있고 매운맛은 중상 정도예요.", "The jjolmyeon chew is there and the heat sits around medium-high."),
                ("편의점탐험", 4, 4, "국물 없이 비벼 먹어서 깔끔해요. 양도 괜찮아요.", "No broth, so it is tidy to eat, with a decent portion."),
                ("가성비헌터", 3, 4, "3,900원치고는 양이 조금 적어요.", "A bit small for ₩3,900.")]),

  dict(id="hanil-katsu-cold-soba-cup", ko="한일 가쓰오 냉소바 컵", en="Hanil Katsuobushi Cold Soba Cup",
       brand_ko="한일식품", brand_en="Hanil Foods", country="KR", cat="soup", formats=["cup"],
       poster="images/hanil-katsu-cold-soba-cup.jpg", posterFrom="판매처 제품컷", tone="#1F4E79",
       taste=dict(heat=1, salt=5, savor=4, nutty=2, sweet=3, body=3, noodle=4, arom=4),
       price=dict(bag=None, cup=4200), released=None,
       desc=dict(
         ko="한일식품의 가쓰오부시 냉소바 컵. 가쓰오 국물에 메밀 소바 면을 담가 먹는 시원한 면요리로, CU·GS25에서 4,200원에 판다. 185g 305kcal·나트륨 2,440mg.",
         en="Hanil Foods' cold katsuobushi soba cup. Cold bonito broth with soba noodles, sold at CU and GS25 for ₩4,200. 185 g, 305 kcal, 2,440 mg sodium.",
         zh="韩一食品的鲣鱼冷荞麦面杯。用鲣鱼冷汤搭配荞麦面，CU·GS25 售价4,200韩元。185g、305kcal、钠2,440mg。",
         ja="ハニル食品のかつお冷やしそばカップ。かつお出汁の冷たいスープにそば麺を合わせた一杯で、CU・GS25で4,200ウォン。185g・305kcal・ナトリウム2,440mg。",
         th="บะหมี่โซบะเย็นซอสคัตสึโอะบุชิถ้วยของฮานิลฟู้ดส์ ขายที่ CU และ GS25 4,200 วอน 185 กรัม 305 กิโลแคลอรี โซเดียม 2,440 มก.",
         vi="Cốc mì soba lạnh nước dùng katsuobushi của Hanil Foods, bán tại CU và GS25 giá 4.200 won. 185 g, 305 kcal, natri 2.440 mg.",
         es="Vaso de soba frío con caldo de katsuobushi de Hanil Foods, a 4.200 wones en CU y GS25. 185 g, 305 kcal, 2.440 mg de sodio."),
       points=dict(ko=["가쓰오 냉소바 컵, 185g 305kcal", "CU·GS25 4,200원", "나트륨 2,440mg"],
                   en=["Cold katsuobushi soba cup, 185 g 305 kcal", "₩4,200 at CU and GS25", "2,440 mg sodium"]),
       reviews=[("여름라면", 4, 1, "차갑게 먹는 가쓰오 소바예요. 국물이 시원해요.", "A cold bonito soba — the broth is refreshing."),
                ("면치기장인", 4, 1, "면이 쫄깃하고 가쓰오 향이 괜찮아요.", "Springy noodles with a nice bonito aroma."),
                ("가성비헌터", 3, 1, "4,200원이라 자주 사기는 부담스러워요.", "At ₩4,200 it is a bit pricey for a regular buy.")]),

  dict(id="hanil-kimchi-bokkeum-udon-cup", ko="한일 김치볶음우동 컵", en="Hanil Kimchi Stir-Fried Udon Cup",
       brand_ko="한일식품", brand_en="Hanil Foods", country="KR", cat="stir", formats=["cup"],
       poster="images/hanil-kimchi-bokkeum-udon-cup.jpg", posterFrom="판매처 제품컷", tone="#A82B20",
       taste=dict(heat=3, salt=4, savor=4, nutty=2, sweet=2, body=3, noodle=4, arom=3),
       price=dict(bag=None, cup=4200), released=None,
       desc=dict(
         ko="한일식품이 CU에서 판매하는 김치볶음우동 컵. 매콤한 김치 양념에 굵은 우동면을 볶아 먹는 용기 면요리다. 229g 394kcal·나트륨 1,850mg. CU 4,200원.",
         en="Hanil Foods' kimchi stir-fried udon cup at CU. Thick udon noodles tossed in a spicy kimchi sauce. 229 g, 394 kcal, 1,850 mg sodium. ₩4,200 at CU.",
         zh="韩一食品在CU销售的泡菜炒乌冬杯。粗乌冬面拌炒香辣泡菜酱。229g、394kcal、钠1,850mg。CU 4,200韩元。",
         ja="ハニル食品がCUで販売するキムチ炒めうどんカップ。太めのうどん麺をピリ辛キムチソースで炒めた商品。229g・394kcal・ナトリウム1,850mg。CU 4,200ウォン。",
         th="บะหมี่อุด้งผัดกิมจิถ้วยของฮานิลฟู้ดส์ ขายที่ CU เส้นอุด้งหนาคลุกซอสกิมจิเผ็ด 229 กรัม 394 กิโลแคลอรี โซเดียม 1,850 มก. CU 4,200 วอน",
         vi="Cốc mì udon xào kim chi của Hanil Foods bán tại CU. Sợi udon dày trộn sốt kim chi cay. 229 g, 394 kcal, natri 1.850 mg. CU 4.200 won.",
         es="Vaso de udon salteado con kimchi de Hanil Foods en CU. Fideos udon gruesos con salsa de kimchi picante. 229 g, 394 kcal, 1.850 mg de sodio. 4.200 wones en CU."),
       points=dict(ko=["매콤한 김치볶음우동, 229g 394kcal", "CU 4,200원", "나트륨 1,850mg"],
                   en=["Spicy kimchi stir-fried udon, 229 g 394 kcal", "₩4,200 at CU", "1,850 mg sodium"]),
       reviews=[("매운맛연구소", 4, 3, "김치 향이 진하고 매콤해요. 우동면이 쫄깃해요.", "Strong kimchi aroma and a proper kick; the udon is chewy."),
                ("편의점탐험", 4, 3, "볶음우동이라 국물 없이 깔끔해요.", "A stir-fried udon, so no broth — neat to eat."),
                ("자취요리사", 3, 3, "조금 짜서 물을 살짝 더 넣었어요.", "A little salty, so I added a splash more water.")]),

  dict(id="yeokjeon-kimchi-udon-cup", ko="역전우동 김치우동 컵", en="Yeokjeon Udon Kimchi Udon Cup",
       brand_ko="역전우동", brand_en="Yeokjeon Udon", country="KR", cat="soup", formats=["cup"],
       poster="images/yeokjeon-kimchi-udon-cup.jpg", posterFrom="판매처 제품컷", tone="#D7A21B",
       taste=dict(heat=3, salt=4, savor=4, nutty=2, sweet=2, body=3, noodle=4, arom=3),
       price=dict(bag=None, cup=3900), released="2025-02-19",
       desc=dict(
         ko="더본코리아의 우동 전문점 '역전우동 0410'의 맛을 재현해 2025년 2월 19일 CU에서 출시한 컵 우동. 국내산 김치 토핑을 올려 얼큰하고 시원하다. 248.5g 370kcal·나트륨 1,980mg. 전자레인지 1000W 2분 30초(700W 3분) 조리. CU 3,900원.",
         en="A cup udon launched at CU on 19 February 2025, recreating TheBorn Korea's udon restaurant Yeokjeon Udon 0410. Topped with Korean kimchi for a spicy, clean broth. 248.5 g, 370 kcal, 1,980 mg sodium. Microwave 2 min 30 s at 1000 W (3 min at 700 W). ₩3,900 at CU.",
         zh="复刻TheBorn Korea乌冬专门店“驿前乌冬0410”味道的杯装乌冬，2025年2月19日在CU上市。加入韩国产泡菜，香辣清爽。248.5g、370kcal、钠1,980mg。微波炉1000W 2分30秒（700W 3分）。CU 3,900韩元。",
         ja="ザ・ボンコリアのうどん専門店「駅前うどん0410」の味を再現し、2025年2月19日にCUで発売したカップうどん。国産キムチトッピングでピリ辛すっきり。248.5g・370kcal・ナトリウム1,980mg。電子レンジ1000W 2分30秒（700W 3分）。CU 3,900ウォン。",
         th="บะหมี่อุด้งถ้วยที่ CU เปิดตัว 19 ก.พ. 2025 เลียนแบบรสจากร้านอุด้งยอคจอนอุดง 0410 ของ TheBorn Korea โรยกิมจิเกาหลีรสเผ็ดสดชื่น 248.5 กรัม 370 กิโลแคลอรี โซเดียม 1,980 มก. ไมโครเวฟ 1000W 2 นาที 30 วินาที (700W 3 นาที) CU 3,900 วอน",
         vi="Cốc udon ra mắt tại CU ngày 19/2/2025, tái hiện hương vị quán udon Yeokjeon Udon 0410 của TheBorn Korea. Phủ kim chi Hàn Quốc cay nhẹ, nước dùng thanh. 248,5 g, 370 kcal, natri 1.980 mg. Lò vi sóng 1000W 2 phút 30 giây (700W 3 phút). CU 3.900 won.",
         es="Vaso de udon lanzado en CU el 19 de febrero de 2025 que recrea el restaurante Yeokjeon Udon 0410 de TheBorn Korea. Con kimchi coreano, caldo limpio y picante. 248,5 g, 370 kcal, 1.980 mg de sodio. Microondas 2 min 30 s a 1000 W (3 min a 700 W). 3.900 wones en CU."),
       points=dict(ko=["역전우동 0410 우동 맛을 컵으로", "국내산 김치 토핑, 248.5g 370kcal", "CU 3,900원, 2025-02-19 출시"],
                   en=["Yeokjeon Udon 0410 flavour in a cup", "Korean kimchi topping, 248.5 g 370 kcal", "₩3,900 at CU; out 19 Feb 2025"]),
       reviews=[("해장러", 4, 3, "국물이 얼큰하고 시원해요. 김치 토핑이 진짜 김치예요.", "The broth is spicy and clean, and the kimchi topping is real kimchi."),
                ("면치기장인", 4, 3, "전자레인지로 돌리면 우동면이 쫄깃해요.", "Microwaving it gives the udon a nice chew."),
                ("가성비헌터", 3, 3, "3,900원이면 나쁘지 않아요. 양은 보통이에요.", "Fair for ₩3,900; the portion is average.")]),

  dict(id="emart24-golbaengi-bibimyeon", ko="골뱅이 비빔면", en="Golbaengi Bibimyeon (Whelk Bibim Noodles)",
       brand_ko="이마트24", brand_en="Emart24", country="KR", cat="mix", formats=["cup"],
       poster="images/emart24-golbaengi-bibimyeon.jpg", posterFrom="이마트24 제공 제품컷", tone="#B33A2E",
       taste=dict(heat=3, salt=4, savor=4, nutty=2, sweet=3, body=3, noodle=4, arom=3),
       price=dict(bag=None, cup=5300), released="2026-12-15",
       desc=dict(
         ko="이마트24가 2026년 12월 15일 공개한 골뱅이 비빔면. 235g 용기에 골뱅이 토핑과 비빔 소스, 채소를 따로 담아 비벼 먹는 냉비빔면형 간편식이다. 가격은 5,300원.",
         en="Emart24's whelk bibim noodles, listed on 15 December 2026. A 235 g bowl with whelk topping, vegetables and a bibim sauce to mix in. ₩5,300.",
         zh="易买得242026年12月15日公开的田螺拌面。235g 碗装，配有田螺配料、蔬菜和拌面酱，拌匀食用。售价5,300韩元。",
         ja="イーマート24が2026年12月15日に公開したつぶ貝ビビン麺。235gの容器に貝の具材・野菜・ビビンソースを別添えで入れ、混ぜて食べる冷やし混ぜ麺タイプ。5,300ウォン。",
         th="บะหมี่เย็นคลุกหอยหวานของอีมาร์ท24 เผยแพร่ 15 ธ.ค. 2026 ถ้วย 235 กรัม พร้อมท็อปปิ้งหอยหวาน ผัก และซอสคลุกแยกให้ ราคา 5,300 วอน",
         vi="Mì trộn hến của Emart24, công bố ngày 15/12/2026. Tô 235 g kèm topping ốc, rau và sốt trộn riêng. Giá 5.300 won.",
         es="Fideos bibim con bígaros de Emart24, publicados el 15 de diciembre de 2026. Bol de 235 g con topping de bígaro, verduras y salsa para mezclar. 5.300 wones."),
       points=dict(ko=["이마트24 2026-12-15 신상", "골뱅이 토핑 + 비빔 소스, 235g", "5,300원"],
                   en=["Emart24 new item, 15 Dec 2026", "Whelk topping with bibim sauce, 235 g", "₩5,300"]),
       reviews=[("여름라면", 4, 3, "골뱅이 토핑이 들어 있어서 반가워요.", "Nice that it actually comes with a whelk topping."),
                ("편의점탐험", 4, 3, "면이 차갑고 쫄깃해요. 소스가 새콤매콤해요.", "Cold, chewy noodles with a tangy-spicy sauce."),
                ("가성비헌터", 3, 3, "5,300원이면 비싼 편이에요.", "₩5,300 is on the pricey side.")]),

  dict(id="emart24-gochujang-jeyuk-bokkeum-myeon", ko="고추장 제육볶음면", en="Gochujang Jeyuk Stir-Fried Noodles",
       brand_ko="이마트24", brand_en="Emart24", country="KR", cat="stir", formats=["cup"],
       poster="images/emart24-gochujang-jeyuk-bokkeum-myeon.jpg", posterFrom="이마트24 제공 제품컷", tone="#C63C22",
       taste=dict(heat=4, salt=4, savor=4, nutty=2, sweet=3, body=4, noodle=4, arom=3),
       price=dict(bag=None, cup=5200), released="2026-11-10",
       desc=dict(
         ko="이마트24가 컴투스 게임 '제우스: 오만의 신'과 협업해 2026년 11월 10일 내놓은 고추장 제육볶음면. 매콤한 고추장 제육에 면을 비벼 먹는 용기 간편식이다. 379g 791kcal. 이마트24 5,200원.",
         en="Emart24's gochujang pork stir-fried noodle cup, launched 10 November 2026 in collaboration with Com2uS game Zeus: Wrath of God. 379 g, 791 kcal. ₩5,200 at Emart24.",
         zh="易买得24与Com2uS游戏《宙斯：傲慢之神》合作，于2026年11月10日推出的辣椒酱炒猪肉拌面。香辣辣椒酱猪肉配面。379g、791kcal。易买得24 5,200韩元。",
         ja="イーマート24がCom2uSのゲーム「ゼウス：傲慢の神」とコラボし、2026年11月10日に出したコチュジャン豚肉炒め混ぜ麺。379g・791kcal。イーマート24 5,200ウォン。",
         th="บะหมี่คลุกหมูผัดซอสโกชูจังของอีมาร์ท24 เปิดตัว 10 พ.ย. 2026 ร่วมกับเกม Zeus: Wrath of God ของ Com2uS 379 กรัม 791 กิโลแคลอรี อีมาร์ท24 5,200 วอน",
         vi="Cốc mì trộn thịt heo xào tương ớt của Emart24, ra mắt 10/11/2026 hợp tác với game Zeus: Wrath of God của Com2uS. 379 g, 791 kcal. Emart24 5.200 won.",
         es="Vaso de fideos con cerdo salteado a la gochujang de Emart24, lanzado el 10 de noviembre de 2026 en colaboración con el juego Zeus: Wrath of God de Com2uS. 379 g, 791 kcal. 5.200 wones en Emart24."),
       points=dict(ko=["고추장 제육 + 면, 379g 791kcal", "컴투스 게임 협업 신상", "이마트24 5,200원, 2026-11-10 출시"],
                   en=["Gochujang pork with noodles, 379 g 791 kcal", "Com2uS game collaboration", "₩5,200 at Emart24; out 10 Nov 2026"]),
       reviews=[("매운맛연구소", 4, 4, "고추장 향이 진하고 매워요. 제육이 꽤 들어 있어요.", "Strong gochujang aroma and heat, with a decent amount of pork."),
                ("한끼해결사", 4, 4, "791kcal라 한 끼로 든든해요.", "At 791 kcal it makes a filling meal."),
                ("가성비헌터", 3, 4, "5,200원이면 도시락 대신 먹을 만해요.", "For ₩5,200 it is a fair swap for a lunchbox.")]),

  # ---------------------------------------------------------------
  # 해외 (7종) — 일본 4 · 중국 1 · 대만 1 · 필리핀 1
  # ---------------------------------------------------------------
  dict(id="nissin-raoh-shoyu", ko="닛신 라왕 간장", en="Nissin Raoh Rich Soy Sauce",
       brand_ko="닛신", brand_en="Nissin", country="JP", cat="soup", formats=["cup"],
       poster="images/nissin-raoh-shoyu.jpg", posterFrom="제조사 공식 제품컷", tone="#B23A2A",
       taste=dict(heat=2, salt=5, savor=5, nutty=3, sweet=2, body=5, noodle=5, arom=3),
       price=dict(bag=None, cup=None), released=None,
       desc=dict(
         ko="닛신의 프리미엄 비유탕 컵라면 '라왕'의 돼지 등지방 간장 맛. '초특선 재숙성 간장'을 써서 진한 간장 국물에 생면 같은 중굵기 직면을 넣었다. 113g 430kcal·나트륨 2,320mg. 일본 희망소매가 314엔.",
         en="The pork-back-fat soy sauce cup from Nissin's premium non-fried Raoh line. Rich soy broth made with specially re-brewed shoyu and straight medium-thick noodles with a fresh-pasta chew. 113 g, 430 kcal, 2,320 mg sodium. ¥314 list price.",
         zh="日清高级非油炸杯面“拉王”的背脂酱油味。选用特选再酿造酱油熬成浓厚汤底，配以生面口感的中粗直面。113g、430kcal、钠2,320mg。日本建议零售价314日元。",
         ja="日清のプレミアムノンフライカップ麺「ラ王」の背脂醤油。超特選再仕込み醤油を使った濃厚な醤油スープに、生麺のような中太ストレート麺。113g・430kcal・ナトリウム2,320mg。希望小売価格314円。",
         th="บะหมี่ถ้วยประเภทไม่อัดน้ำมันระดับพรีเมียม 'ราอัวะ' ของนิสชิน รสมันหมูซีอิ๊ว น้ำซุปซีอิ๊วเข้มข้นจากซีอิ๊วหมักพิเศษ เส้นตรงกลางค่อนข้างหนาให้สัมผัสเหมือนเส้นสด 113 กรัม 430 กิโลแคลอรี โซเดียม 2,320 มก. ราคาแนะนำ 314 เยน",
         vi="Cốc mì không chiên cao cấp Raoh của Nissin, vị sốt béo hành tây và xì dầu. Nước dùng xì dầu đậm đà với loại xì dầu ủ đặc biệt, sợi mì thẳng cỡ vừa dai như mì tươi. 113 g, 430 kcal, natri 2.320 mg. Giá niêm yết 314 yên.",
         es="Vaso premium sin freír de la línea Raoh de Nissin, sabor soja con grasa de cerdo. Caldo intenso de soja especial con fideos rectos de grosor medio, con textura de pasta fresca. 113 g, 430 kcal, 2.320 mg de sodio. Precio recomendado 314 yenes."),
       points=dict(ko=["비유탕 컵라면, 생면 같은 식감", "113g 430kcal·나트륨 2,320mg", "일본 희망소매가 314엔"],
                   en=["Non-fried cup with a fresh-noodle bite", "113 g, 430 kcal, 2,320 mg sodium", "¥314 list price in Japan"]),
       reviews=[("면치기장인", 5, 2, "생면 같은 면발이 진짜 좋아요. 컵라면의 기준을 높여요.", "The noodles really feel like fresh pasta — raises the bar for cups."),
                ("국물파", 4, 2, "간장 국물이 진하고 짭짤해요. 계란 넣으면 딱이에요.", "Deep, savoury soy broth; an egg makes it perfect."),
                ("가성비헌터", 3, 2, "가격이 비싼 편이지만 국물은 값해요.", "Pricey, but the broth is worth it.")]),

  dict(id="sapporo-ichiban-shio", ko="삿포로이치방 시오라멘", en="Sapporo Ichiban Shio Ramen",
       brand_ko="산요식품", brand_en="Sanyo Foods", country="JP", cat="soup", formats=["bag"],
       poster="images/sapporo-ichiban-shio.jpg", posterFrom="제조사 공식 제품컷", tone="#1C6FB4",
       taste=dict(heat=1, salt=5, savor=4, nutty=2, sweet=2, body=4, noodle=4, arom=3),
       price=dict(bag=None, cup=None), released="1971-09",
       desc=dict(
         ko="삿포로이치방 시리즈의 세 번째로 1971년 9월 나온 소금(시오) 라멘. 산약가루를 넣은 쫄깃한 면과 닭·돼지·야채 기반의 담백한 소금 국물, 별첨 참깨가 특징이다. 100g 455kcal·나트륨 2,400mg. 일본 희망소매가 136엔.",
         en="The salt ramen of the Sapporo Ichiban line, launched in September 1971 as its third flavour. Springy noodles with yam flour, a clean chicken-pork-vegetable salt broth and a sesame sachet. 100 g, 455 kcal, 2,400 mg sodium. ¥136 list price.",
         zh="札幌一番系列1971年9月推出的第三款盐味拉面。面团加入山药粉，口感弹牙；鸡汤、猪骨和蔬菜打底的清盐汤，附赠芝麻。100g、455kcal、钠2,400mg。日本建议零售价136日元。",
         ja="サッポロ一番シリーズの3番目として1971年9月に発売された塩らーめん。山芋粉を練り込んだもちもち麺と、鶏・豚・野菜ベースのすっきり塩スープ、別添の切り胡麻が特徴。100g・455kcal・ナトリウム2,400mg。希望小売価格136円。",
         th="ราเมงรสเค็มในซีรีส์ซัปโปโรอิชิบัง ออกวางขายกันยายน 1971 เป็นรสรุ่นที่สาม เส้นเหนียวนุ่มผสมผงเผือก น้ำซุปเค็มกลมกล่อมจากไก่ หมู และผัก พร้อมงาคั่วแยก 100 กรัม 455 กิโลแคลอรี โซเดียม 2,400 มก. ราคาแนะนำ 136 เยน",
         vi="Mì vị muối trong dòng Sapporo Ichiban, ra mắt tháng 9/1971. Sợi mì dai có bột khoai mài, nước dùng muối thanh nhẹ từ gà, heo và rau, kèm gói vừng rang. 100 g, 455 kcal, natri 2.400 mg. Giá niêm yết 136 yên.",
         es="Ramen de sal de la línea Sapporo Ichiban, lanzado en septiembre de 1971. Fideos tiernos con harina de ñame, caldo de sal limpio de pollo, cerdo y verduras, y sobre de sésamo. 100 g, 455 kcal, 2.400 mg de sodio. Precio recomendado 136 yenes."),
       points=dict(ko=["1971년 9월 출시한 삿포로이치방 소금 라멘", "산약가루 면 + 별첨 참깨", "100g 455kcal·나트륨 2,400mg, 136엔"],
                   en=["Sapporo Ichiban salt ramen since Sept 1971", "Yam-flour noodles with a sesame sachet", "100 g, 455 kcal, 2,400 mg sodium; ¥136"]),
       reviews=[("국물파", 4, 1, "깔끔한 소금 국물이에요. 참깨 향이 좋아요.", "A clean salt broth — the sesame adds a lovely aroma."),
                ("면치기장인", 4, 1, "면이 쫄깃하고 잘 불지 않아요.", "Springy noodles that hold up well."),
                ("숙취엔라면", 4, 1, "다음 날 해장용으로 먹기 좋아요.", "Great the morning after.")]),

  dict(id="nissin-cupnoodle-curry", ko="닛신 컵누들 카레", en="Nissin Cup Noodle Curry",
       brand_ko="닛신", brand_en="Nissin", country="JP", cat="soup", formats=["cup"],
       poster="images/nissin-cupnoodle-curry.jpg", posterFrom="제조사 공식 제품컷", tone="#E3A21A",
       taste=dict(heat=2, salt=4, savor=5, nutty=2, sweet=3, body=5, noodle=3, arom=4),
       price=dict(bag=None, cup=None), released=None,
       desc=dict(
         ko="닛신 컵누들의 간판 카레 맛. 매운맛이 강하지 않고 부드럽고 걸쭉한 카레 국물에 감자, 다진 돼지고기, 당근, 파가 들어간다. 87g 423kcal·나트륨 1,652mg. 일본 희망소매가 248엔.",
         en="The flagship curry flavour of Nissin Cup Noodle: a mild, thick curry soup with potato, minced pork, carrot and scallion. 87 g, 423 kcal, 1,652 mg sodium. ¥248 list price.",
         zh="日清杯面的招牌咖喱味。汤底温和浓稠，内有土豆、猪肉碎、胡萝卜和葱。87g、423kcal、钠1,652mg。日本建议零售价248日元。",
         ja="日清カップヌードルの看板カレー味。辛さは控えめでとろみのあるカレースープに、ポテト・豚ミンチ・ニンジン・ネギが入る。87g・423kcal・ナトリウム1,652mg。希望小売価格248円。",
         th="รสการ์กีของนิสชินคัพนูดเดิล น้ำซุปแกงกะหรี่เข้มข้นกลมกล่อมไม่เผ็ดแรง มีมันฝรั่ง หมูสับ แครอท และต้นหอม 87 กรัม 423 กิโลแคลอรี โซเดียม 1,652 มก. ราคาแนะนำ 248 เยน",
         vi="Vị cà ri chủ lực của Nissin Cup Noodle: nước dùng cà ri đậm, sánh nhưng dịu, có khoai tây, thịt heo băm, cà rốt và hành lá. 87 g, 423 kcal, natri 1.652 mg. Giá niêm yết 248 yên.",
         es="El sabor de curry insignia de Nissin Cup Noodle: caldo de curry suave y espeso con patata, cerdo picado, zanahoria y cebolleta. 87 g, 423 kcal, 1.652 mg de sodio. Precio recomendado 248 yenes."),
       points=dict(ko=["컵누들 간판 카레 맛", "감자·다진 돼지고기·당근 건더기", "87g 423kcal·나트륨 1,652mg, 248엔"],
                   en=["Cup Noodle's signature curry", "Potato, minced pork and carrot", "87 g, 423 kcal, 1,652 mg sodium; ¥248"]),
       reviews=[("카레러버", 5, 2, "부드러운 카레 국물이에요. 감자가 씹혀요.", "A mild, comforting curry broth with real potato."),
                ("국물파", 4, 2, "매운 카레가 부담스러울 때 딱 좋아요.", "Perfect when spicy curry is too much."),
                ("면치기장인", 4, 2, "밥 말아 먹으면 두 그릇이에요.", "Pour it over rice and you will want two bowls.")]),

  dict(id="peyoung-sauce-yakisoba", ko="페영 소스 야키소바", en="Peyoung Sauce Yakisoba",
       brand_ko="마루카식품", brand_en="Maruka Foods", country="JP", cat="stir", formats=["cup"],
       poster="images/peyoung-sauce-yakisoba.jpg", posterFrom="제조사 공식 제품컷", tone="#F2C200",
       taste=dict(heat=1, salt=4, savor=4, nutty=2, sweet=3, body=4, noodle=4, arom=3),
       price=dict(bag=None, cup=None), released="1975-03-13",
       desc=dict(
         ko="1975년 3월 13일 나온 일본 대표 네모 용기 야키소바 '페영'. 마일드한 소스에 양배추·닭고기·아오사·붉은 생강이 들어간다. 120g 544kcal·나트륨 1,416mg. 일본 희망소매가 214엔.",
         en="Japan's iconic square-cup yakisoba, on sale since 13 March 1975. Mild sauce with cabbage, chicken, green laver and red pickled ginger. 120 g, 544 kcal, 1,416 mg sodium. ¥214 list price.",
         zh="1975年3月13日上市的日本代表性方盒炒面“Peyoung”。温和酱汁配卷心菜、鸡肉、青海苔和红姜。120g、544kcal、钠1,416mg。日本建议零售价214日元。",
         ja="1975年3月13日発売の日本を代表する四角いカップ焼そば「ペヤング」。まろやかなソースにキャベツ・鶏ミンチ・アオサ・紅生姜。120g・544kcal・ナトリウム1,416mg。希望小売価格214円。",
         th="ยาเกิ้ลโซบะถ้วยสี่เหลี่ยมในตำนานของญี่ปุ่น วางขายตั้งแต่ 13 มี.ค. 1975 ซอสกลมกล่อมกับกะหล่ำปลี ไก่ สาหร่ายอาโอะ และขิงดองแดง 120 กรัม 544 กิโลแคลอรี โซเดียม 1,416 มก. ราคาแนะนำ 214 เยน",
         vi="Mì xào yakisoba cốc vuông biểu tượng của Nhật, bán từ 13/3/1975. Sốt dịu với bắp cải, thịt gà, rong biển xanh và gừng đỏ. 120 g, 544 kcal, natri 1.416 mg. Giá niêm yết 214 yên.",
         es="El icónico yakisoba de vaso cuadrado de Japón, a la venta desde el 13 de marzo de 1975. Salsa suave con col, pollo, alga verde y jengibre rojo. 120 g, 544 kcal, 1.416 mg de sodio. Precio recomendado 214 yenes."),
       points=dict(ko=["1975년부터 이어진 네모 용기 야키소바", "양배추·닭고기·아오사·붉은 생강", "120g 544kcal·나트륨 1,416mg, 214엔"],
                   en=["Square-cup yakisoba since 1975", "Cabbage, chicken, green laver, red ginger", "120 g, 544 kcal, 1,416 mg sodium; ¥214"]),
       reviews=[("야키소바팬", 5, 1, "이 네모 용기 감성 때문에 삽니다. 소스가 무난해요.", "I buy it for the square cup alone — the sauce is easy-going."),
                ("면치기장인", 4, 1, "물 버리기만 잘하면 실패 없어요.", "Drain it properly and it never fails."),
                ("가성비헌터", 4, 1, "214엔이면 가성비 좋아요. 양도 넉넉해요.", "Great value at ¥214, and a generous portion.")]),

  dict(id="masterkong-laotan-beef", ko="캉스푸 라오탄 수안차이 뉴러우몐", en="Kangshifu Laotan Suancai Beef Noodles",
       brand_ko="캉스푸", brand_en="Kangshifu", country="CN", cat="soup", formats=["bag"],
       poster="images/masterkong-laotan-beef.jpg", posterFrom="판매처 제품컷", tone="#7B3F9E",
       taste=dict(heat=4, salt=5, savor=5, nutty=2, sweet=2, body=4, noodle=3, arom=4),
       price=dict(bag=None, cup=None), released=None,
       desc=dict(
         ko="중국 캉스푸의 대표 인기 제품 老坛酸菜牛肉面(라오탄 수안차이 뉴러우몐). 항아리에 절인 채소(수안차이)의 새콤한 맛과 매콤한 소고기 국물이 특징이다. 114g 487kcal·나트륨 2,839mg(중국 라벨 100g당 2,490mg 기준).",
         en="One of Kangshifu's signature noodles: beef noodles with jar-pickled mustard greens (laotan suancai). Tangy pickled cabbage and a spicy beef broth. 114 g, 487 kcal, 2,839 mg sodium (Chinese label 2,490 mg per 100 g).",
         zh="康师傅的招牌热门产品老坛酸菜牛肉面。坛腌酸菜的酸爽配香辣牛肉汤。114g、487kcal、钠2,839mg（按中国标签每100g含2,490mg换算）。",
         ja="康師傅の看板人気商品「老壇酸菜牛肉面（ラオタン酸菜牛肉麺）」。壺漬け酸菜の酸味とピリ辛の牛肉スープが特徴。114g・487kcal・ナトリウム2,839mg（中国表示の100g当たり2,490mgから換算）。",
         th="บะหมี่เนื้อน้ำซุปผักดองในไห ('เหลากถานสุยช่าย') ของคังซือฟู่ รสเปรี้ยวจากผักดองและน้ำซุปเนื้อเผ็ดหอม 114 กรัม 487 กิโลแคลอรี โซเดียม 2,839 มก. (ฉลากจีนระบุ 2,490 มก. ต่อ 100 กรัม)",
         vi="Mì bò nước dùng cải chua ủ hũ (laotan suancai) nổi tiếng của Kangshifu. Vị chua của cải muối kết hợp nước dùng thịt bò cay. 114 g, 487 kcal, natri 2.839 mg (nhãn Trung Quốc 2.490 mg/100 g).",
         es="Mì de res con verduras encurtidas en olla (laotan suancai), uno de los productos estrella de Kangshifu. El toque ácido de la col encurtida con un caldo de res picante. 114 g, 487 kcal, 2.839 mg de sodio (etiqueta china: 2.490 mg por 100 g)."),
       points=dict(ko=["중국 캉스푸의 대표 인기 제품", "산에 절인 수안차이의 새콤함 + 매운 소고기 국물", "114g 487kcal·나트륨 2,839mg"],
                   en=["A signature Kangshifu bestseller", "Tangy jar-pickled greens with spicy beef broth", "114 g, 487 kcal, 2,839 mg sodium"]),
       reviews=[("중화라면팬", 4, 4, "산초? 아니고 산에 절인 채소의 새콤함이 중독적이에요.", "The tangy pickled greens are addictive."),
                ("매운맛연구소", 4, 4, "생각보다 맵고 짭짤해요. 물을 좀 더 넣어도 돼요.", "Hotter and saltier than expected; extra water is fine."),
                ("국물파", 4, 4, "중국 편의점 라면 느낌 그대로예요.", "Tastes just like a Chinese convenience-store noodle.")]),

  dict(id="unipresident-rouzao-bowl", ko="통이면 루자오 펑웨이", en="Uni-President Minced Pork Flavour Bowl Noodles",
       brand_ko="통이면", brand_en="Uni-President", country="TW", cat="soup", formats=["cup"],
       poster="images/unipresident-rouzao-bowl.jpg", posterFrom="제조사 공식 제품컷", tone="#C2205B",
       taste=dict(heat=1, salt=5, savor=4, nutty=3, sweet=2, body=4, noodle=3, arom=3),
       price=dict(bag=None, cup=None), released=None,
       desc=dict(
         ko="대만 통이면(統一麵)의 스테디셀러 肉燥風味(루자오 펑웨이) 碗麵. 붉은 양파(홍파)와 돼지기름으로 볶은 대만식 루자오 소스가 향긋하다. 85g 417kcal·나트륨 1,556mg.",
         en="The bowl version of Uni-President's Taiwanese classic minced-pork flavour (rouzao). A fragrant sauce of shallots fried in lard. 85 g, 417 kcal, 1,556 mg sodium.",
         zh="台湾统一面（統一麵）的常青款肉燥风味碗面。红葱头与猪油炒制的台式肉燥酱香气十足。85g、417kcal、钠1,556mg。",
         ja="台湾・統一麵のロングセラー「肉燥風味（ルージャオ）」の碗麺。赤玉ねぎ（紅葱頭）をラードで炒めた台湾風肉燥ソースが香ばしい。85g・417kcal・ナトリウム1,556mg。",
         th="บะหมี่ถ้วยรสหมูสับ (โร่วจ้าว) ระดับตำนานของ統一麵ไต้หวัน ซอสหอมมันจากหอมแดงเจียวน้ำมันหมู 85 กรัม 417 กิโลแคลอรี โซเดียม 1,556 มก.",
         vi="Mì tô vị thịt băm (rouzao) truyền thống của Uni-President Đài Loan. Sốt thơm mùi hành tím phi mỡ heo. 85 g, 417 kcal, natri 1.556 mg.",
         es="El vaso del clásico taiwanés de Uni-President, sabor a carne de cerdo picada (rouzao). Salsa aromática de chalota frita en manteca de cerdo. 85 g, 417 kcal, 1.556 mg de sodio."),
       points=dict(ko=["대만 통이면 스테디셀러 루자오 碗麵", "홍파·돼지기름 향의 루자오 소스", "85g 417kcal·나트륨 1,556mg"],
                   en=["Uni-President's Taiwanese rouzao classic, bowl", "Fragrant shallot-and-lard minced pork sauce", "85 g, 417 kcal, 1,556 mg sodium"]),
       reviews=[("중화라면팬", 5, 1, "홍파 향이 진해요. 대만에서 먹던 그 맛이에요.", "Strong fried-shallot aroma — exactly the taste from Taiwan."),
                ("국물파", 4, 1, "맵지 않고 구수해요. 계란을 넣으면 더 좋아요.", "Mild and savoury; an egg makes it even better."),
                ("면치기장인", 3, 1, "면이 조금 불어요. 빨리 먹어야 해요.", "The noodles soften fast, so eat them quickly.")]),

  dict(id="luckyme-pancit-canton", ko="럭키미 팬싯 칸톤 오리지널", en="Lucky Me! Pancit Canton Original",
       brand_ko="럭키미", brand_en="Lucky Me!", country="PH", cat="stir", formats=["bag"],
       poster="images/luckyme-pancit-canton.jpg", posterFrom="판매처 제품컷", tone="#F5B400",
       taste=dict(heat=1, salt=4, savor=4, nutty=2, sweet=3, body=3, noodle=4, arom=3),
       price=dict(bag=None, cup=None), released=None,
       desc=dict(
         ko="필리핀 국민 볶음면 럭키미 팬싯 칸톤 오리지널. 양파·마늘·치킨 풍미의 간장 소스에 면을 비벼 먹는다. 60g 271kcal·나트륨 779mg.",
         en="The Philippines' favourite stir-fried noodle, Lucky Me! Pancit Canton Original. Tossed in a soy-based sauce with onion, garlic and chicken flavour. 60 g, 271 kcal, 779 mg sodium.",
         zh="菲律宾国民炒面Lucky Me! Pancit Canton原味。拌入洋葱、大蒜和鸡肉风味的酱油酱。60g、271kcal、钠779mg。",
         ja="フィリピンの国民的焼きそば「ラッキーミー パンシット・カントン」オリジナル。玉ねぎ・にんにく・鶏の風味が効いた醤油ソースで和えて食べる。60g・271kcal・ナトリウム779mg。",
         th="บะหมี่ผัดยอดนิยมของฟิลิปปินส์ Lucky Me! Pancit Canton รสออริจินัล คลุกซอสซีอิ๊วหอมหัวหอม กระเทียม และไก่ 60 กรัม 271 กิโลแคลอรี โซเดียม 779 มก.",
         vi="Mì xào quốc dân của Philippines, Lucky Me! Pancit Canton Original. Trộn sốt xì dầu vị hành tây, tỏi và gà. 60 g, 271 kcal, natri 779 mg.",
         es="El fideo salteado favorito de Filipinas, Lucky Me! Pancit Canton Original. Mezclado con salsa de soja con sabor a cebolla, ajo y pollo. 60 g, 271 kcal, 779 mg de sodio."),
       points=dict(ko=["필리핀 국민 볶음면", "양파·마늘·치킨 풍미 간장 소스", "60g 271kcal·나트륨 779mg"],
                   en=["The Philippines' favourite stir-fried noodles", "Soy sauce with onion, garlic and chicken", "60 g, 271 kcal, 779 mg sodium"]),
       reviews=[("동남아라면", 4, 1, "달콤짭짤한 간장 소스예요. 필리핀 친구가 늘 먹던 맛이에요.", "Sweet-savoury soy sauce; just what my Filipino friend grew up on."),
                ("면치기장인", 4, 1, "가는 면이 소스를 잘 머금어요.", "Thin noodles that soak up the sauce nicely."),
                ("매운맛연구소", 2, 1, "맵지는 않아요. 매운맛 기대하면 안 돼요.", "Not spicy at all — do not expect heat.")]),
]

# i18n.js names (5개 외국어)
NAMES = {
  "chilgab-buldak-jjolmyeon-cup": {"zh": "七甲 火鸡辣味筋面 杯", "ja": "チルガプ プルダクチョルミョン カップ", "th": "ชิลกับ บุลดัคจอลมยอน ถ้วย", "vi": "Chilgab Buldak Jjolmyeon Cốc", "es": "Chilgab Buldak Jjolmyeon Vaso"},
  "hanil-katsu-cold-soba-cup": {"zh": "韩一 鲣鱼冷荞麦面 杯", "ja": "ハニル かつお冷やしそば カップ", "th": "ฮานิล คัตสึโอะ โซบะเย็น ถ้วย", "vi": "Hanil Soba Lạnh Katsuobushi Cốc", "es": "Hanil Soba Frío Katsuobushi Vaso"},
  "hanil-kimchi-bokkeum-udon-cup": {"zh": "韩一 泡菜炒乌冬 杯", "ja": "ハニル キムチ炒めうどん カップ", "th": "ฮานิล คิมจิมยอนอุด้งผัด ถ้วย", "vi": "Hanil Udon Xào Kim Chi Cốc", "es": "Hanil Udon Salteado con Kimchi Vaso"},
  "yeokjeon-kimchi-udon-cup": {"zh": "驿前乌冬 泡菜乌冬 杯", "ja": "駅前うどん キムチうどん カップ", "th": "ยอคจอนอุดง อุด้งกิมจิ ถ้วย", "vi": "Yeokjeon Udon Udon Kim Chi Cốc", "es": "Yeokjeon Udon Udon con Kimchi Vaso"},
  "emart24-golbaengi-bibimyeon": {"zh": "田螺拌面", "ja": "つぶ貝ビビン麺", "th": "บะหมี่เย็นคลุกหอยหวาน", "vi": "Mì Trộn Ốc Biển", "es": "Fideos Bibim con Bígaros"},
  "emart24-gochujang-jeyuk-bokkeum-myeon": {"zh": "辣椒酱炒猪肉拌面", "ja": "コチュジャン豚肉炒め混ぜ麺", "th": "บะหมี่คลุกหมูผัดโกชูจัง", "vi": "Mì Trộn Thịt Heo Xào Tương Ớt", "es": "Fideos con Cerdo Salteado a la Gochujang"},
  "nissin-raoh-shoyu": {"zh": "日清拉王 背脂酱油", "ja": "日清ラ王 背脂醤油", "th": "นิสชิน ราอัวะ ซีอิ๊วมันหมู", "vi": "Nissin Raoh Vị Xì Dầu Mỡ Heo", "es": "Nissin Raoh Salsa de Soja con Grasa de Cerdo"},
  "sapporo-ichiban-shio": {"zh": "札幌一番 盐味拉面", "ja": "サッポロ一番 塩らーめん", "th": "ซัปโปโรอิชิบัง ราเมงรสเค็ม", "vi": "Sapporo Ichiban Mì Vị Muối", "es": "Sapporo Ichiban Ramen de Sal"},
  "nissin-cupnoodle-curry": {"zh": "日清杯面 咖喱味", "ja": "日清カップヌードル カレー", "th": "นิสชิน คัพนูดเดิล รสกะหรี่", "vi": "Nissin Cup Noodle Vị Cà Ri", "es": "Nissin Cup Noodle Sabor Curry"},
  "peyoung-sauce-yakisoba": {"zh": "Peyoung 酱汁炒面", "ja": "ペヤング ソースやきそば", "th": "เปยัง ยาเกิ้ลโซบะซอส", "vi": "Peyoung Yakisoba Sốt", "es": "Peyoung Yakisoba con Salsa"},
  "masterkong-laotan-beef": {"zh": "康师傅 老坛酸菜牛肉面", "ja": "康師傅 老壇酸菜牛肉麺", "th": "คังซือฟู่ บะหมี่เนื้อผักดองเหลากถาน", "vi": "Kangshifu Mì Bò Cải Chua Ủ Hũ", "es": "Kangshifu Fideos de Res con Verduras Encurtidas"},
  "unipresident-rouzao-bowl": {"zh": "统一面 肉燥风味 碗面", "ja": "統一麵 肉燥風味 どんぶり", "th": "ยูนิเพรสซิเดนท์ บะหมี่ถ้วยรสหมูสับ", "vi": "Uni-President Mì Tô Vị Thịt Băm", "es": "Uni-President Vaso de Fideos Sabor Carne de Cerdo Picada"},
  "luckyme-pancit-canton": {"zh": "Lucky Me 原味炒面", "ja": "ラッキーミー パンシット・カントン オリジナル", "th": "ลักกี้มี แพนซิต คันตัน ออริจินัล", "vi": "Lucky Me! Pancit Canton Nguyên Bản", "es": "Lucky Me! Pancit Canton Original"},
}

# i18n.js brands (5개 외국어) — 새 제조사 6곳
BRANDS = {
  "칠갑농산": {"zh": "七甲农产", "ja": "チルガプ農産", "th": "ชิลกับนงซาน", "vi": "Chilgab Nongsan", "es": "Chilgab Nongsan"},
  "한일식품": {"zh": "韩一食品", "ja": "ハニル食品", "th": "ฮานิลฟู้ดส์", "vi": "Hanil Foods", "es": "Hanil Foods"},
  "역전우동": {"zh": "驿前乌冬", "ja": "駅前うどん", "th": "ยอคจอนอุดง", "vi": "Yeokjeon Udon", "es": "Yeokjeon Udon"},
  "마루카식품": {"zh": "Maruka食品", "ja": "まるか食品", "th": "มารุกะฟู้ดส์", "vi": "Maruka Foods", "es": "Maruka Foods"},
  "통이면": {"zh": "统一面", "ja": "統一麵", "th": "ยูนิเพรสซิเดนท์", "vi": "Uni-President", "es": "Uni-President"},
  "럭키미": {"zh": "Lucky Me!", "ja": "ラッキーミー", "th": "ลักกี้มี", "vi": "Lucky Me!", "es": "Lucky Me!"},
}

# 국가 코드 추가 (필리핀)
COUNTRIES = {
  "PH": {"ko": "필리핀", "en": "Philippines", "zh": "菲律宾", "ja": "フィリピン", "th": "ฟิลิปปินส์", "vi": "Philippines", "es": "Filipinas"},
}
COUNTRY_ORDER = ["KR", "JP", "TH", "ID", "VN", "MY", "SG", "TW", "CN", "HK", "IN", "PH"]

# KR 이 아닌 신규 항목: id → 국가 코드
COUNTRY_IDS = {
  "nissin-raoh-shoyu": "JP", "sapporo-ichiban-shio": "JP", "nissin-cupnoodle-curry": "JP",
  "peyoung-sauce-yakisoba": "JP", "masterkong-laotan-beef": "CN",
  "unipresident-rouzao-bowl": "TW", "luckyme-pancit-canton": "PH",
}

# 신규 UI 문구 (zh·ja·th·vi·es) — ko/en 은 app.js S 사전에 넣는다
UI = {
  "navPrev": {"zh": "上一个拉面", "ja": "前のラーメン", "th": "บะหมี่ก่อนหน้า", "vi": "Mì trước", "es": "Ramen anterior"},
  "navNext": {"zh": "下一个拉面", "ja": "次のラーメン", "th": "บะหมี่ถัดไป", "vi": "Mì tiếp theo", "es": "Ramen siguiente"},
  "recLbl": {"zh": "看过口味中的相似拉面", "ja": "最近見た味に似たラーメン", "th": "บะหมี่คล้ายรสที่เพิ่งดู", "vi": "Mì giống hương vị vừa xem", "es": "Ramen parecidos a lo que viste"},
}
