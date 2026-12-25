# -*- coding: utf-8 -*-
"""v49 신규 12종 데이터 (2026-12-26 확인분).

국내 2종: 오뚜기 참깨라면 크리스마스 에디션 용기(110g) · 컵(65g) — 2026-11-24 오뚜기 보도자료, 11월 말부터 한정 판매.
일본 5종(2026-11 신제품, 나트륨은 日 食塩相当量(g)×393 환산):
  닛신 컵누들 이세계 합체 시푸드누들 & 고한데스요! (11-09)
  닛신 컵누들 이세계 합체 카레 & 카라무초 (11-09)
  에이스콕 타테형 쥬~っと!×완탕면 마라탕맛 (11-16, 간사이 한정)
  명성 이페이짱 요루노 야키소바 스타미나 키무치 아지 (11-16)
  에이스콕 멘가 우마이 미소 라아멘 오오모리 (11-09)
해외 5종:
  닛신 미국 'Bold Tastes of Tokyo' 3종(단단 · 돈코츠 · 스파이시 미소, 130g 봉지)
  닛신 싱가포르 컵누들 요코하마 돈코츠 (2026-06-01)
  닛신 태국 프리미엄 코리안 핫 칠리 치킨 카르보나라 (2026-02-10)

중량·열량·나트륨·가격·출시일은 제조사·판매처 공식 페이지와 보도로 확인된 값만 넣는다.
해외(일본 외) 제품은 현지 영양표의 나트륨(mg)을 그대로 쓴다.
가격 필드는 현지 통화 숫자로 넣고 PRICE_CUR_BY_ID 에 통화를 등록한다(한국만 원화).
"""

ITEMS = [
  # ---------------------------------------------------------------
  # 국내 2종 — 오뚜기 참깨라면 크리스마스 에디션 (2026-11)
  # ---------------------------------------------------------------
  dict(id="ottogi-sesame-christmas-bowl", ko="오뚜기 참깨라면 크리스마스 에디션 용기",
       en="Ottogi Sesame Ramyun Christmas Edition Bowl",
       brand_ko="오뚜기", brand_en="Ottogi", country="KR", cat="soup", formats=["cup"],
       poster="images/ottogi-sesame-christmas-bowl.jpg", posterFrom="오뚜기 공식 보도사진 크롭(용기)", tone="#1E8A4C",
       taste=dict(heat=2, salt=4, savor=4, nutty=4, sweet=2, body=3, noodle=3, arom=4),
       price=dict(bag=None, cup=1580), released="2026-11",
       desc=dict(
         ko="오뚜기가 2026년 11월 말부터 한정 수량으로 판매한 참깨라면 크리스마스 에디션 용기. 산타 모자를 쓴 계란 캐릭터 '참깨 산타'와 '해피 크리스마스' 문구를 초록·빨강 패키지에 담았다. 맛은 기존 참깨라면 용기와 같다. 110g 515kcal·나트륨 1,580mg. 오뚜기몰 1,580원.",
         en="The Christmas edition of Ottogi's Sesame Ramyun bowl, sold in limited quantities from late November 2026. The green-and-red cup carries 'Sesame Santa' — the smiling egg mascot in a Santa hat — and a 'Happy Christmas' greeting; the taste is the regular bowl. 110 g, 515 kcal, 1,580 mg sodium. ₩1,580 at Ottogi Mall.",
         zh="不倒翁自2026年11月末起限量销售的芝麻拉面圣诞版碗面。绿色与红色包装上印有戴圣诞帽的鸡蛋吉祥物“芝麻圣诞老人”和“圣诞快乐”字样，味道与原版芝麻拉面碗面相同。110克、515千卡、钠1,580毫克。不倒翁商城售价1,580韩元。",
         ja="オットギが2026年11月末から数量限定で販売したごまラーメンのクリスマスエディション（碗）。緑と赤のパッケージに、サンタ帽をかぶったたまごキャラ「ごまサンタ」と「ハッピークリスマス」の文字をあしらった。味は通常のごまラーメン碗と同じ。110g・515kcal・ナトリウム1,580mg。オットギモールで1,580ウォン。",
         th="รุ่นคริสต์มาสของบะหมี่งาออตโตกิ (ถ้วย) ที่ขายจำนวนจำกัดตั้งแต่ปลายพฤศจิกายน 2026 บรรจุภัณฑ์สีเขียวแดงมีมาสคอตไข่ใส่หมวกซานต้า “ซานตางา” และข้อความ “Merry Christmas” รสชาติเหมือนรุ่นถ้วยปกติ 110 กรัม 515 กิโลแคลอรี โซเดียม 1,580 มก. ราคา 1,580 วอนที่ออตโตกิมอลล์",
         vi="Phiên bản Giáng sinh của mì vừng Ottogi (cốc), bán số lượng giới hạn từ cuối tháng 11/2026. Vỏ cốc xanh đỏ in linh vật quả trứng đội mũ ông già Noel “Sesame Santa” và dòng chữ “Happy Christmas”; hương vị giống bản cốc thường. 110 g, 515 kcal, natri 1.580 mg. Giá 1.580 won tại Ottogi Mall.",
         es="Edición navideña del ramen de sésamo de Ottogi en vaso, a la venta en cantidades limitadas desde finales de noviembre de 2026. El envase verde y rojo lleva a «Sesame Santa», la mascota huevo con gorro de Papá Noel, y la frase «Happy Christmas»; el sabor es el del vaso habitual. 110 g, 515 kcal, 1.580 mg de sodio. 1.580 wones en Ottogi Mall."),
       points=dict(ko=["오뚜기 참깨라면 크리스마스 한정판 용기", "산타 모자 쓴 계란 캐릭터 '참깨 산타'", "110g 515kcal·나트륨 1,580mg, 오뚜기몰 1,580원"],
                   en=["Ottogi Sesame Ramyun Christmas limited bowl", "Sesame Santa egg mascot in a Santa hat", "110 g, 515 kcal, 1,580 mg sodium; ₩1,580 at Ottogi Mall"]),
       reviews=[("참깨라면덕후", 4, 3, "산타 모자 쓴 계란 캐릭터가 너무 귀여워요.", "The egg mascot in a Santa hat is adorable."),
                ("크리스마스홈카페", 4, 2, "국물이 고소하고 참깨 향이 그대로예요.", "Savoury broth with the same sesame aroma."),
                ("편의점사냥꾼", 4, 3, "한정판이라 연말 선물용으로 샀어요.", "A limited edition — bought it as a year-end gift.")]),

  dict(id="ottogi-sesame-christmas-cup", ko="오뚜기 참깨라면 크리스마스 에디션 컵",
       en="Ottogi Sesame Ramyun Christmas Edition Cup",
       brand_ko="오뚜기", brand_en="Ottogi", country="KR", cat="soup", formats=["cup"],
       poster="images/ottogi-sesame-christmas-cup.jpg", posterFrom="오뚜기 공식 보도사진 크롭(컵)", tone="#C8322B",
       taste=dict(heat=2, salt=4, savor=4, nutty=4, sweet=2, body=3, noodle=3, arom=4),
       price=dict(bag=None, cup=1280), released="2026-11",
       desc=dict(
         ko="참깨라면 크리스마스 에디션의 65g 소형 컵. 초록·빨강 패키지에 표정이 다른 '참깨 산타' 캐릭터와 '해피 크리스마스' 문구를 담았고, 2026년 11월 말부터 한정 수량으로 판매한다. 맛은 기존 참깨라면 소컵과 같다. 65g 285kcal·나트륨 1,310mg. 오뚜기몰 1,280원.",
         en="The 65 g small cup of Ottogi's Sesame Ramyun Christmas edition. Its green-and-red cup shows a different 'Sesame Santa' face and a 'Happy Christmas' greeting, sold in limited quantities from late November 2026. The taste matches the regular small cup. 65 g, 285 kcal, 1,310 mg sodium. ₩1,280 at Ottogi Mall.",
         zh="芝麻拉面圣诞版的65克小杯。绿色与红色包装上是表情不同的“芝麻圣诞老人”和“圣诞快乐”字样，自2026年11月末起限量销售。味道与原版芝麻拉面小杯相同。65克、285千卡、钠1,310毫克。不倒翁商城售价1,280韩元。",
         ja="ごまラーメン クリスマスエディションの65g小カップ。緑と赤のパッケージに表情の違う「ごまサンタ」と「ハッピークリスマス」の文字を入れ、2026年11月末から数量限定で販売。味は通常のごまラーメン小カップと同じ。65g・285kcal・ナトリウム1,310mg。オットギモールで1,280ウォン。",
         th="รุ่นถ้วยเล็ก 65 กรัมของบะหมี่งาออตโตกิฉบับคริสต์มาส บรรจุภัณฑ์สีเขียวแดงมีหน้าของ “ซานตางา” คนละแบบและข้อความ “Merry Christmas” วางขายจำนวนจำกัดตั้งแต่ปลายพฤศจิกายน 2026 รสชาติเหมือนถ้วยเล็กปกติ 65 กรัม 285 กิโลแคลอรี โซเดียม 1,310 มก. ราคา 1,280 วอนที่ออตโตกิมอลล์",
         vi="Cốc nhỏ 65 g của mì vừng Ottogi phiên bản Giáng sinh. Vỏ cốc xanh đỏ có gương mặt “Sesame Santa” khác và dòng chữ “Happy Christmas”, bán giới hạn từ cuối tháng 11/2026. Hương vị giống cốc nhỏ thường. 65 g, 285 kcal, natri 1.310 mg. Giá 1.280 won tại Ottogi Mall.",
         es="El vaso pequeño de 65 g de la edición navideña del ramen de sésamo de Ottogi. El envase verde y rojo muestra otra cara de «Sesame Santa» y la frase «Happy Christmas»; a la venta en cantidades limitadas desde finales de noviembre de 2026. El sabor es el del vaso pequeño habitual. 65 g, 285 kcal, 1.310 mg de sodio. 1.280 wones en Ottogi Mall."),
       points=dict(ko=["참깨라면 크리스마스 한정판 65g 소컵", "표정 다른 '참깨 산타' 디자인", "65g 285kcal·나트륨 1,310mg, 오뚜기몰 1,280원"],
                   en=["Sesame Ramyun Christmas limited 65 g small cup", "Different Sesame Santa face design", "65 g, 285 kcal, 1,310 mg sodium; ₩1,280 at Ottogi Mall"]),
       reviews=[("참깨라면덕후", 4, 3, "소컵이라 간식으로 딱 좋아요.", "A small cup that is just right as a snack."),
                ("크리스마스홈카페", 4, 2, "패키지가 작아도 크리스마스 느낌이 나요.", "Even the small packet feels festive."),
                ("라면탐정", 3, 2, "맛은 늘 먹던 참깨라면 그대로예요.", "The taste is the Sesame Ramyun you know.")]),

  # ---------------------------------------------------------------
  # 일본 5종 (나트륨은 日 食塩相当量(g)×393 환산)
  # ---------------------------------------------------------------
  dict(id="nissin-isekai-seafood-gohandesuyo", ko="닛신 컵누들 이세계 합체 시푸드누들 & 고한데스요!",
       en="Nissin Cup Noodles Isekai Gattai Seafood Noodle & Gohandesuyo!",
       brand_ko="닛신", brand_en="Nissin", country="JP", cat="soup", formats=["cup"],
       poster="images/nissin-isekai-seafood-gohandesuyo.jpg", posterFrom="닛신 공식 제품컷", tone="#1D4E89",
       taste=dict(heat=1, salt=4, savor=5, nutty=1, sweet=1, body=3, noodle=3, arom=4),
       price=dict(bag=None, cup=259), released="2026-11-09",
       desc=dict(
         ko="컵누들 발매 55주년 기념 '이세계 합체' 시리즈. 씨푸드누들과 모모야(桃屋)의 김 조림 '고한데스요!'가 합체했다. 씨푸드 스프에 김 향을 더하고 별첨 '고한데스요! 특제 페이스트'로 바다 향을 살렸다. 74g(면 60g) 327kcal·나트륨 1,690mg(식염상당량 4.3g×393 환산). 259엔(세전), 끓는 물 300ml.",
         en="Part of Cup Noodles' 55th-anniversary 'Isekai Gattai' crossover series. Seafood Noodle meets Gohandesuyo!, Momoya's seasoned nori spread: the seafood soup gains a nori flavour, and a separate special Gohandesuyo! paste lifts the sea aroma. 74 g (60 g noodles), 327 kcal, 1,690 mg sodium (4.3 g salt equivalent × 393). ¥259 before tax, 300 ml boiling water.",
         zh="杯面发售55周年“异世界合体”系列。海鲜杯面与桃屋的拌饭海苔“Gohandesuyo!”合体：在海鲜汤中加入海苔香气，另附的“Gohandesuyo!特制酱”更添海味。74克（面60克）、327千卡、钠1,690毫克（食盐相当量4.3克×393换算）。259日元（税前），沸水300毫升。",
         ja="カップヌードル発売55周年記念「異世界合体」シリーズ。シーフードヌードルと桃屋の「ごはんですよ!」が合体。シーフードスープに海苔の風味を加え、別添の「ごはんですよ! 入り特製ペースト」が磯の香りを際立たせる。74g（めん60g）・327kcal・ナトリウム1,690mg（食塩相当量4.3g×393換算）。259円（税別）、熱湯300ml。",
         th="ซีรีส์ “อิเซไก กัตไต” ครบรอบ 55 ปีของคัพนูดเดิล ซีฟู้ดนูดเดิลผสานกับโกฮังเดสโยะ! (สาหร่ายปรุงรสของโมโมยะ) ซุปซีฟู้ดได้กลิ่นสาหร่าย และมีเพสต์พิเศษแยกซองช่วยเสริมกลิ่นทะเล 74 กรัม (เส้น 60 กรัม) 327 กิโลแคลอรี โซเดียม 1,690 มก. (เกลือ 4.3 กรัม × 393) 259 เยน (ก่อนภาษี) น้ำร้อน 300 มล.",
         vi="Thuộc loạt kết hợp “Isekai Gattai” kỷ niệm 55 năm Cup Noodles. Mì hải sản kết hợp với Gohandesuyo! — rong biển trộn của Momoya: nước dùng hải sản thêm hương rong biển, kèm gói sốt đặc biệt Gohandesuyo! làm nổi vị biển. 74 g (mì 60 g), 327 kcal, natri 1.690 mg (muối 4,3 g × 393). 259 yên chưa thuế, 300 ml nước sôi.",
         es="Parte de la serie «Isekai Gattai» por el 55.º aniversario de Cup Noodles. Seafood Noodle se une a Gohandesuyo!, el alga sazonada de Momoya: el caldo de marisco suma aroma de alga y una pasta especial aparte de Gohandesuyo! realza el sabor del mar. 74 g (60 g de fideos), 327 kcal, 1.690 mg de sodio (4,3 g de sal × 393). 259 yenes sin impuestos, 300 ml de agua hirviendo."),
       points=dict(ko=["컵누들 55주년 '이세계 합체' 시리즈", "씨푸드누들 × 모모야 고한데스요!", "74g 327kcal·나트륨 1,690mg, 259엔"],
                   en=["Cup Noodles 55th anniversary crossover", "Seafood Noodle x Momoya Gohandesuyo!", "74 g, 327 kcal, 1,690 mg sodium; ¥259"]),
       reviews=[("김조림러버", 4, 3, "김 향이 꽤 진해서 짭짤 고소해요.", "Strong nori aroma — salty and savoury."),
                ("컵누들덕후", 4, 2, "씨푸드에 김 페이스트 조합이 의외로 잘 맞아요.", "The nori paste really works with seafood."),
                ("일본컵면팬", 3, 2, "별첨 페이스트를 다 넣으면 조금 짜요.", "Add the whole paste and it gets a bit salty.")]),

  dict(id="nissin-isekai-curry-karamucho", ko="닛신 컵누들 이세계 합체 카레 & 카라무초",
       en="Nissin Cup Noodles Isekai Gattai Curry & Karamucho",
       brand_ko="닛신", brand_en="Nissin", country="JP", cat="soup", formats=["cup"],
       poster="images/nissin-isekai-curry-karamucho.jpg", posterFrom="닛신 공식 제품컷", tone="#E08A1E",
       taste=dict(heat=3, salt=4, savor=4, nutty=1, sweet=3, body=4, noodle=3, arom=4),
       price=dict(bag=None, cup=259), released="2026-11-09",
       desc=dict(
         ko="컵누들 카레와 고이케야(湖池屋)의 매운 스낵 '카라무초'가 합체한 55주년 기념 한정판. 카레 스프에 고추 매운맛과 마늘·야채 감칠맛을 더했고, 핫칠리 양념 감자 큐브 건더기와 별첨 핫칠리 파우더가 들어 있다. 80g(면 60g) 384kcal·나트륨 1,729mg(식염상당량 4.4g×393 환산). 259엔(세전), 끓는 물 290ml.",
         en="A 55th-anniversary crossover of Cup Noodles Curry with Karamucho, Koikeya's spicy snack: the curry soup gains chilli heat, garlic and vegetable umami, with hot-chili seasoned potato pieces and a separate hot-chili powder. 80 g (60 g noodles), 384 kcal, 1,729 mg sodium (4.4 g salt equivalent × 393). ¥259 before tax, 290 ml boiling water.",
         zh="杯面咖喱与湖池屋辣味零食“Karamucho”合体的55周年纪念限定版。咖喱汤中加入辣椒的辣味和蒜香、蔬菜鲜味，配有辣味调味土豆粒和另附的辣味辣粉。80克（面60克）、384千卡、钠1,729毫克（食盐相当量4.4克×393换算）。259日元（税前），沸水290毫升。",
         ja="カップヌードル カレーと湖池屋の辛旨スナック「カラムーチョ」が合体した55周年記念限定品。カレースープに唐辛子の辛みとガーリック・野菜の旨みをきかせ、ホットチリ味付ポテトと別添「ホットチリ味パウダー」を加えた。80g（めん60g）・384kcal・ナトリウム1,729mg（食塩相当量4.4g×393換算）。259円（税別）、熱湯290ml。",
         th="รุ่นฉบับพิเศษครบรอบ 55 ปีที่คัพนูดเดิลกะหรี่ผสมกับคารามูโจ (ขนมเผ็ดของโคอิเคยะ) ซุปกะหรี่ได้ความเผ็ดจากพริก กลิ่นกระเทียมและอูมามิผัก พร้อมมันฝรั่งปรุงรสเผ็ดและผงพริกเผ็ดแยกซอง 80 กรัม (เส้น 60 กรัม) 384 กิโลแคลอรี โซเดียม 1,729 มก. (เกลือ 4.4 กรัม × 393) 259 เยน (ก่อนภาษี) น้ำร้อน 290 มล.",
         vi="Phiên bản giới hạn kỷ niệm 55 năm kết hợp Cup Noodles cà ri với Karamucho — snack cay của Koikeya. Nước dùng cà ri thêm vị cay ớt, tỏi và vị rau; kèm khoai tây tẩm sốt cay và gói bột ớt cay riêng. 80 g (mì 60 g), 384 kcal, natri 1.729 mg (muối 4,4 g × 393). 259 yên chưa thuế, 290 ml nước sôi.",
         es="Cruce por el 55.º aniversario de Cup Noodles Curry con Karamucho, el snack picante de Koikeya: el caldo de curry suma picante de chile, ajo y umami de verduras, con dados de patata sazonados y un sobre aparte de polvo de chile. 80 g (60 g de fideos), 384 kcal, 1.729 mg de sodio (4,4 g de sal × 393). 259 yenes sin impuestos, 290 ml de agua hirviendo."),
       points=dict(ko=["컵누들 카레 × 고이케야 카라무초", "별첨 핫칠리 파우더 + 감자 건더기", "80g 384kcal·나트륨 1,729mg, 259엔"],
                   en=["Cup Noodles Curry x Koikeya Karamucho", "Separate hot-chili powder and potato pieces", "80 g, 384 kcal, 1,729 mg sodium; ¥259"]),
       reviews=[("매운과자팬", 4, 4, "카라무초 향이 은근히 나고 뒷맛이 칼칼해요.", "A subtle Karamucho aroma with a spicy finish."),
                ("카레라면팬", 4, 3, "감자 건더기가 씹는 맛을 살려줘요.", "The potato pieces add something to chew."),
                ("일본컵면팬", 3, 3, "핫칠리 파우더는 취향껏 넣는 게 좋아요.", "Add the hot-chili powder to taste.")]),

  dict(id="acecook-jut-wonton-malatang", ko="에이스콕 타테형 쥬~っと!×완탕면 마라탕맛",
       en="Acecook Jut! x Wontonmen Malatang Flavor",
       brand_ko="에이스콕", brand_en="Acecook", country="JP", cat="soup", formats=["cup"],
       poster="images/acecook-jut-wonton-malatang.jpg", posterFrom="에이스콕 공식 제품컷", tone="#D95A1E",
       taste=dict(heat=4, salt=5, savor=4, nutty=2, sweet=1, body=4, noodle=4, arom=4),
       price=dict(bag=None, cup=255), released="2026-11-16",
       desc=dict(
         ko="요미우리TV 아침 정보 프로그램 '텟판 아사라이브 쥬~っと!'와 완탕면의 첫 콜라보. 닭 베이스에 어장(魚醤)을 더한 간장 스프에 별첨 스파이스로 마라탕 같은 매운맛과 향을 냈다. 완탕, 양배추, 고부타 나루토, 고추 건더기가 들어 있다. 54g(면 45g) 220kcal·나트륨 1,454mg(식염상당량 3.7g×393 환산). 255엔(세전), 간사이 한정, 끓는 물 290ml, 5분.",
         en="The first collaboration between Yomiuri TV's morning show 'Teppan Asa Live Jut!' and Wontonmen. A chicken-based soy broth with fish sauce gains malatang-style heat and aroma from a separate spice packet; it carries wonton, cabbage, pork naruto and chilli. 54 g (45 g noodles), 220 kcal, 1,454 mg sodium (3.7 g salt equivalent × 393). ¥255 before tax, Kansai only, 290 ml boiling water, 5 minutes.",
         zh="读卖电视台晨间节目《铁板朝Live Jut!》与人气馄饨面首次合作。鸡汤加鱼露的酱油汤底，配上另附香料，呈现麻辣烫式的辣味与香气，内有馄饨、卷心菜、小猪鸣门卷和辣椒。54克（面45克）、220千卡、钠1,454毫克（食盐相当量3.7克×393换算）。255日元（税前），关西限定，沸水290毫升，5分钟。",
         ja="読売テレビ「テッパン朝ライブ じゅーっと！」と「ワンタンメン」の初コラボ。チキンベースに魚醤を加えた醤油スープに、別添スパイスで麻辣湯らしい辛さと風味をプラス。ワンタン、キャベツ、こぶたなると、唐辛子入り。54g（めん45g）・220kcal・ナトリウム1,454mg（食塩相当量3.7g×393換算）。255円（税抜）、関西限定、熱湯290ml、5分。",
         th="ความร่วมมือครั้งแรกระหว่างรายการเช้า “เทปปัง อาซาไลฟ์ จูต!” ทางช่องโยมิอุริทีวีกับบะหมี่เกี๊ยว น้ำซุปโชยุฐานไก่ผสมน้ำปลา เติมเครื่องเทศแยกซองให้ได้ความเผ็ดและกลิ่นแบบหม่าล่าถัง มีเกี๊ยว กะหล่ำปลี นารูโตะหมู และพริก 54 กรัม (เส้น 45 กรัม) 220 กิโลแคลอรี โซเดียม 1,454 มก. (เกลือ 3.7 กรัม × 393) 255 เยน (ก่อนภาษี) จำหน่ายเฉพาะคันไซ น้ำร้อน 290 มล. 5 นาที",
         vi="Sự hợp tác đầu tiên giữa chương trình sáng “Teppan Asa Live Jut!” của Yomiuri TV và mì hoành thánh. Nước dùng xì dầu nền gà thêm nước mắm, kèm gói gia vị riêng cho vị cay và hương kiểu malatang; có hoành thánh, bắp cải, naruto thịt heo và ớt. 54 g (mì 45 g), 220 kcal, natri 1.454 mg (muối 3,7 g × 393). 255 yên chưa thuế, chỉ bán ở Kansai, 290 ml nước sôi, 5 phút.",
         es="Primera colaboración entre el programa matinal de Yomiuri TV «Teppan Asa Live Jut!» y Wontonmen. Caldo de soja con base de pollo y salsa de pescado que gana picante y aroma estilo malatang gracias a un sobre de especias aparte; lleva wonton, col, naruto de cerdo y chile. 54 g (45 g de fideos), 220 kcal, 1.454 mg de sodio (3,7 g de sal × 393). 255 yenes sin impuestos, solo en Kansai, 290 ml de agua hirviendo, 5 minutos."),
       points=dict(ko=["쥬~っと! × 완탕면 첫 콜라보", "닭 베이스 + 어장 간장 스프, 별첨 마라 스파이스", "54g 220kcal·나트륨 1,454mg, 255엔·간사이 한정"],
                   en=["Jut! x Wontonmen first collaboration", "Chicken-fish-sauce soy broth with a separate mala spice", "54 g, 220 kcal, 1,454 mg sodium; ¥255, Kansai only"]),
       reviews=[("마라팬", 4, 4, "완탕면인데 마라탕 향이 제대로 나요.", "It's Wontonmen with a proper malatang aroma."),
                ("국물성애자", 4, 4, "어장 간장 국물이라 감칠맛이 깊어요.", "The fish-sauce soy broth is deeply savoury."),
                ("간사이출장러", 3, 3, "간사이에서만 팔아서 아쉬워요.", "A shame it's only sold in Kansai.")]),

  dict(id="myojo-ippei-stamina-kimchi", ko="명성 이페이짱 요루노 야키소바 스타미나 키무치 아지",
       en="Myojo Ippei-chan Yoru no Yakisoba Stamina Kimchi Flavor",
       brand_ko="명성", brand_en="Myojo", country="JP", cat="stir", formats=["cup"],
       poster="images/myojo-ippei-stamina-kimchi.jpg", posterFrom="명성 공식 제품컷", tone="#B2321E",
       taste=dict(heat=3, salt=4, savor=4, nutty=2, sweet=3, body=4, noodle=4, arom=4),
       price=dict(bag=None, cup=252), released="2026-11-16",
       desc=dict(
         ko="이페이짱 야키소바의 겨울 한정 '스타미나(기력)' 시리즈. 김치 풍미에 돼지 감칠맛과 마늘을 더해 진한 맛을 냈고, 별첨 '김치 풍미 마요'가 들어 있다. 117g(면 90g) 518kcal·나트륨 1,572mg(식염상당량 4.0g×393 환산). 252엔(세전), 끓는 물 550ml.",
         en="A winter 'stamina' limited edition of Ippei-chan Yakisoba. Kimchi flavour with pork umami and garlic for a punchy sauce, plus a separate 'kimchi-flavour mayo' packet. 117 g (90 g noodles), 518 kcal, 1,572 mg sodium (4.0 g salt equivalent × 393). ¥252 before tax, 550 ml boiling water.",
         zh="一平夜店炒面的冬季“体力”限定版。在泡菜风味中加入猪肉鲜味和蒜香，味道浓烈，另附“泡菜风味蛋黄酱”。117克（面90克）、518千卡、钠1,572毫克（食盐相当量4.0克×393换算）。252日元（税前），沸水550毫升。",
         ja="一平ちゃん夜店の焼そばの冬の「スタミナ」限定シリーズ。キムチ風味に豚の旨みとガーリックを合わせたガツンとした味わいに、別添「キムチ風味マヨ」付き。117g（めん90g）・518kcal・ナトリウム1,572mg（食塩相当量4.0g×393換算）。252円（税別）、熱湯550ml。",
         th="รุ่นจำกัดฤดูหนาว “สตามิน่า” ของอิปเปย์จัง ยากิโซบะ รสกิมจิผสมอูมามิหมูและกระเทียมแบบเข้มข้น พร้อมซอง “มายองเนสกลิ่นกิมจิ” แยกต่างหาก 117 กรัม (เส้น 90 กรัม) 518 กิโลแคลอรี โซเดียม 1,572 มก. (เกลือ 4.0 กรัม × 393) 252 เยน (ก่อนภาษี) น้ำร้อน 550 มล.",
         vi="Phiên bản giới hạn mùa đông “stamina” của Ippei-chan Yakisoba. Vị kimchi hòa cùng vị đậm của thịt heo và tỏi, kèm gói “mayo hương kimchi” riêng. 117 g (mì 90 g), 518 kcal, natri 1.572 mg (muối 4,0 g × 393). 252 yên chưa thuế, 550 ml nước sôi.",
         es="Edición limitada de invierno «stamina» de Ippei-chan Yakisoba. Sabor a kimchi con umami de cerdo y ajo para una salsa contundente, más un sobre aparte de «mayonesa sabor kimchi». 117 g (90 g de fideos), 518 kcal, 1.572 mg de sodio (4,0 g de sal × 393). 252 yenes sin impuestos, 550 ml de agua hirviendo."),
       points=dict(ko=["이페이짱 겨울 한정 스타미나 시리즈", "김치 풍미 + 돼지·마늘, 별첨 김치 마요", "117g 518kcal·나트륨 1,572mg, 252엔"],
                   en=["Ippei-chan winter-only stamina series", "Kimchi flavour with pork and garlic, plus kimchi mayo", "117 g, 518 kcal, 1,572 mg sodium; ¥252"]),
       reviews=[("야키소바팬", 4, 4, "김치 마요가 들어 있어 고소하고 매콤해요.", "The kimchi mayo makes it creamy and spicy."),
                ("한정판수집가", 4, 3, "겨울에 생각나는 기력 보충 맛이에요.", "A winter comfort flavour."),
                ("매운맛탐험가", 3, 4, "그리 맵지는 않고 감칠맛 위주예요.", "Not very hot — mostly savoury.")]),

  dict(id="acecook-mengaumai-miso-oomori", ko="에이스콕 멘가 우마이 미소 라아멘 오오모리",
       en="Acecook Mengaumai Miso Ramen Large",
       brand_ko="에이스콕", brand_en="Acecook", country="JP", cat="soup", formats=["cup"],
       poster="images/acecook-mengaumai-miso-oomori.jpg", posterFrom="에이스콕 공식 보도자료 제품컷", tone="#C4401F",
       taste=dict(heat=1, salt=5, savor=5, nutty=3, sweet=3, body=5, noodle=5, arom=4),
       price=dict(bag=None, cup=271), released="2026-11-09",
       desc=dict(
         ko="'면이 맛있다'를 내건 에이스콕 '멘가 우마이' 시리즈의 미소 라멘 대형 컵. 촉촉하고 쫀득한 넓은 면에 포크·치킨 베이스 미소 스프, 별첨 액상스프로 호타테와 라드의 감칠맛을 올렸다. 95g(면 80g) 391kcal·나트륨 2,358mg(식염상당량 6.0g×393 환산). 271엔(세전), 끓는 물, 5분.",
         en="The large cup of Acecook's Mengaumai ('the noodles are tasty') miso ramen. Moist, chewy wide noodles in a pork-and-chicken miso soup, with a separate liquid soup that adds scallop and lard richness. 95 g (80 g noodles), 391 kcal, 2,358 mg sodium (6.0 g salt equivalent × 393). ¥271 before tax, 5 minutes.",
         zh="Acecook“面好吃”（Mengaumai）系列的味噌拉面大杯。湿润弹牙的宽面配上猪鸡底味的味噌汤，另附液体汤料增添扇贝与猪油的鲜香。95克（面80克）、391千卡、钠2,358毫克（食盐相当量6.0克×393换算）。271日元（税前），5分钟。",
         ja="「麺がうまい」を掲げるエースコックのシリーズ、味噌らぁ麺の大盛りカップ。みずみずしくもちもちした幅広麺に、ポーク・チキンベースの味噌スープと、別添の液体スープでホタテやラードの旨みを加えた。95g（めん80g）・391kcal・ナトリウム2,358mg（食塩相当量6.0g×393換算）。271円（税別）、5分。",
         th="รุ่นถ้วยใหญ่ของเมนงะอุมะอิ มิโซะราเมน ซีรีส์ “เส้นอร่อย” ของเอซคุก เส้นกว้างนุ่มหนึบในซุปมิโซ่ฐานหมูและไก่ พร้อมซุปเหลวแยกซองเพิ่มความกลมกล่อมจากหอยเชลล์และน้ำมันหมู 95 กรัม (เส้น 80 กรัม) 391 กิโลแคลอรี โซเดียม 2,358 มก. (เกลือ 6.0 กรัม × 393) 271 เยน (ก่อนภาษี) 5 นาที",
         vi="Cốc lớn của dòng mì Miso Mengaumai (“sợi mì ngon”) của Acecook. Sợi mì bản rộng ẩm dai trong nước dùng miso nền thịt heo và gà, kèm gói nước sốt lỏng làm đậm vị sò điệp và mỡ heo. 95 g (mì 80 g), 391 kcal, natri 2.358 mg (muối 6,0 g × 393). 271 yên chưa thuế, 5 phút.",
         es="El vaso grande del miso ramen Mengaumai («los fideos son ricos») de Acecook. Fideos anchos, húmedos y elásticos en un caldo de miso con base de cerdo y pollo, más un caldo líquido aparte que aporta vieira y manteca de cerdo. 95 g (80 g de fideos), 391 kcal, 2.358 mg de sodio (6,0 g de sal × 393). 271 yenes sin impuestos, 5 minutos."),
       points=dict(ko=["에이스콕 '멘가 우마이' 시리즈 대형 컵", "촉촉 쫀득 넓은 면 + 포크·치킨 미소 스프", "95g 391kcal·나트륨 2,358mg, 271엔"],
                   en=["Acecook Mengaumai series large cup", "Moist wide noodles with pork-chicken miso soup", "95 g, 391 kcal, 2,358 mg sodium; ¥271"]),
       reviews=[("면발덕후", 5, 2, "넓은 면이 쫀득해서 씹는 맛이 좋아요.", "The wide noodles are wonderfully chewy."),
                ("미소러버", 4, 2, "호타테 향이 은은하게 돌아요.", "A gentle scallop aroma."),
                ("라면탐정", 3, 2, "국물을 다 마시면 좀 짜요.", "Finish the broth and it gets salty.")]),

  # ---------------------------------------------------------------
  # 해외 5종 — 미국 닛신 Bold Tastes of Tokyo 3종 + 싱가포르 1 + 태국 1
  # ---------------------------------------------------------------
  dict(id="nissin-bold-tokyo-dan-dan-us", ko="닛신 볼드 테이스트 오브 도쿄 단단 스파이시 세서미 (미국)",
       en="Nissin Bold Tastes of Tokyo Dan Dan – Spicy Sesame (US)",
       brand_ko="닛신", brand_en="Nissin", country="US", cat="soup", formats=["bag"],
       poster="images/nissin-bold-tokyo-dan-dan-us.jpg", posterFrom="닛신 미국 공식 제품컷", tone="#6A2D8A",
       taste=dict(heat=3, salt=5, savor=5, nutty=5, sweet=2, body=4, noodle=5, arom=4),
       price=dict(bag=1.6, cup=None), released="2026-07",
       desc=dict(
         ko="닛신 미국이 2026년 선보인 프리미엄 봉지 라인 '볼드 테이스트 오브 도쿄'의 단단(탄탄)맛. 두툼하고 쫄깃한 면에 참깨 향이 진한 매콤 소스를 더했고, 물 양을 조절해 국물 스타일과 비빔(소스) 스타일 어느 쪽으로도 조리할 수 있다. 130g 560kcal·나트륨 2,030mg. 5입 $7.99(개당 약 $1.60, Kroger·Hy-Vee).",
         en="The Dan Dan (spicy sesame) flavour from Nissin USA's premium bag line Bold Tastes of Tokyo, launched in 2026. Thick, chewy noodles with a rich spicy sesame sauce; adjust the water to make it soup-style or saucy-style. 130 g, 560 kcal, 2,030 mg sodium. $7.99 for a 5-pack (about $1.60 each at Kroger and Hy-Vee).",
         zh="日清美国2026年推出的高端袋装系列“Bold Tastes of Tokyo”的担担（香辣芝麻）味。粗而筋道的面条配浓郁芝麻辣酱，可调整水量做成汤面或拌面。130克、560千卡、钠2,030毫克。5包7.99美元（Kroger、Hy-Vee每包约1.60美元）。",
         ja="日清米国が2026年に投入したプレミアム袋麺ライン「Bold Tastes of Tokyo」の担担（スパイシーごま）味。太くてコシのある麺に香ばしいごまの辛味ソースを絡め、湯量でスープ風にも汁なし風にも調理できる。130g・560kcal・ナトリウム2,030mg。5袋$7.99（Kroger・Hy-Veeで1袋約$1.60）。",
         th="รสตันตัน (งาเผ็ด) จากไลน์เส้นแบบซองพรีเมียม “Bold Tastes of Tokyo” ของนิสชินสหรัฐฯ เปิดตัวปี 2026 เส้นหนานุ่มเคี้ยวหนึบกับซอสงาเผ็ดเข้มข้น ปรับปริมาณน้ำให้เป็นแบบน้ำซุปหรือแบบคลุกซอสก็ได้ 130 กรัม 560 กิโลแคลอรี โซเดียม 2,030 มก. แพ็ก 5 ซอง $7.99 (ซองละประมาณ $1.60 ที่ Kroger และ Hy-Vee)",
         vi="Vị Dan Dan (vừng cay) thuộc dòng mì gói cao cấp Bold Tastes of Tokyo của Nissin Mỹ ra mắt năm 2026. Sợi mì dày dai với sốt vừng cay đậm đà; tùy lượng nước có thể nấu kiểu nước dùng hoặc trộn sốt. 130 g, 560 kcal, natri 2.030 mg. Gói 5 túi $7.99 (khoảng $1,60/túi tại Kroger và Hy-Vee).",
         es="El sabor Dan Dan (sésamo picante) de la línea premium de bolsas Bold Tastes of Tokyo de Nissin EE. UU., lanzada en 2026. Fideos gruesos y elásticos con una salsa intensa de sésamo picante; según el agua, se prepara como sopa o como plato de salsa. 130 g, 560 kcal, 2.030 mg de sodio. 7,99 $ el paquete de 5 (unos 1,60 $ por sobre en Kroger e Hy-Vee)."),
       points=dict(ko=["닛신 미국 프리미엄 봉지 라인", "단단(탄탄) 참깨 향의 매콤한 소스", "130g 560kcal·나트륨 2,030mg, $1.60"],
                   en=["Nissin USA premium bag line", "Spicy sesame Dan Dan sauce", "130 g, 560 kcal, 2,030 mg sodium; $1.60"]),
       reviews=[("참깨성애자", 4, 4, "참깨 향이 진하고 꾸덕하게 잘 비벼져요.", "Rich sesame aroma and a thick, clingy sauce."),
                ("아시안마트헌터", 4, 3, "미국에서 이 퀄리티 봉지면이면 훌륭해요.", "For a US supermarket bag noodle this is great."),
                ("라면탐정", 4, 4, "국물로도 비빔으로도 맛있어요.", "Good both as soup and saucy.")]),

  dict(id="nissin-bold-tokyo-tonkotsu-us", ko="닛신 볼드 테이스트 오브 도쿄 돈코츠 스파이시 크리미 포크 (미국)",
       en="Nissin Bold Tastes of Tokyo Tonkotsu – Spicy Creamy Pork (US)",
       brand_ko="닛신", brand_en="Nissin", country="US", cat="soup", formats=["bag"],
       poster="images/nissin-bold-tokyo-tonkotsu-us.jpg", posterFrom="닛신 미국 공식 제품컷", tone="#2E7D32",
       taste=dict(heat=3, salt=5, savor=5, nutty=4, sweet=2, body=5, noodle=5, arom=4),
       price=dict(bag=1.6, cup=None), released="2026-07",
       desc=dict(
         ko="닛신 미국 '볼드 테이스트 오브 도쿄'의 돈코츠(매콤 크리미 포크)맛. 두툼한 면에 돼지뼈 육수의 진함과 크리미함, 고추의 매운맛을 입혔다. 국물 스타일·비빔 스타일 모두 가능. 130g 580kcal·나트륨 2,160mg. 5입 $7.99(개당 약 $1.60, Kroger·Hy-Vee).",
         en="The Tonkotsu (spicy creamy pork) flavour of Nissin USA's Bold Tastes of Tokyo: thick noodles in a rich, creamy pork-bone broth with chilli heat. Serve it soup-style or saucy-style. 130 g, 580 kcal, 2,160 mg sodium. $7.99 for a 5-pack (about $1.60 each at Kroger and Hy-Vee).",
         zh="日清美国“Bold Tastes of Tokyo”的豚骨（香辣奶油猪肉）味。粗面配浓郁奶油感的猪骨汤并带辣椒的辣味，可做汤面或拌面。130克、580千卡、钠2,160毫克。5包7.99美元（Kroger、Hy-Vee每包约1.60美元）。",
         ja="日清米国「Bold Tastes of Tokyo」の豚骨（スパイシー・クリーミー・ポーク）味。太麺に豚骨スープの濃厚さとクリーミーさ、唐辛子の辛みを合わせた。スープ風・汁なし風どちらでも楽しめる。130g・580kcal・ナトリウム2,160mg。5袋$7.99（Kroger・Hy-Veeで1袋約$1.60）。",
         th="รส豚骨 (หมูครีมมี่เผ็ด) ของ Bold Tastes of Tokyo นิสชินสหรัฐฯ เส้นหนาในน้ำซุปกระดูกหมูเข้มข้นครีมมี่พร้อมความเผ็ดจากพริก ทานได้ทั้งแบบน้ำซุปและแบบคลุกซอส 130 กรัม 580 กิโลแคลอรี โซเดียม 2,160 มก. แพ็ก 5 ซอง $7.99 (ซองละประมาณ $1.60 ที่ Kroger และ Hy-Vee)",
         vi="Vị Tonkotsu (thịt heo cay kem) của Bold Tastes of Tokyo, Nissin Mỹ: sợi mì dày trong nước dùng xương heo béo ngậy kèm vị cay của ớt. Ăn kiểu nước dùng hoặc trộn sốt. 130 g, 580 kcal, natri 2.160 mg. Gói 5 túi $7.99 (khoảng $1,60/túi tại Kroger và Hy-Vee).",
         es="El sabor Tonkotsu (cerdo cremoso picante) de Bold Tastes of Tokyo de Nissin EE. UU.: fideos gruesos en un caldo de hueso de cerdo rico y cremoso con punto de chile. Se sirve como sopa o con salsa. 130 g, 580 kcal, 2.160 mg de sodio. 7,99 $ el paquete de 5 (unos 1,60 $ por sobre en Kroger e Hy-Vee)."),
       points=dict(ko=["닛신 미국 프리미엄 봉지 라인", "돈코츠의 진함 + 크리미함 + 매운맛", "130g 580kcal·나트륨 2,160mg, $1.60"],
                   en=["Nissin USA premium bag line", "Rich, creamy tonkotsu with chilli heat", "130 g, 580 kcal, 2,160 mg sodium; $1.60"]),
       reviews=[("돈코츠팬", 4, 4, "국물이 꽤 진하고 크리미해서 만족스러워요.", "A rich, creamy broth — very satisfying."),
                ("아시안마트헌터", 4, 3, "미국 마트에서 이 국물이면 대단해요.", "A broth like this from a US supermarket is impressive."),
                ("라면탐정", 3, 3, "조금 짜서 물을 더 넣고 싶어요.", "A bit salty — I wanted more water.")]),

  dict(id="nissin-bold-tokyo-spicy-miso-us", ko="닛신 볼드 테이스트 오브 도쿄 미소 스파이시 미소 (미국)",
       en="Nissin Bold Tastes of Tokyo Miso – Spicy Miso (US)",
       brand_ko="닛신", brand_en="Nissin", country="US", cat="soup", formats=["bag"],
       poster="images/nissin-bold-tokyo-spicy-miso-us.jpg", posterFrom="닛신 미국 공식 제품컷", tone="#C86B1F",
       taste=dict(heat=3, salt=5, savor=5, nutty=3, sweet=3, body=5, noodle=5, arom=4),
       price=dict(bag=1.6, cup=None), released="2026-07",
       desc=dict(
         ko="닛신 미국 '볼드 테이스트 오브 도쿄'의 미소(매콤 미소)맛. 두툼한 면에 미소의 깊은 감칠맛과 고추의 매운맛, 생강 향을 더했다. 국물 스타일·비빔 스타일 모두 가능. 130g 550kcal·나트륨 2,270mg. 5입 $7.99(개당 약 $1.60, Kroger·Hy-Vee).",
         en="The Miso (spicy miso) flavour of Nissin USA's Bold Tastes of Tokyo: thick noodles in a deep miso broth with chilli heat and ginger aroma. Serve it soup-style or saucy-style. 130 g, 550 kcal, 2,270 mg sodium. $7.99 for a 5-pack (about $1.60 each at Kroger and Hy-Vee).",
         zh="日清美国“Bold Tastes of Tokyo”的味噌（香辣味噌）味。粗面配醇厚味噌的鲜味、辣椒的辣味和生姜香气，可做汤面或拌面。130克、550千卡、钠2,270毫克。5包7.99美元（Kroger、Hy-Vee每包约1.60美元）。",
         ja="日清米国「Bold Tastes of Tokyo」の味噌（スパイシー・ミソ）味。太麺に味噌の深い旨み、唐辛子の辛み、生姜の香りを加えた。スープ風・汁なし風どちらでも楽しめる。130g・550kcal・ナトリウム2,270mg。5袋$7.99（Kroger・Hy-Veeで1袋約$1.60）。",
         th="รสมิโซะ (มิโซะเผ็ด) ของ Bold Tastes of Tokyo นิสชินสหรัฐฯ เส้นหนาในน้ำซุปมิโซะกลมกล่อมพร้อมความเผ็ดจากพริกและกลิ่นขิง ทานได้ทั้งแบบน้ำซุปและแบบคลุกซอส 130 กรัม 550 กิโลแคลอรี โซเดียม 2,270 มก. แพ็ก 5 ซอง $7.99 (ซองละประมาณ $1.60 ที่ Kroger และ Hy-Vee)",
         vi="Vị Miso (miso cay) của Bold Tastes of Tokyo, Nissin Mỹ: sợi mì dày trong nước dùng miso đậm vị, thêm cay từ ớt và hương gừng. Ăn kiểu nước dùng hoặc trộn sốt. 130 g, 550 kcal, natri 2.270 mg. Gói 5 túi $7.99 (khoảng $1,60/túi tại Kroger và Hy-Vee).",
         es="El sabor Miso (miso picante) de Bold Tastes of Tokyo de Nissin EE. UU.: fideos gruesos en un caldo de miso profundo con picante de chile y aroma de jengibre. Se sirve como sopa o con salsa. 130 g, 550 kcal, 2.270 mg de sodio. 7,99 $ el paquete de 5 (unos 1,60 $ por sobre en Kroger e Hy-Vee)."),
       points=dict(ko=["닛신 미국 프리미엄 봉지 라인", "미소의 깊은 감칠맛 + 고추·생강", "130g 550kcal·나트륨 2,270mg, $1.60"],
                   en=["Nissin USA premium bag line", "Deep miso with chilli and ginger", "130 g, 550 kcal, 2,270 mg sodium; $1.60"]),
       reviews=[("미소러버", 4, 4, "미소 향이 진하고 생강이 은은하게 올라와요.", "Deep miso aroma with a gentle ginger note."),
                ("아시안마트헌터", 4, 3, "국물까지 마시기엔 조금 짜요.", "A bit salty if you drink all the broth."),
                ("매운맛탐험가", 4, 3, "매운맛은 기대보다 순해요.", "Milder heat than I expected.")]),

  dict(id="nissin-sg-yokohama-tonkotsu", ko="닛신 컵누들 요코하마 돈코츠 (싱가포르)",
       en="Nissin Cup Noodles Yokohama Tonkotsu (Singapore)",
       brand_ko="닛신", brand_en="Nissin", country="SG", cat="soup", formats=["cup"],
       poster="images/nissin-sg-yokohama-tonkotsu.jpg", posterFrom="닛신 싱가포르 공식 제품컷", tone="#1F6B6B",
       taste=dict(heat=1, salt=5, savor=5, nutty=3, sweet=2, body=5, noodle=4, arom=4),
       price=dict(bag=None, cup=1.49), released="2026-06-01",
       desc=dict(
         ko="닛신 싱가포르가 2026년 6월 1일 내놓은 한정판 컵누들. 요코하마 라멘을 본떠 진하고 크리미한 돈코츠 국물에 간장을 맞췄고, 달걀·시금치·파·돼지고기 칩을 넣었다. 71g 320kcal·나트륨 1,510mg. S$1.49(승승·성·쑹, 2026-12)~S$1.66(FairPrice).",
         en="A limited-edition Cup Noodles from Nissin Foods Singapore, launched on 1 June 2026. Inspired by Yokohama ramen: a rich, creamy tonkotsu broth rounded with soy sauce, with egg, spinach, spring onion and pork chips. 71 g, 320 kcal, 1,510 mg sodium. S$1.49 at Sheng Siong (December 2026) to S$1.66 at FairPrice.",
         zh="日清新加坡于2026年6月1日推出的限定杯面。以横滨拉面为灵感，浓郁奶油感的豚骨汤配酱油，加入鸡蛋、菠菜、葱和猪肉粒。71克、320千卡、钠1,510毫克。Sheng Siong售价1.49新元（2026年12月），FairPrice 1.66新元。",
         ja="日清シンガポールが2026年6月1日に発売した限定カップヌードル。横浜ラーメンに着想を得て、濃厚でクリーミーな豚骨スープに醤油をきかせ、たまご・ほうれん草・ねぎ・ポークチップを入れた。71g・320kcal・ナトリウム1,510mg。S$1.49（Sheng Siong、2026年12月）〜S$1.66（FairPrice）。",
         th="คัพนูดเดิลรุ่นจำกัดของนิสชินสิงคโปร์ เปิดตัว 1 มิถุนายน 2026 ได้แรงบันดาลใจจากราเมนโยโกฮาม่า น้ำซุป豚骨 (ตงกตสึ) เข้มข้นครีมมี่ปรุงด้วยโชยุ ใส่ไข่ ผักโขม ต้นหอม และชิปหมู 71 กรัม 320 กิโลแคลอรี โซเดียม 1,510 มก. S$1.49 (Sheng Siong, ธันวาคม 2026) ถึง S$1.66 (FairPrice)",
         vi="Cup Noodles phiên bản giới hạn của Nissin Singapore ra mắt ngày 1/6/2026. Lấy cảm hứng từ ramen Yokohama: nước dùng tonkotsu béo ngậy, đậm đà vị xì dầu, kèm trứng, cải bó xôi, hành lá và thịt heo sấy. 71 g, 320 kcal, natri 1.510 mg. S$1,49 tại Sheng Siong (12/2026) đến S$1,66 tại FairPrice.",
         es="Cup Noodles de edición limitada de Nissin Singapur, lanzado el 1 de junio de 2026. Inspirado en el ramen de Yokohama: caldo tonkotsu rico y cremoso matizado con salsa de soja, con huevo, espinaca, cebolleta y chips de cerdo. 71 g, 320 kcal, 1.510 mg de sodio. S$1,49 en Sheng Siong (diciembre de 2026) a S$1,66 en FairPrice."),
       points=dict(ko=["닛신 싱가포르 2026년 6월 한정판", "요코하마 풍 돈코츠 + 간장, 달걀·시금치·파", "71g 320kcal·나트륨 1,510mg, S$1.49"],
                   en=["Nissin Singapore June 2026 limited edition", "Yokohama-style tonkotsu with shoyu, egg, spinach, scallion", "71 g, 320 kcal, 1,510 mg sodium; S$1.49"]),
       reviews=[("싱가포르라면팬", 4, 2, "국물이 진하고 건더기도 알차요.", "Rich broth with generous toppings."),
                ("동남아여행자", 4, 2, "조금 짜지만 크리미해서 좋아요.", "A little salty but nicely creamy."),
                ("라면탐정", 3, 2, "한정판이라 아쉽게 곧 안 보일 것 같아요.", "It's limited — may not stay on shelves long.")]),

  dict(id="nissin-th-hot-chili-carbonara", ko="닛신 프리미엄 코리안 핫 칠리 치킨 카르보나라 (태국)",
       en="Nissin Premium Korean Hot Chili Chicken Carbonara (Thailand)",
       brand_ko="닛신", brand_en="Nissin", country="TH", cat="stir", formats=["bag"],
       poster="images/nissin-th-hot-chili-carbonara.jpg", posterFrom="닛신 태국 공식 제품컷", tone="#D6488E",
       taste=dict(heat=4, salt=4, savor=5, nutty=3, sweet=3, body=4, noodle=4, arom=4),
       price=dict(bag=10, cup=None), released="2026-02-10",
       desc=dict(
         ko="닛신 태국의 프리미엄 봉지 라인 신제품. 한국식 매운 치킨의 화끈한 매운맛에 이탈리아 카르보나라의 치즈 크림을 합친 건면(비빔) 라면이다. 60g 270kcal·나트륨 920mg. 10바트(공식 표준 소매가), 5입 ฿50.",
         en="A new premium bag noodle from Nissin Thailand: dry-style noodles that fuse Korean-style hot chilli chicken with the cheesy cream of Italian carbonara. 60 g, 270 kcal, 920 mg sodium. ฿10 (official standard retail price); ฿50 for a 5-pack.",
         zh="日清泰国高端袋装系列新品。干拌面把韩式香辣鸡的辣与意大利卡邦尼的芝士奶油结合。60克、270千卡、钠920毫克。10泰铢（官方标准零售价），5包50泰铢。",
         ja="日清タイのプレミアム袋麺ラインの新商品。韓国風の辛いチキンとイタリアのカルボナーラのチーズクリームを合わせた汁なし麺。60g・270kcal・ナトリウム920mg。฿10（公式標準小売価格）、5袋฿50。",
         th="เส้นแบบซองพรีเมียมรุ่นใหม่ของนิสชินไทย เป็นบะหมี่แห้งที่ผสมรสไก่เผ็ดเกาหลีกับซอสครีมชีสแบบคาร์โบนาร่าอิตาเลียน 60 กรัม 270 กิโลแคลอรี โซเดียม 920 มก. ฿10 (ราคาปลีกมาตรฐานทางการ) แพ็ก 5 ซอง ฿50",
         vi="Mì gói cao cấp mới của Nissin Thái Lan: mì khô kết hợp vị gà cay kiểu Hàn với sốt kem phô mai carbonara của Ý. 60 g, 270 kcal, natri 920 mg. ฿10 (giá bán lẻ tiêu chuẩn chính thức); gói 5 túi ฿50.",
         es="Nuevo fideo de bolsa premium de Nissin Tailandia: fideos secos que unen el pollo picante al estilo coreano con la crema de queso de la carbonara italiana. 60 g, 270 kcal, 920 mg de sodio. ฿10 (precio oficial de venta al público); ฿50 el paquete de 5."),
       points=dict(ko=["닛신 태국 프리미엄 건면 라인", "한국식 핫칠리 치킨 + 카르보나라 크림", "60g 270kcal·나트륨 920mg, 10바트"],
                   en=["Nissin Thailand premium dry noodle line", "Korean hot chilli chicken meets carbonara cream", "60 g, 270 kcal, 920 mg sodium; ฿10"]),
       reviews=[("카르보나라팬", 4, 4, "크리미하면서도 매운맛이 꽤 있어요.", "Creamy with a surprisingly strong kick."),
                ("태국라면팬", 4, 3, "10바트에 이 구성이면 훌륭해요.", "Great value at ฿10 for this."),
                ("라면탐정", 3, 4, "비빔면이라 물 버리기 귀찮아요.", "It's a dry noodle, so draining is a chore.")]),
]

NAMES = {
  "ottogi-sesame-christmas-bowl": {"zh": "不倒翁 芝麻拉面 圣诞版 碗面", "ja": "オットギ ごまラーメン クリスマスエディション 碗", "th": "ออตโตกิ บะหมี่งา รุ่นคริสต์มาส ถ้วย", "vi": "Mì vừng Ottogi bản Giáng sinh (cốc)", "es": "Ramen de sésamo Ottogi edición Navidad (vaso)"},
  "ottogi-sesame-christmas-cup": {"zh": "不倒翁 芝麻拉面 圣诞版 小杯", "ja": "オットギ ごまラーメン クリスマスエディション カップ", "th": "ออตโตกิ บะหมี่งา รุ่นคริสต์มาส ถ้วยเล็ก", "vi": "Mì vừng Ottogi bản Giáng sinh (cốc nhỏ)", "es": "Ramen de sésamo Ottogi edición Navidad (vaso pequeño)"},
  "nissin-isekai-seafood-gohandesuyo": {"zh": "日清 杯面 异世界合体 海鲜面 & Gohandesuyo!", "ja": "日清 カップヌードル 異世界合体 シーフードヌードル&ごはんですよ!", "th": "นิสชิน คัพนูดเดิล อิเซไก กัตไต ซีฟู้ดนูดเดิล & โกฮังเดสโยะ!", "vi": "Cup Noodles Isekai Gattai Seafood & Gohandesuyo! Nissin", "es": "Cup Noodles Isekai Gattai Seafood Noodle & Gohandesuyo! de Nissin"},
  "nissin-isekai-curry-karamucho": {"zh": "日清 杯面 异世界合体 咖喱 & Karamucho", "ja": "日清 カップヌードル 異世界合体 カレー&カラムーチョ", "th": "นิสชิน คัพนูดเดิล อิเซไก กัตไต กะหรี่ & คารามูโจ", "vi": "Cup Noodles Isekai Gattai Curry & Karamucho Nissin", "es": "Cup Noodles Isekai Gattai Curry & Karamucho de Nissin"},
  "acecook-jut-wonton-malatang": {"zh": "Acecook 竖杯 Jut!×馄饨面 麻辣烫味", "ja": "エースコック タテ型 じゅーっと!×ワンタンメン 麻辣湯味", "th": "เอซคุก จูต! x บะหมี่เกี๊ยว รสมหาหม่าล่าถัง", "vi": "Mì hoành thánh vị malatang Jut! x Wontonmen Acecook", "es": "Wontonmen sabor malatang Jut! de Acecook"},
  "myojo-ippei-stamina-kimchi": {"zh": "明星 一平夜店炒面 活力泡菜味", "ja": "明星 一平ちゃん夜店の焼そば スタミナキムチ味", "th": "เมียวโจ อิปเปย์จัง ยากิโซบะ รสกิมจิสตามิน่า", "vi": "Mì xào Ippei-chan Yoru no Yakisoba vị kimchi stamina Myojo", "es": "Yakisoba Ippei-chan Yoru no Yakisoba sabor kimchi stamina de Myojo"},
  "acecook-mengaumai-miso-oomori": {"zh": "Acecook Mengaumai 味噌拉面 大份", "ja": "エースコック 麺がうまい 味噌らぁ麺 大盛り", "th": "เอซคุก เมนงะอุมะอิ มิโซะราเมน ถ้วยใหญ่", "vi": "Mì miso Mengaumai cỡ lớn Acecook", "es": "Miso ramen Mengaumai grande de Acecook"},
  "nissin-bold-tokyo-dan-dan-us": {"zh": "日清 Bold Tastes of Tokyo 担担香辣芝麻面（美国）", "ja": "日清 Bold Tastes of Tokyo 担担 スパイシーごま（米国）", "th": "นิสชิน โบลด์ เทสต์ส ออฟ โตเกียว ตันตัน งาเผ็ด (สหรัฐฯ)", "vi": "Mì Bold Tastes of Tokyo Dan Dan vừng cay Nissin (Mỹ)", "es": "Fideos Bold Tastes of Tokyo Dan Dan sésamo picante de Nissin (EE. UU.)"},
  "nissin-bold-tokyo-tonkotsu-us": {"zh": "日清 Bold Tastes of Tokyo 豚骨香辣奶油猪肉面（美国）", "ja": "日清 Bold Tastes of Tokyo 豚骨 スパイシー・クリーミー・ポーク（米国）", "th": "นิสชิน โบลด์ เทสต์ส ออฟ โตเกียว ตงกตสึ หมูครีมมี่เผ็ด (สหรัฐฯ)", "vi": "Mì Bold Tastes of Tokyo Tonkotsu thịt heo cay kem Nissin (Mỹ)", "es": "Fideos Bold Tastes of Tokyo Tonkotsu cerdo cremoso picante de Nissin (EE. UU.)"},
  "nissin-bold-tokyo-spicy-miso-us": {"zh": "日清 Bold Tastes of Tokyo 味噌香辣味噌面（美国）", "ja": "日清 Bold Tastes of Tokyo 味噌 スパイシー・ミソ（米国）", "th": "นิสชิน โบลด์ เทสต์ส ออฟ โตเกียว มิโซะเผ็ด (สหรัฐฯ)", "vi": "Mì Bold Tastes of Tokyo Miso cay Nissin (Mỹ)", "es": "Fideos Bold Tastes of Tokyo Miso picante de Nissin (EE. UU.)"},
  "nissin-sg-yokohama-tonkotsu": {"zh": "日清 杯面 横滨豚骨味（新加坡）", "ja": "日清 カップヌードル 横浜豚骨味（シンガポール）", "th": "นิสชิน คัพนูดเดิล โยโกฮาม่า ตงกตสึ (สิงคโปร์)", "vi": "Cup Noodles Yokohama Tonkotsu Nissin (Singapore)", "es": "Cup Noodles Yokohama Tonkotsu de Nissin (Singapur)"},
  "nissin-th-hot-chili-carbonara": {"zh": "日清 Premium 韩式香辣鸡卡邦尼面（泰国）", "ja": "日清 プレミアム 韓国風ホットチリチキンカルボナーラ（タイ）", "th": "นิสชิน พรีเมียม ไก่เผ็ดเกาหลีคาโบนาร่า (ไทย)", "vi": "Mì cao cấp gà cay kiểu Hàn carbonara Nissin (Thái Lan)", "es": "Fideos premium pollo picante coreano carbonara de Nissin (Tailandia)"},
}

BRANDS = {}

UI = {
  "cmpRowP100Kcal": {"zh": "每100克热量", "ja": "100gあたりカロリー", "th": "แคลอรีต่อ 100 กรัม", "vi": "Calo mỗi 100 g", "es": "Calorías por 100 g"},
  "cmpRowP100Na": {"zh": "每100克钠", "ja": "100gあたりナトリウム", "th": "โซเดียมต่อ 100 กรัม", "vi": "Natri mỗi 100 g", "es": "Sodio por 100 g"},
}

# cmpWinHint 갱신(7개국어) — 비교 모달 하단 기준 안내에 100g당 지표 설명 추가
CMP_WIN_HINT = {
  "ko": "표시한 쪽이 그 항목에서 우세해요. 칼로리·나트륨은 제품 1개 기준, 100g당 지표는 중량을 맞춘 값이에요.",
  "en": "The marked side wins that row. Calories and sodium are per pack; the per-100 g rows adjust for weight.",
  "zh": "标色的一侧在该项占优。热量、钠为每份包装基准，每100克指标已按重量换算。",
  "ja": "色付きの側がその項目で優勢。カロリー・ナトリウムは1個あたりの表示値、100gあたり指標は重量をそろえた値。",
  "th": "ด้านที่มีสีคือฝ่ายที่เหนือกว่าในรายการนั้น แคลอรีและโซเดียมเป็นค่าต่อหนึ่งซอง ส่วนค่าเฉลี่ยต่อ 100 กรัมปรับตามน้ำหนักแล้ว",
  "vi": "Bên được tô màu là bên nhỉnh hơn ở mục đó. Calo và natri tính theo một gói; mục trên 100 g đã quy về cùng khối lượng.",
  "es": "El lado resaltado gana esa fila. Calorías y sodio son por envase; las filas por 100 g ajustan por peso.",
}
