# -*- coding: utf-8 -*-
"""v29 신규 9종을 app.js / i18n.js / supabase/seed.sql 에 동시에 넣는다.
값은 2026-12-16 판매처 고시(에누리·다나와)·제조사 보도자료·홈플러스 상품고시에서 확인한 것만 쓴다.
"""
import io, json

WEB = "."

ITEMS = [
  dict(id="harim-tsuyang-ginaesik", ko="쯔양 기내식라면", en="Tsuyang In-flight Ramyun",
       brand_ko="하림", brand_en="Harim", cat="soup", formats=["cup"],
       poster="images/harim-tsuyang-ginaesik.jpg", posterFrom="에누리 제품컷", tone="#2E5C8A",
       taste=dict(heat=3, salt=4, savor=4, nutty=2, sweet=1, body=4, noodle=3, arom=3),
       price=dict(bag=None, cup=1950), released="2026-07-01",
       desc=dict(
         ko="GS25가 먹방 크리에이터 쯔양과 손잡고 2026년 7월 내놓은 큰사발면. 북어 블록과 북어채, 북어엑기스 분말에 무·대파를 더해 시원한 국물을 내고 청양고추 플레이크로 칼칼함을 얹었다. 쯔양의 대식가 이미지를 살려 면 중량을 일반 용기면보다 약 35% 늘렸다. 132g 575kcal·나트륨 1,900mg, GS25 1,950원. 출시 두 달 만에 30만 개가 넘게 팔렸다.",
         en="A big bowl GS25 made with the mukbang creator Tsuyang, out in July 2026. Pollack blocks, shredded pollack and pollack extract with radish and scallion give a clean broth, and cheongyang chili flakes add the sting. The noodle block runs about 35% heavier than a standard cup to match her big-appetite image. 132 g, 575 kcal, 1,900 mg sodium; ₩1,950 at GS25. More than 300,000 sold in two months.",
         zh="GS25与吃播创作者쯔양合作、2026年7月推出的大碗面。明太鱼块、明太鱼丝和明太鱼浓缩粉加萝卜与大葱熬出清爽汤头，再用青阳辣椒碎提辣。为呼应大胃王形象，面量比普通杯面多约35%。132g、575kcal、钠1,900mg，GS25售价1,950韩元，上市两个月售出30万个以上。",
         ja="GS25が大食いクリエイターの쯔양（ツヤン）と組んで2026年7月に発売した大判カップ。スケトウダラのブロック・ほぐし身・エキスに大根とネギを合わせた澄んだスープに、チョンヤン唐辛子フレークで辛みを足した。大食いのイメージに合わせて麺量は通常カップより約35%増。132g・575kcal・ナトリウム1,900mg、GS25で1,950ウォン。発売2か月で30万個以上。",
         th="ถ้วยใหญ่ที่ GS25 ร่วมกับนักกินสายมุกแป้ง ซือยาง ออกเมื่อกรกฎาคม 2026 ปลาพอลแล็คทั้งก้อน เส้น และผงสกัด ผสมหัวไชเท้ากับต้นหอมให้น้ำซุปใส เติมเกล็ดพริกชองยางให้เผ็ด เนื้อเส้นมากกว่าถ้วยปกติราว 35% 132 กรัม 575 กิโลแคลอรี โซเดียม 1,900 มก. GS25 1,950 วอน ขายได้กว่า 300,000 ชิ้นในสองเดือน",
         vi="Cốc lớn GS25 hợp tác cùng mukbang Tsuyang ra mắt tháng 7/2026. Cá minh thái dạng khối, sợi và bột chiết cùng củ cải, hành lá cho nước dùng trong, thêm vụn ớt cheongyang. Sợi mì nhiều hơn cốc thường khoảng 35%. 132 g, 575 kcal, natri 1.900 mg, GS25 1.950 won. Bán hơn 300.000 cốc trong hai tháng.",
         es="Vaso grande que GS25 lanzó en julio de 2026 con la creadora de mukbang Tsuyang. Bloques de abadejo, abadejo desmenuzado y extracto con rábano y cebolleta dan un caldo limpio, y los copos de chile cheongyang ponen el picante. El fideo pesa un 35% más que un vaso normal. 132 g, 575 kcal, 1.900 mg de sodio; 1.950 wones en GS25. Más de 300.000 en dos meses."),
       points=dict(ko=["북어 블록·북어채로 낸 시원한 해장 국물", "일반 용기면보다 35% 늘린 면 중량", "132g 575kcal·나트륨 1,900mg, GS25 1,950원"],
                   en=["Clean hangover broth from pollack blocks and shreds", "A noodle block 35% heavier than a standard cup", "132 g, 575 kcal, 1,900 mg sodium; ₩1,950 at GS25"]),
       reviews=[("해장러", 4, 3, "북어 국물이 진짜 시원해요. 다음 날 아침에 딱이에요.", "The pollack broth is properly clean — perfect the morning after."),
                ("대식가", 5, 3, "면이 확실히 많아요. 1,950원이면 납득합니다.", "Noticeably more noodles; ₩1,950 is fair."),
                ("국물파", 3, 3, "나트륨 1,900mg이라 국물은 반만 마셔야 해요.", "1,900 mg of sodium, so I stop at half the broth.")]),
  dict(id="baek-kimchi-jjigae-cup", ko="백종원의 김치찌개라면", en="Baek Jong-won's Kimchi Jjigae Ramyun",
       brand_ko="더본코리아", brand_en="TheBorn Korea", cat="soup", formats=["cup"],
       poster="images/baek-kimchi-jjigae-cup.jpg", posterFrom="에누리 제품컷", tone="#B3271E",
       taste=dict(heat=3, salt=4, savor=4, nutty=2, sweet=2, body=4, noodle=4, arom=3),
       price=dict(bag=None, cup=2200), released="2024-04-09",
       desc=dict(
         ko="더본코리아가 CU와 함께 2024년 4월 9일 내놓은 김치찌개 컵라면. 토핑의 62%를 국내산 김치로 채우고 쉽게 퍼지지 않는 굵은 사리면을 썼다. 밥과 곁들이기 좋은 얼큰하고 시원한 국물이 중심이다. 140g 460kcal·나트륨 1,880mg, CU 2,200원. 출시 보름 만에 25만 개가 팔렸다.",
         en="A kimchi-jjigae cup TheBorn Korea launched with CU on 9 April 2024. Domestic kimchi makes up 62% of the topping, and a thick noodle holds up without going soft. The broth is hot and clean, built to go with rice. 140 g, 460 kcal, 1,880 mg sodium; ₩2,200 at CU. 250,000 sold in a fortnight.",
         zh="THE BORN KOREA与CU合作、2024年4月9日推出的泡菜汤杯面。配料62%为韩国产泡菜，使用不易泡软的粗面。香辣爽口的汤头适合配饭。140g、460kcal、钠1,880mg，CU售价2,200韩元，上市半个月售出25万个。",
         ja="ザ・ボンコリアがCUと組んで2024年4月9日に出したキムチチゲ味カップ。具材の62%を国産キムチが占め、のびにくい太麺を使う。ご飯に合う辛く澄んだスープ。140g・460kcal・ナトリウム1,880mg、CUで2,200ウォン。半月で25万個。",
         th="ถ้วยกิมจิชิเกที่เดอะบอนโคเรียออกร่วมกับ CU เมื่อ 9 เมษายน 2024 กิมจิเกาหลีคิดเป็น 62% ของเครื่องเคียง ใช้เส้นหนาที่ไม่เละง่าย น้ำซุปเผ็ดสะอาดกินกับข้าว 140 กรัม 460 กิโลแคลอรี โซเดียม 1,880 มก. CU 2,200 วอน ขายได้ 250,000 ถ้วยในครึ่งเดือน",
         vi="Cốc kimchi jjigae TheBorn Korea ra mắt cùng CU ngày 9/4/2024. Kimchi nội địa chiếm 62% phần topping, sợi mì dày không bị mềm nhũn. Nước dùng cay trong, hợp ăn với cơm. 140 g, 460 kcal, natri 1.880 mg, CU 2.200 won. Bán 250.000 cốc trong nửa tháng.",
         es="Vaso de kimchi jjigae que TheBorn Korea lanzó con CU el 9 de abril de 2024. El kimchi nacional es el 62% de la guarnición y el fideo grueso aguanta sin ablandarse. Caldo picante y limpio, hecho para acompañar arroz. 140 g, 460 kcal, 1.880 mg de sodio; 2.200 wones en CU. 250.000 en quince días."),
       points=dict(ko=["토핑의 62%가 국내산 김치", "쉽게 퍼지지 않는 굵은 사리면", "140g 460kcal·나트륨 1,880mg, CU 2,200원"],
                   en=["Domestic kimchi at 62% of the topping", "A thick noodle that holds its bite", "140 g, 460 kcal, 1,880 mg sodium; ₩2,200 at CU"]),
       reviews=[("김치덕후", 5, 2, "김치가 진짜로 씹혀요. 오모리보다 진한 편이에요.", "You actually chew the kimchi — deeper than Omori."),
                ("혼밥러", 4, 2, "밥 말아 먹으라고 만든 맛이에요. 2,200원 값은 해요.", "Made for pouring over rice, and worth ₩2,200."),
                ("전자레인지러", 4, 2, "2분 30초 돌리면 끝이라 회사 점심에 좋아요.", "Two and a half minutes in the microwave — good office lunch.")]),
  dict(id="odeng-budae-cup", ko="오뎅식당 부대찌개라면", en="Odeng Sikdang Budae Jjigae Ramyun",
       brand_ko="오뚜기", brand_en="Ottogi", cat="soup", formats=["cup"],
       poster="images/odeng-budae-cup.jpg", posterFrom="에누리 제품컷", tone="#C33A2C",
       taste=dict(heat=3, salt=4, savor=4, nutty=2, sweet=2, body=4, noodle=3, arom=3),
       price=dict(bag=None, cup=2000), released=None,
       desc=dict(
         ko="부대찌개 1호점으로 알려진 의정부 오뎅식당과 CU가 손잡고 2023년 12월 내놓은 컵라면(제조 오뚜기). 오뎅식당의 부대찌개를 옮겨 햄·소시지 건더기와 진한 사골 국물을 담았다. 105g 456kcal·나트륨 1,750mg, CU 2,000원. 같은 협업으로 부대찌개 덮밥도 함께 나왔다.",
         en="A cup CU made with Uijeongbu's Odeng Sikdang — the budae-jjigae house known as store number one — in December 2023 (produced by Ottogi). Ham and sausage pieces sit in a deep beef-bone broth. 105 g, 456 kcal, 1,750 mg sodium; ₩2,000 at CU. A budae-jjigae rice bowl came out of the same collaboration.",
         zh="CU与被称为部队锅一号店的议政府오뎅식당合作、2023年12月推出的杯面（不倒翁制造）。还原部队锅风味，加入火腿、香肠配料与浓厚牛骨汤。105g、456kcal、钠1,750mg，CU售价2,000韩元。同系列还推出了部队锅盖饭。",
         ja="部隊チゲ1号店として知られる議政府のオデン食堂とCUが組んで2023年12月に出したカップ麺（オットギ製造）。ハム・ソーセージ具材と濃い牛骨スープ。105g・456kcal・ナトリウム1,750mg、CUで2,000ウォン。同じ企画でプデチゲ丼も出た。",
         th="ถ้วยที่ CU ร่วมกับร้านพูแดชิเกชื่อดังในอึยจองบู โอเด็งชิกดัง ออกเมื่อธันวาคม 2023 (ผลิตโดยออตโตกิ) แฮมและไส้กรอกในน้ำซุปกระดูกวัวเข้มข้น 105 กรัม 456 กิโลแคลอรี โซเดียม 1,750 มก. CU 2,000 วอน มีข้าวหน้าพูแดชิเกออกมาด้วย",
         vi="Cốc CU hợp tác với Odeng Sikdang ở Uijeongbu — quán budae jjigae số 1 — ra tháng 12/2023 (Ottogi sản xuất). Thịt nguội và xúc xích trong nước dùng xương bò đậm. 105 g, 456 kcal, natri 1.750 mg, CU 2.000 won. Cùng đợt có cả cơm budae jjigae.",
         es="Vaso que CU lanzó en diciembre de 2023 con Odeng Sikdang de Uijeongbu, el local de budae jjigae conocido como el número uno (fabricado por Ottogi). Jamón y salchicha en un caldo profundo de hueso de res. 105 g, 456 kcal, 1.750 mg de sodio; 2.000 wones en CU. Del mismo acuerdo salió un bol de arroz."),
       points=dict(ko=["의정부 오뎅식당 부대찌개의 재현", "햄·소시지 건더기와 사골 국물", "105g 456kcal·나트륨 1,750mg, CU 2,000원"],
                   en=["A rebuild of Odeng Sikdang's budae jjigae", "Ham and sausage in beef-bone broth", "105 g, 456 kcal, 1,750 mg sodium; ₩2,000 at CU"]),
       reviews=[("부대찌개러버", 4, 2, "햄 향이 진하고 국물이 얼큰해요. 라면 사리 느낌.", "Strong ham aroma and a spicy broth — tastes like ramyeon sari in budae jjigae."),
                ("편의점단골", 4, 2, "2+1 할 때 사면 가성비 좋아요.", "Good value on a 2+1."),
                ("국물파", 3, 2, "기대만큼 진하지는 않지만 무난해요.", "Not as deep as I hoped, but solid.")]),
  dict(id="seven-daepa-yeol-cup", ko="세븐셀렉트 대파열라면", en="7-Select Daepa Yeol Ramyun",
       brand_ko="세븐일레븐", brand_en="7-Eleven", cat="soup", formats=["cup"],
       poster="images/seven-daepa-yeol-cup.jpg", posterFrom="에누리 제품컷", tone="#D22B1E",
       taste=dict(heat=4, salt=4, savor=4, nutty=2, sweet=1, body=3, noodle=3, arom=4),
       price=dict(bag=None, cup=2000), released="2023-09-04",
       desc=dict(
         ko="세븐일레븐의 자체 브랜드 대파라면에 오뚜기 열라면을 접목해 2023년 9월 4일 내놓은 큰컵. 대파 건더기의 시원함에 열라면의 얼큰함을 얹었고, 스코빌은 열라면 오리지널(4,500SHU)보다 높은 5,000SHU다. 105g 475kcal·나트륨 1,700mg, 세븐일레븐 2,000원(온라인 12개 묶음 1,503원/개).",
         en="7-Eleven grafted Ottogi's Yeol Ramyun onto its own daepa (scallion) cup, released 4 September 2023. The cool scallion garnish meets Yeol's heat, and it runs 5,000 SHU — hotter than the original Yeol Ramyun at 4,500. 105 g, 475 kcal, 1,700 mg sodium; ₩2,000 at 7-Eleven (₩1,503 each in a 12-pack online).",
         zh="7-ELEVEN把不倒翁열라면嫁接到自有大葱面，2023年9月4日推出的大杯。大葱配料的清爽配上열라면的辛辣，辣度5,000SHU，高于原版4,500SHU。105g、475kcal、钠1,700mg，7-ELEVEN售价2,000韩元（线上12个装每个1,503韩元）。",
         ja="セブン-イレブンが自社ブランドのネギラーメンにオットギのヨルラーメンを掛け合わせ、2023年9月4日に発売した大カップ。ネギの清涼感にヨルの辛さ、スコヴィルは本家4,500SHUより高い5,000SHU。105g・475kcal・ナトリウム1,700mg、店頭2,000ウォン（通販12個で1個1,503ウォン）。",
         th="ถ้วยใหญ่ที่เซเว่น-อีเลฟเว่นนำบะหมี่ต้นหอมของตัวเองมาผสมยอลรามยอนของออตโตกิ ออก 4 กันยายน 2023 ความสดชื่นของต้นหอมเจอความเผ็ดของยอลรามยอน ความเผ็ด 5,000SHU สูงกว่าต้นฉบับ 4,500SHU 105 กรัม 475 กิโลแคลอรี โซเดียม 1,700 มก. 2,000 วอน (ออนไลน์ 12 ถ้วย ตกถ้วยละ 1,503 วอน)",
         vi="Cốc lớn 7-Eleven ghép Yeol Ramyun của Ottogi vào dòng mì hành lá của mình, ra ngày 4/9/2023. Vị hành tươi mát gặp độ cay Yeol, 5.000 SHU — cao hơn bản gốc 4.500. 105 g, 475 kcal, natri 1.700 mg, 2.000 won (mua 12 cốc online còn 1.503 won/cốc).",
         es="Vaso grande en el que 7-Eleven injertó el Yeol Ramyun de Ottogi en su fideo de cebolleta, lanzado el 4 de septiembre de 2023. La cebolleta fresca se encuentra con el picante Yeol, a 5.000 SHU frente a 4.500 del original. 105 g, 475 kcal, 1.700 mg de sodio; 2.000 wones (1.503 por vaso en caja de 12 online)."),
       points=dict(ko=["대파 건더기의 시원함 + 열라면의 얼큰함", "스코빌 5,000SHU로 열라면보다 매움", "105g 475kcal·나트륨 1,700mg, 2,000원"],
                   en=["Cool scallion garnish with Yeol's heat", "5,000 SHU — hotter than Yeol Ramyun itself", "105 g, 475 kcal, 1,700 mg sodium; ₩2,000"]),
       reviews=[("매운맛연구소", 4, 2, "열라면보다 확실히 매워요. 대파가 달래줘요.", "Hotter than Yeol for sure, and the scallion calms it."),
                ("해장러", 4, 2, "국물이 칼칼해서 해장에 좋아요.", "A sharp broth — good for a hangover."),
                ("가성비헌터", 3, 2, "2,000원이면 조금 비싼데 2+1 하면 사요.", "₩2,000 is a bit much; I buy on 2+1.")]),
  dict(id="nobrand-geonmyeon-original", ko="노브랜드 라면한그릇 건면 오리지널맛", en="No Brand Ramyun Hangreut Dried Noodle Original",
       brand_ko="이마트 노브랜드", brand_en="E-mart No Brand", cat="soup", formats=["bag"],
       poster="images/nobrand-geonmyeon-original.jpg", posterFrom="에누리 제품컷", tone="#1F1F1F",
       taste=dict(heat=2, salt=4, savor=3, nutty=2, sweet=1, body=3, noodle=3, arom=2),
       price=dict(bag=708, cup=None), released="2024-12",
       desc=dict(
         ko="이마트 PB 노브랜드의 건면 라면한그릇 오리지널맛. 기름에 튀기지 않은 건면이라 국물이 담백하고 94g 340kcal로 가볍다. 4개입 2,830원(봉당 708원)에 판다. 같은 라인의 해물맛·짜장한그릇과 함께 노브랜드 건면 3종을 이룬다.",
         en="E-mart's No Brand dried-noodle original: an air-dried, unfried noodle keeps the broth clean, and at 94 g and 340 kcal it stays light. Sold as a four-pack for ₩2,830 (₩708 each), alongside the seafood and jjajang versions of the same line.",
         zh="易买得自有品牌 No Brand 的干面一碗原味。非油炸干面让汤头清爽，94g、340kcal，负担轻。4包2,830韩元（每包708韩元）。同系列还有海鲜味与炸酱一碗。",
         ja="イーマートPB「No Brand」の乾麺ラーメン一杯、オリジナル味。揚げていない乾麺でスープは淡麗、94g・340kcalで軽い。4袋2,830ウォン（1袋708ウォン）。同ラインに海鮮味とジャジャンもある。",
         th="เส้นแห้งหนึ่งถ้วยของโนแบรนด์ (อีมาร์ท) รสออริจินัล ไม่ทอดจึงน้ำซุปใส 94 กรัม 340 กิโลแคลอรี เบา 4 ซอง 2,830 วอน (ซองละ 708 วอน) มีรสซีฟู้ดและจาจังในไลน์เดียวกัน",
         vi="Mì sợi khô No Brand của E-mart vị nguyên bản. Sợi không chiên giữ nước dùng thanh, 94 g và 340 kcal nên nhẹ. Bán 4 gói 2.830 won (708 won/gói), cùng dòng với vị hải sản và jjajang.",
         es="Fideo seco No Brand de E-mart, sabor original. Al no ser frito el caldo queda limpio, y con 94 g y 340 kcal es ligero. Se vende en packs de cuatro por 2.830 wones (708 cada uno), junto a las versiones de marisco y jjajang."),
       points=dict(ko=["기름에 튀기지 않은 건면", "94g 340kcal의 가벼운 한 봉지", "4개입 2,830원(봉당 708원)"],
                   en=["An air-dried, unfried noodle", "Light at 94 g and 340 kcal", "₩2,830 for four (₩708 each)"]),
       reviews=[("다이어터", 4, 1, "340kcal라 야식으로 부담 없어요. 국물도 깔끔해요.", "340 kcal makes it an easy late-night bowl, and the broth is clean."),
                ("가성비파", 4, 1, "봉당 708원이면 건면 중엔 싼 편이에요.", "₩708 a pack is cheap for a dried noodle."),
                ("건면러", 3, 1, "건더기가 거의 없어서 계란은 꼭 넣어야 해요.", "Barely any garnish — add an egg.")]),
  dict(id="ichunsam-jjajang", ko="심플러스 이춘삼 짜장라면", en="Simplus Ichunsam Jjajang Ramyun",
       brand_ko="홈플러스", brand_en="Homeplus", cat="jjajang", formats=["bag"],
       poster="images/ichunsam-jjajang.jpg", posterFrom="홈플러스 제품컷", tone="#2E7D32",
       taste=dict(heat=1, salt=4, savor=4, nutty=3, sweet=3, body=4, noodle=3, arom=3),
       price=dict(bag=575, cup=None), released="2022-12-29",
       desc=dict(
         ko="'이것이 리얼 춘장 39.6%'의 앞 글자를 딴 홈플러스 PB 짜장라면(제조 삼양식품). 과립이 아닌 액상 춘장 스프를 써서 뭉치지 않고 진한 맛이 남는다. 128g 510kcal·나트륨 1,290mg, 4입 2,300원(봉당 575원). 2022년 12월 출시 뒤 누적 1,500만 봉이 팔린 홈플러스 대표 PB다.",
         en="Homeplus's own jjajang (made by Samyang), named for 'this is real chunjang, 39.6%'. A liquid chunjang sauce rather than granules means no clumping and a deeper finish. 128 g, 510 kcal, 1,290 mg sodium; four for ₩2,300 (₩575 each). Launched December 2022, it has passed 15 million packs.",
         zh="取“真正春酱39.6%”首字母命名的易买得自有品牌炸酱面（三养食品制造）。使用液态春酱而非颗粒，不结块、味道浓。128g、510kcal、钠1,290mg，4包2,300韩元（每包575韩元）。2022年12月上市后累计售出1,500万包。",
         ja="「これが本物のチュンジャン39.6%」の頭文字を取ったホームプラスPBのジャジャン麺（サムヤン食品製造）。顆粒ではなく液体チュンジャンソースで、だまにならず濃い味が残る。128g・510kcal・ナトリウム1,290mg、4袋2,300ウォン（1袋575ウォン）。2022年12月発売、累計1,500万袋。",
         th="จาจังของโฮมพลัส (ผลิตโดยซัมยาง) ชื่อย่อจาก “ชุนจังแท้ 39.6%” ใช้ซอสชุนจังเหลวไม่เป็นก้อน รสเข้ม 128 กรัม 510 กิโลแคลอรี โซเดียม 1,290 มก. 4 ซอง 2,300 วอน (ซองละ 575 วอน) ออกธันวาคม 2022 ขายได้ 15 ล้านซอง",
         vi="Mì jjajang nhãn riêng Homeplus (Samyang sản xuất), tên viết tắt của “chunjang thật 39,6%”. Sốt chunjang lỏng không vón, vị đậm. 128 g, 510 kcal, natri 1.290 mg, 4 gói 2.300 won (575 won/gói). Ra tháng 12/2022, đã bán 15 triệu gói.",
         es="Jjajang de marca propia de Homeplus (fabricado por Samyang), llamado así por «chunjang real, 39,6%». La salsa líquida no se apelmaza y deja un sabor profundo. 128 g, 510 kcal, 1.290 mg de sodio; cuatro por 2.300 wones (575 cada uno). Desde diciembre de 2022 lleva 15 millones de packs."),
       points=dict(ko=["액상 춘장 39.6%로 뭉치지 않는 소스", "128g 510kcal·나트륨 1,290mg", "4입 2,300원(봉당 575원), 누적 1,500만 봉"],
                   en=["39.6% liquid chunjang that never clumps", "128 g, 510 kcal, 1,290 mg sodium", "₩2,300 for four (₩575 each); 15 million packs sold"]),
       reviews=[("가성비파", 5, 1, "봉당 575원인데 춘장 맛이 진해요. 최고의 가성비.", "₩575 a pack with real chunjang depth — best value around."),
                ("짜장러", 4, 1, "건더기 스프가 없는 게 아쉽지만 소스는 훌륭해요.", "No garnish pack, but the sauce is excellent."),
                ("자취요리사", 4, 1, "양파 넣고 볶으면 집에서도 간짜장 느낌이에요.", "Fry onion in and it feels like gan-jjajang at home.")]),
  dict(id="ihaebong-jjamppong", ko="심플러스 이해봉 짬뽕라면", en="Simplus Ihaebong Jjamppong Ramyun",
       brand_ko="홈플러스", brand_en="Homeplus", cat="soup", formats=["bag"],
       poster="images/ihaebong-jjamppong.jpg", posterFrom="홈플러스 제품컷", tone="#C62828",
       taste=dict(heat=3, salt=4, savor=5, nutty=2, sweet=2, body=4, noodle=3, arom=4),
       price=dict(bag=700, cup=None), released="2023-09",
       desc=dict(
         ko="'이것이 리얼 해물 짬뽕'의 앞 글자를 딴 홈플러스 PB 짬뽕라면(제조 삼양식품). 오징어·새우·홍합·미역·가다랑어·바지락 6가지 해물에 불맛을 더했다. 114g 485kcal·나트륨 1,740mg, 4입 2,800원(봉당 700원). 2023년 9월 출시 뒤 누적 400만 봉이 팔렸다.",
         en="Homeplus's own jjamppong (made by Samyang), short for 'this is real seafood jjamppong'. Six seafoods — squid, shrimp, mussel, seaweed, bonito, clam — plus a wok char. 114 g, 485 kcal, 1,740 mg sodium; four for ₩2,800 (₩700 each). Launched September 2023, past four million packs.",
         zh="取“真正海鲜炒码面”首字母的易买得自有品牌（三养食品制造）。鱿鱼、虾、贻贝、海带、鲣鱼、蛤蜊六种海鲜加锅气。114g、485kcal、钠1,740mg，4包2,800韩元（每包700韩元）。2023年9月上市后累计售出400万包。",
         ja="「これが本物の海鮮チャンポン」の頭文字を取ったホームプラスPB（サムヤン食品製造）。イカ・エビ・ムール貝・ワカメ・カツオ・アサリの6種に中華鍋の香ばしさ。114g・485kcal・ナトリウム1,740mg、4袋2,800ウォン（1袋700ウォン）。2023年9月発売、累計400万袋。",
         th="จัมปงของโฮมพลัส (ผลิตโดยซัมยาง) ย่อจาก “จัมปงซีฟู้ดแท้” ปลาหมึก กุ้ง หอยแมลงภู่ สาหร่าย คัตสึโอะ หอยลาย รวมหกอย่างพร้อมกลิ่นกระทะ 114 กรัม 485 กิโลแคลอรี โซเดียม 1,740 มก. 4 ซอง 2,800 วอน (ซองละ 700 วอน) ออกกันยายน 2023 ขายได้ 4 ล้านซอง",
         vi="Mì jjamppong nhãn riêng Homeplus (Samyang sản xuất), viết tắt của “jjamppong hải sản thật”. Sáu loại hải sản — mực, tôm, trai, rong biển, cá bào, nghêu — thêm mùi chảo nóng. 114 g, 485 kcal, natri 1.740 mg, 4 gói 2.800 won (700 won/gói). Ra 9/2023, đã bán 4 triệu gói.",
         es="Jjamppong de marca propia de Homeplus (fabricado por Samyang), abreviatura de «jjamppong de marisco real». Seis mariscos — calamar, gamba, mejillón, alga, bonito y almeja — con un toque de wok. 114 g, 485 kcal, 1.740 mg de sodio; cuatro por 2.800 wones (700 cada uno). Desde septiembre de 2023 lleva cuatro millones de packs."),
       points=dict(ko=["6가지 해물에 불맛을 더한 국물", "114g 485kcal·나트륨 1,740mg", "4입 2,800원(봉당 700원), 누적 400만 봉"],
                   en=["Six seafoods with a wok char", "114 g, 485 kcal, 1,740 mg sodium", "₩2,800 for four (₩700 each); four million packs"]),
       reviews=[("짬뽕러버", 5, 2, "봉당 700원인데 해물 향이 진해요. 불맛도 살아 있어요.", "₩700 a pack and the seafood is deep, with real wok char."),
                ("중식덕후", 4, 2, "너구리보다 진하고 얼큰해요. 국물이 좋아요.", "Deeper and hotter than Neoguri — the broth wins."),
                ("국물파", 4, 2, "나트륨 1,740mg이라 국물은 조금 남겨요.", "1,740 mg of sodium, so I leave some broth.")]),
  dict(id="ijinguk-sogogi", ko="심플러스 이진국 소고기라면", en="Simplus Ijinguk Beef Ramyun",
       brand_ko="홈플러스", brand_en="Homeplus", cat="soup", formats=["bag"],
       poster="images/ijinguk-sogogi.jpg", posterFrom="홈플러스 보도사진", tone="#8D6E3A",
       taste=dict(heat=1, salt=4, savor=4, nutty=2, sweet=1, body=4, noodle=3, arom=2),
       price=dict(bag=500, cup=None), released="2025-07-24",
       desc=dict(
         ko="'이것이 리얼 진한 소고기 국물 라면'의 앞 글자를 딴 홈플러스 PB 3탄(제조 팔도). 소고기맛 분말에 소고기장국 분말과 엑기스 분말을 더해 진하고 부드러운 국물을 냈고, 면발에 감자 전분을 넣어 쫄깃하게 만들었다. 115g 475kcal·나트륨 1,770mg, 4입 2,000원(봉당 500원). 2025년 7월 24일 출시.",
         en="The third Homeplus own-brand ramyun (made by Paldo), short for 'this is real deep beef broth'. Beef seasoning is backed with beef-and-soy broth powder and extract for a deep, soft broth, and potato starch in the dough adds chew. 115 g, 475 kcal, 1,770 mg sodium; four for ₩2,000 (₩500 each). Launched 24 July 2025.",
         zh="取“这是真正浓郁的牛肉汤面”首字母的易买得自有品牌第三弹（八道制造）。牛肉调味粉加牛肉清汤粉与浓缩汁，汤头浓郁柔和，面团加土豆淀粉更弹。115g、475kcal、钠1,770mg，4包2,000韩元（每包500韩元）。2025年7月24日上市。",
         ja="「これが本物の濃厚牛肉スープ麺」の頭文字を取ったホームプラスPB第3弾（パルド製造）。牛肉調味に牛肉だし粉とエキスを加えた濃厚でやさしいスープ、生地にじゃがいも澱粉で弾力。115g・475kcal・ナトリウム1,770mg、4袋2,000ウォン（1袋500ウォン）。2025年7月24日発売。",
         th="รามยอนแบรนด์โฮมพลัสตัวที่สาม (ผลิตโดยพัลโด) ย่อจาก “ซุปเนื้อวัวเข้มข้นแท้” ผงปรุงรสเนื้อเสริมด้วยผงซุปและสารสกัดเนื้อให้รสกลมกล่อม แป้งมันฝรั่งในเส้นเพิ่มความหนึบ 115 กรัม 475 กิโลแคลอรี โซเดียม 1,770 มก. 4 ซอง 2,000 วอน (ซองละ 500 วอน) ออก 24 กรกฎาคม 2025",
         vi="Ramyun nhãn riêng thứ ba của Homeplus (Paldo sản xuất), viết tắt của “nước dùng bò đậm thật”. Bột nêm bò thêm bột nước dùng và chiết xuất bò cho vị sâu mà mềm, bột khoai tây trong sợi mì tạo độ dai. 115 g, 475 kcal, natri 1.770 mg, 4 gói 2.000 won (500 won/gói). Ra 24/7/2025.",
         es="El tercer ramyun de marca propia de Homeplus (fabricado por Paldo), abreviatura de «caldo de res profundo de verdad». Al condimento de res se suman caldo en polvo y extracto para un sabor profundo y suave, y el almidón de patata da elasticidad. 115 g, 475 kcal, 1.770 mg de sodio; cuatro por 2.000 wones (500 cada uno). Lanzado el 24 de julio de 2025."),
       points=dict(ko=["소고기장국 분말·엑기스로 낸 진한 국물", "감자 전분을 넣은 쫄깃한 면", "115g 475kcal·나트륨 1,770mg, 봉당 500원"],
                   en=["Deep broth from beef-and-soy powder and extract", "Potato starch for a springier noodle", "115 g, 475 kcal, 1,770 mg sodium; ₩500 a pack"]),
       reviews=[("국물파", 5, 2, "500원인데 국물이 진해요. 소고기장국 느낌이 나요.", "₩500 and the broth is deep — tastes of beef-and-soy soup."),
                ("가성비헌터", 5, 2, "봉당 500원은 충격이에요. 계란 넣으면 완벽.", "₩500 a pack is shocking. An egg makes it perfect."),
                ("매운맛연구소", 3, 2, "맵지 않아서 심심해요. 후추를 뿌려야 해요.", "No heat, so it feels plain — add pepper.")]),
  dict(id="emart24-minsaeng-ramen", ko="민생라면", en="Minsaeng Ramyun",
       brand_ko="이마트24", brand_en="Emart24", cat="soup", formats=["bag"],
       poster=None, posterFrom=None, tone="#2C7A4B",
       taste=dict(heat=2, salt=4, savor=3, nutty=2, sweet=1, body=3, noodle=2, arom=2),
       price=dict(bag=390, cup=None), released="2018-10-26",
       desc=dict(
         ko="이마트24가 2018년 10월 26일 내놓은 자체 브랜드 봉지라면(제조 팔도). 2019년 2월 550원에서 390원으로 내려 국내 정상가 기준 최저가 봉지라면이 됐고, 5입 1,950원에 연중 판다. 얼큰한 쇠고기 국물에 미역 건더기가 들어간 단순한 구성으로, 115g 480kcal·나트륨 1,800mg이다.",
         en="Emart24's own-brand bag ramyun, launched 26 October 2018 (made by Paldo). Cut from ₩550 to ₩390 in February 2019, it became the cheapest bag ramyun at list price in Korea and sells year-round at ₩1,950 for five. A simple build: spicy beef broth with dried seaweed, 115 g, 480 kcal, 1,800 mg sodium.",
         zh="易买得24于2018年10月26日推出的自有品牌袋面（八道制造）。2019年2月由550韩元降至390韩元，成为韩国标价最低的袋面，5包1,950韩元常年销售。香辣牛肉汤加海带，构成简单，115g、480kcal、钠1,800mg。",
         ja="イーマート24が2018年10月26日に出したPB袋麺（パルド製造）。2019年2月に550ウォンから390ウォンへ下げ、定価ベースで韓最安の袋麺に。5袋1,950ウォンで通年販売。辛い牛肉スープにワカメだけのシンプル構成、115g・480kcal・ナトリウム1,800mg。",
         th="บะหมี่ซองแบรนด์อีมาร์ท24 ออก 26 ตุลาคม 2018 (ผลิตโดยพัลโด) ลดจาก 550 เป็น 390 วอนในกุมภาพันธ์ 2019 กลายเป็นบะหมี่ซองราคาถูกที่สุดในเกาหลี ขาย 5 ซอง 1,950 วอนตลอดปี น้ำซุปเนื้อเผ็ดใส่สาหร่าย 115 กรัม 480 กิโลแคลอรี โซเดียม 1,800 มก.",
         vi="Mì gói nhãn riêng của Emart24, ra ngày 26/10/2018 (Paldo sản xuất). Giảm từ 550 xuống 390 won tháng 2/2019, thành mì gói rẻ nhất Hàn Quốc theo giá niêm yết, bán 5 gói 1.950 won quanh năm. Nước dùng bò cay với rong biển, 115 g, 480 kcal, natri 1.800 mg.",
         es="Mì gói de marca propia de Emart24, lanzado el 26 de octubre de 2018 (fabricado por Paldo). Bajó de 550 a 390 wones en febrero de 2019 y pasó a ser el más barato de Corea a precio de lista; se vende todo el año a 1.950 wones los cinco. Caldo de res picante con alga, 115 g, 480 kcal, 1.800 mg de sodio."),
       points=dict(ko=["국내 정상가 최저가 봉지라면 390원", "5입 1,950원 연중 상시 판매", "115g 480kcal·나트륨 1,800mg"],
                   en=["The cheapest list-price bag ramyun at ₩390", "₩1,950 for five, sold year-round", "115 g, 480 kcal, 1,800 mg sodium"]),
       reviews=[("가성비헌터", 5, 1, "390원인데 맛이 안성탕면 계열이에요. 이 가격이면 최고.", "₩390 and it tastes like Ansungtangmyun — unbeatable at this price."),
                ("자취요리사", 4, 1, "스프 하나뿐이라 계란·파는 필수예요.", "Only one soup pack, so egg and scallion are a must."),
                ("라면연구소", 3, 1, "면이 얇아서 금방 불어요. 끓자마자 먹어야 해요.", "The noodle is thin and softens fast — eat it straight away.")]),
]

NAMES = {
  "harim-tsuyang-ginaesik": ("Tsuyang 机内餐拉面", "ツヤン 機内食ラーメン", "ซือยาง บะหมี่机上", "Tsuyang mì máy bay", "Tsuyang ramyun de a bordo"),
  "baek-kimchi-jjigae-cup": ("白种元 泡菜汤拉面", "ペク・ジョンウォン キムチチゲ麺", "แพ็กจงวอน กิมจิชิเก", "Baek Jong-won kimchi jjigae", "Baek Jong-won kimchi jjigae"),
  "odeng-budae-cup": ("鱼饼食堂 部队锅拉面", "オデン食堂 プデチゲ麺", "โอเด็งชิกดัง พูแดชิเก", "Odeng Sikdang budae jjigae", "Odeng Sikdang budae jjigae"),
  "seven-daepa-yeol-cup": ("7-Select 大葱热拉面", "セブンセレクト ネギヨルラーメン", "เซเว่นซีเลกต์ ต้นหอมยอลรามยอน", "7-Select hành lá Yeol", "7-Select cebolleta Yeol"),
  "nobrand-geonmyeon-original": ("No Brand 一碗面 干面原味", "ノーブランド 一杯麺 乾麺オリジナル", "โนแบรนด์ หนึ่งถ้วย เส้นแห้งออริจินัล", "No Brand mì khô nguyên bản", "No Brand fideo seco original"),
  "ichunsam-jjajang": ("Simplus 李春三 炸酱面", "シンプラス イチュンサム ジャジャン麺", "ซิมพลัส อีชุนซัม จาจัง", "Simplus Ichunsam jjajang", "Simplus Ichunsam jjajang"),
  "ihaebong-jjamppong": ("Simplus 李海峰 炒码面", "シンプラス イヘボン チャンポン", "ซิมพลัส อีแฮบง จัมปง", "Simplus Ihaebong jjamppong", "Simplus Ihaebong jjamppong"),
  "ijinguk-sogogi": ("Simplus 李真国 牛肉面", "シンプラス イジングク 牛肉麺", "ซิมพลัส อีจินกุก เนื้อวัว", "Simplus Ijinguk mì bò", "Simplus Ijinguk fideo de res"),
  "emart24-minsaeng-ramen": ("民生拉面", "民生ラーメン", "มินแซงรามยอน", "Minsaeng ramyun", "Minsaeng ramyun"),
}


def js_item(it):
    poster = ('    posterUrl:%s,\n    posterFrom:%s,\n' % (json.dumps(it["poster"], ensure_ascii=False), json.dumps(it["posterFrom"], ensure_ascii=False))) if it["poster"] else ""
    if it["posterFrom"] and "보도" in it["posterFrom"]:
        poster = poster.replace("posterFrom:%s" % json.dumps(it["posterFrom"], ensure_ascii=False),
                                "posterFrom:%s, posterFit:\"contain\"" % json.dumps(it["posterFrom"], ensure_ascii=False))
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
    rel = "    releasedAt:%s,\n" % json.dumps(it["released"]) if it["released"] else ""
    return ('  {\n    id:%s, name:{ko:%s,en:%s}, brand:{ko:%s,en:%s},\n'
            '    cat:%s, formats:[%s],\n%s%s'
            '    tone:%s,\n    taste:%s,\n    price:%s,\n%s%s%s  },\n') % (
        json.dumps(it["id"]), json.dumps(it["ko"], ensure_ascii=False), json.dumps(it["en"], ensure_ascii=False),
        json.dumps(it["brand_ko"], ensure_ascii=False), json.dumps(it["brand_en"], ensure_ascii=False),
        json.dumps(it["cat"]), ", ".join(json.dumps(f) for f in it["formats"]), poster, rel,
        json.dumps(it["tone"]), taste, price, desc, pts, rev)


def seed_item(it, sort_no):
    def q(s): return "$rm$%s$rm$" % s
    taste = "{" + ", ".join('"%s": %d' % (k, it["taste"][k]) for k in ["heat","salt","savor","nutty","sweet","body","noodle","arom"]) + "}"
    price = '{"bag": %s, "cup": %s}' % (json.dumps(it["price"]["bag"]), json.dumps(it["price"]["cup"]))
    pts = json.dumps({"ko": it["points"]["ko"], "en": it["points"]["en"]}, ensure_ascii=False)
    revs = [{"u":u,"s":s,"sp":sp,"t":{"ko":ko,"en":en}} for u,s,sp,ko,en in it["reviews"]]
    rel = q(it["released"]) if it["released"] else "null"
    poster = q(it["poster"]) if it["poster"] else q("")
    pfrom = q(it["posterFrom"] or "")
    pfit = "'contain'" if (it["posterFrom"] and ("보도" in it["posterFrom"])) else "null"
    return ("insert into public.ramen_items (id,name_ko,name_en,brand_ko,brand_en,cat,formats,poster_url,poster_from,poster_fit,tone,taste,price,desc_ko,desc_en,points,reviews_seed,released_at,source,sort_no) values ("
            "%s, %s, %s, %s, %s, %s, '{%s}', %s, %s, %s, %s, %s::jsonb, %s::jsonb, %s, %s, %s::jsonb, %s::jsonb, %s, 'seed', %d)\n  on conflict (id) do nothing;") % (
        q(it["id"]), q(it["ko"]), q(it["en"]), q(it["brand_ko"]), q(it["brand_en"]), q(it["cat"]),
        ",".join(it["formats"]), poster, pfrom, pfit,
        q(it["tone"]), q(taste), q(price), q(it["desc"]["ko"]), q(it["desc"]["en"]), q(pts),
        q(json.dumps(revs, ensure_ascii=False)), rel, sort_no)


def main():
    app = io.open(WEB + "/app.js", encoding="utf-8").read()
    j = app.index("\n];", app.index("const RAMEN = ["))
    block = "".join(js_item(it) for it in ITEMS)
    app = app[:j+1] + block + app[j+1:]
    io.open(WEB + "/app.js", "w", encoding="utf-8").write(app)

    i18n = io.open(WEB + "/i18n.js", encoding="utf-8").read()
    add = []
    for k, v in NAMES.items():
        add.append('    "%s":{zh:"%s", ja:"%s", th:"%s", vi:"%s", es:"%s"}' % (k, v[0], v[1], v[2], v[3], v[4]))
    anchor = "\n  },\n  brands: {"
    at = i18n.index(anchor)
    i18n = i18n[:at] + ",\n" + ",\n".join(add) + i18n[at:]
    i18n = i18n.replace('    "삼립": {zh:"三立", ja:"サムリプ", th:"ซัมลิป", vi:"SAMLIP", es:"SAMLIP"}',
                        '    "삼립": {zh:"三立", ja:"サムリプ", th:"ซัมลิป", vi:"SAMLIP", es:"SAMLIP"},\n'
                        '    "홈플러스": {zh:"Homeplus", ja:"ホームプラス", th:"โฮมพลัส", vi:"Homeplus", es:"Homeplus"}')
    io.open(WEB + "/i18n.js", "w", encoding="utf-8").write(i18n)

    seed = io.open(WEB + "/supabase/seed.sql", encoding="utf-8").read()
    inserts = "\n".join(seed_item(it, 386 + i) for i, it in enumerate(ITEMS))
    at = seed.index("\ncommit;")
    seed = seed[:at] + "\n" + inserts + seed[at:]
    seed = seed.replace("기본 385종 시드 (v28: 신규 11종 추가)", "기본 394종 시드 (v29: 신규 9종 추가, 하림 간장비빔면 138g·1,450원 보강)")
    io.open(WEB + "/supabase/seed.sql", "w", encoding="utf-8").write(seed)
    print("done", len(ITEMS))


main()
