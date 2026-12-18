# -*- coding: utf-8 -*-
"""v33 신규 10종을 app.js / i18n.js / supabase/seed.sql 에 동시에 넣는다.
값은 2026-12-18 확인분(제조사·판매처 고시, 식약처 식품영양성분DB, 편의점·마트 판매가)만 쓴다.
확인되지 않은 값은 설명에서 빼 NUTRI/가격에서 비운다.
"""
import io, json

WEB = "."

ITEMS = [
  dict(id="busan-dwae-guk-cup", ko="부산 돼국컵라면", en="Busan Dwaeguk Cup Ramen",
       brand_ko="테이스티키친", brand_en="Tasty Kitchen", cat="soup", formats=["cup"],
       poster="images/busan-dwae-guk-cup.jpg", posterFrom="매일식품 공식몰 제품컷", tone="#2E7D5B",
       taste=dict(heat=3, salt=5, savor=5, nutty=3, sweet=1, body=4, noodle=3, arom=3),
       price=dict(bag=None, cup=2000), released="2026-03-27",
       desc=dict(
         ko="부산 향토 브랜드 테이스티키친이 매일식품과 함께 만든 돼지국밥 컵라면. 2026년 3월 27일 이마트24에서 먼저 나와 GS25로 넓혔다. 돈골·우골 육수에 생새우젓 분말과 불맛 양념, 볶음 들깨가루를 넣어 뽀얗고 구수한 부산 돼지국밥 국물을 냈다. 95g 430kcal·나트륨 1,480mg. 편의점 2,000원.",
         en="A pork-soup cup ramen from Busan local brand Tasty Kitchen, developed with Maeil Foods. It launched at Emart24 on 27 March 2026 and then expanded to GS25. Pork-bone and beef-bone broth is seasoned with raw salted-shrimp powder, a roasted-spice mix and ground roasted perilla to build a milky, savoury Busan dwaeji-gukbap broth. 95 g, 430 kcal, 1,480 mg sodium. ₩2,000 at convenience stores.",
         zh="釜山本地品牌Tasty Kitchen与每日食品合作推出的猪肉汤饭杯面。2026年3月27日先在易买得24上市，随后扩大到GS25。猪骨与牛骨汤底加入生虾酱粉、火味调味料和炒紫苏粉，做出乳白香浓的釜山猪肉汤饭汤头。95g、430kcal、钠1,480mg。便利店2,000韩元。",
         ja="釜山のご当地ブランドTasty Kitchenがメイル食品と作ったテジクッパのカップ麺。2026年3月27日にイーマート24で先行発売され、GS25にも広がった。豚骨・牛骨スープに生アミエビ塩辛パウダー、香ばしい調味料、炒りエゴマ粉を加え、白くまろやかな釜山のテジクッパ風スープに仕上げた。95g・430kcal・ナトリウム1,480mg。コンビニ2,000ウォン。",
         th="บะหมี่ถ้วยรสซุปหมูแบบปูซาน จากแบรนด์ท้องถิ่น Tasty Kitchen ที่ร่วมพัฒนากับ Maeil Foods เปิดตัวที่ Emart24 วันที่ 27 มีนาคม 2026 แล้วขยายไป GS25 น้ำซุปกระดูกหมูและกระดูกวัวปรุงด้วยผงกะปิสด เครื่องปรุงกลิ่นย่าง และงาคั่วบด ให้รสซุปหมูขาวขุ่นแบบปูซาน 95 กรัม 430 กิโลแคลอรี โซเดียม 1,480 มก. ร้านสะดวกซื้อ 2,000 วอน",
         vi="Mì cốc nước dùng thịt heo kiểu Busan, do thương hiệu địa phương Tasty Kitchen hợp tác với Maeil Foods. Ra mắt tại Emart24 ngày 27/3/2026 rồi mở sang GS25. Nước dùng xương heo và xương bò nêm bột mắm tôm sống, gia vị rang và bột vừng rang xay, cho vị nước dùng thịt heo trắng đục đậm đà kiểu Busan. 95 g, 430 kcal, natri 1.480 mg. 2.000 won tại cửa hàng tiện lợi.",
         es="Fideo en vaso de sopa de cerdo de la marca local de Busan Tasty Kitchen, desarrollado con Maeil Foods. Se lanzó en Emart24 el 27 de marzo de 2026 y luego pasó a GS25. El caldo de hueso de cerdo y de res se sazona con polvo de camarón salado, mezcla especiada tostada y sésamo tostado molido, logrando un caldo blanquecino y sabroso al estilo dwaeji-gukbap de Busan. 95 g, 430 kcal, 1.480 mg de sodio. 2.000 wones en tiendas de conveniencia."),
       points=dict(ko=["부산 돼지국밥을 옮긴 돈골·우골 육수와 새우젓 향", "볶음 들깨가루가 잡내를 잡고 국물을 진하게", "95g 430kcal·나트륨 1,480mg, 2,000원"],
                   en=["Pork- and beef-bone broth with salted-shrimp aroma", "Roasted perilla powder deepens the broth", "95 g, 430 kcal, 1,480 mg sodium; ₩2,000"]),
       reviews=[("해장러", 4, 3, "국물이 진짜 돼지국밥 같아요. 새우젓 향이 살짝 돌아요.", "The broth really tastes like pork soup — a little salted-shrimp lift."),
                ("부산토박이", 5, 3, "고향 생각 나네요. 들깨가루가 포인트예요.", "Tastes like home; the perilla powder is the touch."),
                ("편의점탐험", 3, 3, "2,000원 치고는 건더기가 아쉬워요. 국물은 좋아요.", "Toppings are thin for ₩2,000, but the broth is good.")]),
  dict(id="gs25-yongsa-ramyeon", ko="용사라면", en="Yongsa Ramyeon",
       brand_ko="GS25", brand_en="GS25", cat="soup", formats=["cup"],
       poster="images/gs25-yongsa-ramyeon.jpg", posterFrom="넥슨 메이플스토리 이벤트컷", tone="#C8102F",
       taste=dict(heat=5, salt=5, savor=4, nutty=2, sweet=1, body=4, noodle=3, arom=4),
       price=dict(bag=None, cup=1800), released="2025-10-29",
       desc=dict(
         ko="GS25가 넥슨 '메이플스토리'와 손잡고 팔도가 만든 콜라보 컵라면. 2025년 10월 29일 출시 당시 최대 스코빌 지수 23,000SHU로 국내 최고 수준의 매운맛을 내세웠다. 쇠고기 육수 기본 스프에 별첨 매운맛 스프를 레어·에픽·유니크·레전드리 네 단계로 조절하고, 캐릭터가 새겨진 버섯 모양 어묵이 들어간다. 110g 465kcal·나트륨 1,890mg. 1,800원.",
         en="A collaboration cup between GS25, Nexon's MapleStory and Paldo. At its 29 October 2025 launch it pushed up to 23,000 SHU with a separate hot-sauce sachet, the hottest level in Korea at the time. Add that sachet in four MapleStory-inspired grades — Rare, Epic, Unique and Legendary — to beef-broth instant noodles with mushroom-shaped fish cakes stamped with characters. 110 g, 465 kcal, 1,890 mg sodium. ₩1,800.",
         zh="GS25与Nexon《冒险岛》合作、由八道制造的联名杯面。2025年10月29日上市时以最高23,000SHU的斯科维尔指数主打韩国最高辣度。牛肉汤底粉末配上单独的热辣酱包，可按稀有、史诗、唯一、传说四个等级调节辣度，里面还有印着角色的蘑菇形鱼糕。110g、465kcal、钠1,890mg。1,800韩元。",
         ja="GS25がネクソン『メイプルストーリー』と組み、パルドが作ったコラボカップ麺。2025年10月29日の発売時、別添の辛味ソースを全部入れると最大スコヴィル23,000SHUという当時の国内最高レベルを売りにした。牛骨スープの基本スープに、レア・エピック・ユニーク・レジェンドリの4段階で辛さを調整できる別添ソースが付き、キャラクター入りのきのこ形かまぼこが入る。110g・465kcal・ナトリウム1,890mg。1,800ウォン。",
         th="คัพบะหมี่คอลแลบของ GS25 กับ Nexon เกม MapleStory ผลิตโดยพัลโด เปิดตัว 29 ตุลาคม 2025 โดยชูความเผ็ดสูงสุดถึง 23,000 SHU เมื่อใส่ซองพริกพิเศษที่แถมมา ซึ่งเป็นระดับสูงสุดในเกาหลีขณะนั้น ปรับความเผ็ดได้ 4 ระดับตามเกรดในเกม Rare Epic Unique Legendary ในน้ำซุปเนื้อวัว พร้อมลูกชิ้นปลารูปเห็ดสลักตัวละคร 110 กรัม 465 กิโลแคลอรี โซเดียม 1,890 มก. 1,800 วอน",
         vi="Cốc mì hợp tác giữa GS25, Nexon (MapleStory) và Paldo sản xuất. Khi ra mắt ngày 29/10/2025, với gói sốt cay kèm riêng, độ cay lên tới 23.000 SHU — mức cao nhất Hàn Quốc lúc bấy giờ. Có thể chỉnh 4 mức cay theo cấp độ Rare, Epic, Unique, Legendary; nước dùng thịt bò kèm chả cá hình nấm in hình nhân vật. 110 g, 465 kcal, natri 1.890 mg. 1.800 won.",
         es="Vaso colaborativo entre GS25, Nexon (MapleStory) y Paldo. En su lanzamiento del 29 de octubre de 2025 llegaba a 23.000 SHU con su sobre extra de picante, el nivel más alto de Corea en ese momento. El sobre se añade en cuatro grados —Rare, Epic, Unique y Legendary— a un caldo de res con palitos de pescado en forma de seta grabados con personajes. 110 g, 465 kcal, 1.890 mg de sodio. 1.800 wones."),
       points=dict(ko=["별첨 매운맛 스프로 레어~레전드리 4단계 조절, 최대 23,000SHU", "메이플 캐릭터가 새겨진 버섯 모양 어묵", "110g 465kcal·나트륨 1,890mg, 1,800원"],
                   en=["Four heat levels from Rare to Legendary, up to 23,000 SHU", "MapleStory mushroom fish cakes", "110 g, 465 kcal, 1,890 mg sodium; ₩1,800"]),
       reviews=[("맵부심", 5, 5, "전부 넣으면 진짜 매워요. 국물은 소고기 맛이 나요.", "Put it all in and it is genuinely hot; the broth tastes beefy."),
                ("메이플유저", 4, 3, "어묵에 캐릭터 그려진 게 귀여워요. 맵기 조절도 좋고요.", "Cute character fish cakes, and the heat control is handy."),
                ("맵찔이", 2, 1, "스프를 반만 넣어도 매워요. 기본 국물은 무난해요.", "Even half the sachet is hot; the base broth is fine.")]),
  dict(id="samyang-ppp-buldak-cup", ko="큰컵 푸팟퐁커리 불닭볶음면", en="Buldak Poo Pad Pong Curry Big Cup",
       brand_ko="삼양", brand_en="Samyang", cat="stir", formats=["cup"],
       poster="images/samyang-ppp-buldak-cup.jpg", posterFrom="롯데온 제품컷", tone="#D9A21B",
       taste=dict(heat=4, salt=4, savor=5, nutty=3, sweet=3, body=4, noodle=4, arom=5),
       price=dict(bag=None, cup=2200), released="2025-04-23",
       desc=dict(
         ko="태국 푸팟퐁커리와 불닭볶음면을 합친 큰컵. 2024년 10월 중국 한정판으로 먼저 나왔고 2025년 4월 23일 국내 편의점에 정식 출시됐다. 코코넛밀크 3.2%와 푸팟퐁커리 시즈닝 6.3%, 게살향을 더해 부드럽고 고소한 커리 불닭을 냈다. 105g 460kcal·나트륨 1,010mg. 2,200원.",
         en="A big cup that mixes Thailand's poo pad pong curry with Buldak. It first appeared as a China-only limited run in October 2024 and reached Korean convenience stores on 23 April 2025. Coconut milk (3.2%), poo pad pong curry seasoning (6.3%) and crab aroma soften the stir-fry into a creamy curry Buldak. 105 g, 460 kcal, 1,010 mg sodium. ₩2,200.",
         zh="把泰国蟹肉咖喱“普帕蓬咖喱”与火鸡面结合的杯面。2024年10月先在中国限量发售，2025年4月23日登陆韩国便利店。加入3.2%椰浆、6.3%普帕蓬咖喱调味料和蟹香，做成柔和浓郁的咖喱火鸡面。105g、460kcal、钠1,010mg。2,200韩元。",
         ja="タイのプーパッポンカリーとブルダック炒め麺を合わせたビッグカップ。2024年10月に中国限定で登場し、2025年4月23日に韓国のコンビニで発売された。ココナッツミルク3.2%、プーパッポンカリー調味料6.3%、カニ風味を加え、まろやかなカレー味のブルダックに仕上げた。105g・460kcal・ナトリウム1,010mg。2,200ウォン。",
         th="คัพบะหมี่ใหญ่ที่ผสมปูผัดผงกะหรี่ไทยกับบูลดัก เปิดตัวครั้งแรกในจีนเมื่อตุลาคม 2024 แบบจำกัด แล้วเข้าเซเว่นเกาหลีวันที่ 23 เมษายน 2025 มีกะทิ 3.2% เครื่องปรุงปูผัดผงกะหรี่ 6.3% และกลิ่นปู ให้รสบูลดักผัดกะหรี่กลมกล่อม 105 กรัม 460 กิโลแคลอรี โซเดียม 1,010 มก. 2,200 วอน",
         vi="Cốc lớn kết hợp cà ri cua Thái (poo pad pong curry) với mì xào Buldak. Ra mắt giới hạn tại Trung Quốc tháng 10/2024 rồi lên kệ cửa hàng tiện lợi Hàn Quốc ngày 23/4/2025. Nước cốt dừa 3,2%, gia vị poo pad pong curry 6,3% và hương cua làm món xào béo dịu kiểu cà ri Buldak. 105 g, 460 kcal, natri 1.010 mg. 2.200 won.",
         es="Vaso grande que mezcla el poo pad pong curry tailandés con Buldak. Apareció primero como edición limitada en China en octubre de 2024 y llegó a las tiendas coreanas el 23 de abril de 2025. Leche de coco (3,2 %), condimento de poo pad pong curry (6,3 %) y aroma de cangrejo suavizan el salteado en un Buldak al curry cremoso. 105 g, 460 kcal, 1.010 mg de sodio. 2.200 wones."),
       points=dict(ko=["코코넛밀크 3.2%·푸팟퐁커리 시즈닝 6.3%의 커리 불닭", "게살향과 코코넛이 매운맛을 부드럽게 감싼다", "105g 460kcal·나트륨 1,010mg, 2,200원"],
                   en=["Curry Buldak with 3.2% coconut milk and 6.3% curry seasoning", "Crab aroma and coconut soften the heat", "105 g, 460 kcal, 1,010 mg sodium; ₩2,200"]),
       reviews=[("태국러버", 5, 4, "코코넛 향이 진해요. 불닭인데 부드러워요.", "Strong coconut aroma — Buldak, but creamy."),
                ("불닭팬", 4, 4, "커리 향이 은근히 매운맛을 올려요. 면이 쫄깃해요.", "The curry lifts the heat; noodles are chewy."),
                ("가성비헌터", 3, 4, "2,200원이면 불닭 큰컵 중에서 무난해요.", "At ₩2,200 it sits fine among the big Buldak cups.")]),
  dict(id="ottogi-ramyeon-maptsodi", ko="라면의 맵쏘디", en="Ramen's Maptsodi",
       brand_ko="오뚜기", brand_en="Ottogi", cat="soup", formats=["bag"],
       poster="images/ottogi-ramyeon-maptsodi.jpg", posterFrom="오뚜기 제품컷", tone="#8E1B1B",
       taste=dict(heat=5, salt=5, savor=4, nutty=2, sweet=1, body=4, noodle=3, arom=4),
       price=dict(bag=764, cup=None), released="2025-05-07",
       desc=dict(
         ko="오뚜기가 열라면보다 매운 라면으로 2025년 5월 7일 내놓은 봉지라면. 스코빌 지수 6,000SHU로 열라면(5,013SHU)과 불닭볶음면(4,404SHU)보다 더 맵다. 쇠고기 육수 베이스에 여러 고추와 향신료를 더했고, 깔끔한 첫맛 뒤에 매운맛이 따라온다. 120g 530kcal·나트륨 1,890mg. 쿠팡에서 5입 4,980원에 출시했고, 2026년 12월 기준 10개 7,640원(개당 764원)이다.",
         en="Ottogi's bag ramyun launched on 7 May 2025 as a hotter sibling to Yeol Ramyun. At 6,000 SHU it is hotter than both Yeol Ramyun (5,013 SHU) and Buldak (4,404 SHU). A beef-broth base carries assorted chillies and spices: a clean first taste followed by a late wave of heat. 120 g, 530 kcal, 1,890 mg sodium. It launched on Coupang at ₩4,980 for five; in December 2026 a ten-pack costs ₩7,640 (₩764 each).",
         zh="不倒翁于2025年5月7日推出的袋装面，比“热拉面”更辣。斯科维尔指数6,000SHU，高于热拉面（5,013SHU）和火鸡面（4,404SHU）。牛肉汤底加入多种辣椒和香辛料，入口清爽，辣味随后才上来。120g、530kcal、钠1,890mg。首发在Coupang以5袋4,980韩元销售，2026年12月10袋7,640韩元（每袋764韩元）。",
         ja="オットギが「熱ラーメン」より辛い袋麺として2025年5月7日に発売。スコヴィル6,000SHUで、熱ラーメン（5,013SHU）やブルダック（4,404SHU）より辛い。牛骨スープベースに各種唐辛子とスパイスを加え、すっきりした最初の味のあとに辛さが後から来る。120g・530kcal・ナトリウム1,890mg。Coupangで5袋4,980ウォンから発売され、2026年12月時点で10袋7,640ウォン（1袋764ウォン）。",
         th="บะหมี่ซองของออตโตกิ เปิดตัว 7 พฤษภาคม 2025 ในฐานะรุ่นที่เผ็ดกว่า Yeol Ramyun ความเผ็ด 6,000 SHU สูงกว่า Yeol Ramyun (5,013 SHU) และบูลดัก (4,404 SHU) น้ำซุปเนื้อวัวผสมพริกหลากชนิดและเครื่องเทศ รสแรกสะอาดแล้วจึงตามด้วยความเผ็ด 120 กรัม 530 กิโลแคลอรี โซเดียม 1,890 มก. วางขายบน Coupang 5 ซอง 4,980 วอน และธันวาคม 2026 10 ซอง 7,640 วอน (ซองละ 764 วอน)",
         vi="Mì gói của Ottogi ra ngày 7/5/2025, phiên bản cay hơn Yeol Ramyun. Độ cay 6.000 SHU, cao hơn Yeol Ramyun (5.013 SHU) và Buldak (4.404 SHU). Nền nước dùng thịt bò với nhiều loại ớt và gia vị: vị đầu thanh rồi cơn cay ập đến sau. 120 g, 530 kcal, natri 1.890 mg. Bán trên Coupang từ 4.980 won/5 gói; tháng 12/2026 là 7.640 won/10 gói (764 won/gói).",
         es="Mì gói de Ottogi lanzada el 7 de mayo de 2025 como versión más picante de Yeol Ramyun. Con 6.000 SHU supera a Yeol Ramyun (5.013 SHU) y a Buldak (4.404 SHU). Base de caldo de res con varios chiles y especias: primer sabor limpio y después llega el picante. 120 g, 530 kcal, 1.890 mg de sodio. Se lanzó en Coupang a 4.980 wones por cinco; en diciembre de 2026, diez cuestan 7.640 wones (764 por unidad)."),
       points=dict(ko=["스코빌 6,000SHU로 열라면보다 매운 쇠고기 육수 라면", "깔끔한 첫맛 뒤에 늦게 오는 매운맛", "120g 530kcal·나트륨 1,890mg, 개당 764원(쿠팡 10개 7,640원)"],
                   en=["Beef-broth ramyun at 6,000 SHU, hotter than Yeol Ramyun", "Clean opening, then a late wave of heat", "120 g, 530 kcal, 1,890 mg sodium; ₩764 each on Coupang"]),
       reviews=[("맵부심", 4, 5, "첫맛은 밍밍한데 뒤에서 매운맛이 확 와요. 신기해요.", "Mild at first, then the heat surges — strange and good."),
                ("열라면팬", 4, 5, "열라면보다 확실히 매워요. 국물은 깔끔해요.", "Clearly hotter than Yeol Ramyun; the broth is clean."),
                ("가성비헌터", 5, 4, "쿠팡 10개 7천 원대면 가성비 좋아요.", "At around ₩7,000 for ten on Coupang it is a bargain.")]),
  dict(id="fromtoday-konjac-naengmyeon", ko="3초 메밀곤약냉면", en="3-Second Buckwheat Konjac Cold Noodle",
       brand_ko="오늘부터", brand_en="Oneulbuto", cat="soup", formats=["cup"],
       poster="images/fromtoday-konjac-naengmyeon.jpg", posterFrom="오늘부터 공식몰 제품컷", tone="#7CB342",
       taste=dict(heat=1, salt=4, savor=3, nutty=3, sweet=2, body=2, noodle=4, arom=2),
       price=dict(bag=None, cup=4500), released="2026-04-02",
       desc=dict(
         ko="발효 곤약메밀면 50%와 곤약냉면육수 10%로 만든 저칼로리 물냉면 간편식. 면과 육수가 함께 담겨 3초면 바로 먹을 수 있다. 320g 한 그릇에 48kcal·나트륨 1,590mg·식이섬유 10.6g. 투데이헬스케어의 '오늘부터' 브랜드로 4개 18,000원(개당 4,500원)이다.",
         en="A low-calorie cold-noodle bowl made with 50% fermented konjac buckwheat noodles and 10% konjac cold-broth. Noodles and broth come together, ready in three seconds. One 320 g bowl has 48 kcal, 1,590 mg sodium and 10.6 g fibre. Sold under Today Healthcare's 'Oneulbuto' brand, ₩18,000 for four (₩4,500 each).",
         zh="由50%发酵魔芋荞麦面和10%魔芋冷面汤制成的低卡水冷面方便食品。面和汤装在一起，3秒即可食用。每碗320g含48kcal、钠1,590mg、膳食纤维10.6g。Today Healthcare旗下“오늘부터”品牌，4个18,000韩元（每个4,500韩元）。",
         ja="発酵こんにゃくそば麺50%とこんにゃく冷麺スープ10%で作った低カロリーの水冷麺。麺とスープが一緒に入り、3秒ですぐ食べられる。320gで48kcal・ナトリウム1,590mg・食物繊維10.6g。トゥデイヘルスケアの「オヌルブト」ブランド、4食18,000ウォン（1食4,500ウォン）。",
         th="บะหมี่เย็นน้ำซุปแคลอรีต่ำ ทำจากเส้นบักวีตบุกหมัก 50% และน้ำซุปบุก 10% มีทั้งเส้นและน้ำซุปในถ้วยเดียว พร้อมกินใน 3 วินาที 320 กรัม 48 กิโลแคลอรี โซเดียม 1,590 มก. ใยอาหาร 10.6 กรัม แบรนด์ Oneulbuto ของ Today Healthcare 4 ถ้วย 18,000 วอน (ถ้วยละ 4,500 วอน)",
         vi="Mì lạnh nước dùng ít calo làm từ 50% mì bột kiều mạch nưa lên men và 10% nước dùng nưa. Mì và nước dùng đi kèm, ăn ngay sau 3 giây. Mỗi bát 320 g có 48 kcal, natri 1.590 mg, chất xơ 10,6 g. Thương hiệu Oneulbuto của Today Healthcare, 18.000 won/4 bát (4.500 won/bát).",
         es="Plato de fideos fríos bajo en calorías hecho con 50 % de fideos de konjac y trigo sarraceno fermentados y 10 % de caldo frío de konjac. Fideos y caldo vienen juntos, listos en tres segundos. Un vaso de 320 g tiene 48 kcal, 1.590 mg de sodio y 10,6 g de fibra. Marca Oneulbuto de Today Healthcare, 18.000 wones por cuatro (4.500 cada uno)."),
       points=dict(ko=["발효 곤약메밀면 50%로 320g에 48kcal", "면과 육수를 함께 담아 3초면 완성", "식이섬유 10.6g, 나트륨 1,590mg, 개당 4,500원"],
                   en=["50% fermented konjac noodles — 48 kcal in a 320 g bowl", "Noodles and broth together, ready in three seconds", "10.6 g fibre, 1,590 mg sodium; ₩4,500 each"]),
       reviews=[("다이어터", 5, 1, "48칼로리라 부담 없어요. 식감은 곤약이에요.", "48 kcal so no guilt; the texture is konjac."),
                ("물냉면러버", 3, 2, "육수가 좀 짜요. 차갑게 먹으면 더 나아요.", "The broth is a bit salty; better served cold."),
                ("저녁가볍게", 4, 1, "3초라 출근 전에도 먹기 좋아요.", "Ready in 3 seconds — handy before work.")]),
  dict(id="nongshim-shin-toomba-bag", ko="신라면 툼바 봉지", en="Shin Ramyun Toomba Bag",
       brand_ko="농심", brand_en="Nongshim", cat="stir", formats=["bag"],
       poster="images/nongshim-shin-toomba-bag.jpg", posterFrom="농심 브랜드관 제품컷", tone="#E8A33D",
       taste=dict(heat=4, salt=4, savor=5, nutty=2, sweet=2, body=5, noodle=4, arom=3),
       price=dict(bag=1500, cup=None), released="2024-10",
       desc=dict(
         ko="신라면에 크림과 표고·튀긴 마늘·청경채를 더한 '매콤 꾸덕' 볶음면의 봉지 버전. 2024년 10월 출시됐다. 물 600ml에 3분 끓인 뒤 물을 60ml만 남기고 버려 액상소스와 분말스프를 비빈다. 137g 590kcal·나트륨 1,390mg. 편의점 1,500원.",
         en="The bag version of Shin Ramyun Toomba, a 'spicy and sticky' stir-fry with cream, shiitake, fried garlic and bok choy. Launched in October 2024. Boil 600 ml of water for three minutes, drain down to about 60 ml, then stir in the liquid sauce and powder. 137 g, 590 kcal, 1,390 mg sodium. ₩1,500 at convenience stores.",
         zh="“辛拉面 Toomba”的袋装版，把辛拉面加入奶油、香菇、炸蒜和青江菜，做成又辣又浓的拌面。2024年10月上市。600ml水煮3分钟后只留约60ml，拌入液态酱和粉包。137g、590kcal、钠1,390mg。便利店1,500韩元。",
         ja="辛ラーメンにクリーム、椎茸、揚げにんにく、チンゲン菜を加えた「辛くて濃厚」な炒め麺の袋版。2024年10月発売。水600mlで3分煮て60mlほど残して湯切りし、液体ソースと粉末スープを絡める。137g・590kcal・ナトリウム1,390mg。コンビニ1,500ウォン。",
         th="บะหมี่ซองรุ่นเดียวกับ Shin Ramyun Toomba ผัดเผ็ดเข้มข้นกับครีม เห็ดหอม กระเทียมทอด และผักกวางตุ้ง เปิดตัวตุลาคม 2024 ต้มน้ำ 600 มล. 3 นาที เทน้ำออกเหลือราว 60 มล. แล้วคลุกซอสเหลวกับผงปรุงรส 137 กรัม 590 กิโลแคลอรี โซเดียม 1,390 มก. ร้านสะดวกซื้อ 1,500 วอน",
         vi="Bản gói của Shin Ramyun Toomba — mì xào 'cay mà sánh' với kem, nấm hương, tỏi phi và cải thìa. Ra tháng 10/2024. Đun 600 ml nước 3 phút, chắt còn khoảng 60 ml rồi trộn sốt lỏng và bột nêm. 137 g, 590 kcal, natri 1.390 mg. 1.500 won tại cửa hàng tiện lợi.",
         es="Versión en bolsa del Shin Ramyun Toomba, un salteado «picante y pegajoso» con nata, shiitake, ajo frito y bok choy. Lanzado en octubre de 2024. Hervir 600 ml de agua 3 minutos, escurrir hasta dejar unos 60 ml y mezclar la salsa líquida y el polvo. 137 g, 590 kcal, 1.390 mg de sodio. 1.500 wones en tiendas de conveniencia."),
       points=dict(ko=["크림·표고·튀긴 마늘로 꾸덕하게 비벼 먹는 볶음면", "물 600ml에 3분, 60ml 남기고 비비기", "137g 590kcal·나트륨 1,390mg, 1,500원"],
                   en=["Creamy, sticky stir-fry with shiitake and fried garlic", "Boil in 600 ml for 3 min, keep 60 ml and mix", "137 g, 590 kcal, 1,390 mg sodium; ₩1,500"]),
       reviews=[("크림러버", 5, 4, "컵보다 양이 많아서 좋아요. 소스가 꾸덕해요.", "Bigger than the cup; the sauce is nicely thick."),
                ("신라면팬", 4, 4, "신라면 매운맛에 크림이 어울려요.", "Shin's heat works well with cream."),
                ("자취생", 4, 4, "냄비 하나면 5분 안에 완성돼요. 물 조절이 중요해요.", "One pot, under 5 minutes — just mind the water.")]),
  dict(id="kidari-beef-rice-noodle", ko="세이면 소고기 쌀국수", en="Seyimyeon Beef Rice Noodles",
       brand_ko="키다리식품", brand_en="Kidari Foods", cat="soup", formats=["cup"],
       poster="images/kidari-beef-rice-noodle.jpg", posterFrom="키다리식품 제품컷", tone="#2E8B7A",
       taste=dict(heat=1, salt=5, savor=4, nutty=2, sweet=1, body=3, noodle=4, arom=2),
       price=dict(bag=None, cup=2600), released=None,
       desc=dict(
         ko="키다리식품의 세이면 쌀국수 큰컵. 쌀국수면에 담백하고 진한 소고기 육수, 소고기·대파 후레이크를 넣었다. 뜨거운 물을 붓고 3분이면 완성되고, 175g 한 그릇에 282kcal·나트륨 1,710mg·단백질 8g이다. CU·GS25 2,600원.",
         en="Kidari Foods' Seyimyeon beef rice-noodle bowl. Rice noodles come with a clean, deep beef broth and beef-and-scallion flakes. Just add hot water and wait three minutes. One 175 g bowl has 282 kcal, 1,710 mg sodium and 8 g protein. ₩2,600 at CU and GS25.",
         zh="Kidari Foods的“Seyimyeon”牛肉米线大杯。米线配清淡浓郁的牛肉汤和牛肉、大葱碎。注入热水3分钟即可，每杯175g含282kcal、钠1,710mg、蛋白质8g。CU·GS25 2,600韩元。",
         ja="キダリ食品のセイミョン牛肉ライスヌードル大カップ。米麺に淡泊でコクのある牛肉スープ、牛肉とねぎのフレークを合わせた。熱湯を注いで3分。175gで282kcal・ナトリウム1,710mg・たんぱく質8g。CU・GS25 2,600ウォン。",
         th="ถ้วยใหญ่บะหมี่ข้าวรสเนื้อวัวของ 키다리식품 Seyimyeon เส้นข้าวพร้อมน้ำซุปเนื้อวัวกลมกล่อม และเนื้อวัวกับต้นหอมแห้ง ใส่น้ำร้อนรอ 3 นาที 175 กรัม 282 กิโลแคลอรี โซเดียม 1,710 มก. โปรตีน 8 กรัม CU·GS25 2,600 วอน",
         vi="Bát lớn mì gạo thịt bò Seyimyeon của Kidari Foods. Sợi mì gạo cùng nước dùng thịt bò trong, đậm và vụn thịt bò, hành lá. Chỉ cần rót nước sôi chờ 3 phút. Mỗi bát 175 g có 282 kcal, natri 1.710 mg, protein 8 g. 2.600 won tại CU và GS25.",
         es="Vaso grande de fideos de arroz con ternera de Seyimyeon, de Kidari Foods. Fideos de arroz con un caldo de ternera limpio y profundo y trozos de ternera y cebolleta. Solo añadir agua caliente y esperar tres minutos. Un vaso de 175 g tiene 282 kcal, 1.710 mg de sodio y 8 g de proteína. 2.600 wones en CU y GS25."),
       points=dict(ko=["담백하고 진한 소고기 육수와 쌀국수면", "소고기·대파 후레이크, 뜨거운 물 3분", "175g 282kcal·나트륨 1,710mg, 2,600원"],
                   en=["Deep, clean beef broth with rice noodles", "Beef and scallion flakes; three minutes with hot water", "175 g, 282 kcal, 1,710 mg sodium; ₩2,600"]),
       reviews=[("쌀국수팬", 5, 2, "국물이 진해서 좋아요. 3분이면 끝나고요.", "Deep broth and ready in 3 minutes."),
                ("다이어터", 4, 1, "282칼로리라 밤에도 부담 없어요.", "282 kcal makes it an easy late-night bowl."),
                ("짠맛주의", 3, 1, "국물을 다 마시면 짜요. 반만 마셔요.", "Drink all the broth and it is salty — stop halfway.")]),
  dict(id="kidari-jungwha-jjamppong", ko="세이면 중화 쌀짬뽕", en="Seyimyeon Chinese-style Rice Jjamppong",
       brand_ko="키다리식품", brand_en="Kidari Foods", cat="soup", formats=["cup"],
       poster="images/kidari-jungwha-jjamppong.jpg", posterFrom="키다리식품 제품컷", tone="#B3261E",
       taste=dict(heat=4, salt=5, savor=5, nutty=2, sweet=2, body=4, noodle=4, arom=4),
       price=dict(bag=None, cup=2600), released=None,
       desc=dict(
         ko="세이면 쌀국수의 중화 쌀짬뽕. 쫄깃한 쌀면에 얼큰하고 진한 짬뽕 국물과 건더기를 올렸다. 180g 한 그릇에 288kcal·나트륨 1,690mg·식이섬유 3g이다. CU·GS25 2,600원.",
         en="The Chinese-style spicy jjamppong of the Seyimyeon rice-noodle line. Chewy rice noodles sit in a hot, deep jjamppong broth with toppings. One 180 g bowl has 288 kcal, 1,690 mg sodium and 3 g fibre. ₩2,600 at CU and GS25.",
         zh="“Seyimyeon”米线的中华米炒码面。筋道的米线配香辣浓郁的炒码面汤和配料。每杯180g含288kcal、钠1,690mg、膳食纤维3g。CU·GS25 2,600韩元。",
         ja="セイミョン米麺の中華風米チャンポン。もちもちの米麺に辛くコクのあるチャンポンスープと具を合わせた。180gで288kcal・ナトリウム1,690mg・食物繊維3g。CU・GS25 2,600ウォン。",
         th="บะหมี่ข้าวรสมื้อจีนเผ็ดของ Seyimyeon เส้นข้าวเหนียวนุ่มในน้ำซุปจัมปงเผ็ดเข้มข้นพร้อมเครื่อง 180 กรัม 288 กิโลแคลอรี โซเดียม 1,690 มก. ใยอาหาร 3 กรัม CU·GS25 2,600 วอน",
         vi="Phiên bản mì gạo cay kiểu Trung Hoa của dòng Seyimyeon. Sợi mì gạo dai trong nước dùng jjamppong cay, đậm cùng topping. Mỗi bát 180 g có 288 kcal, natri 1.690 mg, chất xơ 3 g. 2.600 won tại CU và GS25.",
         es="La versión china picante de los fideos de arroz Seyimyeon. Fideos de arroz masticables en un caldo jjamppong caliente y profundo con guarnición. Un vaso de 180 g tiene 288 kcal, 1.690 mg de sodio y 3 g de fibra. 2.600 wones en CU y GS25."),
       points=dict(ko=["쫄깃한 쌀면에 얼큰하고 진한 짬뽕 국물", "180g 288kcal·나트륨 1,690mg·식이섬유 3g", "CU·GS25 2,600원"],
                   en=["Chewy rice noodles in hot, deep jjamppong broth", "180 g, 288 kcal, 1,690 mg sodium, 3 g fibre", "₩2,600 at CU and GS25"]),
       reviews=[("짬뽕러버", 4, 4, "국물이 꽤 얼큰해요. 쌀면이 국물을 잘 먹어요.", "Properly spicy, and the rice noodles soak up the broth."),
                ("해장러", 4, 3, "아침 해장으로 부담 없어요.", "Easy hangover bowl in the morning."),
                ("매운맛연구소", 3, 4, "짬뽕치고는 순한 편이에요. 더 매워도 좋겠어요.", "On the mild side for jjamppong; could be hotter.")]),
  dict(id="kidari-janchi-rice-noodle", ko="세이면 잔치 쌀국수", en="Seyimyeon Janchi Rice Noodles",
       brand_ko="키다리식품", brand_en="Kidari Foods", cat="soup", formats=["cup"],
       poster="images/kidari-janchi-rice-noodle.jpg", posterFrom="키다리식품 제품컷", tone="#E0B62F",
       taste=dict(heat=1, salt=5, savor=4, nutty=2, sweet=1, body=3, noodle=4, arom=2),
       price=dict(bag=None, cup=2600), released=None,
       desc=dict(
         ko="세이면 쌀국수의 잔치 쌀국수. 진하고 깔끔한 멸치육수에 쫄깃한 쌀면을 담았다. 176g 한 그릇에 280kcal·나트륨 1,650mg·단백질 8g이다. CU·GS25 2,600원.",
         en="The janchi-guksu of the Seyimyeon rice-noodle line. Chewy rice noodles in a deep, clean anchovy broth. One 176 g bowl has 280 kcal, 1,650 mg sodium and 8 g protein. ₩2,600 at CU and GS25.",
         zh="“Seyimyeon”米线的宴席面（잔치국수）。筋道米线配浓郁清爽的鳀鱼汤。每杯176g含280kcal、钠1,650mg、蛋白质8g。CU·GS25 2,600韩元。",
         ja="セイミョン米麺のジャンチククス。コクがありすっきりした煮干しスープに、もちもちの米麺を合わせた。176gで280kcal・ナトリウム1,650mg・たんぱく質8g。CU・GS25 2,600ウォン。",
         th="บะหมี่ข้าว형 잔치국수 ของ Seyimyeon เส้นข้าวเหนียวนุ่มในน้ำซุปปลาไส้ตันเข้มข้นกลมกล่อม 176 กรัม 280 กิโลแคลอรี โซเดียม 1,650 มก. โปรตีน 8 กรัม CU·GS25 2,600 วอน",
         vi="Món janchi-guksu trong dòng mì gạo Seyimyeon. Sợi mì gạo dai trong nước dùng cá cơm đậm mà thanh. Mỗi bát 176 g có 280 kcal, natri 1.650 mg, protein 8 g. 2.600 won tại CU và GS25.",
         es="El janchi-guksu de la línea Seyimyeon. Fideos de arroz masticables en un caldo de anchoa profundo y limpio. Un vaso de 176 g tiene 280 kcal, 1.650 mg de sodio y 8 g de proteína. 2.600 wones en CU y GS25."),
       points=dict(ko=["멸치육수의 깔끔함과 쫄깃한 쌀면", "뜨거운 물 3분이면 완성되는 잔치국수", "176g 280kcal·나트륨 1,650mg, 2,600원"],
                   en=["Clean anchovy broth with chewy rice noodles", "Janchi-guksu ready in three minutes", "176 g, 280 kcal, 1,650 mg sodium; ₩2,600"]),
       reviews=[("잔치국수파", 5, 1, "멸치 육수가 깔끔해요. 순한 맛이라 좋아요.", "Clean anchovy broth; nice and mild."),
                ("야식탐험가", 4, 1, "밤에 먹기 부담 없어요. 대파를 더 넣으면 좋아요.", "Easy on the stomach at night; extra scallion helps."),
                ("쌀국수팬", 3, 1, "소고기 쌀국수보다 밍밍해요. 국물은 맑아요.", "Milder than the beef one; a clear broth.")]),
  dict(id="nongshim-kimchi-jjaguri", ko="김치짜구리 큰사발면", en="Kimchi Jjaguri Big Bowl",
       brand_ko="농심", brand_en="Nongshim", cat="soup", formats=["cup"],
       poster="images/nongshim-kimchi-jjaguri.jpg", posterFrom="농심 제품컷", tone="#B71C1C",
       taste=dict(heat=3, salt=4, savor=5, nutty=2, sweet=2, body=4, noodle=4, arom=4),
       price=dict(bag=None, cup=2000), released="2024-04-15",
       desc=dict(
         ko="농심 너구리 시리즈의 국물자작 라면. 사골·멸치 육수에 건조김치 14%와 청경채, 너구리 캐릭터 어묵을 넣어 김치짜글이 맛을 냈다. 물 220ml를 넣고 전자레인지 3분 조리 후 분말스프와 조미유를 비빈다. 107g 480kcal·나트륨 1,100mg. 2,000원.",
         en="A semi-soupy noodle from Nongshim's Neoguri series. Beef-bone and anchovy broth with 14% dried kimchi, bok choy and Neoguri-shaped fish cakes gives a kimchi-jjaguri taste. Add 220 ml of water, microwave for three minutes, then stir in the powder and seasoned oil. 107 g, 480 kcal, 1,100 mg sodium. ₩2,000.",
         zh="农心浣熊系列的半汤面。牛骨与鳀鱼汤底加入14%干泡菜、青江菜和浣熊造型鱼糕，做出泡菜炖菜（짜글이）风味。加220ml水微波炉加热3分钟后，拌入粉包和调味油。107g、480kcal、钠1,100mg。2,000韩元。",
         ja="農心ヌグリシリーズの汁気のあるラーメン。牛骨・煮干しスープに乾燥キムチ14%、チンゲン菜、ヌグリのキャラクターかまぼこを入れ、キムチチゲ風の味にした。水220mlを入れてレンジ3分、粉末スープと香味油を絡める。107g・480kcal・ナトリウム1,100mg。2,000ウォン。",
         th="บะหมี่น้ำข้นกึ่งแห้งในซีรีส์ Neoguri ของ농심 น้ำซุปกระดูกวัวและปลาไส้ตันใส่กิมจิแห้ง 14% ผักกวางตุ้ง และลูกชิ้นปลารูปตัว Neoguri ให้รสกิมจิจิกึลี ใส่น้ำ 220 มล. ไมโครเวฟ 3 นาที แล้วคลุกผงปรุงและน้ำมันปรุงรส 107 กรัม 480 กิโลแคลอรี โซเดียม 1,100 มก. 2,000 วอน",
         vi="Mì nước sền sệt trong dòng Neoguri của Nongshim. Nước dùng xương bò và cá cơm với 14% kimchi khô, cải thìa và chả cá hình Neoguri cho vị kimchi-jjaguri. Cho 220 ml nước, quay lò 3 phút rồi trộn bột nêm và dầu gia vị. 107 g, 480 kcal, natri 1.100 mg. 2.000 won.",
         es="Fideo semicaldoso de la serie Neoguri de Nongshim. Caldo de hueso de res y anchoa con 14 % de kimchi seco, bok choy y palitos de pescado con forma de Neoguri para un sabor kimchi-jjaguri. Añadir 220 ml de agua, tres minutos de microondas y mezclar el polvo y el aceite sazonado. 107 g, 480 kcal, 1.100 mg de sodio. 2.000 wones."),
       points=dict(ko=["국물과 볶음 사이, 자작한 김치짜글이 국물", "건조김치 14%와 너구리 캐릭터 어묵", "107g 480kcal·나트륨 1,100mg, 2,000원"],
                   en=["Between soup and stir-fry — a thick kimchi-jjaguri sauce", "14% dried kimchi and Neoguri fish cakes", "107 g, 480 kcal, 1,100 mg sodium; ₩2,000"]),
       reviews=[("김치찌개러버", 5, 3, "국물이 자작해서 밥 말기에 좋아요. 김치 향이 확 나요.", "Thick enough for rice; the kimchi aroma hits first."),
                ("너구리팬", 4, 3, "너구리 면발에 김치찌개 맛이에요. 색다른 조합.", "Neoguri noodles tasting of kimchi stew — a fun twist."),
                ("전자레인지파", 4, 3, "물 안 버리고 3분이면 끝이라 편해요.", "No draining, three minutes — very convenient.")]),
]

NAMES = {
  "busan-dwae-guk-cup": ("釜山 猪肉汤饭杯面", "プサン テジクッパ カップ麺", "ปูซาน แตกุก คัพ", "Mì cốc dwae-guk Busan", "Vaso dwae-guk de Busan"),
  "gs25-yongsa-ramyeon": ("GS25×冒险岛 勇者拉面", "GS25×メイプルストーリー 勇者ラーメン", "GS25 x MapleStory ยงซาราเมน", "Yongsa Ramyeon GS25 × MapleStory", "Yongsa Ramyeon GS25 × MapleStory"),
  "samyang-ppp-buldak-cup": ("三养 大杯 普帕蓬咖喱火鸡面", "サムヤン ビッグカップ プーパッポンカレー ブルダック", "ซัมยาง คัพใหญ่ ปูผัดผงกะหรี่ บูลดัก", "Buldak cà ri cua Thái cỡ lớn Samyang", "Buldak poo pad pong curry vaso grande Samyang"),
  "ottogi-ramyeon-maptsodi": ("不倒翁 拉面的Maptsodi", "オットギ ラーメンのマプソディ", "ออตโตกิ ราเมน มับโซดี", "Maptsodi Ottogi", "Maptsodi de Ottogi"),
  "fromtoday-konjac-naengmyeon": ("Oneulbuto 3秒 魔芋荞麦冷面", "オヌルブト 3秒こんにゃくそば冷麺", "Oneulbuto บะหมี่เย็นบักวีตบุก 3 วินาที", "Mì lạnh kiều mạch nưa 3 giây Oneulbuto", "Fideo frío de konjac 3 segundos Oneulbuto"),
  "nongshim-shin-toomba-bag": ("农心 辛拉面 Toomba 袋装", "農心 辛ラーメントゥンバ 袋", "นงชิม ชินราเมยอน ทุมบา แบบซอง", "Shin Ramyun Toomba gói Nongshim", "Shin Ramyun Toomba bolsa Nongshim"),
  "kidari-beef-rice-noodle": ("Seyimyeon 牛肉米线", "セイミョン 牛肉ライスヌードル", "Seyimyeon บะหมี่ข้าวเนื้อวัว", "Mì gạo thịt bò Seyimyeon", "Fideos de arroz con ternera Seyimyeon"),
  "kidari-jungwha-jjamppong": ("Seyimyeon 中华米炒码面", "セイミョン 中華米チャンポン", "Seyimyeon บะหมี่ข้าวจัมปงจีน", "Mì gạo jjamppong Trung Hoa Seyimyeon", "Fideos de arroz jjamppong chino Seyimyeon"),
  "kidari-janchi-rice-noodle": ("Seyimyeon 宴席米线", "セイミョン ジャンチ米麺", "Seyimyeon บะหมี่ข้าวจันชิ", "Mì gạo janchi Seyimyeon", "Fideos de arroz janchi Seyimyeon"),
  "nongshim-kimchi-jjaguri": ("农心 泡菜炖菜大碗面", "農心 キムチチゲ風 ビッグボウル", "นงชิม บะหมี่กิมจิจิกึลี ชามใหญ่", "Mì bát lớn kimchi jjaguri Nongshim", "Kimchi jjaguri tazón grande Nongshim"),
}

BRANDS = {
  "테이스티키친": ("Tasty Kitchen", "テイスティキッチン", "Tasty Kitchen", "Tasty Kitchen", "Tasty Kitchen"),
  "오늘부터": ("Oneulbuto", "オヌルブト", "โอนึลบูทอ", "Oneulbuto", "Oneulbuto"),
  "키다리식품": ("Kidari Foods", "キダリ食品", "คิดารีฟู้ดส์", "Kidari Foods", "Kidari Foods"),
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


def seed_item(it, sort_no):
    def q(s): return "$rm$%s$rm$" % s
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
    io.open(WEB + "/app.js", "w", encoding="utf-8").write(app)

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
    io.open(WEB + "/i18n.js", "w", encoding="utf-8").write(i18n)

    seed = io.open(WEB + "/supabase/seed.sql", encoding="utf-8").read()
    inserts = "\n".join(seed_item(it, 422 + i) for i, it in enumerate(ITEMS))
    at = seed.index("\ncommit;")
    seed = seed[:at] + "\n" + inserts + seed[at:]
    seed = seed.replace("기본 421종 시드 (v32: 신규 9종 추가)", "기본 431종 시드 (v33: 신규 10종 추가)")
    io.open(WEB + "/supabase/seed.sql", "w", encoding="utf-8").write(seed)
    print("done", len(ITEMS))


main()
