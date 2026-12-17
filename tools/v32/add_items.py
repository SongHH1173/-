# -*- coding: utf-8 -*-
"""v32 신규 9종을 app.js / i18n.js / supabase/seed.sql 에 동시에 넣는다.
값은 2026-12-18 확인분(제조사·판매처 고시, 식약처 식품영양성분DB, 편의점·마트 판매가)만 쓴다.
확인되지 않은 값은 설명에서 빼 NUTRI/가격에서 비운다.
"""
import io, json

WEB = "."

ITEMS = [
  dict(id="indomie-migoreng", ko="인도미 미고랭", en="Indomie Mi Goreng",
       brand_ko="인도미", brand_en="Indomie", cat="stir", formats=["bag"],
       poster="images/indomie-migoreng.jpg", posterFrom="롯데마트 제품컷", tone="#C0392B",
       taste=dict(heat=2, salt=4, savor=5, nutty=4, sweet=3, body=4, noodle=3, arom=3),
       price=dict(bag=696, cup=None), released=None,
       desc=dict(
         ko="인도네시아 인도미(Indofood)의 볶음면 미고랭. 국내에는 80g 5입 수출용 팩으로 들어오고, 포장에 Hot & Spicy 표기가 함께 붙는다. 고추 소스·달콤간장·조미유·조미분말·튀긴 샬롯 다섯 봉을 물을 버린 면에 비벼 먹는다. 80g 423kcal·나트륨 808mg. 롯데마트 5개 3,480원(개당 696원).",
         en="Mi Goreng, the stir-fried noodle from Indonesia's Indomie (Indofood). Korea gets the 80 g five-pack export bag, which also carries a Hot & Spicy label. Five sachets — chilli sauce, sweet soy, seasoning oil, seasoning powder and fried shallot — are stirred into drained noodles. 80 g, 423 kcal, 808 mg sodium. ₩3,480 for five at Lotte Mart (₩696 each).",
         zh="印尼Indomie(Indofood)的干拌面。韩国以80g×5包出口装进口，包装上还标有Hot & Spicy。辣椒酱、甜酱油、调味油、调味粉、炸红葱共五包调料拌入沥干的面条。80g、423kcal、钠808mg。乐天玛特5包3,480韩元（每包696韩元）。",
         ja="インドネシアのIndomie（Indofood）の焼きそば麺ミーゴレン。韓国には80g×5食の輸出用パックで入り、袋にHot & Spicyの表示もある。チリソース、甘いしょうゆ、香味油、調味粉、揚げエシャロットの5袋を湯切りした麺に絡める。80g・423kcal・ナトリウム808mg。ロッテマート5個3,480ウォン（1個696ウォン）。",
         th="บะหมี่ผัดหมี่โกเรงของอินโดมี (Indofood) อินโดนีเซีย เข้าเกาหลีเป็นแพ็กส่งออก 80 กรัม 5 ซอง ซึ่งมีคำว่า Hot & Spicy ด้วย ผสมซอส 5 ซอง ทั้งซอสพริก ซีอิ๊วหวาน น้ำมันปรุงรส ผงปรุงรส และหอมเจียว ลงในเส้นที่สะเด็ดน้ำ 80 กรัม 423 กิโลแคลอรี โซเดียม 808 มก. โลต้มาร์ท 5 ซอง 3,480 วอน (ซองละ 696 วอน)",
         vi="Mi Goreng, mì xào của Indomie (Indofood) Indonesia. Hàn Quốc nhập gói xuất khẩu 80 g × 5, trên bao có thêm nhãn Hot & Spicy. Năm gói sốt — tương ớt, nước tương ngọt, dầu gia vị, bột nêm và hành phi — trộn vào mì đã chắt nước. 80 g, 423 kcal, natri 808 mg. Lotte Mart 5 gói 3.480 won (696 won/gói).",
         es="Mi Goreng, el fideo salteado de Indomie (Indofood) de Indonesia. En Corea llega el paquete de exportación de 80 g por cinco, con etiqueta Hot & Spicy. Cinco sobres — salsa de chile, soja dulce, aceite, condimento y chalota frita — se mezclan con el fideo escurrido. 80 g, 423 kcal, 808 mg de sodio. 3.480 wones por cinco en Lotte Mart (696 cada uno)."),
       points=dict(ko=["물 버리고 다섯 봉 소스를 비비는 인도네시아 볶음면", "고추 소스·달콤간장·튀긴 샬롯의 단짠 매운맛", "80g 423kcal·나트륨 808mg, 개당 696원"],
                   en=["Indonesian stir-fry noodle with five sachets", "Sweet soy, chilli and fried shallot in one bowl", "80 g, 423 kcal, 808 mg sodium; ₩696 each"]),
       reviews=[("동남아라면팬", 4, 2, "달짝지근한 간장에 고추가 은근히 와요. 계란 하나 필수.", "Sweet soy first, then a quiet chilli kick. One fried egg is essential."),
                ("가성비헌터", 5, 1, "한 봉 700원이면 이만한 볶음면이 없어요.", "Nothing beats this at ₩700 a bag."),
                ("매운맛연구소", 3, 2, "Hot & Spicy라고 해도 한국 기준으로는 순한 편이에요.", "It says Hot & Spicy, but by Korean standards it is mild.")]),
  dict(id="nissin-cupnoodle-seafood", ko="닛신 컵누들 씨푸드", en="Nissin Cup Noodle Seafood",
       brand_ko="닛신", brand_en="Nissin", cat="soup", formats=["cup"],
       poster="images/nissin-cupnoodle-seafood.jpg", posterFrom="롯데마트 제품컷", tone="#1B6FA8",
       taste=dict(heat=1, salt=5, savor=4, nutty=2, sweet=2, body=3, noodle=3, arom=3),
       price=dict(bag=None, cup=1680), released=None,
       desc=dict(
         ko="1971년 일본에서 나온 컵누들의 해물맛을 태국 공장에서 만들어 국내에 들여온 제품. 게맛살·오징어·계란·양배추·파 건더기가 들어가고, 돼지고기와 해물을 함께 우린 둥근 국물이 특징이다. 71g 320kcal·나트륨 1,516mg. 롯데마트 1,680원.",
         en="The seafood flavour of Japan's 1971 Cup Noodle, made in Nissin's Thai plant for the Korean market. Crab stick, squid, egg, cabbage and scallion, in a rounded broth built on pork and seafood. 71 g, 320 kcal, 1,516 mg sodium. ₩1,680 at Lotte Mart.",
         zh="1971年在日本上市的杯面海鲜味，由泰国工厂生产后进口韩国。含蟹棒、鱿鱼、鸡蛋、卷心菜、葱，汤头以猪肉与海鲜同煮。71g、320kcal、钠1,516mg。乐天玛特1,680韩元。",
         ja="1971年に日本で生まれたカップヌードルのシーフード味を、タイ工場で製造して韓国に輸入したもの。カニ風味かまぼこ、イカ、卵、キャベツ、ねぎが入り、豚と魚介を合わせた丸みのあるスープ。71g・320kcal・ナトリウム1,516mg。ロッテマート1,680ウォン。",
         th="รสซีฟู้ดของคัพนู้ดเดิลญี่ปุ่นที่เปิดตัวปี 1971 ผลิตที่โรงงานในไทยแล้วนำเข้าเกาหลี มีปูอัด ปลาหมึก ไข่ กะหล่ำปลี ต้นหอม ในน้ำซุปกลมกล่อมจากหมูและอาหารทะเล 71 กรัม 320 กิโลแคลอรี โซเดียม 1,516 มก. โลต้มาร์ท 1,680 วอน",
         vi="Vị hải sản của Cup Noodle Nhật Bản (1971), sản xuất tại nhà máy Thái Lan rồi nhập về Hàn Quốc. Có thanh cua, mực, trứng, bắp cải, hành lá trong nước dùng tròn vị từ thịt heo và hải sản. 71 g, 320 kcal, natri 1.516 mg. Lotte Mart 1.680 won.",
         es="El sabor a marisco del Cup Noodle japonés de 1971, fabricado en la planta tailandesa de Nissin para Corea. Lleva palito de cangrejo, calamar, huevo, col y cebolleta en un caldo redondo de cerdo y marisco. 71 g, 320 kcal, 1.516 mg de sodio. 1.680 wones en Lotte Mart."),
       points=dict(ko=["1971년 일본 컵누들의 해물맛, 태국 생산", "게맛살·오징어·계란 건더기와 둥근 돼지·해물 국물", "71g 320kcal·나트륨 1,516mg, 1,680원"],
                   en=["Japan's 1971 Cup Noodle seafood, made in Thailand", "Crab stick, squid and egg in a pork-seafood broth", "71 g, 320 kcal, 1,516 mg sodium; ₩1,680"]),
       reviews=[("해물러버", 4, 1, "국물이 부드럽고 건더기가 알차요. 익숙한 그 맛.", "Soft broth, decent toppings — exactly the taste you remember."),
                ("편의점탐험", 4, 1, "1,680원이면 편의점 컵라면보다 비싸지만 해물 국물은 확실해요.", "Pricier than a Korean cup, but the seafood broth delivers."),
                ("짠맛주의", 3, 1, "국물은 다 마시지 마세요. 나트륨이 높아요.", "Do not drink all the broth — the sodium is high.")]),
  dict(id="mama-cup-shrimp-tomyum", ko="마마 컵 쉬림프 똠얌", en="MAMA Cup Shrimp Tom Yum",
       brand_ko="마마", brand_en="MAMA", cat="soup", formats=["cup"],
       poster="images/mama-cup-shrimp-tomyum.jpg", posterFrom="롯데마트 제품컷", tone="#B03A2E",
       taste=dict(heat=3, salt=5, savor=4, nutty=1, sweet=2, body=4, noodle=3, arom=5),
       price=dict(bag=None, cup=1580), released=None,
       desc=dict(
         ko="태국 타이프레지던트푸드의 대표 컵라면. 레몬그라스·카피르라임·고수 향에 새우 풍미를 얹은 똠얌 국물로, 맵고 신맛이 또렷하다. 70g 317kcal·나트륨 1,350mg. 롯데마트 1,580원.",
         en="The flagship cup from Thailand's Thai President Foods. A tom yum broth of lemongrass, kaffir lime and coriander with shrimp, sharp with heat and sourness. 70 g, 317 kcal, 1,350 mg sodium. ₩1,580 at Lotte Mart.",
         zh="泰国Thai President Foods的代表杯面。柠檬草、卡菲尔青柠、香菜香气搭配虾味的冬阴功汤，辣与酸都很鲜明。70g、317kcal、钠1,350mg。乐天玛特1,580韩元。",
         ja="タイのタイ・プレジデントフーズを代表するカップ麺。レモングラス、カフィアライム、パクチーの香りにエビの旨みを重ねたトムヤムスープで、辛さと酸味がはっきりしている。70g・317kcal・ナトリウム1,350mg。ロッテマート1,580ウォン。",
         th="คัพบะหมี่เรือธงของไทยประธาน Foods น้ำซุปต้มยำกลิ่นตะไคร้ ใบมะกรูด ผักชี กับรสกุ้ง เผ็ดและเปรี้ยวชัดเจน 70 กรัม 317 กิโลแคลอรี โซเดียม 1,350 มก. โลต้มาร์ท 1,580 วอน",
         vi="Cốc mì chủ lực của Thai President Foods. Nước dùng tom yum thơm sả, lá chanh kaffir, rau mùi cùng vị tôm, cay và chua rõ rệt. 70 g, 317 kcal, natri 1.350 mg. Lotte Mart 1.580 won.",
         es="El vaso insignia de Thai President Foods. Caldo tom yum con hierba limón, lima kaffir y cilantro y sabor a gamba, con picante y acidez marcados. 70 g, 317 kcal, 1.350 mg de sodio. 1.580 wones en Lotte Mart."),
       points=dict(ko=["레몬그라스·카피르라임 향의 태국 똠얌", "맵고 신맛이 또렷한 새우 국물", "70g 317kcal·나트륨 1,350mg, 1,580원"],
                   en=["Thai tom yum with lemongrass and kaffir lime", "Shrimp broth that is both hot and sour", "70 g, 317 kcal, 1,350 mg sodium; ₩1,580"]),
       reviews=[("태국여행자", 5, 3, "똠얌 향이 진짜예요. 라임 향이 코로 확 올라와요.", "The tom yum aroma is real — lime hits the nose first."),
                ("해장러", 3, 3, "신맛이 강해서 호불호가 갈릴 듯요.", "The sourness is strong, so it divides people."),
                ("매운맛연구소", 4, 3, "한국 라면과 다른 결의 매운맛이에요. 국물이 가벼워요.", "A different kind of heat from Korean ramyun, and a lighter broth.")]),
  dict(id="gs25-myeonwang", ko="유어스 면왕", en="Yours Myeonwang",
       brand_ko="GS25", brand_en="GS25", cat="soup", formats=["cup"],
       poster="images/gs25-myeonwang.jpg", posterFrom="GS25 보도사진", tone="#D35400",
       taste=dict(heat=2, salt=5, savor=4, nutty=2, sweet=1, body=4, noodle=3, arom=3),
       price=dict(bag=None, cup=990), released="2023-11-22",
       desc=dict(
         ko="GS25가 2023년 11월 22일 내놓은 PB 컵라면. 소컵(86g)보다 22% 많은 105g을 담고도 990원으로 1,000원 아래를 지켜 ‘슈링크플레이션 역주행’으로 불렸다. 쇠고기 국물에 고기·표고·당근·파 건더기를 넣었다. 105g 485kcal·나트륨 1,790mg.",
         en="A GS25 own-brand cup launched on 22 November 2023. It packs 105 g — 22% more than a standard small cup (86 g) — for ₩990, staying under a thousand won and earning the nickname 'shrinkflation in reverse'. Beef broth with meat, shiitake, carrot and scallion. 105 g, 485 kcal, 1,790 mg sodium.",
         zh="GS25于2023年11月22日推出的自有品牌杯面。容量105g，比普通小杯（86g）多22%，价格仍为990韩元，被称为“反向缩水式通胀”。牛肉汤底配肉、香菇、胡萝卜、葱。105g、485kcal、钠1,790mg。",
         ja="GS25が2023年11月22日に発売したPBカップ麺。小カップ（86g）より22%多い105gを入れながら990ウォンと1,000ウォン未満を守り、「逆シュリンクフレーション」と呼ばれた。牛肉スープに肉、椎茸、にんじん、ねぎ。105g・485kcal・ナトリウム1,790mg。",
         th="คัพบะหมี่แบรนด์ของ GS25 เปิดตัว 22 พฤศจิกายน 2023 บรรจุ 105 กรัม มากกว่าถ้วยเล็กทั่วไป (86 กรัม) 22% แต่ราคา 990 วอน ต่ำกว่าพันวอน จึงถูกเรียกว่า 'シュリンクフレーションย้อนศร' น้ำซุปเนื้อกับเนื้อวัว เห็ดหอม แครอท ต้นหอม 105 กรัม 485 กิโลแคลอรี โซเดียม 1,790 มก.",
         vi="Cốc mì nhãn riêng của GS25 ra ngày 22/11/2023. Chứa 105 g, nhiều hơn 22% so với cốc nhỏ thường (86 g) mà vẫn 990 won, dưới mức 1.000 won, nên được gọi là 'lạm phát thu nhỏ ngược chiều'. Nước dùng bò với thịt, nấm hương, cà rốt, hành lá. 105 g, 485 kcal, natri 1.790 mg.",
         es="Vaso de marca propia de GS25 lanzado el 22 de noviembre de 2023. Lleva 105 g, un 22 % más que un vaso pequeño normal (86 g), por 990 wones, por debajo de mil, y lo llamaron 'inflación a la inversa'. Caldo de res con carne, shiitake, zanahoria y cebolleta. 105 g, 485 kcal, 1.790 mg de sodio."),
       points=dict(ko=["소컵보다 22% 많은 105g, 990원", "쇠고기 국물에 고기·표고·당근 건더기", "105g 485kcal·나트륨 1,790mg"],
                   en=["105 g for ₩990 — 22% more than a small cup", "Beef broth with meat, shiitake and carrot", "105 g, 485 kcal, 1,790 mg sodium"]),
       reviews=[("가성비헌터", 5, 2, "천 원 안쪽에 이 중량이면 최고예요. 국물도 무난해요.", "Best weight under a thousand won, and the broth is fine."),
                ("야식탐험가", 3, 2, "면이 조금 불어요. 대신 양은 진짜 많아요.", "The noodles soften a little, but the portion is genuinely big."),
                ("짠맛주의", 3, 2, "국물은 반만. 나트륨이 높은 편이에요.", "Half the broth only — the sodium runs high.")]),
  dict(id="theborn-baek-jjajang-cup", ko="백종원의 빽짜장 용기면", en="Baek's Jjajang Cup",
       brand_ko="더본코리아", brand_en="TheBorn Korea", cat="jjajang", formats=["cup"],
       poster="images/theborn-baek-jjajang-cup.jpg", posterFrom="CU 제품컷", tone="#C8A415",
       taste=dict(heat=1, salt=4, savor=5, nutty=4, sweet=3, body=4, noodle=3, arom=3),
       price=dict(bag=None, cup=2000), released="2026-06",
       desc=dict(
         ko="더본코리아가 유통하고 오뚜기가 만든 빽짜장의 용기면. 2026년 6월부터 CU에서 2,000원에 판매한다. 액체 춘장스프와 유성스프, 완두콩·건파 건더기로 구성돼 물을 버리지 않고 전자레인지 4분 30초(1,000W)에 조리한 뒤 비벼 먹는다. 115g 480kcal·나트륨 1,090mg.",
         en="The cup version of Baek Jjajang, distributed by TheBorn Korea and made by Ottogi, sold at CU from June 2026 for ₩2,000. A liquid chunjang sauce, an oil sachet and pea-scallion flakes; no draining — microwave 4 min 30 s at 1,000 W, then stir. 115 g, 480 kcal, 1,090 mg sodium.",
         zh="由TheBorn Korea流通、不倒翁制造的“白钟元炸酱”杯面。2026年6月起在CU以2,000韩元销售。液态春酱、香油包与豌豆、干葱，无需倒水，微波炉1,000W加热4分30秒后拌匀。115g、480kcal、钠1,090mg。",
         ja="TheBorn Koreaが販売し、オットギが製造するベクチャジャンのカップ版。2026年6月からCUで2,000ウォン。液状チュンジャンソース、香味油、えんどう豆と乾燥ねぎ。湯切り不要でレンジ1,000W・4分30秒加熱して混ぜる。115g・480kcal・ナトリウム1,090mg。",
         th="คัพของแพ็กจาจัง แบรนด์ TheBorn Korea ผลิตโดยออตโตกิ ขายที่ CU ตั้งแต่เดือนมิถุนายน 2026 ราคา 2,000 วอน มีซอสจาจังเหลว น้ำมันหอม และถั่วลันเตากับต้นหอมแห้ง ไม่ต้องเทน้ำออก อุ่นไมโครเวฟ 1,000 วัตต์ 4 นาที 30 วินาที แล้วคลุก 115 กรัม 480 กิโลแคลอรี โซเดียม 1,090 มก.",
         vi="Bản cốc của Baek Jjajang, TheBorn Korea phân phối, Ottogi sản xuất, bán tại CU từ tháng 6/2026 giá 2.000 won. Sốt chunjang lỏng, gói dầu, đậu Hà Lan và hành khô; không cần chắt nước, quay lò 1.000 W trong 4 phút 30 giây rồi trộn. 115 g, 480 kcal, natri 1.090 mg.",
         es="La versión en vaso del Baek Jjajang, distribuido por TheBorn Korea y fabricado por Ottogi, a la venta en CU desde junio de 2026 por 2.000 wones. Salsa chunjang líquida, sobre de aceite y guisantes con cebolleta seca; sin escurrir, 4 min 30 s de microondas a 1.000 W y mezclar. 115 g, 480 kcal, 1.090 mg de sodio."),
       points=dict(ko=["액체 춘장스프로 진한 불맛", "물 버리지 않고 전자레인지 4분 30초", "115g 480kcal·나트륨 1,090mg, 2,000원"],
                   en=["Liquid chunjang sauce for a deep roasted flavour", "No draining — 4 min 30 s in the microwave", "115 g, 480 kcal, 1,090 mg sodium; ₩2,000"]),
       reviews=[("짜장러버", 4, 1, "액체스프라 확실히 진해요. 완두콩이 씹는 맛을 살려요.", "The liquid sauce is noticeably deeper, and the peas add bite."),
                ("가성비헌터", 3, 1, "2,000원은 좀 세요. 2+1 할 때 사세요.", "₩2,000 is steep — buy it on 2+1."),
                ("전자레인지파", 5, 1, "물 버리는 번거로움이 없어서 회사에서 먹기 딱이에요.", "No draining fuss, so it is perfect at the office.")]),
  dict(id="cu-chocobi-jjajang", ko="초코비의 짜장라면", en="Chocobi Jjajang Ramyun",
       brand_ko="CU", brand_en="CU", cat="jjajang", formats=["cup"],
       poster="images/cu-chocobi-jjajang.jpg", posterFrom="CU 제품컷", tone="#5B8C2A",
       taste=dict(heat=1, salt=4, savor=4, nutty=3, sweet=3, body=3, noodle=3, arom=2),
       price=dict(bag=None, cup=1800), released="2025-04",
       desc=dict(
         ko="CU와 짱구는 못말려가 손잡은 두 번째 라면으로, 팔도가 만들었다. 초코비 캐릭터를 올린 짜장 컵라면에 짱구 얼굴 모양 어묵이 들어간다. 3분 30초 불린 뒤 물을 빼고 분말 짜장을 비빈다. 105g 485kcal·나트륨 1,140mg. CU 1,800원.",
         en="The second Crayon Shin-chan cup from CU, made by Paldo. A jjajang cup with the Chocobi character on the lid, plus fish cakes shaped like Shin-chan's face. Soak 3 min 30 s, drain, then stir in the powder sauce. 105 g, 485 kcal, 1,140 mg sodium. ₩1,800 at CU.",
         zh="CU与《蜡笔小新》合作的第二款面，由八道制造。盖上是巧克力比角色的炸酱杯面，里面有小白新脸形鱼糕。泡3分30秒后倒水，拌入炸酱粉。105g、485kcal、钠1,140mg。CU 1,800韩元。",
         ja="CUとクレヨンしんちゃんの第2弾カップ麺で、パルドが製造。チョコビのキャラクターをあしらったジャージャー麺のカップに、しんちゃんの顔形かまぼこが入る。3分30秒戻して湯を切り、粉チュンジャンを混ぜる。105g・485kcal・ナトリウム1,140mg。CU 1,800ウォン。",
         th="คัพที่ CU ร่วมกับชินจัง ผลิตโดยพัลโด เป็นคัพจาจังที่มีตัวละครโชโคบีบนฝา พร้อมลูกชิ้นปลารูปหน้าชินจัง แช่น้ำร้อน 3 นาที 30 วินาที เทน้ำออก แล้วคลุกผงจาจัง 105 กรัม 485 กิโลแคลอรี โซเดียม 1,140 มก. CU 1,800 วอน",
         vi="Cốc thứ hai của CU hợp tác Shin-cậu bé bút chì, do Paldo sản xuất. Cốc jjajang in hình Chocobi, kèm chả cá hình mặt Shin. Ngâm 3 phút 30 giây, chắt nước rồi trộn bột sốt. 105 g, 485 kcal, natri 1.140 mg. 1.800 won tại CU.",
         es="El segundo vaso de CU con Shin-chan, fabricado por Paldo. Vaso de jjajang con el personaje Chocobi en la tapa y palitos de pescado con la cara de Shin. Remojar 3 min 30 s, escurrir y mezclar la salsa en polvo. 105 g, 485 kcal, 1.140 mg de sodio. 1.800 wones en CU."),
       points=dict(ko=["짱구 얼굴 모양 어묵이 들어간 짜장 컵", "분말 짜장이 뭉치지 않고 잘 풀린다", "105g 485kcal·나트륨 1,140mg, 1,800원"],
                   en=["Jjajang cup with Shin-chan shaped fish cakes", "The powder sauce dissolves cleanly", "105 g, 485 kcal, 1,140 mg sodium; ₩1,800"]),
       reviews=[("짱구팬", 4, 1, "어묵 찾는 재미가 있어요. 맛은 평범한 짜장.", "Fun hunting the fish cakes; the taste is a plain jjajang."),
                ("짜장러버", 3, 1, "짜파게티보다 짜장 맛이 살짝 약해요.", "The jjajang tastes a bit lighter than Jjapagetti."),
                ("편의점탐험", 3, 1, "아이들이 좋아할 만한 구성이에요.", "The kind of thing kids will love.")]),
  dict(id="cu-heundungi-white-soup", ko="흰둥이 흰국물라면", en="Shiro White Broth Ramyun",
       brand_ko="CU", brand_en="CU", cat="soup", formats=["cup"],
       poster="images/cu-heundungi-white-soup.jpg", posterFrom="CU 제품컷", tone="#E8D46B",
       taste=dict(heat=1, salt=5, savor=3, nutty=3, sweet=1, body=4, noodle=3, arom=2),
       price=dict(bag=None, cup=1800), released="2025-05",
       desc=dict(
         ko="짱구는 못말려 콜라보 세 번째 컵라면으로, 팔도가 만들고 CU에서 판다. 맑고 뽀얀 돼지·닭 국물에 짱구 모양 어묵(3.3%)과 청경채가 들어간 순한 국물형이다. 110g 495kcal·나트륨 1,830mg. CU 1,800원.",
         en="The third Crayon Shin-chan cup, made by Paldo and sold at CU. A mild soup — clear pork and chicken broth with Shin-chan shaped fish cakes (3.3%) and bok choy. 110 g, 495 kcal, 1,830 mg sodium. ₩1,800 at CU.",
         zh="《蜡笔小新》合作第三款杯面，八道制造、CU销售。清亮的猪鸡白汤配小新脸形鱼糕（3.3%）与青江菜，口味清爽。110g、495kcal、钠1,830mg。CU 1,800韩元。",
         ja="クレヨンしんちゃんコラボ第3弾のカップ麺。パルド製造・CU販売。澄んだ豚と鶏の白湯スープに、しんちゃん顔のかまぼこ（3.3%）と青梗菜を合わせたやさしい味。110g・495kcal・ナトリウム1,830mg。CU 1,800ウォン。",
         th="คัพชินจังรุ่นที่ 3 ผลิตโดยพัลโด ขายที่ CU น้ำซุปหมูและไก่ใสรสอ่อน พร้อมลูกชิ้นปลารูปหน้าชินจัง (3.3%) และผักกวางตุ้ง 110 กรัม 495 กิโลแคลอรี โซเดียม 1,830 มก. CU 1,800 วอน",
         vi="Cốc Shin-cậu bé bút chì thứ ba, Paldo sản xuất, bán tại CU. Nước dùng trong từ thịt heo và gà, chả cá hình mặt Shin (3,3%) và cải thìa, vị nhẹ. 110 g, 495 kcal, natri 1.830 mg. 1.800 won tại CU.",
         es="El tercer vaso de Shin-chan, fabricado por Paldo y vendido en CU. Caldo suave y claro de cerdo y pollo con palitos de pescado con la cara de Shin (3,3 %) y bok choy. 110 g, 495 kcal, 1.830 mg de sodio. 1.800 wones en CU."),
       points=dict(ko=["뽀얀 돼지·닭 국물의 순한 맛", "짱구 모양 어묵 3.3%와 청경채", "110g 495kcal·나트륨 1,830mg, 1,800원"],
                   en=["Mild, milky pork-and-chicken broth", "Shin-chan fish cakes (3.3%) and bok choy", "110 g, 495 kcal, 1,830 mg sodium; ₩1,800"]),
       reviews=[("순한맛파", 4, 1, "맵지 않아서 아이도 잘 먹어요. 국물이 담백해요.", "Not spicy at all, so my kid eats it. The broth is clean."),
                ("국물파", 3, 1, "조금 밍밍해요. 후추를 넣으면 좋아요.", "A little bland — a pinch of pepper helps."),
                ("짱구팬", 4, 1, "어묵 모양 찾는 재미로 먹어요.", "I buy it for the fish-cake shapes.")]),
  dict(id="samlip-myeongin-udon", ko="삼립 하이면 명인우동", en="Samlip Haimyeon Myeongin Udon",
       brand_ko="삼립", brand_en="Samlip", cat="soup", formats=["cup"],
       poster="images/samlip-myeongin-udon.jpg", posterFrom="이마트24 제품컷", tone="#7A5230",
       taste=dict(heat=1, salt=5, savor=4, nutty=2, sweet=2, body=3, noodle=4, arom=2),
       price=dict(bag=None, cup=3800), released=None,
       desc=dict(
         ko="삼립이 ‘47년 전통’을 내세우는 냉장 우동 용기. 굵은 가락 우동면과 간장 기반 소스, 유부·어묵·튀김볼 건더기가 들어간다. 표시선까지 물을 붓고 전자레인지 3분~3분 30초 돌린 뒤 건더기를 넣는다. 211g 330kcal·나트륨 2,230mg. 이마트24 3,800원(2026-12 기준 2+1).",
         en="Samlip's chilled udon bowl, sold on a '47 years' claim. Thick udon noodles with a soy-based sauce and toppings of fried tofu, fish cake and fried balls. Fill to the line, microwave 3–3 min 30 s, then add the toppings. 211 g, 330 kcal, 2,230 mg sodium. ₩3,800 at Emart24 (2+1 in December 2026).",
         zh="三立主打“47年传统”的冷藏乌冬碗。粗乌冬面配酱油基底的酱汁与油豆腐、鱼糕、炸丸子。注水至刻度线，微波3～3分30秒后加入配料。211g、330kcal、钠2,230mg。易买得24 3,800韩元（2026年12月为2+1）。",
         ja="サムリップが「47年の伝統」を掲げる冷蔵うどんのカップ。太いうどん麺にしょうゆベースのタレ、油揚げ・かまぼこ・揚げ玉が入る。線まで湯を注ぎ、レンジ3分〜3分30秒加熱してから具を入れる。211g・330kcal・ナトリウム2,230mg。イーマート24 3,800ウォン（2026年12月は2+1）。",
         th="อูด้งแช่เย็นถ้วยของซัมลิปที่โฆษณาว่า '47 ปี' เส้นอูด้งหนากับซอสซีอิ๊ว ใส่เต้าหู้ทอด ลูกชิ้นปลา และทอดกรอบ เติมน้ำถึงขีด อุ่นไมโครเวฟ 3-3 นาที 30 วินาที แล้วใส่เครื่อง 211 กรัม 330 กิโลแคลอรี โซเดียม 2,230 มก. อีมาร์ท24 3,800 วอน (ธันวาคม 2026 มี 2+1)",
         vi="Cốc udon mát của Samlip, quảng cáo '47 năm truyền thống'. Sợi udon dày với sốt nền xì dầu, đậu phụ chiên, chả cá và viên chiên. Rót nước đến vạch, quay lò 3–3 phút 30 giây rồi cho nhân. 211 g, 330 kcal, natri 2.230 mg. 3.800 won tại Emart24 (tháng 12/2026 có 2+1).",
         es="Cuenco de udon refrigerado de Samlip, con el reclamo de '47 años'. Fideo udon grueso con salsa de soja y toppings de tofu frito, palito de pescado y bolitas fritas. Llenar hasta la marca, 3–3 min 30 s de microondas y añadir los toppings. 211 g, 330 kcal, 2.230 mg de sodio. 3.800 wones en Emart24 (2+1 en diciembre de 2026)."),
       points=dict(ko=["굵은 가락 우동면과 간장 소스", "유부·어묵·튀김볼 건더기", "211g 330kcal, 이마트24 3,800원"],
                   en=["Thick udon noodles with a soy sauce", "Fried tofu, fish cake and fried balls", "211 g, 330 kcal; ₩3,800 at Emart24"]),
       reviews=[("우동러버", 4, 1, "면이 진짜 우동이에요. 편의점 우동 중 제일 쫄깃해요.", "The noodle is real udon — the chewiest of the convenience-store ones."),
                ("짠맛주의", 2, 1, "국물이 많이 짜요. 물을 더 넣었어요.", "The broth is very salty; I added more water."),
                ("야식탐험가", 4, 1, "3,800원이지만 2+1 하면 괜찮아요.", "₩3,800 is a lot, but the 2+1 makes it fair.")]),
  dict(id="cj-gome-jungwha-jjamppong", ko="고메 중화짬뽕", en="Gome Jungwha Jjamppong",
       brand_ko="CJ제일제당", brand_en="CJ CheilJedang", cat="soup", formats=["cup"],
       poster="images/cj-gome-jungwha-jjamppong.jpg", posterFrom="코스트코 제품컷", tone="#111111",
       taste=dict(heat=3, salt=5, savor=5, nutty=3, sweet=2, body=4, noodle=4, arom=4),
       price=dict(bag=None, cup=2988), released=None,
       desc=dict(
         ko="CJ제일제당 고메의 냉동 즉석면. 생면을 데쳐 얼큰한 중화짬뽕 국물에 넣어 끓이는 방식으로, 해물과 고기에서 우린 국물에 불맛을 입혔다. 1인분 326g 464kcal·나트륨 2,340mg(1일 기준치 117%). 6개입 17,930원(개당 2,988원).",
         en="CJ CheilJedang's frozen Gome noodle. Fresh noodles are boiled and finished in a hot jungwha jjamppong broth built on seafood and meat with a roasted note. One serving 326 g, 464 kcal, 2,340 mg sodium (117% of the daily reference). ₩17,930 for six (₩2,988 each).",
         zh="CJ第一制糖“Gome”冷冻即食面。鲜面煮好后放入香辣中华炒码面汤中，汤以海鲜与肉熬成并带锅气。1人份326g、464kcal、钠2,340mg（为每日参考值的117%）。6入17,930韩元（每份2,988韩元）。",
         ja="CJ第一製糖「コメ」の冷凍即席麺。生麺をゆで、海鮮と肉の旨みに香ばしさを加えた辛口チャンポンスープで仕上げる。1食326g・464kcal・ナトリウム2,340mg（1日基準値の117%）。6食17,930ウォン（1食2,988ウォン）。",
         th="บะหมี่แช่แข็งของโกเมะ CJ ใช้เส้นสดลวกแล้วใส่ในน้ำซุปจัมปงจีนเผ็ด ที่เคี่ยวจากอาหารทะเลและเนื้อกับกลิ่นคั่ว 1 ที่ 326 กรัม 464 กิโลแคลอรี โซเดียม 2,340 มก. (117% ของเกณฑ์ต่อวัน) 6 ที่ 17,930 วอน (ที่ละ 2,988 วอน)",
         vi="Mì đông lạnh Gome của CJ. Mì tươi trụng rồi hoàn thành trong nước dùng jjamppong Trung Hoa cay, nấu từ hải sản và thịt với hương rang. Một phần 326 g, 464 kcal, natri 2.340 mg (117% mức tham chiếu ngày). 6 phần 17.930 won (2.988 won/phần).",
         es="Fideo congelado Gome de CJ. El fideo fresco se cuece y se termina en un caldo jjamppong chino picante de marisco y carne con nota tostada. Una ración de 326 g, 464 kcal, 2.340 mg de sodio (117 % de la referencia diaria). 17.930 wones por seis (2.988 cada uno)."),
       points=dict(ko=["생면을 쓴 냉동 짬뽕", "해물·고기 국물에 입힌 불맛", "326g 464kcal·나트륨 2,340mg, 개당 2,988원"],
                   en=["Frozen jjamppong with fresh noodles", "Seafood-and-meat broth with a roasted edge", "326 g, 464 kcal, 2,340 mg sodium; ₩2,988 each"]),
       reviews=[("짬뽕러버", 5, 3, "중국집 짬뽕에 가까워요. 면이 확실히 다르네요.", "Closer to a restaurant bowl — the noodle really is different."),
                ("가성비헌터", 3, 3, "한 그릇 3천 원이면 배달 짬뽕이 낫지 않나 싶어요.", "At ₩3,000 a bowl I start thinking about delivery jjamppong."),
                ("해장러", 4, 3, "국물이 얼큰해서 해장에 좋아요.", "The broth is hot enough to fix a hangover.")]),
]

NAMES = {
  "indomie-migoreng": ("Indomie 干拌面", "インドミー ミーゴレン", "อินโดมี หมี่โกเรง", "Indomie Mi Goreng", "Indomie Mi Goreng"),
  "nissin-cupnoodle-seafood": ("日清 杯面 海鲜味", "日清カップヌードル シーフード", "นิสชิน คัพนู้ดเดิล ซีฟู้ด", "Nissin Cup Noodle hải sản", "Nissin Cup Noodle marisco"),
  "mama-cup-shrimp-tomyum": ("MAMA 杯面 冬阴功虾味", "MAMA カップ トムヤムシュリンプ", "MAMA คัพ กุ้งต้มยำ", "MAMA cốc tôm tom yum", "MAMA vaso gambas tom yum"),
  "gs25-myeonwang": ("Yours 面王", "ユアーズ 麺王", "ยัวร์ส เมี่ยนวัง", "Yours Myeonwang", "Yours Myeonwang"),
  "theborn-baek-jjajang-cup": ("白钟元 炸酱杯面", "ベク・チャジャン カップ", "แพ็กจาจัง คัพ", "Baek Jjajang cốc", "Baek Jjajang vaso"),
  "cu-chocobi-jjajang": ("巧克力比 炸酱面", "チョコビ ジャージャー麺", "โชโคบี จาจังรามยอน", "Chocobi jjajang", "Chocobi jjajang"),
  "cu-heundungi-white-soup": ("小白 白汤拉面", "シロ 白湯ラーメン", "ชิโร ราเมนน้ำซุปขาว", "Shiro ramyun nước dùng trắng", "Shiro ramyun caldo blanco"),
  "samlip-myeongin-udon": ("三立 名人乌冬", "サムリップ 名人うどん", "ซัมลิป อูด้งเมียงอิน", "Samlip udon Myeongin", "Samlip udon Myeongin"),
  "cj-gome-jungwha-jjamppong": ("Gome 中华炒码面", "コメ 中華チャンポン", "โกเมะ จัมปงจีน", "Gome jjamppong Trung Hoa", "Gome jjamppong chino"),
}

BRANDS = {
  "인도미": ("Indomie", "インドミー", "อินโดมี", "Indomie", "Indomie"),
  "닛신": ("日清", "日清", "นิสชิน", "Nissin", "Nissin"),
  "마마": ("MAMA", "MAMA", "MAMA", "MAMA", "MAMA"),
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
    inserts = "\n".join(seed_item(it, 413 + i) for i, it in enumerate(ITEMS))
    at = seed.index("\ncommit;")
    seed = seed[:at] + "\n" + inserts + seed[at:]
    seed = seed.replace("기본 412종 시드 (v31: 신규 9종 추가)", "기본 421종 시드 (v32: 신규 9종 추가)")
    io.open(WEB + "/supabase/seed.sql", "w", encoding="utf-8").write(seed)
    print("done", len(ITEMS))


main()
