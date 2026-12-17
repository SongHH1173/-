# -*- coding: utf-8 -*-
"""v31 신규 9종을 app.js / i18n.js / supabase/seed.sql 에 동시에 넣는다.
값은 2026-12-17 확인분(제조사·판매처 고시, 식품영양성분 DB, 편의점 공식 가격)만 쓴다.
확인되지 않은 나트륨은 설명에 넣지 않아 NUTRI 에서 비운다.
"""
import io, json

WEB = "."

ITEMS = [
  dict(id="isdg-junghwabang-malat", ko="중화방 마라탕", en="Junghwabang Malatang",
       brand_ko="ISDG", brand_en="ISDG", cat="soup", formats=["cup"],
       poster="images/isdg-junghwabang-malat.jpg", posterFrom="코코네몰 제품컷", tone="#C0271F",
       taste=dict(heat=4, salt=5, savor=4, nutty=2, sweet=1, body=3, noodle=4, arom=5),
       price=dict(bag=None, cup=2900), released="2026-11-11",
       desc=dict(
         ko="일본에서 품절 대란을 일으킨 ISDG 중화방 마라탕을 2026년 11월 11일 세븐일레븐이 국내 오프라인 단독으로 들여온 컵라면. 밀가루 면 대신 고구마 전분 당면을 써 쫄깃하고, 두반장·산초·팔각·계피를 조합한 얼얼한 마라 국물에 유바·청경채·양배추 건더기를 넣었다. 88g 331kcal. 세븐일레븐 2,900원. 나트륨은 국내 표기가 확인되지 않아 비웠다.",
         en="ISDG's Malatang, a sell-out hit in Japan, came to 7-Eleven Korea on 11 November 2026 as an offline exclusive. Sweet-potato glass noodles instead of wheat, a numbing mala broth of doubanjiang, Sichuan pepper, star anise and cinnamon, with tofu skin, bok choy and cabbage. 88 g, 331 kcal. ₩2,900. Sodium is left blank because no Korean label figure was found.",
         zh="在日本引发抢购的ISDG中华坊麻辣烫，2026年11月11日由7-ELEVEN在韩国线下独家引进。用红薯淀粉粉条代替小麦面，汤底以豆瓣酱、花椒、八角、桂皮调出麻辣味，配油豆腐皮、青江菜和卷心菜。88g、331kcal。7-ELEVEN 2,900韩元。韩国标示的钠含量未确认，故留空。",
         ja="日本で品切れ騒動になったISDG中華坊麻辣湯を、2026年11月11日にセブン-イレブンが韓国でオフライン限定発売。小麦麺の代わりに春雨を使い、豆板醤・花椒・八角・シナモンを合わせたしびれる麻辣スープに、湯葉・青梗菜・キャベツを加えた。88g・331kcal。2,900ウォン。韓国表示のナトリウムは未確認のため空欄。",
         th="หม่าล่าทังจงฮวาบังของ ISDG ที่โด่งดังจนของหมดในญี่ปุ่น เข้าเซเว่น-อีเลฟเว่นเกาหลีแบบออฟไลน์เอ็กซ์คลูซีฟเมื่อ 11 พฤศจิกายน 2026 ใช้เส้นหวายมันเทศแทนเส้นแป้งสาลี น้ำซุปหม่าล่าเผ็ดชาจากเต้าบ้านเจียง พริกเสฉวน โป๊ยกั๊ก และอบเชย พร้อมฟองเต้าหู้ ผักกวางตุ้ง และกะหล่ำปลี 88 กรัม 331 กิโลแคลอรี 2,900 วอน ไม่พบค่าโซเดียมบนฉลากเกาหลีจึงเว้นไว้",
         vi="Malatang Junghwabang của ISDG, món từng cháy hàng ở Nhật, về 7-Eleven Hàn Quốc từ 11/11/2026 theo hình thức độc quyền tại cửa hàng. Dùng miến dong khoai lang thay mì bột mì, nước dùng mala tê cay từ tương đậu, hạt tiêu Tứ Xuyên, hồi và quế, kèm váng đậu, cải thìa và bắp cải. 88 g, 331 kcal. 2.900 won. Không thấy nhãn natri Hàn Quốc nên để trống.",
         es="El Malatang Junghwabang de ISDG, éxito de ventas en Japón, llegó a 7-Eleven Corea el 11 de noviembre de 2026 en exclusiva en tienda. Fideos de almidón de boniato en lugar de trigo, caldo mala con doubanjiang, pimienta de Sichuan, anís estrellado y canela, con piel de tofu, bok choy y col. 88 g, 331 kcal. 2.900 wones. Sin dato de sodio en la etiqueta coreana."),
       points=dict(ko=["고구마 전분 당면의 쫄깃한 식감", "두반장·산초·팔각의 얼얼한 마라 국물", "88g 331kcal, 세븐일레븐 2,900원"],
                   en=["Chewy sweet-potato glass noodles", "Numbing mala broth with doubanjiang and Sichuan pepper", "88 g, 331 kcal; ₩2,900 at 7-Eleven"]),
       reviews=[("마라중독", 5, 3, "얼얼함이 진짜 마라탕이에요. 당면이라 더 쫄깃해요.", "The numbing heat is the real thing, and the glass noodles are chewier."),
                ("편의점탐험", 4, 3, "2,900원은 조금 비싸지만 한 번은 먹어볼 만해요.", "₩2,900 is steep, but worth trying once."),
                ("맵찔이", 3, 3, "맵기 조절이 안 돼서 물을 많이 넣었어요.", "There is no heat control, so I added extra water.")]),
  dict(id="gs25-sagol-carbonara", ko="사골까르보나라", en="Sagol Carbonara",
       brand_ko="GS25", brand_en="GS25", cat="stir", formats=["cup"],
       poster="images/gs25-sagol-carbonara.jpg", posterFrom="GS25 신상 이미지", tone="#E0A21A",
       taste=dict(heat=1, salt=5, savor=5, nutty=4, sweet=2, body=5, noodle=2, arom=3),
       price=dict(bag=None, cup=4200), released="2026-11-26",
       desc=dict(
         ko="GS25가 2026년 11월 26일 낸 전자레인지 간편식. 사리곰탕 국물에 우유와 체다치즈를 넣어 졸여 먹는 SNS 레시피 '사골 까르보나라'를 완제품으로 옮겼다. 오뚜기 라면사리 110g에 사골소스·체다치즈 한 장·건파가 들어 있고, 물을 남겨 비빈 뒤 전자레인지에 30초 더 돌려 치즈를 녹인다. 169g 631kcal·나트륨 1,180mg. GS25 4,200원.",
         en="A microwave meal from GS25 launched on 26 November 2026. It turns the social-media recipe 'sagol carbonara' — sari-gomtang broth simmered with milk and cheddar — into a ready product: Ottogi ramen noodles (110 g), a beef-bone sauce, one slice of cheddar and dried scallion. Keep a little water, mix, then microwave 30 seconds more to melt the cheese. 169 g, 631 kcal, 1,180 mg sodium. ₩4,200 at GS25.",
         zh="GS25于2026年11月26日推出的微波速食。把SNS上流行的“牛骨卡邦尼”做法——用牛骨汤加牛奶和切达奶酪收汁——做成成品：不倒翁拉面面饼110g、牛骨酱、切达奶酪一片和干葱。留少量水拌匀后，再微波30秒融化奶酪。169g、631kcal、钠1,180mg。GS25 4,200韩元。",
         ja="GS25が2026年11月26日に発売した電子レンジ調理の簡便食。牛骨スープに牛乳とチェダーチーズを加えて煮るSNSレシピ「サゴルカルボナーラ」を商品化した。オットギのラーメン麺110gに牛骨ソース、チェダーチーズ1枚、乾燥ネギ。水を少し残して和え、レンジで30秒追加热してチーズを溶かす。169g・631kcal・ナトリウム1,180mg。4,200ウォン。",
         th="อาหาร microwaves จาก GS25 เปิดตัว 26 พฤศจิกายน 2026 นำสูตรจากโซเชียล 'ซากลคาร์โบนารา' ที่เคี่ยวน้ำซุปกระดูกวัวกับนมและชีสเชดดาร์มาทำเป็นสินค้าสำเร็จ มีเส้นราเมนออตโตกิ 110 กรัม ซอสกระดูกวัว ชีสเชดดาร์หนึ่งแผ่น และต้นหอมแห้ง เก็บน้ำไว้เล็กน้อย คลุกแล้วเข้าไมโครเวฟอีก 30 วินาที 169 กรัม 631 กิโลแคลอรี โซเดียม 1,180 มก. 4,200 วอน",
         vi="Món ăn liền lò vi sóng của GS25 ra ngày 26/11/2026. Công thức mạng xã hội 'carbonara xương ống' — nước dùng sari-gomtang hầm với sữa và phô mai cheddar — được làm thành sản phẩm: mì Ottogi 110 g, sốt xương ống, một lát cheddar và hành khô. Giữ lại ít nước, trộn rồi quay thêm 30 giây. 169 g, 631 kcal, natri 1.180 mg. 4.200 won.",
         es="Plato para microondas de GS25 lanzado el 26 de noviembre de 2026. Convierte la receta viral 'carbonara de hueso' — caldo sari-gomtang con leche y cheddar — en producto listo: fideos Ottogi de 110 g, salsa de hueso, una loncha de cheddar y cebolleta seca. Deja algo de agua, mezcla y calienta 30 segundos más. 169 g, 631 kcal, 1.180 mg de sodio. 4.200 wones."),
       points=dict(ko=["사골 국물에 우유·체다치즈를 더한 꾸덕한 맛", "라면사리 110g과 치즈 한 장 구성", "169g 631kcal·나트륨 1,180mg, 4,200원"],
                   en=["Beef-bone broth with milk and cheddar", "110 g ramen noodles plus a slice of cheese", "169 g, 631 kcal, 1,180 mg sodium; ₩4,200"]),
       reviews=[("사리곰탕팬", 4, 3, "첫입은 사리곰탕, 뒤에 치즈가 와요. 꾸덕해요.", "Starts like sari-gomtang, then the cheese arrives — nicely thick."),
                ("가성비헌터", 3, 3, "4,200원이면 큰컵 두 개인데… 맛은 특이해요.", "₩4,200 buys two big cups; the flavour is unusual though."),
                ("치즈러버", 3, 3, "치즈가 한 장뿐이라 반은 사골맛만 나요.", "Only one slice, so half the bowl tastes just of beef bone.")]),
  dict(id="baekje-eolkeun-rice-noodle", ko="백제 얼큰한맛 쌀국수", en="Baekje Spicy Rice Noodle",
       brand_ko="백제", brand_en="Baekje", cat="soup", formats=["cup"],
       poster="images/baekje-eolkeun-rice-noodle.jpg", posterFrom="에누리 제품컷", tone="#B02A20",
       taste=dict(heat=3, salt=5, savor=4, nutty=2, sweet=1, body=3, noodle=3, arom=3),
       price=dict(bag=None, cup=2000), released=None,
       desc=dict(
         ko="백제물산이 만드는 쌀국수 중 얼큰한맛. 쌀가루 함량을 높인 부드러운 쌀소면에 고춧가루의 칼칼한 국물을 더해 끓는 물만 부으면 되는 컵 제품이다. 90g 350kcal·나트륨 1,880mg. CU 2,000원, 15개 18,700원(개당 1,247원).",
         en="The spicy version of Baekje's rice noodle cup. A soft rice noodle with a high rice-flour content in a sharp chilli broth — just add boiling water. 90 g, 350 kcal, 1,880 mg sodium. ₩2,000 at CU, or ₩18,700 for fifteen (₩1,247 each).",
         zh="百济物产的香辣味米粉。提高米粉含量的柔软米粉配辣椒粉的辛辣汤头，只需注入开水即可。90g、350kcal、钠1,880mg。CU 2,000韩元，15个18,700韩元（每个1,247韩元）。",
         ja="ペクジェ物産のフォーの辛口。米粉比率を高めたやわらかい米麺に唐辛子のピリ辛スープを合わせ、お湯を注ぐだけで完成。90g・350kcal・ナトリウム1,880mg。CU 2,000ウォン、15個18,700ウォン（1個1,247ウォン）。",
         th="ก๋วยเตี๋ยวเส้นข้าวรสเผ็ดของแพ็กเจ เส้นข้าวนุ่มที่เพิ่มสัดส่วนแป้งข้าวกับน้ำซุปพริกเผ็ดร้อน ใส่น้ำร้อนก็พร้อมกิน 90 กรัม 350 กิโลแคลอรี โซเดียม 1,880 มก. CU 2,000 วอน หรือ 15 ถ้วย 18,700 วอน (ถ้วยละ 1,247 วอน)",
         vi="Phở cay của Baekje. Sợi bánh phở mềm với tỷ lệ bột gạo cao trong nước dùng cay từ ớt bột, chỉ cần rót nước sôi. 90 g, 350 kcal, natri 1.880 mg. 2.000 won tại CU, 15 cốc 18.700 won (1.247 won/cốc).",
         es="La versión picante del fideo de arroz de Baekje. Fideo suave con alto contenido de harina de arroz en caldo de chile, solo hay que añadir agua hirviendo. 90 g, 350 kcal, 1.880 mg de sodio. 2.000 wones en CU, 18.700 por quince (1.247 cada uno)."),
       points=dict(ko=["쌀가루 함량을 높인 부드러운 쌀소면", "고춧가루의 칼칼한 국물", "90g 350kcal·나트륨 1,880mg, CU 2,000원"],
                   en=["Soft rice noodles with extra rice flour", "Sharp chilli broth", "90 g, 350 kcal, 1,880 mg sodium; ₩2,000 at CU"]),
       reviews=[("쌀국수러버", 4, 2, "칼칼해서 해장으로 좋아요. 면이 부드러워요.", "Sharp enough for a hangover; the noodles are soft."),
                ("편의점단골", 4, 2, "2,000원에 이 정도면 훌륭해요.", "Great value at ₩2,000."),
                ("면러버", 3, 2, "쌀면이라 쫄깃함은 없어요. 국물이 짜요.", "Rice noodles mean no chew, and the broth is salty.")]),
  dict(id="yaeju-omachi-beef-cup", ko="오마치 소고기 소컵", en="Omachi Beef Small Cup",
       brand_ko="오마치", brand_en="Omachi", cat="soup", formats=["cup"],
       poster="images/yaeju-omachi-beef-cup.jpg", posterFrom="CU 제품컷", tone="#B3202A",
       taste=dict(heat=1, salt=4, savor=4, nutty=2, sweet=2, body=3, noodle=4, arom=2),
       price=dict(bag=None, cup=1500), released="2026-09",
       desc=dict(
         ko="베트남 오마치의 소고기맛 소컵으로, 예주가 들여와 CU가 2026년 9월부터 판매한다. 진하고 깊은 우육탕 스타일 소고기 육수에 감자 전분을 넣어 탱글한 면을 썼다. 65g 284kcal·나트륨 1,310mg. CU 1,500원.",
         en="Omachi's beef cup from Vietnam, imported by Yaeju and sold at CU since September 2026. A deep beef-broth style soup with potato-starch noodles for a springy bite. 65 g, 284 kcal, 1,310 mg sodium. ₩1,500 at CU.",
         zh="越南Omachi牛肉小杯，由Yaeju进口，CU自2026年9月起销售。浓郁的牛肉汤风味，加入土豆淀粉使面条弹牙。65g、284kcal、钠1,310mg。CU 1,500韩元。",
         ja="ベトナム・オマチの牛肉小カップ。エジュが輸入し、CUが2026年9月から販売。濃厚な牛肉スープにじゃがいもでん粉を加えた弾力のある麺。65g・284kcal・ナトリウム1,310mg。1,500ウォン。",
         th="ถ้วยเล็กเนื้อวัวของ Omachi จากเวียดนาม นำเข้าโดยแยจู ขายที่ CU ตั้งแต่กันยายน 2026 น้ำซุปเนื้อวัวเข้มข้น เส้นผสมแป้งมันฝรั่งให้หนึบ 65 กรัม 284 กิโลแคลอรี โซเดียม 1,310 มก. 1,500 วอน",
         vi="Cốc nhỏ thịt bò Omachi của Việt Nam, do Yaeju nhập và CU bán từ tháng 9/2026. Nước dùng thịt bò đậm kiểu bò hầm, sợi mì có tinh bột khoai tây nên dai. 65 g, 284 kcal, natri 1.310 mg. 1.500 won.",
         es="Vaso pequeño de res de Omachi (Vietnam), importado por Yaeju y vendido en CU desde septiembre de 2026. Caldo profundo estilo carne guisada y fideo con almidón de patata, elástico. 65 g, 284 kcal, 1.310 mg de sodio. 1.500 wones."),
       points=dict(ko=["우육탕 스타일의 진한 소고기 육수", "감자 전분을 넣은 탱글한 면", "65g 284kcal·나트륨 1,310mg, 1,500원"],
                   en=["Deep beef-braise style broth", "Springy potato-starch noodles", "65 g, 284 kcal, 1,310 mg sodium; ₩1,500"]),
       reviews=[("베트남라면팬", 4, 2, "현지 오마치 맛이에요. 국물이 진해요.", "Tastes like Omachi in Vietnam — a deep broth."),
                ("소컵러버", 4, 2, "1,500원에 이 정도면 자주 살 것 같아요.", "At ₩1,500 I'll buy this often."),
                ("매운맛연구소", 2, 2, "거의 안 매워요. 매운 걸 기대하면 실망.", "Barely spicy — don't expect heat.")]),
  dict(id="yaeju-omachi-pork-cup", ko="오마치 돼지갈비 소컵", en="Omachi Pork Small Cup",
       brand_ko="오마치", brand_en="Omachi", cat="soup", formats=["cup"],
       poster="images/yaeju-omachi-pork-cup.jpg", posterFrom="CU 제품컷", tone="#C0398E",
       taste=dict(heat=1, salt=4, savor=4, nutty=2, sweet=3, body=3, noodle=5, arom=2),
       price=dict(bag=None, cup=1500), released="2026-09",
       desc=dict(
         ko="베트남 오마치의 돼지갈비맛 소컵으로, 예주가 들여와 CU가 2026년 9월부터 판매한다. 돼지갈비와 사골 육수를 푹 끓여 깊고 달큰한 맛을 냈고, 감자 전분과 계란을 넣은 탱글한 면을 썼다. 67g 305kcal. CU 1,500원. 나트륨은 포장 표기를 확인하지 못해 비웠다.",
         en="Omachi's pork-rib cup from Vietnam, imported by Yaeju and sold at CU since September 2026. Pork rib and beef-bone broth simmered deep and a little sweet, with potato starch and egg in a springy noodle. 67 g, 305 kcal. ₩1,500 at CU. Sodium is left blank because the label figure could not be confirmed.",
         zh="越南Omachi猪排骨小杯，由Yaeju进口，CU自2026年9月起销售。猪排骨与牛骨汤久煮，味道浓郁微甜，面条加入土豆淀粉和鸡蛋，弹牙。67g、305kcal。CU 1,500韩元。包装上的钠含量未能确认，故留空。",
         ja="ベトナム・オマチのポーク小カップ。エジュが輸入し、CUが2026年9月から販売。豚カルビと牛骨スープをじっくり煮て深く甘みのある味に、じゃがいもでん粉と卵を加えた弾力麺。67g・305kcal。1,500ウォン。ナトリウムは表示を確認できず空欄。",
         th="ถ้วยเล็กหมูของ Omachi จากเวียดนาม นำเข้าโดยแยจู ขายที่ CU ตั้งแต่กันยายน 2026 น้ำซุปซี่โครงหมูและกระดูกวัวเคี่ยวนาน รสเข้มอมหวาน เส้นผสมแป้งมันฝรั่งและไข่ 67 กรัม 305 กิโลแคลอรี 1,500 วอน ไม่สามารถยืนยันค่าโซเดียมบนฉลากจึงเว้นไว้",
         vi="Cốc nhỏ sườn heo Omachi của Việt Nam, Yaeju nhập và CU bán từ 9/2026. Nước dùng sườn heo và xương bò hầm kỹ, đậm và hơi ngọt, sợi mì có tinh bột khoai tây và trứng. 67 g, 305 kcal. 1.500 won. Không xác nhận được natri trên nhãn nên để trống.",
         es="Vaso pequeño de costilla de cerdo de Omachi (Vietnam), importado por Yaeju y vendido en CU desde septiembre de 2026. Caldo de costilla y hueso de res cocido largo, profundo y algo dulce, con almidón de patata y huevo en el fideo. 67 g, 305 kcal. 1.500 wones. Sodio sin confirmar."),
       points=dict(ko=["돼지갈비·사골 육수의 달큰한 맛", "감자 전분과 계란을 넣은 탱글한 면", "67g 305kcal, 1,500원"],
                   en=["Sweet-deep pork rib and beef bone broth", "Potato starch and egg noodle", "67 g, 305 kcal; ₩1,500"]),
       reviews=[("달큰매운맛", 4, 2, "은은하게 달아서 아이도 잘 먹어요.", "Mildly sweet — kids like it too."),
                ("면식감러", 5, 2, "면이 진짜 탱글탱글해요.", "The noodle is genuinely bouncy."),
                ("국물파", 3, 2, "조금 짜요. 물을 더 넣었어요.", "A bit salty; I added more water.")]),
  dict(id="tanghwakungfu-mala-ramen", ko="탕화쿵푸 마라라멘", en="Tanghuo Kungfu Mala Ramen",
       brand_ko="탕화쿵푸", brand_en="Tanghuo Kungfu", cat="soup", formats=["cup"],
       poster="images/tanghwakungfu-mala-ramen.jpg", posterFrom="이마트24 제품컷", tone="#C02020",
       taste=dict(heat=4, salt=5, savor=5, nutty=3, sweet=1, body=5, noodle=4, arom=5),
       price=dict(bag=None, cup=4400), released="2025-11-21",
       desc=dict(
         ko="중국 마라탕 프랜차이즈 탕화쿵푸와 이마트24가 함께 낸 냉장 레토르트 마라라멘. 마라탕 국물에 생면을 넣어 먹는 방식으로, 매콤하고 알싸한 국물과 다양한 토핑이 들어 있다. 전자레인지로만 조리한다. 154g 470kcal. 이마트24 4,400원, 2+1 행사.",
         en="A chilled retort mala ramen from the Chinese malatang chain Tanghuo Kungfu and Emart24. Malatang broth with fresh noodles and a mix of toppings — spicy, numbing and rich. Microwave only. 154 g, 470 kcal. ₩4,400 at Emart24, often on 2+1.",
         zh="中国麻辣烫连锁汤火功夫与易买得24合作的冷藏即食麻辣拉面。在麻辣烫汤底中加入生面，香辣麻口，配料丰富。仅可微波加热。154g、470kcal。易买得24 4,400韩元，常有2+1活动。",
         ja="中国の麻辣湯チェーン、タンファクンフーとイーマート24が共同で出した冷蔵レトルトの麻辣ラーメン。麻辣湯スープに生麺を入れて食べる形式で、辛くしびれるスープと具材が入る。電子レンジ調理のみ。154g・470kcal。4,400ウォン、2+1セールも。",
         th="มาม่าหม่าล่าแบบเรทอร์ตแช่เย็นจากเครือหม่าล่าทังจีน ถังฮัวกงฟู ร่วมกับอีมาร์ท24 น้ำซุปหม่าล่ากับเส้นสดและเครื่องเคียงหลากหลาย เผ็ดชาเข้มข้น อุ่นไมโครเวฟเท่านั้น 154 กรัม 470 กิโลแคลอรี 4,400 วอน มักมีโปร 2+1",
         vi="Mì mala retort lạnh của chuỗi malatang Trung Quốc Tanghuo Kungfu và Emart24. Nước dùng malatang với mì tươi và nhiều topping, cay tê đậm. Chỉ dùng lò vi sóng. 154 g, 470 kcal. 4.400 won, thường có 2+1.",
         es="Ramen mala retort refrigerado de la cadena china Tanghuo Kungfu y Emart24. Caldo de malatang con fideos frescos y toppings variados, picante y aromático. Solo microondas. 154 g, 470 kcal. 4.400 wones, a menudo 2+1."),
       points=dict(ko=["마라탕 국물에 생면을 넣은 구성", "매콤하고 알싸한 마라 국물", "154g 470kcal, 이마트24 4,400원"],
                   en=["Malatang broth with fresh noodles", "Spicy, numbing mala broth", "154 g, 470 kcal; ₩4,400 at Emart24"]),
       reviews=[("마라성지", 5, 3, "전문점 마라탕 맛이에요. 면이 진짜 라멘 같아요.", "Tastes like a malatang restaurant; the noodle is proper ramen."),
                ("전자레인지필수", 3, 3, "전자레인지 없으면 못 먹어요. 참고하세요.", "You need a microwave — be warned."),
                ("가성비헌터", 3, 3, "4,400원은 비싸요. 2+1 할 때 사세요.", "₩4,400 is pricey; buy on 2+1.")]),
  dict(id="tanghwakungfu-mala-bokkeum", ko="탕화쿵푸 마라볶음면", en="Tanghuo Kungfu Mala Stir Noodle",
       brand_ko="탕화쿵푸", brand_en="Tanghuo Kungfu", cat="stir", formats=["cup"],
       poster="images/tanghwakungfu-mala-bokkeum.jpg", posterFrom="이마트24 제품컷", tone="#2B2B2B",
       taste=dict(heat=4, salt=5, savor=5, nutty=3, sweet=1, body=5, noodle=4, arom=5),
       price=dict(bag=None, cup=4400), released="2025-11-21",
       desc=dict(
         ko="탕화쿵푸와 이마트24의 냉장 레토르트 마라볶음면. 물을 따로 넣지 않고 용기 안의 요리수와 소스만으로 볶아내 마라샹궈에 가까운 진한 맛을 낸다. 전자레인지로만 조리한다. 324g 593kcal. 이마트24 4,400원, 2+1 행사.",
         en="A chilled retort mala stir noodle from Tanghuo Kungfu and Emart24. No added water — it steams and tosses in its own cooking liquid and sauce for a deep, mala-xiangguo-like flavour. Microwave only. 324 g, 593 kcal. ₩4,400 at Emart24, often on 2+1.",
         zh="汤火功夫与易买得24的冷藏即食麻辣拌面。不加额外的水，只用容器内的料理水和酱料拌炒，味道接近麻辣香锅。仅可微波加热。324g、593kcal。易买得24 4,400韩元，常有2+1活动。",
         ja="タンファクンフーとイーマート24の冷蔵レトルト麻辣焼きそば。水を足さず、容器内の調理水とソースだけで炒め、麻辣香鍋に近い濃い味に。電子レンジ調理のみ。324g・593kcal。4,400ウォン、2+1セールも。",
         th="บะหมี่ผัดหม่าล่าแบบเรทอร์ตแช่เย็นจากถังฮัวกงฟูและอีมาร์ท24 ไม่เติมน้ำ ใช้ของเหลวในถ้วยและซอสผัดให้รสเข้มคล้ายหม่าล่าเซียงกัว อุ่นไมโครเวฟเท่านั้น 324 กรัม 593 กิโลแคลอรี 4,400 วอน",
         vi="Mì xào mala retort lạnh của Tanghuo Kungfu và Emart24. Không thêm nước, chỉ dùng nước nấu và sốt trong hộp để xào, vị đậm gần mala xiangguo. Chỉ lò vi sóng. 324 g, 593 kcal. 4.400 won.",
         es="Fideo salteado mala retort de Tanghuo Kungfu y Emart24. Sin añadir agua: se saltea con su propio líquido y salsa, con sabor profundo tipo mala xiangguo. Solo microondas. 324 g, 593 kcal. 4.400 wones."),
       points=dict(ko=["물 없이 볶아내는 마라샹궈 스타일", "진하고 얼얼한 마라 소스", "324g 593kcal, 이마트24 4,400원"],
                   en=["Mala-xiangguo style, no added water", "Deep, numbing mala sauce", "324 g, 593 kcal; ₩4,400 at Emart24"]),
       reviews=[("마라샹궈팬", 5, 3, "볶음면이라 국물보다 진해요. 최고!", "Stirred, so deeper than the soup version — excellent."),
                ("양많이", 4, 3, "324g이라 양이 많아요. 둘이 먹어도 돼요.", "324 g is a big portion — enough for two."),
                ("전자레인지필수", 3, 3, "전자레인지 필수예요. 매장에서 먹기 편해요.", "Microwave only; easiest to eat in store.")]),
  dict(id="kkondae-gosaron", ko="라면꼰대X삼다수 고사롱라면", en="Kkondae x Samdasoo Gosaron Ramyun",
       brand_ko="CJ ENM", brand_en="CJ ENM", cat="soup", formats=["bag"],
       poster="images/kkondae-gosaron.jpg", posterFrom="쿠팡 제품컷", tone="#B32020",
       taste=dict(heat=2, salt=4, savor=4, nutty=2, sweet=1, body=3, noodle=3, arom=4),
       price=dict(bag=1220, cup=None), released="2025-11-13",
       desc=dict(
         ko="유튜브 '라면꼰대'와 제주삼다수가 함께 만든 한정판 봉지라면. 제주 고사리를 넣고, 삼다수 500ml 한 병을 부으면 물 조절이 필요 없도록 맞췄다. 고사리가 씹히는 구수한 육수가 특징이다. 114.6g 488kcal·나트륨 1,828mg. 4개 4,880원(개당 1,220원), 이마트·SSG닷컴.",
         en="A limited bag ramyun from the YouTube show 'Ramyeon Kkondae' and Jeju Samdasoo. It uses Jeju fern and is built so one 500 ml bottle of Samdasoo needs no measuring. A savoury broth with bits of fern. 114.6 g, 488 kcal, 1,828 mg sodium. ₩4,880 for four (₩1,220 each) at E-mart and SSG.",
         zh="YouTube节目《拉面老顽固》与济州三多水合作的限量袋面。加入济州蕨菜，倒入一瓶500ml三多水即可，无需量水。汤头带蕨菜的口感和清香。114.6g、488kcal、钠1,828mg。4包4,880韩元（每包1,220韩元），易买得与SSG。",
         ja="YouTube『ラーメンこんだて』と済州三多水の限定袋麺。済州のワラビを入れ、三多水500ml一本を注ぐだけで水加減が不要。ワラビの食感と香ばしいスープ。114.6g・488kcal・ナトリウム1,828mg。4袋4,880ウォン（1袋1,220ウォン）。",
         th="บะหมี่ซองลิมิเต็ดจากรายการยูทูบ 'ราเมนคนดแท' กับซัมดาซูเชจู ใส่ผักกูดเชจูและออกแบบให้เทน้ำซัมดาซูขวด 500 มล. หนึ่งขวดโดยไม่ต้องตวง น้ำซุปหอมมันพร้อมเนื้อผักกูด 114.6 กรัม 488 กิโลแคลอรี โซเดียม 1,828 มก. 4 ซอง 4,880 วอน (ซองละ 1,220 วอน)",
         vi="Mì gói giới hạn của show YouTube 'Ramyeon Kkondae' và Samdasoo Jeju. Dùng rau dớn Jeju, chỉ cần đổ một chai Samdasoo 500 ml là không phải đong nước. Nước dùng bùi, có rau dớn. 114.6 g, 488 kcal, natri 1.828 mg. 4 gói 4.880 won (1.220 won/gói).",
         es="Ramyun en sobre limitado del programa 'Ramyeon Kkondae' y Samdasoo de Jeju. Lleva helecho de Jeju y está pensado para una botella de 500 ml de Samdasoo sin medir agua. Caldo sabroso con trozos de helecho. 114.6 g, 488 kcal, 1.828 mg de sodio. 4.880 wones por cuatro (1.220 cada uno)."),
       points=dict(ko=["제주 고사리를 넣은 구수한 육수", "삼다수 500ml 한 병으로 물 조절 끝", "114.6g 488kcal·나트륨 1,828mg, 개당 1,220원"],
                   en=["Savoury broth with Jeju fern", "One 500 ml Samdasoo bottle, no measuring", "114.6 g, 488 kcal, 1,828 mg sodium; ₩1,220 each"]),
       reviews=[("라면꼰대팬", 4, 2, "고사리 향이 은근히 좋아요. 국물이 구수해요.", "The fern aroma is subtle and the broth is savoury."),
                ("캠퍼", 4, 2, "물병 하나만 있으면 돼서 캠핑에 좋아요.", "One water bottle is all it takes — great for camping."),
                ("짠맛주의", 3, 2, "나트륨이 높아요. 국물은 조금만.", "High sodium — go easy on the broth.")]),
  dict(id="choe-spicy-cream-jjamppong", ko="최현석셰프 매운크림짬뽕", en="Chef Choi Spicy Cream Jjamppong",
       brand_ko="이마트24", brand_en="Emart24", cat="soup", formats=["cup"],
       poster="images/choe-spicy-cream-jjamppong.jpg", posterFrom="이마트24 제품컷", tone="#C02020",
       taste=dict(heat=4, salt=5, savor=4, nutty=3, sweet=2, body=4, noodle=3, arom=4),
       price=dict(bag=None, cup=1800), released="2025-11-26",
       desc=dict(
         ko="이마트24가 최현석 셰프와 함께 낸 매운크림짬뽕 컵. 얼큰한 짬뽕에 크림 별첨스프를 더해 매운맛을 부드럽게 감싼다. 전자레인지 2분 조리 뒤 별첨스프를 넣고 비빈다. 110g 470kcal. 이마트24 1,800원.",
         en="Emart24's spicy cream jjamppong cup with chef Choi Hyeonseok. A hot jjamppong base softened by a separate cream sachet stirred in after cooking. Microwave for two minutes, then add the cream. 110 g, 470 kcal. ₩1,800 at Emart24.",
         zh="易买得24与崔贤锡主厨合作的香辣奶油炒码面杯。在辛辣炒码面上加入奶油附赠酱包，辣味更柔和。微波2分钟后加入奶油包拌匀。110g、470kcal。易买得24 1,800韩元。",
         ja="イーマート24がチェ・ヒョンソクシェフと出した辛口クリームチャンポンのカップ。辛いチャンポンに別添のクリームを加えて辛さをまろやかに。レンジ2分後、クリームを入れて混ぜる。110g・470kcal。1,800ウォン。",
         th="ถ้วยจัมปงครีมเผ็ดของอีมาร์ท24 ร่วมกับเชฟชเวฮยอนซอก จัมปงเผ็ดกับซองครีมแยกที่ใส่ทีหลังเพื่อลดความเผ็ด อุ่นไมโครเวฟ 2 นาทีแล้วผสมครีม 110 กรัม 470 กิโลแคลอรี 1,800 วอน",
         vi="Cốc jjamppong kem cay của Emart24 hợp tác đầu bếp Choi Hyeonseok. Nền jjamppong cay, gói kem riêng cho vào sau khi nấu để dịu cay. Quay 2 phút rồi trộn kem. 110 g, 470 kcal. 1.800 won.",
         es="Vaso de jjamppong cremoso picante de Emart24 con el chef Choi Hyeonseok. Base picante suavizada con un sobre de crema que se añade al final. Dos minutos de microondas y mezclar. 110 g, 470 kcal. 1.800 wones."),
       points=dict(ko=["짬뽕 불향에 크림을 더한 맛", "전자레인지 2분, 별첨스프는 마지막에", "110g 470kcal, 이마트24 1,800원"],
                   en=["Jjamppong fire with a cream finish", "Two minutes in the microwave; cream goes in last", "110 g, 470 kcal; ₩1,800 at Emart24"]),
       reviews=[("크림짬뽕팬", 4, 2, "크림 넣으니 매운맛이 부드러워져요.", "The cream tames the heat nicely."),
                ("해장러", 3, 2, "국물이 짜요. 밥 말아 먹기 좋아요.", "The broth is salty — good with rice."),
                ("매운맛연구소", 4, 2, "짬뽕 향은 진한데 크림이 좀 느끼해요.", "Deep jjamppong aroma, though the cream gets rich.")]),
]

NAMES = {
  "isdg-junghwabang-malat": ("中华坊 麻辣烫", "中華坊 麻辣湯", "จงฮวาบัง หม่าล่าทัง", "Malatang Trung Hoa Phường", "Malatang Junghwabang"),
  "gs25-sagol-carbonara": ("牛骨卡邦尼", "サゴルカルボナーラ", "ซากลคาร์โบนารา", "Carbonara xương ống", "Carbonara de hueso"),
  "baekje-eolkeun-rice-noodle": ("百济 香辣米粉", "ペクジェ 辛口フォー", "เป็กเจ ก๋วยเตี๋ยวเส้นข้าวเผ็ด", "Phở cay Baekje", "Fideo de arroz picante Baekje"),
  "yaeju-omachi-beef-cup": ("Omachi 牛肉小杯", "オマチ 牛肉小カップ", "Omachi ถ้วยเล็กเนื้อวัว", "Omachi cốc nhỏ thịt bò", "Omachi vaso pequeño de res"),
  "yaeju-omachi-pork-cup": ("Omachi 猪排骨小杯", "オマチ ポーク小カップ", "Omachi ถ้วยเล็กหมู", "Omachi cốc nhỏ thịt heo", "Omachi vaso pequeño de cerdo"),
  "tanghwakungfu-mala-ramen": ("汤火功夫 麻辣拉面", "タンファクンフー 麻辣ラーメン", "ถังฮัวกงฟู มะล่าราเมน", "Tanghuo Kungfu mì malatang", "Tanghuo Kungfu ramen mala"),
  "tanghwakungfu-mala-bokkeum": ("汤火功夫 麻辣拌面", "タンファクンフー 麻辣焼きそば", "ถังฮัวกงฟู บะหมี่ผัดหม่าล่า", "Tanghuo Kungfu mì xào mala", "Tanghuo Kungfu fideos salteados mala"),
  "kkondae-gosaron": ("拉面老顽固×三多水 高山蕨菜拉面", "ラーメンこんだて×三多水 コサロンラーメン", "ราเมนคนดแท x ซัมดาซู โคซารง", "Ramyeon Kkondae x Samdasoo Gosaron", "Ramyeon Kkondae x Samdasoo Gosaron"),
  "choe-spicy-cream-jjamppong": ("崔贤锡主厨 香辣奶油炒码面", "チェ・ヒョンソクシェフ 辛口クリームチャンポン", "เชฟชเวฮยอนซอก จัมปงครีมเผ็ด", "Chef Choi Hyeonseok jjamppong kem cay", "Jjamppong cremoso picante del chef Choi"),
}

BRANDS = {
  "ISDG": ("ISDG", "ISDG", "ISDG", "ISDG", "ISDG"),
  "오마치": ("Omachi", "オマチ", "Omachi", "Omachi", "Omachi"),
  "탕화쿵푸": ("汤火功夫", "タンファクンフー", "ถังฮัวกงฟู", "Tanghuo Kungfu", "Tanghuo Kungfu"),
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
    inserts = "\n".join(seed_item(it, 404 + i) for i, it in enumerate(ITEMS))
    at = seed.index("\ncommit;")
    seed = seed[:at] + "\n" + inserts + seed[at:]
    seed = seed.replace("기본 403종 시드 (v30: 신규 9종 추가)", "기본 412종 시드 (v31: 신규 9종 추가)")
    io.open(WEB + "/supabase/seed.sql", "w", encoding="utf-8").write(seed)
    print("done", len(ITEMS))


main()
