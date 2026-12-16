/* =========================================================
   라면도감 · Ramen Dex  — v2 data
   라면 37종: 실제 제품, 봉지/컵 형태, 8각 맛 지표, 가격 예시
   ========================================================= */
const AXES = [
  {k:"heat",  n:{ko:"매운맛",en:"Heat",zh:"辣度",ja:"辛さ",th:"ความเผ็ด",vi:"Độ cay",es:"Picante"},
               s:{ko:"매운맛",en:"Heat",zh:"辣",ja:"辛",th:"เผ็ด",vi:"Cay",es:"Picante"}},
  {k:"salt",  n:{ko:"짠맛",en:"Salt",zh:"咸味",ja:"しょっぱさ",th:"ความเค็ม",vi:"Vị mặn",es:"Salado"},
               s:{ko:"짠맛",en:"Salt",zh:"咸",ja:"塩",th:"เค็ม",vi:"Mặn",es:"Salado"}},
  {k:"savor", n:{ko:"감칠맛",en:"Umami",zh:"鲜味",ja:"うま味",th:"อูมามิ",vi:"Vị umami",es:"Umami"},
               s:{ko:"감칠",en:"Umami",zh:"鲜",ja:"うま味",th:"อูมามิ",vi:"Umami",es:"Umami"}},
  {k:"nutty", n:{ko:"고소함",en:"Nutty",zh:"坚果香",ja:"香ばしさ",th:"ความมันหอม",vi:"Vị bùi",es:"Nuez"},
               s:{ko:"고소",en:"Nutty",zh:"坚果",ja:"香ばし",th:"มันหอม",vi:"Bùi",es:"Nuez"}},
  {k:"sweet", n:{ko:"단맛",en:"Sweet",zh:"甜味",ja:"甘さ",th:"ความหวาน",vi:"Vị ngọt",es:"Dulce"},
               s:{ko:"단맛",en:"Sweet",zh:"甜",ja:"甘",th:"หวาน",vi:"Ngọt",es:"Dulce"}},
  {k:"body",  n:{ko:"진한 맛",en:"Body",zh:"浓郁",ja:"コク",th:"รสเข้มข้น",vi:"Đậm đà",es:"Cuerpo"},
               s:{ko:"진함",en:"Body",zh:"浓",ja:"コク",th:"เข้มข้น",vi:"Đậm",es:"Cuerpo"}},
  {k:"noodle",n:{ko:"면 쫄깃함",en:"Chew",zh:"面条筋道",ja:"麺の弾力",th:"เส้นเหนียวนุ่ม",vi:"Độ dai sợi mì",es:"Textura"},
               s:{ko:"면",en:"Chew",zh:"面",ja:"麺",th:"เส้น",vi:"Mì",es:"Textura"}},
  {k:"arom",  n:{ko:"향신·알싸함",en:"Aroma",zh:"辛香",ja:"薬味・ピリ辛",th:"กลิ่นเครื่องเทศ",vi:"Thơm cay",es:"Especias"},
               s:{ko:"향신",en:"Aroma",zh:"香辛",ja:"薬味",th:"香料",vi:"Gia vị",es:"Especias"}}
];

const RAMEN = [
  {
    id:"shin", name:{ko:"신라면",en:"Shin Ramyun"}, brand:{ko:"농심",en:"Nongshim"},
    cat:"soup", formats:["bag","cup"],
    posterUrl:"images/shin.jpg",
    posterFrom:"농심몰", tone:"#C8102F",
    taste:{heat:4, salt:4, savor:4, nutty:3, sweet:1, body:4, noodle:3, arom:3},
    price:{bag:1000, cup:1500},
    desc:{ko:"국물 라면의 기준점. 쇠고기 육수에 고추장과 마늘을 얹은 얼큰한 국물이 ‘매운 라면’의 교과서처럼 남는다.",
          en:"The benchmark for Korean soup ramen — beefy broth with gochujang and garlic, the textbook definition of ‘spicy ramyun’."},
    points:{
      ko:["후추·마늘 향이 살아 있는 진한 쇠고기 국물","매운데 텁텁하지 않아 끝까지 숟가락이 간다","계란·파만 넣어도 완성되는 기본기"],
      en:["Deep beef broth with pepper and garlic up front","Spicy but never muddy — you keep going back for the spoon","Just an egg and some scallion and it is done"]},
    reviews:[
      {u:"김라면", s:5, sp:4, t:{ko:"국물이 진해서 밥 말아 먹으면 두 그릇이에요.",en:"Broth is so deep I add rice and end up eating two bowls."}},
      {u:"면치기장인", s:4, sp:4, t:{ko:"맵기가 딱 중간. 어디서 사도 실패가 없는 선택.",en:"Heat sits right in the middle — never a bad buy anywhere."}},
      {u:"야식탐험가", s:5, sp:5, t:{ko:"해외에서도 이 이름 하나면 통한다는 게 신기해요.",en:"Wild that this one name works overseas too."}}]
  },
  {
    id:"shin-red", name:{ko:"신라면 더 레드",en:"Shin Ramyun The Red"}, brand:{ko:"농심",en:"Nongshim"},
    cat:"soup", formats:["bag","cup"],
    posterUrl:"images/shin-red.jpg",
    posterFrom:"농심몰", tone:"#8E0E1C",
    taste:{heat:5, salt:4, savor:5, nutty:3, sweet:2, body:5, noodle:3, arom:4},
    price:{bag:1500, cup:1800},
    desc:{ko:"신라면의 국물을 더 진하고 더 맵게 끌어올린 상위 버전. 더 날카로운 고추 매운맛이 앞에 서고 진한 육수가 뒤를 받친다.",
          en:"Shin Ramyun pushed richer and hotter. A sharper chili heat leads, and a heavy beef broth holds it up."},
    points:{
      ko:["입 끝을 때리는 날카로운 고추 매운맛","국물이 진해 면발에 잘 붙는다","순한맛을 기대하고 먹으면 놀랄 수 있는 강도"],
      en:["A sharp chili heat that stings the tip of your tongue","Thick, clingy broth that coats the noodles","Much hotter than people expect from the name"]},
    reviews:[
      {u:"매운맛연구소", s:4, sp:5, t:{ko:"신라면이 순해 보일 정도예요. 국물은 확실히 더 진해요.",en:"Makes regular Shin taste mild. The broth is definitely deeper."}},
      {u:"숙취엔라면", s:4, sp:5, t:{ko:"다음 날 아침에 먹으면 얼굴이 확 깨요.",en:"Eat it the morning after and your face just wakes up."}},
      {u:"국물파", s:5, sp:4, t:{ko:"면보다 국물이 주인공인 라면.",en:"The broth is the star here, not the noodles."}}]
  },
  {
    id:"jin-spicy", name:{ko:"진라면 매운맛",en:"Jin Ramyun Spicy"}, brand:{ko:"오뚜기",en:"Ottogi"},
    cat:"soup", formats:["bag","cup"],
    posterUrl:"images/jin-spicy.jpg",
    posterFrom:"오뚜기몰", tone:"#D8431C",
    taste:{heat:3, salt:4, savor:4, nutty:2, sweet:2, body:3, noodle:3, arom:3},
    price:{bag:1000, cup:1300},
    desc:{ko:"매운맛을 부드럽게 다듬은 국물. 자극보다 감칠맛이 앞서서 매일 먹어도 질리지 않는 쪽에 가깝다.",
          en:"Heat rounded off until it is smooth. Savoury over sharp, the kind you can eat every day without tiring of it."},
    points:{
      ko:["고춧가루보다 감칠맛이 먼저 온다","맵기는 중간, 위로 갈수록 은근히 쌓인다","부대찌개·라볶이 베이스로도 잘 어울림"],
      en:["Savouriness arrives before the chili","Medium heat that quietly builds toward the end","Works as a base for budae-jjigae or rabokki"]},
    reviews:[
      {u:"오뚜기덕후", s:5, sp:3, t:{ko:"매일 먹어도 안 질리는 유일한 라면이에요.",en:"The only one I can eat daily without getting sick of it."}},
      {u:"자취요리사", s:4, sp:3, t:{ko:"여기에 치즈 한 장 올리면 그냥 끝.",en:"One slice of cheese on top and it is over."}},
      {u:"맵찔이", s:4, sp:2, t:{ko:"매운 것 못 먹어도 이 정도는 괜찮아요.",en:"Even I can handle this level and I am bad with spice."}}]
  },
  {
    id:"jin-mild", name:{ko:"진라면 순한맛",en:"Jin Ramyun Mild"}, brand:{ko:"오뚜기",en:"Ottogi"},
    cat:"soup", formats:["bag","cup"],
    posterUrl:"images/jin-mild.jpg",
    posterFrom:"오뚜기몰", tone:"#1E3F7C",
    taste:{heat:1, salt:3, savor:3, nutty:3, sweet:2, body:3, noodle:3, arom:2},
    price:{bag:1000, cup:1300},
    desc:{ko:"맵기를 거의 지운 대신 국물의 구수함을 남긴 버전. 아이부터 매운 것을 못 먹는 어른까지 같은 냄비를 쓸 수 있다.",
          en:"Almost no heat, all the savoury body left in. One pot works for kids and for adults who cannot do spice."},
    points:{
      ko:["고소한 국물에 매운맛은 거의 없다","면은 매운맛과 같은 쫄깃한 중간 굵기","국물에 밥 말아 먹기 좋은 담백함"],
      en:["Nutty broth with essentially no burn","Same springy mid-thickness noodle as the spicy one","Clean enough to pour over rice"]},
    reviews:[
      {u:"아이엄마", s:5, sp:1, t:{ko:"아이가 먹기에 딱 좋아요. 국물도 안 남겨요.",en:"Perfect for my kid — not a drop of broth left."}},
      {u:"위가약한사람", s:4, sp:1, t:{ko:"속이 편해서 야식으로 자주 먹어요.",en:"Easy on the stomach, so it is my usual late-night bowl."}},
      {u:"매운맛연구소", s:3, sp:2, t:{ko:"맵찔이 입문용으로는 최고, 저는 심심해요.",en:"Great starter bowl; a bit plain for me."}}]
  },
  {
    id:"buldak", name:{ko:"불닭볶음면",en:"Buldak Bokkeum Myeon"}, brand:{ko:"삼양",en:"Samyang"},
    cat:"stir", formats:["bag","cup"],
    posterUrl:"images/buldak.jpg",
    posterFrom:"삼양식품 공식몰", tone:"#17181A",
    taste:{heat:5, salt:3, savor:3, nutty:2, sweet:4, body:3, noodle:4, arom:3},
    price:{bag:1250, cup:1800},
    desc:{ko:"국물을 거의 남기지 않고 볶아 먹는 라면. 닭갈비 양념에 카라멜 향이 얹혀 단맛 다음에 화끈한 매운맛이 터진다.",
          en:"Stir-fried, barely any liquid. Dak-galbi seasoning with a caramel edge: sweetness first, then a hot punch."},
    points:{
      ko:["단맛 뒤에 오는 강한 고추 매운맛","국물형보다 쫄깃하고 굵은 면","치즈·마요·계란 노른자로 매운맛 조절 가능"],
      en:["Strong chili heat that lands after the sweetness","Thicker, chewier noodle than soup types","Cheese, mayo or an egg yolk tames it"]},
    reviews:[
      {u:"매운맛연구소", s:5, sp:5, t:{ko:"매운맛의 기준. 이거 먹고 다른 라면이 순해 보여요.",en:"The heat benchmark — everything else tastes mild after."}},
      {u:"치즈한장", s:4, sp:5, t:{ko:"모짜렐라 올려서 먹으면 매운맛이 반으로 줄어요.",en:"Melt mozzarella on top and the burn halves."}},
      {u:"해외친구", s:5, sp:5, t:{ko:"외국 친구들이 가장 먼저 찾는 라면이에요.",en:"The first ramen my foreign friends ask for."}}]
  },
  {
    id:"carbonara", name:{ko:"까르보불닭볶음면",en:"Carbonara Buldak"}, brand:{ko:"삼양",en:"Samyang"},
    cat:"stir", formats:["bag","cup"],
    posterUrl:"images/carbonara.jpg",
    posterFrom:"삼양식품 공식몰", tone:"#C98080",
    taste:{heat:4, salt:3, savor:4, nutty:3, sweet:3, body:5, noodle:4, arom:2},
    price:{bag:1700, cup:1800},
    desc:{ko:"불닭에 크림과 치즈를 더한 버전. 매운맛이 크림에 감겨 부드러워지고, 대신 느끼하게 진한 맛이 남는다.",
          en:"Buldak with cream and cheese. The heat gets wrapped up soft, leaving a rich, almost buttery finish."},
    points:{
      ko:["분말에 크림이 들어가 매운맛이 둥글게 감긴다","불닭 시리즈 중 가장 진한 맛","파슬리·후추를 조금 더하면 훨씬 좋아짐"],
      en:["Cream in the powder rounds the chili off","The richest of the Buldak line","A little parsley and black pepper lifts it"]},
    reviews:[
      {u:"크림러버", s:5, sp:4, t:{ko:"매운 거 못 먹는데 이건 계속 먹게 돼요.",en:"I cannot handle spice, yet I keep eating this."}},
      {u:"면치기장인", s:4, sp:4, t:{ko:"물 조절만 잘하면 진짜 크림 파스타 같아요.",en:"Nail the water amount and it tastes like cream pasta."}},
      {u:"매운맛연구소", s:4, sp:4, t:{ko:"불닭의 매운맛은 살아 있는데 훨씬 부드러워요.",en:"The Buldak burn is still there, just far softer."}}]
  },
  {
    id:"rose", name:{ko:"로제불닭볶음면",en:"Rosé Buldak"}, brand:{ko:"삼양",en:"Samyang"},
    cat:"stir", formats:["bag","cup"],
    releasedAt:"2021-10-01",
    posterUrl:"images/rose.jpg",
    posterFrom:"삼양식품 공식몰", tone:"#D0574F",
    taste:{heat:3, salt:3, savor:4, nutty:2, sweet:3, body:5, noodle:4, arom:3},
    price:{bag:1700, cup:1800},
    desc:{ko:"토마토의 산미와 크림을 함께 얹은 불닭. 매운맛을 크림이 감싸서 불닭 입문자에게 가장 무난한 쪽이다.",
          en:"Buldak with tomato acidity plus cream. The cream wraps the heat, making it the friendliest Buldak to start with."},
    points:{
      ko:["토마토 산미 + 크림의 조합","불닭 중 매운맛이 가장 낮은 편","소스가 진해 면에 잘 코팅된다"],
      en:["Tomato tang meets cream","The mildest heat in the Buldak family","Thick sauce that coats every strand"]},
    reviews:[
      {u:"신상헌터", s:5, sp:3, t:{ko:"신상 중에 제일 잘 나온 것 같아요. 토마토가 포인트.",en:"Best of the recent releases — the tomato is the point."}},
      {u:"파스타러", s:5, sp:3, t:{ko:"라면인데 파스타 먹는 기분이에요.",en:"It is ramen but it feels like pasta."}},
      {u:"맵찔이", s:4, sp:3, t:{ko:"불닭 처음 도전하는 사람에게 추천해요.",en:"My pick for anyone's first Buldak."}}]
  },
  {
    id:"jjapagetti", name:{ko:"짜파게티",en:"Jjapagetti"}, brand:{ko:"농심",en:"Nongshim"},
    cat:"jjajang", formats:["bag","cup"],
    posterUrl:"images/jjapagetti.jpg",
    posterFrom:"농심몰", tone:"#4A2C1A",
    taste:{heat:1, salt:4, savor:4, nutty:4, sweet:4, body:4, noodle:4, arom:2},
    price:{bag:1000, cup:1400},
    desc:{ko:"짜장 소스를 물에 풀어 볶아 먹는 라면. 달큰한 춘장 향과 감자·양파 조각이 씹히는 맛이 오랫동안 사랑받은 이유다.",
          en:"Black-bean sauce loosened in water, then stir-fried. Sweet chunjang aroma and bits of potato and onion explain its long reign."},
    points:{
      ko:["달큰한 춘장 향과 고소함","건더기(감자·양파)가 씹는 재미를 준다","밥에 얹어 먹는 ‘짜파밥’으로도 유명"],
      en:["Sweet-savoury chunjang aroma","Dried potato and onion give it something to chew","Famous as ‘jjapa-bap’ — served over rice"]},
    reviews:[
      {u:"짜장성애자", s:5, sp:1, t:{ko:"물 조절 실패하면 그날 하루가 무너져요. 그만큼 맛있어요.",en:"Get the water wrong and your day is ruined — that good."}},
      {u:"자취요리사", s:5, sp:1, t:{ko:"삼겹살 굽고 마지막에 볶으면 최고의 마무리.",en:"Grill pork belly, then fry this in the pan — perfect finish."}},
      {u:"해외친구", s:4, sp:1, t:{ko:"외국인 입맛에도 가장 무난했어요.",en:"The safest one for foreign palates too."}}]
  },
  {
    id:"jjapagetti-black", name:{ko:"짜파게티 더블랙",en:"Jjapagetti The Black"}, brand:{ko:"농심",en:"Nongshim"},
    cat:"jjajang", formats:["bag","cup"],
    posterUrl:"images/jjapagetti-black.jpg",
    posterFrom:"농심몰", tone:"#191310",
    taste:{heat:1, salt:4, savor:5, nutty:5, sweet:3, body:5, noodle:4, arom:2},
    price:{bag:1700, cup:1600},
    desc:{ko:"짜파게티를 더 진하고 더 고급스럽게 만든 버전. 춘장을 더 많이 넣고 면을 굵게 잡아 소스가 진하게 붙는다.",
          en:"A richer, dressier Jjapagetti: more chunjang, a thicker noodle, and sauce that clings hard."},
    points:{
      ko:["춘장 함량이 높아 훨씬 진한 짜장 맛","굵은 면에 소스가 두껍게 코팅된다","일반 짜파게티보다 달지 않고 묵직함"],
      en:["More chunjang — a deeper, darker sauce","Thick noodles hold a heavy coat of it","Less sweet, more weight than the original"]},
    reviews:[
      {u:"짜장성애자", s:5, sp:1, t:{ko:"원조보다 진해요. 밥 없이도 충분히 든든.",en:"Deeper than the original — filling without rice."}},
      {u:"신상헌터", s:4, sp:1, t:{ko:"가격이 좀 있지만 값은 해요.",en:"Costs more, but it earns it."}},
      {u:"면치기장인", s:4, sp:1, t:{ko:"면이 굵어서 호불호가 갈릴 수 있어요.",en:"The thick noodle will divide people."}}]
  },
  {
    id:"neoguri", name:{ko:"너구리",en:"Neoguri"}, brand:{ko:"농심",en:"Nongshim"},
    cat:"soup", formats:["bag","cup"],
    posterUrl:"images/neoguri.jpg",
    posterFrom:"농심몰", tone:"#B0121E",
    taste:{heat:2, salt:4, savor:4, nutty:2, sweet:1, body:4, noodle:5, arom:3},
    price:{bag:1150, cup:1500},
    desc:{ko:"굵고 넓적한 면이 인상적인 해물 국물 라면. 다시마와 미역이 들어가 국물이 시원하고, 면을 오래 끓여도 불지 않는다.",
          en:"Famous for its thick, wide noodle and seafood broth. Kelp and seaweed keep it clean-tasting, and the noodle survives a long boil."},
    points:{
      ko:["우동 같은 굵은 면의 씹는 맛","다시마·미역이 들어간 시원한 해물 국물","오래 끓여도 잘 불지 않는 편"],
      en:["Udon-like thick noodle with real chew","Clean seafood broth with kelp and seaweed","Holds up well to a long boil"]},
    reviews:[
      {u:"해물러버", s:5, sp:2, t:{ko:"국물이 진한데도 시원해서 끝까지 마시게 돼요.",en:"Rich yet clean — I drink the whole bowl."}},
      {u:"면치기장인", s:5, sp:2, t:{ko:"면 굵기 하나로 이 라면을 삽니다.",en:"I buy this for the noodle thickness alone."}},
      {u:"캠핑요리사", s:4, sp:3, t:{ko:"캠핑에서 끓이면 왜인지 더 맛있어요.",en:"Somehow better cooked at a campsite."}}]
  },
  {
    id:"ansung", name:{ko:"안성탕면",en:"Ansungtangmyun"}, brand:{ko:"농심",en:"Nongshim"},
    cat:"soup", formats:["bag","cup"],
    posterUrl:"images/ansung.jpg",
    posterFrom:"농심몰", tone:"#D98324",
    taste:{heat:2, salt:3, savor:4, nutty:2, sweet:1, body:3, noodle:3, arom:3},
    price:{bag:950, cup:1250},
    desc:{ko:"된장을 닮은 구수한 국물이 특징. 매운맛은 약하고, 후추와 마늘 향이 은은하게 올라오는 편안한 맛이다.",
          en:"A broth that leans on doenjang-like savouriness. Barely spicy, with a soft lift of pepper and garlic."},
    points:{
      ko:["된장 베이스의 구수하고 깊은 국물","매운맛이 약해 속이 편하다","후추 향이 은근히 매운맛을 대신한다"],
      en:["Doenjang-like depth in the broth","Low heat, easy on the stomach","Black pepper does the work the chili would"]},
    reviews:[
      {u:"국물파", s:4, sp:2, t:{ko:"맵지 않은데 국물이 밍밍하지 않아요. 그게 어려운 건데.",en:"Not spicy, yet never bland — harder than it sounds."}},
      {u:"아이엄마", s:5, sp:1, t:{ko:"온 가족이 같이 먹기 좋은 라면.",en:"Good one for the whole family."}},
      {u:"숙취엔라면", s:3, sp:2, t:{ko:"해장용으로는 살짝 약해요.",en:"A touch gentle for a hangover cure."}}]
  },
  {
    id:"bibim", name:{ko:"팔도비빔면",en:"Paldo Bibimmyeon"}, brand:{ko:"팔도",en:"Paldo"},
    cat:"mix", formats:["bag","cup"],
    posterUrl:"images/bibim.jpg",
    posterFrom:"팔도 공식 홈페이지", posterFit:"contain", tone:"#D31F2C",
    taste:{heat:3, salt:3, savor:2, nutty:2, sweet:5, body:2, noodle:2, arom:4},
    price:{bag:1000, cup:1300},
    desc:{ko:"여름이 오면 생각나는 비빔면의 원조. 새콤달콤한 양념에 가는 면이 어울려, 뜨거운 국물 없이도 입맛을 살린다.",
          en:"The original bibimmyeon, the one you crave in summer. Sweet-sour sauce and a thin noodle brighten the appetite without hot broth."},
    points:{
      ko:["새콤달콤한 고추장 양념","가는 면이 양념을 고루 입는다","삶아서 바로 찬물에 헹구는 게 핵심"],
      en:["Sweet-sour gochujang sauce","Thin noodles take the sauce evenly","Rinse in cold water right after boiling — that is the trick"]},
    reviews:[
      {u:"여름라면", s:5, sp:3, t:{ko:"7월에 이거 없으면 여름이 아니에요.",en:"Without this in July it is not summer."}},
      {u:"다이어트중", s:4, sp:3, t:{ko:"국물 없는 라면이라 부담이 덜해요.",en:"No broth, so it feels lighter."}},
      {u:"자취요리사", s:4, sp:3, t:{ko:"삶은 계란 하나 올리면 완벽.",en:"One boiled egg on top and it is perfect."}}]
  },
  {
    id:"jinbibim", name:{ko:"진비빔면",en:"Jin Bibimmyeon"}, brand:{ko:"오뚜기",en:"Ottogi"},
    cat:"mix", formats:["bag","cup"],
    posterUrl:"images/jinbibim.jpg",
    posterFrom:"오뚜기몰", tone:"#D8431C",
    taste:{heat:3, salt:3, savor:3, nutty:4, sweet:3, body:2, noodle:2, arom:3},
    price:{bag:1300, cup:1700},
    desc:{ko:"진라면 감성으로 만든 비빔면. 양념이 팔도비빔면보다 부드럽고, 고소한 감칠맛이 뒤에 남는다.",
          en:"A bibimmyeon in the Jin Ramyun spirit. Softer sauce than the classic, with a savoury nuttiness lingering behind."},
    points:{
      ko:["고소한 감칠맛이 살아 있다","매운맛이 부드럽고 산미가 은은함","양념이 진해 면에 잘 붙는다"],
      en:["A savoury, nutty finish","Gentle heat with a whisper of acidity","Thick sauce that sticks to the noodle"]},
    reviews:[
      {u:"신상헌터", s:4, sp:3, t:{ko:"팔도보다 순한데 고소함은 더해요.",en:"Milder than Paldo but nuttier."}},
      {u:"여름라면", s:5, sp:3, t:{ko:"양념이 부드러워서 매일 먹어도 좋아요.",en:"The sauce is soft enough to eat every day."}},
      {u:"비빔면덕후", s:3, sp:3, t:{ko:"익숙한 맛이라 새로울 건 없어요.",en:"Familiar taste — nothing new."}}]
  },
  {
    id:"yeol", name:{ko:"열라면",en:"Yeol Ramyun"}, brand:{ko:"오뚜기",en:"Ottogi"},
    cat:"soup", formats:["bag","cup"],
    posterUrl:"images/yeol.jpg",
    posterFrom:"오뚜기몰", tone:"#C80F19",
    taste:{heat:5, salt:4, savor:3, nutty:2, sweet:1, body:3, noodle:2, arom:4},
    price:{bag:1000, cup:1300},
    desc:{ko:"이름 그대로 ‘열’이 오르는 라면. 가는 면과 맑은 국물에 고추 매운맛이 정면으로 들어와, 매운 국물을 찾는 사람의 기본값이다.",
          en:"Heat in the name and on the tongue: thin noodles, clear broth, straight-ahead chili."},
    points:{
      ko:["국물형 중 가장 직관적으로 매운 편","가느다란 면이 국물을 빨리 머금는다","부대찌개·라볶이 양념 베이스로도 인기"],
      en:["The most straightforwardly hot soup ramyun","Thin noodles soak the broth fast","Popular as a base for budae-jjigae and rabokki"]},
    reviews:[
      {u:"매운맛연구소", s:4, sp:5, t:{ko:"불닭이 볶음이라면 이건 국물 매운맛의 정석이에요.",en:"Buldak is the stir-fry standard; this is the soup one."}},
      {u:"숙취엔라면", s:5, sp:5, t:{ko:"국물까지 다 마시면 속이 확 풀려요.",en:"Finish the broth and your stomach untangles."}},
      {u:"맵찔이", s:2, sp:5, t:{ko:"저는 국물 한 숟갈이 한계였어요.",en:"One spoon of broth was my limit."}}]
  },
  {
    id:"chamkkae", name:{ko:"참깨라면",en:"Chamkkae Ramyun"}, brand:{ko:"오뚜기",en:"Ottogi"},
    cat:"soup", formats:["bag","cup"],
    posterUrl:"images/chamkkae.jpg",
    posterFrom:"오뚜기몰", tone:"#D89A1E",
    taste:{heat:2, salt:3, savor:4, nutty:5, sweet:2, body:4, noodle:3, arom:4},
    price:{bag:1200, cup:1400},
    desc:{ko:"참깨가 든 작은 스프가 인상적인 라면. 고소한 향이 국물 전체를 감싸서, 매운맛보다 향으로 기억되는 쪽이다.",
          en:"Its little sesame packet is the signature. A nutty aroma wraps the whole bowl, so you remember the scent more than the heat."},
    points:{
      ko:["참깨 스프의 고소한 향","은은한 고추기름과 마늘의 조화","계란을 풀어 넣으면 향이 더 살아난다"],
      en:["Nutty sesame aroma from its own packet","Soft chili oil balanced with garlic","A beaten egg brings the aroma out further"]},
    reviews:[
      {u:"고소한게좋아", s:5, sp:2, t:{ko:"참깨 향 때문에 다른 라면으로 못 갈아타요.",en:"The sesame keeps me from switching brands."}},
      {u:"국물파", s:4, sp:2, t:{ko:"맵지 않은데 향이 진해서 좋아요.",en:"Not spicy, but the aroma is strong."}},
      {u:"야식탐험가", s:3, sp:2, t:{ko:"호불호 갈리는 향이에요. 저는 좋아요.",en:"Divisive aroma. I like it."}}]
  },
  {
    id:"samyang", name:{ko:"삼양라면",en:"Samyang Ramyun"}, brand:{ko:"삼양",en:"Samyang"},
    cat:"soup", formats:["bag","cup"],
    posterUrl:"images/samyang.jpg",
    posterFrom:"삼양식품 공식몰", tone:"#D25E1C",
    taste:{heat:2, salt:3, savor:3, nutty:2, sweet:1, body:3, noodle:3, arom:3},
    price:{bag:910, cup:1400},
    desc:{ko:"한국 라면의 시작점에 있는 이름. 지금 기준으로는 담백하고 향이 은은해, 매운 라면에 지친 날 다시 찾게 되는 맛이다.",
          en:"The name at the beginning of Korean ramyun. By today's standards it is mild and softly aromatic — the one you return to when spicy food tires you out."},
    points:{
      ko:["옛날 라면 특유의 담백한 국물","후추 향이 은은하게 남는다","계란·파를 넣으면 훨씬 좋아지는 클래식"],
      en:["The clean, old-school broth profile","A faint pepper note that lingers","A classic that improves with egg and scallion"]},
    reviews:[
      {u:"추억의맛", s:4, sp:2, t:{ko:"어릴 때 먹던 그 맛이에요. 향이 다르죠.",en:"Exactly the taste from childhood — the aroma is distinct."}},
      {u:"라면역사", s:4, sp:2, t:{ko:"한 번쯤 먹어봐야 하는 이름이에요.",en:"One of those names you should try at least once."}},
      {u:"맵찔이", s:3, sp:1, t:{ko:"요즘 입맛엔 살짝 심심해요.",en:"A little plain for today's palate."}}]
  },
  {
    id:"suttae", name:{ko:"수타면",en:"Suttaemyeon"}, brand:{ko:"삼양",en:"Samyang"},
    cat:"soup", formats:["bag"],
    posterUrl:"images/samyang-suttae.jpg",
    posterFrom:"삼양식품 제품컷", posterFit:"contain", tone:"#2A2A2A",
    taste:{heat:2, salt:4, savor:3, nutty:2, sweet:1, body:3, noodle:4, arom:2},
    price:{bag:1500, cup:null},
    desc:{ko:"120g 495kcal·나트륨 1,730mg. 면발이 도톰하고 굵어 씹는 재미가 살아 있는 봉지라면. 국물은 자극 없이 담백해서 매운 라면 사이에서 쉬어 가는 한 그릇이 된다.",
          en:"A bag ramyun with a thick, chewy noodle. The broth is mild and clean — the bowl you rest on between spicy ones."},
    points:{
      ko:["도톰한 면발의 씹는 맛","후추 향이 은은한 담백한 국물","컵보다 봉지로 즐기는 쪽"],
      en:["A thick, satisfying chew","Clean broth with a quiet pepper note","The kind you buy as a bag"]},
    reviews:[
      {u:"봉지파", s:4, sp:2, t:{ko:"면이 두꺼워서 라면이 아니라 국수 먹는 기분이에요.",en:"The noodle is so thick it feels like noodles, not ramyun."}},
      {u:"추억의맛", s:5, sp:2, t:{ko:"옛날 국숫집 국물 같아요. 계란 필수.",en:"Tastes like an old noodle shop broth. Egg required."}},
      {u:"면치기장인", s:4, sp:1, t:{ko:"매운 거 먹다 지칠 때 딱 좋아요.",en:"Just right when spicy food wears you out."}}]
  },
  {
    id:"wangttukkeong", name:{ko:"왕뚜껑",en:"Wangttukkeong"}, brand:{ko:"팔도",en:"Paldo"},
    cat:"soup", formats:["bag","cup"],
    posterUrl:"images/wangttukkeong.jpg", posterFit:"contain",
    posterFrom:"팔도 공식 홈페이지", posterFit:"contain", tone:"#1D5CA0",
    taste:{heat:3, salt:4, savor:3, nutty:2, sweet:2, body:3, noodle:4, arom:3},
    price:{bag:1250, cup:1400},
    desc:{ko:"넓은 뚜껑과 큰 용기로 유명한 팔도의 대표 용기면. 얼큰한 해물 국물에 건더기가 푸짐해, 컵라면 한 끼로 든든한 쪽이다.",
          en:"Paldo's signature cup, famous for its wide lid and big bowl. A spicy seafood broth with plenty of bits makes it a full meal in a cup."},
    points:{
      ko:["뚜껑이 넓어 젓가락 놓기 좋은 용기","얼큰한 해물 국물과 푸짐한 건더기","국물까지 든든한 한 끼가 되는 구성"],
      en:["A wide lid that doubles as a chopstick rest","Spicy seafood broth with generous bits","A full meal out of one cup"]},
    reviews:[
      {u:"컵라면러", s:4, sp:3, t:{ko:"여행 갈 때 이거 하나면 든든해요.",en:"One of these and a trip is sorted."}},
      {u:"해물러버", s:4, sp:3, t:{ko:"국물이 얼큰한데 해물 맛이 살아 있어요.",en:"Spicy broth with the seafood still there."}},
      {u:"야식탐험가", s:3, sp:3, t:{ko:"면이 불는 게 조금 빨라요.",en:"The noodle softens a bit fast."}}]
  },
  {
    id:"yukgaejang", name:{ko:"육개장 사발면",en:"Yukgaejang Sabal"}, brand:{ko:"농심",en:"Nongshim"},
    cat:"soup", formats:["cup"],
    posterUrl:"images/yukgaejang.jpg",
    posterFrom:"농심몰", tone:"#8C1A17",
    taste:{heat:3, salt:4, savor:4, nutty:2, sweet:1, body:3, noodle:2, arom:3},
    price:{bag:null, cup:1100},
    desc:{ko:"매운 소고기 국물에 파와 고사리 건더기를 넣은 사발면. 이름 그대로 해장으로 먹는 컵라면의 기본값이다.",
          en:"A cup of spicy beef broth with scallion and fernbrake. The default cup you reach for when you need to sober up."},
    points:{
      ko:["소고기 국물의 진한 감칠맛","매운맛이 세지 않고 부담이 적다","국물까지 마시게 되는 해장 컵라면"],
      en:["Deep beef savouriness","Heat that stays gentle and easy","A hangover cup you drink to the bottom"]},
    reviews:[
      {u:"숙취엔라면", s:5, sp:3, t:{ko:"술 먹은 다음 날 이거 하나면 살아나요.",en:"One of these the morning after and I am back."}},
      {u:"컵라면러", s:4, sp:3, t:{ko:"가격 대비 국물이 진해요.",en:"Rich broth for the price."}},
      {u:"매운맛연구소", s:3, sp:2, t:{ko:"맵기는 은근한 정도, 국물 맛은 확실해요.",en:"Mild heat, but the broth is solid."}}]
  },
  {
    id:"jjawang", name:{ko:"짜왕",en:"Jjawang"}, brand:{ko:"농심",en:"Nongshim"},
    cat:"jjajang", formats:["bag"],
    posterUrl:"images/jjawang.jpg",
    posterFrom:"농심몰", tone:"#2A1A12",
    taste:{heat:1, salt:4, savor:5, nutty:4, sweet:4, body:5, noodle:4, arom:2},
    price:{bag:1200, cup:null},
    desc:{ko:"짜장을 물에 풀지 않고 소스째 볶아 내는 프리미엄 짜장. 두꺼운 면에 춘장이 진하게 붙고 감자·양파 건더기가 씹힌다.",
          en:"A premium black-bean noodle fried straight in its sauce. Thick noodles hold the chunjang, with potato and onion to chew."},
    points:{
      ko:["춘장을 따로 볶아 훨씬 진한 소스","굵은 면이 소스를 두껍게 입는다","짜파게티보다 달지 않고 묵직한 쪽"],
      en:["Chunjang fried separately for a deeper sauce","Thick noodles take a heavy coat","Less sweet and weightier than Jjapagetti"]},
    reviews:[
      {u:"짜장성애자", s:5, sp:1, t:{ko:"중국집 짜장에 제일 가까운 봉지라면이에요.",en:"The closest a bag ramyun gets to restaurant jjajang."}},
      {u:"자취요리사", s:4, sp:1, t:{ko:"삼겹살 굽고 마무리로 볶으면 진짜 끝.",en:"Grill pork belly, fry this after, and you are done."}},
      {u:"면치기장인", s:4, sp:1, t:{ko:"면이 굵어서 불는 게 조금 빠른 게 흠.",en:"The thick noodle softens a little fast."}}]
  },
  {
    id:"shin-black", name:{ko:"신라면 블랙",en:"Shin Ramyun Black"}, brand:{ko:"농심",en:"Nongshim"},
    cat:"soup", formats:["bag","cup"],
    posterUrl:"images/shin-black.jpg",
    posterFrom:"농심몰", tone:"#221A17",
    taste:{heat:4, salt:4, savor:5, nutty:3, sweet:2, body:5, noodle:4, arom:4},
    price:{bag:1800, cup:2200},
    desc:{ko:"사골 육수에 소고기 건더기를 더한 프리미엄 신라면. 국물이 한층 진하고 매운맛은 오히려 둥글게 다듬어져 있다.",
          en:"Shin Ramyun with beef bone broth and real beef bits. Deeper broth, and heat rounded off rather than pushed up."},
    points:{
      ko:["사골 베이스라 국물이 훨씬 진하다","소고기 건더기가 들어 있어 씹는 맛이 있다","매운맛은 신라면보다 부드러운 편"],
      en:["Beef-bone base makes the broth much deeper","Real beef bits give it something to chew","Softer heat than regular Shin"]},
    reviews:[
      {u:"국물파", s:5, sp:3, t:{ko:"가격값 하는 국물. 국물만 따로 팔아도 사 먹을 것 같아요.",en:"Broth worth the price — I would buy it on its own."}},
      {u:"매운맛연구소", s:4, sp:3, t:{ko:"블랙은 매운맛보다 국물의 깊이로 승부해요.",en:"Black wins on depth, not heat."}},
      {u:"야식탐험가", s:4, sp:3, t:{ko:"비싸서 자주는 못 먹지만 한 번 먹으면 기억에 남아요.",en:"Too pricey for weekly, but it stays with you."}}]
  },
  {
    id:"baehongdong", name:{ko:"배홍동 비빔면",en:"Baehongdong Bibimmyeon"}, brand:{ko:"농심",en:"Nongshim"},
    cat:"mix", formats:["bag"],
    posterUrl:"images/baehongdong.jpg",
    posterFrom:"농심몰", tone:"#D8452A",
    taste:{heat:4, salt:3, savor:4, nutty:2, sweet:3, body:3, noodle:3, arom:4},
    price:{bag:1300, cup:null},
    desc:{ko:"배·홍합·동치미 초절임을 내세운 비빔면. 새콤한 산미와 고추장 매운맛이 같이 와서 여름 비빔면의 새 기준이 됐다.",
          en:"A bibimmyeon built on pear, clam and dongchimi brine. Tangy acidity with gochujang heat — the new summer yardstick."},
    points:{
      ko:["배즙의 달콤한 산미가 먼저 온다","고추장 매운맛이 팔도비빔면보다 세다","면이 가늘어 양념이 고루 돈다"],
      en:["Sweet pear acidity hits first","More gochujang heat than the classic","Thin noodles take the sauce evenly"]},
    reviews:[
      {u:"여름라면", s:5, sp:4, t:{ko:"새콤한 게 진짜 배 맛이에요. 여름엔 이거만 먹어요.",en:"The tang really tastes of pear. All I eat in summer."}},
      {u:"비빔면덕후", s:4, sp:4, t:{ko:"팔도가 질릴 때 딱 좋은 대안.",en:"The right change when Paldo gets boring."}},
      {u:"맵찔이", s:3, sp:4, t:{ko:"생각보다 매워요. 저는 물을 좀 넣었어요.",en:"Hotter than expected — I added a splash of water."}}]
  },
  {
    id:"ojingeo", name:{ko:"오징어짬뽕",en:"Ojingeo Jjamppong"}, brand:{ko:"농심",en:"Nongshim"},
    cat:"soup", formats:["bag","cup"],
    posterUrl:"images/ojingeo.jpg",
    posterFrom:"농심몰", tone:"#C8321B",
    taste:{heat:3, salt:4, savor:4, nutty:2, sweet:1, body:4, noodle:3, arom:3},
    price:{bag:1100, cup:1500},
    desc:{ko:"오징어 건더기와 불맛 나는 짬뽕 국물. 해물 향이 진하고 매운맛은 중간 정도로 잡혀 있어 오래 먹기 좋다.",
          en:"Squid bits and a wok-charred jjamppong broth. Strong seafood aroma with medium heat — an easy everyday bowl."},
    points:{
      ko:["오징어 건더기가 씹는 재미를 준다","해물 향과 고추기름의 균형","컵으로도 맛이 크게 다르지 않다"],
      en:["Squid bits give it real chew","Balanced seafood aroma and chili oil","The cup version holds up too"]},
    reviews:[
      {u:"해물러버", s:5, sp:3, t:{ko:"짬뽕 중에 제일 무난하게 맛있어요.",en:"The most reliably good jjamppong."}},
      {u:"숙취엔라면", s:4, sp:3, t:{ko:"해장으로 딱. 국물이 얼큰해요.",en:"Perfect hangover bowl — spicy broth."}},
      {u:"컵라면러", s:4, sp:3, t:{ko:"큰사발로 먹으면 진짜 짬뽕 한 그릇.",en:"The big cup is a proper bowl of jjamppong."}}]
  },
  {
    id:"gamja", name:{ko:"감자면",en:"Gamjamyun"}, brand:{ko:"농심",en:"Nongshim"},
    cat:"soup", formats:["bag"],
    posterUrl:"images/gamja.jpg",
    posterFrom:"농심몰", tone:"#C7A24A",
    taste:{heat:2, salt:3, savor:3, nutty:2, sweet:2, body:3, noodle:3, arom:2},
    price:{bag:1150, cup:null},
    desc:{ko:"감자 전분을 넣어 면이 부드럽게 넘어가는 국물 라면. 맵지 않고 구수해서 매운 라면 사이에서 쉬어 가는 한 그릇이다.",
          en:"Soup ramyun with potato starch in the noodle, so it slips down soft. Mild and savoury — the bowl you rest on between spicy ones."},
    points:{
      ko:["감자 전분 면의 부드러운 식감","맵지 않은 구수한 국물","계란을 풀면 더 부드러워진다"],
      en:["Soft potato-starch noodle","Mild, savoury broth","A beaten egg makes it softer still"]},
    reviews:[
      {u:"아이엄마", s:5, sp:1, t:{ko:"아이가 국물까지 다 먹어요. 안 매워서 좋아요.",en:"My kid finishes the broth — great because it is not spicy."}},
      {u:"위가약한사람", s:4, sp:2, t:{ko:"속이 편해서 자주 찾게 돼요.",en:"Easy on the stomach, so I keep coming back."}},
      {u:"면치기장인", s:3, sp:2, t:{ko:"면은 좋은데 국물이 살짝 심심해요.",en:"Great noodle, broth a little plain."}}]
  },
  {
    id:"jin-jjamppong", name:{ko:"진짬뽕",en:"Jin Jjamppong"}, brand:{ko:"오뚜기",en:"Ottogi"},
    cat:"soup", formats:["bag","cup"],
    posterUrl:"images/jin-jjamppong.jpg",
    posterFrom:"오뚜기몰", tone:"#B3241C",
    taste:{heat:3, salt:4, savor:5, nutty:2, sweet:1, body:4, noodle:3, arom:4},
    price:{bag:1400, cup:1800},
    desc:{ko:"불향을 입힌 해물 짬뽕 국물. 진라면의 부드러움보다 짬뽕의 진한 맛을 앞세운 오뚜기의 대표 짬뽕이다.",
          en:"Seafood jjamppong with a wok-fire note. Less Jin Ramyun softness, more of jjamppong's deep savour."},
    points:{
      ko:["불향이 살아 있는 진한 국물","해물 건더기가 넉넉한 편","매운맛은 중간, 국물 맛은 진하다"],
      en:["Real wok-fire depth in the broth","Generous seafood bits","Medium heat, deep flavour"]},
    reviews:[
      {u:"국물파", s:5, sp:3, t:{ko:"짬뽕 국물이 이렇게 진한 봉지라면은 처음이에요.",en:"Never had a bag jjamppong this deep."}},
      {u:"자취요리사", s:4, sp:3, t:{ko:"해물 추가하면 중국집 부럽지 않아요.",en:"Add seafood and it beats the restaurant."}},
      {u:"매운맛연구소", s:4, sp:3, t:{ko:"맵기보다 감칠맛으로 승부하는 짬뽕.",en:"It wins on savour, not heat."}}]
  },
  {
    id:"jin-jjajang", name:{ko:"진짜장",en:"Jin Jjajang"}, brand:{ko:"오뚜기",en:"Ottogi"},
    cat:"jjajang", formats:["bag","cup"],
    posterUrl:"images/jin-jjajang.jpg",
    posterFrom:"오뚜기몰", tone:"#3A2417",
    taste:{heat:1, salt:4, savor:4, nutty:5, sweet:3, body:4, noodle:4, arom:2},
    price:{bag:1300, cup:1700},
    desc:{ko:"진라면 계열의 짜장. 춘장을 부드럽게 풀어 내 짜파게티보다 순하고 고소한 쪽이라 아이와 같이 먹기 좋다.",
          en:"The Jin Ramyun family's black-bean noodle. Chunjang loosened softly — milder and nuttier than Jjapagetti."},
    points:{
      ko:["고소한 춘장 향이 부드럽게 퍼진다","짜파게티보다 덜 달다","면이 도톰해 소스가 넉넉히 붙는다"],
      en:["Soft, nutty chunjang aroma","Less sweet than Jjapagetti","Thick noodle holds plenty of sauce"]},
    reviews:[
      {u:"아이엄마", s:5, sp:1, t:{ko:"아이가 짜파게티보다 이걸 더 좋아해요.",en:"My kid prefers this to Jjapagetti."}},
      {u:"짜장성애자", s:4, sp:1, t:{ko:"고소함은 좋은데 진한 맛은 짜왕이 낫네요.",en:"Nice nuttiness, but Jjawang is deeper."}},
      {u:"자취요리사", s:4, sp:1, t:{ko:"치즈 올리면 아이들도 잘 먹어요.",en:"Cheese on top and kids clean the bowl."}}]
  },
  {
    id:"cream-jjamppong", name:{ko:"크림진짬뽕",en:"Cream Jin Jjamppong"}, brand:{ko:"오뚜기",en:"Ottogi"},
    cat:"soup", formats:["bag"],
    posterUrl:"images/cream-jjamppong.jpg",
    posterFrom:"오뚜기몰", tone:"#D89A7A",
    taste:{heat:3, salt:3, savor:4, nutty:3, sweet:2, body:5, noodle:3, arom:3},
    price:{bag:1500, cup:null},
    desc:{ko:"진짬뽕에 크림을 더한 버전. 짬뽕의 불맛이 크림에 감겨 부드러워지고, 대신 진한 맛이 오래 남는다.",
          en:"Jin Jjamppong with cream. The wok heat gets wrapped soft, and the richness lingers longer."},
    points:{
      ko:["크림이 매운맛을 둥글게 감싼다","짬뽕보다 진하고 부드러운 국물","파슬리·후추를 조금 더하면 더 좋아짐"],
      en:["Cream rounds the heat off","Richer and softer than plain jjamppong","A little parsley and pepper lifts it"]},
    reviews:[
      {u:"크림러버", s:5, sp:3, t:{ko:"짬뽕인데 크림이라니, 반칙이에요.",en:"Jjamppong with cream — that is cheating."}},
      {u:"신상헌터", s:4, sp:3, t:{ko:"신상 중에 제일 무난하게 성공한 쪽.",en:"One of the safest new releases."}},
      {u:"맵찔이", s:4, sp:3, t:{ko:"매운맛이 부드러워서 끝까지 먹을 수 있어요.",en:"Soft enough that I finish the bowl."}}]
  },
  {
    id:"real-cheese", name:{ko:"리얼치즈라면",en:"Real Cheese Ramyun"}, brand:{ko:"오뚜기",en:"Ottogi"},
    cat:"soup", formats:["bag"],
    posterUrl:"images/real-cheese.jpg",
    posterFrom:"오뚜기몰", tone:"#E0A93B",
    taste:{heat:2, salt:3, savor:4, nutty:3, sweet:3, body:4, noodle:3, arom:2},
    price:{bag:1400, cup:null},
    desc:{ko:"체다 치즈를 넣어 국물이 부드럽고 고소한 라면. 매운맛은 약하고 치즈 향이 앞에 서서 아이 입맛에 잘 맞는다.",
          en:"A ramyun with cheddar stirred in, so the broth turns soft and nutty. Mild heat, cheese up front."},
    points:{
      ko:["치즈 향이 국물 전체에 퍼진다","매운맛이 약해 부담 없다","떡·햄을 넣으면 부대찌개처럼 된다"],
      en:["Cheese aroma through the whole bowl","Low heat, easy to eat","Add rice cake and ham and it turns budae-jjigae"]},
    reviews:[
      {u:"치즈한장", s:5, sp:1, t:{ko:"치즈 라면은 이게 진리예요.",en:"This is the truth of cheese ramyun."}},
      {u:"아이엄마", s:4, sp:2, t:{ko:"아이들이 좋아해서 자주 사요.",en:"The kids love it, so I buy it often."}},
      {u:"매운맛연구소", s:3, sp:2, t:{ko:"제겐 너무 순해서 심심해요.",en:"Too mild for me — a bit plain."}}]
  },
  {
    id:"curry", name:{ko:"오뚜기 카레면",en:"Ottogi Curry Ramyun"}, brand:{ko:"오뚜기",en:"Ottogi"},
    cat:"soup", formats:["bag"],
    posterUrl:"images/curry.jpg",
    posterFrom:"오뚜기몰", tone:"#C58B2A",
    taste:{heat:2, salt:3, savor:4, nutty:3, sweet:3, body:4, noodle:3, arom:4},
    price:{bag:1200, cup:null},
    desc:{ko:"카레 향이 국물 전체에 퍼지는 라면. 걸쭉한 카레 맛이라 밥을 말아 먹고 싶어지는 쪽이다.",
          en:"Curry aroma through the whole broth. Thick enough in flavour that you want to pour it over rice."},
    points:{
      ko:["카레 향이 진하고 은은하게 맵다","국물이 걸쭉해 면에 잘 붙는다","밥 말아 먹으면 한 끼가 된다"],
      en:["Deep curry aroma with a gentle heat","Thick broth that clings to the noodle","Over rice it becomes a meal"]},
    reviews:[
      {u:"추억의맛", s:5, sp:2, t:{ko:"카레면은 오래됐는데도 안 질려요.",en:"Old product, never tired of it."}},
      {u:"자취요리사", s:4, sp:2, t:{ko:"밥 말아 먹으려고 일부러 국물을 남겨요.",en:"I leave broth on purpose to add rice."}},
      {u:"매운맛연구소", s:3, sp:2, t:{ko:"카레 맛은 확실한데 매운맛은 거의 없어요.",en:"Clear curry, almost no heat."}}]
  },
  {
    id:"nagasaki", name:{ko:"나가사끼짬뽕",en:"Nagasaki Jjamppong"}, brand:{ko:"삼양",en:"Samyang"},
    cat:"soup", formats:["bag"],
    posterUrl:"images/nagasaki-curry.jpg",
    posterFrom:"삼양식품 공식몰", tone:"#E4C87A",
    taste:{heat:3, salt:4, savor:4, nutty:2, sweet:1, body:4, noodle:3, arom:4},
    price:{bag:1100, cup:null},
    desc:{ko:"2011년 흰 국물 라면 바람의 한 축. 닭육수에 해물을 얹은 맑은 국물에 칼칼한 매운맛이 한 줄 들어 있다.",
          en:"One leg of the 2011 white-broth boom: clear chicken-and-seafood broth with a thin line of chili running through."},
    points:{
      ko:["맑은 해물 국물에 칼칼한 매운맛","꼬꼬면보다 해물 쪽에 가깝다","가느다란 면이 국물을 잘 머금는다"],
      en:["Clear seafood broth with a clean kick","Closer to seafood than Kokomen","Thin noodles soak it up"]},
    reviews:[
      {u:"해물러버", s:5, sp:3, t:{ko:"흰 국물인데도 안 밍밍해요. 그게 어려운 건데.",en:"White broth that never tastes thin — hard to do."}},
      {u:"라면역사", s:4, sp:3, t:{ko:"유행이 지나도 이 맛은 남아 있어요.",en:"The trend passed, the taste stayed."}},
      {u:"컵라면러", s:4, sp:3, t:{ko:"큰컵이 더 맛있다는 건 기분 탓일까요.",en:"The big cup tastes better — probably my imagination."}}]
  },
  {
    id:"buldak-tang", name:{ko:"불닭볶음탕면",en:"Buldak Bokkeumtang"}, brand:{ko:"삼양",en:"Samyang"},
    cat:"soup", formats:["bag"],
    posterUrl:"images/buldak-tang.jpg",
    posterFrom:"삼양식품 공식몰", tone:"#A81C15",
    taste:{heat:4, salt:4, savor:4, nutty:2, sweet:2, body:5, noodle:4, arom:3},
    price:{bag:1500, cup:null},
    desc:{ko:"불닭 소스를 국물에 풀어 낸 버전. 볶음면의 매운맛을 국물로 옮겨 와서 숟가락으로 먹는 불닭이다.",
          en:"Buldak sauce loosened into a broth — the stir-fry heat moved into a bowl you eat with a spoon."},
    points:{
      ko:["불닭 특유의 단맛 뒤 매운맛이 국물로","닭갈비 국물에 가까운 진한 맛","면이 굵어 국물을 견딘다"],
      en:["Buldak's sweet-then-hot curve, in broth form","Close to a dak-galbi stew","A thick noodle that holds up"]},
    reviews:[
      {u:"매운맛연구소", s:5, sp:5, t:{ko:"불닭을 국물로 먹는 새로운 길이 열렸어요.",en:"A new way to eat Buldak — as soup."}},
      {u:"숙취엔라면", s:4, sp:4, t:{ko:"매운 국물이 땡길 때 이게 제일 편해요.",en:"The easiest fix when I want hot broth."}},
      {u:"맵찔이", s:3, sp:5, t:{ko:"국물은 끝까지 못 마셨어요.",en:"I could not finish the broth."}}]
  },
  {
    id:"yeolmu", name:{ko:"열무비빔면",en:"Yeolmu Bibimmyeon"}, brand:{ko:"삼양",en:"Samyang"},
    cat:"mix", formats:["bag"],
    posterUrl:"https://www.samyangfoods.co.kr/data/goods/1/2023/07/_temp_16902633497914view.jpg",
    posterFrom:"삼양식품 공식몰", tone:"#7FA24B",
    taste:{heat:2, salt:3, savor:3, nutty:3, sweet:4, body:2, noodle:3, arom:3},
    price:{bag:1300, cup:null},
    desc:{ko:"열무 김치의 시원한 산미를 살린 비빔면. 팔도비빔면보다 덜 달고 새콤한 쪽이라 느끼함이 없다.",
          en:"A bibimmyeon built on the cool tang of yeolmu kimchi. Less sweet and more sour than the classic."},
    points:{
      ko:["열무 산미가 살아 있어 시원하다","달지 않아 부담이 적다","삶은 계란을 올리면 더 좋다"],
      en:["Live yeolmu tang, nicely cooling","Not sweet, so it feels light","A boiled egg makes it better"]},
    reviews:[
      {u:"여름라면", s:5, sp:2, t:{ko:"입맛 없을 때 이거 하나면 살아나요.",en:"One of these and my appetite is back."}},
      {u:"다이어트중", s:4, sp:2, t:{ko:"국물 없고 안 달아서 자주 먹어요.",en:"No broth, not sweet — I eat it often."}},
      {u:"비빔면덕후", s:4, sp:2, t:{ko:"팔도보다 새콤한 쪽을 좋아하면 이거.",en:"If you like it tarter than Paldo, this is it."}}]
  },
  {
    id:"teumsae", name:{ko:"틈새라면 빨계떡",en:"Teumsae Ramyun"}, brand:{ko:"팔도",en:"Paldo"},
    cat:"soup", formats:["bag"],
    posterUrl:"https://www.paldofood.co.kr/data/product/132442_noodle-038.png",
    posterFrom:"팔도 공식 홈페이지", posterFit:"contain", tone:"#D8261F",
    taste:{heat:5, salt:4, savor:3, nutty:2, sweet:1, body:3, noodle:2, arom:4},
    price:{bag:1400, cup:null},
    desc:{ko:"틈새라면의 봉지 버전. 계란과 떡이 들어간 매운 국물로, 이름값 하는 강한 매운맛이 정면으로 온다.",
          en:"The bag version of Teumsae — egg and rice cake in a hot broth, with the straight-ahead heat the name promises."},
    points:{
      ko:["국물형 중 손에 꼽는 강한 매운맛","떡과 계란이 들어가 씹는 맛이 있다","매운맛을 즐기는 사람의 기본값"],
      en:["Among the hottest soup ramyun there is","Rice cake and egg give it chew","A default for heat seekers"]},
    reviews:[
      {u:"매운맛연구소", s:5, sp:5, t:{ko:"불닭 국물 버전 중 제일 깔끔하게 매워요.",en:"The cleanest strong heat of the soup ones."}},
      {u:"숙취엔라면", s:4, sp:5, t:{ko:"해장으로 먹으면 정신이 번쩍 들어요.",en:"One bowl and you are wide awake."}},
      {u:"맵찔이", s:2, sp:5, t:{ko:"한 입 먹고 물 두 컵 마셨어요.",en:"One bite, two cups of water."}}]
  },
  {
    id:"sangnamja", name:{ko:"상남자라면",en:"Sangnamja Ramyun"}, brand:{ko:"팔도",en:"Paldo"},
    cat:"soup", formats:["bag"],
    posterUrl:"https://www.paldofood.co.kr/data/product/014421_noodle-037.png",
    posterFrom:"팔도 공식 홈페이지", posterFit:"contain", tone:"#8C3A1E",
    taste:{heat:4, salt:4, savor:5, nutty:3, sweet:2, body:5, noodle:4, arom:4},
    price:{bag:1500, cup:null},
    desc:{ko:"돈사골과 마늘로 국물을 밀어붙인 라면. 진하고 기름진 맛이 앞에 서고 매운맛이 뒤에서 받친다.",
          en:"Pork-bone broth and garlic, pushed hard. Rich and oily up front, with heat holding the back."},
    points:{
      ko:["돈사골 국물의 진한 맛","마늘 향이 세게 올라온다","매운맛보다 국물의 무게로 승부"],
      en:["Deep pork-bone broth","Garlic comes on strong","Weight of broth over heat"]},
    reviews:[
      {u:"국물파", s:5, sp:3, t:{ko:"진한 국물 마니아에겐 이게 정답이에요.",en:"The answer for deep-broth fans."}},
      {u:"신상헌터", s:4, sp:4, t:{ko:"이름부터 세 보이는데 맛도 세네요.",en:"Loud name, and the taste matches."}},
      {u:"위가약한사람", s:3, sp:4, t:{ko:"기름져서 저는 조금 부담됐어요.",en:"A bit heavy for me."}}]
  },
  {
    id:"kokomen", name:{ko:"꼬꼬면",en:"Kokomen"}, brand:{ko:"팔도",en:"Paldo"},
    cat:"soup", formats:["bag","cup"],
    posterUrl:"https://www.paldofood.co.kr/data/product/131205_noodle-024.png",
    posterFrom:"팔도 공식 홈페이지", posterFit:"contain", tone:"#F2C230",
    taste:{heat:2, salt:4, savor:4, nutty:2, sweet:1, body:3, noodle:3, arom:3},
    price:{bag:1300, cup:1800},
    desc:{ko:"이경규가 예능에서 만들어 2011년 하얀 라면 열풍을 일으킨 그 라면. 닭육수에 고추를 얹은 담백하고 칼칼한 국물이 특징이에요. 2015년 무렵 매대에서 거의 사라졌다가 2025년 봄 노란 새 포장으로 다시 나와 지금도 팔립니다.",
          en:"The bowl Lee Kyung-kyu invented on a variety show and the spark of the 2011 white-ramyun boom — chicken broth with a chili edge. It all but vanished from shelves around 2015, then returned in spring 2025 in a new yellow pack and is on sale again."},
    points:{
      ko:["닭육수에 고추를 얹은 담백·칼칼한 국물","기름기가 적어 마무리 국물로도 부담 없다","매운맛이 세지 않아 매운 것 잘 못 먹어도 무난"],
      en:["Chicken broth with a chili edge — clean, not heavy","Low on grease, so the last spoonful is still easy","Mild enough for people who avoid heat"]},
    reviews:[
      {u:"하얀국물파", s:5, sp:2, t:{ko:"10년 만에 다시 만났는데 그 담백한 맛 그대로예요.",en:"Ten years later it is still that clean, savoury bowl."}},
      {u:"매운맛연구소", s:3, sp:2, t:{ko:"칼칼함은 이름값보다 약해요. 대신 국물은 깔끔해요.",en:"Less punch than the name suggests, but the broth is clean."}},
      {u:"야식탐험가", s:4, sp:2, t:{ko:"숙취 다음 날 부담 없이 먹기 좋아요.",en:"Easy on the stomach the morning after."}}]
  },
  {
    id:"spaghetti", name:{ko:"오뚜기 스파게티",en:"Ottogi Spaghetti"}, brand:{ko:"오뚜기",en:"Ottogi"},
    cat:"stir", formats:["bag"],
    posterUrl:"https://cdn.otokimall.com/data/product/origin/20221125/1687763233833WYzYZ.s4ma963cd25y.jpg",
    posterFrom:"오뚜기몰", tone:"#C0392B",
    taste:{heat:2, salt:3, savor:4, nutty:3, sweet:4, body:3, noodle:3, arom:3},
    price:{bag:1300, cup:null},
    desc:{ko:"토마토·크림 소스를 볶아 먹는 스파게티 라면. 단맛과 산미가 같이 와서 아이들 입맛에도 잘 맞는다.",
          en:"A spaghetti ramyun fried in tomato-cream sauce. Sweet and tangy at once, which is why kids like it."},
    points:{
      ko:["토마토 산미와 크림의 조합","볶아 먹는 재미가 있다","치즈를 더하면 훨씬 진해진다"],
      en:["Tomato tang meets cream","The fun of frying it yourself","Cheese makes it much richer"]},
    reviews:[
      {u:"파스타러", s:5, sp:2, t:{ko:"라면인데 파스타 먹는 기분이에요.",en:"Ramyun that eats like pasta."}},
      {u:"아이엄마", s:4, sp:2, t:{ko:"아이들이 제일 좋아하는 라면이에요.",en:"My kids' favourite ramyun."}},
      {u:"자취요리사", s:4, sp:2, t:{ko:"물 조절만 잘하면 진짜 파스타.",en:"Nail the water and it is real pasta."}}]
  },
  {
    id:"habanero", name:{ko:"하바네로라임 불닭볶음면",en:"Habanero Lime Buldak"}, brand:{ko:"삼양",en:"Samyang"},
    cat:"stir", formats:["bag"],
    releasedAt:"2023-06-01",
    posterUrl:"https://www.samyangfoods.co.kr/data/goods/1/2023/07/100007_2023072614564017.jpg",
    posterFrom:"삼양식품 공식몰", tone:"#6E8B3D",
    taste:{heat:5, salt:3, savor:3, nutty:2, sweet:3, body:3, noodle:4, arom:4},
    price:{bag:1700, cup:null},
    desc:{ko:"하바네로 고추와 라임을 더한 불닭. 매운맛이 날카롭고, 라임 향이 뒤에서 상큼하게 받쳐 준다.",
          en:"Buldak with habanero and lime — sharp heat at the front, a fresh lime note holding it up."},
    points:{
      ko:["하바네로의 날카로운 매운맛","라임 향이 매운맛을 정리해 준다","불닭 시리즈 중 향이 가장 강하다"],
      en:["Habanero's sharp edge","Lime keeps the heat tidy","The most aromatic of the Buldak line"]},
    reviews:[
      {u:"매운맛연구소", s:5, sp:5, t:{ko:"라임 덕분에 매운맛이 깔끔하게 끝나요.",en:"Lime makes the burn finish clean."}},
      {u:"치즈한장", s:4, sp:5, t:{ko:"매운맛은 세지만 향이 좋아서 계속 먹게 돼요.",en:"Hot, but the aroma keeps me going back."}},
      {u:"신상헌터", s:4, sp:5, t:{ko:"불닭 신상 중에 제일 개성 있어요.",en:"The most distinctive new Buldak."}}]
  },
  {
    id:"mukpama", name:{ko:"무파마탕면",en:"Mupama Tangmyeon"}, brand:{ko:"농심",en:"Nongshim"},
    cat:"soup", formats:["bag","cup"],
    posterUrl:"https://m.nongshimmall.com/web/product/big/202407/d1858b08115af017f16a118bbcebd904.jpg",
    posterFrom:"농심몰", tone:"#8D5B2A",
    taste:{heat:2, salt:4, savor:4, nutty:4, sweet:1, body:4, noodle:3, arom:3},
    price:{bag:1000,cup:1600},
    desc:{ko:"무와 파, 마늘을 넣은 맑은 쇠고기 국물. 이름 그대로 ‘무·파·마늘’이 국물의 뼈대를 잡고, 안성탕면보다 훨씬 담백하게 떨어지는 쪽이다.",
          en:"A clear beef broth built on radish, scallion and garlic — the name is the recipe. Noticeably lighter than Ansungtangmyun."},
    points:{
      ko:["무·파·마늘 향이 국물 앞에 서고 매운맛은 거의 없다","면이 가늘어 국물을 잘 머금는다"],
      en:["Radish, scallion and garlic lead; barely any heat","Thin noodles that drink up the broth"]},
    reviews:[
      {u:"국물파", s:4, sp:1, t:{ko:"안성탕면이 부담스러울 때 이걸 찾아요. 국물이 깔끔해요.",en:"I reach for this when Ansung feels heavy. Clean broth."}},
      {u:"자취요리사", s:4, sp:2, t:{ko:"무가 씹혀서 국물이 다르게 느껴져요.",en:"You can chew the radish, and it changes the broth."}}]
  },
  {
    id:"dongji-cold", name:{ko:"둥지냉면 동치미물냉면",en:"Dongji Cold Noodle (Dongchimi)"}, brand:{ko:"농심",en:"Nongshim"},
    cat:"soup", formats:["bag"],
    posterUrl:"https://m.nongshimmall.com/web/product/big/202606/b72d53caeac03d9ded4277527e8a5499.jpg",
    posterFrom:"농심몰", tone:"#6C8FB0",
    taste:{heat:1, salt:3, savor:4, nutty:1, sweet:3, body:2, noodle:4, arom:2},
    price:{bag:1700},
    desc:{ko:"동치미 국물을 그대로 살린 물냉면. 얼음 몇 개 띄우면 여름 매대에서 가장 자주 손이 가는 쪽이고, 매운맛은 사실상 없다.",
          en:"Cold noodle in dongchimi brine — add ice and it is the summer staple. Practically no heat."},
    points:{
      ko:["동치미 특유의 시원하고 살짝 신 국물","메밀보다 쫄깃한 냉면 전용 면발"],
      en:["Dongchimi's cold, faintly sour broth","A chewier noodle than buckramen-style naengmyeon"]},
    reviews:[
      {u:"여름만기다림", s:5, sp:1, t:{ko:"얼음 넣고 겨자 조금이면 여름엔 이거만 먹어요.",en:"Ice and a dab of mustard — this is all I eat in summer."}},
      {u:"국물파", s:3, sp:1, t:{ko:"차게 먹어야 제맛이에요. 미지근하면 그냥 밀면.",en:"It has to be ice cold; lukewarm it is just plain noodles."}}]
  },
  {
    id:"baehongdong-jjol", name:{ko:"배홍동쫄쫄면",en:"Baehongdong Jjoljjolmyeon"}, brand:{ko:"농심",en:"Nongshim"},
    cat:"mix", formats:["bag"],
    posterUrl:"https://m.nongshimmall.com/web/product/big/202404/45ee4bda7420191c840f72be4b8d9ef4.jpg",
    posterFrom:"농심몰", tone:"#C2452F",
    taste:{heat:3, salt:4, savor:3, nutty:1, sweet:4, body:3, noodle:5, arom:3},
    price:{bag:1700},
    desc:{ko:"배홍동 비빔면을 쫄쫄면 굵기로 바꾼 비빔면. 양념은 달콤새콤한데 면이 두꺼워서 씹는 맛이 훨씬 세다.",
          en:"Baehongdong bibim sauce on a thick jjoljjolmyeon noodle — same sweet-sour dressing, far more chew."},
    points:{
      ko:["쫄쫄면 특유의 두껍고 쫄깃한 면","달콤새콤한 비빔 양념에 오이·계란 곁들이기"],
      en:["The thick, springy jjoljjolmyeon noodle","Sweet-sour sauce that wants cucumber and egg"]},
    reviews:[
      {u:"면치기장인", s:5, sp:3, t:{ko:"비빔면이 너무 가늘다고 느낀 사람한테 딱이에요.",en:"Perfect if regular bibimmyeon feels too thin."}},
      {u:"자취요리사", s:4, sp:3, t:{ko:"삶는 시간이 길어서 그만큼 쫄깃해요.",en:"Longer boil, and it pays off in chew."}}]
  },
  {
    id:"kaguri", name:{ko:"카구리 큰사발면",en:"Kaguri Big Bowl"}, brand:{ko:"농심",en:"Nongshim"},
    cat:"soup", formats:["cup"],
    releasedAt:"2021-10",
    posterUrl:"https://m.nongshimmall.com/web/product/big/202405/f1e7b18d9c9068b453646b28323b9a18.jpg",
    posterFrom:"농심몰", tone:"#B3271F",
    taste:{heat:4, salt:4, savor:4, nutty:2, sweet:2, body:4, noodle:3, arom:4},
    price:{cup:1800},
    desc:{ko:"PC방에서 유행한 ‘너구리에 카레’ 레시피를 농심이 그대로 제품화한 큰사발면. 너구리의 다시마와 어묵은 그대로 두고 국물만 카레로 바꿔 매콤하고 진하다.",
          en:"Nongshim turned the PC-bang 'Neoguri plus curry' recipe into a bowl: Neoguri's kelp and fishcake stay, the broth turns curried — spicier and thicker."},
    points:{
      ko:["카레 국물에 너구리 다시마·어묵이 그대로","카레맛인데 매콤해서 국물형 중엔 진한 편"],
      en:["Curried broth with Neoguri's kelp and fishcake","Curry with a kick — a heavier bowl than most"]},
    reviews:[
      {u:"매운맛연구소", s:4, sp:3, t:{ko:"카레인데 너구리 맛이 살아 있어요. 어묵이 포인트.",en:"It is curry, but the Neoguri is still there — the fishcake is the point."}},
      {u:"야식탐험가", s:4, sp:3, t:{ko:"물 적게 넣을수록 맛있어요. 진한 걸 좋아하면 반 컵만.",en:"Less water is better — half a cup if you like it thick."}}]
  },
  {
    id:"sarigomtang", name:{ko:"사리곰탕면",en:"Sarigomtang Noodle"}, brand:{ko:"농심",en:"Nongshim"},
    cat:"soup", formats:["bag","cup"],
    releasedAt:"1988-02",
    posterUrl:"https://m.nongshimmall.com/web/product/big/202407/2c2fca039c5623e964aa7d777ce4035d.jpg",
    posterFrom:"농심몰", tone:"#B98C5A",
    taste:{heat:1, salt:4, savor:4, nutty:3, sweet:1, body:4, noodle:3, arom:2},
    price:{bag:1000,cup:1500},
    desc:{ko:"1988년에 나온 사골 곰탕 국물 라면. 매운맛이 전혀 없고 뽀얀 국물에 파 건더기뿐이라, 국물에 밥을 말아 먹는 쪽으로 오래 사랑받았다.",
          en:"A beef-bone gomtang ramyun from 1988: milky broth, no heat at all, and only scallion in the packet — the bowl people pour rice into."},
    points:{
      ko:["진하고 구수한 사골 국물에 후추를 더하면 제맛","매운맛이 없어 아침·해장용으로도 먹는다"],
      en:["Deep beef-bone broth that wants pepper","No heat, so it works at breakfast or after drinking"]},
    reviews:[
      {u:"숙취엔라면", s:5, sp:1, t:{ko:"숙취에 이만한 게 없어요. 파 듬뿍 넣으면 끝.",en:"Nothing beats it the morning after. Loads of scallion and done."}},
      {u:"국물파", s:4, sp:1, t:{ko:"국물에 밥 말아 먹으려고 사는 라면이에요.",en:"I buy it to pour rice into the broth."}}]
  },
  {
    id:"twigim-udon", name:{ko:"튀김우동 큰사발면",en:"Twigim Udon Big Bowl"}, brand:{ko:"농심",en:"Nongshim"},
    cat:"soup", formats:["cup"],
    posterUrl:"https://m.nongshimmall.com/web/product/big/202407/202ba1df9e60c77792ac5a12609c2760.jpg",
    posterFrom:"농심몰", tone:"#C08A3E",
    taste:{heat:1, salt:3, savor:4, nutty:2, sweet:2, body:3, noodle:4, arom:2},
    price:{cup:1700},
    desc:{ko:"가쓰오 국물에 두툼한 우동 면, 튀김 부스러기를 넣은 사발면. 매운 라면이 부담스러운 날의 선택지다.",
          en:"Bonito broth, thick udon noodles and tempura bits. The pick for a day when spicy is too much."},
    points:{
      ko:["가쓰오 향이 확실한 일본식 국물","사발면인데 우동 면발이 굵다"],
      en:["A properly bonito-forward Japanese broth","Bowl noodles, but with real udon thickness"]},
    reviews:[
      {u:"아이엄마", s:4, sp:1, t:{ko:"아이도 잘 먹어요. 매운 걸 못 먹는 날 쓰기 좋아요.",en:"My kid eats it too — good for no-spice days."}},
      {u:"야식탐험가", s:3, sp:1, t:{ko:"튀김 부스러기가 금방 불어서 아쉬워요.",en:"The tempura bits go soggy fast, which is a shame."}}]
  },
  {
    id:"saewootang", name:{ko:"새우탕면",en:"Saewootang Noodle"}, brand:{ko:"농심",en:"Nongshim"},
    cat:"soup", formats:["bag","cup"],
    posterUrl:"https://m.nongshimmall.com/web/product/big/202509/5aef597257a8776a6053738d20389739.jpg",
    posterFrom:"농심몰", tone:"#C4553E",
    taste:{heat:3, salt:4, savor:5, nutty:2, sweet:2, body:4, noodle:3, arom:3},
    price:{bag:1100,cup:1600},
    desc:{ko:"새우를 우려낸 국물에 고추를 더한 얼큰한 해물 국물 라면. 감칠맛이 세서 국물을 다 먹게 되는 쪽이다.",
          en:"Shrimp broth with chili — a hot seafood soup ramyun whose savouriness keeps you at the bowl."},
    points:{
      ko:["새우 육수의 진한 감칠맛","얼큰한 정도는 중간, 국물 양이 넉넉하다"],
      en:["Deep, shrimp-forward savouriness","Medium heat with plenty of broth"]},
    reviews:[
      {u:"국물파", s:5, sp:3, t:{ko:"국물이 진해서 밥 말아 먹으면 두 끼예요.",en:"Thick enough that rice turns it into two meals."}},
      {u:"해외친구", s:4, sp:3, t:{ko:"새우 향이 확실해서 호불호 없이 좋아했어요.",en:"The shrimp is unmistakable — everyone liked it."}}]
  },
  {
    id:"gimchi-sabal", name:{ko:"김치사발면",en:"Kimchi Sabal"}, brand:{ko:"농심",en:"Nongshim"},
    cat:"soup", formats:["cup"],
    posterUrl:"https://m.nongshimmall.com/web/product/big/202407/b6b330d6f5b01fb7a8e3a6fecbb68ddf.jpg",
    posterFrom:"농심몰", tone:"#B62A2A",
    taste:{heat:3, salt:4, savor:3, nutty:1, sweet:2, body:3, noodle:3, arom:3},
    price:{cup:1000},
    desc:{ko:"김치 국물에 밥을 말아 먹는 느낌을 사발면으로 옮긴 제품. 30년 넘게 팔리는 이유는 그냥 싸고 익숙해서다.",
          en:"Bowl ramyun that tastes like rice stirred into kimchi soup — cheap, familiar, and selling for over thirty years."},
    points:{
      ko:["익은 김치의 신맛과 매운맛","가격 대비 국물 양이 넉넉하다"],
      en:["The sour heat of well-fermented kimchi","Plenty of broth for the price"]},
    reviews:[
      {u:"야식탐험가", s:4, sp:3, t:{ko:"편의점에서 제일 무난한 사발면이에요.",en:"The safest bowl at any convenience store."}},
      {u:"숙취엔라면", s:4, sp:3, t:{ko:"밥 반 공기 말아 먹으면 딱이에요.",en:"Half a bowl of rice in it and it is perfect."}}]
  },
  {
    id:"shin-rose", name:{ko:"신라면 로제",en:"Shin Ramyun Rosé"}, brand:{ko:"농심",en:"Nongshim"},
    cat:"stir", formats:["bag","cup"],
    releasedAt:"2026-05-18",
    posterUrl:"https://m.nongshimmall.com/web/product/big/202605/46764057f0cd80cf9cd59c77b1696119.jpg",
    posterFrom:"농심몰", tone:"#D2705E",
    taste:{heat:4, salt:3, savor:4, nutty:2, sweet:3, body:5, noodle:3, arom:3},
    price:{bag:1700,cup:1900},
    desc:{ko:"신라면에 토마토·크림·고추장을 더한 볶음면. 신라면 40주년 기념으로 나온 모디슈머 제품이라 매운맛은 신라면 그대로, 마무리만 부드럽다.",
          en:"Shin Ramyun as a stir-fried rosé — tomato, cream and gochujang. A 40th-anniversary modisumer release: the same Shin heat, a softer finish."},
    points:{
      ko:["토마토 산미가 먼저, 크림이 매운맛을 감싼다","불닭 로제보다 고추장 향이 뚜렷하다"],
      en:["Tomato tang first, cream wrapping the heat","Gochujang is more present than in Buldak rosé"]},
    reviews:[
      {u:"신상헌터", s:4, sp:4, t:{ko:"신라면 매운맛은 살아 있는데 훨씬 둥글어요.",en:"The Shin burn is there, just rounder."}},
      {u:"맵찔이", s:4, sp:3, t:{ko:"처음엔 낯설었는데 두 번째부터 계속 찾게 돼요.",en:"Odd at first, then I kept coming back."}}]
  },
  {
    id:"shin-gold", name:{ko:"신라면 골드",en:"Shin Ramyun Gold"}, brand:{ko:"농심",en:"Nongshim"},
    cat:"soup", formats:["bag"],
    releasedAt:"2026-01-02",
    posterUrl:"https://m.nongshimmall.com/web/product/big/202512/80b68723d182456bf8049407e180a96a.jpg",
    posterFrom:"농심몰", tone:"#B08A33",
    taste:{heat:4, salt:4, savor:5, nutty:3, sweet:1, body:5, noodle:4, arom:3},
    price:{bag:1500},
    desc:{ko:"신라면 40주년 프리미엄 버전. 닭고기를 우려낸 국물에 신라면 매운맛을 얹어 기존 신라면보다 국물이 훨씬 두껍고 값은 1.5배다.",
          en:"The 40th-anniversary premium Shin: chicken-drawn broth with the familiar heat. Thicker than the original, at 1.5 times the price."},
    points:{
      ko:["닭 육수 때문에 국물 결이 확실히 다르다","값이 비싼 대신 건더기와 국물이 두껍다"],
      en:["The chicken broth clearly changes the body","Pricier, but the toppings and broth are heavier"]},
    reviews:[
      {u:"국물파", s:5, sp:4, t:{ko:"값이 아깝지 않아요. 신라면 국물이 이렇게 진할 수 있구나 했어요.",en:"Worth the premium — I did not know Shin broth could be this deep."}},
      {u:"매운맛연구소", s:3, sp:4, t:{ko:"맛은 좋은데 두 배 가까운 값이면 매번은 못 사요.",en:"Good, but at nearly double I cannot buy it every time."}}]
  },
  {
    id:"gambas", name:{ko:"감바스짜파게티",en:"Gambas Jjapagetti"}, brand:{ko:"농심",en:"Nongshim"},
    cat:"jjajang", formats:["bag"],
    releasedAt:"2026-10-27",
    posterUrl:"images/gambas-jjapagetti.jpg",
    posterFrom:"농심몰", posterFit:"contain", tone:"#6B4226",
    taste:{heat:2, salt:4, savor:4, nutty:3, sweet:3, body:4, noodle:4, arom:3},
    price:{bag:1500},
    desc:{ko:"짜파게티에 감바스의 마늘·올리브유·새우를 얹은 2026년 신제품. 소비자 요리 대회 우승 레시피를 그대로 제품화했고, 튀김 마늘과 새우맛볼이 별첨으로 들어 있다.",
          en:"Jjapagetti with gambas garlic, olive oil and shrimp — a 2026 release built from a consumer recipe contest winner, with fried garlic and shrimp bites on the side."},
    points:{
      ko:["튀김 마늘 향이 짜장 위에 진하게 얹힌다","올리브 플레이크·새우맛볼로 씹는 맛이 늘었다"],
      en:["Fried garlic sits right on top of the black bean","Olive flakes and shrimp bites add texture"]},
    reviews:[
      {u:"신상헌터", s:5, sp:2, t:{ko:"짜파게티에 마늘만 넣어도 달라지는데 이건 아예 다른 음식이에요.",en:"Even garlic alone changes Jjapagetti — this is a different dish."}},
      {u:"짜장성애자", s:4, sp:2, t:{ko:"물 조절은 여전히 어렵지만 마늘 향이 다 덮어줘요.",en:"Water is still tricky, but the garlic covers for it."}}]
  },
  {
    id:"haemul-eomuk", name:{ko:"신라면 해물&어묵",en:"Shin Ramyun Seafood & Fishcake"}, brand:{ko:"농심",en:"Nongshim"},
    cat:"soup", formats:["bag"],
    releasedAt:"2026-11-30",
    posterUrl:"images/haemul-eomuk.jpg",
    posterFrom:"농심몰", posterFit:"contain", tone:"#C0392B",
    taste:{heat:4, salt:4, savor:5, nutty:2, sweet:1, body:4, noodle:3, arom:3},
    price:{bag:1500},
    desc:{ko:"신라면 40주년 한정판. 셰프 에드워드 리와 함께 만든 두 안 가운데 소비자 투표(약 6만명 중 55%)로 뽑힌 해물·어묵 조합으로, 11월 30일부터 2027년 1분기까지 판매된다.",
          en:"A 40th-anniversary Shin limited edition: the seafood-and-fishcake version that won a 60,000-person vote, developed with chef Edward Lee. On sale from 30 November through Q1 2027."},
    points:{
      ko:["신라면 국물에 해물 향과 어묵 건더기","한정판이라 매대에서 보이면 사게 된다"],
      en:["Shin broth with seafood aroma and fishcake pieces","Limited, so you buy it when you see it"]},
    reviews:[
      {u:"신상헌터", s:5, sp:4, t:{ko:"투표로 뽑혔다길래 사봤는데 어묵이 진짜 들어 있어요.",en:"Bought it because it won a vote — the fishcake is really in there."}},
      {u:"국물파", s:4, sp:4, t:{ko:"해물 향이 신라면 국물과 생각보다 잘 어울려요.",en:"The seafood sits better with Shin than I expected."}}]
  },
  {
    id:"budae", name:{ko:"부대찌개라면",en:"Budae Jjigae Ramyun"}, brand:{ko:"오뚜기",en:"Ottogi"},
    cat:"soup", formats:["bag","cup"],
    posterUrl:"https://cdn.otokimall.com/data/product/origin/20221125/1780027617498BLzUh.skk2dt58kyt5.jpg",
    posterFrom:"오뚜기몰", tone:"#B83B2C",
    taste:{heat:3, salt:4, savor:4, nutty:2, sweet:2, body:4, noodle:3, arom:3},
    price:{bag:1300,cup:1600},
    desc:{ko:"부대찌개를 라면으로 옮긴 국물. 햄과 소시지 건더기에 고추장·마늘 향이 겹쳐서 실제 부대찌개처럼 얼큰하다.",
          en:"Budae jjigae in a bag: ham and sausage bits with gochujang and garlic, properly spicy."},
    points:{
      ko:["햄·소시지 건더기가 씹힌다","고추장·마늘 향이 부대찌개 쪽에 가깝다"],
      en:["You can chew the ham and sausage","Gochujang and garlic pull it toward the real stew"]},
    reviews:[
      {u:"자취요리사", s:4, sp:3, t:{ko:"치즈 한 장 올리면 진짜 부대찌개예요.",en:"One slice of cheese and it is the real thing."}},
      {u:"국물파", s:4, sp:3, t:{ko:"건더기가 많은 편이라 든든해요.",en:"Generous toppings make it filling."}}]
  },
  {
    id:"kongguksu", name:{ko:"콩국수라면",en:"Kongguksu Ramyun"}, brand:{ko:"오뚜기",en:"Ottogi"},
    cat:"soup", formats:["bag"],
    posterUrl:"https://cdn.otokimall.com/data/product/origin/20221125/1782097681564ZNMxP.rlaosf1pgqbb.jpg",
    posterFrom:"오뚜기몰", tone:"#D9CBAE",
    taste:{heat:1, salt:2, savor:3, nutty:4, sweet:2, body:2, noodle:3, arom:1},
    price:{bag:1400},
    desc:{ko:"콩물을 그대로 부어 만드는 라면. 국물이 걸쭉하고 고소해서 매운 라면과 완전히 다른 계열이고, 차게 먹어도 된다.",
          en:"A ramyun you make by pouring in soy milk — thick, nutty, and a world away from spicy ramyun. Good cold too."},
    points:{
      ko:["콩 특유의 고소함이 국물 전체를 잡는다","매운맛이 없어 아이도 먹는다"],
      en:["Soy nuttiness carries the whole bowl","No heat at all, so kids can eat it"]},
    reviews:[
      {u:"여름만기다림", s:4, sp:1, t:{ko:"차게 만들어 먹으면 진짜 콩국수 느낌이에요.",en:"Chilled, it really tastes like kongguksu."}},
      {u:"아이엄마", s:4, sp:1, t:{ko:"국물이 걸쭉해서 면에 잘 붙어요.",en:"The thick broth clings to the noodles."}}]
  },
  {
    id:"gul-jjamppong", name:{ko:"굴진짬뽕",en:"Gul Jin Jjamppong"}, brand:{ko:"오뚜기",en:"Ottogi"},
    cat:"soup", formats:["bag"],
    posterUrl:"https://cdn.otokimall.com/data/product/origin/20221125/1782097761532Q4mAW.1hrbeykcew9yd.jpg",
    posterFrom:"오뚜기몰", tone:"#5B6B5A",
    taste:{heat:4, salt:4, savor:5, nutty:1, sweet:1, body:4, noodle:3, arom:4},
    price:{bag:1400},
    desc:{ko:"진짬뽕에 굴을 더한 버전. 진짬뽕의 불맛 위에 굴 특유의 비린 감칠맛이 얹혀서 국물이 더 진해진다.",
          en:"Jin Jjamppong plus oysters — the wok-fire base picks up a briny depth that makes the broth heavier."},
    points:{
      ko:["굴의 진한 감칠맛이 국물 뒤에 깔린다","진짬뽕보다 해물 향이 강하다"],
      en:["Oyster savouriness sits under the broth","More seafood aroma than plain Jin Jjamppong"]},
    reviews:[
      {u:"국물파", s:5, sp:4, t:{ko:"진짬뽕보다 국물이 진해요. 굴 좋아하면 이쪽.",en:"Deeper than Jin Jjamppong — pick this if you like oysters."}},
      {u:"해외친구", s:3, sp:4, t:{ko:"굴 향이 강해서 호불호가 갈릴 것 같아요.",en:"The oyster is strong; I can see it dividing people."}}]
  },
  {
    id:"kimchi-ramyeon", name:{ko:"김치라면",en:"Kimchi Ramyun"}, brand:{ko:"오뚜기",en:"Ottogi"},
    cat:"soup", formats:["bag"],
    posterUrl:"https://cdn.otokimall.com/data/product/origin/20221125/1773023381316U9Gax.qec48z9gcwmp.jpg",
    posterFrom:"오뚜기몰", tone:"#C0392B",
    taste:{heat:3, salt:4, savor:3, nutty:1, sweet:2, body:3, noodle:3, arom:3},
    price:{bag:1000},
    desc:{ko:"볶은 김치 향이 나는 국물 라면. 신김치의 시큼한 맛을 라면 국물에 옮겨 놓아서 김치찌개에 가깝다.",
          en:"Broth that smells of stir-fried kimchi — closer to kimchi stew than to a plain soup ramyun."},
    points:{
      ko:["볶은 김치의 시큼한 향","국물이 자극적이지 않아 매일 먹기 좋다"],
      en:["The sour aroma of fried kimchi","Not aggressive, easy to eat often"]},
    reviews:[
      {u:"국물파", s:4, sp:3, t:{ko:"김치찌개 끓인 것 같은 국물이에요.",en:"Tastes like broth from a kimchi stew."}},
      {u:"야식탐험가", s:3, sp:3, t:{ko:"김치를 따로 넣으면 더 맛있어요.",en:"Add your own kimchi and it gets better."}}]
  },
  {
    id:"bukeot", name:{ko:"북엇국라면",en:"Bukeotguk Ramyun"}, brand:{ko:"오뚜기",en:"Ottogi"},
    cat:"soup", formats:["bag"],
    posterUrl:"https://cdn.otokimall.com/data/product/origin/20221125/1782870141298vPKUl.uv5ugayrayxt.jpg",
    posterFrom:"오뚜기몰", tone:"#D6C9A8",
    taste:{heat:1, salt:3, savor:4, nutty:2, sweet:1, body:3, noodle:3, arom:2},
    price:{bag:1300},
    desc:{ko:"북어를 우려낸 맑은 국물 라면. 술 마신 다음 날 먹는 북엇국을 그대로 라면으로 옮겨서 국물이 시원하고 짭짤하다.",
          en:"Clear broth drawn from dried pollack — the morning-after soup, turned into ramyun."},
    points:{
      ko:["북어 특유의 시원하고 짭짤한 국물","계란을 풀어 넣으면 북엇국 완성"],
      en:["Dried pollack's clean, saline broth","Crack an egg in and it is the real soup"]},
    reviews:[
      {u:"숙취엔라면", s:5, sp:1, t:{ko:"해장용으로 이게 제일 편해요. 매운맛이 없어서요.",en:"My easiest hangover bowl — no heat at all."}},
      {u:"국물파", s:4, sp:1, t:{ko:"국물이 맑은데 맛은 깊어요.",en:"Clear broth, but it has depth."}}]
  },
  {
    id:"miyeokguk", name:{ko:"쇠고기미역국라면",en:"Beef Seaweed Soup Ramyun"}, brand:{ko:"오뚜기",en:"Ottogi"},
    cat:"soup", formats:["bag","cup"],
    posterUrl:"https://cdn.otokimall.com/data/product/origin/20221125/1782870326042BL3xQ.1iuketxdjxf8m.jpg",
    posterFrom:"오뚜기몰", tone:"#4E6B4A",
    taste:{heat:1, salt:3, savor:4, nutty:2, sweet:1, body:3, noodle:3, arom:1},
    price:{bag:1300,cup:1500},
    desc:{ko:"미역국을 라면으로 만든 오래된 제품. 참기름에 볶은 미역 향이 국물에 그대로 남아 있고, 매운맛은 없다.",
          en:"Seaweed soup as ramyun: the sesame-oil seaweed aroma stays in the broth, and there is no heat."},
    points:{
      ko:["참기름에 볶은 미역 향","생일날 먹는 미역국과 같은 결"],
      en:["Sesame-oil fried seaweed aroma","The same register as birthday seaweed soup"]},
    reviews:[
      {u:"아이엄마", s:5, sp:1, t:{ko:"생일 아침에 이걸로 대신 먹여요.",en:"I serve this instead on birthday mornings."}},
      {u:"위가약한사람", s:5, sp:1, t:{ko:"속이 편해서 자주 먹어요.",en:"Easy on the stomach, so I eat it often."}}]
  },
  {
    id:"memil", name:{ko:"메밀비빔면",en:"Memil Bibimmyeon"}, brand:{ko:"오뚜기",en:"Ottogi"},
    cat:"mix", formats:["bag"],
    posterUrl:"https://cdn.otokimall.com/data/product/origin/20221125/1787015417279JCtm1.r1csfuc18shl.jpg",
    posterFrom:"오뚜기몰", tone:"#8A7A4E",
    taste:{heat:2, salt:4, savor:3, nutty:3, sweet:3, body:2, noodle:4, arom:2},
    price:{bag:1400},
    desc:{ko:"메밀을 섞은 면에 새콤한 양념을 비벼 먹는 비빔면. 일반 비빔면보다 면이 거칠고 향이 구수하다.",
          en:"Buckwheat-blend noodles with a sour dressing — coarser and nuttier than ordinary bibimmyeon."},
    points:{
      ko:["메밀 특유의 구수한 향","양념이 새콤해서 여름에 잘 넘어간다"],
      en:["Buckwheat's toasted aroma","Sour enough to go down easily in summer"]},
    reviews:[
      {u:"여름만기다림", s:4, sp:2, t:{ko:"비빔면이 질릴 때 바꿔 먹기 좋아요.",en:"A good change when bibimmyeon gets tired."}},
      {u:"면치기장인", s:3, sp:2, t:{ko:"면이 조금 퍽퍽한데 그게 메밀 맛이에요.",en:"The noodle is a bit coarse — that is the buckwheat."}}]
  },
  {
    id:"haemul-jjamppong", name:{ko:"해물짬뽕",en:"Haemul Jjamppong"}, brand:{ko:"오뚜기",en:"Ottogi"},
    cat:"soup", formats:["bag"],
    posterUrl:"images/ottogi-haemul-jjamppong.jpg",
    posterFrom:"오뚜기몰 제품컷", posterFit:"contain", tone:"#B3502E",
    taste:{heat:3, salt:4, savor:4, nutty:1, sweet:1, body:3, noodle:3, arom:4},
    price:{bag:1200},
    desc:{ko:"오뚜기의 기본 해물 짬뽕 라면. 마늘·생강 향이 앞에 서고 해물은 분말 쪽이라 국물이 가볍게 떨어진다.",
          en:"Ottogi's plain seafood jjamppong: garlic and ginger up front, lighter than the premium versions."},
    points:{
      ko:["마늘·고추 향이 먼저 온다","가격 대비 국물 구성이 충실하다"],
      en:["Garlic and chili arrive first","Solid broth for the price"]},
    reviews:[
      {u:"국물파", s:4, sp:3, t:{ko:"진짬뽕보다 가볍게 먹기 좋아요.",en:"Lighter than Jin Jjamppong, which I like some days."}},
      {u:"자취요리사", s:3, sp:3, t:{ko:"가격 생각하면 충분히 만족해요.",en:"For the price, more than enough."}}]
  },
  {
    id:"odongtong", name:{ko:"오동통면",en:"Odongtongmyeon"}, brand:{ko:"오뚜기",en:"Ottogi"},
    cat:"soup", formats:["bag","cup"],
    posterUrl:"https://cdn.otokimall.com/data/product/origin/20221125/1782800757224Vw1JJ.t8cfuwwh3jhg.jpg",
    posterFrom:"오뚜기몰", tone:"#C97A3A",
    taste:{heat:2, salt:4, savor:4, nutty:2, sweet:2, body:4, noodle:3, arom:2},
    price:{bag:1100,cup:1500},
    desc:{ko:"김치와 다시마를 넣은 얼큰한 국물 라면. 면이 두툼한 편이라 국물이 진하게 배어든다.",
          en:"A spicy broth with kimchi and kelp; thick noodles that soak it up."},
    points:{
      ko:["두툼한 면에 국물이 진하게 밴다","김치 향이 은근히 올라온다"],
      en:["Thick noodles that take on the broth","Kimchi aroma creeps up on you"]},
    reviews:[
      {u:"야식탐험가", s:4, sp:3, t:{ko:"예전부터 먹던 맛인데 아직도 무난해요.",en:"An old favourite that still holds up."}},
      {u:"숙취엔라면", s:4, sp:2, t:{ko:"국물이 진해서 해장에 좋아요.",en:"Hearty enough for a hangover."}}]
  },
  {
    id:"jeju-ttot", name:{ko:"제주똣똣라면",en:"Jeju Ttotttot Ramyun"}, brand:{ko:"오뚜기",en:"Ottogi"},
    cat:"soup", formats:["bag"],
    posterUrl:"https://cdn.otokimall.com/data/product/origin/20221125/1762224607458GaxUS.1jyd8pzb02fqu.jpg",
    posterFrom:"오뚜기몰", tone:"#A6482E",
    taste:{heat:3, salt:3, savor:4, nutty:2, sweet:2, body:4, noodle:3, arom:3},
    price:{bag:1600},
    desc:{ko:"제주 대정마늘과 흑돼지로 만든 프리미엄 국물 라면. 제주 기념품숍에서 시작해 전국으로 넓어진 제품이라 값이 일반 라면의 두 배다.",
          en:"A premium bowl built on Jeju garlic and black pork — started in island gift shops and expanded nationwide, at twice a normal price."},
    points:{
      ko:["구운 마늘 향이 국물 앞에 진하게","돼지 육수라 국물이 묵직하다"],
      en:["Roasted garlic leads the broth","Pork base makes the broth weighty"]},
    reviews:[
      {u:"국물파", s:4, sp:3, t:{ko:"값이 있지만 마늘 향은 확실해요.",en:"Pricey, but the garlic is unmistakable."}},
      {u:"신상헌터", s:3, sp:3, t:{ko:"기념품으로 사 왔는데 맛은 무난했어요.",en:"Bought it as a souvenir; decent but not amazing."}}]
  },
  {
    id:"yeotnal-japchae", name:{ko:"옛날잡채",en:"Old-style Japchae Ramyun"}, brand:{ko:"오뚜기",en:"Ottogi"},
    cat:"mix", formats:["bag","cup"],
    posterUrl:"https://cdn.otokimall.com/data/product/origin/20221125/1790815304071Bp87Q.vey62jbizcja.jpg",
    posterFrom:"오뚜기몰", tone:"#7C5B3A",
    taste:{heat:1, salt:3, savor:3, nutty:3, sweet:4, body:3, noodle:3, arom:1},
    price:{bag:1400,cup:1600},
    desc:{ko:"잡채를 라면으로 옮긴 볶음면. 간장·참기름 향에 당면 대신 라면 면발이 들어가서 단맛이 강한 편이다.",
          en:"Japchae as a stir-fried ramyun: soy and sesame aroma, ramyun noodles in place of glass noodles, and plenty of sweetness."},
    points:{
      ko:["간장·참기름 향이 잡채에 가깝다","단맛이 강해 호불호이 갈린다"],
      en:["Soy and sesame read as japchae","Quite sweet — people split on it"]},
    reviews:[
      {u:"아이엄마", s:5, sp:1, t:{ko:"아이가 잡채를 안 먹는데 이건 먹어요.",en:"My kid refuses japchae but eats this."}},
      {u:"맵찔이", s:3, sp:1, t:{ko:"달아서 반 정도 먹으면 물려요.",en:"Sweet enough that half a bowl is my limit."}}]
  },
  {
    id:"hangang", name:{ko:"한강라면",en:"Hangang Ramyun"}, brand:{ko:"오뚜기",en:"Ottogi"},
    cat:"soup", formats:["bag"],
    releasedAt:"2026-09-09",
    posterUrl:"images/hangang.jpg",
    posterFrom:"오뚜기 보도자료 제품컷", tone:"#3B3C8C", posterFit:"cover",
    taste:{heat:3, salt:4, savor:4, nutty:2, sweet:1, body:3, noodle:4, arom:3},
    price:{bag:1500},
    desc:{ko:"한강공원 라면 조리기에서 끓여 먹던 모습을 그대로 봉지면으로 만든 2026년 9월 신제품. 계란블럭과 청양고추를 넣고, 조리기에 넣는 것을 전제로 면의 복원성과 퍼짐성을 따로 보정했다.",
          en:"Ottogi's September 2026 release that packages the Hangang park noodle-machine experience: egg cubes and cheongyang chili, with the noodle tuned for recovery and spread in a machine."},
    points:{
      ko:["큼직한 계란블럭과 청양고추 건더기","면이 불어도 퍼지지 않게 잡혀 있다"],
      en:["Big egg cubes and cheongyang chili pieces","Noodles that hold up without going mushy"]},
    reviews:[
      {u:"신상헌터", s:4, sp:3, t:{ko:"한강에서 먹던 그 맛은 아니지만 계란 건더기가 좋아요.",en:"Not quite the park taste, but the egg pieces are great."}},
      {u:"야식탐험가", s:4, sp:3, t:{ko:"국물이 얼큰한데 자극적이진 않아요.",en:"Spicy, but not aggressive."}}]
  },
  {
    id:"gul-miyeok", name:{ko:"굴미역국라면",en:"Oyster Seaweed Soup Ramyun"}, brand:{ko:"오뚜기",en:"Ottogi"},
    cat:"soup", formats:["bag"],
    releasedAt:"2026-10-29",
    posterUrl:"https://img1.yna.co.kr/etc/inner/KR/2026/10/25/AKR20261025036100030_01_i_P4.jpg",
    posterFrom:"롯데마트·오뚜기(연합뉴스)", tone:"#5A3A34",
    taste:{heat:1, salt:3, savor:5, nutty:2, sweet:1, body:3, noodle:3, arom:1},
    price:{bag:1600},
    desc:{ko:"롯데마트 단독으로 나온 미역국라면 후속작. 국산 굴과 바지락·홍합으로 국물을 내고 참기름에 볶은 미역을 넣었으며, 포장은 일월오봉도를 모티브로 했다.",
          en:"The follow-up to Lotte Mart's seaweed-soup ramyun: Korean oysters, clams and mussels in the broth with sesame-fried seaweed, in an Irwol Obongdo-inspired pack."},
    points:{
      ko:["굴·바지락·홍합이 겹친 진한 해물 국물","매운맛이 없어 선물용으로도 나온다"],
      en:["Oyster, clam and mussel stacked into one broth","No heat, which is why it works as a gift"]},
    reviews:[
      {u:"국물파", s:5, sp:1, t:{ko:"미역국라면이 이렇게 진할 수 있구나 했어요.",en:"I did not expect a seaweed ramyun this deep."}},
      {u:"신상헌터", s:4, sp:1, t:{ko:"포장이 예뻐서 외국인 친구 선물로 샀어요.",en:"I bought it as a gift for a foreign friend — the pack is lovely."}}]
  },
  {
    id:"eolkeun-bukeot", name:{ko:"얼큰 북엇국라면",en:"Spicy Bukeotguk Ramyun"}, brand:{ko:"오뚜기",en:"Ottogi"},
    cat:"soup", formats:["bag"],
    releasedAt:"2026-11-13",
    posterUrl:"images/eolkeun-bukeot.jpg",
    posterFrom:"오뚜기 보도자료 제품컷", tone:"#B33A2B", posterFit:"cover",
    taste:{heat:3, salt:4, savor:4, nutty:2, sweet:1, body:3, noodle:4, arom:3},
    price:{bag:1500},
    desc:{ko:"G마켓과 공동 기획한 북엇국라면의 매운 버전. 기존 북엇국라면의 맑은 국물에 고춧가루를 더하고 면에 쌀가루를 넣어 부드럽게 만들었으며, 11월 13일부터 정상 판매로 돌아왔다.",
          en:"A spicy take on Bukeotguk Ramyun, co-planned with Gmarket: chili added to the clear pollack broth, rice flour in the noodle for softness. Regular sales from 13 November."},
    points:{
      ko:["북엇국 국물에 고춧가루가 더해진 칼칼함","쌀가루를 넣어 면이 소면처럼 부드럽다"],
      en:["Pollack broth with a chili edge","Rice flour makes the noodle soft, like somyeon"]},
    reviews:[
      {u:"숙취엔라면", s:5, sp:3, t:{ko:"해장에 매운맛까지 원할 때 딱이에요.",en:"Exactly what I want when a hangover cure needs heat."}},
      {u:"신상헌터", s:4, sp:3, t:{ko:"G마켓에서만 판다길래 사봤는데 국물이 좋아요.",en:"Bought it because it was Gmarket-only; the broth is good."}}]
  },
  {
    id:"bajirak-jjamppong", name:{ko:"팔도 바지락 짬뽕",en:"Paldo Bajirak Jjamppong"}, brand:{ko:"팔도",en:"Paldo"},
    cat:"soup", formats:["bag"],
    releasedAt:"2026-10-26",
    posterUrl:"https://www.paldofood.co.kr/data/product/145253_261116_%E1%84%89%E1%85%A1%E1%86%BC%E1%84%89%E1%85%A6%E1%84%8B%E1%85%B5%E1%84%86%E1%85%B5%E1%84%8C%E1%85%B5.png",
    posterFrom:"팔도 공식 홈페이지", tone:"#7A4A32",
    taste:{heat:3, salt:4, savor:5, nutty:1, sweet:1, body:4, noodle:4, arom:4},
    price:{bag:1500},
    desc:{ko:"건조 바지락살을 그대로 넣은 2026년 10월 신제품. 목이버섯·청경채를 더하고 해물 육수에 고기 짬뽕 풍미를 얹었으며, 출시 3주 만에 100만 개가 팔렸다.",
          en:"An October 2026 release with whole dried clam meat, wood-ear mushroom and bok choy, on a seafood-and-pork jjamppong base — a million units in three weeks."},
    points:{
      ko:["바지락 살이 건더기로 실제로 씹힌다","해물 육수에 고기 풍미가 더해진 국물"],
      en:["You actually chew clam meat","Seafood broth with a meaty backbone"]},
    reviews:[
      {u:"국물파", s:5, sp:3, t:{ko:"건더기가 이렇게 많은 짬뽕은 처음이에요.",en:"I have never had a jjamppong with this much in it."}},
      {u:"신상헌터", s:4, sp:3, t:{ko:"바지락이 진짜 들어 있어서 놀랐어요.",en:"Genuinely surprised the clams are real."}}]
  },
  {
    id:"samyang-hot", name:{ko:"삼양라면 매운맛",en:"Samyang Ramyun Hot"}, brand:{ko:"삼양",en:"Samyang"},
    cat:"soup", formats:["bag"],
    posterUrl:"https://www.samyangfoods.co.kr/data/goods/1/2024/02/100056_temp_17072858738910view.jpg",
    posterFrom:"삼양식품 공식몰", tone:"#C8102F",
    taste:{heat:3, salt:4, savor:3, nutty:2, sweet:2, body:3, noodle:3, arom:2},
    price:{bag:1000},
    desc:{ko:"삼양라면의 매운 버전. 원조의 기름진 고소함에 고추를 더해 국물이 조금 더 각지고, 그만큼 해장 쪽으로도 쓴다.",
          en:"The hot version of the original Samyang Ramyun — same fried richness with chili, a sharper broth that also works as a hangover bowl."},
    points:{
      ko:["원조 삼양라면의 고소함에 고추를 더했다","국물이 각져서 밥보다 술안주 쪽에 가깝다"],
      en:["The original's nuttiness plus chili","Sharper broth — closer to drinking food than rice"]},
    reviews:[
      {u:"국물파", s:4, sp:3, t:{ko:"원조보다 이게 손이 가요. 국물이 덜 느끼해요.",en:"I reach for this more than the original — less greasy."}},
      {u:"숙취엔라면", s:4, sp:3, t:{ko:"해장에 딱이에요. 고소함이 남아 있어서 좋아요.",en:"Perfect for a hangover, and the nuttiness stays."}}]
  },
  {
    id:"kan-jjamppong", name:{ko:"간짬뽕",en:"Kan Jjamppong"}, brand:{ko:"삼양",en:"Samyang"},
    cat:"soup", formats:["bag","cup"],
    posterUrl:"https://www.samyangfoods.co.kr/data/goods/1/2024/02/100106_temp_17080664987962view.jpg",
    posterFrom:"삼양식품 공식몰", tone:"#B8442C",
    taste:{heat:4, salt:4, savor:4, nutty:1, sweet:1, body:4, noodle:3, arom:4},
    price:{bag:1300,cup:1700},
    desc:{ko:"1980년대부터 팔린 삼양의 짬뽕 라면. 불맛과 마늘 향이 강하고 매운맛이 확실해서, 짬뽕 라면 중에서도 가장 공격적인 쪽이다.",
          en:"Samyang's jjamppong since the 1980s: heavy wok fire and garlic, and the hottest of the jjamppong line."},
    points:{
      ko:["마늘·불맛이 진하게 올라온다","짬뽕 라면 가운데 매운맛이 세다"],
      en:["Strong garlic and wok char","The hottest of the jjamppong family"]},
    reviews:[
      {u:"매운맛연구소", s:5, sp:4, t:{ko:"옛날부터 이 맛이에요. 요즘 짬뽕보다 훨씬 셉니다.",en:"Unchanged for decades, and hotter than modern jjamppong."}},
      {u:"국물파", s:4, sp:4, t:{ko:"마늘 향이 진짜 좋아요. 술 마신 다음 날에도 먹어요.",en:"The garlic is superb — I eat it the morning after too."}}]
  },
  {
    id:"cream-carbonara", name:{ko:"크림까르보불닭볶음면",en:"Cream Carbonara Buldak"}, brand:{ko:"삼양",en:"Samyang"},
    cat:"stir", formats:["bag"],
    releasedAt:"2020-09",
    posterUrl:"https://www.samyangfoods.com/upload/product/20231117/20231117144609269545.jpg",
    posterFrom:"삼양식품 공식 홈페이지", tone:"#D0A79B",
    taste:{heat:4, salt:3, savor:4, nutty:3, sweet:3, body:5, noodle:4, arom:2},
    price:{bag:1700},
    desc:{ko:"까르보불닭에 크림을 더해 더 진하게 만든 버전. 매운맛은 그대로인데 분말이 두꺼워져 소스가 면에 뭉쳐 붙는다.",
          en:"Carbonara Buldak with more cream: the heat stays, but the powder is heavier so the sauce clumps onto the noodles."},
    points:{
      ko:["크림이 두꺼워 소스가 뭉친다","까르보보다 매운맛이 더 오래 남는다"],
      en:["Thicker cream that clumps","The heat lingers longer than plain carbonara"]},
    reviews:[
      {u:"크림러버", s:5, sp:4, t:{ko:"까르보보다 이게 더 꾸덕해요. 물 조절만 잘하면요.",en:"Creamier than carbonara if you get the water right."}},
      {u:"매운맛연구소", s:4, sp:4, t:{ko:"크림이 많아도 매운맛은 안 죽어요.",en:"Even with all that cream the heat survives."}}]
  },
  {
    id:"four-cheese", name:{ko:"4가지치즈불닭볶음면",en:"Four Cheese Buldak"}, brand:{ko:"삼양",en:"Samyang"},
    cat:"stir", formats:["bag"],
    releasedAt:"2021-06",
    posterUrl:"https://www.samyangfoods.com/upload/product/20250312/20250312174356881187.jpg",
    posterFrom:"삼양식품 공식 홈페이지", tone:"#D8B98A",
    taste:{heat:4, salt:3, savor:4, nutty:4, sweet:3, body:5, noodle:4, arom:2},
    price:{bag:1700},
    desc:{ko:"체다·모짜렐라 등 네 가지 치즈를 넣은 불닭. 치즈 향이 진해서 매운맛이 크림보다 더 둥글게 감긴다.",
          en:"Buldak with four cheeses — cheddar, mozzarella and more. The cheese aroma rounds the heat even further than cream does."},
    points:{
      ko:["네 가지 치즈 향이 확실하다","매운맛이 치즈에 감겨 가장 부드럽다"],
      en:["Four distinct cheeses on the nose","The softest heat in the Buldak line"]},
    reviews:[
      {u:"치즈한장", s:5, sp:3, t:{ko:"치즈 좋아하면 이게 제일이에요.",en:"If you like cheese, this is the one."}},
      {u:"맵찔이", s:4, sp:3, t:{ko:"불닭인데 별로 안 매워요. 처음엔 이걸 추천해요.",en:"It is Buldak but barely hot — my starter recommendation."}}]
  },
  {
    id:"jjajang-buldak", name:{ko:"짜장불닭볶음면",en:"Jjajang Buldak"}, brand:{ko:"삼양",en:"Samyang"},
    cat:"stir", formats:["bag"],
    releasedAt:"2018-03",
    posterUrl:"https://www.samyangfoods.com/upload/product/20231117/20231117145301195561.jpg",
    posterFrom:"삼양식품 공식 홈페이지", tone:"#4A3222",
    taste:{heat:3, salt:4, savor:4, nutty:2, sweet:3, body:4, noodle:4, arom:2},
    price:{bag:1700},
    desc:{ko:"춘장을 넣은 불닭. 짜장의 단맛이 먼저 오고 불닭의 매운맛이 그 뒤를 받쳐서, 짜장라면과 볶음면 사이 어딘가에 있다.",
          en:"Buldak with chunjang: black-bean sweetness first, Buldak heat after — somewhere between jjajang ramyun and stir-fried noodles."},
    points:{
      ko:["춘장 단맛과 불닭 매운맛이 겹친다","짬뽕보다 매운맛이 뒤에 온다"],
      en:["Chunjang sweetness over Buldak heat","The heat arrives later than in Buldak Jjamppong"]},
    reviews:[
      {u:"짜장성애자", s:5, sp:3, t:{ko:"짜장인데 매운맛이 있어서 계속 먹게 돼요.",en:"It is jjajang with heat, and I keep eating it."}},
      {u:"매운맛연구소", s:4, sp:3, t:{ko:"불닭 중에서는 순한 편이에요.",en:"On the mild side for Buldak."}}]
  },
  {
    id:"jjajjaroni", name:{ko:"짜짜로니",en:"Jjajjaroni"}, brand:{ko:"삼양",en:"Samyang"},
    cat:"jjajang", formats:["bag","cup"],
    posterUrl:"https://www.samyangfoods.co.kr/data/goods/1/2023/08/100040_2023081717225714.jpg",
    posterFrom:"삼양식품 공식몰", tone:"#5B3A22",
    taste:{heat:1, salt:4, savor:4, nutty:4, sweet:4, body:4, noodle:4, arom:2},
    price:{bag:1000,cup:1500},
    desc:{ko:"삼양의 짜장라면. 짜파게티보다 춘장 향이 진하고 단맛이 적어서, 짜장면에 가까운 쪽을 좋아하면 이쪽이다.",
          en:"Samyang's black-bean noodle — stronger chunjang, less sweetness than Jjapagetti, closer to actual jjajangmyeon."},
    points:{
      ko:["춘장 향이 짜파게티보다 진하다","단맛이 적어 짜장면에 가깝다"],
      en:["Deeper chunjang than Jjapagetti","Less sweet, more like the restaurant dish"]},
    reviews:[
      {u:"짜장성애자", s:5, sp:1, t:{ko:"짜파게티보다 이게 짜장면에 가까워요.",en:"Closer to real jjajangmyeon than Jjapagetti."}},
      {u:"자취요리사", s:4, sp:1, t:{ko:"양파 듬뿍 넣고 볶으면 진짜 짜장면이에요.",en:"Lots of onion and it turns into the real thing."}}]
  },
  {
    id:"buldak-jjamppong", name:{ko:"불닭짬뽕",en:"Buldak Jjamppong"}, brand:{ko:"삼양",en:"Samyang"},
    cat:"soup", formats:["bag"],
    releasedAt:"2022-03",
    posterUrl:"https://www.samyangfoods.com/upload/product/20231117/20231117145736712581.jpg",
    posterFrom:"삼양식품 공식 홈페이지", tone:"#A62B21",
    taste:{heat:5, salt:4, savor:4, nutty:1, sweet:1, body:4, noodle:3, arom:4},
    price:{bag:1500},
    desc:{ko:"불닭의 매운맛을 국물 짬뽕으로 옮긴 제품. 국물형 불닭이라 매운맛이 훨씬 오래가고, 마늘·해물 향이 뒤에 깔린다.",
          en:"Buldak heat as a soupy jjamppong — the broth version keeps the burn far longer, with garlic and seafood underneath."},
    points:{
      ko:["국물형이라 매운맛이 오래간다","마늘·해물 향이 국물에 깔린다"],
      en:["As a soup the heat lasts much longer","Garlic and seafood sit under the broth"]},
    reviews:[
      {u:"매운맛연구소", s:5, sp:5, t:{ko:"국물 불닭이라 더 매워요. 각오하고 드세요.",en:"Soup Buldak is hotter — go in prepared."}},
      {u:"국물파", s:4, sp:5, t:{ko:"매운데 국물이 있어서 계속 먹게 돼요.",en:"Hot, but the broth keeps me going."}}]
  },
  {
    id:"kongnamul-kimchi", name:{ko:"콩나물김치라면",en:"Kongnamul Kimchi Ramyun"}, brand:{ko:"삼양",en:"Samyang"},
    cat:"soup", formats:["bag"],
    releasedAt:"2021-05",
    posterUrl:"https://www.samyangfoods.com/upload/product/20231117/20231117152138347653.jpg",
    posterFrom:"삼양식품 공식 홈페이지", tone:"#B4462B",
    taste:{heat:3, salt:4, savor:3, nutty:2, sweet:2, body:3, noodle:3, arom:3},
    price:{bag:1300},
    desc:{ko:"콩나물을 넣은 김치 국물 라면. 실제로 콩나물 건더기가 들어 있어서 씹는 맛이 있고, 김치의 신맛이 국물 앞에 선다.",
          en:"Kimchi broth with soybean sprouts — real sprout pieces to chew on, and the kimchi sourness leads."},
    points:{
      ko:["콩나물 건더기가 실제로 씹힌다","김치 신맛이 국물 앞에 선다"],
      en:["Real soybean sprouts to chew","Kimchi sourness up front"]},
    reviews:[
      {u:"국물파", s:4, sp:3, t:{ko:"콩나물이 들어 있어서 국물이 시원해요.",en:"The sprouts keep the broth clean."}},
      {u:"숙취엔라면", s:4, sp:3, t:{ko:"해장에 콩나물은 진리예요.",en:"Sprouts are the answer to a hangover."}}]
  },
  {
    id:"matitneun", name:{ko:"맛있는라면",en:"Masitneun Ramyun"}, brand:{ko:"삼양",en:"Samyang"},
    cat:"soup", formats:["bag","cup"],
    posterUrl:"https://www.samyangfoods.co.kr/data/goods/1/2024/02/100072_temp_17072885147036view.jpg",
    posterFrom:"삼양식품 공식몰", tone:"#C24E28",
    taste:{heat:2, salt:4, savor:4, nutty:3, sweet:2, body:4, noodle:3, arom:2},
    price:{bag:1200,cup:1600},
    desc:{ko:"이름 그대로 무난한 국물 라면. 쇠고기와 다시마 국물에 고춧가루를 조금 얹은 정도라, 매운 라면 사이에서 쉬어 가는 역할을 한다.",
          en:"A plain, well-balanced beef-and-kelp broth with only a little chili — the breather between hot bowls."},
    points:{
      ko:["쇠고기·다시마 국물이 무난하게 떨어진다","매운맛이 약해 아이와 나눠 먹기 좋다"],
      en:["Beef and kelp, reliably balanced","Mild enough to share with a child"]},
    reviews:[
      {u:"아이엄마", s:4, sp:1, t:{ko:"아이랑 같이 먹기 좋아요. 자극적이지 않아요.",en:"Good to share with my kid — not aggressive."}},
      {u:"위가약한사람", s:4, sp:2, t:{ko:"속이 편하고 국물이 깔끔해요.",en:"Gentle, with a clean broth."}}]
  },
  {
    id:"maptang-garlic", name:{ko:"맵탱 마늘조개라면",en:"Maeptaeng Garlic Clam"}, brand:{ko:"삼양",en:"Samyang"},
    cat:"soup", formats:["bag"],
    releasedAt:"2023-08",
    posterUrl:"https://www.samyangfoods.com/upload/product/20250404/20250404142535191229.jpg",
    posterFrom:"삼양식품 공식 홈페이지", tone:"#5E6B5A",
    taste:{heat:4, salt:4, savor:5, nutty:1, sweet:1, body:4, noodle:3, arom:4},
    price:{bag:1400},
    desc:{ko:"맵탱 라인의 마늘조개 국물. 조개 육수의 시원함 위에 구운 마늘 향이 얹혀서, 매운데도 국물이 깔끔하게 끝난다.",
          en:"The garlic-clam member of the Maeptaeng line: clam broth with roasted garlic, spicy but clean at the finish."},
    points:{
      ko:["구운 마늘 향이 국물 앞에 온다","조개 육수라 매운맛이 깔끔하게 끝난다"],
      en:["Roasted garlic leads","Clam broth keeps the heat clean"]},
    reviews:[
      {u:"매운맛연구소", s:5, sp:4, t:{ko:"마늘조개 조합이 진짜 잘 맞아요.",en:"Garlic and clam genuinely work together."}},
      {u:"국물파", s:4, sp:4, t:{ko:"맵탱 중에 제일 좋아요. 국물이 시원해요.",en:"My favourite Maeptaeng — the broth is bright."}}]
  },
  {
    id:"samyang1963", name:{ko:"삼양1963",en:"Samyang 1963"}, brand:{ko:"삼양",en:"Samyang"},
    cat:"soup", formats:["bag"],
    releasedAt:"2025-11",
    posterUrl:"https://www.samyangfoods.com/upload/product/20260917/20260917104035290567.jpg",
    posterFrom:"삼양식품 공식 홈페이지", tone:"#8C6A3F",
    taste:{heat:3, salt:4, savor:5, nutty:4, sweet:1, body:5, noodle:4, arom:2},
    price:{bag:1400},
    desc:{ko:"1963년 삼양라면의 정체성을 현대적으로 다시 만든 프리미엄 라면. 옛 우지 유탕 방식을 되살려 면과 국물의 고소함이 다르고, 값도 두 배다.",
          en:"Samyang's 60th-anniversary premium rework of the 1963 original, reviving the old beef-tallow frying — nuttier noodle and broth, at double the price."},
    points:{
      ko:["우지 유탕 특유의 고소함이 살아 있다","국물이 진하고 면이 굵다"],
      en:["The beef-tallow fry comes through","Deep broth, thick noodle"]},
    reviews:[
      {u:"국물파", s:5, sp:2, t:{ko:"값이 있지만 국물은 확실히 다릅니다.",en:"Pricey, but the broth is genuinely different."}},
      {u:"신상헌터", s:4, sp:2, t:{ko:"옛날 라면이 이런 맛이었나 싶어요.",en:"It made me wonder if old ramyun tasted like this."}}]
  },
  {
    id:"jjareureu", name:{ko:"짜르르",en:"Jjareureu"}, brand:{ko:"삼양",en:"Samyang"},
    cat:"jjajang", formats:["bag"],
    releasedAt:"2026-07-01",
    posterUrl:"https://www.samyangfoods.com/upload/product/20260703/20260703142455903510.png",
    posterFrom:"삼양식품 공식 홈페이지", tone:"#4B3220",
    taste:{heat:1, salt:4, savor:5, nutty:4, sweet:3, body:5, noodle:5, arom:2},
    price:{bag:1800},
    desc:{ko:"우지로 튀긴 면과 로스팅 짜장스프, 큼직한 소고기 다이스로 만든 2026년 프리미엄 짜장라면. 물을 버리지 않는 조리법이라 우지의 고소함이 소스에 그대로 남는다.",
          en:"A 2026 premium jjajang: noodles fried in beef tallow, a roasted black-bean sauce and big beef dice. You keep the noodle water, so the tallow richness stays in the sauce."},
    points:{
      ko:["우지 유탕면의 고소함이 짜장소스와 겹친다","물을 버리지 않아 국물기 있는 짜장이 된다"],
      en:["Beef-tallow noodles meet the black-bean sauce","No draining, so the jjajang stays saucy"]},
    reviews:[
      {u:"짜장성애자", s:4, sp:1, t:{ko:"짜짜로니보다 세련됐어요. 단맛이 덜해서 좋아요.",en:"More refined than Jjajjaroni — I like the restraint."}},
      {u:"신상헌터", s:4, sp:1, t:{ko:"2026년 짜장 신제품 중엔 이게 제일 나아요.",en:"The best of the 2026 black-bean releases."}}]
  },
  {
    id:"teumsae-kimchi", name:{ko:"틈새라면 매운김치",en:"Teumsae Spicy Kimchi"}, brand:{ko:"팔도",en:"Paldo"},
    cat:"soup", formats:["bag"],
    posterUrl:"https://www.paldofood.co.kr/data/product/132643_noodle-039.png",
    posterFrom:"팔도 공식 홈페이지", tone:"#B93A28",
    taste:{heat:4, salt:4, savor:3, nutty:1, sweet:2, body:3, noodle:4, arom:3},
    price:{bag:1300},
    desc:{ko:"틈새라면에 매운 김치를 더한 버전. 빨계떡의 계란·떡 대신 김치 산미가 들어와서, 매운맛은 그대로인데 국물이 더 시큼하다.",
          en:"Teumsae with spicy kimchi: the egg and rice cake give way to kimchi sourness, so the heat stays but the broth turns sharper."},
    points:{
      ko:["김치 산미가 매운맛 앞에 붙는다","면이 얇아 금방 불지만 빨리 먹으면 쫄깃하다"],
      en:["Kimchi sourness hangs on the heat","Thin noodle — eat fast and it stays springy"]},
    reviews:[
      {u:"매운맛연구소", s:4, sp:4, t:{ko:"빨계떡보다 시큼한 게 오히려 좋아요.",en:"I actually prefer the sourness over 빨계떡."}},
      {u:"국물파", s:4, sp:4, t:{ko:"김치라면인데 매워요. 밥 말면 딱이에요.",en:"A kimchi ramyun that bites — perfect with rice."}}]
  },
  {
    id:"teumsae-gogi", name:{ko:"틈새라면 고기짬뽕",en:"Teumsae Gogi Jjamppong"}, brand:{ko:"팔도",en:"Paldo"},
    cat:"soup", formats:["bag"],
    releasedAt:"2023-01",
    posterUrl:"https://www.paldofood.co.kr/data/product/132851_noodle-040.png",
    posterFrom:"팔도 공식 홈페이지", tone:"#A83A24",
    taste:{heat:4, salt:4, savor:4, nutty:1, sweet:1, body:4, noodle:3, arom:4},
    price:{bag:1400},
    desc:{ko:"틈새라면의 짬뽕 버전. 사골 육수에 베트남 하늘초를 더해 매운맛을 강조했고, 고기 건더기가 들어 있어 국물이 묵직하다.",
          en:"Teumsae as a jjamppong: beef-bone broth with Vietnamese sky chili for heat, and meat pieces that weight the soup."},
    points:{
      ko:["사골 국물에 하늘초 매운맛","고기 건더기가 들어 있어 든든하다"],
      en:["Beef-bone broth with sky chili","Meat pieces make it a meal"]},
    reviews:[
      {u:"매운맛연구소", s:5, sp:4, t:{ko:"틈새라면 매운맛이 짬뽕에도 살아 있어요.",en:"The Teumsae heat survives the jjamppong."}},
      {u:"국물파", s:4, sp:4, t:{ko:"국물이 진해서 좋아요. 면은 좀 얇아요.",en:"I like the deep broth; the noodle is thin."}}]
  },
  {
    id:"ilpum-haemul", name:{ko:"일품해물라면",en:"Ilpum Haemul Ramyun"}, brand:{ko:"팔도",en:"Paldo"},
    cat:"soup", formats:["bag"],
    posterUrl:"https://www.paldofood.co.kr/data/product/132719_noodle-120.png",
    posterFrom:"팔도 공식 홈페이지", tone:"#C0603A",
    taste:{heat:3, salt:4, savor:4, nutty:1, sweet:1, body:3, noodle:3, arom:3},
    price:{bag:1200},
    desc:{ko:"팔도가 1990년대부터 팔아 온 해물 국물 라면. 오징어·새우 향이 분명하고 매운맛은 중간 정도로, 지금 봐도 구성이 단순하고 정직하다.",
          en:"Paldo's seafood soup ramyun since the 1990s: clear squid and shrimp notes, middle heat, and a recipe that still reads as honest."},
    points:{
      ko:["오징어·새우 향이 분명하다","건더기가 많아 국물이 진하다"],
      en:["Distinct squid and shrimp","Generous bits make the broth deep"]},
    reviews:[
      {u:"국물파", s:4, sp:3, t:{ko:"옛날 라면인데 아직도 맛있어요.",en:"An old product that still tastes good."}},
      {u:"숙취엔라면", s:4, sp:3, t:{ko:"해물 국물이 생각날 때 이걸 먹어요.",en:"This is what I eat when I want seafood broth."}}]
  },
  {
    id:"namja", name:{ko:"남자라면",en:"Namja Ramyun"}, brand:{ko:"팔도",en:"Paldo"},
    cat:"soup", formats:["bag"],
    posterUrl:"https://www.paldofood.co.kr/data/product/142412_noodle-031.png",
    posterFrom:"팔도 공식 홈페이지", tone:"#8A2B21",
    taste:{heat:5, salt:4, savor:3, nutty:1, sweet:1, body:3, noodle:3, arom:4},
    price:{bag:1200},
    desc:{ko:"‘남자라면’이라는 이름값을 하는 매운 국물 라면. 향신료와 고추가 앞에 서고 감칠맛은 뒤로 빠져서, 매운맛만 보고 고르는 쪽이다.",
          en:"A hot soup ramyun that lives up to the name: spice and chili up front, savouriness behind. One for people buying on heat alone."},
    points:{
      ko:["고추·향신료 매운맛이 바로 온다","감칠맛보다 매운맛이 먼저다"],
      en:["Chili and spice hit immediately","Heat before depth"]},
    reviews:[
      {u:"매운맛연구소", s:4, sp:4, t:{ko:"이름값은 해요. 매운맛만 원하면 이거.",en:"It earns the name — pick it for heat alone."}},
      {u:"맵찔이", s:2, sp:4, t:{ko:"저는 절반도 못 먹었어요.",en:"I could not finish half a bowl."}}]
  },
  {
    id:"bibim-hot", name:{ko:"팔도비빔면 매운맛",en:"Paldo Bibimmyeon Hot"}, brand:{ko:"팔도",en:"Paldo"},
    cat:"mix", formats:["bag"],
    posterUrl:"https://www.paldofood.co.kr/data/product/142115_noodle-003.png",
    posterFrom:"팔도 공식 홈페이지", tone:"#C4331F",
    taste:{heat:4, salt:4, savor:3, nutty:1, sweet:4, body:3, noodle:5, arom:3},
    price:{bag:1300},
    desc:{ko:"팔도비빔면의 매운 버전. 원래의 달콤새콤한 양념에 고추를 더해, 단맛 뒤에 매운맛이 따라오는 구조다.",
          en:"Paldo Bibimmyeon, hot: the sweet-sour dressing with chili added, so the heat follows the sugar."},
    points:{
      ko:["단맛 다음에 매운맛이 온다","면발은 원조와 같은 쫄깃함"],
      en:["Sugar first, heat after","Same springy noodle as the original"]},
    reviews:[
      {u:"면치기장인", s:4, sp:4, t:{ko:"비빔면이 순하다고 느낀 사람에게 좋아요.",en:"Good if regular bibimmyeon feels too mild."}},
      {u:"매운맛연구소", s:3, sp:4, t:{ko:"매운맛이 오래 남지 않는 게 아쉬워요.",en:"I wish the heat lasted longer."}}]
  },
  {
    id:"seolleong", name:{ko:"진국 설렁탕면",en:"Jinguk Seolleongtang"}, brand:{ko:"팔도",en:"Paldo"},
    cat:"soup", formats:["bag"],
    posterUrl:"https://www.paldofood.co.kr/data/product/131353_noodle-034.png",
    posterFrom:"팔도 공식 홈페이지", tone:"#C9B89A",
    taste:{heat:1, salt:4, savor:4, nutty:3, sweet:1, body:4, noodle:3, arom:2},
    price:{bag:1100},
    desc:{ko:"설렁탕 국물을 그대로 라면으로 만든 제품. 뽀얀 국물에 소고기 향이 진하고 매운맛이 없어서, 라면인데 해장국에 가깝다.",
          en:"Seolleongtang as ramyun: milky broth, deep beef aroma, no heat at all — closer to a hangover soup than a ramyun."},
    points:{
      ko:["뽀얀 설렁탕 국물에 소고기 향","매운맛이 없어 아침에 먹기 좋다"],
      en:["Milky broth with beef aroma","No heat, so it works at breakfast"]},
    reviews:[
      {u:"숙취엔라면", s:5, sp:1, t:{ko:"해장국 대신 먹어요. 파 넣으면 진짜 설렁탕.",en:"I use it instead of soup — scallion makes it real."}},
      {u:"국물파", s:4, sp:1, t:{ko:"국물이 뽀얗고 진해요. 소금은 직접 맞춰야 해요.",en:"Thick and milky; you salt it yourself."}}]
  },
  {
    id:"roasting-jeongmyeon", name:{ko:"로스팅 정면",en:"Roasting Jeongmyeon"}, brand:{ko:"풀무원",en:"Pulmuone"},
    cat:"soup", formats:["bag"],
    posterUrl:"https://shop-pulmuone.edge.naverncp.com//BOS/il/2024/12/20/640_39D83C01FAB649D6881F.jpg",
    posterFrom:"풀무원 공식몰", tone:"#5C7A55",
    taste:{heat:1, salt:2, savor:4, nutty:3, sweet:1, body:2, noodle:4, arom:1},
    price:{bag:1400},
    desc:{ko:"콩 채수와 장으로 국물을 낸 비건 라면. 튀기지 않은 건면에 로스팅 공법을 써서, 기름기 없이도 국물이 진하다.",
          en:"A vegan ramyun built on soy broth and soy sauce, with a non-fried noodle roasted for depth — clean but not thin."},
    points:{
      ko:["콩·버섯 국물이 기름지지 않게 진하다","건면인데도 면이 쫄깃하다"],
      en:["Soy and mushroom depth without grease","A non-fried noodle that still chews"]},
    reviews:[
      {u:"위가약한사람", s:5, sp:1, t:{ko:"속이 정말 편해요. 라면인데 부담이 없어요.",en:"Genuinely easy on the stomach."}},
      {u:"자취요리사", s:3, sp:1, t:{ko:"기름진 라면이 당길 때 대신 먹어요.",en:"My substitute when I want ramyun but not the oil."}}]
  },
  {
    id:"roasting-jjajang-fagi", name:{ko:"로스팅짜장면 파기름",en:"Roasting Jjajang Pa-gireum"}, brand:{ko:"풀무원",en:"Pulmuone"},
    cat:"jjajang", formats:["bag"],
    posterUrl:"https://shop-pulmuone.edge.naverncp.com//BOS/il/2024/04/09/640_1A0524F379FF4061B5A7.jpg",
    posterFrom:"풀무원 공식몰", tone:"#4F3A22",
    taste:{heat:1, salt:4, savor:4, nutty:3, sweet:4, body:4, noodle:4, arom:2},
    price:{bag:1300},
    desc:{ko:"춘장·양파·고기를 세 번 볶은 풀무원의 짜장 건면. 파기름을 더해 단맛보다 향이 앞서고, 면은 튀기지 않아 담백하다.",
          en:"Pulmuone's roasted black-bean noodle, with the chunjang, onion and pork fried three times plus scallion oil — aroma before sweetness, on a non-fried noodle."},
    points:{
      ko:["파기름 향이 짜장 위에 올라온다","건면이라 기름기가 적다"],
      en:["Scallion oil over the black bean","A non-fried noodle, so it is light"]},
    reviews:[
      {u:"짜장성애자", s:4, sp:1, t:{ko:"파기름 향이 진짜 좋아요. 단맛은 적어요.",en:"The scallion oil is lovely, and it is not sweet."}},
      {u:"위가약한사람", s:4, sp:1, t:{ko:"짜장인데 속이 편해요.",en:"Jjajang that sits easy."}}]
  },
  {
    id:"roasting-seoul", name:{ko:"로스팅 서울라면",en:"Roasting Seoul Ramyun"}, brand:{ko:"풀무원",en:"Pulmuone"},
    cat:"soup", formats:["bag"],
    posterUrl:"https://shop-pulmuone.edge.naverncp.com//BOS/il/2025/06/18/640_4CC26F01C1084F6195CF.jpg",
    posterFrom:"풀무원 공식몰", tone:"#4E5D6B",
    taste:{heat:2, salt:3, savor:4, nutty:3, sweet:2, body:3, noodle:4, arom:2},
    price:{bag:1400},
    desc:{ko:"서울시와 함께 만든 서울 공식 라면. 로스팅한 건면에 다시마·멸치 국물을 얹어, 자극 없이 깔끔한 쪽으로 잡았다.",
          en:"Seoul's official ramyun, made with the city government: a roasted non-fried noodle on kelp and anchovy broth — clean rather than punchy."},
    points:{
      ko:["다시마·멸치 국물이 깔끔하다","건면이라 국물이 맑다"],
      en:["Clean kelp and anchovy broth","A non-fried noodle keeps the broth clear"]},
    reviews:[
      {u:"국물파", s:4, sp:2, t:{ko:"자극적이지 않아서 자주 먹게 돼요.",en:"Not aggressive, so I eat it often."}},
      {u:"위가약한사람", s:4, sp:1, t:{ko:"밤에 먹어도 부담이 없어요.",en:"No trouble even late at night."}}]
  },
  {
    id:"mishi-eolkeun", name:{ko:"더미식 장인라면 얼큰한맛",en:"The Mishi Jangin Ramyun Spicy"}, brand:{ko:"하림",en:"Harim"},
    cat:"soup", formats:["bag"],
    posterUrl:"https://m.the-mishik.com/web/product/medium/202605/dd4534c8fa03fba8f34130cd75cd786d.jpg",
    posterFrom:"더미식 공식몰", tone:"#B03A2A",
    taste:{heat:4, salt:4, savor:5, nutty:2, sweet:1, body:4, noodle:4, arom:3},
    price:{bag:2200},
    desc:{ko:"하림이 더미식 브랜드로 내놓은 프리미엄 봉지라면. 닭 육수에 고추를 얹은 얼큰한 국물이고, 면발과 스프 구성이 일반 라면보다 두껍다. 값은 두 배.",
          en:"Harim's premium bag ramyun under The Mishi: chicken broth with chili, thicker noodle and seasoning than a standard bowl, at twice the price."},
    points:{
      ko:["닭 육수 국물에 고추 향이 올라온다","면발이 굵고 스프가 진하다"],
      en:["Chicken broth with chili on top","Thick noodle, rich seasoning"]},
    reviews:[
      {u:"국물파", s:5, sp:4, t:{ko:"값은 있지만 국물이 진짜 진해요.",en:"Pricey, but the broth is genuinely deep."}},
      {u:"신상헌터", s:4, sp:4, t:{ko:"프리미엄 라면 중엔 이게 제일 무난해요.",en:"The safest of the premium releases."}}]
  },
  {
    id:"mishi-dambak", name:{ko:"더미식 장인라면 담백한맛",en:"The Mishi Jangin Ramyun Light"}, brand:{ko:"하림",en:"Harim"},
    cat:"soup", formats:["bag"],
    posterUrl:"https://m.the-mishik.com/web/product/medium/202605/afffeed4ce4006b81d0efb3c840f4808.jpg",
    posterFrom:"더미식 공식몰", tone:"#C8B48C",
    taste:{heat:1, salt:4, savor:4, nutty:3, sweet:1, body:4, noodle:4, arom:2},
    price:{bag:2200},
    desc:{ko:"장인라면의 순한 쪽. 닭 육수를 맑게 내고 고추를 빼서, 프리미엄 라면인데 매운맛이 전혀 없다.",
          en:"The mild half of the line: clear chicken broth, no chili, so a premium ramyun with no heat at all."},
    points:{
      ko:["맑은 닭 육수에 기름기가 적다","매운맛이 없어 호텔 조식 같은 결"],
      en:["Clear chicken broth, low grease","No heat — closer to a hotel breakfast"]},
    reviews:[
      {u:"아이엄마", s:5, sp:1, t:{ko:"아이도 어른도 다 먹을 수 있어요.",en:"Both my kid and the adults can eat it."}},
      {u:"위가약한사람", s:4, sp:1, t:{ko:"국물이 깔끔하고 면이 좋아요.",en:"Clean broth, good noodle."}}]
  },
  {
    id:"mishi-mapssa", name:{ko:"더미식 장인라면 맵싸한맛",en:"The Mishi Jangin Ramyun Tangy-Hot"}, brand:{ko:"하림",en:"Harim"},
    cat:"soup", formats:["bag"],
    posterUrl:"https://m.the-mishik.com/web/product/medium/202605/402d8b66f8bf481ab99da1d7081e5bc1.jpg",
    posterFrom:"더미식 공식몰", tone:"#A63A2E",
    taste:{heat:5, salt:4, savor:4, nutty:1, sweet:2, body:4, noodle:4, arom:4},
    price:{bag:2200},
    desc:{ko:"장인라면 라인에서 가장 매운 제품. 이름처럼 맵고 싸한 향이 앞에 서고, 국물은 닭 육수라 텁텁하지 않다.",
          en:"The hottest of the Jangin line: a sharp, tangy heat up front, on a chicken broth that stays clean."},
    points:{
      ko:["향이 싸하고 매운맛이 세다","닭 육수라 매운데도 국물이 맑다"],
      en:["Sharp aroma and strong heat","Chicken broth keeps it clean despite the heat"]},
    reviews:[
      {u:"매운맛연구소", s:5, sp:5, t:{ko:"프리미엄 라면 중에 이 정도로 매운 건 드물어요.",en:"Rare for a premium ramyun to be this hot."}},
      {u:"맵찔이", s:3, sp:5, t:{ko:"맛은 좋은데 저한테는 너무 매워요.",en:"Tastes good, but too hot for me."}}]
  },
  {
    id:"mishi-ojingeo", name:{ko:"더미식 오징어라면",en:"The Mishi Squid Ramyun"}, brand:{ko:"하림",en:"Harim"},
    cat:"soup", formats:["bag"],
    posterUrl:"https://m.the-mishik.com/web/product/medium/202508/5f5e227487208127e0f6c43c9cc66bfe.jpg",
    posterFrom:"더미식 공식몰", tone:"#7A5A44",
    taste:{heat:3, salt:4, savor:4, nutty:1, sweet:1, body:4, noodle:4, arom:3},
    price:{bag:2200},
    desc:{ko:"오징어를 앞세운 해물 국물 라면. 오징어 향이 진하고 국물이 검은빛을 띠어서, 오징어짬뽕 계열과는 또 다른 결이다.",
          en:"A seafood soup built on squid: strong squid aroma and a dark broth, a different register from squid jjamppong."},
    points:{
      ko:["오징어 향이 국물 전체에 깔린다","국물 색이 진해 보기에도 진하다"],
      en:["Squid aroma throughout","A dark broth that looks as deep as it tastes"]},
    reviews:[
      {u:"국물파", s:4, sp:3, t:{ko:"오징어 향이 진짜 나요. 해물 좋아하면 추천.",en:"The squid is real — recommended if you like seafood."}},
      {u:"신상헌터", s:3, sp:3, t:{ko:"값이 세서 자주는 못 먹겠어요.",en:"Too pricey to eat often."}}]
  },
  {
    id:"pulmu-hongge", name:{ko:"로스팅 짬뽕 홍게",en:"Roasting Jjamppong Hong-ge"}, brand:{ko:"풀무원",en:"Pulmuone"},
    cat:"soup", formats:["bag"],
    posterUrl:"https://shop-pulmuone.edge.naverncp.com//BOS/il/2023/02/03/640_1FDBD05A121D4EC681E2.jpg",
    posterFrom:"풀무원 공식몰", tone:"#B2503A",
    taste:{heat:3, salt:4, savor:4, nutty:2, sweet:2, body:3, noodle:4, arom:3},
    price:{bag:1400},
    desc:{ko:"홍게를 넣은 풀무원의 짬뽕 건면. 게 국물의 단맛이 먼저 오고 매운맛은 뒤에 붙어서, 일반 짬뽕 라면보다 순하다.",
          en:"Pulmuone's crab jjamppong on a non-fried noodle: crab sweetness first, heat behind, milder than a standard jjamppong."},
    points:{
      ko:["게 국물의 단맛이 먼저 온다","건면이라 국물이 기름지지 않다"],
      en:["Crab sweetness arrives first","A non-fried noodle keeps the broth light"]},
    reviews:[
      {u:"국물파", s:4, sp:3, t:{ko:"게 향이 은근히 좋아요. 매운맛은 약해요.",en:"The crab is subtle and good; the heat is mild."}},
      {u:"아이엄마", s:4, sp:2, t:{ko:"아이도 먹을 수 있는 짬뽕이에요.",en:"A jjamppong my kid can eat."}}]
  },
  {
    id:"shin-geonmyeon", name:{ko:"신라면 건면",en:"Shin Ramyun Non-fried"}, brand:{ko:"농심",en:"Nongshim"},
    cat:"soup", formats:["bag"],
    posterUrl:"https://m.nongshimmall.com/web/product/big/202407/67c37cc8cca331bca2fecab509565311.jpg",
    posterFrom:"농심몰", tone:"#B3121F",
    taste:{heat:4, salt:4, savor:4, nutty:3, sweet:1, body:3, noodle:3, arom:3},
    price:{bag:1300},
    desc:{ko:"신라면을 튀기지 않은 건면으로 다시 만든 버전. 쇠고기·고추 국물은 그대로 두고 면만 공기로 말려, 국물에 기름이 적고 뒷맛이 담백하다.",
          en:"Shin Ramyun rebuilt on a non-fried noodle: the beef-and-chili broth is untouched, but the noodle is air-dried rather than fried, so the bowl stays light."},
    points:{
      ko:["국물은 신라면 그대로, 면만 담백하다","튀기지 않아 국물에 뜨는 기름이 적다","유탕면보다 끓이는 시간이 길고 면이 쉽게 불는다"],
      en:["Same Shin broth, a lighter noodle","Far less oil floating on the soup","Needs a longer boil and softens quickly"]},
    reviews:[
      {u:"위가약한사람", s:4, sp:3, t:{ko:"밤에 먹어도 속이 덜 부대껴요.",en:"Easier on my stomach late at night."}},
      {u:"신상헌터", s:4, sp:4, t:{ko:"면은 확실히 가벼운데 국물은 신라면 그대로예요.",en:"The noodle is lighter but the broth is pure Shin."}},
      {u:"면치기장인", s:3, sp:4, t:{ko:"쫄깃함은 역시 유탕면이 낫더라고요.",en:"The fried noodle still wins on chew."}}]
  },
  {
    id:"shin-geonmyeon-cup", name:{ko:"신라면 건면 사발",en:"Shin Ramyun Non-fried Bowl"}, brand:{ko:"농심",en:"Nongshim"},
    cat:"soup", formats:["cup"],
    posterUrl:"https://m.nongshimmall.com/web/product/big/202607/92f5fd47bc6a11d00a06530ab4c49e0d.jpg",
    posterFrom:"농심몰", tone:"#C8102F",
    taste:{heat:4, salt:4, savor:4, nutty:3, sweet:1, body:3, noodle:3, arom:3},
    price:{cup:1700},
    desc:{ko:"신라면 건면을 사발에 담은 77g 컵버전. 양이 적어 가볍게 한 끼 하기 좋고, 물만 부으면 되는 조리 편의성은 그대로다.",
          en:"The non-fried Shin in a 77g bowl — a lighter portion with the same pour-and-wait convenience."},
    points:{
      ko:["77g 소용량이라 야식으로 부담이 적다","건면이라 국물이 맑다"],
      en:["A 77g portion that sits light as a late-night bowl","A clear broth thanks to the non-fried noodle"]},
    reviews:[
      {u:"야식탐험가", s:4, sp:3, t:{ko:"양이 적어서 오히려 잘 맞아요.",en:"The small portion actually suits me."}},
      {u:"컵라면러", s:4, sp:4, t:{ko:"사발인데도 건면 특유의 담백함이 살아 있어요.",en:"Even in a bowl the non-fried character survives."}}]
  },
  {
    id:"soon-veggie", name:{ko:"순라면",en:"Soon Veggie Ramyun"}, brand:{ko:"농심",en:"Nongshim"},
    cat:"soup", formats:["bag"],
    posterUrl:"https://m.nongshimmall.com/web/product/big/202604/1e6c3871413729a75b11426156abf351.jpg",
    posterFrom:"농심몰", tone:"#5C7A55",
    taste:{heat:2, salt:4, savor:4, nutty:2, sweet:1, body:3, noodle:3, arom:2},
    price:{bag:1325},
    desc:{ko:"고기·해물·유제품을 넣지 않고 만든 비건 라면. 야채 육수의 담백한 국물이 중심이고, 미국·유럽 비건 채널에서 먼저 알려진 뒤 국내에도 들어왔다. 열풍건조 건면으로 100g 370kcal·나트륨 1,790mg. 4입 5,300원(봉당 1,325원).",
          en:"A vegan ramyun with no meat, seafood or dairy: a vegetable broth at the centre, known first through vegan shelves in the US and Europe before reaching Korea. Hot-air-dried noodle, 100 g, 370 kcal, 1,790 mg sodium. ₩5,300 for four packs (₩1,325 each)."},
    points:{
      ko:["동물성 원료 없이 만든 비건 라면","야채 육수라 국물이 담백하고 맵기가 낮다","고기 국물을 기대하면 심심하게 느껴진다"],
      en:["Vegan, with no animal ingredients","Light vegetable broth and low heat","Expect beef broth and it will feel thin"]},
    reviews:[
      {u:"해외친구", s:4, sp:2, t:{ko:"비건인 친구가 한국 라면 중 이걸 제일 좋아해요.",en:"My vegan friend rates this above every other Korean ramyun."}},
      {u:"위가약한사람", s:4, sp:1, t:{ko:"국물이 깔끔해서 자주 먹어요.",en:"So clean I eat it often."}},
      {u:"국물파", s:3, sp:2, t:{ko:"맛은 좋은데 진한 맛을 원하면 부족해요.",en:"Good, but not if you want depth."}}]
  },
  {
    id:"baehongdong-makguksu", name:{ko:"배홍동막국수",en:"Baehongdong Makguksu"}, brand:{ko:"농심",en:"Nongshim"},
    cat:"mix", formats:["bag"],
    releasedAt:"2026-02",
    posterUrl:"https://m.nongshimmall.com/web/product/big/202602/3b911872d4ff47b16707f150f619ba31.jpg",
    posterFrom:"농심몰", tone:"#7B4B3A",
    taste:{heat:2, salt:3, savor:3, nutty:3, sweet:3, body:2, noodle:2, arom:3},
    price:{bag:1500},
    desc:{ko:"배홍동 비빔면 라인에 막국수를 더한 2026년 2월 제품. 메밀면에 동치미 양념장을 비벼, 비빔면보다 시원하고 산미가 앞선다.",
          en:"The Baehongdong line's February 2026 addition: buckwheat noodles tossed in dongchimi dressing, cooler and more tart than the original bibimmyeon."},
    points:{
      ko:["메밀면이라 비빔면보다 거칠고 고소하다","동치미 양념장의 산미가 먼저 온다","매운맛은 낮은 편"],
      en:["Buckwheat noodles, rougher and nuttier than bibimmyeon","Dongchimi tang leads","Low heat overall"]},
    reviews:[
      {u:"여름라면", s:5, sp:2, t:{ko:"겨울에 먹으라고 만든 건지 몰라도 여름에도 좋아요.",en:"Not sure it was made for winter — it works in summer too."}},
      {u:"비빔면덕후", s:4, sp:2, t:{ko:"비빔면보다 산미가 있어서 질리지 않아요.",en:"Tarter than bibimmyeon, so it never cloys."}}]
  },
  {
    id:"rappokguri", name:{ko:"라뽁구리 큰사발면",en:"Rappokguri Big Bowl"}, brand:{ko:"농심",en:"Nongshim"},
    cat:"stir", formats:["cup"],
    releasedAt:"2026-01",
    posterUrl:"https://m.nongshimmall.com/web/product/big/202601/9cbc68fa8815c62ae81669074f02e196.jpg",
    posterFrom:"농심몰", tone:"#B4171E",
    taste:{heat:3, salt:4, savor:4, nutty:2, sweet:4, body:4, noodle:3, arom:2},
    price:{cup:1700},
    desc:{ko:"라볶이를 컵라면으로 옮긴 큰사발면. 떡볶이 양념의 단맛과 고추장의 매운맛이 겹치고, 라면 면발이 그 양념을 끌어올린다.",
          en:"Tteokbokki-in-a-cup: sweet gochujang sauce over ramyun noodles, the ramyun version of rabokki."},
    points:{
      ko:["떡볶이 양념이라 단맛 다음에 매운맛이 온다","국물을 남기지 않고 비벼 먹는 방식"],
      en:["Tteokbokki sauce: sweet first, then heat","Tossed, not slurped"]},
    reviews:[
      {u:"자취요리사", s:4, sp:3, t:{ko:"떡볶이 사러 갈 필요가 없어졌어요.",en:"No more trips out for tteokbokki."}},
      {u:"매운맛연구소", s:4, sp:4, t:{ko:"단맛이 꽤 강해서 호불호 갈릴 듯.",en:"Quite sweet — will divide people."}}]
  },
  {
    id:"olive-jjapagetti", name:{ko:"올리브짜파게티",en:"Olive Jjapagetti"}, brand:{ko:"농심",en:"Nongshim"},
    cat:"jjajang", formats:["bag"],
    releasedAt:"2026-08",
    posterUrl:"https://m.nongshimmall.com/web/product/big/202608/e8df19d799527a839e3f296e218b2f79.jpg",
    posterFrom:"농심몰", tone:"#6B4A2A",
    taste:{heat:1, salt:4, savor:4, nutty:4, sweet:4, body:4, noodle:4, arom:2},
    price:{bag:1200},
    desc:{ko:"짜파게티에 올리브유를 더한 2026년 8월 제품. 춘장의 달큰함 위에 올리브 향이 얹혀 기존보다 조금 더 부드럽고, 면에 기름이 고르게 코팅된다.",
          en:"Jjapagetti with olive oil added: the same sweet chunjang, a softer finish and an even coat of oil on the noodle."},
    points:{
      ko:["올리브 향이 춘장 위에 가볍게 얹힌다","기존 짜파게티보다 부드럽고 덜 텁텁하다","물 조절 실패하면 여전히 무너진다"],
      en:["A light olive note over the chunjang","Softer and less cloying than the original","Still unforgiving about water"]},
    reviews:[
      {u:"짜장성애자", s:5, sp:1, t:{ko:"짜파게티 특유의 맛은 살아 있는데 훨씬 부드러워요.",en:"All the Jjapagetti character, far softer."}},
      {u:"자취요리사", s:4, sp:1, t:{ko:"올리브 향이 은근히 좋아요.",en:"The olive note is quietly good."}}]
  },
  {
    id:"noodlefit-saewootang", name:{ko:"누들핏 새우탕맛",en:"Noodle Fit Saewoo-tang"}, brand:{ko:"농심",en:"Nongshim"},
    cat:"soup", formats:["cup"],
    releasedAt:"2026-09",
    posterUrl:"https://m.nongshimmall.com/web/product/big/202609/15fb979280d5ed14edcabac44d6f96e8.jpg",
    posterFrom:"농심몰", tone:"#D9756B",
    taste:{heat:2, salt:4, savor:4, nutty:1, sweet:1, body:2, noodle:2, arom:3},
    price:{cup:1500},
    desc:{ko:"건면으로 만든 저칼로리 라인 '누들핏'의 새우탕맛. 36g 소용량으로 칼로리를 낮추고, 새우탕의 해물 국물은 그대로 살렸다.",
          en:"The low-calorie Noodle Fit line in a saewoo-tang flavour: 36g, with the seafood broth kept intact."},
    points:{
      ko:["36g 소용량이라 칼로리가 낮다","새우탕 특유의 해물 향이 살아 있다","면이 가늘어 금방 불는다"],
      en:["A 36g portion, low calories","Keeps the saewoo-tang seafood aroma","Thin noodles soften fast"]},
    reviews:[
      {u:"다이어트중", s:4, sp:3, t:{ko:"밤에 이 정도면 죄책감이 없어요.",en:"At this size a late-night bowl carries no guilt."}},
      {u:"컵라면러", s:3, sp:3, t:{ko:"맛은 좋은데 양이 진짜 적어요.",en:"Good, but the portion is tiny."}}]
  },
  {
    id:"noodlefitw-maratang", name:{ko:"누들핏W 사천마라탕",en:"Noodle Fit W Sichuan Malatang"}, brand:{ko:"농심",en:"Nongshim"},
    cat:"soup", formats:["cup"],
    releasedAt:"2026-11",
    posterUrl:"https://m.nongshimmall.com/web/product/big/202611/00fe91303a3b2a4b6adec02ab1a3d1db.jpg",
    posterFrom:"농심몰", tone:"#A8321F",
    taste:{heat:4, salt:4, savor:4, nutty:1, sweet:1, body:2, noodle:2, arom:4},
    price:{cup:1600},
    desc:{ko:"누들핏의 'W' 라인으로 나온 사천마라탕맛. 29.1g 건면에 마라의 얼얼한 향과 고추기름을 얹어, 한 끼보다 간식에 가까운 무게로 만들었다.",
          en:"The Noodle Fit 'W' line in Sichuan malatang: 29.1g of non-fried noodle with mala numbing aroma and chili oil — closer to a snack than a meal."},
    points:{
      ko:["화자오의 얼얼함이 매운맛 앞에 붙는다","29g이라 칼로리 부담이 거의 없다","국물이 진해 소용량인데도 자극적이다"],
      en:["Numbing mala before the heat","Barely any calories at 29g","Rich enough to feel punchy for its size"]},
    reviews:[
      {u:"매운맛연구소", s:4, sp:4, t:{ko:"이 크기에 이 정도 얼얼함이면 성공이에요.",en:"This much numbing at this size is a win."}},
      {u:"맵찔이", s:2, sp:5, t:{ko:"작다고 얕봤다가 혼났어요.",en:"I underestimated it because it is small."}}]
  },
  {
    id:"noodlefitw-jjamppong", name:{ko:"누들핏W 광동짬뽕",en:"Noodle Fit W Guangdong Jjamppong"}, brand:{ko:"농심",en:"Nongshim"},
    cat:"soup", formats:["cup"],
    releasedAt:"2026-11",
    posterUrl:"https://m.nongshimmall.com/web/product/big/202611/2d0051c62df85dc14d04a2d177ffc6d9.jpg",
    posterFrom:"농심몰", tone:"#B4472A",
    taste:{heat:3, salt:4, savor:4, nutty:1, sweet:1, body:2, noodle:2, arom:3},
    price:{cup:1600},
    desc:{ko:"누들핏W의 광동식 짬뽕맛. 27.3g 건면에 불맛을 흉내 낸 해물 국물을 붙여, 적은 양에도 짬뽕의 진한 향을 남겼다.",
          en:"Noodle Fit W in a Guangdong-style jjamppong: 27.3g with a smoky seafood broth that keeps the jjamppong aroma despite the size."},
    points:{
      ko:["불맛 나는 해물 국물","27g이라 가볍게 먹기 좋다","건더기는 거의 없다"],
      en:["A smoky seafood broth","Light at 27g","Almost no solids"]},
    reviews:[
      {u:"해물러버", s:4, sp:3, t:{ko:"소용량인데 짬뽕 향이 제대로 나요.",en:"Small, but the jjamppong aroma is real."}},
      {u:"다이어트중", s:4, sp:3, t:{ko:"점심 대용으로 딱이에요.",en:"Perfect as a stand-in lunch."}}]
  },
  {
    id:"shin-toomba", name:{ko:"신라면 툼바",en:"Shin Ramyun Toomba"}, brand:{ko:"농심",en:"Nongshim"},
    cat:"stir", formats:["cup"],
    releasedAt:"2024-11",
    posterUrl:"https://nongshimusa.com/html5/imgs/products/imgs/shin-toomba-bag.jpg",
    posterFrom:"농심 USA", tone:"#1F1B1B",
    taste:{heat:4, salt:4, savor:5, nutty:2, sweet:2, body:5, noodle:4, arom:3},
    price:{cup:2200},
    desc:{ko:"신라면에 표고·튀긴 마늘·청경채와 크림을 더해 '매콤 꾸덕한' 소스로 만든 볶음면. 2024년 말 미국에서 먼저 출시돼 현지 공장에서 생산됐고, 큰사발은 전자레인지 2분이면 완성된다.",
          en:"Shin Ramyun as a creamy, sticky stir-fry with shiitake, fried garlic, bok choy and cream. It launched in the US in late 2024 and is made there; the big bowl takes two minutes in a microwave."},
    points:{
      ko:["크림이 매운맛을 감싸 소스가 꾸덕하게 붙는다","표고와 튀긴 마늘 향이 신라면 위에 얹힌다","면이 굵고 소스가 진해 물 조절이 중요하다"],
      en:["Cream wraps the heat into a thick sauce","Shiitake and fried garlic over the Shin base","Thick noodle and heavy sauce — mind the water"]},
    reviews:[
      {u:"해외친구", s:5, sp:4, t:{ko:"미국 친구들이 이거 때문에 신라면을 다시 찾아요.",en:"My friends in the US came back to Shin because of this."}},
      {u:"크림러버", s:5, sp:4, t:{ko:"까르보 계열과 비교해도 밀리지 않아요.",en:"Holds its own against the carbonara crowd."}},
      {u:"매운맛연구소", s:4, sp:5, t:{ko:"매운맛은 신라면 그대로인데 크림이 붙었어요.",en:"The heat is pure Shin, with cream on top."}}]
  },
  {
    id:"shin-tomyum", name:{ko:"신라면 똠얌",en:"Shin Ramyun Tom Yum"}, brand:{ko:"농심",en:"Nongshim"},
    cat:"soup", formats:["cup"],
    releasedAt:"2024-07",
    posterUrl:"images/nongshim-shin-tomyum.jpg",
    posterFrom:"농심 USA 제품컷", posterFit:"contain", tone:"#C0453A",
    taste:{heat:4, salt:4, savor:4, nutty:1, sweet:2, body:4, noodle:3, arom:5},
    price:{cup:2300},
    desc:{ko:"태국 똠얌꿍의 향을 신라면에 얹은 수출 라인. 레몬그라스·카피르라임·고추의 향이 앞에 서고 신라면의 쇠고기 국물이 뒤를 받친다. 태국·동남아와 미국에서 큰사발로 판매된다.",
          en:"Shin Ramyun with tom yum: lemongrass, kaffir lime and chili up front, beef broth behind. Sold as a big bowl in Thailand, Southeast Asia and the US."},
    points:{
      ko:["레몬그라스 향이 코로 확 올라온다","신라면 국물에 태국 향이 얹혀 이국적이다","향이 강해 호불호가 갈린다"],
      en:["Lemongrass hits the nose first","Shin broth with a Thai accent","A strong aroma that splits people"]},
    reviews:[
      {u:"해외친구", s:5, sp:4, t:{ko:"태국에서 먹어보고 한국에 오면 아쉬워했는데 반가워요.",en:"I missed this after Thailand — glad it exists."}},
      {u:"국물파", s:4, sp:4, t:{ko:"신라면인데 똠얌이에요. 신기하게 잘 어울려요.",en:"It is Shin, but tom yum — and it works."}},
      {u:"맵찔이", s:3, sp:4, t:{ko:"향이 너무 강해서 저는 한 번으로 충분.",en:"The aroma is too much for me; once is enough."}}]
  },
  {
    id:"buldak-cheese", name:{ko:"치즈불닭볶음면",en:"Buldak Cheese"}, brand:{ko:"삼양",en:"Samyang"},
    cat:"stir", formats:["bag"],
    releasedAt:"2016-03",
    posterUrl:"https://www.samyangfoods.com/upload/product/20211119/20211119163601282452.jpg",
    posterFrom:"삼양 브랜드관", tone:"#E8B23A",
    taste:{heat:4, salt:3, savor:3, nutty:2, sweet:3, body:4, noodle:4, arom:2},
    price:{bag:1400},
    desc:{ko:"불닭에 체다·모짜렐라 치즈를 더한 2016년 3월 제품. 매운 치즈 액상스프에 모짜렐라 분말을 따로 붙여, 매운맛과 치즈 풍미가 동시에 온다. 불닭 시리즈의 입문 단계로 자리 잡았다.",
          en:"Buldak plus cheddar and mozzarella, from March 2016: a spicy cheese sauce with a separate mozzarella packet, so heat and cheese arrive together. The entry point of the Buldak family."},
    points:{
      ko:["치즈가 매운맛을 절반쯤 감싼다","모짜렐라 분말이 별첨이라 진하다","불닭 입문용으로 가장 무난"],
      en:["Cheese takes half the sting out","A separate mozzarella packet makes it rich","The safest first step into Buldak"]},
    reviews:[
      {u:"치즈한장", s:5, sp:4, t:{ko:"치즈 좋아하면 이게 불닭 중 최고예요.",en:"If you love cheese, this is the best Buldak."}},
      {u:"맵찔이", s:4, sp:4, t:{ko:"저도 끝까지 먹을 수 있었어요.",en:"I actually finished the bowl."}},
      {u:"매운맛연구소", s:4, sp:4, t:{ko:"치즈가 매운맛을 많이 덮어요.",en:"The cheese covers a lot of the heat."}}]
  },
  {
    id:"buldak-extreme", name:{ko:"핵불닭볶음면",en:"Extreme Buldak (2x)"}, brand:{ko:"삼양",en:"Samyang"},
    cat:"stir", formats:["bag"],
    releasedAt:"2017-01",
    posterUrl:"https://www.samyangfoods.com/upload/product/20211119/20211119163420856440.jpg",
    posterFrom:"삼양 브랜드관", tone:"#111111",
    taste:{heat:5, salt:3, savor:3, nutty:1, sweet:3, body:3, noodle:4, arom:2},
    price:{bag:1400},
    desc:{ko:"불닭볶음면보다 두 배 매운 버전. 삼양 자체 측정 스코빌 지수 8,706으로, 2017년 1월 한정판으로 나왔다가 시리즈에 남았다. 매운맛 챌린지 콘텐츠의 단골이다.",
          en:"Twice the heat of original Buldak: Samyang's own measure puts it at 8,706 SHU. A January 2017 limited release that stayed in the line, and a fixture of spice-challenge videos."},
    points:{
      ko:["불닭의 두 배 매운맛","단맛 뒤에 화력이 몰아친다","우유·치즈 없이는 끝까지 먹기 어렵다"],
      en:["Double the original heat","Sweetness first, then a wall of fire","Hard to finish without milk or cheese"]},
    reviews:[
      {u:"매운맛연구소", s:5, sp:5, t:{ko:"이건 진짜 도전이에요. 국물 한 숟갈도 무서워요.",en:"This is a genuine challenge — even a spoon of sauce is frightening."}},
      {u:"숙취엔라면", s:3, sp:5, t:{ko:"먹고 나면 정신이 번쩍 들어요.",en:"It wakes you right up."}},
      {u:"해외친구", s:5, sp:5, t:{ko:"외국에서 챌린지용으로 제일 유명해요.",en:"The most famous one abroad for challenges."}}]
  },
  {
    id:"buldak-curry", name:{ko:"커리 불닭볶음면",en:"Buldak Curry"}, brand:{ko:"삼양",en:"Samyang"},
    cat:"stir", formats:["bag"],
    posterUrl:"https://www.samyangfoods.com/upload/product/20211119/20211119163230417436.jpg",
    posterFrom:"삼양 브랜드관", tone:"#C98A2E",
    taste:{heat:4, salt:3, savor:3, nutty:2, sweet:2, body:3, noodle:4, arom:4},
    price:{bag:1500},
    desc:{ko:"불닭에 커리 향을 얹은 해외 중심 제품. 매운맛 사이로 커리 향신료가 지나가, 동남아·중동 수출 시장에서 꾸준히 팔린다.",
          en:"Buldak with curry spice, sold mainly abroad: curry aromatics pass through the heat, a steady seller in Southeast Asian and Middle Eastern export markets."},
    points:{
      ko:["커리 향이 매운맛 앞에 먼저 온다","불닭 중 향이 가장 진한 편","국내 매장에서는 보기 어렵다"],
      en:["Curry arrives before the heat","The most aromatic Buldak","Rare on Korean shelves"]},
    reviews:[
      {u:"해외친구", s:5, sp:4, t:{ko:"동남아 마트에서 늘 보이는 불닭이에요.",en:"The Buldak you always see in Southeast Asian stores."}},
      {u:"국물파", s:4, sp:4, t:{ko:"카레향이 매운맛을 부드럽게 만들어요.",en:"The curry softens the burn."}}]
  },
  {
    id:"buldak-mala", name:{ko:"마라 불닭볶음면",en:"Buldak Mala"}, brand:{ko:"삼양",en:"Samyang"},
    cat:"stir", formats:["bag"],
    posterUrl:"https://www.samyangfoods.com/upload/product/20211119/20211119163133601428.jpg",
    posterFrom:"삼양 브랜드관", tone:"#8C1B12",
    taste:{heat:4, salt:3, savor:4, nutty:1, sweet:2, body:3, noodle:4, arom:5},
    price:{bag:1500},
    desc:{ko:"마라를 더한 불닭. 화자오의 얼얼함이 매운맛 앞에 붙어, 중국·동남아 시장에서 마라 열풍과 함께 팔렸다.",
          en:"Buldak with mala: Sichuan pepper's numbing tingle sits in front of the heat, and it rode the mala wave through China and Southeast Asia."},
    points:{
      ko:["화자오 얼얼함 + 불닭 매운맛","향이 강해 첫 입에 놀랄 수 있다","해외 마라 수요를 겨냥한 제품"],
      en:["Numbing Sichuan pepper plus Buldak heat","Strong aroma that shocks on the first bite","Built for overseas mala demand"]},
    reviews:[
      {u:"매운맛연구소", s:5, sp:5, t:{ko:"얼얼함이랑 매운맛이 따로 놀지 않고 붙어 있어요.",en:"The numbing and the heat actually move together."}},
      {u:"해외친구", s:4, sp:5, t:{ko:"중국 친구들이 이 맛을 제일 좋아해요.",en:"My Chinese friends pick this one first."}}]
  },
  {
    id:"buldak-corn", name:{ko:"콘 불닭볶음면",en:"Buldak Corn"}, brand:{ko:"삼양",en:"Samyang"},
    cat:"stir", formats:["bag"],
    posterUrl:"https://www.samyangfoods.com/upload/product/20211119/20211119161928926400.jpg",
    posterFrom:"삼양 브랜드관", tone:"#F0C43A",
    taste:{heat:3, salt:2, savor:3, nutty:3, sweet:5, body:3, noodle:4, arom:2},
    price:{bag:1500},
    desc:{ko:"옥수수 단맛을 얹어 불닭의 매운맛을 끌어내린 버전. 해외에서 매운맛에 익숙하지 않은 입문자용으로 팔린다.",
          en:"Buldak with corn sweetness pulled over the top, sold overseas as the gentle way into the line."},
    points:{
      ko:["옥수수 단맛이 매운맛보다 앞선다","불닭 중 매운맛이 가장 낮은 축","단맛 호불호가 갈린다"],
      en:["Corn sweetness leads","Among the mildest Buldak","Sweet enough to divide people"]},
    reviews:[
      {u:"아이엄마", s:4, sp:3, t:{ko:"아이가 불닭을 먹고 싶다길래 이걸로 줬어요.",en:"My kid wanted Buldak, so this was the one."}},
      {u:"맵찔이", s:5, sp:3, t:{ko:"드디어 끝까지 먹을 수 있는 불닭이에요.",en:"Finally a Buldak I can finish."}}]
  },
  {
    id:"buldak-yakisoba", name:{ko:"야키소바 불닭볶음면",en:"Buldak Yakisoba"}, brand:{ko:"삼양",en:"Samyang"},
    cat:"stir", formats:["bag"],
    posterUrl:"https://www.samyangfoods.co.kr/data/goods/1/2023/07/100008_2023072614564801.jpg",
    posterFrom:"삼양식품 공식몰", tone:"#3E5C3A",
    taste:{heat:3, salt:4, savor:4, nutty:1, sweet:4, body:4, noodle:4, arom:4},
    price:{bag:1700},
    desc:{ko:"불닭 소스에 야키소바의 단짠 소스와 가쓰오 향을 더한 볶음면. 일본식 볶음면의 결에 불닭의 매운맛을 얹어, 매운맛을 낮추고 향을 올린 쪽이다.",
          en:"Buldak sauce with yakisoba's sweet-savoury base and bonito aroma: the Japanese stir-fry register with Buldak heat, tuned milder and more aromatic."},
    points:{
      ko:["가쓰오 향이 불닭 위에 올라온다","단짠 소스라 매운맛이 낮아진다","면이 굵고 소스가 잘 붙는다"],
      en:["Bonito aroma over Buldak","Sweet-savoury sauce keeps the heat low","Thick noodle that holds sauce"]},
    reviews:[
      {u:"면치기장인", s:5, sp:3, t:{ko:"불닭인데 야키소바 먹는 기분이에요.",en:"Buldak that eats like yakisoba."}},
      {u:"해외친구", s:4, sp:3, t:{ko:"일본에서도 이 맛이 제일 팔려요.",en:"This flavour sells best in Japan too."}}]
  },
  {
    id:"snackmyeon", name:{ko:"스낵면",en:"Snackmyeon"}, brand:{ko:"오뚜기",en:"Ottogi"},
    cat:"soup", formats:["bag","cup"],
    posterUrl:"https://cdn.otokimall.com/data/product/detail/20221125/1782267469255xfR5K.1hbljf17f2bmt.jpg",
    posterFrom:"오뚜기몰", tone:"#E4B21E",
    taste:{heat:3, salt:4, savor:3, nutty:1, sweet:1, body:2, noodle:2, arom:4},
    price:{bag:700, cup:1300},
    desc:{ko:"오뚜기의 장수 라면. 얇은 면과 후추 향이 도드라지는 맑은 국물로, 유탕면 특유의 가벼운 식감이 이름값을 한다. 값이 싸서 컵까지 오래 살아남았다.",
          en:"Ottogi's long-runner: thin noodles and a clear broth where black pepper does the work. Light, cheap, and still here in both bag and cup."},
    points:{
      ko:["후추 향이 매운맛을 대신한다","얇은 면이라 금방 익고 빨리 분다","가격이 낮아 부담이 없다"],
      en:["Pepper stands in for chili","Thin noodles cook fast and soften fast","Cheap enough to keep on the shelf"]},
    reviews:[
      {u:"추억의맛", s:5, sp:2, t:{ko:"어릴 때 먹던 그 후추 향이에요.",en:"That is the pepper aroma from my childhood."}},
      {u:"자취요리사", s:4, sp:3, t:{ko:"계란 하나 넣으면 완성이에요.",en:"One egg and it is done."}},
      {u:"국물파", s:3, sp:3, t:{ko:"요즘 입맛엔 조금 심심해요.",en:"A bit plain for today's palate."}}]
  },
  {
    id:"bodeul-cheese", name:{ko:"보들보들 치즈볶음면 매운맛",en:"Bodeulbodeul Cheese Stir-fry Spicy"}, brand:{ko:"오뚜기",en:"Ottogi"},
    cat:"stir", formats:["cup"],
    posterUrl:"https://cdn.otokimall.com/data/product/detail/20250328/1796088008833Xjirz.ubmdbrjyh4qc.jpg",
    posterFrom:"오뚜기몰", tone:"#E8C04A",
    taste:{heat:3, salt:3, savor:3, nutty:2, sweet:4, body:5, noodle:4, arom:2},
    price:{cup:1980},
    desc:{ko:"부드러운 치즈 소스로 비벼 먹는 볶음면. 순한 '보들보들 치즈라면'은 생산이 끝나고 지금은 매운맛 용기 제품만 남아, 치즈의 진한 맛에 매운맛을 얹은 형태로 명맥을 잇는다.",
          en:"A stir-fry built on soft cheese sauce. The mild original has gone out of production; the spicy cup is what remains, keeping the cheese and adding heat."},
    points:{
      ko:["치즈 소스가 진하고 꾸덕하다","매운맛은 치즈에 감겨 낮게 느껴진다","순한 원조는 단종되어 지금은 매운맛만"],
      en:["Thick, clingy cheese sauce","Cheese hides most of the heat","The mild original is discontinued"]},
    reviews:[
      {u:"크림러버", s:5, sp:3, t:{ko:"치즈가 진짜 보들보들해요. 이름이 아깝지 않아요.",en:"The cheese really is soft — the name earns itself."}},
      {u:"치즈한장", s:4, sp:4, t:{ko:"매운맛이라도 치즈 덕에 부담이 없어요.",en:"Even the spicy one is easy thanks to the cheese."}}]
  },
  {
    id:"mayeol", name:{ko:"마열라면",en:"Maeyeol Ramyun"}, brand:{ko:"오뚜기",en:"Ottogi"},
    cat:"soup", formats:["bag","cup"],
    posterUrl:"https://cdn.otokimall.com/data/product/detail/20230901/1782098668430krhzq.rl52i5s6qhq1.jpg",
    posterFrom:"오뚜기몰", tone:"#D2281C",
    taste:{heat:4, salt:4, savor:3, nutty:1, sweet:1, body:3, noodle:3, arom:5},
    price:{bag:1000, cup:1400},
    desc:{ko:"열라면 계열의 매운 국물에 마늘 향을 앞세운 제품. 이름처럼 마늘과 열(매운맛)이 같이 오고, 향이 코로 올라와 국물 한 숟갈부터 강하다.",
          en:"The Yeol Ramyun style of hot broth pushed with garlic: garlic and heat together, an aroma that climbs the nose from the first spoon."},
    points:{
      ko:["마늘 향이 국물 전체를 장악한다","열라면보다 매운맛이 둥글다","마늘 좋아하면 대체 불가"],
      en:["Garlic dominates the broth","Rounder heat than Yeol Ramyun","Irreplaceable if you love garlic"]},
    reviews:[
      {u:"매운맛연구소", s:4, sp:4, t:{ko:"마늘 향이 진짜 세요. 다음 날도 냄새가 남아요.",en:"The garlic is serious — it lingers into tomorrow."}},
      {u:"숙취엔라면", s:5, sp:5, t:{ko:"해장으로 이만한 게 없어요.",en:"Nothing beats it for a hangover."}}]
  },
  {
    id:"jjasullang", name:{ko:"짜슐랭",en:"Jjachelin"}, brand:{ko:"오뚜기",en:"Ottogi"},
    cat:"jjajang", formats:["bag","cup"],
    releasedAt:"2022-04",
    posterUrl:"https://cdn.otokimall.com/data/product/detail/20240930/1793147937858ZcBxl.1hrmifuv6fmn9.jpg",
    posterFrom:"오뚜기몰", tone:"#4C3220",
    taste:{heat:2, salt:4, savor:4, nutty:3, sweet:4, body:4, noodle:4, arom:3},
    price:{bag:1500, cup:1800},
    desc:{ko:"물을 버리지 않고 국물을 자작하게 졸이는 '복작복작' 조리법으로 나온 짜장라면. 고온 로스팅한 춘장에 파기름과 양파기름을 따로 붙여, 단맛보다 진한 풍미가 앞선다.",
          en:"A jjajang ramyun built on Ottogi's no-drain 'bopjak' method: high-roasted chunjang with separate scallion and onion oils, so depth leads instead of sweetness."},
    points:{
      ko:["물을 버리지 않아 건더기 손실이 없다","파기름·양파기름이 향을 받쳐준다","짜파게티보다 덜 달고 진하다"],
      en:["No draining, so nothing is lost","Scallion and onion oils carry the aroma","Less sweet and deeper than Jjapagetti"]},
    reviews:[
      {u:"짜장성애자", s:5, sp:1, t:{ko:"덜 달아서 좋아요. 짜장맛이 진짜 진해요.",en:"Less sweet, and the chunjang is genuinely deep."}},
      {u:"자취요리사", s:4, sp:2, t:{ko:"물 버리는 번거로움이 없어서 자주 먹어요.",en:"No draining hassle, so I eat it often."}},
      {u:"면치기장인", s:4, sp:1, t:{ko:"면이 찰져서 소스가 잘 붙어요.",en:"The noodle is sticky enough to hold the sauce."}}]
  },
  {
    id:"sunhuchu-sagol", name:{ko:"순후추라면 사골곰탕맛",en:"Soon Huchu Sagol Gomtang"}, brand:{ko:"오뚜기",en:"Ottogi"},
    cat:"soup", formats:["cup"],
    posterUrl:"https://cdn.otokimall.com/data/product/detail/20221125/18110102_1.jpg",
    posterFrom:"오뚜기몰", tone:"#9C8B6E",
    taste:{heat:2, salt:4, savor:4, nutty:2, sweet:1, body:3, noodle:3, arom:4},
    price:{cup:1600},
    desc:{ko:"후추를 앞세운 '순후추라면' 라인의 사골곰탕맛. 사골 국물의 뽀얀 맛에 후추 향이 얹혀, 매운맛보다 향으로 따뜻한 쪽이다.",
          en:"The pepper-forward Soon Huchu line in a sagol gomtang flavour: milky beef-bone broth with black pepper on top — warmth through aroma rather than heat."},
    points:{
      ko:["사골 국물의 뽀얀 맛이 중심","후추 향이 은은하게 올라온다","매운맛이 낮아 아침에도 무난"],
      en:["Milky beef-bone broth at the centre","A soft lift of black pepper","Low heat, easy in the morning"]},
    reviews:[
      {u:"숙취엔라면", s:5, sp:2, t:{ko:"후추 향이 해장에 딱이에요.",en:"The pepper is exactly what a hangover needs."}},
      {u:"위가약한사람", s:4, sp:1, t:{ko:"국물이 부드러워서 좋아요.",en:"The broth is gentle, which suits me."}}]
  },
  {
    id:"ari-bongole", name:{ko:"아리 모던누들 봉골레",en:"ARIH Modern Noodle Bongole"}, brand:{ko:"팔도",en:"Paldo"},
    cat:"stir", formats:["bag"],
    releasedAt:"2026-06-01",
    posterUrl:"https://www.paldofood.co.kr/data/product/103538_noodle-053.png",
    posterFrom:"팔도 공식 홈페이지", tone:"#2E4A5C", posterFit:"contain",
    taste:{heat:1, salt:4, savor:5, nutty:2, sweet:1, body:4, noodle:4, arom:3},
    price:{bag:2500},
    desc:{ko:"팔도·hy가 방탄소년단과 함께 기획한 브랜드 '아리'의 볶음면. 페투치니 스타일로 넓힌 면에 올리브오일·마늘·조개 감칠맛의 봉골레 소스를 붙였다. 2026년 4월 미국 월마트에서 먼저 나가 3일 만에 베스트셀러 배지를 받았고, 국내에는 6월에 들어왔다.",
          en:"From ARIH, the Paldo-hy brand planned with BTS: a fettuccine-wide noodle with a bongole sauce of olive oil, garlic and clam. It hit US Walmart in April 2026 and took a bestseller badge within three days before launching in Korea that June."},
    points:{
      ko:["면이 라면보다 5mm 넓은 페투치니 스타일","조개·마늘 감칠맛이 액상소스에 진하게 배어 있다","매운맛이 거의 없어 파스타처럼 먹힌다"],
      en:["A noodle about 5mm wider than standard, fettuccine style","Clam and garlic deep in the liquid sauce","Almost no heat — it eats like pasta"]},
    reviews:[
      {u:"파스타러", s:5, sp:1, t:{ko:"라면인데 포크로 먹는 기분이에요.",en:"It is ramyun, but it feels like a fork dish."}},
      {u:"해외친구", s:5, sp:1, t:{ko:"월마트에서 먼저 봤는데 한국에도 들어왔네요.",en:"Saw it at Walmart first — good to see it here."}},
      {u:"신상헌터", s:4, sp:2, t:{ko:"값이 있지만 면발이 진짜 다릅니다.",en:"Pricey, but the noodle is genuinely different."}}]
  },
  {
    id:"ari-truffle-bulgogi", name:{ko:"아리 모던누들 트러플불고기",en:"ARIH Modern Noodle Truffle Bulgogi"}, brand:{ko:"팔도",en:"Paldo"},
    cat:"stir", formats:["bag"],
    releasedAt:"2026-06-01",
    posterUrl:"https://www.paldofood.co.kr/data/product/103711_noodle-058.png",
    posterFrom:"팔도 공식 홈페이지", tone:"#4A3B2A", posterFit:"contain",
    taste:{heat:1, salt:3, savor:4, nutty:3, sweet:2, body:4, noodle:4, arom:5},
    price:{bag:2500},
    desc:{ko:"아리 모던누들의 트러플불고기맛. 짭짤한 불고기 간장 소스에 송로버섯 향을 얹어, 향이 앞서고 단맛은 낮춘 쪽이다.",
          en:"ARIH Modern Noodle in truffle bulgogi: a savoury soy-bulgogi base lifted with truffle, aroma first and sweetness kept down."},
    points:{
      ko:["송로버섯 향이 소스 위에 뚜렷하게 남는다","불고기 간장의 짭짤함이 중심","향이 강해 호불호이 갈린다"],
      en:["Truffle stays clear above the sauce","Savoury bulgogi soy at the centre","A strong aroma that splits people"]},
    reviews:[
      {u:"파스타러", s:5, sp:1, t:{ko:"트러플 향이 진짜 나요. 이 값이면 납득해요.",en:"The truffle is real — worth the price."}},
      {u:"고소한게좋아", s:4, sp:2, t:{ko:"향은 좋은데 조금 인공적이에요.",en:"Good aroma, slightly artificial."}}]
  },
  {
    id:"ari-gochujang-butter", name:{ko:"아리 모던누들 고추장버터",en:"ARIH Modern Noodle Gochujang Butter"}, brand:{ko:"팔도",en:"Paldo"},
    cat:"stir", formats:["bag"],
    releasedAt:"2026-06-01",
    posterUrl:"https://www.paldofood.co.kr/data/product/103803_noodle-055.png",
    posterFrom:"팔도 공식 홈페이지", tone:"#9C3A24", posterFit:"contain",
    taste:{heat:2, salt:3, savor:4, nutty:2, sweet:3, body:4, noodle:4, arom:2},
    price:{bag:2500},
    desc:{ko:"고추장에 버터를 섞은 아리 모던누들. 고추장의 짭짤한 단맛을 버터가 부드럽게 감싸, K소스를 서양식 면에 얹은 구성이다.",
          en:"ARIH Modern Noodle with gochujang and butter: the salty-sweet of gochujang softened by butter — a Korean sauce on a Western noodle."},
    points:{
      ko:["고추장의 단맛을 버터가 감싼다","매운맛은 낮고 진한 맛이 강하다","면이 넓어 소스가 두껍게 붙는다"],
      en:["Butter wraps gochujang's sweetness","Low heat, heavy body","The wide noodle takes a thick coat"]},
    reviews:[
      {u:"자취요리사", s:5, sp:2, t:{ko:"고추장에 버터를 넣을 생각을 하다니요.",en:"Gochujang with butter — who thought of this."}},
      {u:"맵찔이", s:4, sp:1, t:{ko:"매운맛이 거의 없어서 좋았어요.",en:"Almost no heat, which I liked."}}]
  },
  {
    id:"ari-huchu-rabokki", name:{ko:"아리 모던누들 후추라볶이",en:"ARIH Modern Noodle Pepper Rabokki"}, brand:{ko:"팔도",en:"Paldo"},
    cat:"stir", formats:["bag"],
    releasedAt:"2026-06-01",
    posterUrl:"https://www.paldofood.co.kr/data/product/103920_noodle-059.png",
    posterFrom:"팔도 공식 홈페이지", tone:"#B23A2A", posterFit:"contain",
    taste:{heat:3, salt:4, savor:3, nutty:1, sweet:4, body:4, noodle:4, arom:3},
    price:{bag:2500},
    desc:{ko:"떡볶이를 재해석한 아리 모던누들. 떡볶이 양념의 단맛에 후추를 더해, 라볶이를 서양식 넓은 면으로 옮긴 맛이다.",
          en:"ARIH's take on tteokbokki: tteokbokki sauce with black pepper, rabokki moved onto a wide Western noodle."},
    points:{
      ko:["떡볶이 양념의 단맛이 먼저 온다","후추가 뒤에서 매운맛을 받친다","떡은 없고 면으로만 만든 라볶이"],
      en:["Tteokbokki sweetness first","Pepper holds the heat from behind","No rice cakes — rabokki by noodle alone"]},
    reviews:[
      {u:"비빔면덕후", s:4, sp:2, t:{ko:"떡이 없어서 아쉽지만 양념은 진짜 떡볶이예요.",en:"Miss the rice cakes; the sauce is real tteokbokki."}},
      {u:"야식탐험가", s:4, sp:3, t:{ko:"후추가 의외로 잘 어울려요.",en:"The pepper works better than expected."}}]
  },
  {
    id:"ari-gim-original", name:{ko:"아리 모던누들 김볶음면 오리지널",en:"ARIH Modern Noodle Seaweed Original"}, brand:{ko:"팔도",en:"Paldo"},
    cat:"stir", formats:["bag"],
    releasedAt:"2026-06-01",
    posterUrl:"https://www.paldofood.co.kr/data/product/104010_noodle-057.png",
    posterFrom:"팔도 공식 홈페이지", tone:"#2F4A34", posterFit:"contain",
    taste:{heat:1, salt:4, savor:3, nutty:4, sweet:2, body:3, noodle:4, arom:3},
    price:{bag:2500},
    desc:{ko:"김을 활용한 아리 모던누들의 대표 맛. 볶은 김과 참기름의 고소함이 소스의 중심이고, 매운맛은 거의 없다. 해외에서 인기가 높은 김이 소재다.",
          en:"The seaweed flavour at the centre of ARIH Modern Noodle: roasted gim and sesame oil carry the sauce, with essentially no heat — seaweed being the ingredient that sells abroad."},
    points:{
      ko:["볶은 김과 참기름의 고소함이 중심","매운맛이 없어 아이도 먹을 만하다","면이 넓어 김가루가 잘 붙는다"],
      en:["Roasted gim and sesame lead","No heat at all","The wide noodle catches the seaweed"]},
    reviews:[
      {u:"고소한게좋아", s:5, sp:1, t:{ko:"김 향이 진짜 좋아요. 밥에 비벼도 맛있을 듯.",en:"The seaweed aroma is lovely — would work on rice too."}},
      {u:"해외친구", s:4, sp:1, t:{ko:"김이 해외에서 인기라더니 이런 맛이군요.",en:"So this is why seaweed sells abroad."}}]
  },
  {
    id:"ari-gim-spicy", name:{ko:"아리 모던누들 김볶음면 매운맛",en:"ARIH Modern Noodle Seaweed Spicy"}, brand:{ko:"팔도",en:"Paldo"},
    cat:"stir", formats:["bag"],
    releasedAt:"2026-06-01",
    posterUrl:"https://www.paldofood.co.kr/data/product/104103_noodle-056.png",
    posterFrom:"팔도 공식 홈페이지", tone:"#7A2B1E", posterFit:"contain",
    taste:{heat:3, salt:4, savor:3, nutty:4, sweet:2, body:4, noodle:4, arom:3},
    price:{bag:2500},
    desc:{ko:"김볶음면 오리지널에 고추를 더한 버전. 김의 고소함은 그대로 두고 매운맛만 올려, 같은 라인의 두 제품이 확실히 갈린다.",
          en:"The seaweed noodle with chili added: same roasted gim, more heat, so the two versions of the line clearly split."},
    points:{
      ko:["김의 고소함 위에 고추가 얹힌다","오리지널보다 진하고 매운맛이 살아 있다","매운맛은 중간 정도"],
      en:["Chili over roasted seaweed","Deeper and hotter than the original","Medium heat"]},
    reviews:[
      {u:"매운맛연구소", s:4, sp:3, t:{ko:"김 향에 고추가 잘 붙었어요.",en:"The chili sits well on the seaweed."}},
      {u:"국물파", s:4, sp:3, t:{ko:"오리지널보다 이게 더 좋아요.",en:"I prefer this to the original."}}]
  },
  {
    id:"paldo-dosirak", name:{ko:"팔도 도시락",en:"Paldo Doshirak"}, brand:{ko:"팔도",en:"Paldo"},
    cat:"soup", formats:["cup"],
    posterUrl:"https://www.paldofood.co.kr/data/product/141312_noodle-022.png.png",
    posterFrom:"팔도 공식 홈페이지", tone:"#D8322A", posterFit:"contain",
    taste:{heat:2, salt:4, savor:3, nutty:1, sweet:1, body:3, noodle:2, arom:2},
    price:{cup:1000},
    desc:{ko:"컵라면 초기에 나온 팔도의 장수 제품. 러시아·CIS에서는 '도시락'이라는 이름 그대로 오래 팔려 현지의 국민 라면으로 불린다. 매운맛이 낮은 담백한 국물이 특징이다.",
          en:"One of Paldo's oldest cups. In Russia and the CIS it has sold for decades under the same name and is treated as a national noodle, with a mild, clean broth."},
    points:{
      ko:["매운맛이 낮아 누구나 먹는다","해외에서 '도시락'으로 통하는 이름","면이 얇아 금방 불지만 값이 싸다"],
      en:["Mild enough for anyone","Known abroad simply as Doshirak","Thin noodles, cheap price"]},
    reviews:[
      {u:"해외친구", s:5, sp:1, t:{ko:"러시아 친구들이 이걸 국민라면이라고 불러요.",en:"My Russian friends call this the national ramyun."}},
      {u:"추억의맛", s:4, sp:1, t:{ko:"가격 대비 이만한 게 없어요.",en:"Nothing beats it for the price."}}]
  },
  {
    id:"volcano-kkokko", name:{ko:"볼케이노 꼬꼬볶음면",en:"Volcano Kokko Stir-fry"}, brand:{ko:"팔도",en:"Paldo"},
    cat:"stir", formats:["bag"],
    releasedAt:"2017-01",
    posterUrl:"https://img06.weeecdn.com/item/image/545/313/22B2DB9994919B3B.jpg",
    posterFrom:"Weee! (미국 아시안마트)", tone:"#B01018",
    taste:{heat:5, salt:3, savor:4, nutty:2, sweet:3, body:4, noodle:4, arom:4},
    price:{bag:1400},
    desc:{ko:"2017년 꼬꼬면 계열로 나온 매운 볶음면. 국내에서는 2019년 단종됐지만 수출 전용으로 남아 대만·캄보디아 등 20여 개국에서 팔린다. 해외 이름은 'Volcano Chicken Noodle'이고, 카레 향이 매운맛 위에 얹힌다.",
          en:"A hot stir-fry launched in 2017 off the Kokko-myeon line, discontinued in Korea in 2019 but kept for export in about 20 countries including Taiwan and Cambodia. Sold abroad as Volcano Chicken Noodle, with curry over the heat."},
    points:{
      ko:["카레 향이 매운맛과 같이 온다","불닭보다 날카롭고 가벼운 매운맛","국내에서는 단종, 해외에서만 판매"],
      en:["Curry rides with the heat","Sharper, lighter burn than Buldak","Gone from Korea, alive abroad"]},
    reviews:[
      {u:"해외친구", s:5, sp:5, t:{ko:"대만 편의점에서 늘 사 먹던 맛이에요.",en:"The one I always buy in Taiwanese convenience stores."}},
      {u:"매운맛연구소", s:4, sp:5, t:{ko:"불닭 미투라고 무시했는데 매운맛은 진짜예요.",en:"Dismissed as a Buldak copy — the heat is real."}}]
  },
  {
    id:"mishi-eolkeun-cup", name:{ko:"더미식 장인라면 얼큰한맛 소컵",en:"The Mishi Jangin Ramyun Spicy Cup"}, brand:{ko:"하림",en:"Harim"},
    cat:"soup", formats:["cup"],
    posterUrl:"https://m.the-mishik.com/web/product/big/202611/d5f226834fc827dc4790df414cb5c7a8.jpg",
    posterFrom:"더미식 공식몰", tone:"#B03A2A",
    taste:{heat:4, salt:4, savor:5, nutty:2, sweet:1, body:4, noodle:4, arom:3},
    price:{cup:1700},
    desc:{ko:"더미식 장인라면 얼큰한맛을 소컵으로 옮긴 제품. 봉지의 닭 육수와 고추 국물을 그대로 담고 양만 줄여, 프리미엄 라면을 한 끼 가볍게 먹을 수 있게 했다.",
          en:"The spicy Jangin Ramyun in a small cup: same chicken-and-chili broth as the bag, just a smaller portion."},
    points:{
      ko:["닭 육수 국물이 소컵에서도 진하다","양이 적어 가볍게 먹기 좋다","값은 일반 컵라면보다 높다"],
      en:["The chicken broth stays deep in the small cup","A light portion","Pricier than a standard cup"]},
    reviews:[
      {u:"국물파", s:5, sp:4, t:{ko:"소컵인데 국물이 봉지랑 같아요.",en:"Small cup, but the broth is the bag's."}},
      {u:"컵라면러", s:4, sp:4, t:{ko:"점심에 딱 좋은 양이에요.",en:"Just the right amount for lunch."}}]
  },
  {
    id:"mishi-dambak-cup", name:{ko:"더미식 장인라면 담백한맛 소컵",en:"The Mishi Jangin Ramyun Light Cup"}, brand:{ko:"하림",en:"Harim"},
    cat:"soup", formats:["cup"],
    posterUrl:"https://m.the-mishik.com/web/product/big/202611/c9f092a6beeb5100fc6667d76179232e.jpg",
    posterFrom:"더미식 공식몰", tone:"#C8B48C",
    taste:{heat:1, salt:4, savor:4, nutty:3, sweet:1, body:3, noodle:4, arom:2},
    price:{cup:1700},
    desc:{ko:"장인라면 담백한맛의 소컵. 고추를 빼고 맑은 닭 육수만 남긴 구성이라, 매운맛 없이 프리미엄 라면을 먹고 싶을 때 쓴다.",
          en:"The light Jangin Ramyun in a small cup: no chili, just clear chicken broth — a premium bowl with zero heat."},
    points:{
      ko:["매운맛이 전혀 없다","닭 육수라 국물이 맑고 깔끔하다","심심하다고 느낄 수 있다"],
      en:["No heat whatsoever","Clear, clean chicken broth","May read as plain"]},
    reviews:[
      {u:"아이엄마", s:5, sp:1, t:{ko:"아이도 먹을 수 있어서 좋아요.",en:"My kid can eat it, which is the point."}},
      {u:"위가약한사람", s:5, sp:1, t:{ko:"속이 편하고 맛은 진해요.",en:"Easy on the stomach, still deep."}}]
  },
  {
    id:"mishi-ojingeo-cup", name:{ko:"더미식 오징어라면 컵",en:"The Mishi Squid Ramyun Cup"}, brand:{ko:"하림",en:"Harim"},
    cat:"soup", formats:["cup"],
    posterUrl:"https://m.the-mishik.com/web/product/big/202512/b9b2b9a47b7853524f1645c8cffc5338.jpg",
    posterFrom:"더미식 공식몰", tone:"#7A5A44",
    taste:{heat:3, salt:4, savor:4, nutty:1, sweet:1, body:4, noodle:4, arom:4},
    price:{cup:1900},
    desc:{ko:"더미식 오징어라면의 컵버전. 오징어 향이 진한 검은빛 국물을 그대로 담아, 봉지보다 조리만 간단해졌다.",
          en:"The cup version of The Mishi squid ramyun: same dark, squid-heavy broth, simpler to make."},
    points:{
      ko:["오징어 향이 컵에서도 진하다","국물 색이 검어 보기에도 진하다","값이 높은 편"],
      en:["Squid aroma survives in the cup","A dark, deep-looking broth","On the expensive side"]},
    reviews:[
      {u:"해물러버", s:4, sp:3, t:{ko:"오징어 향이 진짜 나요.",en:"The squid is really there."}},
      {u:"컵라면러", s:4, sp:4, t:{ko:"봉지 안 사고 이걸로 만족해요.",en:"I skip the bag and take this."}}]
  },
  {
    id:"ottogi-cupnoodle-spicy", name:{ko:"컵누들 매콤한맛",en:"Cup Noodle Spicy"}, brand:{ko:"오뚜기",en:"Ottogi"},
    cat:"soup", formats:["cup"],
    posterUrl:"images/cupnoodle-spicy.jpg",
    posterFrom:"오뚜기 판매처 제품컷", posterFit:"contain", tone:"#F0C22E",
    taste:{heat:3, salt:4, savor:3, nutty:1, sweet:1, body:2, noodle:2, arom:3},
    price:{bag:null, cup:1400},
    desc:{ko:"밀가루 대신 감자·녹두 당면을 쓴 120kcal 국물 컵라면. 2004년에 나온 국내 첫 당면 용기면으로, 매콤한 스프에 당면이 탱글하게 풀린다.",
          en:"A 120 kcal soup cup built on potato-and-mung-bean glass noodles instead of wheat — Korea's first glass-noodle cup, launched in 2004, with a spicy powder broth."},
    points:{
      ko:["감자·녹두 당면이라 밀가루 면과 식감이 다르다", "한 컵 120kcal, 국물까지 마셔도 가볍다", "3분이면 조리 끝, 매운맛은 은근한 편"],
      en:["Glass noodles of potato and mung bean, not wheat", "120 kcal a cup, even if you drink the broth", "Three minutes to cook; the heat creeps up"]},
    reviews:[
      {u:"다이어트중", s:4, sp:3, t:{ko:"야식으로 이만한 게 없어요. 국물까지 다 마셔도 120칼로리.",en:"Nothing beats this for a late-night bowl — 120 kcal even with the broth."}},
      {u:"당면러버", s:5, sp:3, t:{ko:"당면이 쫄깃해서 라면이 아니라 잔치국수 먹는 기분이에요.",en:"The glass noodles are so springy it feels like a noodle soup, not ramen."}},
      {u:"매운맛연구소", s:3, sp:3, t:{ko:"매콤하다는 이름값은 하는데, 불닭 기준으로 보면 순한 편이에요.",en:"It earns the 'spicy' name, though next to Buldak it is mild."}}]
  },
  {
    id:"ottogi-cupnoodle-udon", name:{ko:"컵누들 우동맛",en:"Cup Noodle Udon"}, brand:{ko:"오뚜기",en:"Ottogi"},
    cat:"soup", formats:["cup"],
    posterUrl:"images/cupnoodle-udon.jpg",
    posterFrom:"오뚜기 판매처 제품컷", posterFit:"contain", tone:"#E9B93B",
    taste:{heat:1, salt:3, savor:3, nutty:2, sweet:1, body:2, noodle:2, arom:2},
    price:{bag:null, cup:1500},
    desc:{ko:"컵누들 라인에서 가장 담백한 우동맛. 가쓰오부시 향이 도는 맑은 국물에 당면이 들어가, 매운 라면 사이에서 쉬어 가는 한 컵이다.",
          en:"The mildest Cup Noodle: a clear, bonito-scented broth with glass noodles — the cup you rest on between spicy ones."},
    points:{
      ko:["가쓰오부시 향의 맑고 담백한 국물", "매운맛이 거의 없어 아침·야식에 부담이 적다", "당면이라 면이 불어도 국물이 텁텁하지 않다"],
      en:["Clear broth with a bonito lift", "Barely any heat, easy morning or late night", "Glass noodles stay clean, never stodgy"]},
    reviews:[
      {u:"속편한사람", s:5, sp:1, t:{ko:"매운 거 먹고 속이 쓰릴 때 이걸로 달래요.",en:"When spicy food burns, this is what settles it."}},
      {u:"우동러버", s:4, sp:1, t:{ko:"가쓰오 향이 은은하게 나서 좋아요. 유부 올리면 더 좋고요.",en:"A gentle bonito note. Even better with a piece of fried tofu."}},
      {u:"매운맛연구소", s:3, sp:1, t:{ko:"맛은 깔끔한데 저에겐 너무 심심해요.",en:"Clean, but too quiet for me."}}]
  },
  {
    id:"ottogi-cupnoodle-rose", name:{ko:"컵누들 로제맛",en:"Cup Noodle Rosé"}, brand:{ko:"오뚜기",en:"Ottogi"},
    cat:"mix", formats:["cup"],
    posterUrl:"images/cupnoodle-rose.jpg",
    posterFrom:"오뚜기 판매처 제품컷", posterFit:"contain", tone:"#E2705D",
    taste:{heat:3, salt:4, savor:3, nutty:3, sweet:4, body:3, noodle:2, arom:2},
    price:{bag:null, cup:1800},
    releasedAt:"2022-08",
    desc:{ko:"떡볶이 양념에 크림과 치즈를 더한 비국물 컵누들. 토마토 대신 고추장을 쓴 한국식 로제 소스가 당면에 진하게 붙고, 소스까지 다 먹어도 165kcal이다.",
          en:"A sauced, no-broth Cup Noodle built on rose tteokbokki: gochujang-based Korean rosé sauce with cream and cheese, 165 kcal with the sauce."},
    points:{
      ko:["고추장+크림의 한국식 로제 소스", "물을 버리고 비벼 먹는 비국물형", "소스까지 다 먹어도 165kcal"],
      en:["Korean rosé: gochujang plus cream", "Drain the water, then toss in the sauce", "165 kcal including every drop of sauce"]},
    reviews:[
      {u:"로제러버", s:5, sp:3, t:{ko:"떡볶이 소스 그대로예요. 당면이라 더 꾸덕하게 붙어요.",en:"It tastes like tteokbokki sauce, and the glass noodles hold it thicker."}},
      {u:"다이어트중", s:4, sp:3, t:{ko:"이 칼로리에 이 맛이면 반칙 아닌가 싶어요.",en:"This much flavour for that many calories feels like cheating."}},
      {u:"매운맛연구소", s:3, sp:3, t:{ko:"짠맛이 세서 소스를 반만 넣었어요.",en:"Salty enough that I used half the sauce."}}]
  },
  {
    id:"nongshim-jjapagetti-beombeok", name:{ko:"짜파게티 범벅",en:"Jjapagetti Beombeok"}, brand:{ko:"농심",en:"Nongshim"},
    cat:"jjajang", formats:["cup"],
    posterUrl:"https://nongshimmall.com/web/product/big/202608/9410874b5e521f1c3dca55ea892ebeca.jpg",
    posterFrom:"농심몰", tone:"#3B2618",
    taste:{heat:1, salt:4, savor:4, nutty:4, sweet:4, body:4, noodle:3, arom:2},
    price:{bag:null, cup:1200},
    releasedAt:"1988-04",
    desc:{ko:"1988년 ‘짜장범벅’으로 나온 작은 사발 짜장. 70g 한 컵에 춘장 소스를 물에 풀어 볶아, 큰사발보다 진하고 짙은 짜장 맛이 든다.",
          en:"The small-bowl jjajang first sold in 1988 as Jjang Beombeok. In 70 g, the chunjang sauce is loosened in water and fried down — darker and denser than the big bowl."},
    points:{
      ko:["한 손에 잡히는 70g 작은 사발", "큰사발보다 춘장이 진하게 붙는다", "양이 적어 간식·야식으로 딱"],
      en:["A 70 g bowl that fits in one hand", "Chunjang flavour deeper than the big bowl", "Small enough for a snack"]},
    reviews:[
      {u:"짜장성애자", s:4, sp:1, t:{ko:"양은 적은데 맛은 진해요. 밥 반 공기랑 먹으면 딱.",en:"Small portion, deep flavour — perfect with half a bowl of rice."}},
      {u:"추억의맛", s:5, sp:1, t:{ko:"어릴 때 500원짜리로 먹던 그 맛이에요.",en:"Exactly the taste from childhood, back when it was 500 won."}},
      {u:"자취요리사", s:3, sp:1, t:{ko:"물 조절이 더 어려워요. 양이 적어서 금방 범벅이 돼요.",en:"Water is trickier here; with so little noodle it thickens fast."}}]
  },
  {
    id:"nongshim-dongji-bibim", name:{ko:"둥지 비빔냉면",en:"Dongji Bibim Cold Noodle"}, brand:{ko:"농심",en:"Nongshim"},
    cat:"mix", formats:["bag"],
    posterUrl:"https://nongshimmall.com/web/product/big/202606/bfb5c35d2eb508b05b9251c58788b407.jpg",
    posterFrom:"농심몰", tone:"#B4232C",
    taste:{heat:2, salt:4, savor:3, nutty:1, sweet:4, body:2, noodle:4, arom:3},
    price:{bag:1500, cup:null},
    releasedAt:"2008-05",
    desc:{ko:"상온에서 뜯어 바로 비벼 먹는 1인분 냉면. 홍고추 비빔장에 아카시아 벌꿀과 발효 사과를 넣어 시원하게 매콤달콤하고, 메밀면이 쫄깃하다.",
          en:"A single-serve cold noodle you mix straight from the packet. Red-chili sauce with acacia honey and fermented apple stays cool and sweet-hot, on springy buckwheat noodles."},
    points:{
      ko:["끓일 필요 없이 물에 헹궈 바로 비빔", "아카시아 벌꿀+발효 사과의 시원한 단맛", "메밀면의 쫄깃한 식감"],
      en:["No boiling: rinse and mix", "Cool sweetness from acacia honey and fermented apple", "Springy buckwheat noodles"]},
    reviews:[
      {u:"여름라면", s:5, sp:2, t:{ko:"캠핑에서 뜯어 바로 먹을 수 있어서 최고예요.",en:"Perfect for camping — open it and eat."}},
      {u:"냉면덕후", s:4, sp:2, t:{ko:"비빔장이 진해서 좋아요. 삶은 계란 하나 추가하면 완벽.",en:"The sauce is rich; add a boiled egg and it is perfect."}},
      {u:"매운맛연구소", s:3, sp:2, t:{ko:"맵기보다 단맛이 먼저 와요. 매운 비빔냉면은 아니에요.",en:"Sweetness comes first — this is not a spicy bibim naengmyeon."}}]
  },
  {
    id:"nongshim-sacheon-jjapagetti", name:{ko:"사천짜파게티",en:"Sacheon Jjapagetti"}, brand:{ko:"농심",en:"Nongshim"},
    cat:"jjajang", formats:["bag"],
    posterUrl:"https://nongshimmall.com/web/product/big/202608/6a8207072a8ade0d975b2256f80b2383.jpg",
    posterFrom:"농심몰", tone:"#8A2E1B",
    taste:{heat:3, salt:4, savor:4, nutty:4, sweet:3, body:4, noodle:4, arom:3},
    price:{bag:1150, cup:null},
    desc:{ko:"짜파게티에 사천식 고추기름을 얹은 매운 짜장. 춘장의 달큰함 뒤에 얼얼한 고추 매운맛이 따라와, 짜장이 물리지 않는 쪽을 좋아하는 사람에게 맞는다.",
          en:"Jjapagetti with a Sichuan-style chili oil. Sweet chunjang first, a numbing chili burn after — for people who find plain jjajang too soft."},
    points:{
      ko:["춘장 뒤에 따라오는 사천식 얼얼함", "굵은 면에 매운 기름이 고루 돈다", "짜파게티가 물릴 때 바꿔 먹기 좋다"],
      en:["Sichuan tingle behind the chunjang", "Chili oil coats the thick noodle evenly", "A good switch when plain Jjapagetti feels tired"]},
    reviews:[
      {u:"짜장성애자", s:5, sp:3, t:{ko:"짜파게티에 매운맛을 얹으니 완전 다른 라면이 돼요.",en:"Adding heat turns Jjapagetti into a different ramyun."}},
      {u:"매운맛연구소", s:4, sp:3, t:{ko:"맵기는 중간, 얼얼한 향이 포인트예요.",en:"Medium heat; the numbing aroma is the point."}},
      {u:"자취요리사", s:3, sp:3, t:{ko:"기름이 많아서 느끼할 수 있어요.",en:"It is oily — can get heavy."}}]
  },
  {
    id:"nongshim-uyuktang-big", name:{ko:"우육탕 큰사발면",en:"Uyuktang Big Bowl"}, brand:{ko:"농심",en:"Nongshim"},
    cat:"soup", formats:["cup"],
    posterUrl:"https://nongshimmall.com/web/product/big/202407/dd1ad05d2f811cdebe6d7ed688066b28.jpg",
    posterFrom:"농심몰", tone:"#B2141C",
    taste:{heat:2, salt:4, savor:4, nutty:2, sweet:1, body:4, noodle:3, arom:3},
    price:{bag:null, cup:1650},
    releasedAt:"1989-09",
    desc:{ko:"1989년 큰사발면 2종 가운데 하나로 나온 소고기 국물 사발. 마늘·양파로 낸 얼큰한 우육탕에 큼직한 편육 건더기가 들어, 육개장 사발면 못지않게 시원한 국물이 강점이다.",
          en:"One of the first two big bowls from 1989: a beef broth built on garlic and onion, with slab meat in the bowl and a clean, bracing finish."},
    points:{
      ko:["마늘·양파로 낸 얼큰한 소고기 국물", "큼직한 편육 건더기가 씹힌다", "1989년 큰사발면 2종 가운데 하나"],
      en:["Beef broth sharpened with garlic and onion", "Big pieces of sliced beef to chew", "The original big bowl, sold since 1989"]},
    reviews:[
      {u:"숙취엔라면", s:5, sp:2, t:{ko:"국물이 시원해서 해장으로 육개장보다 이걸 찾아요.",en:"The broth is so clean I pick this over Yukgaejang for a hangover."}},
      {u:"큰사발러", s:4, sp:2, t:{ko:"편육이 진짜 들어 있어서 좋아요. 국물까지 다 마셔요.",en:"Real beef in it — I drink the whole bowl."}},
      {u:"매운맛연구소", s:3, sp:2, t:{ko:"맵지는 않고 감칠맛 위주예요.",en:"Not spicy; it is all savoury depth."}}]
  },
  {
    id:"nongshim-saewootang-big", name:{ko:"새우탕 큰사발면",en:"Saewootang Big Bowl"}, brand:{ko:"농심",en:"Nongshim"},
    cat:"soup", formats:["cup"],
    posterUrl:"https://nongshimmall.com/web/product/big/202407/d6bb5be8e9dd7f451c73817b4c7d4ce4.jpg",
    posterFrom:"농심몰", tone:"#D2401E",
    taste:{heat:3, salt:4, savor:4, nutty:1, sweet:1, body:3, noodle:3, arom:4},
    price:{bag:null, cup:1330},
    releasedAt:"1989-08",
    desc:{ko:"1989년 나온 국내 첫 큰사발면. 통새우와 오징어·맛살 건더기가 들어간 얼큰한 해물 국물로, 출시 이후 이름을 지키며 지금까지 팔리는 제품이다.",
          en:"Korea's first big bowl, from 1989: a spicy seafood broth with whole dried shrimp, squid and crab stick — still sold under the same name."},
    points:{
      ko:["통새우·오징어·맛살이 들어간 해물 국물", "큰사발 시리즈의 첫 제품", "얼큰한데 해물 맛이 살아 있다"],
      en:["Seafood broth with whole shrimp, squid and crab stick", "The very first of the big-bowl line", "Spicy but still tasting of the sea"]},
    reviews:[
      {u:"해물러버", s:5, sp:3, t:{ko:"건더기에서 새우가 진짜 씹혀요. 국물이 얼큰하고 시원해요.",en:"You actually chew whole shrimp; the broth is hot and clean."}},
      {u:"큰사발러", s:4, sp:3, t:{ko:"어릴 때부터 먹던 맛이라 반가워요.",en:"The taste of my childhood — glad it is still here."}},
      {u:"짠맛예민", s:3, sp:3, t:{ko:"국물이 조금 짜서 면만 건져 먹어요.",en:"A bit salty, so I eat the noodles and leave some broth."}}]
  },
  {
    id:"nongshim-jjapagetti-big", name:{ko:"짜파게티 큰사발면",en:"Jjapagetti Big Bowl"}, brand:{ko:"농심",en:"Nongshim"},
    cat:"jjajang", formats:["cup"],
    posterUrl:"https://nongshimmall.com/web/product/big/202608/f38243a320df5e8fc4bdc6f2e94abff5.jpg",
    posterFrom:"농심몰", tone:"#4A2C1A",
    taste:{heat:1, salt:4, savor:4, nutty:4, sweet:4, body:4, noodle:3, arom:2},
    price:{bag:null, cup:1330},
    releasedAt:"1992-04",
    desc:{ko:"1992년 ‘짜장 큰사발’로 나왔다가 짜파게티 이름을 달게 된 사발 짜장. 국물을 버리지 않고 한 번에 끓여, 봉지 짜파게티와는 다른 묽고 구수한 짜장 맛이 난다.",
          en:"Sold from 1992 as Jjang Big Bowl and later renamed: you keep the water and cook once, so it tastes looser and nuttier than the bag version."},
    points:{
      ko:["물을 버리지 않고 한 번에 끓이는 사발 짜장", "봉지 짜파게티보다 묽고 구수하다", "밥에 얹어도 잘 어울리는 진한 소스"],
      en:["Cook once, keep the water", "Looser and nuttier than bag Jjapagetti", "Thick sauce that works over rice too"]},
    reviews:[
      {u:"짜장성애자", s:4, sp:1, t:{ko:"봉지랑은 다른 맛이에요. 이건 이거대로 맛있어요.",en:"It is a different thing from the bag — and good in its own way."}},
      {u:"컵라면러", s:5, sp:1, t:{ko:"국물 안 버리는 게 편해서 자주 먹어요.",en:"Not draining water makes it so easy — I buy it often."}},
      {u:"면치기장인", s:3, sp:1, t:{ko:"봉지 짜파게티를 기대하면 살짝 아쉬워요.",en:"Expect bag Jjapagetti and you may be disappointed."}}]
  },
  {
    id:"ottogi-ramyeon-bokki", name:{ko:"콕콕콕 라면볶이",en:"Kokkokkok Ramyeon Bokki"}, brand:{ko:"오뚜기",en:"Ottogi"},
    cat:"stir", formats:["cup"],
    posterUrl:"https://cdn.otokimall.com/data/product/origin/20221125/1796087201487Pcgpf.tru4d6klyhio.jpg",
    posterFrom:"오뚜기몰", posterFit:"contain", tone:"#C8391F",
    taste:{heat:2, salt:4, savor:4, nutty:4, sweet:5, body:3, noodle:4, arom:2},
    price:{bag:null, cup:1800},
    desc:{ko:"물을 버리고 볶아 먹는 오뚜기의 스테디셀러 볶음면. 달콤하고 고소한 소스가 어묵·건더기와 어우러져, 매운 볶음면이 부담스러운 날 손이 가는 맛이다.",
          en:"Ottogi's long-running stir-fried cup: drain, then toss with a sweet, savoury sauce and fishcake bits — the mild option when Buldak feels like too much."},
    points:{
      ko:["달콤하고 고소한 소스가 면에 진하게 붙는다", "어묵 건더기가 씹는 재미를 준다", "매운 볶음면이 부담스러울 때 좋은 대안"],
      en:["Sweet-savoury sauce that clings", "Fishcake bits give it something to chew", "The gentle alternative to spicy stir-fry cups"]},
    reviews:[
      {u:"볶음면덕후", s:5, sp:2, t:{ko:"달콤한 소스가 중독적이에요. 어묵이 포인트.",en:"The sweet sauce is addictive; the fishcake is the point."}},
      {u:"아이엄마", s:4, sp:1, t:{ko:"아이도 잘 먹어요. 매운 게 없어서 좋아요.",en:"My kid eats it too — no heat at all."}},
      {u:"매운맛연구소", s:3, sp:2, t:{ko:"맛은 좋은데 단맛이 강해서 저는 한 개면 충분해요.",en:"Tasty, but so sweet that one is enough for me."}}]
  },
  {
    id:"ottogi-yeolgwang-rabokki", name:{ko:"열광라볶이",en:"Yeolgwang Rabokki"}, brand:{ko:"오뚜기",en:"Ottogi"},
    cat:"stir", formats:["cup"],
    posterUrl:"images/yeolgwang-rabokki.jpg",
    posterFrom:"오뚜기 보도자료 제품컷", posterFit:"cover", tone:"#C21C1C",
    taste:{heat:5, salt:4, savor:3, nutty:2, sweet:4, body:3, noodle:4, arom:3},
    price:{bag:null, cup:2000},
    releasedAt:"2024-07",
    desc:{ko:"2024년 여름 편의점 전용으로 나온 매운 라볶이. 고스트페퍼를 넣은 액체 떡볶이 소스에 어묵 후레이크를 더해, 스코빌 5,000SHU의 맵단짠 맛을 낸다. 물을 버리지 않고 전자레인지로 조리한다.",
          en:"A convenience-store-only spicy rabokki from summer 2024. Ghost pepper in a liquid tteokbokki sauce plus fishcake flakes, around 5,000 SHU — cooked in the microwave without draining."},
    points:{
      ko:["고스트페퍼를 쓴 스코빌 5,000SHU", "떡볶이 소스에 어묵 후레이크", "물을 버리지 않는 전자레인지 조리"],
      en:["Ghost pepper, around 5,000 SHU", "Tteokbokki sauce with fishcake flakes", "Microwave it without draining the water"]},
    reviews:[
      {u:"매운맛연구소", s:5, sp:5, t:{ko:"불닭보다 매운데 떡볶이 맛이라 계속 먹게 돼요.",en:"Hotter than Buldak, but the tteokbokki taste keeps me going."}},
      {u:"맵찔이", s:2, sp:5, t:{ko:"한 입 먹고 물 두 컵 마셨어요. 각오하고 드세요.",en:"Two glasses of water after one bite. Go in warned."}},
      {u:"야식탐험가", s:4, sp:5, t:{ko:"편의점에서 이 조합은 반칙이에요. 어묵이 진짜 좋아요.",en:"This combo at a convenience store is unfair. The fishcake is great."}}]
  },
  {
    id:"paldo-marawang-bibim", name:{ko:"마라왕 비빔면",en:"Marawang Bibimmyeon"}, brand:{ko:"팔도",en:"Paldo"},
    cat:"mix", formats:["bag"],
    posterUrl:"https://www.paldofood.co.kr/data/product/131257_noodle-108.png",
    posterFrom:"팔도 공식 홈페이지", posterFit:"contain", tone:"#B3202A",
    taste:{heat:4, salt:3, savor:3, nutty:2, sweet:3, body:2, noodle:2, arom:5},
    price:{bag:1200, cup:null},
    releasedAt:"2024-03",
    desc:{ko:"팔도가 2024년 내놓은 마라 브랜드 ‘마라왕’의 비빔면. 산초와 베트남 하늘초를 배합한 한국식 마라 분말 스프를 차가운 면에 비벼, 알싸한 향신이 혀끝에 남는다.",
          en:"Paldo's 2024 mara bibimmyeon: a Korean-style mala powder of Sichuan pepper and Vietnamese heaven chili, tossed through cold thin noodles so the tingle stays on the tongue."},
    points:{
      ko:["산초 향이 혀끝에 알싸하게 남는다", "얇은 면에 마라 소스가 고루 밴다", "차갑게 헹궈 비비는 여름용"],
      en:["Sichuan pepper tingle that lingers", "Thin noodles take the mala sauce evenly", "Rinse cold and toss — a summer bowl"]},
    reviews:[
      {u:"마라러버", s:5, sp:4, t:{ko:"산초 향이 진짜 나요. 마라탕 좋아하면 만족할 거예요.",en:"The Sichuan pepper is real — mala fans will be happy."}},
      {u:"비빔면덕후", s:4, sp:4, t:{ko:"비빔면인데 마라라 색다른데 익숙해요.",en:"It is bibimmyeon but mala — new yet familiar."}},
      {u:"맵찔이", s:2, sp:4, t:{ko:"향이 강해서 호불호가 갈릴 것 같아요.",en:"The aroma is strong; it will divide people."}}]
  },
  {
    id:"paldo-kingttukkeong", name:{ko:"킹뚜껑",en:"King Ttukkeong"}, brand:{ko:"팔도",en:"Paldo"},
    cat:"soup", formats:["cup"],
    posterUrl:"https://www.paldofood.co.kr/data/product/142345_noodle-033.png",
    posterFrom:"팔도 공식 홈페이지", posterFit:"contain", tone:"#1B1B1D",
    taste:{heat:5, salt:4, savor:3, nutty:2, sweet:2, body:3, noodle:3, arom:4},
    price:{bag:null, cup:1400},
    releasedAt:"2022-01",
    desc:{ko:"왕뚜껑을 3배 매운맛으로 끌어올린 컵라면. 베트남 하늘초와 청양고추 베이스의 스프로 스코빌 12,000SHU를 내, 2022년 한정판으로 나왔다가 정규 제품이 됐다.",
          en:"Wangttukkeong turned up three times hotter: a Vietnamese heaven chili and cheongyang pepper soup around 12,000 SHU, a 2022 limited release that became permanent."},
    points:{
      ko:["스코빌 12,000SHU, 왕뚜껑의 3배", "국물형이라 국물까지 먹어야 매운맛이 온다", "넓은 뚜껑에 건더기가 푸짐"],
      en:["Around 12,000 SHU — three times Wangttukkeong", "A soup cup: the heat lands when you drink", "Wide lid, generous bits"]},
    reviews:[
      {u:"매운맛연구소", s:5, sp:5, t:{ko:"국물형 중에선 가장 매운 축이에요. 국물까지 마시면 진짜 아파요.",en:"Among soup cups this is the hottest; finish the broth and it hurts."}},
      {u:"컵라면러", s:4, sp:4, t:{ko:"넓은 뚜껑이 은근히 편해요. 매운데 단맛도 있어요.",en:"The wide lid is handy, and there is sweetness under the heat."}},
      {u:"맵찔이", s:2, sp:5, t:{ko:"면만 먹어도 매워요. 국물은 포기했어요.",en:"Even the noodles alone are hot. I gave up on the broth."}}]
  },
  {
    id:"yukgaejang-bag", name:{ko:"육개장라면",en:"Yukgaejang Ramyun"}, brand:{ko:"농심",en:"Nongshim"},
    cat:"soup", formats:["bag"],
    posterUrl:"https://images.emarteveryday.co.kr/images/app/webapps/evd_web2/share/SKU/mall/70/29/8801043042970_1.png",
    posterFrom:"이마트에브리데이", posterFit:"contain", tone:"#1B2C6B",
    taste:{heat:4, salt:4, savor:4, nutty:2, sweet:1, body:3, noodle:2, arom:3},
    price:{bag:1000, cup:null},
    releasedAt:"2014-04-17",
    desc:{ko:"1982년부터 팔린 육개장 사발면의 맛을 2014년 봉지면으로 옮긴 제품. 116g에 515kcal, 얇은 면과 얼큰개운한 소고기 국물, 큼지막한 소용돌이맛살 건더기가 들어간다. 끓는 물에 2분이면 된다.",
          en:"The 1982 Yukgaejang cup remade as a bag noodle in 2014. 116 g and 515 kcal: thin noodles in a hot, clean beef broth with big swirl fishcake pieces, ready in two minutes."},
    points:{
      ko:["2014년 봉지면으로 나온 육개장 사발면의 맛","116g·515kcal, 얇은 면과 얼큰개운한 소고기 국물","큼지막한 소용돌이맛살 건더기, 2분 조리"],
      en:["The Yukgaejang cup taste, bagged in 2014","116 g, 515 kcal — thin noodles, hot clean beef broth","Big swirl fishcake pieces, two-minute cook"]},
    reviews:[
      {u:"숙취엔라면", s:5, sp:4, t:{ko:"사발면보다 면이 많아서 밤에 끓이기 좋아요. 국물이 깔끔하게 매워요.",en:"More noodles than the cup — great at night. The broth is cleanly hot."}},
      {u:"국물파", s:4, sp:4, t:{ko:"얇은 면이 국물을 잘 먹어요. 소용돌이맛살이 은근히 좋아요.",en:"The thin noodles drink up the broth, and the swirl fishcake is a quiet highlight."}},
      {u:"맵찔이", s:3, sp:3, t:{ko:"사발면보다 순한 느낌이에요. 고기 향이 진해요.",en:"Feels milder than the cup version; the beef aroma is strong."}}]
  },
  {
    id:"thehot-yeol", name:{ko:"더핫 열라면",en:"The Hot Yeol Ramyun"}, brand:{ko:"오뚜기",en:"Ottogi"},
    cat:"soup", formats:["bag"],
    posterUrl:"https://cdn.otokimall.com/data/product/etc/20250826/17558503405555amc2.qhl1y0te3igl.jpg",
    posterFrom:"오뚜기몰", posterFit:"contain", tone:"#1A1A1A",
    taste:{heat:5, salt:4, savor:3, nutty:2, sweet:1, body:4, noodle:3, arom:5},
    price:{bag:1145, cup:null},
    releasedAt:"2025-08-27",
    desc:{ko:"오뚜기가 낸 역대 자사 라면 중 가장 매운 제품. 경북 영양군 영양고추에 베트남하늘초·캐롤라이나리퍼·부트졸로키아·하바네로를 더해 스코빌 7,500SHU를 냈다. 열라면(5,013SHU)의 약 1.5배다.",
          en:"Ottogi's hottest ramyun yet: Yeongyang chili plus Vietnamese heaven chili, Carolina Reaper, bhut jolokia and habanero for 7,500 SHU — about 1.5× Yeol Ramyun's 5,013."},
    points:{
      ko:["5가지 고추를 배합한 7,500SHU","열라면(5,013SHU)의 약 1.5배","120g 봉지, 2025년 8월 출시"],
      en:["Five chilies blended for 7,500 SHU","About 1.5× Yeol Ramyun's 5,013 SHU","120 g bag, launched August 2025"]},
    reviews:[
      {u:"매운맛연구소", s:5, sp:5, t:{ko:"열라면이 순해 보여요. 국물까지 마시면 이마에 땀이 나요.",en:"Makes Yeol Ramyun taste mild; finish the broth and your forehead sweats."}},
      {u:"숙취엔라면", s:4, sp:5, t:{ko:"아침에 먹으면 확 깨요. 매운데 잡내는 없어요.",en:"Wakes you right up in the morning — hot but clean."}},
      {u:"맵찔이", s:1, sp:5, t:{ko:"한 입 먹고 바로 우유 찾았어요. 각오하세요.",en:"One bite and I went for the milk. Go in warned."}}]
  },
  {
    id:"royal", name:{ko:"로열라면",en:"Royal Ramyun"}, brand:{ko:"오뚜기",en:"Ottogi"},
    cat:"stir", formats:["bag","cup"],
    posterUrl:"https://cdn.otokimall.com/data/product/etc/20260511/177848399130710CK5.r1g3dzg386le.jpg",
    posterFrom:"오뚜기몰", posterFit:"contain", tone:"#D6215B",
    taste:{heat:4, salt:3, savor:4, nutty:3, sweet:4, body:5, noodle:4, arom:2},
    price:{bag:1145, cup:1580},
    releasedAt:"2026-05-18",
    desc:{ko:"열라면 출시 30주년을 맞아, 유튜브에서 100만 뷰를 넘긴 ‘로제 열라면’ 레시피를 제품으로 만든 K-로제 볶음면. 체다치즈·마스카포네 치즈·크림을 더했고, 물을 따라버리지 않는 복작복작 조리법을 쓴다. 열라면보다 맵기를 낮췄다.",
          en:"For Yeol Ramyun's 30th year, Ottogi turned the million-view ‘rose yeol ramyun’ recipe into a K-rose stir noodle: cheddar, mascarpone and cream, cooked down without draining. Milder than Yeol Ramyun."},
    points:{
      ko:["체다·마스카포네 치즈와 크림의 꾸덕한 로제","물을 따라버리지 않는 복작복작 조리","봉지 120g·용기 100g, 열라면보다 순한 맵기"],
      en:["Cheddar, mascarpone and cream — a thick rose sauce","No draining: cook it down in the pot","120 g bag and 100 g cup, milder than Yeol Ramyun"]},
    reviews:[
      {u:"치즈한장", s:5, sp:3, t:{ko:"치즈가 진짜 들어간 맛이에요. 면에 소스가 진하게 붙어요.",en:"You can taste the real cheese; the sauce clings to the noodles."}},
      {u:"자취요리사", s:4, sp:3, t:{ko:"물 버릴 필요 없어서 설거지가 편해요. 맵기는 생각보다 순해요.",en:"No draining makes cleanup easy, and it is milder than I expected."}},
      {u:"매운맛연구소", s:4, sp:3, t:{ko:"로제치고 매운 편이에요. 열라면 향은 남아 있어요.",en:"Spicier than most rose noodles; the Yeol Ramyun aroma is still there."}}]
  },
  {
    id:"dongdaemun-dakhanmari", name:{ko:"동대문식 닭한마리 칼국수",en:"Dongdaemun Dakhanmari Kalguksu"}, brand:{ko:"오뚜기",en:"Ottogi"},
    cat:"soup", formats:["bag"],
    posterUrl:"https://cdn.otokimall.com/data/product/etc/20261208/1796715464786gw80I.sobrqvt0v700.jpg",
    posterFrom:"오뚜기몰", posterFit:"contain", tone:"#E3D5B4",
    taste:{heat:1, salt:4, savor:4, nutty:2, sweet:1, body:4, noodle:4, arom:3},
    price:{bag:1495, cup:null},
    releasedAt:"2026-07-13",
    desc:{ko:"서울 동대문 닭한마리 골목의 노포 감성을 라면으로 옮긴 제품. 닭 육수에 야채 감칠맛, 마늘과 후추를 더했고 칼국수 전문점 규격의 면에 닭고기·감자·파 건더기를 넣었다. 115g 4입 5,980원으로, 출시 18일 만에 50만 개가 팔렸다.",
          en:"Dongdaemun's dakhanmari alley as a ramyun: chicken broth with vegetables, garlic and pepper, kalguksu-width noodles and chicken, potato and scallion pieces. 115 g ×4 for ₩5,980; 500,000 packs sold in 18 days."},
    points:{
      ko:["닭 육수에 마늘·후추를 더한 담백한 국물","칼국수 전문점 규격의 면발","닭고기·감자·파 건더기, 4입 5,980원"],
      en:["Clean chicken broth with garlic and pepper","Kalguksu-restaurant width noodles","Chicken, potato and scallion pieces, 4-pack ₩5,980"]},
    reviews:[
      {u:"국물파", s:5, sp:1, t:{ko:"진짜 닭칼국수 국물이에요. 마늘 향이 좋아요.",en:"This is real chicken kalguksu broth; the garlic is lovely."}},
      {u:"자취요리사", s:4, sp:1, t:{ko:"면이 넓적해서 씹는 맛이 있어요. 김치 올리면 딱.",en:"Wide noodles with real chew. Add kimchi and it is perfect."}},
      {u:"아이엄마", s:4, sp:1, t:{ko:"아이가 매운 걸 못 먹는데 이건 잘 먹어요.",en:"My kid cannot do spicy, but finishes this."}}]
  },
  {
    id:"snackmyeon-nurungji", name:{ko:"스낵면 누룽지",en:"Snackmyeon Nurungji"}, brand:{ko:"오뚜기",en:"Ottogi"},
    cat:"soup", formats:["bag"],
    posterUrl:"images/snackmyeon-nurungji.jpg",
    posterFrom:"오뚜기 보도자료 제품컷", posterFit:"cover", tone:"#C8A24A",
    taste:{heat:1, salt:4, savor:4, nutty:3, sweet:1, body:3, noodle:2, arom:2},
    price:{bag:1245, cup:null},
    releasedAt:"2026-12-07",
    desc:{ko:"밥 말아 먹기 좋은 스낵면에 국산 현미 100% 누룽지를 더한 2026년 12월 신제품. 곡물을 부풀리는 팽화 기술로 만든 퍼핑 누룽지라 국물을 빨아 죽처럼 되지 않고 부드럽게 씹힌다. 125g 540kcal, 끓는 물에 2분.",
          en:"December 2026: Snackmyeon with 100% domestic brown-rice nurungji. The puffed nurungji stays light instead of soaking the broth into porridge; 125 g, 540 kcal, two minutes."},
    points:{
      ko:["국산 현미 100% 퍼핑 누룽지","쇠고기 국물과 얇고 꼬들한 스낵면","125g·540kcal, 2분 조리"],
      en:["Puffed nurungji from 100% domestic brown rice","Beef broth with thin, springy Snackmyeon noodles","125 g, 540 kcal, two minutes"]},
    reviews:[
      {u:"신상헌터", s:5, sp:1, t:{ko:"누룽지가 진짜 누룽지 맛이에요. 국물에 밥 안 말아도 돼요.",en:"The nurungji tastes like the real thing — no need to add rice."}},
      {u:"위가약한사람", s:4, sp:1, t:{ko:"구수하고 부드러워요. 밤에 먹어도 부담 없어요.",en:"Nutty and soft; easy on me even late at night."}},
      {u:"국물파", s:4, sp:1, t:{ko:"국물이 스낵면 그대로예요. 누룽지가 금방 불어요.",en:"The broth is pure Snackmyeon; the nurungji softens fast."}}]
  },
  {
    id:"baehongdong-kalbim", name:{ko:"배홍동칼빔면",en:"Baehongdong Kal-bibim"}, brand:{ko:"농심",en:"Nongshim"},
    cat:"mix", formats:["bag"],
    posterUrl:"https://m.nongshimmall.com/web/product/big/202503/5a1c2379d8d6436b51c878a4cbd68356.jpg",
    posterFrom:"농심몰", posterFit:"contain", tone:"#C6D93B",
    taste:{heat:3, salt:3, savor:3, nutty:2, sweet:3, body:2, noodle:3, arom:4},
    price:{bag:1348, cup:null},
    releasedAt:"2025-03-24",
    desc:{ko:"배홍동 비빔면의 매콤새콤한 비빔장에 칼국수처럼 넓적한 건면을 붙인 2025년 3월 제품. 128g 455kcal로, 기름에 튀기지 않은 건면이라 쫄깃하면서도 담백하다. 4입 5,390원.",
          en:"Baehongdong's sweet-sour-spicy sauce on wide, kalguksu-style dried noodles (March 2025). 128 g, 455 kcal, air-dried rather than fried, ₩5,390 for four."},
    points:{
      ko:["칼국수처럼 넓적한 건면","배·홍고추·동치미로 만든 비빔장","128g·455kcal, 4입 5,390원"],
      en:["Wide, kalguksu-style dried noodles","Sauce of pear, red chili and dongchimi","128 g, 455 kcal, 4-pack ₩5,390"]},
    reviews:[
      {u:"비빔면덕후", s:5, sp:3, t:{ko:"도톰한 면 좋아하면 이게 최고예요. 양념이 면에 잘 배요.",en:"If you like thick noodles, this is the one; the sauce really soaks in."}},
      {u:"자취요리사", s:4, sp:3, t:{ko:"건면이라 부담이 덜해요. 계란 올리면 든든해요.",en:"Dried noodles feel lighter; add an egg and it is a meal."}},
      {u:"맵찔이", s:3, sp:3, t:{ko:"매콤한데 달아서 먹을 만해요.",en:"Spicy but sweet enough for me."}}]
  },
  {
    id:"paldo-rabokki", name:{ko:"팔도 라볶이",en:"Paldo Rabokki"}, brand:{ko:"팔도",en:"Paldo"},
    cat:"stir", formats:["bag"],
    posterUrl:"https://www.paldofood.co.kr/data/product/230554_noodle-030.png",
    posterFrom:"팔도 공식 홈페이지", posterFit:"contain", tone:"#C8102F",
    taste:{heat:3, salt:4, savor:3, nutty:2, sweet:4, body:3, noodle:3, arom:3},
    price:{bag:1350, cup:null},
    desc:{ko:"떡 대신 라면사리를 넣고 끓이는 즉석 라볶이. 분말·액상 소스를 물에 풀어 끓이면 매콤달콤한 국물이 완성된다. 145g 575kcal에 당류 24g으로 단맛이 또렷하고, 4입 5,400원이다.",
          en:"Instant rabokki with ramyun noodles instead of rice cake: powder and liquid sauce simmered in water for a sweet-hot broth. 145 g, 575 kcal, 24 g sugars, ₩5,400 for four."},
    points:{
      ko:["라면사리로 끓이는 분식 라볶이","분말·액상 소스의 매콤달콤한 국물","145g·575kcal, 4입 5,400원"],
      en:["Street-style rabokki made with ramyun noodles","Sweet-hot broth from powder and liquid sauce","145 g, 575 kcal, 4-pack ₩5,400"]},
    reviews:[
      {u:"야식탐험가", s:5, sp:3, t:{ko:"떡볶이 국물에 라면 넣은 맛 그대로예요. 사리 추가하면 배부르죠.",en:"Exactly like ramyun in tteokbokki broth. Add noodles and you are full."}},
      {u:"자취요리사", s:4, sp:3, t:{ko:"치즈 올리면 분식집이에요. 국물이 달아서 좋아요.",en:"Cheese on top and it is a snack bar; the sweet broth is great."}},
      {u:"맵찔이", s:3, sp:3, t:{ko:"단맛이 먼저라 먹을 만한데, 뒤에 매운맛이 와요.",en:"Sweetness first, so I can handle it — then the heat arrives."}}]
  },
  {
    id:"wang-rabokki", name:{ko:"왕뚜껑 국물라볶이",en:"Wangttukkeong Rabokki"}, brand:{ko:"팔도",en:"Paldo"},
    cat:"stir", formats:["cup"],
    posterUrl:"images/wang-rabokki.jpg",
    posterFrom:"이마트 판매처 제품컷", posterFit:"contain", tone:"#F2A81D",
    taste:{heat:3, salt:4, savor:3, nutty:2, sweet:4, body:3, noodle:3, arom:3},
    price:{bag:null, cup:2000},
    releasedAt:"2026-02-25",
    desc:{ko:"분식집 라볶이를 왕뚜껑의 넓은 용기에 담아 전자레인지로 끓이는 2026년 2월 제품. 물을 버리지 않고 5분 돌리면 매콤달콤한 국물이 된다. 치즈·햄·어묵을 얹어 먹도록 넓은 뚜껑을 살렸고, 편의점 가격은 2,000원이다.",
          en:"February 2026: snack-bar rabokki in Wangttukkeong's wide cup, microwaved for five minutes without draining. Built for adding cheese, ham or fishcake; ₩2,000 at convenience stores."},
    points:{
      ko:["전자레인지 5분, 물을 버리지 않는 조리","토핑을 얹기 좋은 넓은 용기","130g, 편의점 2,000원"],
      en:["Five minutes in the microwave, no draining","Wide cup made for piling on toppings","130 g, ₩2,000 at convenience stores"]},
    reviews:[
      {u:"컵라면러", s:5, sp:3, t:{ko:"치즈랑 계란 올리면 분식집 라볶이예요. 국물이 좋아요.",en:"Cheese and an egg and it is snack-bar rabokki; the broth is great."}},
      {u:"신상헌터", s:4, sp:3, t:{ko:"전자레인지라 간편한데 국물이 진해요. 토핑 필수!",en:"Microwave-easy and the broth is rich. Toppings are a must."}},
      {u:"맵찔이", s:3, sp:3, t:{ko:"달아서 먹을 만해요. 국물 다 마시면 매워요.",en:"Sweet enough for me; drink all the broth and it bites."}}]
  },
  {
    id:"foody-ganjang-bibim", name:{ko:"푸디버디 고소한 김 간장비빔면",en:"Foody Buddy Seaweed Soy Bibim"}, brand:{ko:"하림",en:"Harim"},
    cat:"mix", formats:["bag"],
    posterUrl:"https://product-image.kurly.com/product/image/352dc66a-bf75-4986-8d9c-3aab7eb07a8f.jpg",
    posterFrom:"마켓컬리", posterFit:"contain", tone:"#E85A9B",
    taste:{heat:1, salt:3, savor:4, nutty:3, sweet:3, body:2, noodle:2, arom:2},
    price:{bag:1700, cup:null},
    releasedAt:"2025-04-18",
    desc:{ko:"하림의 어린이 식품 브랜드 푸디버디가 낸 간장 비빔면. 간장에 국산 아카시아꿀·배·매실을 더해 달콤하고, 국산 쌀 20%를 넣은 1mm 건면을 쓴다. 나트륨은 760mg으로 낮췄고 김 후레이크와 판다 모양 어묵이 들어간다. 86g 300kcal.",
          en:"Harim's kids' brand Foody Buddy: a soy-sauce bibim noodle sweetened with acacia honey, pear and plum, on 1 mm air-dried noodles with 20% rice. 760 mg sodium, seaweed flakes and panda-shaped fishcake; 86 g, 300 kcal."},
    points:{
      ko:["간장+아카시아꿀·배·매실의 달콤한 양념","국산 쌀 20%를 넣은 1mm 건면","나트륨 760mg, 86g·300kcal"],
      en:["Soy sauce with acacia honey, pear and plum","1 mm dried noodles with 20% domestic rice","760 mg sodium, 86 g, 300 kcal"]},
    reviews:[
      {u:"아이엄마", s:5, sp:1, t:{ko:"아이가 매운 비빔면은 못 먹는데 이건 다 먹어요. 판다 어묵도 좋아해요.",en:"My kid cannot eat spicy bibim, but finishes this. Loves the panda fishcake too."}},
      {u:"위가약한사람", s:4, sp:1, t:{ko:"간장이라 자극이 없어요. 양은 적은 편이에요.",en:"Soy-based and gentle; the portion is on the small side."}},
      {u:"비빔면덕후", s:3, sp:1, t:{ko:"어른이 먹기엔 심심해요. 아이용으로는 좋아요.",en:"A bit plain for adults; good for kids."}}]
  },
  {
    id:"samgyetang-sabal", name:{ko:"삼계탕 사발면",en:"Samgyetang Sabal"}, brand:{ko:"농심",en:"Nongshim"},
    cat:"soup", formats:["cup"],
    posterUrl:"https://prcdn.freetls.fastly.net/release_image/99515/143/99515-143-7f200790e373a9a55ec3be69ad332bf7-1000x1000.jpg",
    posterFrom:"농심재팬 보도자료", posterFit:"contain", tone:"#E08A1E",
    taste:{heat:1, salt:3, savor:4, nutty:3, sweet:1, body:4, noodle:3, arom:3},
    price:{bag:null, cup:1900},
    releasedAt:"2026-06-02",
    desc:{ko:"농심이 2026년 6월 일본 세븐일레븐에서 먼저 선보인 수출 전용 사발면. 닭 육수에 인삼 향을 더했고 매운맛 지수는 0이다. 85g 360kcal, 3분. 국내에는 8월부터 한정 물량 50만 개가 풀려 완판됐고, 일본 가격은 203엔(약 1,900원)이다.",
          en:"Nongshim's Japan-only cup, launched at 7-Eleven in June 2026: chicken broth with ginseng and a heat index of 0. 85 g, 360 kcal, three minutes. A 500,000-cup run sold out in Korea from August; ¥203 (about ₩1,900) in Japan."},
    points:{
      ko:["닭 육수+인삼 향, 매운맛 지수 0","일본 세븐일레븐 선행 출시, 203엔","국내 한정 50만 개 완판, 85g·360kcal"],
      en:["Chicken broth with ginseng, heat index 0","Launched first at 7-Eleven Japan, ¥203","500,000-cup Korean run sold out; 85 g, 360 kcal"]},
    reviews:[
      {u:"해외친구", s:5, sp:1, t:{ko:"일본에서 사 먹고 반했어요. 인삼 향이 진짜 삼계탕이에요.",en:"Bought it in Japan and fell for it; the ginseng really is samgyetang."}},
      {u:"숙취엔라면", s:4, sp:1, t:{ko:"국물이 맑고 닭 향이 좋아요. 마늘 넣으면 더 좋아요.",en:"Clear broth, good chicken aroma; a spoon of garlic makes it better."}},
      {u:"컵라면러", s:3, sp:1, t:{ko:"국물이 좀 심심해요. 기대가 컸나 봐요.",en:"The broth is a little thin — maybe my expectations were too high."}}]
  },
  {
    id:"budae-sabal", name:{ko:"부대찌개 사발면",en:"Budae-jjigae Sabal"}, brand:{ko:"농심",en:"Nongshim"},
    cat:"soup", formats:["cup"],
    posterUrl:"https://prcdn.freetls.fastly.net/release_image/99515/143/99515-143-6ca48703b6929b2f5eaf16e5b2d63671-1000x1000.jpg",
    posterFrom:"농심재팬 보도자료", posterFit:"contain", tone:"#B4231F",
    taste:{heat:2, salt:4, savor:4, nutty:2, sweet:2, body:4, noodle:3, arom:3},
    price:{bag:null, cup:1900},
    releasedAt:"2026-06-02",
    desc:{ko:"같은 수출 라인업의 부대찌개 사발면. 햄·소시지의 감칠맛에 김치의 산미와 매콤함을 겹쳤고, 매운맛 지수는 1.5로 신라면(2.5)보다 낮다. 87g, 일본 가격 203엔.",
          en:"The budae-jjigae cup from the same export line: ham and sausage savouriness with kimchi's sour heat, a heat index of 1.5 against Shin Ramyun's 2.5. 87 g, ¥203."},
    points:{
      ko:["햄·소시지 감칠맛에 김치 산미","매운맛 지수 1.5, 신라면보다 순함","87g, 일본 203엔"],
      en:["Ham and sausage savouriness with kimchi sourness","Heat index 1.5 — milder than Shin Ramyun","87 g, ¥203 in Japan"]},
    reviews:[
      {u:"해물러버", s:4, sp:2, t:{ko:"햄 향이 진짜 부대찌개예요. 김치 맛도 나요.",en:"The ham aroma is real budae-jjigae, with kimchi underneath."}},
      {u:"컵라면러", s:4, sp:2, t:{ko:"일본에서 사 왔는데 순해서 좋았어요. 면이 사발면이에요.",en:"Bought it in Japan — nicely mild, with the classic sabal noodle."}},
      {u:"매운맛연구소", s:3, sp:2, t:{ko:"맵기를 기대하면 아쉬워요. 국물은 진해요.",en:"Don't expect heat; the broth is rich though."}}]
  },
  {
    id:"gomtang-sabal", name:{ko:"곰탕 사발면",en:"Gomtang Sabal"}, brand:{ko:"농심",en:"Nongshim"},
    cat:"soup", formats:["cup"],
    posterUrl:"https://prcdn.freetls.fastly.net/release_image/99515/143/99515-143-92641882e8fed7ce3c4754e40a4e73f8-1000x1000.jpg",
    posterFrom:"농심재팬 보도자료", posterFit:"contain", tone:"#B0824A",
    taste:{heat:1, salt:3, savor:4, nutty:3, sweet:1, body:4, noodle:3, arom:2},
    price:{bag:null, cup:1900},
    releasedAt:"2026-06-02",
    desc:{ko:"수출용 사발면 3종 중 하나. 고압으로 우려낸 소뼈에 크리미 파우더를 더해 뽀얗고 진한 국물을 냈고, 매운맛 지수는 0이다. 86g, 일본 가격 203엔.",
          en:"One of the three export cups: pressure-boiled beef bone with creamy powder for a milky, rich broth, heat index 0. 86 g, ¥203."},
    points:{
      ko:["우뼈와 크리미 파우더의 뽀얀 국물","매운맛 지수 0","86g, 일본 203엔"],
      en:["Milky broth from beef bone and creamy powder","Heat index 0","86 g, ¥203 in Japan"]},
    reviews:[
      {u:"국물파", s:5, sp:1, t:{ko:"국물이 진하고 고소해요. 소금은 직접 맞춰야 해요.",en:"Rich and nutty; you salt it yourself."}},
      {u:"숙취엔라면", s:4, sp:1, t:{ko:"해장으로 좋아요. 파 넣으면 진짜 곰탕 같아요.",en:"Good hangover food; scallion makes it taste like real gomtang."}},
      {u:"맵찔이", s:3, sp:1, t:{ko:"순한데 좀 밍밍해요. 후추를 뿌리면 좋아요.",en:"Mild but a bit flat; pepper helps."}}]
  },
  {
    id:"jin-slight", name:{ko:"진라면 약간매운맛",en:"Jin Ramyun Slightly Spicy"}, brand:{ko:"오뚜기",en:"Ottogi"},
    cat:"soup", formats:["bag","cup"],
    posterUrl:"https://cdn.otokimall.com/data/product/detail/20260526/1781062125302S4k4g.vbk6w2q6c50j.jpg",
    posterFrom:"오뚜기몰", tone:"#6E4B9E",
    taste:{heat:2, salt:4, savor:4, nutty:3, sweet:2, body:3, noodle:3, arom:2},
    price:{bag:790, cup:1380},
    releasedAt:"2025-09-01",
    desc:{ko:"진라면 순한맛의 사골 국물과 매운맛의 칼칼함을 반씩 섞은 중간 맛. 후추 향을 덜어내 매운맛이 자극적이지 않고, 120g 510kcal·나트륨 1,760mg이다. 2025년 5월 한정판으로 나왔다가 그해 9월 정식이 됐고, 2026년 6월 용기면과 컵면이 붙었다.",
          en:"The middle ground between Jin Ramyun Mild's beef-bone broth and Spicy's chili kick. Pepper aroma is dialled back so the heat stays gentle; 120 g, 510 kcal, 1,760 mg sodium. A May 2025 limited release that went regular that September, with cup and big-cup versions added in June 2026."},
    points:{
      ko:["순한맛 사골 국물에 매운맛의 칼칼함을 더한 균형","후추 향을 덜어 매운맛이 자극적이지 않다","120g 510kcal·나트륨 1,760mg, 2026년 용기·컵면 추가"],
      en:["Beef-bone broth balanced with the spicy version's chili edge","Less pepper aroma, so the heat stays gentle","120 g, 510 kcal, 1,760 mg sodium; cup versions added in 2026"]},
    reviews:[
      {u:"매운맛연구소", s:4, sp:2, t:{ko:"진매가 세다고 느껴질 때 딱 중간이에요. 국물은 순한맛 쪽이에요.",en:"Exactly the middle when regular Jin feels too hot; the broth leans mild."}},
      {u:"자취요리사", s:5, sp:2, t:{ko:"후추 향이 없어서 계란 풀어도 국물이 깔끔해요.",en:"No pepper aroma, so the broth stays clean even with egg."}},
      {u:"맵찔이", s:4, sp:3, t:{ko:"매운 거 못 먹는데 이건 끝까지 먹을 수 있어요.",en:"I cannot do spice, but I can finish this one."}}]
  },
  {
    id:"noodlefit-yuk", name:{ko:"누들핏 육개장사발면맛",en:"Noodle Fit Yukgaejang Sabal"}, brand:{ko:"농심",en:"Nongshim"},
    cat:"soup", formats:["cup"],
    posterUrl:"https://nongshimmall.com/web/product/big/202609/f3c2fe6262455fba559b6b958b970daf.jpg",
    posterFrom:"농심몰", tone:"#1F5FA8",
    taste:{heat:2, salt:4, savor:3, nutty:1, sweet:1, body:2, noodle:2, arom:2},
    price:{bag:null, cup:1650},
    desc:{ko:"건면으로 만든 저칼로리 누들핏 라인의 육개장사발면맛. 35.5g에 125kcal로, 육개장 특유의 얼큰한 소고기 국물과 파·고기 건더기는 그대로 살렸다. 끓는 물만 부으면 되는 컵라면이다.",
          en:"The yukgaejang-sabal flavour of Nongshim's air-dried, low-calorie Noodle Fit line: 35.5 g and 125 kcal, keeping the spicy beef broth and scallion bits. Just add hot water."},
    points:{
      ko:["35.5g·125kcal 소용량","육개장 특유의 얼큰한 소고기 국물","가는 건면이라 금방 불지만 국물은 진하다"],
      en:["A 35.5 g, 125 kcal small cup","The spicy beef broth of yukgaejang","Thin air-dried noodles soften fast, but the broth stays rich"]},
    reviews:[
      {u:"다이어트중", s:5, sp:2, t:{ko:"125kcal인데 국물이 진해서 밤에 먹어도 죄책감이 덜해요.",en:"Only 125 kcal but the broth is rich — easier to justify at night."}},
      {u:"숙취엔라면", s:4, sp:2, t:{ko:"해장으로 가볍게 먹기 좋아요. 면이 적어서 아쉽긴 해요.",en:"A light hangover bowl; I just wish there were more noodles."}},
      {u:"컵라면러", s:3, sp:2, t:{ko:"맛은 육개장인데 양이 진짜 적어요. 간식용이에요.",en:"Tastes like yukgaejang, but the portion is a snack."}}]
  },
  {
    id:"noodlefit-kimchi", name:{ko:"누들핏 김치사발면맛",en:"Noodle Fit Kimchi Sabal"}, brand:{ko:"농심",en:"Nongshim"},
    cat:"soup", formats:["cup"],
    posterUrl:"https://nongshimmall.com/web/product/big/202609/4def09b8effec75e63953114e6f92d68.jpg",
    posterFrom:"농심몰", tone:"#C62B33",
    taste:{heat:3, salt:4, savor:3, nutty:1, sweet:2, body:2, noodle:2, arom:3},
    price:{bag:null, cup:1650},
    desc:{ko:"누들핏 라인의 김치사발면맛. 37.5g에 130kcal로 김치의 새콤하고 얼큰한 맛을 살렸고, 가는 건면이라 조리 시간이 짧다. 국물까지 마시는 컵라면을 가볍게 즐기려는 쪽에 맞춘 구성이다.",
          en:"The kimchi-sabal flavour of the Noodle Fit line: 37.5 g and 130 kcal, with kimchi's sour heat and thin air-dried noodles that cook fast. Built for a lighter cup you still drink to the bottom."},
    points:{
      ko:["37.5g·130kcal 소용량","김치의 새콤함과 얼큰함을 살린 국물","가는 건면이라 3분이면 충분하다"],
      en:["A 37.5 g, 130 kcal small cup","Sour and spicy kimchi broth","Thin air-dried noodles are done in about three minutes"]},
    reviews:[
      {u:"다이어트중", s:4, sp:3, t:{ko:"김치찌개 국물 같은 맛이에요. 양은 진짜 적어요.",en:"Tastes like kimchi-jjigae broth. The portion is tiny."}},
      {u:"컵라면러", s:5, sp:3, t:{ko:"밤에 가볍게 먹기 딱이에요. 국물이 생각보다 진해요.",en:"Perfect for a light late-night bowl; richer than expected."}},
      {u:"매운맛연구소", s:3, sp:3, t:{ko:"김치 향은 좋은데 면이 너무 금방 불어요.",en:"Good kimchi aroma, but the noodles go soft very fast."}}]
  },
  {
    id:"noodlefit-udon", name:{ko:"누들핏 튀김우동맛",en:"Noodle Fit Tempura Udon"}, brand:{ko:"농심",en:"Nongshim"},
    cat:"soup", formats:["cup"],
    posterUrl:"https://nongshimmall.com/web/product/big/202609/a88a8af4afe0b744f24bb411628ebbcf.jpg",
    posterFrom:"농심몰", tone:"#8A6A2F",
    taste:{heat:1, salt:3, savor:3, nutty:1, sweet:2, body:2, noodle:2, arom:2},
    price:{bag:null, cup:1650},
    desc:{ko:"누들핏 라인의 튀김우동맛. 35.5g에 130kcal로 다시마·가쓰오부시의 맑은 우동 국물과 튀김 건더기를 담았다. 매운맛이 거의 없어 아이부터 매운 것을 못 먹는 어른까지 먹기 좋다.",
          en:"The tempura-udon flavour of Noodle Fit: 35.5 g and 130 kcal, with a clear kelp and bonito broth plus tempura bits. Practically no heat, so it suits children and anyone avoiding spice."},
    points:{
      ko:["35.5g·130kcal 소용량","다시마·가쓰오부시의 맑은 우동 국물","매운맛이 거의 없어 부담이 적다"],
      en:["A 35.5 g, 130 kcal small cup","Clear kelp and bonito udon broth","Almost no heat"]},
    reviews:[
      {u:"맵찔이", s:5, sp:1, t:{ko:"거의 안 매워서 좋아요. 우동 국물이 진짜 우동 같아요.",en:"Hardly spicy, and the broth really tastes like udon."}},
      {u:"야식탐험가", s:4, sp:1, t:{ko:"튀김 건더기가 생각보다 쫀득해요. 양은 적어요.",en:"The tempura bits are chewier than expected. Small portion."}},
      {u:"컵라면러", s:3, sp:1, t:{ko:"맛은 좋은데 130kcal라 그런지 확실히 가벼워요.",en:"Good flavour, but at 130 kcal it feels light."}}]
  },
  {
    id:"nongshim-big-bowl", name:{ko:"농심라면 큰사발면",en:"Nongshim Ramyun Big Bowl"}, brand:{ko:"농심",en:"Nongshim"},
    cat:"soup", formats:["cup"],
    posterUrl:"https://nongshimmall.com/web/product/big/202510/63c14aab19c8b65a9fc1eb31d4f0fea2.jpg",
    posterFrom:"농심몰", tone:"#B7331F",
    taste:{heat:2, salt:4, savor:4, nutty:2, sweet:1, body:4, noodle:3, arom:3},
    price:{bag:null, cup:1760},
    releasedAt:"2025-10-27",
    desc:{ko:"1975년 '형님 먼저, 아우 먼저' 광고로 유명했던 농심라면을 창립 60주년에 되살린 봉지면을, 2025년 10월 27일 큰사발면으로 낸 제품. 국산 소고기와 쌀로 낸 깊고 얼큰한 국물에 95g 430kcal, 전자레인지 조리도 된다.",
          en:"The 1975 Nongshim Ramyun — famous for its 'older brother first' ad — was revived for the company's 60th anniversary, then turned into this big bowl on 27 October 2025. Deep, spicy broth built on Korean beef and rice; 95 g, 430 kcal, microwave-friendly."},
    points:{
      ko:["국산 소고기와 쌀로 낸 깊고 얼큰한 국물","95g 430kcal, 전자레인지 조리 가능","1975년 농심라면 패키지 일러스트를 재해석"],
      en:["Deep, spicy broth from Korean beef and rice","95 g, 430 kcal, microwave-friendly","A rework of the 1975 Nongshim Ramyun package art"]},
    reviews:[
      {u:"국물파", s:5, sp:2, t:{ko:"봉지 농심라면 국물이 그대로예요. 진하고 깔끔해요.",en:"The bag version's broth, intact — deep and clean."}},
      {u:"추억의맛", s:4, sp:2, t:{ko:"옛날 농심라면 생각나네요. 면이 쫄깃해요.",en:"Takes me back; the noodles are nicely chewy."}},
      {u:"컵라면러", s:4, sp:2, t:{ko:"전자레인지로 끓이면 확실히 낫습니다.",en:"Microwaving it really does make a difference."}}]
  },
  {
    id:"yukgaejang-big", name:{ko:"육개장 큰사발",en:"Yukgaejang Big Bowl"}, brand:{ko:"농심",en:"Nongshim"},
    cat:"soup", formats:["cup"],
    posterUrl:"https://nongshimmall.com/web/product/big/202407/6e74e56826c728d046c12dd3f90cfeb4.jpg",
    posterFrom:"농심몰", tone:"#1B3E8F",
    taste:{heat:3, salt:4, savor:4, nutty:2, sweet:1, body:3, noodle:2, arom:3},
    price:{bag:null, cup:1650},
    desc:{ko:"1982년 사발면의 원조로 꼽히는 육개장 사발면의 큰 컵 버전. 110g으로 늘린 양에 소고기·고사리·파 건더기를 넣었고, 얇은 면발과 얼큰한 국물은 그대로다.",
          en:"The big-cup version of Yukgaejang Sabal, the 1982 cup that started the sabal line. It scales up to 110 g with beef, fernbrake and scallion bits, keeping the thin noodles and spicy broth."},
    points:{
      ko:["110g으로 늘어난 든든한 양","소고기·고사리·파 건더기","1982년 사발면 원조의 얇은 면과 얼큰한 국물"],
      en:["A filling 110 g portion","Beef, fernbrake and scallion bits","The original sabal's thin noodle and spicy broth"]},
    reviews:[
      {u:"숙취엔라면", s:5, sp:3, t:{ko:"큰사발이라 국물까지 든든해요. 해장 끝.",en:"Big enough to finish the broth — hangover solved."}},
      {u:"컵라면러", s:4, sp:3, t:{ko:"사발면보다 면이 많아서 좋아요. 맛은 같아요.",en:"More noodles than the small sabal, same taste."}},
      {u:"매운맛연구소", s:3, sp:2, t:{ko:"매운맛은 약한 편이에요. 국물은 진해요.",en:"Heat is on the mild side; the broth is rich."}}]
  },
  {
    id:"myeolchi-kalguksu-cup", name:{ko:"멸치칼국수사발",en:"Myeolchi Kalguksu Cup"}, brand:{ko:"농심",en:"Nongshim"},
    cat:"soup", formats:["cup"],
    posterUrl:"https://nongshimmall.com/web/product/big/202407/6e14e671d1bb35267afd43ecba6b0ca9.jpg",
    posterFrom:"농심몰", tone:"#C9D43A",
    taste:{heat:1, salt:4, savor:4, nutty:3, sweet:1, body:3, noodle:3, arom:2},
    price:{bag:null, cup:1870},
    desc:{ko:"멸치칼국수의 사발면 버전. 75g으로 줄인 양에 국산 멸치와 다시마로 낸 맑은 국물, 납작한 칼국수면을 그대로 담았다. 매운맛 없이 담백하게 먹는 컵라면이다.",
          en:"The cup version of Myeolchi Kalguksu: a smaller 75 g portion with the same clear anchovy-and-kelp broth and flat kalguksu noodles. A clean, no-heat cup."},
    points:{
      ko:["75g 소용량 사발면","국산 멸치·다시마의 맑은 국물","납작한 칼국수면, 매운맛 없음"],
      en:["A 75 g cup portion","Clear broth from Korean anchovy and kelp","Flat kalguksu noodles, no heat"]},
    reviews:[
      {u:"국물파", s:5, sp:1, t:{ko:"봉지 멸치칼국수 국물이 그대로예요. 양이 적어서 아쉬워요.",en:"The bag version's broth, intact — I just want more of it."}},
      {u:"컵라면러", s:4, sp:1, t:{ko:"출출할 때 딱이에요. 면이 부드러워요.",en:"Just right for a small hunger; the noodles are soft."}},
      {u:"아이엄마", s:4, sp:1, t:{ko:"아이가 잘 먹어요. 매운맛이 없어서 좋아요.",en:"My kid finishes it; no heat is a plus."}}]
  },
  {
    id:"neoguri-soon", name:{ko:"순한 너구리",en:"Neoguri Mild"}, brand:{ko:"농심",en:"Nongshim"},
    cat:"soup", formats:["bag"],
    posterUrl:"https://nongshimmall.com/web/product/big/202407/c69e03285adb39c076e95af2e964bf54.jpg",
    posterFrom:"농심몰", tone:"#E0A21A",
    taste:{heat:1, salt:3, savor:3, nutty:2, sweet:2, body:3, noodle:5, arom:1},
    price:{bag:1150, cup:null},
    desc:{ko:"너구리의 매운맛을 덜어낸 순한 버전. 해물 국물과 굵고 넓적한 면은 그대로 두고 고추의 자극만 줄여, 매운맛을 못 먹는 사람도 같은 식감을 즐길 수 있다.",
          en:"Neoguri with the chili pulled back. The seafood broth and thick, wide noodle stay; only the bite goes, so anyone avoiding spice gets the same texture."},
    points:{
      ko:["고추 자극을 덜어낸 순한 해물 국물","굵고 넓적한 면의 씹는 맛은 그대로","매운맛을 못 먹는 사람도 같은 그릇을 쓸 수 있다"],
      en:["A mild seafood broth with the chili toned down","The same thick, wide, chewy noodle","One pot works for people who avoid spice"]},
    reviews:[
      {u:"아이엄마", s:5, sp:1, t:{ko:"아이가 너구리 면을 좋아하는데 매운맛은 못 먹어서 이걸 샀어요.",en:"My kid loves the noodle but not the heat, so this is perfect."}},
      {u:"위가약한사람", s:4, sp:1, t:{ko:"속이 편해요. 국물은 살짝 밍밍하지만 면이 좋아요.",en:"Easy on the stomach; the broth is a little thin, but the noodle wins."}},
      {u:"맵찔이", s:5, sp:1, t:{ko:"드디어 너구리를 편하게 먹어요.",en:"Finally I can eat Neoguri without bracing."}}]
  },
  {
    id:"neoguri-angry", name:{ko:"앵그리 너구리",en:"Angry Neoguri"}, brand:{ko:"농심",en:"Nongshim"},
    cat:"soup", formats:["bag"],
    posterUrl:"https://nongshimmall.com/web/product/big/202607/6d9316a503476c37e971a23cebe48963.jpg",
    posterFrom:"농심몰", tone:"#2A2A2A",
    taste:{heat:5, salt:4, savor:4, nutty:2, sweet:3, body:4, noodle:5, arom:4},
    price:{bag:1300, cup:null},
    desc:{ko:"포장에 '3배 더 매운맛'을 내건 너구리. 121g으로 오리지널보다 조금 늘었고, 굵은 면과 해물 국물 위에 청양고추 계열의 매운맛을 얹었다. 매운맛 표시가 포장 전면에 크게 들어가 있다.",
          en:"Neoguri with 'three times the heat' on the pack. At 121 g it is slightly bigger than the original, layering cheongyang-style chili over the thick noodle and seafood broth."},
    points:{
      ko:["포장에 적힌 '3배 더 매운맛'","청양고추 계열의 앞서는 매운맛","121g, 굵은 면과 해물 국물은 그대로"],
      en:["'Three times hotter' on the package","Cheongyang-style chili up front","121 g, with the thick noodle and seafood broth intact"]},
    reviews:[
      {u:"매운맛연구소", s:5, sp:5, t:{ko:"너구리가 이렇게 매울 수 있다는 게 신기해요. 국물은 진해요.",en:"Wild that Neoguri can be this hot; the broth stays rich."}},
      {u:"숙취엔라면", s:4, sp:5, t:{ko:"아침에 먹으면 확 깨요. 국물은 다 못 마셨어요.",en:"Wakes you right up; I could not finish the broth."}},
      {u:"해물러버", s:3, sp:4, t:{ko:"매운맛이 해물 맛을 좀 덮어요. 면은 좋아요.",en:"The heat covers the seafood a bit; the noodle is great."}}]
  },
  {
    id:"myeolchi-kalguksu", name:{ko:"멸치칼국수",en:"Myeolchi Kalguksu"}, brand:{ko:"농심",en:"Nongshim"},
    cat:"soup", formats:["bag"],
    posterUrl:"https://nongshimmall.com/web/product/big/202407/43ca7196e499b3d4df9f870b488ad7f9.jpg",
    posterFrom:"농심몰", tone:"#7A9A2E",
    taste:{heat:1, salt:4, savor:4, nutty:3, sweet:1, body:3, noodle:3, arom:2},
    price:{bag:1000, cup:null},
    desc:{ko:"국산 멸치와 다시마로 낸 맑은 칼국수 국물에 납작한 칼국수면을 넣은 봉지라면. 98g 335kcal·나트륨 1,790mg으로, 매운맛 없이 국물과 면의 담백함으로 가는 쪽이다.",
          en:"A bag ramyun of flat kalguksu noodles in a clear broth built on Korean anchovy and kelp. 98 g, 335 kcal, 1,790 mg sodium — no heat, all clean broth and noodle."},
    points:{
      ko:["국산 멸치·다시마의 맑은 국물","납작한 칼국수면의 부드러운 식감","98g 335kcal·나트륨 1,790mg, 매운맛 없음"],
      en:["Clear broth from Korean anchovy and kelp","Soft, flat kalguksu noodles","98 g, 335 kcal, 1,790 mg sodium; no heat"]},
    reviews:[
      {u:"국물파", s:5, sp:1, t:{ko:"멸치 국물이 진짜 국숫집 국물 같아요. 김치만 있으면 완벽.",en:"The anchovy broth tastes like a noodle shop. Kimchi and it is perfect."}},
      {u:"아이엄마", s:5, sp:1, t:{ko:"아이가 매운 걸 못 먹어서 자주 먹여요. 면이 부드러워요.",en:"My kid cannot do spice, so we eat this often; the noodles are soft."}},
      {u:"면치기장인", s:3, sp:1, t:{ko:"맛은 좋은데 면이 금방 불어서 빨리 먹어야 해요.",en:"Good flavour, but the noodles soften fast — eat quickly."}}]
  },
  {
    id:"eolkeun-jang-kalguksu", name:{ko:"얼큰 장칼국수",en:"Spicy Jang Kalguksu"}, brand:{ko:"농심",en:"Nongshim"},
    cat:"soup", formats:["bag"],
    posterUrl:"https://nongshimmall.com/web/product/big/202610/447b1e677249b67637f6ca2c0623f88d.jpg",
    posterFrom:"농심몰", tone:"#A83A22",
    taste:{heat:3, salt:4, savor:4, nutty:2, sweet:2, body:3, noodle:3, arom:3},
    price:{bag:1530, cup:null},
    desc:{ko:"된장 베이스의 장칼국수에 고추를 더해 얼큰하게 만든 봉지라면. 103g 365kcal·나트륨 1,610mg으로, 구수한 장 맛과 칼칼한 국물이 함께 온다. 납작한 면에 국물이 잘 붙는다.",
          en:"A doenjang-based jang kalguksu made spicy with chili. 103 g, 365 kcal, 1,610 mg sodium: savoury fermented-bean depth and a chili edge together, with flat noodles that hold the broth."},
    points:{
      ko:["된장 베이스에 고추를 더한 얼큰한 국물","구수함과 칼칼함이 같이 온다","103g 365kcal·나트륨 1,610mg"],
      en:["Doenjang base with added chili","Savoury depth and a chili edge together","103 g, 365 kcal, 1,610 mg sodium"]},
    reviews:[
      {u:"국물파", s:5, sp:3, t:{ko:"장 맛이 진하고 매운맛이 뒤에 와요. 국물이 끝까지 따뜻해요.",en:"Deep bean-paste flavour with heat behind it; the broth stays warm to the end."}},
      {u:"숙취엔라면", s:4, sp:3, t:{ko:"해장으로 좋아요. 면이 납작해서 국물을 잘 머금어요.",en:"Good hangover bowl; the flat noodles soak up the broth."}},
      {u:"자취요리사", s:4, sp:3, t:{ko:"파 넣고 끓이면 진짜 장칼국수 같아요.",en:"Add scallion and it tastes like real jang kalguksu."}}]
  },
  {
    id:"wow-saewoo-jjamppong", name:{ko:"WOW 새우진짬뽕",en:"WOW Shrimp Jjamppong"}, brand:{ko:"오뚜기",en:"Ottogi"},
    cat:"soup", formats:["cup"],
    posterUrl:"https://cdn.otokimall.com/data/product/detail/20250609/1754631411635bcyZQ.t4kmzg0tts8k.jpg",
    posterFrom:"오뚜기몰", tone:"#D24A2A",
    taste:{heat:3, salt:4, savor:4, nutty:2, sweet:2, body:4, noodle:3, arom:4},
    price:{bag:null, cup:1900},
    releasedAt:"2025-06-17",
    desc:{ko:"오뚜기의 WOW 컵면 라인에서 진짬뽕에 통새우·게맛살·건양배추를 넣은 제품. 80g 360kcal·나트륨 1,600mg으로, 새우 분말까지 더해 해물 맛을 진하게 냈다. 2025년 6월 17일 출시, 편의점 기준 1,900원.",
          en:"Ottogi's WOW cup line puts whole shrimp, crab stick and dried cabbage into Jin Jjamppong. 80 g, 360 kcal, 1,600 mg sodium, with shrimp powder deepening the seafood flavour. Released 17 June 2025 at ₩1,900."},
    points:{
      ko:["통새우·게맛살·건양배추 건더기","새우 분말로 진하게 낸 해물 국물","80g 360kcal·나트륨 1,600mg, 1,900원"],
      en:["Whole shrimp, crab stick and dried cabbage","Seafood broth deepened with shrimp powder","80 g, 360 kcal, 1,600 mg sodium, ₩1,900"]},
    reviews:[
      {u:"해물러버", s:5, sp:3, t:{ko:"건더기가 진짜 많아요. 새우가 통으로 들어 있어요.",en:"Really generous toppings — a whole shrimp in there."}},
      {u:"컵라면러", s:4, sp:3, t:{ko:"가격은 좀 있지만 건더기 값은 해요.",en:"It costs more, but the toppings earn it."}},
      {u:"매운맛연구소", s:3, sp:3, t:{ko:"맵기는 중간이에요. 국물이 해물 맛으로 진해요.",en:"Medium heat; the broth is deep with seafood."}}]
  },
  {
    id:"harim-ganjang-bibim", name:{ko:"하림 간장비빔면",en:"Harim Ganjang Bibimmyeon"}, brand:{ko:"하림",en:"Harim"},
    cat:"mix", formats:["bag"],
    posterUrl:"images/harim-ganjang-bibim.jpg",
    posterFrom:"하림 보도자료 제품컷", tone:"#7A2B20",
    taste:{heat:1, salt:4, savor:4, nutty:3, sweet:2, body:3, noodle:4, arom:1},
    price:{bag:1450, cup:null},
    releasedAt:"2026-12-08",
    desc:{ko:"고추장 대신 특제 간장에 양파·마늘·참기름을 더한 따뜻한 비빔면. 닭 육수로 반죽한 건면을 삶아 찬물에 헹구지 않고 물만 버린 뒤 소스를 비벼 먹는다. 138g 530kcal·나트륨 1,280mg, 2026년 12월 8일 출시. 하림 공식 브랜드스토어에서 4개 5,800원(개당 1,450원)에 판다.",
          en:"A warm bibimmyeon built on a soy-sauce base with onion, garlic and sesame oil instead of gochujang. The chicken-broth air-dried noodles are boiled, drained (no cold rinse) and tossed warm. 138 g, 530 kcal, 1,280 mg sodium; released 8 December 2026, ₩5,800 for four (₩1,450 each) on Harim's brand store."},
    points:{
      ko:["찬물에 헹구지 않고 따뜻하게 비비는 조리","닭 육수로 반죽한 건면","138g 530kcal·나트륨 1,280mg, 4입 5,800원"],
      en:["Tossed warm — no cold-water rinse","Air-dried noodles kneaded with chicken broth","138 g, 530 kcal, 1,280 mg sodium; ₩1,450 each"]},
    reviews:[
      {u:"신상헌터", s:4, sp:1, t:{ko:"간장 향이 진하고 참기름이 고소해요. 겨울에 먹기 좋은 비빔면이에요.",en:"Deep soy aroma and nutty sesame — a bibimmyeon for winter."}},
      {u:"면치기장인", s:4, sp:1, t:{ko:"건면이라 면발이 탄력 있어요. 뜨거울 때 비벼야 맛있어요.",en:"The air-dried noodle has real bounce; toss it while hot."}},
      {u:"자취요리사", s:3, sp:1, t:{ko:"맛은 깔끔한데 양념이 조금 더 있었으면 해요.",en:"Clean flavour, but I wanted a little more sauce."}}]
  },
  {
    id:"nongshim-gumi", name:{ko:"구미라면축제면",en:"Gumi Ramyun Festival Myeon"}, brand:{ko:"농심",en:"Nongshim"},
    cat:"soup", formats:["bag"],
    posterUrl:"images/nongshim-gumi.jpg",
    posterFrom:"농심몰 제품컷", tone:"#5B2A86",
    taste:{heat:2, salt:4, savor:4, nutty:2, sweet:2, body:4, noodle:4, arom:3},
    price:{bag:1144, cup:null},
    releasedAt:"2026-11-06",
    desc:{ko:"2026 구미라면축제를 위해 농심 구미공장이 20만 봉 한정으로 만든 축제 전용 라면. 밀가루를 전량 구미 지역 농가의 우리 밀로 채우고, 소고기장국맛 국물에 표고버섯·당근·청경채를 넣었다. 120g 500kcal·나트륨 1,790mg. 농심몰에서 5봉 5,720원(봉당 1,144원)에 팔았고 축제 현장에서는 5봉 5,000원이었다.",
          en:"A festival-only ramyun that Nongshim's Gumi plant made in a limited run of 200,000 packs for the 2026 Gumi Ramyun Festival. All of the wheat flour comes from Gumi-area farms; the beef-and-soy broth carries shiitake, carrot and bok choy. 120 g, 500 kcal, 1,790 mg sodium. It sold at ₩5,720 for five packs on Nongshim Mall (₩1,144 each) and ₩5,000 on site."},
    points:{
      ko:["밀가루 전량 구미산 우리 밀", "소고기장국맛 국물에 표고·당근·청경채", "20만 봉 한정, 농심몰 5봉 5,720원"],
      en:["Wheat flour entirely from Gumi", "Beef-soy broth with shiitake, carrot and bok choy", "A 200,000-pack limited run; ₩5,720 for five"]},
    reviews:[
      {u:"신상헌터", s:5, sp:2, t:{ko:"구미 축제에서 사 왔는데 국물이 신라면보다 부드럽고 표고 향이 확 올라와요.",en:"Brought it back from the Gumi festival — softer than Shin, with a clear shiitake note."}},
      {u:"국물파", s:4, sp:2, t:{ko:"우리 밀이라 그런지 면이 담백해요. 고기 국물에 당근·청경채가 씹혀서 좋아요.",en:"The local wheat makes the noodle clean-tasting; carrot and bok choy give it something to chew."}},
      {u:"면치기장인", s:4, sp:2, t:{ko:"한정판이라 아쉬워요. 정식으로 계속 나오면 좋겠어요.",en:"Shame it is limited — I wish they would keep it."}}]
  },
  {
    id:"nongshim-samgyetang", name:{ko:"삼계탕라면",en:"Samgyetang Ramyun"}, brand:{ko:"농심",en:"Nongshim"},
    cat:"soup", formats:["bag"],
    posterUrl:"images/nongshim-samgyetang.jpg",
    posterFrom:"농심 제품컷(이데일리)", tone:"#E08A1E",
    taste:{heat:1, salt:3, savor:4, nutty:2, sweet:2, body:4, noodle:4, arom:2},
    price:{bag:1600, cup:null},
    desc:{ko:"일본 수출용으로 먼저 선보인 삼계탕사발면을 국내 조리 환경에 맞춰 봉지면으로 다시 만든 제품. 진한 닭 육수에 인삼 향을 얹고 마늘·파·청경채 등 큼직한 건더기를 넣었으며, 면 반죽에 쌀을 더해 쫄깃하게 만들었다. 2026년 12월 14일 국내 출시가 확인됐고(연합뉴스), 서울 명동·부산·제주 등 외국인 관광객이 많은 전국 60여 개 매장에 먼저 들어갔다. 2026년 12월 15일 기준 CU 편의점 판매가 1,600원이며, 봉지 중량·열량·나트륨은 아직 공개되지 않았다(수출용 사발면은 85g 360kcal·나트륨 1,630mg). 농심몰 판매는 2027년 초 계획이다.",
          en:"The samgyetang cup sold in Japan first, rebuilt as a bag noodle for Korean kitchens. Deep chicken broth with ginseng aroma, big pieces of garlic, scallion and bok choy, and rice added to the noodle dough for chew. It went on sale in Korea on 14 December 2026 (Yonhap), first in about 60 stores in tourist areas such as Myeongdong, Busan and Jeju. It sells for ₩1,600 at CU as of 15 December 2026; the bag's weight, calories and sodium are still unpublished (the export cup is 85 g, 360 kcal, 1,630 mg sodium). Nongshim Mall follows in early 2027."},
    points:{
      ko:["닭 육수에 인삼 향을 더한 삼계탕 국물", "쌀을 넣어 쫄깃하게 만든 면발", "마늘·파·청경채 큼직한 건더기", "CU 1,600원(2026-12-15 기준), 봉지 영양정보 미공개"],
      en:["Chicken broth with ginseng aroma", "Rice added to the dough for a chewier noodle", "Big garlic, scallion and bok choy pieces", "₩1,600 at CU (15 Dec 2026); bag nutrition unpublished"]},
    reviews:[
      {u:"보양식러버", s:5, sp:1, t:{ko:"일본에서 사발면으로 먹어보고 반했는데 봉지로 나온다니 기다렸어요.",en:"I fell for the cup version in Japan — I have been waiting for the bag."}},
      {u:"국물파", s:4, sp:1, t:{ko:"닭 육수라서 맵지 않고 부드러워요. 인삼 향은 은은한 정도예요.",en:"Chicken broth, so no heat and very soft; the ginseng is gentle."}},
      {u:"면치기장인", s:4, sp:1, t:{ko:"쌀이 들어간 면이 일반 라면보다 부드러워요. 건더기가 크다고 해서 기대돼요.",en:"The rice noodle is softer than usual, and I am curious about the big toppings."}}]
  },
  {
    id:"paldo-zero-bibim", name:{ko:"팔도비빔면 제로슈거",en:"Paldo Bibimmyeon Zero Sugar"}, brand:{ko:"팔도",en:"Paldo"},
    cat:"mix", formats:["bag"],
    posterUrl:"images/paldo-zerobibim.jpg",
    posterFrom:"팔도 공식 홈페이지", tone:"#1F8FC4",
    taste:{heat:3, salt:3, savor:2, nutty:2, sweet:3, body:2, noodle:3, arom:4},
    price:{bag:995, cup:null},
    releasedAt:"2025-03-05",
    desc:{ko:"팔도비빔면의 당류를 0g으로 뺀 버전. 설탕 대신 당알코올(에리스리톨)과 알룰로오스로 단맛을 냈고, 면 중량은 120g으로 오리지널(130g)보다 10g 가볍다. 120g 470kcal·나트륨 1,080mg·당류 0g. 2025년 3월 5일 출시, 이마트 4입 3,980원(봉당 995원).",
          en:"Paldo Bibimmyeon with the sugars taken out. Sweetness comes from erythritol and allulose instead, and the pack is 120 g — 10 g lighter than the original 130 g. 120 g, 470 kcal, 1,080 mg sodium, 0 g sugars. Released 5 March 2025; ₩3,980 for four at Emart (₩995 each)."},
    points:{
      ko:["당류 0g, 알룰로오스·에리스리톨로 단맛", "오리지널보다 10g 가벼운 120g", "120g 470kcal·나트륨 1,080mg"],
      en:["0 g sugars, sweetened with allulose and erythritol", "120 g — 10 g lighter than the original", "120 g, 470 kcal, 1,080 mg sodium"]},
    reviews:[
      {u:"다이어트중", s:4, sp:3, t:{ko:"당이 없는데도 새콤달콤한 맛은 살아 있어요. 면이 조금 가벼워요.",en:"No sugar but the sweet-sour hit is still there; the noodle is a bit lighter."}},
      {u:"비빔면덕후", s:3, sp:3, t:{ko:"오리지널보다 단맛이 인공적인 느낌이에요. 나트륨은 비슷해요.",en:"The sweetness tastes more artificial than the original; sodium is about the same."}},
      {u:"여름라면", s:4, sp:3, t:{ko:"설탕 빠진 맛이 어색하지 않아요. 4입 가격이면 자주 살 것 같아요.",en:"The missing sugar is not awkward at all — at that four-pack price I would buy it often."}}]
  },
  {
    id:"paldo-volcano-carbonara", name:{ko:"볼케이노 까르보나라",en:"Volcano Carbonara"}, brand:{ko:"팔도",en:"Paldo"},
    cat:"stir", formats:["bag"],
    posterUrl:"images/paldo-volcano.jpg",
    posterFrom:"팔도 공식 홈페이지", tone:"#D9679B",
    taste:{heat:4, salt:3, savor:4, nutty:3, sweet:3, body:5, noodle:4, arom:3},
    price:{bag:1600, cup:null},
    releasedAt:"2025-01-08",
    desc:{ko:"2019년 국내에서 단종하고 수출용으로만 팔던 볼케이노에 크림소스를 더해 다시 국내에 낸 볶음면. 볶음양파·마늘로 감칠맛을 올리고 숯불그릴향과 간장치킨 풍미를 입혔다. 130g 530kcal·나트륨 1,330mg. 2025년 1월 8일 출시, 개당 1,600원.",
          en:"Volcano, discontinued in Korea in 2019 and sold only for export, came back with a cream sauce. Grilled onion and garlic lift the savouriness, with a charcoal-grill and soy-chicken edge. 130 g, 530 kcal, 1,330 mg sodium. Released 8 January 2025 at ₩1,600 a pack."},
    points:{
      ko:["크림소스로 눌러 낸 매운맛", "볶음양파·마늘의 감칠맛과 숯불향", "130g 530kcal·나트륨 1,330mg"],
      en:["Cream sauce under the heat", "Grilled onion and garlic with a charcoal edge", "130 g, 530 kcal, 1,330 mg sodium"]},
    reviews:[
      {u:"매운맛연구소", s:4, sp:4, t:{ko:"까르보불닭보다 매운맛이 둥글고 크림이 진해요.",en:"The heat is rounder than Carbonara Buldak and the cream is thicker."}},
      {u:"크림러버", s:5, sp:3, t:{ko:"볶음양파 향이 진해서 파스타 같아요. 소스 양이 넉넉해요.",en:"The grilled onion makes it taste like pasta, and there is plenty of sauce."}},
      {u:"면치기장인", s:3, sp:4, t:{ko:"맛은 좋은데 기름이 좀 도는 편이에요.",en:"Good flavour, but it can feel a little oily."}}]
  },
  {
    id:"paldo-jjajang-wang", name:{ko:"짜장 왕뚜껑",en:"Jjajang Wangttukkeong"}, brand:{ko:"팔도",en:"Paldo"},
    cat:"jjajang", formats:["cup"],
    posterUrl:"images/paldo-jjajang-wang.jpg",
    posterFrom:"팔도 공식 홈페이지", tone:"#5A3A22",
    taste:{heat:1, salt:4, savor:3, nutty:4, sweet:3, body:4, noodle:3, arom:2},
    price:{bag:null, cup:1320},
    desc:{ko:"왕뚜껑의 짜장 버전. 뚜껑에 덜어 먹는 넓은 용기 그대로 춘장 베이스 소스에 감자·양파 건더기를 넣었다. 105g 485kcal·나트륨 1,010mg으로, 같은 왕뚜껑 국물면(110g)보다 나트륨이 낮다. 온라인 단품 확인가 1,320원.",
          en:"The jjajang version of Wangttukkeong, in the same wide lid-as-bowl cup. A chunjang-based sauce with potato and onion bits: 105 g, 485 kcal, 1,010 mg sodium — less sodium than the soup version (110 g). Around ₩1,320 for a single cup online."},
    points:{
      ko:["춘장 베이스에 감자·양파 건더기", "국물 왕뚜껑보다 낮은 나트륨(1,010mg)", "105g 485kcal"],
      en:["Chunjang sauce with potato and onion", "Lower sodium than the soup version (1,010 mg)", "105 g, 485 kcal"]},
    reviews:[
      {u:"짜장성애자", s:4, sp:1, t:{ko:"뚜껑에 덜어 먹으니 짜장이 골고루 비벼져요. 감자 건더기가 좋아요.",en:"The lid-as-bowl makes it easy to mix evenly; the potato bits are a plus."}},
      {u:"컵라면러", s:3, sp:1, t:{ko:"짜장치고는 짭짤한 편이에요. 물 조절이 중요해요.",en:"On the salty side for jjajang — watch the water."}},
      {u:"자취요리사", s:4, sp:1, t:{ko:"계란 노른자 올리면 훨씬 부드러워져요.",en:"An egg yolk on top makes it much softer."}}]
  },
  {
    id:"paldo-jjamppong-wang", name:{ko:"짬뽕 왕뚜껑",en:"Jjamppong Wangttukkeong"}, brand:{ko:"팔도",en:"Paldo"},
    cat:"soup", formats:["cup"],
    posterUrl:"images/paldo-jjamppong-wang.jpg",
    posterFrom:"팔도 공식 홈페이지", tone:"#8E1B12",
    taste:{heat:3, salt:4, savor:4, nutty:2, sweet:2, body:4, noodle:3, arom:4},
    price:{bag:null, cup:1280},
    desc:{ko:"왕뚜껑의 짬뽕 버전. 화끈한 불맛을 낸 짬뽕 국물에 해물 건더기를 넣었고, 넓은 용기와 뚜껑에 덜어 먹는 구조는 그대로다. 110g 495kcal·나트륨 1,770mg. 롯데마트·컬리 단품 1,280원.",
          en:"The jjamppong version of Wangttukkeong: a chili-forward, fire-kissed seafood broth with dried seafood bits, in the same wide lid-as-bowl cup. 110 g, 495 kcal, 1,770 mg sodium. ₩1,280 a cup at Lotte Mart and Kurly."},
    points:{
      ko:["화끈한 불맛 짬뽕 국물", "뚜껑에 덜어 먹는 넓은 용기", "110g 495kcal·나트륨 1,770mg"],
      en:["Fire-kissed jjamppong broth", "The wide lid-as-bowl cup", "110 g, 495 kcal, 1,770 mg sodium"]},
    reviews:[
      {u:"해물러버", s:4, sp:3, t:{ko:"국물이 얼큰하고 해물 맛이 진해요. 왕뚜껑이라 양도 많아요.",en:"The broth is hot and deeply seafood; the big cup makes it filling."}},
      {u:"매운맛연구소", s:3, sp:3, t:{ko:"맵기는 중간이에요. 불맛은 생각보다 은은해요.",en:"Medium heat; the fire note is subtler than I expected."}},
      {u:"컵라면러", s:4, sp:3, t:{ko:"1,280원이면 가성비 좋아요. 면이 넓어서 국물이 잘 붙어요.",en:"Good value at ₩1,280; the wide noodle holds the broth well."}}]
  },
  {
    id:"paldo-daewang", name:{ko:"대왕뚜껑",en:"Daewang Ttukkeong"}, brand:{ko:"팔도",en:"Paldo"},
    cat:"soup", formats:["cup"],
    posterUrl:"images/paldo-daewang.jpg",
    posterFrom:"팔도 공식 홈페이지", tone:"#C81E1E",
    taste:{heat:2, salt:4, savor:4, nutty:2, sweet:2, body:4, noodle:3, arom:3},
    price:{bag:null, cup:11980},
    desc:{ko:"왕뚜껑을 4인분으로 키운 캠핑용 대용량 용기면. 냄비 없이 용기째 끓여 먹고, 볶음김치가 들어 있다. 488g 1,935kcal·나트륨 8,370mg. 정가 11,980원으로 1인분이 약 3,000원이지만 마트 할인가로 더 싸게 팔린다.",
          en:"Wangttukkeong scaled up to four servings for camping. You boil it in its own container, no pot needed, and it comes with stir-fried kimchi. 488 g, 1,935 kcal, 8,370 mg sodium. List price ₩11,980 — about ₩3,000 a serving — though it sells cheaper on supermarket discounts."},
    points:{
      ko:["4인분 488g 대용량", "냄비 없이 용기째 끓이는 캠핑용", "볶음김치가 들어 있다"],
      en:["Four servings, 488 g", "Boil it in the container — no pot", "Stir-fried kimchi included"]},
    reviews:[
      {u:"캠핑요리사", s:5, sp:2, t:{ko:"캠핑에서 4명이 먹기 딱 좋아요. 용기째 끓이니 설거지가 없어요.",en:"Perfect for four at a campsite — no pot means no washing up."}},
      {u:"가성비헌터", s:3, sp:2, t:{ko:"맛은 왕뚜껑 그대로인데 정가가 세요. 할인할 때 사세요.",en:"Tastes exactly like Wangttukkeong, but the list price is steep — buy it on sale."}},
      {u:"국물파", s:4, sp:2, t:{ko:"볶음김치가 국물에 풀리면 맛이 확 좋아져요.",en:"Once the stir-fried kimchi melts in, the broth lifts."}}]
  },
  {
    id:"ottogi-wow-gogi", name:{ko:"WOW 고기열라면",en:"WOW Gogi Yeol Ramyun"}, brand:{ko:"오뚜기",en:"Ottogi"},
    cat:"soup", formats:["cup"],
    posterUrl:"images/ottogi-wow-gogi.jpg",
    posterFrom:"오뚜기 제품컷(이마트 에브리데이)", tone:"#D9271F",
    taste:{heat:4, salt:4, savor:4, nutty:2, sweet:2, body:4, noodle:3, arom:4},
    price:{bag:null, cup:1900},
    releasedAt:"2025-06-17",
    desc:{ko:"오뚜기의 새 컵면 브랜드 WOW의 첫 제품. 열라면에 소고기큐브·계란스크램블·청양고추를 넣어 건더기를 키우고 매운맛을 한 단계 올렸다. 80g 355kcal·나트륨 1,600mg. 2025년 6월 17일 출시, 편의점 1,900원.",
          en:"The first cup from Ottogi's WOW line: Yeol Ramyun with beef cubes, scrambled egg and cheongyang chili, more topping and more heat. 80 g, 355 kcal, 1,600 mg sodium. Released 17 June 2025 at ₩1,900 in convenience stores."},
    points:{
      ko:["소고기큐브·계란스크램블·청양고추 건더기", "열라면보다 한 단계 매운맛", "80g 355kcal·나트륨 1,600mg"],
      en:["Beef cubes, scrambled egg and cheongyang chili", "A notch hotter than Yeol Ramyun", "80 g, 355 kcal, 1,600 mg sodium"]},
    reviews:[
      {u:"매운맛연구소", s:4, sp:4, t:{ko:"열라면보다 확실히 맵고 건더기가 많아요. 국물은 깔끔해요.",en:"Definitely hotter than Yeol Ramyun with far more topping; the broth stays clean."}},
      {u:"컵라면러", s:3, sp:4, t:{ko:"소컵인데 1,900원이라 자주 사기는 어려워요.",en:"It is a small cup at ₩1,900, so it is not an everyday buy."}},
      {u:"자취요리사", s:4, sp:4, t:{ko:"계란스크램블이 진짜 들어 있어요. 밥 말아 먹기 좋아요.",en:"The scrambled egg is really there — great with rice."}}]
  },
  {
    id:"cj-ssamjang", name:{ko:"텐트 밖은 유럽 쌈장라면",en:"Tent Outside Europe Ssamjang Ramyun"}, brand:{ko:"CJ ENM",en:"CJ ENM"},
    cat:"soup", formats:["bag"],
    posterUrl:"images/cj-ssamjang.jpg",
    posterFrom:"CJ ENM 제품컷(이마트 에브리데이)", tone:"#B84A24",
    taste:{heat:1, salt:4, savor:4, nutty:3, sweet:3, body:4, noodle:3, arom:2},
    price:{bag:1120, cup:null},
    releasedAt:"2024-11-15",
    desc:{ko:"예능 '텐트 밖은 유럽'에서 화제가 된 쌈장라면을 이마트가 CJ ENM과 함께 단독 상품으로 낸 것. CJ제일제당 찍장으로 만든 액상스프에 고기와 쌈장을 함께 볶은 듯한 진한 맛을 냈다. 135g, 4입 4,480원(봉당 1,120원). 이마트 오프라인 단독 판매.",
          en:"The ssamjang ramyun that went viral on the show 'Tent Outside Europe', made into an Emart exclusive with CJ ENM. A liquid sauce built on CJ CheilJedang's ssamjang paste gives it the depth of meat fried with bean paste. 135 g; ₩4,480 for four packs (₩1,120 each), sold only in Emart stores."},
    points:{
      ko:["찍장 액상스프의 진한 쌈장 맛", "고기와 쌈장을 볶은 듯한 국물", "이마트 단독 4입 4,480원"],
      en:["A deep ssamjang flavour from the liquid sauce", "Tastes of meat fried with bean paste", "Emart exclusive; ₩4,480 for four"]},
    reviews:[
      {u:"캠핑요리사", s:4, sp:1, t:{ko:"쌈장 향이 진해서 캠핑에서 먹으면 딱이에요. 국물이 밍밍하지 않아요.",en:"The bean-paste aroma is made for camping, and the broth is not thin."}},
      {u:"국물파", s:4, sp:1, t:{ko:"처음엔 낯선데 자꾸 먹게 돼요. 밥 말아 먹으면 좋아요.",en:"Strange at first, then you keep going back; good over rice."}},
      {u:"자취요리사", s:3, sp:1, t:{ko:"이마트에만 있어서 사기 불편해요.",en:"Being Emart-only makes it a hassle to buy."}}]
  },
  {
    id:"gs25-omori-kimchizz", name:{ko:"오모리김치즈볶음면",en:"Omori Kimchi Cheese Bokkeum Myeon"}, brand:{ko:"GS25",en:"GS25"},
    cat:"stir", formats:["cup"],
    posterUrl:"images/gs25-omori.jpg",
    posterFrom:"GS리테일 보도자료 제품컷", tone:"#3B3B3B",
    taste:{heat:4, salt:4, savor:3, nutty:3, sweet:2, body:4, noodle:3, arom:3},
    price:{bag:null, cup:1950},
    releasedAt:"2025-06-27",
    desc:{ko:"GS25 PB 라면 오모리 시리즈의 여덟 번째 스핀오프이자 첫 볶음면. 오모리김치찌개라면에 치즈분말을 더하고 매운맛을 올려 국물 없이 비벼 먹는다. 김치스프에는 오모리 묵은지가 들어간다. 145g 515kcal·나트륨 1,330mg. 2025년 6월 27일 출시, 1,950원.",
          en:"The eighth Omori spin-off and the first stir-fried one: Omori kimchi stew ramyun with a cheese powder and more heat, mixed without broth. The kimchi sauce carries Omori's aged kimchi. 145 g, 515 kcal, 1,330 mg sodium. Released 27 June 2025 at ₩1,950."},
    points:{
      ko:["오모리 시리즈 첫 볶음면", "치즈분말 + 묵은지 김치스프", "145g 515kcal·나트륨 1,330mg"],
      en:["The first stir-fried Omori", "Cheese powder plus aged-kimchi sauce", "145 g, 515 kcal, 1,330 mg sodium"]},
    reviews:[
      {u:"매운맛연구소", s:4, sp:4, t:{ko:"생각보다 매워요. 치즈가 매운맛을 잡아 주는 맛이에요.",en:"Hotter than expected — the cheese reins the heat in."}},
      {u:"편의점러", s:4, sp:4, t:{ko:"김치가 진짜 씹혀요. 볶음면이라 국물 없이 먹기 좋아요.",en:"Real bits of kimchi to chew; a good no-broth bowl."}},
      {u:"가성비헌터", s:3, sp:4, t:{ko:"1,950원이라 자주는 못 사요. 1+1 할 때 사 모으세요.",en:"₩1,950 is not an everyday price — stock up on the 1+1."}}]
  },
  {
    id:"paldo-yangban-miyeok", name:{ko:"팔도&양반 미역국라면",en:"Paldo & Yangban Miyeokguk Ramyun"}, brand:{ko:"팔도",en:"Paldo"},
    cat:"soup", formats:["bag"],
    posterUrl:"images/paldo-yangban-miyeok.jpg",
    posterFrom:"롯데마트몰 제품컷", tone:"#7A8A4A",
    taste:{heat:1, salt:3, savor:4, nutty:2, sweet:1, body:3, noodle:3, arom:2},
    price:{bag:1120, cup:null},
    releasedAt:"2024-11-14",
    desc:{ko:"팔도와 동원 '양반'이 손잡고 롯데마트·롯데슈퍼에서 단독 판매하는 미역국 라면. 국산 건미역 8.2%에 백합과 홍합을 더해 시원한 조개 미역국 국물을 냈고, 홍합볼 후레이크가 들어 있다. 110g 450kcal·나트륨 1,780mg, 4입 4,480원(봉당 1,120원).",
          en:"A miyeokguk ramyun from Paldo and Dongwon's Yangban, sold only at Lotte Mart and Lotte Super. Korean dried seaweed (8.2%) with clam and mussel gives a clean shellfish-seaweed broth, plus mussel-ball flakes. 110 g, 450 kcal, 1,780 mg sodium; ₩4,480 for four packs (₩1,120 each)."},
    points:{
      ko:["국산 건미역 8.2%와 백합·홍합", "홍합볼 후레이크가 씹힌다", "롯데마트·롯데슈퍼 단독"],
      en:["8.2% Korean dried seaweed with clam and mussel", "Mussel-ball flakes to chew", "Lotte Mart and Lotte Super only"]},
    reviews:[
      {u:"해장러", s:5, sp:1, t:{ko:"국물이 진짜 미역국이에요. 매운맛이 없어서 아침에 먹기 좋아요.",en:"The broth really is miyeokguk — no heat, so it works for breakfast."}},
      {u:"국물파", s:4, sp:1, t:{ko:"홍합볼이 씹히는 게 재미있어요. 밥 말아 먹으면 든든해요.",en:"The mussel balls are fun to chew; filling with rice."}},
      {u:"아이엄마", s:4, sp:1, t:{ko:"아이가 잘 먹어요. 다만 나트륨은 높은 편이라 국물은 조금만.",en:"My kid finishes it, though sodium is high so we leave some broth."}}]
  }
,
  {
    id:"segyeong-clam", name:{ko:"시경pick 놀면리얼바지락짬뽕라면",en:"Sigyeong Pick Real Clam Jjamppong"}, brand:{ko:"세븐일레븐",en:"7-Eleven"},
    cat:"soup", formats:["cup"],
    posterUrl:"images/segyeong-clam.jpg",
    posterFrom:"세븐일레븐 보도자료 제품컷", posterFit:"contain", tone:"#C8352A",
    taste:{heat:3, salt:4, savor:5, nutty:2, sweet:2, body:4, noodle:3, arom:3},
    price:{bag:null, cup:3900},
    releasedAt:"2026-11-19",
    desc:{ko:"세븐일레븐이 가수 성시경과 함께 만든 프리미엄 해장라면 '놀면(세상에 없던 놀라운 라면)' 1탄. 껍질째 넣은 바지락 원물 19.6%와 바지락 육수분말 1.2%에 오징어·새우·홍고추·대파를 동결건조한 해물 블록, 목이버섯·양배추·청경채 후레이크를 더했다. 닭 육수로 반죽하고 전분을 일반 유탕면보다 5%포인트 높인 면은 국물이 걸쭉하게 배며, 152g 530kcal·3,900원. 세븐일레븐 단독 판매이고 출시 3주 만에 20만 개가 팔렸다.",
          en:"The first of 7-Eleven's 'Nolmyeon' premium hangover line, made with singer Sung Si-kyung. Whole clams in the shell (19.6%) and clam broth powder (1.2%) sit alongside a freeze-dried seafood block of squid, shrimp, red chili and scallion, plus wood ear, cabbage and bok choy flakes. The noodle is kneaded with chicken broth and carries 5 percentage points more starch than a standard fried noodle, so the soup clings. 152 g, 530 kcal, ₩3,900; 7-Eleven only, 200,000 sold in three weeks."},
    points:{
      ko:["껍질째 넣은 바지락 원물 19.6%","닭 육수 반죽·전분 5%p 높인 걸쭉한 면","152g 530kcal, 세븐일레븐 단독 3,900원"],
      en:["Whole clams in the shell at 19.6%","Chicken-broth dough with 5%p more starch","152 g, 530 kcal, ₩3,900 at 7-Eleven only"]},
    reviews:[
      {u:"해장러", s:5, sp:3, t:{ko:"바지락이 진짜로 씹혀요. 국물이 시원해서 해장에 딱이에요.",en:"You really chew clams; the clean broth is made for a hangover."}},
      {u:"편의점러", s:4, sp:3, t:{ko:"3,900원이지만 값어치는 해요. 면이 불지 않고 국물이 걸쭉해요.",en:"₩3,900, but worth it — the noodle holds and the soup is thick."}},
      {u:"가성비헌터", s:3, sp:3, t:{ko:"맛은 좋은데 컵라면으로는 부담되는 가격이에요.",en:"Good, but that is a lot for a cup."}}]
  },
  {
    id:"segyeong-beef", name:{ko:"시경픽 놀면리얼소고기육개장칼면",en:"Sigyeong Pick Real Beef Yukgaejang Kalguksu"}, brand:{ko:"세븐일레븐",en:"7-Eleven"},
    cat:"soup", formats:["cup"],
    posterUrl:"images/segyeong-beef.jpg",
    posterFrom:"세븐일레븐 보도자료 제품컷", posterFit:"contain", tone:"#6B4A32",
    taste:{heat:3, salt:4, savor:5, nutty:3, sweet:2, body:5, noodle:4, arom:3},
    price:{bag:null, cup:3900},
    releasedAt:"2026-12-16",
    desc:{ko:"놀면 시리즈 2탄으로 2026년 12월 16일 출시하는 소고기 육개장 칼면. 큼직한 소고기와 숙주·대파를 넣은 특대 동결건조 블록에 두툼하고 쫄깃한 칼국수 면을 썼고, 표고버섯·양배추·대파·청경채 등 채소 건더기를 일반 라면의 두 배로 넣었다. 성시경이 원재료 배합과 10여 차례 블라인드 테스트에 참여했다. 가격은 3,900원이다.",
          en:"The second Nolmyeon, out on 16 December 2026: a beef yukgaejang with kalguksu noodles. An extra-large freeze-dried block of beef, bean sprouts and scallion comes with thick, chewy knife-cut noodles and twice the usual vegetable garnish (shiitake, cabbage, scallion, bok choy). Sung Si-kyung took part in the ingredient blend and about ten blind tastings. It sells for ₩3,900."},
    points:{
      ko:["특대 동결건조 블록의 소고기·숙주·대파","두툼한 칼국수 면","채소 건더기 일반 라면의 2배"],
      en:["Extra-large block of beef, sprouts and scallion","Thick kalguksu-style noodles","Twice the usual vegetable garnish"]},
    reviews:[
      {u:"국물파", s:5, sp:3, t:{ko:"육개장 국물이 진해요. 칼국수 면이라 씹는 맛도 좋아요.",en:"Deep yukgaejang broth, and the kalguksu noodle gives a real chew."}},
      {u:"신상헌터", s:4, sp:3, t:{ko:"성시경 1탄이 좋아서 기다렸어요. 소고기가 큼직하게 들어 있어요.",en:"Loved the first one, so I waited for this — big pieces of beef."}},
      {u:"가성비헌터", s:3, sp:3, t:{ko:"가격이 아직 안 나와서 별 반 개는 보류예요.",en:"Price is still unknown, so half a star on hold."}}]
  },
  {
    id:"sevenselect-ibiga", name:{ko:"세븐셀렉트 이비가짬뽕라면",en:"7-Select Ibigan Jjamppong"}, brand:{ko:"세븐일레븐",en:"7-Eleven"},
    cat:"soup", formats:["cup"],
    posterUrl:"images/sevenselect-ibiga.jpg",
    posterFrom:"세븐일레븐 보도자료 제품컷", tone:"#B23A2A",
    taste:{heat:3, salt:4, savor:4, nutty:2, sweet:2, body:4, noodle:3, arom:3},
    price:{bag:null, cup:2100},
    releasedAt:"2026-01-07",
    desc:{ko:"숙면이던 세븐셀렉트 이비가짬뽕을 오뚜기와 손잡고 유탕면으로 다시 만든 리뉴얼판. 짬뽕 전문점 이비가짬뽕의 비법 소스에 굴 원물을 건조해 넣고 양배추·홍당근·목이버섯을 큼직하게 담았다. 전자레인지 조리가 되고 마지막에 유성스프를 더하면 철판 불맛이 살아난다. 기존 제품보다 가격을 약 40% 낮춘 2,100원(2026년 10월 매장가 2,300원). 출시 2주 만에 15만 개가 팔려 세븐일레븐 컵라면 매출 1위에 올랐다.",
          en:"The soft-noodle 7-Select Ibigan jjamppong rebuilt with Ottogi as a fried noodle. Ibigan's signature sauce gets dried whole oysters, with big pieces of cabbage, carrot and wood ear. It works in a microwave, and an oil sachet added at the end brings the iron-plate char. Roughly 40% cheaper than the old version at ₩2,100 (₩2,300 in stores by October 2026); 150,000 sold in two weeks and the chain's best-selling cup."},
    points:{
      ko:["짬뽕 전문점 이비가짬뽕의 비법 소스","굴 원물을 건조해 넣은 국물","전자레인지 조리 + 유성스프 불맛"],
      en:["The Ibigan restaurant's signature sauce","Dried whole oysters in the broth","Microwave-ready, with an oily sachet for wok char"]},
    reviews:[
      {u:"짬뽕러버", s:4, sp:3, t:{ko:"불맛이 진짜 나요. 2,100원에 이 정도면 훌륭해요.",en:"Real wok char, and at ₩2,100 that is excellent."}},
      {u:"편의점러", s:4, sp:3, t:{ko:"면이 두꺼워서 국물이 잘 배요. 전자레인지로 돌리면 더 좋아요.",en:"Thick noodle soaks up the soup; even better from the microwave."}},
      {u:"국물파", s:3, sp:3, t:{ko:"맛은 좋은데 짬뽕 특유의 해물 맛은 조금 약해요.",en:"Good, though the seafood punch is a little light."}}]
  },
  {
    id:"seven-ulleung", name:{ko:"울릉도얼큰해장국라면",en:"Ulleungdo Spicy Hangover Soup Ramyun"}, brand:{ko:"세븐일레븐",en:"7-Eleven"},
    cat:"soup", formats:["cup"],
    posterUrl:"images/seven-ulleung.jpg",
    posterFrom:"세븐일레븐 보도자료 제품컷", posterFit:"contain", tone:"#2A4A6B",
    taste:{heat:3, salt:4, savor:4, nutty:2, sweet:1, body:4, noodle:3, arom:3},
    price:{bag:null, cup:2200},
    releasedAt:"2026-06-02",
    desc:{ko:"세븐일레븐이 하림과 함께 울릉도 향토음식인 엉겅퀴 해장국을 컵라면으로 만든 제품. 울릉도산 섬엉겅퀴를 7% 넣은 분말스프에 청경채·대파 건더기를 더해 구수하고 시원한 국물을 냈고, 후첨스프를 따로 넣어 매운맛을 입맛대로 조절한다. 102g 445kcal·2,200원. 2026년 3월 세븐일레븐 상품전시회 신상품 시식평가에서 올해 출시 예정 라면 1위를 차지했다.",
          en:"7-Eleven and Harim turned Ulleungdo's thistle hangover soup into a cup. A powder with 7% Ulleungdo sea thistle plus bok choy and scallion gives a savoury, clean broth, and a separate sachet lets you dial the heat. 102 g, 445 kcal, ₩2,200; it topped the chain's March 2026 tasting of upcoming noodles."},
    points:{
      ko:["울릉도산 섬엉겅퀴 7%","청경채·대파 건더기의 시원한 해장국 국물","후첨스프로 맵기 조절, 102g 445kcal"],
      en:["7% Ulleungdo sea thistle","Clean hangover-soup broth with bok choy and scallion","Heat sachet on the side; 102 g, 445 kcal"]},
    reviews:[
      {u:"해장러", s:5, sp:3, t:{ko:"국물이 진짜 해장국이에요. 매운맛을 조절할 수 있어서 좋아요.",en:"Tastes like the real thing, and I can set the heat myself."}},
      {u:"로코노미팬", s:4, sp:3, t:{ko:"울릉도 특산물이 이렇게 들어간 게 신기해요. 102g이라 양은 적어요.",en:"Fun to taste a local specialty, though 102 g is a small bowl."}},
      {u:"국물파", s:4, sp:3, t:{ko:"된장 같은 구수함이 있어요. 술 마신 다음 날 생각나는 맛.",en:"There is a doenjang-like depth — the morning-after bowl."}}]
  },
  {
    id:"cu-cheatkey-cream", name:{ko:"CU 치트키 리얼 크림 불닭맛",en:"CU Cheat Key Real Cream Buldak"}, brand:{ko:"CU",en:"CU"},
    cat:"stir", formats:["cup"],
    posterUrl:"images/cu-cheatkey-cream.jpg",
    posterFrom:"CU 보도자료 제품컷", tone:"#E86A9A",
    taste:{heat:3, salt:3, savor:3, nutty:4, sweet:4, body:4, noodle:3, arom:2},
    price:{bag:null, cup:2200},
    releasedAt:"2026-06-01",
    desc:{ko:"CU가 내놓은 차별화 라면 브랜드 '치트키' 1호. 멸균우유 한 팩이 컵에 그대로 들어 있어, 우유를 다 붓고 물을 표시선까지 채운 뒤 전자레인지에 돌린 다음 액상소스와 후첨분말을 비벼 먹는다. 1급A 원유 100% 우유라 크림 맛이 앞서고 불닭의 매운맛은 은은하게 뒤따른다. 195g 505kcal·2,200원. 치트키 시리즈는 출시 3주 만에 20만 개가 팔렸다.",
          en:"The launch product of CU's Cheat Key line, with a pack of sterilised milk sealed in the cup. Pour in the milk, top up to the line with water, microwave, then stir in the liquid sauce and finishing powder. The cream leads and the buldak heat trails behind. 195 g, 505 kcal, ₩2,200; the Cheat Key line sold 200,000 in three weeks."},
    points:{
      ko:["멸균우유 한 팩이 동봉된 컵라면","우유+물 넣고 전자레인지 조리","195g 505kcal, 크림이 앞서는 순한 불닭"],
      en:["A whole milk pack inside the cup","Microwave with milk and water","195 g, 505 kcal — cream first, mild buldak after"]},
    reviews:[
      {u:"맵찔이", s:5, sp:3, t:{ko:"매운 걸 잘 못 먹는데 이건 끝까지 먹었어요. 우유 덕분에 부드러워요.",en:"I am bad with spice and finished it — the milk smooths everything."}},
      {u:"크림덕후", s:5, sp:3, t:{ko:"크림이 진짜 진해요. 면이 꾸덕해지는 게 좋아요.",en:"Seriously creamy, and the noodles go thick and glossy."}},
      {u:"매운맛연구소", s:3, sp:3, t:{ko:"불닭 이름을 기대하면 순해요. 크림면으로 먹으면 좋아요.",en:"Mild for the name; judge it as a cream noodle."}}]
  },
  {
    id:"cu-cheatkey-saewutang", name:{ko:"CU 치트키 진한 새우탕면",en:"CU Cheat Key Rich Shrimp Soup Noodle"}, brand:{ko:"CU",en:"CU"},
    cat:"soup", formats:["cup"],
    posterUrl:"images/cu-cheatkey-saewutang.jpg",
    posterFrom:"CU 보도자료 제품컷", posterFit:"contain", tone:"#E0A21A",
    taste:{heat:3, salt:4, savor:5, nutty:2, sweet:2, body:4, noodle:2, arom:3},
    price:{bag:null, cup:2100},
    releasedAt:"2026-07-08",
    desc:{ko:"치트키 2호. 국산 건새우와 다시마를 넉넉히 넣고 후첨 새우분말을 따로 동봉해 감칠맛을 끌어올린 국물 라면. 320ml 물을 부어 4분간 익히거나 전자레인지에 2분 30초 돌리면 되고, 마지막에 후첨분말을 넣어야 새우 향이 살아난다. 쌀가루를 넣은 면은 부드럽게 끊기는 편. 100g 435kcal·나트륨 1,610mg·2,100원.",
          en:"Cheat Key number two: a soup noodle loaded with Korean dried shrimp and kelp, with a separate shrimp powder to finish. Add 320 ml of water and wait four minutes, or microwave for 2 min 30 s, then stir in the finishing powder for the shrimp aroma. Rice flour in the noodle makes it soft rather than springy. 100 g, 435 kcal, 1,610 mg sodium, ₩2,100."},
    points:{
      ko:["국산 건새우·다시마를 넉넉히","후첨 새우분말로 감칠맛 마무리","100g 435kcal·나트륨 1,610mg"],
      en:["Plenty of Korean dried shrimp and kelp","Finishing shrimp powder","100 g, 435 kcal, 1,610 mg sodium"]},
    reviews:[
      {u:"해장러", s:5, sp:3, t:{ko:"새우 향이 진해서 놀랐어요. 국물이 시원해요.",en:"The shrimp aroma surprised me; the broth is clean."}},
      {u:"면치기장인", s:3, sp:3, t:{ko:"국물은 좋은데 면이 너무 부드러워요.",en:"Great soup, but the noodle is too soft."}},
      {u:"편의점러", s:4, sp:3, t:{ko:"전자레인지로 돌리면 더 진해요. 후첨분말 꼭 넣으세요.",en:"Microwaving makes it richer — do not skip the finishing powder."}}]
  },
  {
    id:"emart24-im-e-saewoo", name:{ko:"아임e 진한 돈사골 새우라면",en:"I'm e Rich Pork Bone Shrimp Ramyun"}, brand:{ko:"이마트24",en:"Emart24"},
    cat:"soup", formats:["cup"],
    posterUrl:"images/emart24-im-e-saewoo.jpg",
    posterFrom:"이마트24 보도자료 제품컷", tone:"#4E6B4A",
    taste:{heat:3, salt:4, savor:5, nutty:3, sweet:2, body:5, noodle:3, arom:3},
    price:{bag:null, cup:2000},
    releasedAt:"2023-09-25",
    desc:{ko:"이마트24의 프리미엄 PB 컵라면. 된장과 진한 돈사골 육수를 베이스로 새우·홍합 등 해산물을 더했고, 돈사골 0.4%·새우 3.2%·된장 4.4%가 들어간다. 라면스프 3종에 30가지가 넘는 원물을 써서 국물이 묵직하고, 동결건조 새우·홍합볼·유부튀김·대파가 건더기로 들어간다. 105g 465kcal·나트륨 1,760mg·2,000원, 팔도 제조.",
          en:"Emart24's premium private-label cup. Doenjang and a heavy pork-bone broth carry shrimp and mussel, with pork bone at 0.4%, shrimp 3.2% and doenjang 4.4%. More than 30 ingredients go into three soup sachets for a weighty broth, with freeze-dried shrimp, mussel balls, fried tofu and scallion as garnish. 105 g, 465 kcal, 1,760 mg sodium, ₩2,000, made by Paldo."},
    points:{
      ko:["된장+돈사골 베이스의 묵직한 국물","새우·홍합볼·유부튀김 건더기","스프 3종에 30가지 원물, 105g 465kcal"],
      en:["Doenjang and pork-bone base with real weight","Shrimp, mussel balls and fried tofu","Three sachets, 30+ ingredients; 105 g, 465 kcal"]},
    reviews:[
      {u:"국물파", s:5, sp:3, t:{ko:"국물이 진짜 라멘집 같아요. 된장 맛이 은은하게 받쳐 줘요.",en:"The broth is like a ramen shop, with doenjang underneath."}},
      {u:"편의점러", s:4, sp:3, t:{ko:"2,000원이 아깝지 않아요. 새우가 씹혀요.",en:"Worth the ₩2,000; you can chew the shrimp."}},
      {u:"해장러", s:4, sp:3, t:{ko:"짭짤해서 해장에 좋아요. 국물은 조금만 남기세요.",en:"Salty enough for a hangover; leave a little broth."}}]
  },
  {
    id:"baek-ramyeon", name:{ko:"빽라면",en:"Baek Ramyun"}, brand:{ko:"더본코리아",en:"TheBorn Korea"},
    cat:"soup", formats:["bag"],
    posterUrl:"images/baek-ramyeon.jpg",
    posterFrom:"이마트 보도자료 제품컷", posterFit:"contain", tone:"#D8232A",
    taste:{heat:3, salt:4, savor:4, nutty:3, sweet:2, body:4, noodle:3, arom:3},
    price:{bag:995, cup:null},
    releasedAt:"2023-01-12",
    desc:{ko:"백종원 더본코리아 대표가 이마트와 1년 넘게 개발해 2023년 1월 내놓은 봉지라면. 소고기 베이스에 치킨스톡을 더한 특제 육수로 칼칼하고 진한 감칠맛을 냈고, 계란 후레이크를 듬뿍 넣어 매콤한 국물에 고소함을 더했다. 미역·대파 후레이크도 들어가며, 감자전분과 녹차풍미액을 넣은 면은 잘 불지 않는다. 115g 4입 3,980원(봉당 995원), 이마트 오프라인과 더본마켓 단독.",
          en:"The bag noodle Baek Jong-won's TheBorn Korea spent over a year developing with Emart, launched January 2023. A beef base with chicken stock gives a sharp, deep savour; plenty of egg flakes soften the heat, with seaweed and scallion too. Potato starch and a green-tea flavouring in the noodle keep it from going soft. 115 g, ₩3,980 for four (₩995 each), Emart stores and TheBorn Market only."},
    points:{
      ko:["소고기+치킨스톡 특제 육수","계란 후레이크 듬뿍","115g 4입 3,980원, 이마트·더본마켓 단독"],
      en:["Beef and chicken-stock blend","Generous egg flakes","115 g; ₩3,980 for four, Emart and TheBorn Market only"]},
    reviews:[
      {u:"추억의맛", s:4, sp:3, t:{ko:"계란 후레이크가 진짜 많아요. 국물이 칼칼하고 깔끔해요.",en:"Egg flakes everywhere, and the broth is sharp but clean."}},
      {u:"면치기장인", s:4, sp:3, t:{ko:"면이 오래 끓여도 안 불어요. 4입 3,980원도 합리적이에요.",en:"The noodle survives a long boil, and the price is fair."}},
      {u:"매운맛연구소", s:3, sp:3, t:{ko:"신라면보다 맵다는 말만큼은 아니에요. 무난한 기본 라면.",en:"Not hotter than Shin, whatever they say — a solid everyday bowl."}}]
  },
  {
    id:"baek-gogijjamppong", name:{ko:"백종원의 고기짬뽕",en:"Baek Jong-won's Gogi Jjamppong"}, brand:{ko:"더본코리아",en:"TheBorn Korea"},
    cat:"soup", formats:["cup"],
    posterUrl:"images/baek-gogijjamppong.jpg",
    posterFrom:"에누리 판매처 제품컷", posterFit:"contain", tone:"#3B2B2B",
    taste:{heat:4, salt:4, savor:4, nutty:2, sweet:2, body:4, noodle:4, arom:4},
    price:{bag:null, cup:1900},
    releasedAt:"2023-01-11",
    desc:{ko:"CU가 백종원 더본코리아와 1년을 개발해 2023년 1월 단독 출시한 컵라면. 사골추출물 8.8%를 베이스로 한 진한 육수에 중화풍 철판 향미유를 더해 불향을 냈고, 동결건조 소고기와 오징어 후레이크·양배추·대파를 넣었다. 감자전분을 더한 면은 꼬들꼬들하다. 105g 435kcal·나트륨 1,790mg·1,900원, 팔도 제조.",
          en:"A CU exclusive from January 2023, developed over a year with Baek Jong-won's TheBorn Korea. A deep broth built on 8.8% beef-bone extract gets a wok-oil aroma for that Chinese-kitchen char, with freeze-dried beef, squid flakes, cabbage and scallion; potato starch keeps the noodle firm. 105 g, 435 kcal, 1,790 mg sodium, ₩1,900, made by Paldo."},
    points:{
      ko:["사골추출물 8.8% 베이스","철판 향미유의 중화풍 불향","105g 435kcal·나트륨 1,790mg"],
      en:["8.8% beef-bone extract base","Wok-oil char the Chinese way","105 g, 435 kcal, 1,790 mg sodium"]},
    reviews:[
      {u:"짬뽕러버", s:5, sp:4, t:{ko:"불향이 컵라면에서 이렇게 날 줄 몰랐어요. 국물이 진해요.",en:"Did not expect wok char from a cup — the broth is deep."}},
      {u:"매운맛연구소", s:4, sp:4, t:{ko:"칼칼한 편이에요. 1,900원 값은 해요.",en:"Properly spicy, and worth ₩1,900."}},
      {u:"해장러", s:4, sp:4, t:{ko:"국물이 짜서 밥 말아 먹기 좋아요.",en:"Salty broth that begs for rice."}}]
  },
  {
    id:"paldo-winter-bibim", name:{ko:"팔도비빔면 윈터에디션",en:"Paldo Bibimmyeon Winter Edition"}, brand:{ko:"팔도",en:"Paldo"},
    cat:"mix", formats:["bag"],
    posterUrl:"images/paldo-winter-bibim.jpg",
    posterFrom:"판매처 제품컷", posterFit:"contain", tone:"#2C3E8C",
    taste:{heat:3, salt:3, savor:3, nutty:3, sweet:4, body:2, noodle:3, arom:2},
    price:{bag:1344, cup:null},
    releasedAt:"2026-11-19",
    desc:{ko:"팔도비빔면의 여덟 번째 겨울 한정판. 2018년부터 해마다 별첨 구성을 바꿔 내놓는데, 2026년에는 계란탕 분말스프를 넣어 종이컵 한 컵의 따뜻한 물에 풀면 감칠맛 나는 계란탕이 된다. 눈꽃과 겨울 소품을 넣은 패키지. 300만 개 한정, 135g 540kcal·나트륨 1,720mg, 5입 6,720원(봉당 1,344원).",
          en:"Paldo bibimmyeon's eighth winter edition, which changes its extra every year since 2018. This time a powdered egg-soup sachet dissolves in one paper cup of hot water for a warm, savoury soup alongside the cold noodles. Snowflake packaging, three million packs only. 135 g, 540 kcal, 1,720 mg sodium; ₩6,720 for five (₩1,344 each)."},
    points:{
      ko:["계란탕 분말스프 별첨","종이컵 한 컵 물이면 완성되는 계란탕","300만 개 한정, 135g 540kcal"],
      en:["A powdered egg-soup sachet inside","One cup of hot water makes the soup","Three million packs; 135 g, 540 kcal"]},
    reviews:[
      {u:"비빔면덕후", s:5, sp:3, t:{ko:"겨울에 비빔면 먹을 이유를 만들어 줬어요. 계란탕이 의외로 진해요.",en:"A reason to eat bibimmyeon in winter; the egg soup is deeper than expected."}},
      {u:"겨울라면", s:4, sp:3, t:{ko:"매콤한 면 먹다가 따뜻한 국물로 입 헹구는 맛이 좋아요.",en:"Nice to rinse the spicy noodles with something warm."}},
      {u:"가성비헌터", s:4, sp:3, t:{ko:"한정판이라 비싼 편이에요. 그래도 한 번은 사게 돼요.",en:"Limited editions cost more, but you buy one anyway."}}]
  },
  {
    id:"gs25-omori-kimchi", name:{ko:"오모리 김치찌개라면",en:"Omori Kimchi Jjigae Ramyun"}, brand:{ko:"GS25",en:"GS25"},
    cat:"soup", formats:["cup"],
    posterUrl:"images/gs25-omori-kimchi.jpg",
    posterFrom:"판매처 제품컷", posterFit:"contain", tone:"#C03A2B",
    taste:{heat:3, salt:5, savor:3, nutty:4, sweet:2, body:4, noodle:2, arom:3},
    price:{bag:null, cup:1850},
    releasedAt:"2014-12-24",
    desc:{ko:"GS25가 서울 송파의 40년 김치찌개 맛집 '오모리찌개'와 1년을 개발해 2014년 12월 내놓은 PB 컵라면. 숙성김치와 양념을 레토르트 포장한 묵은지 스프를 따로 넣어(김치스프 중 김치 77%, 오모리 묵은지 7%) 동결건조 김치로는 낼 수 없는 깊은 맛을 냈다. 마늘 향이 강하고 돈지를 써 국물이 걸쭉하며, 150g 490kcal·나트륨 1,870mg·1,850원. 오모리 시리즈 누적 판매 1억 개를 넘겼고 팔도가 생산한다.",
          en:"The GS25 private-label cup developed over a year with Omori Jjigae, a 40-year kimchi-jjigae restaurant in Songpa, Seoul, and launched in December 2014. A retort-packed aged-kimchi sauce (77% kimchi in the sauce, 7% Omori's own aged kimchi) gives depth freeze-dried kimchi cannot. Strong garlic, pork fat for body. 150 g, 490 kcal, 1,870 mg sodium, ₩1,850; the Omori line has passed 100 million units, made by Paldo."},
    points:{
      ko:["레토르트 묵은지 스프(김치 77%)","마늘 향·돈지의 걸쭉한 국물","150g 490kcal, 2014년 출시 스테디셀러"],
      en:["Retort aged-kimchi sauce, 77% kimchi","Garlicky, pork-fat body","150 g, 490 kcal, a steady seller since 2014"]},
    reviews:[
      {u:"김치덕후", s:5, sp:3, t:{ko:"묵은지 맛이 진짜 나요. 편의점 라면 중에 제일 자주 사요.",en:"Real aged-kimchi depth — my most-bought convenience cup."}},
      {u:"해장러", s:4, sp:3, t:{ko:"짭짤하고 얼큰해요. 국물은 남기는 게 좋아요.",en:"Salty and hot; better to leave some broth."}},
      {u:"국물파", s:4, sp:3, t:{ko:"마늘 향이 강해서 호불호가 갈릴 수 있어요. 저는 좋아요.",en:"The garlic is strong — divisive, but I love it."}}]
  },
  {
    id:"nongshim-bokkeum-neoguri", name:{ko:"볶음너구리",en:"Bokkeum Neoguri (Stir-fried)"}, brand:{ko:"농심",en:"Nongshim"},
    cat:"stir", formats:["bag"],
    posterUrl:"images/bokkeum-neoguri.jpg",
    posterFrom:"농심몰 제품컷", posterFit:"contain", tone:"#C0242B",
    taste:{heat:3, salt:4, savor:4, nutty:3, sweet:3, body:4, noodle:5, arom:3},
    price:{bag:1325, cup:null},
    releasedAt:"2026-10-27",
    desc:{ko:"2017년 나왔다가 2024년 단종된 볶음너구리가 2026년 10월 27일 한정 수량으로 돌아왔다. 너구리 특유의 굵고 쫄깃한 면에 홍합·오징어 해물 풍미와 매콤한 볶음 소스를 더했고, 재출시판은 해물 풍미와 매운맛을 더 강하게 다듬었다. 물 600ml에 면과 후레이크를 5분 끓인 뒤 물을 5큰술만 남기고 스프와 조미유를 넣어 30초 볶는다. 130g 580kcal·나트륨 1,360mg, 4입 5,300원(봉당 1,325원). 150만 봉이 한 달 만에 소진될 것으로 예상되자 농심이 2027년부터 연중 판매로 전환했다.",
          en:"Bokkeum Neoguri, launched in 2017 and discontinued in 2024, came back on 27 October 2026 in a limited run. Neoguri's thick, chewy noodle gets a clam-and-squid seafood savour and a spicy stir-fry sauce, both pushed harder in this re-release. Boil the noodle and flakes in 600 ml of water for five minutes, leave about five spoons of water, then stir in the sauce and seasoned oil for 30 seconds. 130 g, 580 kcal, 1,360 mg sodium; ₩5,300 for four (₩1,325 each). Nongshim made it a year-round product from 2027 after the 1.5 million packs sold out fast."},
    points:{
      ko:["2017년 출시·2024년 단종 뒤 한정 재출시","홍합·오징어 해물 풍미와 매콤한 볶음 소스","130g 580kcal·나트륨 1,360mg"],
      en:["Back after a 2017 launch and 2024 discontinuation","Clam and squid savour with a spicy stir-fry sauce","130 g, 580 kcal, 1,360 mg sodium"]},
    reviews:[
      {u:"해물러버", s:5, sp:3, t:{ko:"너구리 면발에 해물 향이 진해요. 국물 없이 볶아 먹으니 더 진합니다.",en:"The Neoguri noodle carries real seafood aroma — richer without the broth."}},
      {u:"면치기장인", s:4, sp:3, t:{ko:"물 5큰술만 남기는 게 핵심이에요. 4입 5,300원이면 자주 사게 돼요.",en:"Leaving five spoons of water is the trick; ₩5,300 for four is an easy repeat buy."}},
      {u:"매운맛연구소", s:4, sp:3, t:{ko:"칼칼한 정도는 중간이에요. 불닭보다 훨씬 순합니다.",en:"Medium heat — far gentler than Buldak."}}]
  },
  {
    id:"nongshim-mayo-neoguri", name:{ko:"매콤마요 볶음너구리 큰사발면",en:"Spicy Mayo Bokkeum Neoguri Big Bowl"}, brand:{ko:"농심",en:"Nongshim"},
    cat:"stir", formats:["cup"],
    posterUrl:"images/mayo-neoguri.jpg",
    posterFrom:"세븐일레븐 제품컷", posterFit:"contain", tone:"#E86A9A",
    taste:{heat:3, salt:4, savor:4, nutty:4, sweet:3, body:4, noodle:5, arom:3},
    price:{bag:null, cup:1900},
    releasedAt:"2026-11-25",
    desc:{ko:"볶음너구리 브랜드의 첫 신제품으로 2026년 11월 25일 나온 큰사발면. 훈연한 할라피뇨인 치폴레의 매운맛에 마요네즈의 고소함을 더했고, 너구리 캐릭터 모양 어묵과 오징어·홍합 해물 베이스, 미역이 들어간다. 물을 따로 버리지 않고 전자레인지로 조리해 소스가 자작하게 남는 방식이다. 106g 445kcal·나트륨 1,140mg, 편의점 1,900원(12월 한 달 2+1 행사로 개당 1,267원).",
          en:"The first new product under the Bokkeum Neoguri name, out on 25 November 2026 as a big bowl. Smoked jalapeño chipotle heat meets the savouriness of mayonnaise, with a Neoguri-shaped fishcake, a squid-and-clam seafood base and seaweed. Cook it in the microwave without draining so a little sauce stays behind. 106 g, 445 kcal, 1,140 mg sodium; ₩1,900 at convenience stores (₩1,267 each in the December 2+1 deal)."},
    points:{
      ko:["치폴레 매운맛 + 마요네즈 고소함","너구리 캐릭터 모양 어묵","106g 445kcal·나트륨 1,140mg"],
      en:["Chipotle heat with mayonnaise richness","A Neoguri-shaped fishcake","106 g, 445 kcal, 1,140 mg sodium"]},
    reviews:[
      {u:"마요덕후", s:5, sp:3, t:{ko:"마요가 진짜 들어 있어서 부드러워요. 매운맛은 은근히 올라옵니다.",en:"Real mayo makes it creamy, and the heat builds quietly."}},
      {u:"편의점러", s:4, sp:3, t:{ko:"전자레인지로 돌리면 소스가 자작하게 남아 좋아요. 2+1이라 자주 사요.",en:"Microwaving leaves just enough sauce; the 2+1 makes it a habit."}},
      {u:"매운맛연구소", s:3, sp:3, t:{ko:"치폴레 향이 호불호 갈릴 수 있어요. 저는 마요가 조금 과했어요.",en:"The chipotle is divisive, and the mayo was a little much for me."}}]
  },
  {
    id:"paldo-bibim-blue", name:{ko:"팔도비빔면 더블루",en:"Paldo Bibimmyeon The Blue"}, brand:{ko:"팔도",en:"Paldo"},
    cat:"mix", formats:["bag"],
    posterUrl:"images/bibim-blue.jpg",
    posterFrom:"팔도 공식 홈페이지", posterFit:"contain", tone:"#1D4E9E",
    taste:{heat:3, salt:3, savor:3, nutty:2, sweet:4, body:3, noodle:4, arom:3},
    price:{bag:1360, cup:null},
    releasedAt:"2026-03-06",
    desc:{ko:"팔도비빔면이 2026년 3월 내놓은 신제품. 오리지널보다 두꺼운 중면을 써 씹는 맛을 살렸고, 태양초 순창고추장에 8가지 과채 원물을 배합한 액상스프에 꽈리고추로 깔끔한 매운맛을 더했다. 쪽파·마늘·김 토핑이 별첨돼 향과 고소함을 채운다. 135g 535kcal·나트륨 1,340mg, 4입 5,440원(봉당 1,360원).",
          en:"Paldo Bibimmyeon's March 2026 release. A medium-thick noodle replaces the original thin one for more chew, and the liquid sauce blends sun-dried Sunchang gochujang with eight fruits and vegetables, with a clean kick from green chili. Scallion, garlic and seaweed toppings come separately. 135 g, 535 kcal, 1,340 mg sodium; ₩5,440 for four (₩1,360 each)."},
    points:{
      ko:["오리지널보다 두꺼운 중면","순창고추장 + 8가지 과채 원물","쪽파·마늘·김 토핑 별첨"],
      en:["Medium-thick noodle instead of the thin original","Sunchang gochujang with eight fruits and vegetables","Scallion, garlic and seaweed toppings on the side"]},
    reviews:[
      {u:"비빔면덕후", s:5, sp:3, t:{ko:"면이 두꺼워서 씹는 맛이 확실해요. 토핑까지 넣으면 향이 좋아요.",en:"The thicker noodle really chews, and the toppings lift the aroma."}},
      {u:"여름라면", s:4, sp:3, t:{ko:"꽈리고추 매운맛이 깔끔해요. 오리지널보다 덜 달아요.",en:"Green-chili heat is clean, and it is less sweet than the original."}},
      {u:"가성비헌터", s:3, sp:3, t:{ko:"맛은 좋은데 4입 5,440원은 오리지널보다 비싸요.",en:"Tasty, but ₩5,440 for four costs more than the original."}}]
  },
  {
    id:"harim-yuni-jajang", name:{ko:"더미식 유니자장면",en:"The Misik Yuni Jajangmyeon"}, brand:{ko:"하림",en:"Harim"},
    cat:"jjajang", formats:["bag"],
    posterUrl:"images/yuni-jajang.jpg",
    posterFrom:"이마트 판매처 제품컷", posterFit:"contain", tone:"#7A2B20",
    taste:{heat:1, salt:4, savor:5, nutty:4, sweet:4, body:5, noodle:4, arom:2},
    price:{bag:3990, cup:null},
    releasedAt:"2022-04-22",
    desc:{ko:"하림의 프리미엄 브랜드 더미식이 장인라면에 이어 2022년 4월 내놓은 2인용 자장면. 검정 춘장이 아닌 황갈색 전통춘장만 직화로 볶아 깊은 풍미를 냈고, 굴소스·치킨스톡·돈골육수로 감칠맛을 더했다. 국내산 돼지고기·양파·감자를 곱게 갈아 넣은 유니소스가 60.5%(돼지고기 12%·볶음춘장 6%) 들어가고, 닭육수와 야채육수로 반죽한 중화풍 튀김면을 쓴다. 297g 735kcal·나트륨 1,630mg, 2입 7,980원(1봉 3,990원).",
          en:"The two-serving jajangmyeon Harim's premium The Misik brand launched in April 2022 after its artisan ramyun. Only yellow-brown traditional chunjang is roasted over fire — no black bean paste — with oyster sauce, chicken stock and pork-bone broth for depth. A 'yuni' sauce of finely ground Korean pork, onion and potato makes up 60.5% (pork 12%, roasted chunjang 6%), and the fried Chinese-style noodle is kneaded with chicken and vegetable stock. 297 g, 735 kcal, 1,630 mg sodium; ₩7,980 for two (₩3,990 each)."},
    points:{
      ko:["황갈색 전통춘장만 직화로 볶은 소스","유니소스 60.5%(돼지고기 12%)","닭육수·야채육수 반죽 요자이멘, 297g 735kcal"],
      en:["Only traditional yellow chunjang, roasted over fire","60.5% yuni sauce, 12% Korean pork","Noodle kneaded with chicken and vegetable stock; 297 g, 735 kcal"]},
    reviews:[
      {u:"짜장성애자", s:5, sp:1, t:{ko:"춘장을 직화로 볶아서 향이 다릅니다. 고기가 진짜 씹혀요.",en:"Roasting the chunjang changes the aroma completely, and you can chew the pork."}},
      {u:"자취요리사", s:4, sp:1, t:{ko:"2인분 7,980원이라 비싸지만 맛은 값어치 해요. 소스 데워서 비비면 더 좋아요.",en:"₩7,980 for two is steep, but it delivers; warm the sauce before tossing."}},
      {u:"면치기장인", s:4, sp:1, t:{ko:"면이 꼬불하고 쫄깃해요. 다만 라면이라기보다 즉석 자장면에 가까워요.",en:"Springy, curly noodle — closer to an instant jajangmyeon than a ramyun."}}]
  },
  {
    id:"ottogi-mayo-jjajang", name:{ko:"콕콕콕 마요짜장볶이",en:"Kokkokkok Mayo Jjajang Bokki"}, brand:{ko:"오뚜기",en:"Ottogi"},
    cat:"jjajang", formats:["cup"],
    posterUrl:"images/kokkokkok-mayo-jjajang.jpg",
    posterFrom:"오뚜기몰 제품컷", posterFit:"contain", tone:"#6B4A2A",
    taste:{heat:1, salt:4, savor:4, nutty:5, sweet:4, body:4, noodle:3, arom:2},
    price:{bag:null, cup:1600},
    releasedAt:"2022-03",
    desc:{ko:"진한 짜장에 고소한 마요네즈를 더한 콕콕콕 볶음면. 2004년부터 이어진 콕콕콕 라인에 2022년 3월 합류했고, 폴리스티렌 용기를 전자레인지 조리가 되는 용기로 바꾼 리뉴얼판이다. 물을 버리고 소스를 비벼 먹는 비국물형. 130g 600kcal·나트륨 930mg, 오뚜기몰 1,580원·편의점 1,700원.",
          en:"Ottogi's Kokkokkok stir-fried cup with rich jajang plus savoury mayonnaise. It joined the Kokkokkok line in March 2022, part of a renewal that swapped polystyrene for a microwave-safe cup. Drain the water, then toss with the sauce. 130 g, 600 kcal, 930 mg sodium; ₩1,580 on Ottogi Mall, ₩1,700 in convenience stores."},
    points:{
      ko:["진한 짜장 + 고소한 마요네즈","전자레인지 조리가 되는 용기","130g 600kcal·나트륨 930mg"],
      en:["Rich jajang with savoury mayonnaise","Microwave-safe cup","130 g, 600 kcal, 930 mg sodium"]},
    reviews:[
      {u:"짜장덕후", s:5, sp:1, t:{ko:"마요가 짜장의 짠맛을 잡아 줘요. 고소해서 끝까지 안 물려요.",en:"Mayo reins in the saltiness — savoury to the last bite."}},
      {u:"자취요리사", s:4, sp:1, t:{ko:"전자레인지로 돌리면 3분이면 끝나요. 130g이라 양도 괜찮아요.",en:"Three minutes in the microwave; 130 g is a fair portion."}},
      {u:"매운맛연구소", s:3, sp:1, t:{ko:"매운맛은 없어요. 짜장 좋아하면 무난합니다.",en:"No heat at all — fine if you like jajang."}}]
  },
  {
    id:"ottogi-cheese-bokki", name:{ko:"콕콕콕 치즈볶이",en:"Kokkokkok Cheese Bokki"}, brand:{ko:"오뚜기",en:"Ottogi"},
    cat:"stir", formats:["cup"],
    posterUrl:"images/kokkokkok-cheese.jpg",
    posterFrom:"오뚜기몰 제품컷", posterFit:"contain", tone:"#E0A21A",
    taste:{heat:1, salt:4, savor:4, nutty:4, sweet:3, body:4, noodle:3, arom:1},
    price:{bag:null, cup:1800},
    desc:{ko:"체다치즈 풍미를 앞세운 콕콕콕 볶음면. 스프류 중 치즈가 8.8% 들어가고 매운맛은 거의 없다. 물 460ml에 4분 끓여 물을 버린 뒤 비비거나, 물 230ml로 복작복작 전자레인지 조리한다. 95g 420kcal·나트륨 1,180mg, 오뚜기몰 1,780원·편의점 2,200원.",
          en:"The Kokkokkok stir-fry cup built on cheddar. Cheese makes up 8.8% of the sauce powder and there is essentially no heat. Boil in 460 ml for four minutes and drain before tossing, or use 230 ml and finish it in the microwave. 95 g, 420 kcal, 1,180 mg sodium; ₩1,780 on Ottogi Mall, around ₩2,200 in convenience stores."},
    points:{
      ko:["스프류 중 치즈 8.8%","매운맛 없이 고소함만","95g 420kcal·나트륨 1,180mg"],
      en:["Cheese at 8.8% of the sauce powder","No heat, all savoury","95 g, 420 kcal, 1,180 mg sodium"]},
    reviews:[
      {u:"치즈러버", s:5, sp:1, t:{ko:"치즈 맛이 진짜 진해요. 아이도 잘 먹어요.",en:"Seriously cheesy — my kid finishes it too."}},
      {u:"컵라면러", s:4, sp:1, t:{ko:"95g이라 가볍고, 420kcal라 야식으로 부담이 덜해요.",en:"Light at 95 g and 420 kcal, easy for a late snack."}},
      {u:"매운맛연구소", s:3, sp:1, t:{ko:"치즈만 나서 조금 단조로워요. 후추를 뿌리면 좋아요.",en:"Cheese and nothing else — a little one-note; pepper helps."}}]
  },
  {
    id:"ottogi-jjajang-cheese", name:{ko:"콕콕콕 짜장치즈볶이",en:"Kokkokkok Jjajang Cheese Bokki"}, brand:{ko:"오뚜기",en:"Ottogi"},
    cat:"jjajang", formats:["cup"],
    posterUrl:"images/kokkokkok-jjajang-cheese.jpg",
    posterFrom:"오뚜기몰 제품컷", posterFit:"contain", tone:"#8C5A2B",
    taste:{heat:1, salt:4, savor:4, nutty:5, sweet:4, body:4, noodle:3, arom:2},
    price:{bag:null, cup:2000},
    releasedAt:"2026-04",
    desc:{ko:"짜장볶이와 치즈볶이를 한 컵에 섞은 2026년 4월 신제품. 짜장분말 3%·치즈분말 2%가 각각 들어가 진한 짜장 뒤에 고소한 치즈가 따라온다. 물 230ml를 붓고 700W 기준 4분 30초 전자레인지 조리한 뒤 두 분말을 비비거나, 물 460ml에 4분 끓여 물을 3큰술 남기고 비벼 먹는다. 100g 460kcal·나트륨 950mg, 오뚜기몰 1,980원·편의점 2,000원.",
          en:"An April 2026 addition that mixes the jajang and cheese Kokkokkok cups in one. Jajang powder (3%) and cheese powder (2%) layer savoury cheese behind a deep black-bean base. Add 230 ml of water and microwave for 4 min 30 s at 700 W, then stir in both powders — or boil in 460 ml for four minutes, keep three spoons of water and toss. 100 g, 460 kcal, 950 mg sodium; ₩1,980 on Ottogi Mall, ₩2,000 in convenience stores."},
    points:{
      ko:["짜장분말 3% + 치즈분말 2%","복작복작 전자레인지 조리","100g 460kcal·나트륨 950mg"],
      en:["3% jajang powder plus 2% cheese powder","Microwave 'bokjak' cooking","100 g, 460 kcal, 950 mg sodium"]},
    reviews:[
      {u:"짜장치즈러버", s:5, sp:1, t:{ko:"짜장 맛 뒤에 치즈가 따라와요. 둘 다 좋아하면 딱이에요.",en:"Cheese follows the jajang — perfect if you like both."}},
      {u:"신상헌터", s:4, sp:1, t:{ko:"2026년 신제품이라 궁금했는데, 두 맛이 잘 섞였어요.",en:"A 2026 release I was curious about; the two flavours blend well."}},
      {u:"면치기장인", s:3, sp:1, t:{ko:"짜장도 치즈도 조금씩만 느껴져서 아쉬워요.",en:"Both jajang and cheese feel a bit muted."}}]
  },
  {
    id:"ottogi-spaghetti-cup", name:{ko:"콕콕콕 스파게티",en:"Kokkokkok Spaghetti"}, brand:{ko:"오뚜기",en:"Ottogi"},
    cat:"stir", formats:["cup"],
    posterUrl:"images/kokkokkok-spaghetti.jpg",
    posterFrom:"오뚜기몰 제품컷", posterFit:"contain", tone:"#D8392B",
    taste:{heat:1, salt:3, savor:3, nutty:3, sweet:5, body:2, noodle:2, arom:2},
    price:{bag:null, cup:1800},
    releasedAt:"2009-11",
    desc:{ko:"새콤달콤한 토마토 케첩 소스에 고소한 치즈가루를 더한 콕콕콕 스파게티 컵. 얇은 면이 소스를 금세 머금고 매운맛이 없어 아이부터 어른까지 부담 없이 먹는다. 물 180ml로 복작복작 전자레인지 조리(1000W 3분 30초)하거나 끓는 물에 4분 삶아 물을 버리고 비빈다. 120g 485kcal·나트륨 780mg, 오뚜기몰 1,780원.",
          en:"The Kokkokkok spaghetti cup: sweet-sour tomato ketchup sauce with a finish of cheese powder. The thin noodle drinks up the sauce and there is no heat at all. Cook with 180 ml of water in the microwave (3 min 30 s at 1000 W) or boil for four minutes, drain and toss. 120 g, 485 kcal, 780 mg sodium; ₩1,780 on Ottogi Mall."},
    points:{
      ko:["새콤달콤 토마토 케첩 소스","고소한 치즈가루 마무리","120g 485kcal·나트륨 780mg"],
      en:["Sweet-sour tomato ketchup sauce","Finished with cheese powder","120 g, 485 kcal, 780 mg sodium"]},
    reviews:[
      {u:"스파게티덕후", s:5, sp:1, t:{ko:"케첩 맛이 진해서 좋아요. 485kcal라 양도 괜찮아요.",en:"Proper ketchup flavour, and 485 kcal is a decent portion."}},
      {u:"아이엄마", s:5, sp:1, t:{ko:"맵지 않아서 아이가 좋아해요. 전자레인지로 3분 30초면 끝.",en:"No heat, so my kid loves it — 3 min 30 s in the microwave."}},
      {u:"매운맛연구소", s:3, sp:1, t:{ko:"단맛이 강해서 호불호가 갈릴 수 있어요.",en:"Quite sweet — it will divide people."}}]
  },
  {
    id:"paldo-kimchi-wangttukkeong", name:{ko:"김치 왕뚜껑",en:"Kimchi Wangttukkeong"}, brand:{ko:"팔도",en:"Paldo"},
    cat:"soup", formats:["cup"],
    posterUrl:"images/kimchi-wangttukkeong.jpg",
    posterFrom:"팔도 제품컷", posterFit:"contain", tone:"#E03A1E",
    taste:{heat:3, salt:5, savor:3, nutty:3, sweet:1, body:4, noodle:3, arom:4},
    price:{bag:null, cup:1280},
    desc:{ko:"왕뚜껑의 김치 국물 버전. 건조김치가 스프의 11.3%(배추 국산) 들어가고, 돈골농축분말·고추장양념분말·분말된장이 국물을 받친다. 끓는 물 3분이면 완성되고, 110g 495kcal. 마트 1,280원.",
          en:"The kimchi-broth version of Wangttukkeong. Dried kimchi makes up 11.3% of the sauce powder (Korean cabbage), backed by pork-bone concentrate, gochujang seasoning and doenjang powder. Three minutes with boiling water; 110 g, 495 kcal, ₩1,280 at supermarkets."},
    points:{
      ko:["건조김치가 스프의 11.3%","돈골·고추장·된장 베이스","110g 495kcal, 마트 1,280원"],
      en:["Dried kimchi at 11.3% of the powder","Pork-bone, gochujang and doenjang base","110 g, 495 kcal, ₩1,280"]},
    reviews:[
      {u:"김치덕후", s:5, sp:3, t:{ko:"김치 국물이 진짜 김치찌개 같아요. 짭짤해서 밥 말기 좋아요.",en:"Tastes like real kimchi stew — salty enough for rice."}},
      {u:"국물파", s:4, sp:3, t:{ko:"왕뚜껑 넓은 용기라 건더기 넣기 좋아요. 1,280원이면 가성비예요.",en:"The wide cup takes extra toppings, and ₩1,280 is good value."}},
      {u:"매운맛연구소", s:3, sp:3, t:{ko:"맵기는 중간, 나트륨은 꽤 높아요. 국물은 남기세요.",en:"Medium heat but high sodium — leave some broth."}}]
  },
  {
    id:"nongshim-neoguri-big", name:{ko:"너구리 큰사발면",en:"Neoguri Big Bowl"}, brand:{ko:"농심",en:"Nongshim"},
    cat:"soup", formats:["cup"],
    posterUrl:"images/neoguri-big.jpg",
    posterFrom:"농심몰 제품컷", posterFit:"contain", tone:"#B0121E",
    taste:{heat:2, salt:4, savor:4, nutty:2, sweet:1, body:4, noodle:5, arom:3},
    price:{bag:null, cup:1600},
    desc:{ko:"너구리를 큰사발에 담은 국물 컵라면. 우동처럼 굵고 넓적한 면에 다시마·미역이 들어간 시원한 해물 국물, 어묵 건더기가 넉넉하다. 111g 515kcal, 마트 1,600원·농심몰 1,870원.",
          en:"Neoguri in a big bowl. The thick, wide udon-like noodle comes with a clean seafood broth of kelp and seaweed, and plenty of fishcake. 111 g, 515 kcal; ₩1,600 at supermarkets, ₩1,870 on Nongshim Mall."},
    points:{
      ko:["우동처럼 굵고 넓적한 면","다시마·미역의 시원한 해물 국물","111g 515kcal, 마트 1,600원"],
      en:["Thick, wide udon-style noodle","Clean seafood broth with kelp and seaweed","111 g, 515 kcal, ₩1,600"]},
    reviews:[
      {u:"해물러버", s:5, sp:2, t:{ko:"면이 굵어서 씹는 맛이 좋아요. 국물도 시원해요.",en:"The thick noodle chews well and the broth stays clean."}},
      {u:"면치기장인", s:5, sp:2, t:{ko:"큰사발이라 양이 넉넉해요. 어묵 건더기도 많이 들어 있어요.",en:"A big bowl keeps you full, and there is plenty of fishcake."}},
      {u:"해장러", s:4, sp:2, t:{ko:"해장으로 좋아요. 다만 나트륨이 높으니 국물은 조금 남기세요.",en:"Good for a hangover, though the sodium is high — leave some broth."}}]
  },
  {
    id:"harim-daepa-yukgaejang", name:{ko:"하림 대파육개장면",en:"Harim Daepa Yukgaejang Noodle"}, brand:{ko:"하림",en:"Harim"},
    cat:"soup", formats:["cup"],
    posterUrl:"images/harim-daepa.jpg",
    posterFrom:"제품 실물 사진(라면 평론가 리뷰)", posterFit:"contain", tone:"#3B5A2B",
    taste:{heat:3, salt:5, savor:4, nutty:2, sweet:1, body:4, noodle:3, arom:4},
    price:{bag:null, cup:1800},
    releasedAt:"2025-11",
    desc:{ko:"2025년 11월 이마트24 단독으로 나온 하림 육개장 사발면. 진한 양지 육수에 국내산 동결건조 대파 블럭(4.4%)을 넣어 파 향을 살렸고, 청양고추분말로 시원 칼칼한 맛을 냈다. 물 400ml를 붓고 전자레인지 1000W 2분(700W 2분 30초) 조리한다. 112g 495kcal·나트륨 1,870mg, 1,800원.",
          en:"A Harim yukgaejang bowl sold only at Emart24 from November 2025. A deep beef-brisket broth gets Korean freeze-dried scallion blocks (4.4%) for aroma, with Cheongyang chili powder for a clean, sharp heat. Add 400 ml of water and microwave for two minutes at 1000 W (2 min 30 s at 700 W). 112 g, 495 kcal, 1,870 mg sodium; ₩1,800."},
    points:{
      ko:["국내산 대파 블럭 4.4%","양지 육수 + 청양고추의 칼칼함","112g 495kcal·나트륨 1,870mg"],
      en:["4.4% Korean scallion blocks","Beef-brisket broth with Cheongyang chili","112 g, 495 kcal, 1,870 mg sodium"]},
    reviews:[
      {u:"대파러버", s:5, sp:3, t:{ko:"대파 향이 진짜 진해요. 전자레인지로 돌려서 면이 쫄깃해요.",en:"The scallion aroma is real, and the microwave keeps the noodle chewy."}},
      {u:"해장러", s:4, sp:3, t:{ko:"육개장 국물이 구수하고 칼칼해요. 나트륨은 높으니 주의하세요.",en:"Savoury and sharp yukgaejang broth — watch the sodium."}},
      {u:"편의점러", s:3, sp:3, t:{ko:"무난한 육개장 맛이에요. 이마트24에서만 팔아서 아쉬워요.",en:"A solid yukgaejang; shame it is Emart24 only."}}]
  },
  {
    id:"nongshim-shin-bigbowl", name:{ko:"신라면 큰사발면",en:"Shin Ramyun Big Bowl"}, brand:{ko:"농심",en:"Nongshim"},
    cat:"soup", formats:["cup"],
    posterUrl:"images/shin-bigbowl.jpg",
    posterFrom:"마켓컬리 제품컷", posterFit:"contain", tone:"#C8102F",
    taste:{heat: 4, salt: 4, savor: 4, nutty: 3, sweet: 1, body: 4, noodle: 3, arom: 3},
    price:{bag: null, cup: 1450},
    desc:{ko:"신라면을 큰사발에 담은 국물 컵라면. 114g으로 봉지 신라면(120g)에 가까운 양이라, 끓는 물만 부으면 매운 쇠고기 국물과 숙주·표고 건더기를 그대로 즐길 수 있다. 114g 495kcal(포장 표시 500kcal)·나트륨 1,550mg, 마트 1,450원·컬리 1,330원.",
          en:"Shin Ramyun in a big bowl. At 114 g it is close to a bag (120 g), so hot water alone gets you the spicy beef broth with bean sprouts and shiitake. 114 g, 495 kcal (500 kcal on the pack), 1,550 mg sodium; ₩1,450 at supermarkets, ₩1,330 on Kurly."},
    points:{
      ko:["봉지에 가까운 114g 큰사발","숙주·표고·고추 건더기","114g 495kcal·나트륨 1,550mg"],
      en:["A 114 g bowl close to a full bag","Bean sprouts, shiitake and chili flakes","114 g, 495 kcal, 1,550 mg sodium"]},
    reviews:[
      {u:"국물파", s:5, sp:4, t:{ko:"큰사발이라 봉지 끓인 것처럼 국물이 넉넉해요. 숙주 건더기가 진짜 씹혀요.",en:"A big bowl gives you bag-level broth, and the sprouts actually chew."}},
      {u:"야식탐험가", s:4, sp:4, t:{ko:"1,450원이면 큰컵 중에 무난해요. 계란 하나 넣으면 든든합니다.",en:"₩1,450 is fair for a big cup; add an egg and it is a meal."}},
      {u:"매운맛연구소", s:4, sp:4, t:{ko:"신라면 그 맛이에요. 나트륨은 높으니 국물은 조금 남기세요.",en:"Exactly Shin Ramyun; sodium is high, so leave some broth."}}
    ]
  },
  {
    id:"samyang-nagasaki-bigcup", name:{ko:"나가사끼짬뽕 큰컵",en:"Nagasaki Jjamppong Big Cup"}, brand:{ko:"삼양",en:"Samyang"},
    cat:"soup", formats:["cup"],
    posterUrl:"images/nagasaki-bigcup.jpg",
    posterFrom:"마켓컬리 제품컷", posterFit:"contain", tone:"#E8C25A",
    taste:{heat: 3, salt: 4, savor: 4, nutty: 2, sweet: 1, body: 4, noodle: 3, arom: 3},
    price:{bag: null, cup: 1350},
    desc:{ko:"나가사끼짬뽕을 105g 큰컵으로. 해물과 청양고추로 낸 칼칼한 백짬뽕 국물에 가는 면이 어울린다. 105g 450kcal·나트륨 1,970mg, 컬리 1,350원·편의점 1,600원대.",
          en:"Nagasaki Jjamppong in a 105 g big cup: a clean, sharply spicy white jjamppong broth of seafood and green chili with a thin noodle. 105 g, 450 kcal, 1,970 mg sodium; ₩1,350 on Kurly, around ₩1,600 in convenience stores."},
    points:{
      ko:["해물·청양고추의 칼칼한 백짬뽕","가는 면이 국물을 잘 머금는다","105g 450kcal·나트륨 1,970mg"],
      en:["Clean white jjamppong with seafood and green chili","Thin noodle that carries the broth","105 g, 450 kcal, 1,970 mg sodium"]},
    reviews:[
      {u:"해물러버", s:5, sp:3, t:{ko:"백짬뽕인데 해물 맛이 진해요. 청양고추 향이 칼칼하게 올라옵니다.",en:"A white jjamppong with real seafood depth and a green-chili lift."}},
      {u:"해장러", s:4, sp:3, t:{ko:"기름지지 않아서 아침 해장으로 좋아요. 나트륨은 꽤 높아요.",en:"Not greasy — good morning-after food, though the sodium is high."}},
      {u:"면치기장인", s:4, sp:3, t:{ko:"면이 가늘어서 금방 불어요. 3분 안에 드세요.",en:"The thin noodle softens fast — eat it within three minutes."}}
    ]
  },
  {
    id:"nongshim-matjjamppong", name:{ko:"맛짬뽕",en:"Mat Jjamppong"}, brand:{ko:"농심",en:"Nongshim"},
    cat:"soup", formats:["bag"],
    posterUrl:"images/matjjamppong.jpg",
    posterFrom:"메가마트 제품컷", posterFit:"contain", tone:"#B02020",
    taste:{heat: 3, salt: 4, savor: 4, nutty: 2, sweet: 1, body: 4, noodle: 3, arom: 3},
    price:{bag: 1245, cup: null},
    desc:{ko:"농심의 봉지 짬뽕. 불향 나는 해물 국물에 오징어·홍합 건더기와 숙주가 들어가고, 매운맛은 중간 정도로 잡아 매일 먹기 좋다. 130g 575kcal·나트륨 1,780mg, 4입 4,980원(봉당 1,245원).",
          en:"Nongshim's bag jjamppong: a wok-charred seafood broth with squid, clam and bean sprouts, heat kept medium for everyday eating. 130 g, 575 kcal, 1,780 mg sodium; ₩4,980 for four (₩1,245 each)."},
    points:{
      ko:["불향 나는 해물 국물","오징어·홍합·숙주 건더기","130g 575kcal·나트륨 1,780mg"],
      en:["Wok-charred seafood broth","Squid, clam and bean sprouts","130 g, 575 kcal, 1,780 mg sodium"]},
    reviews:[
      {u:"짬뽕덕후", s:5, sp:3, t:{ko:"불향이 진해서 집에서 볶은 짬뽕 같아요. 4입이면 금방 없어져요.",en:"The wok aroma is real — tastes like home-fried jjamppong."}},
      {u:"자취요리사", s:4, sp:3, t:{ko:"숙주를 한 줌 더 넣으면 훨씬 좋아요. 국물이 넉넉합니다.",en:"Throw in extra bean sprouts; there is plenty of broth."}},
      {u:"매운맛연구소", s:4, sp:3, t:{ko:"맵기는 중간이에요. 진짬뽕보다 순하고 해물 맛이 앞서요.",en:"Medium heat, milder than Jin Jjamppong and more seafood-forward."}}
    ]
  },
  {
    id:"ottogi-jin-bigcup", name:{ko:"진라면 매운맛 큰컵",en:"Jin Ramyun Spicy Big Cup"}, brand:{ko:"오뚜기",en:"Ottogi"},
    cat:"soup", formats:["cup"],
    posterUrl:"images/jin-bigcup.jpg",
    posterFrom:"메가마트 제품컷", posterFit:"contain", tone:"#E23B1E",
    taste:{heat: 3, salt: 4, savor: 4, nutty: 2, sweet: 2, body: 3, noodle: 3, arom: 3},
    price:{bag: null, cup: 1300},
    desc:{ko:"진라면 매운맛을 110g 큰컵으로. 고춧가루 매운맛과 감칠맛의 균형은 그대로고, 큰컵이라 면과 건더기가 넉넉하다. 110g 501kcal·나트륨 1,491mg, 편의점·마트 1,300원.",
          en:"Jin Ramyun Spicy in a 110 g big cup: the same balance of chili heat and savoury broth, with more noodle and topping. 110 g, 501 kcal, 1,491 mg sodium; ₩1,300 at convenience stores and supermarkets."},
    points:{
      ko:["고춧가루 매운맛 + 감칠맛","110g 큰컵, 건더기 넉넉","110g 501kcal·나트륨 1,491mg"],
      en:["Chili heat with savoury depth","A 110 g big cup with more topping","110 g, 501 kcal, 1,491 mg sodium"]},
    reviews:[
      {u:"진라면덕후", s:5, sp:3, t:{ko:"봉지 진라면이랑 거의 같은 맛이에요. 큰컵이라 양이 좋아요.",en:"Practically the bag flavour, with a proper big-cup portion."}},
      {u:"자취요리사", s:4, sp:3, t:{ko:"1,300원이면 가성비 좋아요. 김치만 있으면 완성.",en:"₩1,300 is good value; a side of kimchi and it is done."}},
      {u:"국물파", s:4, sp:3, t:{ko:"국물이 깔끔하게 매워요. 다만 나트륨은 조금 높아요.",en:"Clean, spicy broth — sodium is on the high side."}}
    ]
  },
  {
    id:"samyang-buldak-bigcup", name:{ko:"불닭볶음면 큰컵",en:"Buldak Bokkeum Myeon Big Cup"}, brand:{ko:"삼양",en:"Samyang"},
    cat:"stir", formats:["cup"],
    posterUrl:"images/buldak-bigcup.jpg",
    posterFrom:"마켓컬리 제품컷", posterFit:"contain", tone:"#17181A",
    taste:{heat: 5, salt: 3, savor: 3, nutty: 2, sweet: 4, body: 3, noodle: 4, arom: 3},
    price:{bag: null, cup: 1400},
    desc:{ko:"불닭볶음면을 105g 큰컵으로. 물을 버리고 소스를 비벼 먹는 방식은 같고, 닭갈비 양념의 단맛 뒤에 강한 매운맛이 온다. 105g 420kcal·나트륨 910mg, 편의점 1,400원.",
          en:"Buldak Bokkeum Myeon in a 105 g big cup. Drain, then stir in the sauce: dak-galbi sweetness first, then the hard chili punch. 105 g, 420 kcal, 910 mg sodium; ₩1,400 in convenience stores."},
    points:{
      ko:["큰컵 105g, 면이 넉넉","단맛 뒤 강한 매운맛","105g 420kcal·나트륨 910mg"],
      en:["A 105 g big cup with more noodle","Sweetness first, hard heat after","105 g, 420 kcal, 910 mg sodium"]},
    reviews:[
      {u:"매운맛연구소", s:5, sp:5, t:{ko:"불닭 그대로예요. 큰컵이라 매운맛이 더 오래갑니다.",en:"Exactly Buldak, and the big cup keeps the burn going longer."}},
      {u:"치즈한장", s:4, sp:5, t:{ko:"치즈 올려 먹으면 딱 좋아요. 1,400원이면 자주 사요.",en:"Cheese on top makes it; ₩1,400 makes it a habit."}},
      {u:"컵라면러", s:4, sp:5, t:{ko:"물 버리는 선이 있어서 편해요. 면이 봉지보다 조금 얇아요.",en:"The drain line helps; the noodle is a little thinner than the bag."}}
    ]
  },
  {
    id:"paldo-bibim-cup", name:{ko:"팔도비빔면 큰컵",en:"Paldo Bibimmyeon Big Cup"}, brand:{ko:"팔도",en:"Paldo"},
    cat:"mix", formats:["cup"],
    posterUrl:"images/paldo-bibim-cup.jpg",
    posterFrom:"팔도 공식 홈페이지", posterFit:"contain", tone:"#1E63B0",
    taste:{heat: 2, salt: 3, savor: 3, nutty: 2, sweet: 4, body: 3, noodle: 3, arom: 3},
    price:{bag: null, cup: 1400},
    desc:{ko:"팔도비빔면을 115g 큰컵으로 담아 뜨겁게 먹는 비빔면. 끓는 물에 3분 불린 뒤 물을 버리고 새콤달콤한 액상스프를 비비면, 찬물에 헹구지 않아도 된다. 115g 465kcal·나트륨 1,190mg, 편의점·마트 1,400원.",
          en:"Paldo Bibimmyeon in a 115 g big cup, eaten warm: steep for three minutes, drain, then toss with the sweet-sour liquid sauce — no cold rinse needed. 115 g, 465 kcal, 1,190 mg sodium; ₩1,400 at convenience stores and supermarkets."},
    points:{
      ko:["찬물에 헹구지 않는 뜨거운 비빔면","새콤달콤한 액상스프","115g 465kcal·나트륨 1,190mg"],
      en:["A warm bibimmyeon with no cold rinse","Sweet-sour liquid sauce","115 g, 465 kcal, 1,190 mg sodium"]},
    reviews:[
      {u:"비빔면덕후", s:5, sp:2, t:{ko:"겨울에도 비빔면을 먹을 수 있어요. 뜨겁게 비비니 향이 더 좋아요.",en:"Bibimmyeon in winter — tossing it warm lifts the aroma."}},
      {u:"컵라면러", s:4, sp:2, t:{ko:"3분이면 끝나서 편해요. 봉지보다 면이 조금 부드러워요.",en:"Three minutes and done; the noodle is softer than the bag."}},
      {u:"가성비헌터", s:4, sp:2, t:{ko:"1,400원이면 큰컵 치고 괜찮아요. 1+1 할 때 쟁여두세요.",en:"₩1,400 is fair for a big cup — stock up on 1+1."}}
    ]
  },
  {
    id:"ottogi-odongtong-bigbowl", name:{ko:"오동통면 얼큰한맛 큰사발",en:"Odongtong Spicy Big Bowl"}, brand:{ko:"오뚜기",en:"Ottogi"},
    cat:"soup", formats:["cup"],
    posterUrl:"images/odongtong-bigbowl.jpg",
    posterFrom:"메가마트 제품컷", posterFit:"contain", tone:"#8B3A1E",
    taste:{heat: 2, salt: 4, savor: 4, nutty: 3, sweet: 1, body: 4, noodle: 4, arom: 3},
    price:{bag: null, cup: 1700},
    desc:{ko:"오동통면을 큰사발로. 후추 향이 도는 얼큰한 국물에 굵은 면과 김치·다시마 건더기가 들어간다. 100g 415kcal·나트륨 1,550mg, 메가마트 1,980원·온라인 최저 1,260원.",
          en:"Odongtong in a big bowl: a peppery, spicy broth with thick noodles, kimchi and kelp. 100 g, 415 kcal, 1,550 mg sodium; ₩1,980 at Megamart, from ₩1,260 online."},
    points:{
      ko:["후추 향이 도는 얼큰한 국물","굵은 면 + 김치·다시마","100g 415kcal·나트륨 1,550mg"],
      en:["Peppery, spicy broth","Thick noodle with kimchi and kelp","100 g, 415 kcal, 1,550 mg sodium"]},
    reviews:[
      {u:"후추러버", s:5, sp:2, t:{ko:"후추 향이 진해서 좋아요. 국물이 생각보다 깔끔해요.",en:"Proper black-pepper aroma, and the broth is cleaner than expected."}},
      {u:"해장러", s:4, sp:2, t:{ko:"얼큰해서 해장에 좋아요. 면이 굵어서 씹는 맛이 있어요.",en:"Spicy enough for a hangover, with a thick, chewy noodle."}},
      {u:"컵라면러", s:3, sp:2, t:{ko:"1,980원은 조금 비싸요. 온라인 가격이면 무난합니다.",en:"₩1,980 is steep; at the online price it is fine."}}
    ]
  },
  {
    id:"ottogi-yukgaejang-bigcup", name:{ko:"육개장 큰컵",en:"Ottogi Yukgaejang Big Cup"}, brand:{ko:"오뚜기",en:"Ottogi"},
    cat:"soup", formats:["cup"],
    posterUrl:"images/yukgaejang-bigcup.jpg",
    posterFrom:"메가마트 제품컷", posterFit:"contain", tone:"#C42B1C",
    taste:{heat: 3, salt: 5, savor: 4, nutty: 2, sweet: 1, body: 4, noodle: 3, arom: 4},
    price:{bag: null, cup: 1080},
    desc:{ko:"오뚜기 육개장을 104g 큰컵으로. 진한 양지 육수에 대파·고사리 건더기를 넣어 얼큰하게 끓여 낸 맛이고, 기존 컵보다 20% 늘린 구성이다. 104g 485kcal·나트륨 1,650mg, 오뚜기몰 1,080원·마트 1,100원.",
          en:"Ottogi Yukgaejang in a 104 g big cup: a deep beef-brisket broth with scallion and fernbrake, 20% bigger than the standard cup. 104 g, 485 kcal, 1,650 mg sodium; ₩1,080 on Ottogi Mall, ₩1,100 at supermarkets."},
    points:{
      ko:["양지 육수 + 대파·고사리","기존 컵보다 20% 늘린 104g","104g 485kcal·나트륨 1,650mg"],
      en:["Beef-brisket broth with scallion and fernbrake","104 g, 20% bigger than the standard cup","104 g, 485 kcal, 1,650 mg sodium"]},
    reviews:[
      {u:"해장러", s:5, sp:3, t:{ko:"육개장 국물이 진해요. 대파 건더기가 많이 들어 있어 좋아요.",en:"Deep yukgaejang broth with plenty of scallion."}},
      {u:"국물파", s:4, sp:3, t:{ko:"밥 말아 먹기 좋아요. 1,080원이면 가성비 좋습니다.",en:"Great over rice, and ₩1,080 is good value."}},
      {u:"매운맛연구소", s:3, sp:3, t:{ko:"맵기는 중간이에요. 나트륨이 높으니 국물은 남기세요.",en:"Medium heat; the sodium is high, so leave some broth."}}
    ]
  },
  {
    id:"nongshim-ojingeo-bigbowl", name:{ko:"오징어짬뽕 큰사발면",en:"Ojingeo Jjamppong Big Bowl"}, brand:{ko:"농심",en:"Nongshim"},
    cat:"soup", formats:["cup"],
    posterUrl:"images/ojingeo-bigbowl.jpg",
    posterFrom:"농심몰 제품컷", posterFit:"contain", tone:"#D8451E",
    taste:{heat: 3, salt: 4, savor: 4, nutty: 2, sweet: 1, body: 4, noodle: 3, arom: 4},
    price:{bag: null, cup: 1600},
    desc:{ko:"오징어짬뽕을 115g 큰사발로. 오징어 건더기와 불향 나는 짬뽕 국물, 중간 정도의 매운맛은 그대로다. 115g 515kcal·나트륨 1,780mg, 마트 1,600원·농심몰 1,870원.",
          en:"Ojingeo Jjamppong in a 115 g big bowl: squid pieces, a wok-charred jjamppong broth and medium heat, unchanged. 115 g, 515 kcal, 1,780 mg sodium; ₩1,600 at supermarkets, ₩1,870 on Nongshim Mall."},
    points:{
      ko:["오징어 건더기 + 불향 국물","115g 큰사발","115g 515kcal·나트륨 1,780mg"],
      en:["Squid pieces and a wok-charred broth","A 115 g big bowl","115 g, 515 kcal, 1,780 mg sodium"]},
    reviews:[
      {u:"해물러버", s:5, sp:3, t:{ko:"오징어 건더기가 진짜 들어 있어요. 큰사발이라 국물이 넉넉해요.",en:"Real squid pieces, and a big bowl means plenty of broth."}},
      {u:"짬뽕덕후", s:4, sp:3, t:{ko:"불향이 좋아요. 면이 조금 불어서 빨리 드세요.",en:"Love the wok char; the noodle softens, so eat it soon."}},
      {u:"해장러", s:4, sp:3, t:{ko:"얼큰한 짬뽕 국물이 해장에 좋아요. 나트륨은 높아요.",en:"A spicy jjamppong broth that fixes a hangover — high sodium."}}
    ]
  },
  {
    id:"paldo-kimchi-dosirak", name:{ko:"팔도 김치도시락",en:"Paldo Kimchi Dosirac"}, brand:{ko:"팔도",en:"Paldo"},
    cat:"soup", formats:["cup"],
    posterUrl:"images/kimchi-dosirac.jpg",
    posterFrom:"이마트 에브리데이 제품컷", posterFit:"contain", tone:"#2E7D32",
    taste:{heat: 3, salt: 5, savor: 3, nutty: 2, sweet: 1, body: 3, noodle: 2, arom: 4},
    price:{bag: null, cup: 1180},
    desc:{ko:"팔도 도시락의 김치 버전. 사각 용기에 김치 국물과 건더기를 넣어 얼큰하고 짭짤하게 끓여 낸 86g 컵라면이다. 86g 385kcal·나트륨 1,530mg, 이마트 1,180원.",
          en:"The kimchi version of Paldo Dosirac: a square cup of spicy, salty kimchi broth in an 86 g small format. 86 g, 385 kcal, 1,530 mg sodium; ₩1,180 at Emart."},
    points:{
      ko:["김치 국물 + 김치 건더기","작은 사각 86g, 가볍게 한 끼","86g 385kcal·나트륨 1,530mg"],
      en:["Kimchi broth with real kimchi bits","An 86 g square cup for a light bite","86 g, 385 kcal, 1,530 mg sodium"]},
    reviews:[
      {u:"김치덕후", s:5, sp:3, t:{ko:"김치찌개 국물 같은 맛이에요. 86g이라 부담 없어요.",en:"Tastes like kimchi stew broth, and 86 g is an easy portion."}},
      {u:"가성비헌터", s:4, sp:3, t:{ko:"1,100원대면 가성비 좋아요. 밥 반 공기 넣으면 딱.",en:"Around ₩1,100 is good value; half a bowl of rice finishes it."}},
      {u:"매운맛연구소", s:4, sp:3, t:{ko:"칼칼한 정도는 중간이에요. 짠맛이 강해서 물을 조금 덜 넣으세요.",en:"Medium heat, but salty — use a little less water."}}
    ]
  },
  {
    id:"ottogi-curry-cup", name:{ko:"오뚜기 카레면 용기",en:"Ottogi Curry Noodle Cup"}, brand:{ko:"오뚜기",en:"Ottogi"},
    cat:"soup", formats:["cup"],
    posterUrl:"images/curry-cup.jpg",
    posterFrom:"오뚜기몰 제품컷", posterFit:"contain", tone:"#C58B2A",
    taste:{heat: 2, salt: 3, savor: 4, nutty: 3, sweet: 3, body: 4, noodle: 3, arom: 4},
    price:{bag: null, cup: 1580},
    desc:{ko:"오뚜기 카레면을 110g 용기로. 카레 향이 진한 걸쭉한 국물에 감자·당근 건더기가 들어가고, 전자레인지 3분 복작복작 조리도 된다. 110g 450kcal·나트륨 1,480mg, 온라인 1,580원·오뚜기몰 2,180원.",
          en:"Ottogi Curry Ramyun in a 110 g cup: a thick, deeply curried broth with potato and carrot, also cookable 'bokjak-bokjak' in the microwave for three minutes. 110 g, 450 kcal, 1,480 mg sodium; from ₩1,580 online, ₩2,180 on Ottogi Mall."},
    points:{
      ko:["진한 카레 향 + 감자·당근","전자레인지 3분 조리 가능","110g 450kcal·나트륨 1,480mg"],
      en:["Deep curry aroma with potato and carrot","Microwaveable in three minutes","110 g, 450 kcal, 1,480 mg sodium"]},
    reviews:[
      {u:"카레러버", s:5, sp:2, t:{ko:"카레 향이 진짜 진해요. 감자가 씹혀서 좋아요.",en:"Seriously deep curry aroma, with real potato to chew."}},
      {u:"자취요리사", s:4, sp:2, t:{ko:"전자레인지로 3분이면 끝이라 편해요. 밥 말아도 맛있어요.",en:"Three microwave minutes and done — also good over rice."}},
      {u:"매운맛연구소", s:3, sp:2, t:{ko:"맵지는 않아요. 카레 좋아하면 무난합니다.",en:"Not spicy at all — solid if you like curry."}}
    ]
  },
  {
    id:"shin-black-tofu-sabal", name:{ko:"신라면 블랙 사발 두부김치",en:"Shin Ramyun Black Tofu Kimchi Bowl"}, brand:{ko:"농심",en:"Nongshim"},
    cat:"soup", formats:["cup"],
    posterUrl:"images/shin-black-tofu-sabal.jpg", posterFrom:"메가마트", posterFit:"contain",
    tone:"#7A1220",
    taste:{heat: 4, salt: 4, savor: 4, nutty: 3, sweet: 2, body: 4, noodle: 3, arom: 2},
    price:{bag:null, cup:1480},
    desc:{ko:"신라면 블랙을 사발로 옮기고 건조두부·건조김치를 넣은 컵. 진한 사골 육수에 김치 산미가 얹혀 국물이 묵직하다. 94g 400kcal·나트륨 1,600mg.",
          en:"The bowl version of Shin Black with dried tofu and kimchi: heavy bone broth with a kimchi tang. 94 g, 400 kcal, 1,600 mg sodium."},
    points:{
      ko:["건조두부와 건조김치가 들어간 사발","컵 하나로 바로 끓인다","94g 400kcal·나트륨 1,600mg"],
      en:["Shin Black with dried tofu and kimchi","One cup, no pot needed","94 g, 400 kcal, 1,600 mg sodium"]},
    reviews:[
      {u:"면치기장인", s:5, sp:4, t:{ko:"국물이 진해서 마지막 한 숟가락까지 먹게 돼요.",en:"The broth is deep enough that I finish every spoonful."}},
      {u:"야식탐험가", s:3, sp:4, t:{ko:"면이 조금 빨리 불어서 빨리 먹어야 해요.",en:"The noodle softens fast, so eat it quickly."}},
      {u:"국물파", s:4, sp:3, t:{ko:"나트륨이 높은 편이라 국물은 반만 먹습니다.",en:"Sodium runs high, so I drink only half the broth."}}
    ]
  },
  {
    id:"shin-black-tofu-bag", name:{ko:"신라면 블랙 두부김치",en:"Shin Ramyun Black Tofu Kimchi"}, brand:{ko:"농심",en:"Nongshim"},
    cat:"soup", formats:["bag"],
    posterUrl:"images/shin-black-tofu-bag.jpg", posterFrom:"메가마트", posterFit:"contain",
    tone:"#8E1A22",
    taste:{heat: 4, salt: 4, savor: 4, nutty: 3, sweet: 2, body: 4, noodle: 3, arom: 2},
    price:{bag:1540, cup:null},
    desc:{ko:"신라면 블랙 두부김치의 봉지 버전. 건조김치와 두부가 국물에 풀리면서 매운맛이 한 단계 부드러워진다. 127g 530kcal·나트륨 1,870mg.",
          en:"The bag version of Shin Black Tofu Kimchi; dried kimchi and tofu soften the heat as they rehydrate. 127 g, 530 kcal, 1,870 mg sodium."},
    points:{
      ko:["두부김치를 봉지로 즐기는 블랙","봉지면이라 국물 양을 조절할 수 있다","127g 530kcal·나트륨 1,870mg"],
      en:["Tofu-kimchi Shin Black in a bag","A bag noodle, so you control the broth","127 g, 530 kcal, 1,870 mg sodium"]},
    reviews:[
      {u:"컵라면러", s:4, sp:4, t:{ko:"건더기가 생각보다 넉넉해서 좋았어요.",en:"More topping than I expected."}},
      {u:"자취요리사", s:3, sp:4, t:{ko:"한 끼로는 양이 살짝 아쉬워요. 밥을 조금 말았어요.",en:"A bit light for a meal; I added some rice."}},
      {u:"매운맛연구소", s:4, sp:4, t:{ko:"가격 생각하면 자주 사게 되는 맛이에요.",en:"For the price, I keep coming back."}}
    ]
  },
  {
    id:"shin-bokkeum", name:{ko:"신라면볶음면",en:"Shin Ramyun Stir-fried"}, brand:{ko:"농심",en:"Nongshim"},
    cat:"stir", formats:["bag"],
    posterUrl:"images/shin-bokkeum.jpg", posterFrom:"롯데마트", posterFit:"contain",
    tone:"#B02030",
    taste:{heat: 5, salt: 3, savor: 3, nutty: 2, sweet: 4, body: 3, noodle: 4, arom: 3},
    price:{bag:1245, cup:null},
    desc:{ko:"신라면을 물을 거의 남기지 않고 볶아 먹는 형태. 고추 매운맛과 마늘 향이 진하게 남고 면에 소스가 두껍게 붙는다. 131g 600kcal·나트륨 1,390mg.",
          en:"Shin Ramyun cooked down until barely any liquid is left: chili and garlic stay sharp, sauce clings thick. 131 g, 600 kcal, 1,390 mg sodium."},
    points:{
      ko:["신라면 국물을 볶아내는 판","봉지면이라 국물 양을 조절할 수 있다","131g 600kcal·나트륨 1,390mg"],
      en:["Shin Ramyun, stir-fried instead of souped","A bag noodle, so you control the broth","131 g, 600 kcal, 1,390 mg sodium"]},
    reviews:[
      {u:"가성비헌터", s:5, sp:5, t:{ko:"단맛 뒤에 매운맛이 오는 게 중독적이에요.",en:"Sweetness then heat — it is addictive."}},
      {u:"신상헌터", s:4, sp:5, t:{ko:"매운맛이 강해서 우유를 같이 마셨어요.",en:"Hot enough that I needed milk."}},
      {u:"해물러버", s:3, sp:5, t:{ko:"소스가 조금 짜서 다 넣지 않았어요.",en:"The sauce is a bit salty, so I used less."}}
    ]
  },
  {
    id:"shin-bokkeum-big", name:{ko:"신라면볶음면 큰사발",en:"Shin Ramyun Stir-fried Big Bowl"}, brand:{ko:"농심",en:"Nongshim"},
    cat:"stir", formats:["cup"],
    posterUrl:"images/shin-bokkeum-big.jpg", posterFrom:"까까나라", posterFit:"contain",
    tone:"#A81C2A",
    taste:{heat: 5, salt: 3, savor: 3, nutty: 2, sweet: 4, body: 3, noodle: 4, arom: 3},
    price:{bag:null, cup:1600},
    desc:{ko:"신라면볶음면을 103g 큰사발로. 물을 버리고 비비는 방식이라 국물 없이 매운맛과 감칠맛만 남는다. 103g 465kcal·나트륨 1,400mg.",
          en:"Stir-fried Shin in a 103 g big bowl: drain and toss, leaving heat and savour without broth. 103 g, 465 kcal, 1,400 mg sodium."},
    points:{
      ko:["볶음 신라면을 큰사발에","큰컵이라 면과 건더기가 넉넉하다","103g 465kcal·나트륨 1,400mg"],
      en:["Stir-fried Shin in a big bowl","A big cup with more noodle and topping","103 g, 465 kcal, 1,400 mg sodium"]},
    reviews:[
      {u:"치즈한장", s:4, sp:5, t:{ko:"계란 노른자를 넣으면 훨씬 부드러워져요.",en:"An egg yolk makes it much creamier."}},
      {u:"비빔면덕후", s:5, sp:5, t:{ko:"면이 쫄깃해서 볶아도 잘 안 끊어져요.",en:"Springy noodles hold up to the stir-fry."}},
      {u:"아이엄마", s:5, sp:5, t:{ko:"소스가 진해서 면에 잘 붙어요.",en:"Thick sauce that clings to the noodles."}}
    ]
  },
  {
    id:"angry-jjapaguri", name:{ko:"앵그리 짜파구리",en:"Angry Jjapaguri"}, brand:{ko:"농심",en:"Nongshim"},
    cat:"mix", formats:["bag"],
    posterUrl:"images/angry-jjapaguri.jpg",
    posterFrom:"메가마트 제품컷",
    tone:"#3A1F16",
    taste:{heat: 3, salt: 4, savor: 5, nutty: 4, sweet: 4, body: 4, noodle: 4, arom: 2},
    price:{bag:null, cup:null},
    desc:{ko:"짜파게티와 너구리를 함께 끓여 먹는 짜파구리를 한 봉지로 만든 제품. 짜장의 단맛 위에 너구리의 해물 매운맛이 얹힌다. 134g 590kcal.",
          en:"The jjapaguri mash-up in a single bag: jjajang sweetness under Neoguri seafood heat. 134 g, 590 kcal."},
    points:{
      ko:["짜파게티와 너구리를 한 봉지에","봉지면이라 국물 양을 조절할 수 있다","134g 590kcal"],
      en:["Jjapagetti and Neoguri in one bag","A bag noodle, so you control the broth","134 g, 590 kcal"]},
    reviews:[
      {u:"위가약한사람", s:4, sp:3, t:{ko:"고추장을 조금 더 넣으면 딱 좋아요.",en:"A little more gochujang makes it right."}},
      {u:"캠핑요리사", s:5, sp:3, t:{ko:"비비는 재미가 있어요. 소스 양 조절이 중요해요.",en:"Tossing it is half the fun; sauce amount matters."}},
      {u:"파스타러", s:3, sp:3, t:{ko:"면이 불기 전에 빨리 비벼야 해요.",en:"Toss it fast before the noodle softens."}}
    ]
  },
  {
    id:"angry-jjapaguri-big", name:{ko:"앵그리 짜파구리 큰사발",en:"Angry Jjapaguri Big Bowl"}, brand:{ko:"농심",en:"Nongshim"},
    cat:"mix", formats:["cup"],
    posterUrl:"images/angry-jjapaguri-big.jpg", posterFrom:"농심몰", posterFit:"contain",
    tone:"#4A2A1C",
    taste:{heat: 3, salt: 4, savor: 5, nutty: 4, sweet: 4, body: 4, noodle: 4, arom: 2},
    price:{bag:null, cup:null},
    desc:{ko:"앵그리 짜파구리를 108g 큰사발로 담았다. 짜장 소스에 너구리 건더기가 섞여 씹는 맛이 살아 있다. 108g 500kcal·나트륨 1,230mg.",
          en:"Angry Jjapaguri in a 108 g bowl: jjajang sauce with Neoguri toppings to chew. 108 g, 500 kcal, 1,230 mg sodium."},
    points:{
      ko:["짜파구리를 큰사발로 간편하게","큰컵이라 면과 건더기가 넉넉하다","108g 500kcal·나트륨 1,230mg"],
      en:["Jjapaguri made easy in a big bowl","A big cup with more noodle and topping","108 g, 500 kcal, 1,230 mg sodium"]},
    reviews:[
      {u:"숙취엔라면", s:3, sp:3, t:{ko:"면이 불기 전에 빨리 비벼야 해요.",en:"Toss it fast before the noodle softens."}},
      {u:"면요리연구가", s:4, sp:3, t:{ko:"고추장을 조금 더 넣으면 딱 좋아요.",en:"A little more gochujang makes it right."}},
      {u:"편의점단골", s:5, sp:3, t:{ko:"비비는 재미가 있어요. 소스 양 조절이 중요해요.",en:"Tossing it is half the fun; sauce amount matters."}}
    ]
  },
  {
    id:"ansung-cup", name:{ko:"안성탕면 컵",en:"Ansungtangmyun Cup"}, brand:{ko:"농심",en:"Nongshim"},
    cat:"soup", formats:["cup"],
    posterUrl:"images/ansung-cup.jpg", posterFrom:"농심몰", posterFit:"contain",
    tone:"#C8401E",
    taste:{heat: 2, salt: 4, savor: 4, nutty: 3, sweet: 2, body: 4, noodle: 3, arom: 2},
    price:{bag:null, cup:1200},
    desc:{ko:"안성탕면 특유의 된장·쇠고기 국물을 66g 컵에 담았다. 봉지보다 국물이 가볍고 면이 가늘다. 66g 285kcal·나트륨 1,050mg, 편의점 기준 1,200원.",
          en:"The doenjang-beef broth of Ansungtangmyun in a 66 g cup: lighter broth and a thinner noodle than the bag. 66 g, 285 kcal, 1,050 mg sodium."},
    points:{
      ko:["된장 베이스 안성탕면을 작은 컵에","컵 하나로 바로 끓인다","66g 285kcal·나트륨 1,050mg"],
      en:["Ansungtangmyun in a small cup","One cup, no pot needed","66 g, 285 kcal, 1,050 mg sodium"]},
    reviews:[
      {u:"혼밥러", s:3, sp:2, t:{ko:"한 끼로는 양이 살짝 아쉬워요. 밥을 조금 말았어요.",en:"A bit light for a meal; I added some rice."}},
      {u:"밤참러", s:4, sp:2, t:{ko:"가격 생각하면 자주 사게 되는 맛이에요.",en:"For the price, I keep coming back."}},
      {u:"라면일기", s:5, sp:2, t:{ko:"국물이 진해서 마지막 한 숟가락까지 먹게 돼요.",en:"The broth is deep enough that I finish every spoonful."}}
    ]
  },
  {
    id:"haemul-ansung", name:{ko:"해물안성탕면",en:"Haemul Ansungtangmyun"}, brand:{ko:"농심",en:"Nongshim"},
    cat:"soup", formats:["bag"],
    posterUrl:"images/haemul-ansung.jpg", posterFrom:"농심몰", posterFit:"contain",
    tone:"#1E5C8A",
    taste:{heat: 2, salt: 4, savor: 4, nutty: 2, sweet: 1, body: 4, noodle: 3, arom: 3},
    price:{bag:null, cup:null},
    desc:{ko:"안성탕면의 된장 국물에 오징어·새우·홍합 건더기를 더한 해물 버전. 된장의 구수함과 해물의 시원함이 같이 온다. 112g 485kcal·나트륨 1,790mg.",
          en:"Ansungtangmyun with squid, shrimp and clam: doenjang depth plus a clean seafood finish. 112 g, 485 kcal, 1,790 mg sodium."},
    points:{
      ko:["안성탕면에 해물을 더한 판","봉지면이라 국물 양을 조절할 수 있다","112g 485kcal·나트륨 1,790mg"],
      en:["Ansungtangmyun with seafood added","A bag noodle, so you control the broth","112 g, 485 kcal, 1,790 mg sodium"]},
    reviews:[
      {u:"맵찜이", s:4, sp:2, t:{ko:"면이 적당히 불어서 좋아요. 계란 하나 넣으면 더 좋아져요.",en:"The noodle softens just right; an egg makes it better."}},
      {u:"주말요리사", s:4, sp:2, t:{ko:"파나 청양고추를 조금 더 넣으면 훨씬 좋아요.",en:"A little extra scallion or cheongyang chili lifts it."}},
      {u:"국물한모금", s:4, sp:2, t:{ko:"건더기가 생각보다 넉넉해서 좋았어요.",en:"More topping than I expected."}}
    ]
  },
  {
    id:"ojingeo-cup", name:{ko:"오징어짬뽕 작은컵",en:"Ojingeo Jjamppong Small Cup"}, brand:{ko:"농심",en:"Nongshim"},
    cat:"soup", formats:["cup"],
    posterUrl:"images/ojingeo-cup.jpg", posterFrom:"농심몰", posterFit:"contain",
    tone:"#B5431F",
    taste:{heat: 4, salt: 4, savor: 4, nutty: 2, sweet: 1, body: 4, noodle: 3, arom: 3},
    price:{bag:null, cup:null},
    desc:{ko:"오징어짬뽕을 67g 작은 컵에 담았다. 불향과 해물 맛은 그대로지만 면과 건더기 양이 적어 가볍게 먹기 좋다. 67g 300kcal·나트륨 1,240mg.",
          en:"Ojingeo Jjamppong in a 67 g cup: same wok aroma and seafood, smaller noodle and topping. 67 g, 300 kcal, 1,240 mg sodium."},
    points:{
      ko:["오징어짬뽕을 작은 컵으로","컵 하나로 바로 끓인다","67g 300kcal·나트륨 1,240mg"],
      en:["Ojingeo Jjamppong in a small cup","One cup, no pot needed","67 g, 300 kcal, 1,240 mg sodium"]},
    reviews:[
      {u:"면치기장인", s:4, sp:5, t:{ko:"매운맛이 은근히 올라와서 물을 옆에 두고 먹어요.",en:"The heat builds quietly; I keep water nearby."}},
      {u:"야식탐험가", s:5, sp:4, t:{ko:"국물이 진해서 마지막 한 숟가락까지 먹게 돼요.",en:"The broth is deep enough that I finish every spoonful."}},
      {u:"국물파", s:3, sp:4, t:{ko:"면이 조금 빨리 불어서 빨리 먹어야 해요.",en:"The noodle softens fast, so eat it quickly."}}
    ]
  },
  {
    id:"sacheon-baek-jjamppong", name:{ko:"사천백짬뽕",en:"Sacheon Baek Jjamppong"}, brand:{ko:"농심",en:"Nongshim"},
    cat:"soup", formats:["bag"],
    posterUrl:"images/sacheon-baek-jjamppong.jpg", posterFrom:"농심몰", posterFit:"contain",
    tone:"#C9D3D8",
    taste:{heat: 3, salt: 4, savor: 4, nutty: 2, sweet: 1, body: 4, noodle: 3, arom: 3},
    price:{bag:null, cup:null},
    desc:{ko:"사천 짬뽕에서 고추기름을 덜어낸 백짬뽕. 맑은 국물에 해물과 채소가 들어가 칼칼함보다 시원함이 앞선다. 94g 345kcal·나트륨 1,720mg.",
          en:"Sacheon jjamppong without the chili oil: clear seafood broth where freshness leads over heat. 94 g, 345 kcal, 1,720 mg sodium."},
    points:{
      ko:["맑은 국물의 사천 짬뽕","봉지면이라 국물 양을 조절할 수 있다","94g 345kcal·나트륨 1,720mg"],
      en:["A clear-broth Sacheon jjamppong","A bag noodle, so you control the broth","94 g, 345 kcal, 1,720 mg sodium"]},
    reviews:[
      {u:"컵라면러", s:5, sp:3, t:{ko:"국물이 진해서 마지막 한 숟가락까지 먹게 돼요.",en:"The broth is deep enough that I finish every spoonful."}},
      {u:"자취요리사", s:5, sp:2, t:{ko:"숙취 있는 아침에 딱이에요. 속이 좀 편해져요.",en:"Just right the morning after; it settles the stomach."}},
      {u:"매운맛연구소", s:4, sp:3, t:{ko:"건더기가 생각보다 넉넉해서 좋았어요.",en:"More topping than I expected."}}
    ]
  },
  {
    id:"sacheon-baek-jjamppong-cup", name:{ko:"사천백짬뽕 사발",en:"Sacheon Baek Jjamppong Bowl"}, brand:{ko:"농심",en:"Nongshim"},
    cat:"soup", formats:["cup"],
    posterUrl:"images/sacheon-baek-jjamppong-cup.jpg", posterFrom:"농심몰", posterFit:"contain",
    tone:"#D7E0E4",
    taste:{heat: 3, salt: 4, savor: 4, nutty: 2, sweet: 1, body: 4, noodle: 3, arom: 3},
    price:{bag:null, cup:null},
    desc:{ko:"사천백짬뽕을 75g 사발로 담았다. 맑은 해물 국물에 후추 향이 살짝 얹혀 담백하게 넘어간다. 75g 275kcal·나트륨 1,490mg.",
          en:"Sacheon Baek Jjamppong in a 75 g bowl: clear seafood broth with a light pepper lift. 75 g, 275 kcal, 1,490 mg sodium."},
    points:{
      ko:["백짬뽕을 사발로","컵 하나로 바로 끓인다","75g 275kcal·나트륨 1,490mg"],
      en:["Baek jjamppong in a bowl","One cup, no pot needed","75 g, 275 kcal, 1,490 mg sodium"]},
    reviews:[
      {u:"가성비헌터", s:4, sp:3, t:{ko:"건더기가 생각보다 넉넉해서 좋았어요.",en:"More topping than I expected."}},
      {u:"신상헌터", s:5, sp:3, t:{ko:"국물이 진해서 마지막 한 숟가락까지 먹게 돼요.",en:"The broth is deep enough that I finish every spoonful."}},
      {u:"해물러버", s:5, sp:2, t:{ko:"숙취 있는 아침에 딱이에요. 속이 좀 편해져요.",en:"Just right the morning after; it settles the stomach."}}
    ]
  },
  {
    id:"kimtongkkae", name:{ko:"라면왕 김통깨",en:"Ramyeon King Kim Tongkkae"}, brand:{ko:"농심",en:"Nongshim"},
    cat:"soup", formats:["bag"],
    posterUrl:"images/kimtongkkae.jpg", posterFrom:"농심몰", posterFit:"contain",
    tone:"#C8B98A",
    taste:{heat: 2, salt: 4, savor: 4, nutty: 3, sweet: 2, body: 4, noodle: 3, arom: 2},
    price:{bag:null, cup:null},
    desc:{ko:"통깨를 갈아 넣어 고소함을 앞세운 국물 라면. 쇠고기 베이스에 참깨 향이 얹혀 매운맛은 거의 없다. 100g 390kcal·나트륨 1,790mg.",
          en:"Ground whole sesame leads this soup ramen: beef base, deep sesame aroma, almost no heat. 100 g, 390 kcal, 1,790 mg sodium."},
    points:{
      ko:["통깨를 갈아 넣은 고소한 국물","봉지면이라 국물 양을 조절할 수 있다","100g 390kcal·나트륨 1,790mg"],
      en:["A nutty broth built on whole sesame","A bag noodle, so you control the broth","100 g, 390 kcal, 1,790 mg sodium"]},
    reviews:[
      {u:"치즈한장", s:4, sp:2, t:{ko:"건더기가 생각보다 넉넉해서 좋았어요.",en:"More topping than I expected."}},
      {u:"비빔면덕후", s:4, sp:1, t:{ko:"맵지 않아서 아이도 같이 먹었어요.",en:"Not spicy, so my kid ate it too."}},
      {u:"아이엄마", s:3, sp:2, t:{ko:"면이 조금 빨리 불어서 빨리 먹어야 해요.",en:"The noodle softens fast, so eat it quickly."}}
    ]
  },
  {
    id:"mupama-big", name:{ko:"무파마 탕면 큰사발",en:"Mupama Tangmyeon Big Bowl"}, brand:{ko:"농심",en:"Nongshim"},
    cat:"soup", formats:["cup"],
    posterUrl:"images/mupama-big.jpg", posterFrom:"농심몰", posterFit:"contain",
    tone:"#7A8F3C",
    taste:{heat: 2, salt: 4, savor: 4, nutty: 3, sweet: 2, body: 4, noodle: 3, arom: 2},
    price:{bag:null, cup:null},
    desc:{ko:"무와 대파를 넣어 국물이 시원한 무파마탕면을 112g 큰사발로. 해장용으로 찾는 맑은 쇠고기 국물이 그대로다. 112g 485kcal·나트륨 1,650mg.",
          en:"Mupama Tangmyeon with radish and scallion in a 112 g bowl: the clear beef broth people reach for after drinking. 112 g, 485 kcal, 1,650 mg sodium."},
    points:{
      ko:["무와 대파를 넣은 해장 국물","큰컵이라 면과 건더기가 넉넉하다","112g 485kcal·나트륨 1,650mg"],
      en:["Radish and scallion for a hangover broth","A big cup with more noodle and topping","112 g, 485 kcal, 1,650 mg sodium"]},
    reviews:[
      {u:"위가약한사람", s:5, sp:1, t:{ko:"숙취 있는 아침에 딱이에요. 속이 좀 편해져요.",en:"Just right the morning after; it settles the stomach."}},
      {u:"캠핑요리사", s:4, sp:1, t:{ko:"나트륨이 높은 편이라 국물은 반만 먹습니다.",en:"Sodium runs high, so I drink only half the broth."}},
      {u:"파스타러", s:3, sp:2, t:{ko:"한 끼로는 양이 살짝 아쉬워요. 밥을 조금 말았어요.",en:"A bit light for a meal; I added some rice."}}
    ]
  },
  {
    id:"saewootang-cup", name:{ko:"새우탕 작은컵",en:"Saewootang Small Cup"}, brand:{ko:"농심",en:"Nongshim"},
    cat:"soup", formats:["cup"],
    posterUrl:"images/saewootang-cup.jpg", posterFrom:"농심몰", posterFit:"contain",
    tone:"#D8734A",
    taste:{heat: 2, salt: 4, savor: 4, nutty: 2, sweet: 1, body: 4, noodle: 3, arom: 3},
    price:{bag:null, cup:null},
    desc:{ko:"새우탕 특유의 새우·마늘 국물을 67g 작은 컵에 담았다. 봉지보다 국물이 진하고 면이 부드럽다. 67g 290kcal·나트륨 1,210mg.",
          en:"The shrimp-and-garlic broth of Saewootang in a 67 g cup: denser broth, softer noodle. 67 g, 290 kcal, 1,210 mg sodium."},
    points:{
      ko:["새우탕을 작은 컵에","컵 하나로 바로 끓인다","67g 290kcal·나트륨 1,210mg"],
      en:["Saewootang in a small cup","One cup, no pot needed","67 g, 290 kcal, 1,210 mg sodium"]},
    reviews:[
      {u:"숙취엔라면", s:4, sp:1, t:{ko:"맵지 않아서 아이도 같이 먹었어요.",en:"Not spicy, so my kid ate it too."}},
      {u:"면요리연구가", s:3, sp:2, t:{ko:"면이 조금 빨리 불어서 빨리 먹어야 해요.",en:"The noodle softens fast, so eat it quickly."}},
      {u:"편의점단골", s:4, sp:2, t:{ko:"면이 적당히 불어서 좋아요. 계란 하나 넣으면 더 좋아져요.",en:"The noodle softens just right; an egg makes it better."}}
    ]
  },
  {
    id:"sarigomtang-big", name:{ko:"사리곰탕 큰사발",en:"Sarigomtang Big Bowl"}, brand:{ko:"농심",en:"Nongshim"},
    cat:"soup", formats:["cup"],
    posterUrl:"images/sarigomtang-big.jpg", posterFrom:"농심몰", posterFit:"contain",
    tone:"#8A6B4A",
    taste:{heat: 1, salt: 4, savor: 4, nutty: 3, sweet: 2, body: 4, noodle: 3, arom: 2},
    price:{bag:null, cup:null},
    desc:{ko:"사골 곰탕 국물에 사리를 더한 큰사발. 국물은 뽀얗고 진하며 매운맛이 거의 없어 아이도 먹는다. 111g 490kcal·나트륨 1,590mg.",
          en:"Milky beef-bone broth with an extra bundle of noodles; barely any heat, so kids eat it too. 111 g, 490 kcal, 1,590 mg sodium."},
    points:{
      ko:["사리까지 들어간 곰탕 큰사발","큰컵이라 면과 건더기가 넉넉하다","111g 490kcal·나트륨 1,590mg"],
      en:["Beef-bone soup with extra noodle in a bowl","A big cup with more noodle and topping","111 g, 490 kcal, 1,590 mg sodium"]},
    reviews:[
      {u:"혼밥러", s:4, sp:1, t:{ko:"나트륨이 높은 편이라 국물은 반만 먹습니다.",en:"Sodium runs high, so I drink only half the broth."}},
      {u:"밤참러", s:3, sp:1, t:{ko:"한 끼로는 양이 살짝 아쉬워요. 밥을 조금 말았어요.",en:"A bit light for a meal; I added some rice."}},
      {u:"라면일기", s:4, sp:1, t:{ko:"가격 생각하면 자주 사게 되는 맛이에요.",en:"For the price, I keep coming back."}}
    ]
  },
  {
    id:"sarigomtang-cup", name:{ko:"사리곰탕컵",en:"Sarigomtang Cup"}, brand:{ko:"농심",en:"Nongshim"},
    cat:"soup", formats:["cup"],
    posterUrl:"images/sarigomtang-cup.jpg", posterFrom:"농심몰", posterFit:"contain",
    tone:"#9A7B57",
    taste:{heat: 1, salt: 4, savor: 4, nutty: 3, sweet: 2, body: 4, noodle: 3, arom: 2},
    price:{bag:null, cup:null},
    desc:{ko:"사리곰탕을 61g 작은 컵에 담았다. 진한 사골 국물은 그대로고 면 양이 적어 간식으로 알맞다. 61g 275kcal·나트륨 1,050mg.",
          en:"Sarigomtang in a 61 g cup: the same thick bone broth with a snack-sized noodle. 61 g, 275 kcal, 1,050 mg sodium."},
    points:{
      ko:["곰탕을 61g 작은 컵으로","컵 하나로 바로 끓인다","61g 275kcal·나트륨 1,050mg"],
      en:["Beef-bone soup in a 61 g cup","One cup, no pot needed","61 g, 275 kcal, 1,050 mg sodium"]},
    reviews:[
      {u:"맵찜이", s:3, sp:1, t:{ko:"면이 조금 빨리 불어서 빨리 먹어야 해요.",en:"The noodle softens fast, so eat it quickly."}},
      {u:"주말요리사", s:4, sp:1, t:{ko:"면이 적당히 불어서 좋아요. 계란 하나 넣으면 더 좋아져요.",en:"The noodle softens just right; an egg makes it better."}},
      {u:"국물한모금", s:4, sp:1, t:{ko:"파나 청양고추를 조금 더 넣으면 훨씬 좋아요.",en:"A little extra scallion or cheongyang chili lifts it."}}
    ]
  },
  {
    id:"twigim-udon-cup", name:{ko:"튀김우동 컵",en:"Twigim Udon Cup"}, brand:{ko:"농심",en:"Nongshim"},
    cat:"soup", formats:["cup"],
    posterUrl:"images/twigim-udon-cup.jpg", posterFrom:"농심몰", posterFit:"contain",
    tone:"#C98A3C",
    taste:{heat: 1, salt: 3, savor: 4, nutty: 3, sweet: 2, body: 3, noodle: 4, arom: 2},
    price:{bag:null, cup:null},
    desc:{ko:"튀김우동을 62g 작은 컵으로. 가쓰오 국물에 튀김고명이 들어가 짭짤하고 고소하다. 62g 315kcal·나트륨 1,200mg.",
          en:"Twigim Udon in a 62 g cup: bonito broth with a crisp tempura flake, salty and savoury. 62 g, 315 kcal, 1,200 mg sodium."},
    points:{
      ko:["튀김고명이 들어간 우동 컵","컵 하나로 바로 끓인다","62g 315kcal·나트륨 1,200mg"],
      en:["Udon cup with a tempura flake","One cup, no pot needed","62 g, 315 kcal, 1,200 mg sodium"]},
    reviews:[
      {u:"면치기장인", s:3, sp:1, t:{ko:"한 끼로는 양이 살짝 아쉬워요. 밥을 조금 말았어요.",en:"A bit light for a meal; I added some rice."}},
      {u:"야식탐험가", s:4, sp:1, t:{ko:"가격 생각하면 자주 사게 되는 맛이에요.",en:"For the price, I keep coming back."}},
      {u:"국물파", s:5, sp:1, t:{ko:"국물이 진해서 마지막 한 숟가락까지 먹게 돼요.",en:"The broth is deep enough that I finish every spoonful."}}
    ]
  },
  {
    id:"gamja-big", name:{ko:"감자면 큰사발",en:"Gamjamyun Big Bowl"}, brand:{ko:"농심",en:"Nongshim"},
    cat:"soup", formats:["cup"],
    posterUrl:"images/gamja-big.jpg",
    posterFrom:"판매처 제품컷", posterFit:"contain",
    tone:"#C9A227",
    taste:{heat: 2, salt: 4, savor: 4, nutty: 3, sweet: 2, body: 4, noodle: 3, arom: 2},
    price:{bag:null, cup:null},
    desc:{ko:"감자전분을 넣어 면이 부드러운 감자면을 92g 큰사발로. 된장 베이스 국물에 감자 건더기가 씹힌다. 92g 405kcal·나트륨 1,450mg.",
          en:"Gamjamyun, with potato starch for a softer noodle, in a 92 g bowl: doenjang broth with bits of potato. 92 g, 405 kcal, 1,450 mg sodium."},
    points:{
      ko:["감자전분 면을 큰사발로","컵 하나로 바로 끓인다","92g 405kcal·나트륨 1,450mg"],
      en:["Potato-starch noodles in a big bowl","One cup, no pot needed","92 g, 405 kcal, 1,450 mg sodium"]},
    reviews:[
      {u:"컵라면러", s:4, sp:2, t:{ko:"면이 적당히 불어서 좋아요. 계란 하나 넣으면 더 좋아져요.",en:"The noodle softens just right; an egg makes it better."}},
      {u:"자취요리사", s:4, sp:2, t:{ko:"파나 청양고추를 조금 더 넣으면 훨씬 좋아요.",en:"A little extra scallion or cheongyang chili lifts it."}},
      {u:"매운맛연구소", s:4, sp:2, t:{ko:"건더기가 생각보다 넉넉해서 좋았어요.",en:"More topping than I expected."}}
    ]
  },
  {
    id:"kimchi-big", name:{ko:"김치 큰사발",en:"Kimchi Big Bowl"}, brand:{ko:"농심",en:"Nongshim"},
    cat:"soup", formats:["cup"],
    posterUrl:"images/kimchi-big.jpg", posterFrom:"농심몰", posterFit:"contain",
    tone:"#C0392B",
    taste:{heat: 3, salt: 4, savor: 3, nutty: 2, sweet: 1, body: 4, noodle: 3, arom: 4},
    price:{bag:null, cup:null},
    desc:{ko:"김치사발면을 112g 큰사발로 키운 버전. 김치 산미와 고추 매운맛이 진하고 건더기가 넉넉하다. 112g 500kcal·나트륨 1,590mg.",
          en:"The kimchi bowl grown to 112 g: stronger kimchi tang and chili heat, with more topping. 112 g, 500 kcal, 1,590 mg sodium."},
    points:{
      ko:["김치사발면을 큰사발로","큰컵이라 면과 건더기가 넉넉하다","112g 500kcal·나트륨 1,590mg"],
      en:["Kimchi sabal in a big bowl","A big cup with more noodle and topping","112 g, 500 kcal, 1,590 mg sodium"]},
    reviews:[
      {u:"가성비헌터", s:5, sp:3, t:{ko:"국물이 진해서 마지막 한 숟가락까지 먹게 돼요.",en:"The broth is deep enough that I finish every spoonful."}},
      {u:"신상헌터", s:5, sp:2, t:{ko:"숙취 있는 아침에 딱이에요. 속이 좀 편해져요.",en:"Just right the morning after; it settles the stomach."}},
      {u:"해물러버", s:4, sp:3, t:{ko:"건더기가 생각보다 넉넉해서 좋았어요.",en:"More topping than I expected."}}
    ]
  },
  {
    id:"chal-bibim", name:{ko:"찰비빔면",en:"Chal Bibimmyeon"}, brand:{ko:"농심",en:"Nongshim"},
    cat:"mix", formats:["bag"],
    posterUrl:"images/chal-bibim.jpg",
    posterFrom:"메가마트 제품컷", posterFit:"contain",
    tone:"#D2452F",
    taste:{heat: 2, salt: 3, savor: 3, nutty: 2, sweet: 4, body: 3, noodle: 3, arom: 3},
    price:{bag:955, cup:null},
    desc:{ko:"찹쌀을 넣어 면을 찰지게 만든 비빔면. 새콤달콤한 양념에 고추장이 더해져 매운맛이 은근히 올라온다. 130g 560kcal·나트륨 1,190mg.",
          en:"A bibimmyeon with glutinous rice for a stickier noodle; sweet-sour sauce with gochujang heat underneath. 130 g, 560 kcal, 1,190 mg sodium."},
    points:{
      ko:["찹쌀을 넣어 면이 찰진 비빔면","봉지면이라 국물 양을 조절할 수 있다","130g 560kcal·나트륨 1,190mg"],
      en:["A bibimmyeon with glutinous rice in the noodle","A bag noodle, so you control the broth","130 g, 560 kcal, 1,190 mg sodium"]},
    reviews:[
      {u:"치즈한장", s:3, sp:2, t:{ko:"면이 불기 전에 빨리 비벼야 해요.",en:"Toss it fast before the noodle softens."}},
      {u:"비빔면덕후", s:4, sp:1, t:{ko:"매운맛은 생각보다 약해요.",en:"Less heat than I expected."}},
      {u:"아이엄마", s:5, sp:2, t:{ko:"한 번 먹으면 다음 날 또 생각나요.",en:"I think about it again the next day."}}
    ]
  },
  {
    id:"shinbokgeti-big", name:{ko:"신볶게티 큰사발면",en:"Shin Bokgeti Big Bowl"}, brand:{ko:"농심",en:"Nongshim"},
    cat:"mix", formats:["cup"],
    posterUrl:"images/shinbokgeti-big.jpg",
    posterFrom:"메가마트 제품컷", posterFit:"contain",
    tone:"#6B2A18",
    taste:{heat: 3, salt: 4, savor: 5, nutty: 4, sweet: 4, body: 4, noodle: 4, arom: 2},
    price:{bag:null, cup:1480},
    desc:{ko:"신라면의 매운맛과 짜파게티의 짜장을 한 사발에 담았다. 짜장 단맛 뒤에 고추 매운맛이 따라온다. 107g 480kcal·나트륨 1,230mg.",
          en:"Shin Ramyun heat and Jjapagetti black-bean sauce in one bowl: sweetness first, chili after. 107 g, 480 kcal, 1,230 mg sodium."},
    points:{
      ko:["신라면과 짜파게티의 합체를 사발로","큰컵이라 면과 건더기가 넉넉하다","107g 480kcal·나트륨 1,230mg"],
      en:["Shin Ramyun meets Jjapagetti in a bowl","A big cup with more noodle and topping","107 g, 480 kcal, 1,230 mg sodium"]},
    reviews:[
      {u:"위가약한사람", s:3, sp:3, t:{ko:"면이 불기 전에 빨리 비벼야 해요.",en:"Toss it fast before the noodle softens."}},
      {u:"캠핑요리사", s:4, sp:3, t:{ko:"고추장을 조금 더 넣으면 딱 좋아요.",en:"A little more gochujang makes it right."}},
      {u:"파스타러", s:5, sp:3, t:{ko:"비비는 재미가 있어요. 소스 양 조절이 중요해요.",en:"Tossing it is half the fun; sauce amount matters."}}
    ]
  },
  {
    id:"pasta-bolognese", name:{ko:"파스타랑 볼로네제",en:"Pastarang Bolognese"}, brand:{ko:"농심",en:"Nongshim"},
    cat:"stir", formats:["bag"],
    posterUrl:"images/pasta-bolognese.jpg",
    posterFrom:"메가마트 제품컷", posterFit:"contain",
    tone:"#9B3A2A",
    taste:{heat: 1, salt: 3, savor: 4, nutty: 3, sweet: 2, body: 4, noodle: 4, arom: 3},
    price:{bag:3680, cup:null},
    desc:{ko:"굵은 면을 볶아 토마토·고기 소스에 버무리는 파스타형 라면. 산미와 고기 감칠맛이 앞서고 매운맛은 없다. 180g 480kcal·나트륨 1,430mg.",
          en:"Thick noodles stir-fried in tomato-and-meat sauce: acidity and meaty depth, no heat. 180 g, 480 kcal, 1,430 mg sodium."},
    points:{
      ko:["볶아 먹는 볼로네제 파스타 라면","봉지면이라 국물 양을 조절할 수 있다","180g 480kcal·나트륨 1,430mg"],
      en:["A bolognese pasta you stir-fry","A bag noodle, so you control the broth","180 g, 480 kcal, 1,430 mg sodium"]},
    reviews:[
      {u:"숙취엔라면", s:5, sp:1, t:{ko:"물 버리는 선이 있어서 조리하기 편해요.",en:"The drain line makes it easy to cook."}},
      {u:"면요리연구가", s:4, sp:1, t:{ko:"큰컵이라 한 끼로 충분했어요.",en:"The big cup was enough for a meal."}},
      {u:"편의점단골", s:4, sp:1, t:{ko:"양이 적어서 간식으로 먹기 좋아요.",en:"Small enough for a snack."}}
    ]
  },
  {
    id:"pasta-mushroom", name:{ko:"파스타랑 버섯크림",en:"Pastarang Mushroom Cream"}, brand:{ko:"농심",en:"Nongshim"},
    cat:"stir", formats:["bag"],
    posterUrl:"images/pasta-mushroom.jpg",
    posterFrom:"메가마트 제품컷", posterFit:"contain",
    tone:"#8A7A5C",
    taste:{heat: 1, salt: 3, savor: 4, nutty: 3, sweet: 2, body: 4, noodle: 4, arom: 3},
    price:{bag:3680, cup:null},
    desc:{ko:"버섯 향이 진한 크림 소스에 굵은 면을 버무린다. 크림의 부드러움과 버섯의 구수함이 중심이다. 179g 465kcal·나트륨 1,100mg.",
          en:"Thick noodles in a deeply mushroomy cream sauce: soft cream with earthy mushroom at the centre. 179 g, 465 kcal, 1,100 mg sodium."},
    points:{
      ko:["버섯크림에 버무리는 파스타 라면","봉지면이라 국물 양을 조절할 수 있다","179g 465kcal·나트륨 1,100mg"],
      en:["Pasta ramen tossed in mushroom cream","A bag noodle, so you control the broth","179 g, 465 kcal, 1,100 mg sodium"]},
    reviews:[
      {u:"혼밥러", s:4, sp:1, t:{ko:"양이 적어서 간식으로 먹기 좋아요.",en:"Small enough for a snack."}},
      {u:"밤참러", s:5, sp:1, t:{ko:"물 버리는 선이 있어서 조리하기 편해요.",en:"The drain line makes it easy to cook."}},
      {u:"라면일기", s:4, sp:1, t:{ko:"큰컵이라 한 끼로 충분했어요.",en:"The big cup was enough for a meal."}}
    ]
  },
  {
    id:"pasta-aglio", name:{ko:"파스타랑 알리오올리오",en:"Pastarang Aglio Olio"}, brand:{ko:"농심",en:"Nongshim"},
    cat:"stir", formats:["bag"],
    posterUrl:"images/pasta-aglio.jpg",
    posterFrom:"메가마트 제품컷", posterFit:"contain",
    tone:"#B59A44",
    taste:{heat: 2, salt: 3, savor: 4, nutty: 3, sweet: 2, body: 4, noodle: 4, arom: 3},
    price:{bag:3680, cup:null},
    desc:{ko:"마늘과 기름으로 볶아내는 알리오올리오형. 마늘 향과 고추의 알싸함이 살아 있고 국물은 없다. 128g 605kcal·나트륨 1,100mg.",
          en:"A garlic-and-oil pasta ramen: garlic aroma with a chili prickle, and no broth at all. 128 g, 605 kcal, 1,100 mg sodium."},
    points:{
      ko:["마늘·기름으로 볶는 알리오올리오","봉지면이라 국물 양을 조절할 수 있다","128g 605kcal·나트륨 1,100mg"],
      en:["A garlic-and-oil pasta ramen","A bag noodle, so you control the broth","128 g, 605 kcal, 1,100 mg sodium"]},
    reviews:[
      {u:"맵찜이", s:4, sp:2, t:{ko:"큰컵이라 한 끼로 충분했어요.",en:"The big cup was enough for a meal."}},
      {u:"주말요리사", s:4, sp:2, t:{ko:"양이 적어서 간식으로 먹기 좋아요.",en:"Small enough for a snack."}},
      {u:"국물한모금", s:5, sp:2, t:{ko:"물 버리는 선이 있어서 조리하기 편해요.",en:"The drain line makes it easy to cook."}}
    ]
  },
  {
    id:"memil-soba", name:{ko:"시원한 메밀소바",en:"Cold Memil Soba"}, brand:{ko:"농심",en:"Nongshim"},
    cat:"mix", formats:["bag"],
    posterUrl:"images/memil-soba.jpg", posterFrom:"농심몰", posterFit:"contain",
    tone:"#7C8B5A",
    taste:{heat: 1, salt: 3, savor: 3, nutty: 2, sweet: 4, body: 3, noodle: 4, arom: 2},
    price:{bag:null, cup:null},
    desc:{ko:"메밀을 넣은 면을 찬물에 헹궈 간장 베이스 소스에 담그는 소바. 시원하고 짭짤하며 매운맛은 없다. 127g 380kcal·나트륨 1,500mg.",
          en:"Buckwheat noodles rinsed cold and dipped in soy-based sauce: cool, salty, no heat. 127 g, 380 kcal, 1,500 mg sodium."},
    points:{
      ko:["찬물에 헹궈 먹는 메밀소바","봉지면이라 국물 양을 조절할 수 있다","127g 380kcal·나트륨 1,500mg"],
      en:["Buckwheat soba rinsed cold","A bag noodle, so you control the broth","127 g, 380 kcal, 1,500 mg sodium"]},
    reviews:[
      {u:"면치기장인", s:4, sp:1, t:{ko:"찬물에 헹구면 면이 더 쫄깃해져요.",en:"A cold rinse makes the noodle chewier."}},
      {u:"야식탐험가", s:4, sp:1, t:{ko:"밥에 얹어 먹어도 맛있어요.",en:"Good over rice too."}},
      {u:"국물파", s:4, sp:1, t:{ko:"고추장을 조금 더 넣으면 딱 좋아요.",en:"A little more gochujang makes it right."}}
    ]
  },
  {
    id:"budae-bag", name:{ko:"보글보글 부대찌개면",en:"Budae Jjigae Ramyeon"}, brand:{ko:"농심",en:"Nongshim"},
    cat:"soup", formats:["bag"],
    posterUrl:"images/budae-bag.jpg", posterFrom:"농심몰", posterFit:"contain",
    tone:"#B33A28",
    taste:{heat: 3, salt: 4, savor: 4, nutty: 3, sweet: 2, body: 4, noodle: 3, arom: 2},
    price:{bag:null, cup:null},
    desc:{ko:"햄·소시지·김치를 넣은 부대찌개 국물을 라면으로 옮겼다. 얼큰하고 짭짤한 국물에 건더기가 많다. 127g 545kcal·나트륨 1,850mg.",
          en:"Budae jjigae broth with ham, sausage and kimchi turned into ramen: spicy, salty, generously topped. 127 g, 545 kcal, 1,850 mg sodium."},
    points:{
      ko:["부대찌개를 라면으로 끓이는 판","봉지면이라 국물 양을 조절할 수 있다","127g 545kcal·나트륨 1,850mg"],
      en:["Budae jjigae as a ramen","A bag noodle, so you control the broth","127 g, 545 kcal, 1,850 mg sodium"]},
    reviews:[
      {u:"컵라면러", s:4, sp:3, t:{ko:"건더기가 생각보다 넉넉해서 좋았어요.",en:"More topping than I expected."}},
      {u:"자취요리사", s:5, sp:3, t:{ko:"국물이 진해서 마지막 한 숟가락까지 먹게 돼요.",en:"The broth is deep enough that I finish every spoonful."}},
      {u:"매운맛연구소", s:5, sp:2, t:{ko:"숙취 있는 아침에 딱이에요. 속이 좀 편해져요.",en:"Just right the morning after; it settles the stomach."}}
    ]
  },
  {
    id:"budae-big", name:{ko:"보글보글 부대찌개 큰사발",en:"Budae Jjigae Big Bowl"}, brand:{ko:"농심",en:"Nongshim"},
    cat:"soup", formats:["cup"],
    posterUrl:"images/budae-big.jpg",
    posterFrom:"판매처 제품컷", posterFit:"contain",
    tone:"#A83226",
    taste:{heat: 3, salt: 4, savor: 4, nutty: 3, sweet: 2, body: 4, noodle: 3, arom: 2},
    price:{bag:null, cup:null},
    desc:{ko:"부대찌개면을 109g 큰사발로. 김치와 햄 건더기가 들어가 국물이 얼큰하고 진하다. 109g 480kcal·나트륨 1,690mg.",
          en:"Budae Jjigae Ramyeon in a 109 g bowl: kimchi and ham in a hot, deep broth. 109 g, 480 kcal, 1,690 mg sodium."},
    points:{
      ko:["부대찌개를 큰사발로","큰컵이라 면과 건더기가 넉넉하다","109g 480kcal·나트륨 1,690mg"],
      en:["Budae jjigae in a big bowl","A big cup with more noodle and topping","109 g, 480 kcal, 1,690 mg sodium"]},
    reviews:[
      {u:"가성비헌터", s:5, sp:2, t:{ko:"숙취 있는 아침에 딱이에요. 속이 좀 편해져요.",en:"Just right the morning after; it settles the stomach."}},
      {u:"신상헌터", s:4, sp:3, t:{ko:"건더기가 생각보다 넉넉해서 좋았어요.",en:"More topping than I expected."}},
      {u:"해물러버", s:5, sp:3, t:{ko:"국물이 진해서 마지막 한 숟가락까지 먹게 돼요.",en:"The broth is deep enough that I finish every spoonful."}}
    ]
  },
  {
    id:"yachae", name:{ko:"야채라면",en:"Yachae Ramyeon"}, brand:{ko:"농심",en:"Nongshim"},
    cat:"soup", formats:["bag"],
    posterUrl:"images/yachae.jpg",
    posterFrom:"메가마트 제품컷", posterFit:"contain",
    tone:"#5E8C3A",
    taste:{heat: 1, salt: 3, savor: 4, nutty: 2, sweet: 1, body: 3, noodle: 3, arom: 2},
    price:{bag:1595, cup:null},
    desc:{ko:"건조 채소를 넣어 국물이 맑고 담백한 라면. 기름기가 적고 매운맛이 거의 없어 부담 없이 먹는다. 100g 350kcal·나트륨 1,640mg.",
          en:"Dried vegetables make this a clear, light ramen: low oil, almost no heat. 100 g, 350 kcal, 1,640 mg sodium."},
    points:{
      ko:["채소를 넣어 가볍게 끓이는 라면","봉지면이라 국물 양을 조절할 수 있다","100g 350kcal·나트륨 1,640mg"],
      en:["A light ramen built on vegetables","A bag noodle, so you control the broth","100 g, 350 kcal, 1,640 mg sodium"]},
    reviews:[
      {u:"치즈한장", s:4, sp:1, t:{ko:"면이 적당히 불어서 좋아요. 계란 하나 넣으면 더 좋아져요.",en:"The noodle softens just right; an egg makes it better."}},
      {u:"비빔면덕후", s:4, sp:1, t:{ko:"파나 청양고추를 조금 더 넣으면 훨씬 좋아요.",en:"A little extra scallion or cheongyang chili lifts it."}},
      {u:"아이엄마", s:4, sp:1, t:{ko:"건더기가 생각보다 넉넉해서 좋았어요.",en:"More topping than I expected."}}
    ]
  },
  {
    id:"modum-haemul", name:{ko:"모듬 해물탕면",en:"Modum Haemultangmyeon"}, brand:{ko:"농심",en:"Nongshim"},
    cat:"soup", formats:["bag"],
    posterUrl:"images/modum-haemul.jpg",
    posterFrom:"판매처 제품컷", posterFit:"contain",
    tone:"#2B6E8A",
    taste:{heat: 3, salt: 4, savor: 4, nutty: 2, sweet: 1, body: 4, noodle: 3, arom: 3},
    price:{bag:null, cup:null},
    desc:{ko:"오징어·새우·홍합 등 여러 해물을 모아 끓인 해물탕형 라면. 국물이 시원하고 얼큰하다. 125g 530kcal·나트륨 1,700mg.",
          en:"A haemultang-style ramen with squid, shrimp and clam: clean broth with a spicy edge. 125 g, 530 kcal, 1,700 mg sodium."},
    points:{
      ko:["여러 해물을 모은 해물탕 국물","봉지면이라 국물 양을 조절할 수 있다","125g 530kcal·나트륨 1,700mg"],
      en:["A seafood hot-pot broth with mixed catch","A bag noodle, so you control the broth","125 g, 530 kcal, 1,700 mg sodium"]},
    reviews:[
      {u:"위가약한사람", s:4, sp:3, t:{ko:"건더기가 생각보다 넉넉해서 좋았어요.",en:"More topping than I expected."}},
      {u:"캠핑요리사", s:5, sp:3, t:{ko:"국물이 진해서 마지막 한 숟가락까지 먹게 돼요.",en:"The broth is deep enough that I finish every spoonful."}},
      {u:"파스타러", s:5, sp:2, t:{ko:"숙취 있는 아침에 딱이에요. 속이 좀 편해져요.",en:"Just right the morning after; it settles the stomach."}}
    ]
  },
  {
    id:"teuk-yukgaejang-big", name:{ko:"특육개장 큰사발",en:"Teuk Yukgaejang Big Bowl"}, brand:{ko:"농심",en:"Nongshim"},
    cat:"soup", formats:["cup"],
    tone:"#8C2A1E",
    taste:{heat: 4, salt: 4, savor: 4, nutty: 3, sweet: 2, body: 4, noodle: 3, arom: 2},
    price:{bag:null, cup:null},
    desc:{ko:"육개장 큰사발에 고기와 채소를 더한 특육개장. 고추 매운맛과 국물의 진함이 한 단계 올라간다. 103g 460kcal·나트륨 1,570mg.",
          en:"Yukgaejang with extra meat and vegetables: more chili heat and a deeper broth. 103 g, 460 kcal, 1,570 mg sodium."},
    points:{
      ko:["고기와 채소를 더 넣은 육개장","큰컵이라 면과 건더기가 넉넉하다","103g 460kcal·나트륨 1,570mg"],
      en:["Yukgaejang with more meat and vegetables","A big cup with more noodle and topping","103 g, 460 kcal, 1,570 mg sodium"]},
    reviews:[
      {u:"숙취엔라면", s:5, sp:3, t:{ko:"숙취 있는 아침에 딱이에요. 속이 좀 편해져요.",en:"Just right the morning after; it settles the stomach."}},
      {u:"면요리연구가", s:4, sp:4, t:{ko:"건더기가 생각보다 넉넉해서 좋았어요.",en:"More topping than I expected."}},
      {u:"편의점단골", s:3, sp:4, t:{ko:"한 끼로는 양이 살짝 아쉬워요. 밥을 조금 말았어요.",en:"A bit light for a meal; I added some rice."}}
    ]
  },
  {
    id:"hururuk-guksu", name:{ko:"후루룩 국수",en:"Hururuk Guksu"}, brand:{ko:"농심",en:"Nongshim"},
    cat:"soup", formats:["bag"],
    posterUrl:"images/hururuk-guksu.jpg",
    posterFrom:"농심몰 제품컷", posterFit:"contain",
    tone:"#C9B27A",
    taste:{heat: 1, salt: 3, savor: 4, nutty: 2, sweet: 1, body: 3, noodle: 3, arom: 2},
    price:{bag:null, cup:null},
    desc:{ko:"가는 면을 맑은 국물에 말아 먹는 국수형 라면. 짭짤한 간장 국물에 파와 김 고명이 어울린다. 92g 320kcal·나트륨 1,720mg.",
          en:"Thin noodles in a clear soy broth, the instant take on janchi-guksu. 92 g, 320 kcal, 1,720 mg sodium."},
    points:{
      ko:["가볍게 후루룩 넘기는 잔치국수형","봉지면이라 국물 양을 조절할 수 있다","92g 320kcal·나트륨 1,720mg"],
      en:["A light noodle soup you slurp down","A bag noodle, so you control the broth","92 g, 320 kcal, 1,720 mg sodium"]},
    reviews:[
      {u:"혼밥러", s:5, sp:1, t:{ko:"국물이 진해서 마지막 한 숟가락까지 먹게 돼요.",en:"The broth is deep enough that I finish every spoonful."}},
      {u:"밤참러", s:5, sp:1, t:{ko:"숙취 있는 아침에 딱이에요. 속이 좀 편해져요.",en:"Just right the morning after; it settles the stomach."}},
      {u:"라면일기", s:4, sp:1, t:{ko:"나트륨이 높은 편이라 국물은 반만 먹습니다.",en:"Sodium runs high, so I drink only half the broth."}}
    ]
  },
  {
    id:"hururuk-kalguksu", name:{ko:"후루룩 칼국수",en:"Hururuk Kalguksu"}, brand:{ko:"농심",en:"Nongshim"},
    cat:"soup", formats:["bag"],
    posterUrl:"images/hururuk-kalguksu.jpg",
    posterFrom:"농심몰 제품컷", posterFit:"contain",
    tone:"#D0B880",
    taste:{heat: 1, salt: 3, savor: 4, nutty: 2, sweet: 1, body: 3, noodle: 3, arom: 2},
    price:{bag:null, cup:null},
    desc:{ko:"납작한 면을 맑은 국물에 끓이는 칼국수형. 국물이 담백하고 면이 부드러워 아이도 먹기 좋다. 97g 335kcal·나트륨 1,540mg.",
          en:"Flat noodles in a clear broth: mild soup and a soft noodle that suits children. 97 g, 335 kcal, 1,540 mg sodium."},
    points:{
      ko:["납작한 면의 칼국수형 라면","봉지면이라 국물 양을 조절할 수 있다","97g 335kcal·나트륨 1,540mg"],
      en:["Flat-noodle kalguksu, instant style","A bag noodle, so you control the broth","97 g, 335 kcal, 1,540 mg sodium"]},
    reviews:[
      {u:"맵찜이", s:4, sp:1, t:{ko:"건더기가 생각보다 넉넉해서 좋았어요.",en:"More topping than I expected."}},
      {u:"주말요리사", s:4, sp:1, t:{ko:"맵지 않아서 아이도 같이 먹었어요.",en:"Not spicy, so my kid ate it too."}},
      {u:"국물한모금", s:3, sp:1, t:{ko:"면이 조금 빨리 불어서 빨리 먹어야 해요.",en:"The noodle softens fast, so eat it quickly."}}
    ]
  },
  {
    id:"hururuk-miyeok", name:{ko:"후루룩쌀국수 미역국",en:"Hururuk Rice Noodle Miyeokguk"}, brand:{ko:"농심",en:"Nongshim"},
    cat:"soup", formats:["bag"],
    posterUrl:"images/hururuk-miyeok.jpg",
    posterFrom:"농심몰 제품컷", posterFit:"contain",
    tone:"#4C6B3C",
    taste:{heat: 1, salt: 3, savor: 3, nutty: 1, sweet: 1, body: 2, noodle: 3, arom: 2},
    price:{bag:null, cup:null},
    desc:{ko:"쌀국수 면을 미역국 국물에 끓인다. 미역 향과 참기름 향이 나고 면이 가벼워 아침에 먹기 좋다. 74g 265kcal·나트륨 1,300mg.",
          en:"Rice noodles in seaweed soup: seaweed and sesame aroma, a light noodle for breakfast. 74 g, 265 kcal, 1,300 mg sodium."},
    points:{
      ko:["쌀국수로 끓이는 미역국","봉지면이라 국물 양을 조절할 수 있다","74g 265kcal·나트륨 1,300mg"],
      en:["Seaweed soup made with rice noodles","A bag noodle, so you control the broth","74 g, 265 kcal, 1,300 mg sodium"]},
    reviews:[
      {u:"면치기장인", s:5, sp:1, t:{ko:"숙취 있는 아침에 딱이에요. 속이 좀 편해져요.",en:"Just right the morning after; it settles the stomach."}},
      {u:"야식탐험가", s:4, sp:1, t:{ko:"나트륨이 높은 편이라 국물은 반만 먹습니다.",en:"Sodium runs high, so I drink only half the broth."}},
      {u:"국물파", s:3, sp:1, t:{ko:"한 끼로는 양이 살짝 아쉬워요. 밥을 조금 말았어요.",en:"A bit light for a meal; I added some rice."}}
    ]
  },
  {
    id:"hururuk-beef", name:{ko:"후루룩쌀국수 소고기장국",en:"Hururuk Rice Noodle Beef Soup"}, brand:{ko:"농심",en:"Nongshim"},
    cat:"soup", formats:["bag"],
    posterUrl:"images/hururuk-beef.jpg", posterFrom:"농심몰", posterFit:"contain",
    tone:"#6B4A32",
    taste:{heat: 1, salt: 3, savor: 3, nutty: 1, sweet: 1, body: 2, noodle: 3, arom: 2},
    price:{bag:null, cup:null},
    desc:{ko:"간장 베이스 소고기장국에 쌀국수 면을 넣었다. 짭짤하고 구수한 국물에 면이 부드럽다. 73g 265kcal·나트륨 1,300mg.",
          en:"Rice noodles in a soy-based beef soup: salty, savoury broth with a tender noodle. 73 g, 265 kcal, 1,300 mg sodium."},
    points:{
      ko:["소고기장국에 쌀국수를","봉지면이라 국물 양을 조절할 수 있다","73g 265kcal·나트륨 1,300mg"],
      en:["Rice noodles in a beef soy soup","A bag noodle, so you control the broth","73 g, 265 kcal, 1,300 mg sodium"]},
    reviews:[
      {u:"컵라면러", s:4, sp:1, t:{ko:"맵지 않아서 아이도 같이 먹었어요.",en:"Not spicy, so my kid ate it too."}},
      {u:"자취요리사", s:3, sp:1, t:{ko:"면이 조금 빨리 불어서 빨리 먹어야 해요.",en:"The noodle softens fast, so eat it quickly."}},
      {u:"매운맛연구소", s:4, sp:1, t:{ko:"면이 적당히 불어서 좋아요. 계란 하나 넣으면 더 좋아져요.",en:"The noodle softens just right; an egg makes it better."}}
    ]
  },
  {
    id:"saengsaeng-udon-bowl", name:{ko:"생생우동 용기",en:"Saengsaeng Udon Bowl"}, brand:{ko:"농심",en:"Nongshim"},
    cat:"soup", formats:["cup"],
    posterUrl:"images/saengsaeng-udon-bowl.jpg", posterFrom:"농심몰", posterFit:"contain",
    tone:"#3C7A9A",
    taste:{heat: 1, salt: 3, savor: 4, nutty: 3, sweet: 2, body: 3, noodle: 4, arom: 2},
    price:{bag:null, cup:null},
    desc:{ko:"생면 우동을 용기에 담아 끓는 물만 부으면 되는 제품. 면이 굵고 쫄깃하며 가쓰오 국물이 진하다. 276g 420kcal·나트륨 1,760mg.",
          en:"Fresh udon in a bowl: just add boiling water. Thick, chewy noodles in a deep bonito broth. 276 g, 420 kcal, 1,760 mg sodium."},
    points:{
      ko:["생면 우동을 용기에 담아","큰컵이라 면과 건더기가 넉넉하다","276g 420kcal·나트륨 1,760mg"],
      en:["Fresh udon in a container","A big cup with more noodle and topping","276 g, 420 kcal, 1,760 mg sodium"]},
    reviews:[
      {u:"가성비헌터", s:4, sp:1, t:{ko:"나트륨이 높은 편이라 국물은 반만 먹습니다.",en:"Sodium runs high, so I drink only half the broth."}},
      {u:"신상헌터", s:3, sp:1, t:{ko:"한 끼로는 양이 살짝 아쉬워요. 밥을 조금 말았어요.",en:"A bit light for a meal; I added some rice."}},
      {u:"해물러버", s:4, sp:1, t:{ko:"가격 생각하면 자주 사게 되는 맛이에요.",en:"For the price, I keep coming back."}}
    ]
  },
  {
    id:"saeng-yakki-teriyaki", name:{ko:"생생야끼우동 데리야끼맛",en:"Saeng Yakki Udon Teriyaki"}, brand:{ko:"농심",en:"Nongshim"},
    cat:"stir", formats:["cup"],
    posterUrl:"images/saeng-yakki-teriyaki.jpg", posterFrom:"농심몰", posterFit:"contain",
    tone:"#7A4A2A",
    taste:{heat: 1, salt: 3, savor: 3, nutty: 2, sweet: 4, body: 3, noodle: 4, arom: 3},
    price:{bag:null, cup:null},
    desc:{ko:"생면 우동을 데리야끼 소스에 볶아 먹는다. 단짠 소스가 면에 코팅되고 채소가 들어간다. 251g 475kcal·나트륨 1,150mg.",
          en:"Fresh udon stir-fried in teriyaki sauce: sweet-salty glaze coating the noodles, with vegetables. 251 g, 475 kcal, 1,150 mg sodium."},
    points:{
      ko:["데리야끼 소스에 볶는 우동","큰컵이라 면과 건더기가 넉넉하다","251g 475kcal·나트륨 1,150mg"],
      en:["Udon tossed in teriyaki sauce","A big cup with more noodle and topping","251 g, 475 kcal, 1,150 mg sodium"]},
    reviews:[
      {u:"치즈한장", s:4, sp:1, t:{ko:"큰컵이라 한 끼로 충분했어요.",en:"The big cup was enough for a meal."}},
      {u:"비빔면덕후", s:4, sp:1, t:{ko:"양이 적어서 간식으로 먹기 좋아요.",en:"Small enough for a snack."}},
      {u:"아이엄마", s:5, sp:1, t:{ko:"물 버리는 선이 있어서 조리하기 편해요.",en:"The drain line makes it easy to cook."}}
    ]
  },
  {
    id:"saeng-yakki-hot", name:{ko:"생생야끼우동 화끈한맛",en:"Saeng Yakki Udon Spicy"}, brand:{ko:"농심",en:"Nongshim"},
    cat:"stir", formats:["cup"],
    posterUrl:"images/saeng-yakki-hot.jpg", posterFrom:"농심몰", posterFit:"contain",
    tone:"#B03A24",
    taste:{heat: 4, salt: 3, savor: 3, nutty: 2, sweet: 4, body: 3, noodle: 4, arom: 3},
    price:{bag:null, cup:null},
    desc:{ko:"생면 우동을 고추 양념에 볶는 화끈한맛. 굵은 면에 매운 소스가 붙어 씹을수록 매운맛이 올라온다. 251g 450kcal·나트륨 1,320mg.",
          en:"Fresh udon in a chili-forward stir-fry: the heat builds as you chew the thick noodles. 251 g, 450 kcal, 1,320 mg sodium."},
    points:{
      ko:["고추를 더한 매운 야끼우동","큰컵이라 면과 건더기가 넉넉하다","251g 450kcal·나트륨 1,320mg"],
      en:["Spicy yaki udon with extra chili","A big cup with more noodle and topping","251 g, 450 kcal, 1,320 mg sodium"]},
    reviews:[
      {u:"위가약한사람", s:3, sp:4, t:{ko:"소스가 조금 짜서 다 넣지 않았어요.",en:"The sauce is a bit salty, so I used less."}},
      {u:"캠핑요리사", s:4, sp:4, t:{ko:"양이 적어서 간식으로 먹기 좋아요.",en:"Small enough for a snack."}},
      {u:"파스타러", s:5, sp:4, t:{ko:"물 버리는 선이 있어서 조리하기 편해요.",en:"The drain line makes it easy to cook."}}
    ]
  },
  {
    id:"jjapagetti-black-sabal", name:{ko:"짜파게티 더블랙 사발",en:"Jjapagetti The Black Bowl"}, brand:{ko:"농심",en:"Nongshim"},
    cat:"jjajang", formats:["cup"],
    posterUrl:"images/jjapagetti-black-sabal.jpg", posterFrom:"농심몰", posterFit:"contain",
    tone:"#221A14",
    taste:{heat: 1, salt: 4, savor: 5, nutty: 4, sweet: 4, body: 4, noodle: 4, arom: 2},
    price:{bag:null, cup:null},
    desc:{ko:"짜파게티 더블랙을 90g 사발로. 춘장을 진하게 넣어 봉지보다 짜장 맛이 묵직하고 면이 굵다. 90g 365kcal.",
          en:"Jjapagetti The Black in a 90 g bowl: heavier chunjang and a thicker noodle than the bag. 90 g, 365 kcal."},
    points:{
      ko:["더블랙 짜장을 사발로","컵 하나로 바로 끓인다","90g 365kcal"],
      en:["Double-black jjajang in a bowl","One cup, no pot needed","90 g, 365 kcal"]},
    reviews:[
      {u:"숙취엔라면", s:5, sp:1, t:{ko:"춘장 향이 진하고 달큰해요.",en:"Deep chunjang aroma, sweet and savoury."}},
      {u:"면요리연구가", s:4, sp:1, t:{ko:"파와 계란을 곁들이면 훨씬 좋아요.",en:"Scallion and egg make it much better."}},
      {u:"편의점단골", s:5, sp:1, t:{ko:"밥에 얹어 먹으면 두 그릇이에요.",en:"Over rice it becomes two bowls."}}
    ]
  },
  {
    id:"sacheon-jjapagetti-big", name:{ko:"사천짜파게티 큰사발",en:"Sacheon Jjapagetti Big Bowl"}, brand:{ko:"농심",en:"Nongshim"},
    cat:"jjajang", formats:["cup"],
    posterUrl:"images/sacheon-jjapagetti-big.jpg", posterFrom:"농심몰", posterFit:"contain",
    tone:"#7A2A1C",
    taste:{heat: 2, salt: 4, savor: 5, nutty: 4, sweet: 4, body: 4, noodle: 4, arom: 2},
    price:{bag:null, cup:null},
    desc:{ko:"사천짜파게티를 115g 큰사발로. 짜장의 단맛에 사천 고추의 알싸함이 더해져 뒤끝이 칼칼하다. 115g 535kcal·나트륨 1,010mg.",
          en:"Sacheon Jjapagetti in a 115 g bowl: jjajang sweetness with a Sichuan pepperish finish. 115 g, 535 kcal, 1,010 mg sodium."},
    points:{
      ko:["매콤한 사천짜장을 사발로","큰컵이라 면과 건더기가 넉넉하다","115g 535kcal·나트륨 1,010mg"],
      en:["Spicy Sacheon jjajang in a bowl","A big cup with more noodle and topping","115 g, 535 kcal, 1,010 mg sodium"]},
    reviews:[
      {u:"혼밥러", s:3, sp:2, t:{ko:"면이 굵어서 호불호가 갈릴 수 있어요.",en:"The thick noodle will divide people."}},
      {u:"밤참러", s:5, sp:2, t:{ko:"물 조절만 잘하면 진짜 짜장 같아요.",en:"Nail the water and it tastes like real jjajang."}},
      {u:"라면일기", s:3, sp:2, t:{ko:"소스가 조금 달아서 물을 조금 덜 넣었어요.",en:"A bit sweet, so I used less water."}}
    ]
  },
  {
    id:"jjawang-big", name:{ko:"짜왕 큰사발",en:"Jjawang Big Bowl"}, brand:{ko:"농심",en:"Nongshim"},
    cat:"jjajang", formats:["cup"],
    tone:"#2A1C14",
    taste:{heat: 1, salt: 4, savor: 5, nutty: 4, sweet: 4, body: 4, noodle: 4, arom: 2},
    price:{bag:null, cup:null},
    desc:{ko:"짜왕을 105g 큰사발로 담았다. 진한 춘장 소스와 굵은 면은 그대로고, 나트륨은 990mg으로 짜장 중 낮은 편이다. 105g 490kcal·나트륨 990mg.",
          en:"Jjawang in a 105 g bowl: the same deep chunjang and thick noodle, with sodium at 990 mg, low for jjajang. 105 g, 490 kcal, 990 mg sodium."},
    points:{
      ko:["짜왕을 큰사발로","큰컵이라 면과 건더기가 넉넉하다","105g 490kcal·나트륨 990mg"],
      en:["Jjawang in a big bowl","A big cup with more noodle and topping","105 g, 490 kcal, 990 mg sodium"]},
    reviews:[
      {u:"맵찜이", s:4, sp:1, t:{ko:"파와 계란을 곁들이면 훨씬 좋아요.",en:"Scallion and egg make it much better."}},
      {u:"주말요리사", s:5, sp:1, t:{ko:"밥에 얹어 먹으면 두 그릇이에요.",en:"Over rice it becomes two bowls."}},
      {u:"국물한모금", s:5, sp:1, t:{ko:"한 끼로 충분히 든든해요.",en:"Properly filling for a meal."}}
    ]
  },
  {
    id:"jjawang-geonmyeon", name:{ko:"짜왕 건면",en:"Jjawang Geonmyeon"}, brand:{ko:"농심",en:"Nongshim"},
    cat:"jjajang", formats:["bag"],
    posterUrl:"images/jjawang-geonmyeon.jpg",
    posterFrom:"에누리 판매처 제품컷", posterFit:"contain",
    tone:"#3A2A1E",
    taste:{heat: 1, salt: 4, savor: 5, nutty: 4, sweet: 4, body: 4, noodle: 4, arom: 2},
    price:{bag:null, cup:null},
    desc:{ko:"짜왕을 건면으로 만든 버전. 기름에 튀기지 않아 면이 담백하고 짜장 맛이 더 또렷하게 들린다. 119g 480kcal·나트륨 1,160mg.",
          en:"Jjawang with air-dried noodles instead of fried: a cleaner noodle that lets the jjajang read clearer. 119 g, 480 kcal, 1,160 mg sodium."},
    points:{
      ko:["짜왕을 기름에 안 튀긴 건면으로","봉지면이라 국물 양을 조절할 수 있다","119g 480kcal·나트륨 1,160mg"],
      en:["Jjawang with air-dried, not fried, noodles","A bag noodle, so you control the broth","119 g, 480 kcal, 1,160 mg sodium"]},
    reviews:[
      {u:"면치기장인", s:5, sp:1, t:{ko:"물 조절만 잘하면 진짜 짜장 같아요.",en:"Nail the water and it tastes like real jjajang."}},
      {u:"야식탐험가", s:3, sp:1, t:{ko:"소스가 조금 달아서 물을 조금 덜 넣었어요.",en:"A bit sweet, so I used less water."}},
      {u:"국물파", s:4, sp:1, t:{ko:"감자와 양파 건더기가 씹혀서 좋아요.",en:"Potato and onion give it something to chew."}}
    ]
  },
  {
    id:"neoguri-cup", name:{ko:"너구리 컵",en:"Neoguri Cup"}, brand:{ko:"농심",en:"Nongshim"},
    cat:"soup", formats:["cup"],
    posterUrl:"images/neoguri-cup.jpg", posterFrom:"농심몰", posterFit:"contain",
    tone:"#B02A1E",
    taste:{heat: 2, salt: 4, savor: 4, nutty: 2, sweet: 1, body: 4, noodle: 3, arom: 3},
    price:{bag:null, cup:null},
    desc:{ko:"너구리를 62g 작은 컵에 담았다. 다시마·미역 국물은 그대로지만 면이 가늘어 봉지와 식감이 다르다. 62g 280kcal·나트륨 940mg.",
          en:"Neoguri in a 62 g cup: the same kelp and seaweed broth, with a thinner noodle than the bag. 62 g, 280 kcal, 940 mg sodium."},
    points:{
      ko:["너구리를 작은 컵에","컵 하나로 바로 끓인다","62g 280kcal·나트륨 940mg"],
      en:["Neoguri in a small cup","One cup, no pot needed","62 g, 280 kcal, 940 mg sodium"]},
    reviews:[
      {u:"컵라면러", s:4, sp:2, t:{ko:"건더기가 생각보다 넉넉해서 좋았어요.",en:"More topping than I expected."}},
      {u:"자취요리사", s:4, sp:1, t:{ko:"맵지 않아서 아이도 같이 먹었어요.",en:"Not spicy, so my kid ate it too."}},
      {u:"매운맛연구소", s:3, sp:2, t:{ko:"면이 조금 빨리 불어서 빨리 먹어야 해요.",en:"The noodle softens fast, so eat it quickly."}}
    ]
  },
  {
    id:"neoguri-eolkeun", name:{ko:"얼큰한 너구리",en:"Eolkeun Neoguri"}, brand:{ko:"농심",en:"Nongshim"},
    cat:"soup", formats:["bag"],
    posterUrl:"images/neoguri-eolkeun.jpg",
    posterFrom:"메가마트 제품컷", posterFit:"contain",
    tone:"#A81F16",
    taste:{heat: 4, salt: 4, savor: 4, nutty: 2, sweet: 1, body: 4, noodle: 3, arom: 3},
    price:{bag:940, cup:null},
    desc:{ko:"너구리의 해물 국물에 고추를 더해 얼큰하게 만든 버전. 굵은 면과 다시마 건더기는 그대로다. 120g 490kcal·나트륨 1,760mg.",
          en:"Neoguri with extra chili: the same thick noodle and kelp, in a hotter seafood broth. 120 g, 490 kcal, 1,760 mg sodium."},
    points:{
      ko:["너구리 국물을 더 얼큰하게","봉지면이라 국물 양을 조절할 수 있다","120g 490kcal·나트륨 1,760mg"],
      en:["Neoguri with a hotter broth","A bag noodle, so you control the broth","120 g, 490 kcal, 1,760 mg sodium"]},
    reviews:[
      {u:"가성비헌터", s:3, sp:4, t:{ko:"면이 조금 빨리 불어서 빨리 먹어야 해요.",en:"The noodle softens fast, so eat it quickly."}},
      {u:"신상헌터", s:4, sp:3, t:{ko:"나트륨이 높은 편이라 국물은 반만 먹습니다.",en:"Sodium runs high, so I drink only half the broth."}},
      {u:"해물러버", s:4, sp:4, t:{ko:"파나 청양고추를 조금 더 넣으면 훨씬 좋아요.",en:"A little extra scallion or cheongyang chili lifts it."}}
    ]
  },
  {
    id:"bokkeum-neoguri-big", name:{ko:"볶음너구리 큰사발",en:"Bokkeum Neoguri Big Bowl"}, brand:{ko:"농심",en:"Nongshim"},
    cat:"stir", formats:["cup"],
    posterUrl:"images/bokkeum-neoguri-big.jpg",
    posterFrom:"판매처 제품컷", posterFit:"contain",
    tone:"#8C2A18",
    taste:{heat: 3, salt: 3, savor: 3, nutty: 2, sweet: 4, body: 3, noodle: 4, arom: 3},
    price:{bag:null, cup:null},
    desc:{ko:"너구리 특유의 해물 맛을 국물 없이 볶아낸 큰사발. 굵은 면에 매콤한 소스가 붙는다. 110g 515kcal·나트륨 1,090mg.",
          en:"Neoguri seafood flavour stir-fried without broth: thick noodles in a spicy sauce. 110 g, 515 kcal, 1,090 mg sodium."},
    points:{
      ko:["너구리를 볶아 먹는 큰사발","큰컵이라 면과 건더기가 넉넉하다","110g 515kcal·나트륨 1,090mg"],
      en:["Neoguri stir-fried in a big bowl","A big cup with more noodle and topping","110 g, 515 kcal, 1,090 mg sodium"]},
    reviews:[
      {u:"치즈한장", s:4, sp:3, t:{ko:"양이 적어서 간식으로 먹기 좋아요.",en:"Small enough for a snack."}},
      {u:"비빔면덕후", s:5, sp:3, t:{ko:"물 버리는 선이 있어서 조리하기 편해요.",en:"The drain line makes it easy to cook."}},
      {u:"아이엄마", s:4, sp:3, t:{ko:"큰컵이라 한 끼로 충분했어요.",en:"The big cup was enough for a meal."}}
    ]
  },
  {
    id:"jin-mild-bigcup", name:{ko:"진라면 순한맛 큰컵",en:"Jin Ramyun Mild Big Cup"}, brand:{ko:"오뚜기",en:"Ottogi"},
    cat:"soup", formats:["cup"],
    posterUrl:"images/jin-mild-bigcup.jpg", posterFrom:"롯데마트", posterFit:"contain",
    tone:"#1E3F7C",
    taste:{heat: 1, salt: 4, savor: 4, nutty: 3, sweet: 2, body: 4, noodle: 3, arom: 2},
    price:{bag:null, cup:1300},
    desc:{ko:"진라면 순한맛을 110g 큰컵에 담았다. 맵기를 거의 지운 고소한 국물과 부드러운 면이 그대로다. 110g 495kcal·나트륨 1,550mg.",
          en:"Mild Jin Ramyun in a 110 g cup: the nutty, nearly heat-free broth and soft noodle unchanged. 110 g, 495 kcal, 1,550 mg sodium."},
    points:{
      ko:["진라면 순한맛을 110g 큰컵으로","큰컵이라 면과 건더기가 넉넉하다","110g 495kcal·나트륨 1,550mg"],
      en:["Mild Jin Ramyun in a 110 g big cup","A big cup with more noodle and topping","110 g, 495 kcal, 1,550 mg sodium"]},
    reviews:[
      {u:"위가약한사람", s:4, sp:1, t:{ko:"나트륨이 높은 편이라 국물은 반만 먹습니다.",en:"Sodium runs high, so I drink only half the broth."}},
      {u:"캠핑요리사", s:3, sp:1, t:{ko:"한 끼로는 양이 살짝 아쉬워요. 밥을 조금 말았어요.",en:"A bit light for a meal; I added some rice."}},
      {u:"파스타러", s:4, sp:1, t:{ko:"가격 생각하면 자주 사게 되는 맛이에요.",en:"For the price, I keep coming back."}}
    ]
  },
  {
    id:"jin-spicy-smallcup", name:{ko:"진라면 매운맛 소컵",en:"Jin Ramyun Spicy Small Cup"}, brand:{ko:"오뚜기",en:"Ottogi"},
    cat:"soup", formats:["cup"],
    posterUrl:"images/jin-spicy-smallcup.jpg",
    posterFrom:"메가마트 제품컷", posterFit:"contain",
    tone:"#D8431C",
    taste:{heat: 3, salt: 4, savor: 4, nutty: 3, sweet: 2, body: 4, noodle: 3, arom: 2},
    price:{bag:null, cup:763},
    desc:{ko:"진라면 매운맛을 65g 소컵에 담았다. 100g당 나트륨이 봉지보다 높아 국물 간이 더 진하게 느껴진다. 65g 280kcal·나트륨 1,140mg.",
          en:"Spicy Jin Ramyun in a 65 g cup: sodium per 100 g runs higher than the bag, so the broth tastes saltier. 65 g, 280 kcal, 1,140 mg sodium."},
    points:{
      ko:["진라면 매운맛을 65g 소컵으로","컵 하나로 바로 끓인다","65g 280kcal·나트륨 1,140mg"],
      en:["Spicy Jin Ramyun in a 65 g cup","One cup, no pot needed","65 g, 280 kcal, 1,140 mg sodium"]},
    reviews:[
      {u:"숙취엔라면", s:5, sp:3, t:{ko:"국물이 진해서 마지막 한 숟가락까지 먹게 돼요.",en:"The broth is deep enough that I finish every spoonful."}},
      {u:"면요리연구가", s:5, sp:2, t:{ko:"숙취 있는 아침에 딱이에요. 속이 좀 편해져요.",en:"Just right the morning after; it settles the stomach."}},
      {u:"편의점단골", s:4, sp:3, t:{ko:"건더기가 생각보다 넉넉해서 좋았어요.",en:"More topping than I expected."}}
    ]
  },
  {
    id:"jinjjamppong-bigcup", name:{ko:"진짬뽕 큰컵",en:"Jin Jjamppong Big Cup"}, brand:{ko:"오뚜기",en:"Ottogi"},
    cat:"soup", formats:["cup"],
    posterUrl:"images/jinjjamppong-bigcup.jpg", posterFrom:"롯데마트", posterFit:"contain",
    tone:"#B5341F",
    taste:{heat: 4, salt: 4, savor: 4, nutty: 2, sweet: 1, body: 4, noodle: 3, arom: 3},
    price:{bag:null, cup:1980},
    desc:{ko:"진짬뽕을 115g 큰컵에 담았다. 불향과 해물 맛이 진한 국물에 면과 건더기가 넉넉하다. 115g 475kcal.",
          en:"Jin Jjamppong in a 115 g cup: wok aroma and seafood in a deep broth, with generous noodle and topping. 115 g, 475 kcal."},
    points:{
      ko:["진짬뽕을 115g 큰컵으로","큰컵이라 면과 건더기가 넉넉하다","115g 475kcal"],
      en:["Jin Jjamppong in a 115 g big cup","A big cup with more noodle and topping","115 g, 475 kcal"]},
    reviews:[
      {u:"혼밥러", s:4, sp:4, t:{ko:"파나 청양고추를 조금 더 넣으면 훨씬 좋아요.",en:"A little extra scallion or cheongyang chili lifts it."}},
      {u:"밤참러", s:4, sp:5, t:{ko:"매운맛이 은근히 올라와서 물을 옆에 두고 먹어요.",en:"The heat builds quietly; I keep water nearby."}},
      {u:"라면일기", s:5, sp:4, t:{ko:"국물이 진해서 마지막 한 숟가락까지 먹게 돼요.",en:"The broth is deep enough that I finish every spoonful."}}
    ]
  },
  {
    id:"jinbibim-cup", name:{ko:"진비빔면 용기",en:"Jin Bibimmyeon Bowl"}, brand:{ko:"오뚜기",en:"Ottogi"},
    cat:"mix", formats:["cup"],
    posterUrl:"images/jinbibim-cup.jpg", posterFrom:"롯데마트", posterFit:"contain",
    tone:"#C0392B",
    taste:{heat: 3, salt: 3, savor: 3, nutty: 2, sweet: 4, body: 3, noodle: 3, arom: 3},
    price:{bag:null, cup:1700},
    desc:{ko:"진라면의 매운맛을 비빔면으로 만든 용기 제품. 청양고추 향이 살아 있고 새콤달콤한 양념이 진하다. 132g 540kcal·나트륨 1,370mg.",
          en:"The spicy Jin Ramyun turned into a bibimmyeon: cheongyang chili aroma over a sweet-sour sauce. 132 g, 540 kcal, 1,370 mg sodium."},
    points:{
      ko:["진라면 매운맛을 비빔면으로","큰컵이라 면과 건더기가 넉넉하다","132g 540kcal·나트륨 1,370mg"],
      en:["Spicy Jin Ramyun as a bibimmyeon","A big cup with more noodle and topping","132 g, 540 kcal, 1,370 mg sodium"]},
    reviews:[
      {u:"맵찜이", s:3, sp:3, t:{ko:"면이 불기 전에 빨리 비벼야 해요.",en:"Toss it fast before the noodle softens."}},
      {u:"주말요리사", s:4, sp:3, t:{ko:"고추장을 조금 더 넣으면 딱 좋아요.",en:"A little more gochujang makes it right."}},
      {u:"국물한모금", s:5, sp:3, t:{ko:"비비는 재미가 있어요. 소스 양 조절이 중요해요.",en:"Tossing it is half the fun; sauce amount matters."}}
    ]
  },
  {
    id:"chamkkae-smallcup", name:{ko:"참깨라면 소컵",en:"Chamkkae Ramyun Small Cup"}, brand:{ko:"오뚜기",en:"Ottogi"},
    cat:"soup", formats:["cup"],
    posterUrl:"images/chamkkae-smallcup.jpg",
    posterFrom:"에누리 판매처 제품컷", posterFit:"contain",
    tone:"#B08A3C",
    taste:{heat: 2, salt: 4, savor: 4, nutty: 3, sweet: 2, body: 4, noodle: 3, arom: 2},
    price:{bag:null, cup:null},
    desc:{ko:"참깨라면을 65g 소컵에 담았다. 참깨와 계란 건더기가 들어간 고소한 국물은 그대로다. 65g 285kcal·나트륨 1,310mg.",
          en:"Chamkkae Ramyun in a 65 g cup: the same nutty broth with sesame and egg flakes. 65 g, 285 kcal, 1,310 mg sodium."},
    points:{
      ko:["참깨라면을 65g 소컵으로","컵 하나로 바로 끓인다","65g 285kcal·나트륨 1,310mg"],
      en:["Chamkkae Ramyun in a 65 g cup","One cup, no pot needed","65 g, 285 kcal, 1,310 mg sodium"]},
    reviews:[
      {u:"면치기장인", s:4, sp:2, t:{ko:"가격 생각하면 자주 사게 되는 맛이에요.",en:"For the price, I keep coming back."}},
      {u:"야식탐험가", s:5, sp:2, t:{ko:"국물이 진해서 마지막 한 숟가락까지 먹게 돼요.",en:"The broth is deep enough that I finish every spoonful."}},
      {u:"국물파", s:5, sp:1, t:{ko:"숙취 있는 아침에 딱이에요. 속이 좀 편해져요.",en:"Just right the morning after; it settles the stomach."}}
    ]
  },
  {
    id:"yeol-smallcup", name:{ko:"열라면 소컵",en:"Yeol Ramyun Small Cup"}, brand:{ko:"오뚜기",en:"Ottogi"},
    cat:"soup", formats:["cup"],
    posterUrl:"images/yeol-smallcup.jpg",
    posterFrom:"메가마트 제품컷", posterFit:"contain",
    tone:"#C80F19",
    taste:{heat: 5, salt: 4, savor: 4, nutty: 3, sweet: 2, body: 4, noodle: 3, arom: 2},
    price:{bag:null, cup:830},
    desc:{ko:"열라면을 62g 소컵에 담았다. 강한 고추 매운맛은 그대로고 나트륨은 1,450mg으로 높은 편이다. 62g 260kcal·나트륨 1,450mg.",
          en:"Yeol Ramyun in a 62 g cup: the hard chili heat is intact, with sodium at 1,450 mg. 62 g, 260 kcal, 1,450 mg sodium."},
    points:{
      ko:["열라면을 62g 소컵으로","컵 하나로 바로 끓인다","62g 260kcal·나트륨 1,450mg"],
      en:["Yeol Ramyun in a 62 g cup","One cup, no pot needed","62 g, 260 kcal, 1,450 mg sodium"]},
    reviews:[
      {u:"컵라면러", s:5, sp:4, t:{ko:"숙취 있는 아침에 딱이에요. 속이 좀 편해져요.",en:"Just right the morning after; it settles the stomach."}},
      {u:"자취요리사", s:4, sp:5, t:{ko:"건더기가 생각보다 넉넉해서 좋았어요.",en:"More topping than I expected."}},
      {u:"매운맛연구소", s:3, sp:5, t:{ko:"한 끼로는 양이 살짝 아쉬워요. 밥을 조금 말았어요.",en:"A bit light for a meal; I added some rice."}}
    ]
  },
  {
    id:"miyeokguk-cup", name:{ko:"쇠고기미역국라면 소컵",en:"Beef Miyeokguk Ramyun Cup"}, brand:{ko:"오뚜기",en:"Ottogi"},
    cat:"soup", formats:["cup"],
    posterUrl:"images/miyeokguk-cup.jpg",
    posterFrom:"에누리 판매처 제품컷", posterFit:"contain",
    tone:"#3C5A3A",
    taste:{heat: 1, salt: 3, savor: 4, nutty: 2, sweet: 1, body: 3, noodle: 3, arom: 2},
    price:{bag:null, cup:null},
    desc:{ko:"쇠고기미역국라면을 60g 소컵으로. 미역과 참기름 향이 나는 맑은 국물에 면이 가늘다. 60g 235kcal·나트륨 1,030mg.",
          en:"Beef seaweed-soup ramyun in a 60 g cup: clear broth with seaweed and sesame, thin noodles. 60 g, 235 kcal, 1,030 mg sodium."},
    points:{
      ko:["미역국을 라면으로, 작은 컵","컵 하나로 바로 끓인다","60g 235kcal·나트륨 1,030mg"],
      en:["Seaweed soup as ramen, in a small cup","One cup, no pot needed","60 g, 235 kcal, 1,030 mg sodium"]},
    reviews:[
      {u:"가성비헌터", s:5, sp:1, t:{ko:"국물이 진해서 마지막 한 숟가락까지 먹게 돼요.",en:"The broth is deep enough that I finish every spoonful."}},
      {u:"신상헌터", s:5, sp:1, t:{ko:"숙취 있는 아침에 딱이에요. 속이 좀 편해져요.",en:"Just right the morning after; it settles the stomach."}},
      {u:"해물러버", s:4, sp:1, t:{ko:"나트륨이 높은 편이라 국물은 반만 먹습니다.",en:"Sodium runs high, so I drink only half the broth."}}
    ]
  },
  {
    id:"cream-jjamppong-cup", name:{ko:"크림진짬뽕 용기",en:"Cream Jin Jjamppong Bowl"}, brand:{ko:"오뚜기",en:"Ottogi"},
    cat:"soup", formats:["cup"],
    posterUrl:"images/cream-jjamppong-cup.jpg",
    posterFrom:"에누리 판매처 제품컷", posterFit:"contain",
    tone:"#D08060",
    taste:{heat: 3, salt: 4, savor: 4, nutty: 2, sweet: 1, body: 4, noodle: 3, arom: 3},
    price:{bag:null, cup:null},
    desc:{ko:"진짬뽕의 해물·불향 국물에 크림을 더했다. 매운맛이 부드러워지고 국물이 걸쭉해진다. 105g 460kcal·나트륨 970mg.",
          en:"Jin Jjamppong with cream added: the seafood and wok notes soften, and the broth turns thick. 105 g, 460 kcal, 970 mg sodium."},
    points:{
      ko:["진짬뽕에 크림을 더한 용기","큰컵이라 면과 건더기가 넉넉하다","105g 460kcal·나트륨 970mg"],
      en:["Jin Jjamppong with cream, in a bowl","A big cup with more noodle and topping","105 g, 460 kcal, 970 mg sodium"]},
    reviews:[
      {u:"치즈한장", s:5, sp:3, t:{ko:"국물이 진해서 마지막 한 숟가락까지 먹게 돼요.",en:"The broth is deep enough that I finish every spoonful."}},
      {u:"비빔면덕후", s:5, sp:2, t:{ko:"숙취 있는 아침에 딱이에요. 속이 좀 편해져요.",en:"Just right the morning after; it settles the stomach."}},
      {u:"아이엄마", s:4, sp:3, t:{ko:"건더기가 생각보다 넉넉해서 좋았어요.",en:"More topping than I expected."}}
    ]
  },
  {
    id:"cupnoodle-maratang", name:{ko:"컵누들 마라탕",en:"Cup Noodle Malatang"}, brand:{ko:"오뚜기",en:"Ottogi"},
    cat:"soup", formats:["cup"],
    posterUrl:"images/cupnoodle-maratang.jpg", posterFrom:"롯데마트", posterFit:"contain",
    tone:"#A02020",
    taste:{heat: 4, salt: 3, savor: 3, nutty: 2, sweet: 4, body: 3, noodle: 4, arom: 3},
    price:{bag:null, cup:1660},
    desc:{ko:"당면을 쓴 저칼로리 컵누들에 마라 향을 얹었다. 44.7g 150kcal로 가볍고 얼얼한 향이 난다. 44.7g 150kcal·나트륨 900mg.",
          en:"Low-calorie glass noodles with mala spice: 44.7 g and 150 kcal, light with a numbing aroma. 44.7 g, 150 kcal, 900 mg sodium."},
    points:{
      ko:["마라 향을 담은 저칼로리 당면 컵","컵 하나로 바로 끓인다","44.7g 150kcal·나트륨 900mg"],
      en:["A low-calorie glass-noodle cup with mala","One cup, no pot needed","44.7 g, 150 kcal, 900 mg sodium"]},
    reviews:[
      {u:"위가약한사람", s:3, sp:4, t:{ko:"면이 조금 빨리 불어서 빨리 먹어야 해요.",en:"The noodle softens fast, so eat it quickly."}},
      {u:"캠핑요리사", s:4, sp:3, t:{ko:"나트륨이 높은 편이라 국물은 반만 먹습니다.",en:"Sodium runs high, so I drink only half the broth."}},
      {u:"파스타러", s:4, sp:4, t:{ko:"파나 청양고추를 조금 더 넣으면 훨씬 좋아요.",en:"A little extra scallion or cheongyang chili lifts it."}}
    ]
  },
  {
    id:"cupnoodle-pattai", name:{ko:"컵누들 팟타이 쌀국수",en:"Cup Noodle Pad Thai"}, brand:{ko:"오뚜기",en:"Ottogi"},
    cat:"stir", formats:["cup"],
    posterUrl:"images/cupnoodle-pattai.jpg", posterFrom:"오뚜기몰", posterFit:"contain",
    tone:"#D88A2A",
    taste:{heat: 2, salt: 3, savor: 3, nutty: 2, sweet: 4, body: 3, noodle: 4, arom: 3},
    price:{bag:null, cup:1580},
    desc:{ko:"쌀가루 87%의 쌀국수 면을 팟타이 소스에 비벼 먹는다. 새콤달콤한 소스에 땅콩 향이 더해진다. 50g 175kcal·나트륨 470mg.",
          en:"Rice noodles (87% rice flour) tossed in pad thai sauce: sweet-sour with a peanut note. 50 g, 175 kcal, 470 mg sodium."},
    points:{
      ko:["쌀국수로 만든 팟타이","컵 하나로 바로 끓인다","50g 175kcal·나트륨 470mg"],
      en:["Pad thai made with rice noodles","One cup, no pot needed","50 g, 175 kcal, 470 mg sodium"]},
    reviews:[
      {u:"숙취엔라면", s:4, sp:2, t:{ko:"큰컵이라 한 끼로 충분했어요.",en:"The big cup was enough for a meal."}},
      {u:"면요리연구가", s:4, sp:2, t:{ko:"양이 적어서 간식으로 먹기 좋아요.",en:"Small enough for a snack."}},
      {u:"편의점단골", s:5, sp:2, t:{ko:"물 버리는 선이 있어서 조리하기 편해요.",en:"The drain line makes it easy to cook."}}
    ]
  },
  {
    id:"cupnoodle-janchi", name:{ko:"컵누들 잔치 쌀국수",en:"Cup Noodle Janchi Rice Noodle"}, brand:{ko:"오뚜기",en:"Ottogi"},
    cat:"soup", formats:["cup"],
    posterUrl:"images/cupnoodle-janchi.jpg",
    posterFrom:"에누리 판매처 제품컷", posterFit:"contain",
    tone:"#C8B06A",
    taste:{heat: 1, salt: 3, savor: 3, nutty: 1, sweet: 1, body: 2, noodle: 3, arom: 2},
    price:{bag:null, cup:null},
    desc:{ko:"잔치국수 스타일의 맑은 국물에 쌀국수 면을 넣었다. 34.2g 120kcal로 지방이 0g이다. 34.2g 120kcal·나트륨 710mg.",
          en:"Rice noodles in a clear janchi-guksu broth: 34.2 g, 120 kcal and zero fat. 34.2 g, 120 kcal, 710 mg sodium."},
    points:{
      ko:["잔치국수 국물에 쌀국수","컵 하나로 바로 끓인다","34.2g 120kcal·나트륨 710mg"],
      en:["Rice noodles in janchi-guksu broth","One cup, no pot needed","34.2 g, 120 kcal, 710 mg sodium"]},
    reviews:[
      {u:"혼밥러", s:4, sp:1, t:{ko:"나트륨이 높은 편이라 국물은 반만 먹습니다.",en:"Sodium runs high, so I drink only half the broth."}},
      {u:"밤참러", s:3, sp:1, t:{ko:"한 끼로는 양이 살짝 아쉬워요. 밥을 조금 말았어요.",en:"A bit light for a meal; I added some rice."}},
      {u:"라면일기", s:4, sp:1, t:{ko:"가격 생각하면 자주 사게 되는 맛이에요.",en:"For the price, I keep coming back."}}
    ]
  },
  {
    id:"jjajang-bokki-cup", name:{ko:"콕콕콕 짜장볶이 큰컵",en:"Jjajang Bokki Big Cup"}, brand:{ko:"오뚜기",en:"Ottogi"},
    cat:"jjajang", formats:["cup"],
    posterUrl:"images/jjajang-bokki-cup.jpg",
    posterFrom:"에누리 판매처 제품컷", posterFit:"contain",
    tone:"#2A2018",
    taste:{heat: 1, salt: 4, savor: 5, nutty: 4, sweet: 4, body: 4, noodle: 4, arom: 2},
    price:{bag:null, cup:null},
    desc:{ko:"짜장 소스를 물에 풀어 볶아 먹는 큰컵. 면이 굵고 소스가 진하며 나트륨은 870mg으로 낮은 편이다. 120g 535kcal·나트륨 870mg.",
          en:"A big cup stir-fried with jjajang sauce: thick noodles, dense sauce, sodium low at 870 mg. 120 g, 535 kcal, 870 mg sodium."},
    points:{
      ko:["짜장 소스에 볶아 먹는 큰컵","큰컵이라 면과 건더기가 넉넉하다","120g 535kcal·나트륨 870mg"],
      en:["A big cup you stir-fry with jjajang sauce","A big cup with more noodle and topping","120 g, 535 kcal, 870 mg sodium"]},
    reviews:[
      {u:"맵찜이", s:4, sp:1, t:{ko:"매운맛이 거의 없어서 아이도 잘 먹어요.",en:"Almost no heat, so my kid eats it."}},
      {u:"주말요리사", s:5, sp:1, t:{ko:"춘장 향이 진하고 달큰해요.",en:"Deep chunjang aroma, sweet and savoury."}},
      {u:"국물한모금", s:4, sp:1, t:{ko:"파와 계란을 곁들이면 훨씬 좋아요.",en:"Scallion and egg make it much better."}}
    ]
  },
  {
    id:"mayeol-cup", name:{ko:"마열라면 용기",en:"Mayeol Ramyun Bowl"}, brand:{ko:"오뚜기",en:"Ottogi"},
    cat:"soup", formats:["cup"],
    posterUrl:"images/mayeol-cup.jpg",
    posterFrom:"에누리 판매처 제품컷", posterFit:"contain",
    tone:"#8C1A14",
    taste:{heat: 5, salt: 4, savor: 4, nutty: 3, sweet: 2, body: 4, noodle: 3, arom: 2},
    price:{bag:null, cup:null},
    desc:{ko:"열라면에 마늘을 더해 매운맛을 끌어올린 용기. 마늘 향이 진하고 국물이 얼큰하다. 105g 460kcal·나트륨 1,600mg.",
          en:"Yeol Ramyun with garlic piled on: strong garlic aroma and a hot broth. 105 g, 460 kcal, 1,600 mg sodium."},
    points:{
      ko:["마늘과 열라면을 합친 매운맛","큰컵이라 면과 건더기가 넉넉하다","105g 460kcal·나트륨 1,600mg"],
      en:["Garlic plus Yeol Ramyun heat","A big cup with more noodle and topping","105 g, 460 kcal, 1,600 mg sodium"]},
    reviews:[
      {u:"면치기장인", s:4, sp:5, t:{ko:"파나 청양고추를 조금 더 넣으면 훨씬 좋아요.",en:"A little extra scallion or cheongyang chili lifts it."}},
      {u:"야식탐험가", s:4, sp:5, t:{ko:"매운맛이 은근히 올라와서 물을 옆에 두고 먹어요.",en:"The heat builds quietly; I keep water nearby."}},
      {u:"국물파", s:5, sp:5, t:{ko:"국물이 진해서 마지막 한 숟가락까지 먹게 돼요.",en:"The broth is deep enough that I finish every spoonful."}}
    ]
  },
  {
    id:"sunhuchu-spicy-cup", name:{ko:"순후추라면 매운맛 큰컵",en:"Sunhuchu Spicy Big Cup"}, brand:{ko:"오뚜기",en:"Ottogi"},
    cat:"soup", formats:["cup"],
    posterUrl:"images/sunhuchu-spicy-cup.jpg",
    posterFrom:"메가마트 제품컷", posterFit:"contain",
    tone:"#4A4A4A",
    taste:{heat: 4, salt: 4, savor: 4, nutty: 3, sweet: 2, body: 4, noodle: 3, arom: 2},
    price:{bag:null, cup:2200},
    desc:{ko:"순후추라면의 후추 향에 고추 매운맛을 더한 큰컵. 후추의 알싸함이 국물 전체에 깔린다. 105g 475kcal·나트륨 1,790mg.",
          en:"Sunhuchu pepper aroma with added chili: the pepper prickle runs through the whole broth. 105 g, 475 kcal, 1,790 mg sodium."},
    points:{
      ko:["후추 향을 앞세운 매운 큰컵","큰컵이라 면과 건더기가 넉넉하다","105g 475kcal·나트륨 1,790mg"],
      en:["A big cup led by black pepper","A big cup with more noodle and topping","105 g, 475 kcal, 1,790 mg sodium"]},
    reviews:[
      {u:"컵라면러", s:4, sp:4, t:{ko:"면이 적당히 불어서 좋아요. 계란 하나 넣으면 더 좋아져요.",en:"The noodle softens just right; an egg makes it better."}},
      {u:"자취요리사", s:5, sp:3, t:{ko:"숙취 있는 아침에 딱이에요. 속이 좀 편해져요.",en:"Just right the morning after; it settles the stomach."}},
      {u:"매운맛연구소", s:4, sp:4, t:{ko:"건더기가 생각보다 넉넉해서 좋았어요.",en:"More topping than I expected."}}
    ]
  },
  {
    id:"cupnoodle-jjimdak", name:{ko:"컵누들 매콤찜닭맛",en:"Cup Noodle Spicy Jjimdak"}, brand:{ko:"오뚜기",en:"Ottogi"},
    cat:"stir", formats:["cup"],
    posterUrl:"images/cupnoodle-jjimdak.jpg",
    posterFrom:"판매처 제품컷", posterFit:"contain",
    tone:"#B0642A",
    taste:{heat: 3, salt: 3, savor: 3, nutty: 2, sweet: 4, body: 3, noodle: 4, arom: 3},
    price:{bag:null, cup:null},
    desc:{ko:"당면을 매콤찜닭 소스에 비벼 먹는 컵누들. 45.5g 150kcal에 나트륨 540mg으로 가볍다. 45.5g 150kcal·나트륨 540mg.",
          en:"Glass noodles tossed in spicy jjimdak sauce: 45.5 g, 150 kcal, 540 mg sodium. 45.5 g, 150 kcal, 540 mg sodium."},
    points:{
      ko:["찜닭 양념에 비비는 저칼로리 당면","컵 하나로 바로 끓인다","45.5g 150kcal·나트륨 540mg"],
      en:["Low-calorie glass noodles in jjimdak sauce","One cup, no pot needed","45.5 g, 150 kcal, 540 mg sodium"]},
    reviews:[
      {u:"가성비헌터", s:4, sp:3, t:{ko:"양이 적어서 간식으로 먹기 좋아요.",en:"Small enough for a snack."}},
      {u:"신상헌터", s:5, sp:3, t:{ko:"물 버리는 선이 있어서 조리하기 편해요.",en:"The drain line makes it easy to cook."}},
      {u:"해물러버", s:4, sp:3, t:{ko:"큰컵이라 한 끼로 충분했어요.",en:"The big cup was enough for a meal."}}
    ]
  },
  {
    id:"jin-jjajang-bigcup", name:{ko:"진짜장 큰컵",en:"Jin Jjajang Big Cup"}, brand:{ko:"오뚜기",en:"Ottogi"},
    cat:"jjajang", formats:["cup"],
    posterUrl:"images/jin-jjajang-bigcup.jpg",
    posterFrom:"판매처 제품컷", posterFit:"contain",
    tone:"#3A2418",
    taste:{heat: 1, salt: 4, savor: 5, nutty: 4, sweet: 4, body: 4, noodle: 4, arom: 2},
    price:{bag:null, cup:null},
    desc:{ko:"진짜장을 115g 큰컵에 담았다. 달큰한 춘장 소스와 감자·양파 건더기가 넉넉하다. 115g 475kcal.",
          en:"Jin Jjajang in a 115 g cup: sweet chunjang sauce with plenty of potato and onion. 115 g, 475 kcal."},
    points:{
      ko:["진짜장을 115g 큰컵으로","큰컵이라 면과 건더기가 넉넉하다","115g 475kcal"],
      en:["Jin Jjajang in a 115 g big cup","A big cup with more noodle and topping","115 g, 475 kcal"]},
    reviews:[
      {u:"치즈한장", s:4, sp:1, t:{ko:"파와 계란을 곁들이면 훨씬 좋아요.",en:"Scallion and egg make it much better."}},
      {u:"비빔면덕후", s:5, sp:1, t:{ko:"밥에 얹어 먹으면 두 그릇이에요.",en:"Over rice it becomes two bowls."}},
      {u:"아이엄마", s:5, sp:1, t:{ko:"한 끼로 충분히 든든해요.",en:"Properly filling for a meal."}}
    ]
  },
  {
    id:"yubu-udon-cup", name:{ko:"유부우동 컵",en:"Yubu Udon Cup"}, brand:{ko:"오뚜기",en:"Ottogi"},
    cat:"soup", formats:["cup"],
    posterUrl:"images/yubu-udon-cup.jpg",
    posterFrom:"에누리 판매처 제품컷", posterFit:"contain",
    tone:"#C9A03C",
    taste:{heat: 1, salt: 3, savor: 4, nutty: 3, sweet: 2, body: 3, noodle: 4, arom: 2},
    price:{bag:null, cup:null},
    desc:{ko:"가쓰오 국물에 유부를 넣은 62g 우동 컵. 나트륨이 960mg으로 우동 컵 중 낮은 편이다. 62g 275kcal·나트륨 960mg.",
          en:"A 62 g udon cup with fried tofu in bonito broth: sodium at 960 mg, low for an udon cup. 62 g, 275 kcal, 960 mg sodium."},
    points:{
      ko:["유부를 넣은 우동 컵","컵 하나로 바로 끓인다","62g 275kcal·나트륨 960mg"],
      en:["Udon cup with fried tofu","One cup, no pot needed","62 g, 275 kcal, 960 mg sodium"]},
    reviews:[
      {u:"위가약한사람", s:5, sp:1, t:{ko:"국물이 진해서 마지막 한 숟가락까지 먹게 돼요.",en:"The broth is deep enough that I finish every spoonful."}},
      {u:"캠핑요리사", s:5, sp:1, t:{ko:"숙취 있는 아침에 딱이에요. 속이 좀 편해져요.",en:"Just right the morning after; it settles the stomach."}},
      {u:"파스타러", s:4, sp:1, t:{ko:"나트륨이 높은 편이라 국물은 반만 먹습니다.",en:"Sodium runs high, so I drink only half the broth."}}
    ]
  },
  {
    id:"buldak-smallcup", name:{ko:"불닭볶음면 소컵",en:"Buldak Bokkeum Myeon Small Cup"}, brand:{ko:"삼양",en:"Samyang"},
    cat:"stir", formats:["cup"],
    posterUrl:"images/buldak-smallcup.jpg",
    posterFrom:"에누리 판매처 제품컷", posterFit:"contain",
    tone:"#17181A",
    taste:{heat: 5, salt: 3, savor: 3, nutty: 2, sweet: 4, body: 3, noodle: 4, arom: 3},
    price:{bag:null, cup:1850},
    desc:{ko:"불닭볶음면을 70g 소컵에 담았다. 단맛 뒤에 오는 강한 매운맛은 그대로고 나트륨은 630mg으로 낮다. 70g 280kcal·나트륨 630mg, 편의점 기준 1,850원.",
          en:"Buldak in a 70 g cup: the same sweetness-then-heat, with sodium low at 630 mg. 70 g, 280 kcal, 630 mg sodium."},
    points:{
      ko:["불닭볶음면을 70g 소컵으로","컵 하나로 바로 끓인다","70g 280kcal·나트륨 630mg"],
      en:["Buldak in a 70 g cup","One cup, no pot needed","70 g, 280 kcal, 630 mg sodium"]},
    reviews:[
      {u:"숙취엔라면", s:4, sp:5, t:{ko:"치즈 한 장 올리면 매운맛이 확 줄어요.",en:"A slice of cheese cuts the heat fast."}},
      {u:"면요리연구가", s:4, sp:5, t:{ko:"계란 노른자를 넣으면 훨씬 부드러워져요.",en:"An egg yolk makes it much creamier."}},
      {u:"편의점단골", s:5, sp:5, t:{ko:"면이 쫄깃해서 볶아도 잘 안 끊어져요.",en:"Springy noodles hold up to the stir-fry."}}
    ]
  },
  {
    id:"carbonara-smallcup", name:{ko:"까르보불닭볶음면 소컵",en:"Carbonara Buldak Small Cup"}, brand:{ko:"삼양",en:"Samyang"},
    cat:"stir", formats:["cup"],
    posterUrl:"images/carbonara-smallcup.jpg",
    posterFrom:"에누리 판매처 제품컷", posterFit:"contain",
    tone:"#C98080",
    taste:{heat: 4, salt: 3, savor: 3, nutty: 2, sweet: 4, body: 3, noodle: 4, arom: 3},
    price:{bag:null, cup:null},
    desc:{ko:"까르보불닭볶음면을 80g 소컵에 담았다. 크림 분말이 매운맛을 감싸 부드럽고 치즈 향이 진하다. 80g 355kcal·나트륨 910mg.",
          en:"Carbonara Buldak in an 80 g cup: cream powder wraps the heat, with a strong cheese note. 80 g, 355 kcal, 910 mg sodium."},
    points:{
      ko:["까르보불닭을 80g 소컵으로","컵 하나로 바로 끓인다","80g 355kcal·나트륨 910mg"],
      en:["Carbonara Buldak in an 80 g cup","One cup, no pot needed","80 g, 355 kcal, 910 mg sodium"]},
    reviews:[
      {u:"혼밥러", s:5, sp:5, t:{ko:"단맛 뒤에 매운맛이 오는 게 중독적이에요.",en:"Sweetness then heat — it is addictive."}},
      {u:"밤참러", s:4, sp:5, t:{ko:"매운맛이 강해서 우유를 같이 마셨어요.",en:"Hot enough that I needed milk."}},
      {u:"라면일기", s:3, sp:4, t:{ko:"소스가 조금 짜서 다 넣지 않았어요.",en:"The sauce is a bit salty, so I used less."}}
    ]
  },
  {
    id:"rose-smallcup", name:{ko:"로제불닭볶음면 소컵",en:"Rose Buldak Small Cup"}, brand:{ko:"삼양",en:"Samyang"},
    cat:"stir", formats:["cup"],
    posterUrl:"images/rose-smallcup.jpg",
    posterFrom:"올리브영 판매처 컵",
    tone:"#D0574F",
    taste:{heat: 3, salt: 3, savor: 3, nutty: 2, sweet: 4, body: 3, noodle: 4, arom: 3},
    price:{bag:null, cup:null},
    desc:{ko:"로제불닭볶음면을 80g 소컵에 담았다. 토마토 산미와 크림이 매운맛을 둥글게 감싼다. 80g 355kcal·나트륨 910mg.",
          en:"Rosé Buldak in an 80 g cup: tomato acidity and cream round off the heat. 80 g, 355 kcal, 910 mg sodium."},
    points:{
      ko:["로제불닭을 80g 소컵으로","컵 하나로 바로 끓인다","80g 355kcal·나트륨 910mg"],
      en:["Rosé Buldak in an 80 g cup","One cup, no pot needed","80 g, 355 kcal, 910 mg sodium"]},
    reviews:[
      {u:"맵찜이", s:5, sp:3, t:{ko:"물 버리는 선이 있어서 조리하기 편해요.",en:"The drain line makes it easy to cook."}},
      {u:"주말요리사", s:4, sp:3, t:{ko:"큰컵이라 한 끼로 충분했어요.",en:"The big cup was enough for a meal."}},
      {u:"국물한모금", s:4, sp:3, t:{ko:"양이 적어서 간식으로 먹기 좋아요.",en:"Small enough for a snack."}}
    ]
  },
  {
    id:"fourcheese-bigcup", name:{ko:"4가지치즈불닭볶음면 큰컵",en:"Quattro Cheese Buldak Big Cup"}, brand:{ko:"삼양",en:"Samyang"},
    cat:"stir", formats:["cup"],
    posterUrl:"images/fourcheese-bigcup.jpg",
    posterFrom:"메가마트 제품컷", posterFit:"contain",
    tone:"#E0B84A",
    taste:{heat: 3, salt: 3, savor: 3, nutty: 2, sweet: 4, body: 3, noodle: 4, arom: 3},
    price:{bag:null, cup:1550},
    desc:{ko:"불닭에 모차렐라·체다 등 네 가지 치즈를 넣은 큰컵. 치즈가 매운맛을 잡아주고 고소함이 진하다. 110g 445kcal.",
          en:"Buldak with mozzarella, cheddar and two more cheeses: the cheese tames the heat and adds depth. 110 g, 445 kcal."},
    points:{
      ko:["치즈를 네 가지 넣은 불닭 큰컵","큰컵이라 면과 건더기가 넉넉하다","110g 445kcal"],
      en:["Buldak with four cheeses in a big cup","A big cup with more noodle and topping","110 g, 445 kcal"]},
    reviews:[
      {u:"면치기장인", s:4, sp:3, t:{ko:"양이 적어서 간식으로 먹기 좋아요.",en:"Small enough for a snack."}},
      {u:"야식탐험가", s:5, sp:3, t:{ko:"물 버리는 선이 있어서 조리하기 편해요.",en:"The drain line makes it easy to cook."}},
      {u:"국물파", s:4, sp:3, t:{ko:"큰컵이라 한 끼로 충분했어요.",en:"The big cup was enough for a meal."}}
    ]
  },
  {
    id:"carbonara-bigcup", name:{ko:"까르보불닭볶음면 큰컵",en:"Carbonara Buldak Big Cup"}, brand:{ko:"삼양",en:"Samyang"},
    cat:"stir", formats:["cup"],
    posterUrl:"images/carbonara-bigcup.jpg", posterFrom:"롯데마트", posterFit:"contain",
    tone:"#C07575",
    taste:{heat: 4, salt: 3, savor: 3, nutty: 2, sweet: 4, body: 3, noodle: 4, arom: 3},
    price:{bag:null, cup:1500},
    desc:{ko:"까르보불닭을 105g 큰컵에 담았다. 크림과 치즈의 진한 맛에 매운맛이 뒤따라 온다. 105g 470kcal.",
          en:"Carbonara Buldak in a 105 g cup: rich cream and cheese, with the heat arriving after. 105 g, 470 kcal."},
    points:{
      ko:["까르보불닭을 105g 큰컵으로","큰컵이라 면과 건더기가 넉넉하다","105g 470kcal"],
      en:["Carbonara Buldak in a 105 g big cup","A big cup with more noodle and topping","105 g, 470 kcal"]},
    reviews:[
      {u:"컵라면러", s:5, sp:4, t:{ko:"면이 쫄깃해서 볶아도 잘 안 끊어져요.",en:"Springy noodles hold up to the stir-fry."}},
      {u:"자취요리사", s:5, sp:4, t:{ko:"소스가 진해서 면에 잘 붙어요.",en:"Thick sauce that clings to the noodles."}},
      {u:"매운맛연구소", s:4, sp:4, t:{ko:"큰컵이라 한 끼로 충분했어요.",en:"The big cup was enough for a meal."}}
    ]
  },
  {
    id:"samyang-hot-bigcup", name:{ko:"삼양라면 매운맛 큰컵",en:"Samyang Ramyun Hot Big Cup"}, brand:{ko:"삼양",en:"Samyang"},
    cat:"soup", formats:["cup"],
    posterUrl:"images/samyang-hot-bigcup.jpg", posterFrom:"컬리", posterFit:"contain",
    tone:"#D25E1C",
    taste:{heat: 4, salt: 4, savor: 4, nutty: 3, sweet: 2, body: 4, noodle: 3, arom: 2},
    price:{bag:null, cup:1200},
    desc:{ko:"삼양라면의 부대찌개 베이스에 고추를 더한 매운맛을 큰컵으로. 국물이 얼큰하고 나트륨은 1,810mg이다. 110g 480kcal·나트륨 1,810mg.",
          en:"Samyang Ramyun with added chili in a 110 g cup: a hot budae-jjigae broth, sodium 1,810 mg. 110 g, 480 kcal, 1,810 mg sodium."},
    points:{
      ko:["삼양라면을 맵게, 110g 큰컵","큰컵이라 면과 건더기가 넉넉하다","110g 480kcal·나트륨 1,810mg"],
      en:["Samyang Ramyun made hot, in a 110 g cup","A big cup with more noodle and topping","110 g, 480 kcal, 1,810 mg sodium"]},
    reviews:[
      {u:"가성비헌터", s:4, sp:4, t:{ko:"파나 청양고추를 조금 더 넣으면 훨씬 좋아요.",en:"A little extra scallion or cheongyang chili lifts it."}},
      {u:"신상헌터", s:4, sp:5, t:{ko:"매운맛이 은근히 올라와서 물을 옆에 두고 먹어요.",en:"The heat builds quietly; I keep water nearby."}},
      {u:"해물러버", s:5, sp:4, t:{ko:"국물이 진해서 마지막 한 숟가락까지 먹게 돼요.",en:"The broth is deep enough that I finish every spoonful."}}
    ]
  },
  {
    id:"kan-jjamppong-bigcup", name:{ko:"큰컵 간짬뽕 엑스",en:"Kan Jjamppong X Big Cup"}, brand:{ko:"삼양",en:"Samyang"},
    cat:"soup", formats:["cup"],
    tone:"#C0392B",
    taste:{heat: 4, salt: 4, savor: 4, nutty: 2, sweet: 1, body: 4, noodle: 3, arom: 3},
    price:{bag:null, cup:null},
    desc:{ko:"간짬뽕 엑스를 115g 큰컵에 담았다. 액상 스프의 불향과 해물 맛이 진하고 면이 굵다. 115g 470kcal·나트륨 1,350mg.",
          en:"Kan Jjamppong X in a 115 g cup: the liquid sauce brings wok aroma and seafood, with thick noodles. 115 g, 470 kcal, 1,350 mg sodium."},
    points:{
      ko:["간짬뽕을 115g 큰컵으로","큰컵이라 면과 건더기가 넉넉하다","115g 470kcal·나트륨 1,350mg"],
      en:["Kan Jjamppong in a 115 g big cup","A big cup with more noodle and topping","115 g, 470 kcal, 1,350 mg sodium"]},
    reviews:[
      {u:"치즈한장", s:4, sp:4, t:{ko:"면이 적당히 불어서 좋아요. 계란 하나 넣으면 더 좋아져요.",en:"The noodle softens just right; an egg makes it better."}},
      {u:"비빔면덕후", s:5, sp:3, t:{ko:"숙취 있는 아침에 딱이에요. 속이 좀 편해져요.",en:"Just right the morning after; it settles the stomach."}},
      {u:"아이엄마", s:4, sp:4, t:{ko:"건더기가 생각보다 넉넉해서 좋았어요.",en:"More topping than I expected."}}
    ]
  },
  {
    id:"maptang-cup", name:{ko:"맵탱 컵 마늘조개라면",en:"Maeptang Cup Garlic Clam"}, brand:{ko:"삼양",en:"Samyang"},
    cat:"soup", formats:["cup"],
    posterUrl:"images/maptang-cup.jpg",
    posterFrom:"에누리 판매처 제품컷", posterFit:"contain",
    tone:"#2A4A6A",
    taste:{heat: 3, salt: 4, savor: 4, nutty: 2, sweet: 1, body: 4, noodle: 3, arom: 3},
    price:{bag:null, cup:null},
    desc:{ko:"맵탱 마늘조개라면을 65g 컵에 담았다. 마늘 향과 조개 국물이 어우러져 짭짤하고 얼큰하다. 65g 265kcal.",
          en:"Maeptang garlic clam in a 65 g cup: garlic and clam broth, salty and warm. 65 g, 265 kcal."},
    points:{
      ko:["마늘조개맛을 65g 컵으로","컵 하나로 바로 끓인다","65g 265kcal"],
      en:["Garlic clam in a 65 g cup","One cup, no pot needed","65 g, 265 kcal"]},
    reviews:[
      {u:"위가약한사람", s:5, sp:2, t:{ko:"숙취 있는 아침에 딱이에요. 속이 좀 편해져요.",en:"Just right the morning after; it settles the stomach."}},
      {u:"캠핑요리사", s:4, sp:3, t:{ko:"건더기가 생각보다 넉넉해서 좋았어요.",en:"More topping than I expected."}},
      {u:"파스타러", s:5, sp:3, t:{ko:"국물이 진해서 마지막 한 숟가락까지 먹게 돼요.",en:"The broth is deep enough that I finish every spoonful."}}
    ]
  },
  {
    id:"tanggle-garlic-shrimp", name:{ko:"탱글 갈릭쉬림프 프로틴 파스타",en:"Tangle Garlic Shrimp Protein Pasta"}, brand:{ko:"삼양",en:"Samyang"},
    cat:"stir", formats:["bag"],
    posterUrl:"images/tanggle-garlic-shrimp.jpg",
    posterFrom:"에누리 판매처 제품컷", posterFit:"contain",
    tone:"#C87A5A",
    taste:{heat: 2, salt: 3, savor: 4, nutty: 3, sweet: 2, body: 4, noodle: 4, arom: 3},
    price:{bag:null, cup:null},
    desc:{ko:"새우와 마늘 향을 앞세운 파스타형 라면. 면이 쫄깃하고 소스가 진하며 1인분 380kcal로 가볍다. 100g 380kcal·나트륨 1,250mg.",
          en:"A pasta-style ramen led by shrimp and garlic: springy noodles and a thick sauce. 100 g, 380 kcal, 1,250 mg sodium."},
    points:{
      ko:["새우와 마늘로 볶는 파스타형 라면","봉지면이라 국물 양을 조절할 수 있다","100g 380kcal·나트륨 1,250mg"],
      en:["A pasta-style ramen with shrimp and garlic","A bag noodle, so you control the broth","100 g, 380 kcal, 1,250 mg sodium"]},
    reviews:[
      {u:"숙취엔라면", s:5, sp:2, t:{ko:"물 버리는 선이 있어서 조리하기 편해요.",en:"The drain line makes it easy to cook."}},
      {u:"면요리연구가", s:4, sp:2, t:{ko:"큰컵이라 한 끼로 충분했어요.",en:"The big cup was enough for a meal."}},
      {u:"편의점단골", s:4, sp:2, t:{ko:"양이 적어서 간식으로 먹기 좋아요.",en:"Small enough for a snack."}}
    ]
  },
  {
    id:"tanggle-bulgogi-alfredo", name:{ko:"탱글 불고기알프레도 프로틴 파스타",en:"Tangle Bulgogi Alfredo Protein Pasta"}, brand:{ko:"삼양",en:"Samyang"},
    cat:"stir", formats:["bag"],
    posterUrl:"images/tanggle-bulgogi-alfredo.jpg",
    posterFrom:"삼양 글로벌 제품컷", posterFit:"contain",
    tone:"#D8B07A",
    taste:{heat: 1, salt: 3, savor: 4, nutty: 3, sweet: 2, body: 4, noodle: 4, arom: 3},
    price:{bag:null, cup:null},
    desc:{ko:"불고기 양념에 크림 소스를 더한 파스타형 라면. 단짠한 불고기 맛에 크림이 부드럽게 얹힌다..",
          en:"A pasta-style ramen with bulgogi seasoning and cream: sweet-savoury beef with a soft cream finish.."},
    points:{
      ko:["불고기와 크림을 합친 파스타형","봉지면이라 국물 양을 조절할 수 있다",""],
      en:["Bulgogi and cream in a pasta-style ramen","A bag noodle, so you control the broth",""]},
    reviews:[
      {u:"혼밥러", s:4, sp:1, t:{ko:"양이 적어서 간식으로 먹기 좋아요.",en:"Small enough for a snack."}},
      {u:"밤참러", s:5, sp:1, t:{ko:"물 버리는 선이 있어서 조리하기 편해요.",en:"The drain line makes it easy to cook."}},
      {u:"라면일기", s:4, sp:1, t:{ko:"큰컵이라 한 끼로 충분했어요.",en:"The big cup was enough for a meal."}}
    ]
  },
  {
    id:"cutique-essential-jjajang", name:{ko:"쿠티크 에센셜 짜장",en:"Cutique Essential Jjajang"}, brand:{ko:"삼양",en:"Samyang"},
    cat:"jjajang", formats:["bag"],
    tone:"#3A2A1E",
    taste:{heat: 1, salt: 4, savor: 5, nutty: 4, sweet: 4, body: 4, noodle: 4, arom: 2},
    price:{bag:null, cup:null},
    desc:{ko:"기름에 튀기지 않은 건면을 쓴 짜장 라면. 1인분 400kcal로 일반 짜장 라면보다 가볍고 면이 담백하다. 400kcal·나트륨 1,370mg.",
          en:"A jjajang ramen on air-dried noodles: 400 kcal a pack, lighter than a standard jjajang. 400 kcal, 1,370 mg sodium."},
    points:{
      ko:["건면으로 만든 짜장 라면","봉지면이라 국물 양을 조절할 수 있다","400kcal·나트륨 1,370mg"],
      en:["A jjajang ramen on air-dried noodles","A bag noodle, so you control the broth","400 kcal, 1,370 mg sodium"]},
    reviews:[
      {u:"맵찜이", s:5, sp:1, t:{ko:"밥에 얹어 먹으면 두 그릇이에요.",en:"Over rice it becomes two bowls."}},
      {u:"주말요리사", s:5, sp:1, t:{ko:"한 끼로 충분히 든든해요.",en:"Properly filling for a meal."}},
      {u:"국물한모금", s:4, sp:1, t:{ko:"매운맛이 거의 없어서 아이도 잘 먹어요.",en:"Almost no heat, so my kid eats it."}}
    ]
  },
  {
    id:"samyang-beef", name:{ko:"삼양 쇠고기면",en:"Samyang Beef Ramyeon"}, brand:{ko:"삼양",en:"Samyang"},
    cat:"soup", formats:["bag"],
    posterUrl:"images/samyang-beef.jpg",
    posterFrom:"에누리 판매처 제품컷", posterFit:"contain",
    tone:"#8C3A24",
    taste:{heat: 2, salt: 4, savor: 4, nutty: 3, sweet: 2, body: 4, noodle: 3, arom: 2},
    price:{bag:null, cup:null},
    desc:{ko:"쇠고기 기름으로 면을 볶은 옛 스타일 라면. 쇠고기 국물이 구수하고 나트륨이 높은 편이다. 120g 490kcal·나트륨 1,750mg.",
          en:"Noodles fried in beef tallow, old style: a savoury beef broth with sodium on the high side. 120 g, 490 kcal, 1,750 mg sodium."},
    points:{
      ko:["쇠고기 기름으로 볶은 고전 스타일","봉지면이라 국물 양을 조절할 수 있다","120g 490kcal·나트륨 1,750mg"],
      en:["A classic fried in beef tallow","A bag noodle, so you control the broth","120 g, 490 kcal, 1,750 mg sodium"]},
    reviews:[
      {u:"면치기장인", s:5, sp:1, t:{ko:"숙취 있는 아침에 딱이에요. 속이 좀 편해져요.",en:"Just right the morning after; it settles the stomach."}},
      {u:"야식탐험가", s:4, sp:1, t:{ko:"나트륨이 높은 편이라 국물은 반만 먹습니다.",en:"Sodium runs high, so I drink only half the broth."}},
      {u:"국물파", s:3, sp:2, t:{ko:"한 끼로는 양이 살짝 아쉬워요. 밥을 조금 말았어요.",en:"A bit light for a meal; I added some rice."}}
    ]
  },
  {
    id:"samyang-kimchi", name:{ko:"삼양 김치라면",en:"Samyang Kimchi Ramyeon"}, brand:{ko:"삼양",en:"Samyang"},
    cat:"soup", formats:["bag"],
    posterUrl:"images/samyang-kimchi.jpg",
    posterFrom:"판매처 제품컷", posterFit:"contain",
    tone:"#B03A2A",
    taste:{heat: 3, salt: 4, savor: 3, nutty: 2, sweet: 1, body: 4, noodle: 3, arom: 4},
    price:{bag:null, cup:null},
    desc:{ko:"김치 건더기를 넣은 삼양의 김치 라면. 김치 산미와 돼지고기 국물이 어우러진다. 120g 495kcal·나트륨 1,740mg.",
          en:"Samyang kimchi ramen with dried kimchi: kimchi tang with pork broth. 120 g, 495 kcal, 1,740 mg sodium."},
    points:{
      ko:["김치를 넣은 삼양 국물 라면","봉지면이라 국물 양을 조절할 수 있다","120g 495kcal·나트륨 1,740mg"],
      en:["Samyang soup ramen with kimchi","A bag noodle, so you control the broth","120 g, 495 kcal, 1,740 mg sodium"]},
    reviews:[
      {u:"컵라면러", s:4, sp:3, t:{ko:"건더기가 생각보다 넉넉해서 좋았어요.",en:"More topping than I expected."}},
      {u:"자취요리사", s:5, sp:3, t:{ko:"국물이 진해서 마지막 한 숟가락까지 먹게 돼요.",en:"The broth is deep enough that I finish every spoonful."}},
      {u:"매운맛연구소", s:5, sp:2, t:{ko:"숙취 있는 아침에 딱이에요. 속이 좀 편해져요.",en:"Just right the morning after; it settles the stomach."}}
    ]
  },
  {
    id:"samyang-doenjang", name:{ko:"삼양 된장라면",en:"Samyang Doenjang Ramyeon"}, brand:{ko:"삼양",en:"Samyang"},
    cat:"soup", formats:["bag"],
    posterUrl:"images/samyang-doenjang.jpg",
    posterFrom:"삼양식품 제품컷", posterFit:"contain",
    tone:"#7A6A3A",
    taste:{heat: 2, salt: 4, savor: 4, nutty: 3, sweet: 2, body: 4, noodle: 3, arom: 2},
    price:{bag:null, cup:null},
    desc:{ko:"된장을 풀어 국물을 낸 라면. 구수하고 짭짤하며 고추 매운맛이 은근히 따라온다. 120g 495kcal·나트륨 1,710mg.",
          en:"A ramen soured with doenjang: nutty and salty, with a mild chili follow. 120 g, 495 kcal, 1,710 mg sodium."},
    points:{
      ko:["된장을 풀어 끓이는 구수한 라면","봉지면이라 국물 양을 조절할 수 있다","120g 495kcal·나트륨 1,710mg"],
      en:["A savoury ramen built on doenjang","A bag noodle, so you control the broth","120 g, 495 kcal, 1,710 mg sodium"]},
    reviews:[
      {u:"가성비헌터", s:4, sp:1, t:{ko:"나트륨이 높은 편이라 국물은 반만 먹습니다.",en:"Sodium runs high, so I drink only half the broth."}},
      {u:"신상헌터", s:3, sp:2, t:{ko:"한 끼로는 양이 살짝 아쉬워요. 밥을 조금 말았어요.",en:"A bit light for a meal; I added some rice."}},
      {u:"해물러버", s:4, sp:2, t:{ko:"가격 생각하면 자주 사게 되는 맛이에요.",en:"For the price, I keep coming back."}}
    ]
  },
  {
    id:"gat-daepa-yukgaejang", name:{ko:"갓뚜껑 대파육개장",en:"Gatttukkeong Daepa Yukgaejang"}, brand:{ko:"팔도",en:"Paldo"},
    cat:"soup", formats:["cup"],
    tone:"#3C6B2A",
    taste:{heat: 4, salt: 4, savor: 4, nutty: 3, sweet: 2, body: 4, noodle: 3, arom: 2},
    price:{bag:null, cup:null},
    desc:{ko:"대파를 큼직하게 넣은 육개장 컵. 고추 매운맛에 파의 단맛이 더해져 국물이 깔끔하게 넘어간다. 530kcal·나트륨 1,760mg.",
          en:"A yukgaejang cup with big scallion pieces: chili heat with scallion sweetness for a cleaner finish. 530 kcal, 1,760 mg sodium."},
    points:{
      ko:["대파를 크게 넣은 육개장","컵 하나로 바로 끓인다","530kcal·나트륨 1,760mg"],
      en:["Yukgaejang with big pieces of scallion","One cup, no pot needed","530 kcal, 1,760 mg sodium"]},
    reviews:[
      {u:"치즈한장", s:4, sp:4, t:{ko:"가격 생각하면 자주 사게 되는 맛이에요.",en:"For the price, I keep coming back."}},
      {u:"비빔면덕후", s:4, sp:4, t:{ko:"면이 적당히 불어서 좋아요. 계란 하나 넣으면 더 좋아져요.",en:"The noodle softens just right; an egg makes it better."}},
      {u:"아이엄마", s:5, sp:3, t:{ko:"숙취 있는 아침에 딱이에요. 속이 좀 편해져요.",en:"Just right the morning after; it settles the stomach."}}
    ]
  },
  {
    id:"gat-kimchi-jjigae", name:{ko:"갓뚜껑 김치찌개",en:"Gatttukkeong Kimchi Jjigae"}, brand:{ko:"팔도",en:"Paldo"},
    cat:"soup", formats:["cup"],
    tone:"#B03A24",
    taste:{heat: 3, salt: 4, savor: 3, nutty: 2, sweet: 1, body: 4, noodle: 3, arom: 4},
    price:{bag:null, cup:null},
    desc:{ko:"김치찌개 국물을 그대로 옮긴 컵라면. 김치 산미와 돼지고기 기름의 구수함이 진하다. 520kcal·나트륨 1,790mg.",
          en:"Kimchi jjigae broth in a cup: kimchi tang with the savoury richness of pork fat. 520 kcal, 1,790 mg sodium."},
    points:{
      ko:["김치찌개를 컵라면으로","컵 하나로 바로 끓인다","520kcal·나트륨 1,790mg"],
      en:["Kimchi jjigae as a cup ramen","One cup, no pot needed","520 kcal, 1,790 mg sodium"]},
    reviews:[
      {u:"위가약한사람", s:4, sp:3, t:{ko:"건더기가 생각보다 넉넉해서 좋았어요.",en:"More topping than I expected."}},
      {u:"캠핑요리사", s:5, sp:3, t:{ko:"국물이 진해서 마지막 한 숟가락까지 먹게 돼요.",en:"The broth is deep enough that I finish every spoonful."}},
      {u:"파스타러", s:5, sp:2, t:{ko:"숙취 있는 아침에 딱이에요. 속이 좀 편해져요.",en:"Just right the morning after; it settles the stomach."}}
    ]
  },
  {
    id:"bibim-jjolmyeon", name:{ko:"팔도 비빔쫄면",en:"Paldo Bibim Jjolmyeon"}, brand:{ko:"팔도",en:"Paldo"},
    cat:"mix", formats:["bag"],
    tone:"#D2452F",
    taste:{heat: 3, salt: 3, savor: 3, nutty: 2, sweet: 4, body: 3, noodle: 3, arom: 3},
    price:{bag:null, cup:null},
    desc:{ko:"쫄면 특유의 쫄깃한 면을 새콤달콤한 양념에 비빈다. 고추장이 들어가 매운맛이 은근히 올라온다. 505kcal·나트륨 1,290mg.",
          en:"Chewy jjolmyeon in a sweet-sour sauce; gochujang gives it a slow-building heat. 505 kcal, 1,290 mg sodium."},
    points:{
      ko:["쫄면을 새콤달콤하게 비벼","봉지면이라 국물 양을 조절할 수 있다","505kcal·나트륨 1,290mg"],
      en:["Jjolmyeon tossed sweet and sour","A bag noodle, so you control the broth","505 kcal, 1,290 mg sodium"]},
    reviews:[
      {u:"숙취엔라면", s:3, sp:3, t:{ko:"면이 불기 전에 빨리 비벼야 해요.",en:"Toss it fast before the noodle softens."}},
      {u:"면요리연구가", s:4, sp:3, t:{ko:"고추장을 조금 더 넣으면 딱 좋아요.",en:"A little more gochujang makes it right."}},
      {u:"편의점단골", s:5, sp:3, t:{ko:"비비는 재미가 있어요. 소스 양 조절이 중요해요.",en:"Tossing it is half the fun; sauce amount matters."}}
    ]
  },
  {
    id:"teumsae-gogi-cup", name:{ko:"틈새라면 고기짬뽕 컵",en:"Teumsae Gogi Jjamppong Cup"}, brand:{ko:"팔도",en:"Paldo"},
    cat:"soup", formats:["cup"],
    posterUrl:"images/teumsae-gogi-cup.jpg",
    posterFrom:"팔도 공식 홈페이지", posterFit:"contain",
    tone:"#B5431F",
    taste:{heat: 4, salt: 4, savor: 4, nutty: 2, sweet: 1, body: 4, noodle: 3, arom: 3},
    price:{bag:null, cup:null},
    desc:{ko:"틈새라면 고기짬뽕을 컵에 담았다. 고기 건더기와 얼큰한 해물 국물이 들어가 매운맛이 강하다. 450kcal·나트륨 1,630mg.",
          en:"Teumsae gogi jjamppong in a cup: meat flakes in a hot seafood broth with a strong chili bite. 450 kcal, 1,630 mg sodium."},
    points:{
      ko:["고기짬뽕을 컵으로","컵 하나로 바로 끓인다","450kcal·나트륨 1,630mg"],
      en:["Gogi jjamppong in a cup","One cup, no pot needed","450 kcal, 1,630 mg sodium"]},
    reviews:[
      {u:"혼밥러", s:4, sp:5, t:{ko:"매운맛이 은근히 올라와서 물을 옆에 두고 먹어요.",en:"The heat builds quietly; I keep water nearby."}},
      {u:"밤참러", s:5, sp:4, t:{ko:"국물이 진해서 마지막 한 숟가락까지 먹게 돼요.",en:"The broth is deep enough that I finish every spoonful."}},
      {u:"라면일기", s:3, sp:4, t:{ko:"면이 조금 빨리 불어서 빨리 먹어야 해요.",en:"The noodle softens fast, so eat it quickly."}}
    ]
  },
  {
    id:"bibim-lemon", name:{ko:"팔도 비빔면 레몬",en:"Paldo Bibimmyeon Lemon"}, brand:{ko:"팔도",en:"Paldo"},
    cat:"mix", formats:["bag"],
    tone:"#D8C83C",
    taste:{heat: 2, salt: 3, savor: 3, nutty: 2, sweet: 4, body: 3, noodle: 3, arom: 3},
    price:{bag:null, cup:null},
    desc:{ko:"팔도비빔면에 레몬의 산미를 더한 판. 새콤함이 강해지고 매운맛은 낮아져 여름에 잘 어울린다. 545kcal·나트륨 1,260mg.",
          en:"Paldo Bibimmyeon with lemon: sharper acidity, lower heat, a summer bowl. 545 kcal, 1,260 mg sodium."},
    points:{
      ko:["레몬을 더한 비빔면","봉지면이라 국물 양을 조절할 수 있다","545kcal·나트륨 1,260mg"],
      en:["Bibimmyeon with lemon added","A bag noodle, so you control the broth","545 kcal, 1,260 mg sodium"]},
    reviews:[
      {u:"맵찜이", s:3, sp:2, t:{ko:"면이 불기 전에 빨리 비벼야 해요.",en:"Toss it fast before the noodle softens."}},
      {u:"주말요리사", s:4, sp:1, t:{ko:"매운맛은 생각보다 약해요.",en:"Less heat than I expected."}},
      {u:"국물한모금", s:5, sp:2, t:{ko:"한 번 먹으면 다음 날 또 생각나요.",en:"I think about it again the next day."}}
    ]
  },
  {
    id:"mini-gomtang-wang", name:{ko:"mini 곰탕 왕뚜껑",en:"Mini Gomtang Wangttukkeong"}, brand:{ko:"팔도",en:"Paldo"},
    cat:"soup", formats:["cup"],
    tone:"#8A6B4A",
    taste:{heat: 1, salt: 4, savor: 4, nutty: 3, sweet: 2, body: 4, noodle: 3, arom: 2},
    price:{bag:null, cup:null},
    desc:{ko:"곰탕 국물을 mini 왕뚜껑에 담았다. 뽀얗고 진한 국물에 매운맛이 거의 없어 부담 없이 먹는다. 370kcal·나트륨 1,030mg.",
          en:"Gomtang broth in a mini bowl: milky and deep, with almost no heat. 370 kcal, 1,030 mg sodium."},
    points:{
      ko:["곰탕을 작은 왕뚜껑으로","컵 하나로 바로 끓인다","370kcal·나트륨 1,030mg"],
      en:["Gomtang in a mini Wangttukkeong","One cup, no pot needed","370 kcal, 1,030 mg sodium"]},
    reviews:[
      {u:"면치기장인", s:5, sp:1, t:{ko:"국물이 진해서 마지막 한 숟가락까지 먹게 돼요.",en:"The broth is deep enough that I finish every spoonful."}},
      {u:"야식탐험가", s:5, sp:1, t:{ko:"숙취 있는 아침에 딱이에요. 속이 좀 편해져요.",en:"Just right the morning after; it settles the stomach."}},
      {u:"국물파", s:4, sp:1, t:{ko:"나트륨이 높은 편이라 국물은 반만 먹습니다.",en:"Sodium runs high, so I drink only half the broth."}}
    ]
  },
  {
    id:"kalkal-chicken", name:{ko:"칼칼닭면",en:"Kalkal Chicken Noodle"}, brand:{ko:"팔도",en:"Paldo"},
    cat:"soup", formats:["bag"],
    posterUrl:"images/kalkal-chicken.jpg",
    posterFrom:"판매처 제품컷", posterFit:"contain",
    tone:"#C86A2A",
    taste:{heat: 4, salt: 4, savor: 4, nutty: 3, sweet: 2, body: 4, noodle: 3, arom: 2},
    price:{bag:null, cup:null},
    desc:{ko:"닭고기 육수에 고추를 더해 칼칼하게 끓이는 라면. 닭 국물의 구수함 뒤에 매운맛이 남는다. 505kcal·나트륨 1,590mg.",
          en:"Chicken broth sharpened with chili: savoury chicken first, heat lingering after. 505 kcal, 1,590 mg sodium."},
    points:{
      ko:["닭 육수에 고추를 더한 칼칼한 면","봉지면이라 국물 양을 조절할 수 있다","505kcal·나트륨 1,590mg"],
      en:["Chicken broth with chili for a sharp finish","A bag noodle, so you control the broth","505 kcal, 1,590 mg sodium"]},
    reviews:[
      {u:"컵라면러", s:4, sp:4, t:{ko:"건더기가 생각보다 넉넉해서 좋았어요.",en:"More topping than I expected."}},
      {u:"자취요리사", s:3, sp:4, t:{ko:"한 끼로는 양이 살짝 아쉬워요. 밥을 조금 말았어요.",en:"A bit light for a meal; I added some rice."}},
      {u:"매운맛연구소", s:4, sp:4, t:{ko:"가격 생각하면 자주 사게 되는 맛이에요.",en:"For the price, I keep coming back."}}
    ]
  },
  {
    id:"kkoncho-bibim", name:{ko:"꼬간초 비빔면",en:"Kkoncho Bibimmyeon"}, brand:{ko:"팔도",en:"Paldo"},
    cat:"mix", formats:["bag"],
    posterUrl:"images/kkoncho-bibim.jpg",
    posterFrom:"팔도 판매처 제품컷", posterFit:"contain",
    tone:"#B03050",
    taste:{heat: 3, salt: 3, savor: 3, nutty: 2, sweet: 4, body: 3, noodle: 3, arom: 3},
    price:{bag:null, cup:null},
    desc:{ko:"고추의 매운맛과 식초의 산미를 앞세운 비빔면. 새콤하고 칼칼해 입맛을 돋운다. 575kcal·나트륨 1,310mg.",
          en:"A bibimmyeon built on chili and vinegar: sour and sharp, an appetite opener. 575 kcal, 1,310 mg sodium."},
    points:{
      ko:["고추와 식초를 앞세운 비빔면","봉지면이라 국물 양을 조절할 수 있다","575kcal·나트륨 1,310mg"],
      en:["A bibimmyeon led by chili and vinegar","A bag noodle, so you control the broth","575 kcal, 1,310 mg sodium"]},
    reviews:[
      {u:"가성비헌터", s:4, sp:3, t:{ko:"고추장을 조금 더 넣으면 딱 좋아요.",en:"A little more gochujang makes it right."}},
      {u:"신상헌터", s:5, sp:3, t:{ko:"비비는 재미가 있어요. 소스 양 조절이 중요해요.",en:"Tossing it is half the fun; sauce amount matters."}},
      {u:"해물러버", s:3, sp:3, t:{ko:"면이 불기 전에 빨리 비벼야 해요.",en:"Toss it fast before the noodle softens."}}
    ]
  },
  {
    id:"kkodeul-kim-bibim", name:{ko:"꼬들김 비빔면",en:"Kkodeul Gim Bibimmyeon"}, brand:{ko:"팔도",en:"Paldo"},
    cat:"mix", formats:["bag"],
    posterUrl:"images/kkodeul-kim-bibim.jpg",
    posterFrom:"판매처 제품컷", posterFit:"contain",
    tone:"#2A3A2A",
    taste:{heat: 2, salt: 3, savor: 3, nutty: 2, sweet: 4, body: 3, noodle: 3, arom: 3},
    price:{bag:null, cup:null},
    desc:{ko:"김을 넣어 고소함을 더한 비빔면. 김 향과 참기름 향이 살아 있고 매운맛은 중간 정도다. 560kcal·나트륨 1,270mg.",
          en:"Bibimmyeon with seaweed for nuttiness: seaweed and sesame aroma, medium heat. 560 kcal, 1,270 mg sodium."},
    points:{
      ko:["김을 넣어 고소한 비빔면","봉지면이라 국물 양을 조절할 수 있다","560kcal·나트륨 1,270mg"],
      en:["A bibimmyeon made nutty with seaweed","A bag noodle, so you control the broth","560 kcal, 1,270 mg sodium"]},
    reviews:[
      {u:"치즈한장", s:5, sp:2, t:{ko:"한 번 먹으면 다음 날 또 생각나요.",en:"I think about it again the next day."}},
      {u:"비빔면덕후", s:4, sp:2, t:{ko:"양이 많아서 두 번에 나눠 먹었어요.",en:"So much that I split it into two sittings."}},
      {u:"아이엄마", s:5, sp:2, t:{ko:"새콤달콤해서 여름에 생각나는 맛이에요.",en:"Sweet and sour — a taste I crave in summer."}}
    ]
  },
  {
    id:"teumsae-curry", name:{ko:"틈새라면 매운카레",en:"Teumsae Spicy Curry"}, brand:{ko:"팔도",en:"Paldo"},
    cat:"soup", formats:["bag"],
    posterUrl:"images/teumsae-curry.jpg",
    posterFrom:"판매처 제품컷", posterFit:"contain",
    tone:"#C8862A",
    taste:{heat: 4, salt: 4, savor: 4, nutty: 3, sweet: 3, body: 4, noodle: 3, arom: 2},
    price:{bag:null, cup:null},
    desc:{ko:"카레 향이 진한 국물에 틈새라면 특유의 고추 매운맛을 더했다. 카레의 단맛 뒤에 매운맛이 따라온다. 595kcal·나트륨 1,190mg.",
          en:"Deep curry aroma with Teumsae chili: curry sweetness first, heat after. 595 kcal, 1,190 mg sodium."},
    points:{
      ko:["카레에 틈새라면의 매운맛을","봉지면이라 국물 양을 조절할 수 있다","595kcal·나트륨 1,190mg"],
      en:["Curry with Teumsae heat","A bag noodle, so you control the broth","595 kcal, 1,190 mg sodium"]},
    reviews:[
      {u:"위가약한사람", s:4, sp:3, t:{ko:"나트륨이 높은 편이라 국물은 반만 먹습니다.",en:"Sodium runs high, so I drink only half the broth."}},
      {u:"캠핑요리사", s:4, sp:4, t:{ko:"파나 청양고추를 조금 더 넣으면 훨씬 좋아요.",en:"A little extra scallion or cheongyang chili lifts it."}},
      {u:"파스타러", s:4, sp:5, t:{ko:"매운맛이 은근히 올라와서 물을 옆에 두고 먹어요.",en:"The heat builds quietly; I keep water nearby."}}
    ]
  },
  {
    id:"teumsae-jjajang", name:{ko:"틈새라면 매운짜장",en:"Teumsae Spicy Jjajang"}, brand:{ko:"팔도",en:"Paldo"},
    cat:"jjajang", formats:["bag"],
    posterUrl:"images/teumsae-jjajang.jpg",
    posterFrom:"판매처 제품컷", posterFit:"contain",
    tone:"#3A2A1E",
    taste:{heat: 4, salt: 4, savor: 5, nutty: 4, sweet: 4, body: 4, noodle: 4, arom: 2},
    price:{bag:null, cup:null},
    desc:{ko:"짜장 소스에 고추 매운맛을 더한 판. 춘장의 단맛과 고추의 칼칼함이 함께 온다. 595kcal·나트륨 1,180mg.",
          en:"Jjajang sauce with chili: chunjang sweetness and a sharp chili edge together. 595 kcal, 1,180 mg sodium."},
    points:{
      ko:["짜장에 고추를 더한 매운 짜장","봉지면이라 국물 양을 조절할 수 있다","595kcal·나트륨 1,180mg"],
      en:["Jjajang with chili added","A bag noodle, so you control the broth","595 kcal, 1,180 mg sodium"]},
    reviews:[
      {u:"숙취엔라면", s:5, sp:4, t:{ko:"밥에 얹어 먹으면 두 그릇이에요.",en:"Over rice it becomes two bowls."}},
      {u:"면요리연구가", s:5, sp:4, t:{ko:"물 조절만 잘하면 진짜 짜장 같아요.",en:"Nail the water and it tastes like real jjajang."}},
      {u:"편의점단골", s:4, sp:4, t:{ko:"파와 계란을 곁들이면 훨씬 좋아요.",en:"Scallion and egg make it much better."}}
    ]
  },
  {
    id:"ilpum-samseon-jjajang", name:{ko:"일품 삼선짜장",en:"Ilpum Samseon Jjajang"}, brand:{ko:"팔도",en:"Paldo"},
    cat:"jjajang", formats:["bag"],
    posterUrl:"images/ilpum-samseon-jjajang.jpg",
    posterFrom:"에누리 판매처 제품컷", posterFit:"contain",
    tone:"#4A2A18",
    taste:{heat: 1, salt: 4, savor: 5, nutty: 4, sweet: 4, body: 4, noodle: 4, arom: 2},
    price:{bag:null, cup:null},
    desc:{ko:"오징어·새우 등 해물을 넣은 삼선 짜장. 짜장의 단맛에 해물 감칠맛이 더해지고 나트륨은 1,010mg이다. 500kcal·나트륨 1,010mg.",
          en:"Jjajang with squid, shrimp and other seafood: sweet black-bean sauce with seafood depth, sodium 1,010 mg. 500 kcal, 1,010 mg sodium."},
    points:{
      ko:["해물을 넣은 삼선 짜장","봉지면이라 국물 양을 조절할 수 있다","500kcal·나트륨 1,010mg"],
      en:["Samseon jjajang with seafood","A bag noodle, so you control the broth","500 kcal, 1,010 mg sodium"]},
    reviews:[
      {u:"혼밥러", s:4, sp:1, t:{ko:"나트륨이 낮은 편이라 부담이 덜해요.",en:"Sodium is on the low side, easier to justify."}},
      {u:"밤참러", s:3, sp:1, t:{ko:"면이 굵어서 호불호가 갈릴 수 있어요.",en:"The thick noodle will divide people."}},
      {u:"라면일기", s:5, sp:1, t:{ko:"물 조절만 잘하면 진짜 짜장 같아요.",en:"Nail the water and it tastes like real jjajang."}}
    ]
  },
  {
    id:"wangttukkeong-bag", name:{ko:"왕뚜껑 봉지",en:"Wangttukkeong Bag"}, brand:{ko:"팔도",en:"Paldo"},
    cat:"soup", formats:["bag"],
    posterUrl:"images/wangttukkeong-bag.jpg",
    posterFrom:"에누리 판매처 제품컷", posterFit:"contain",
    tone:"#C0392B",
    taste:{heat: 3, salt: 4, savor: 4, nutty: 2, sweet: 1, body: 4, noodle: 3, arom: 3},
    price:{bag:null, cup:null},
    desc:{ko:"왕뚜껑을 봉지로 만든 버전. 컵보다 면과 국물 양이 많고 해물·고기 건더기가 넉넉하다. 560kcal·나트륨 1,790mg.",
          en:"Wangttukkeong in a bag: more noodle and broth than the cup, with plenty of seafood and meat flakes. 560 kcal, 1,790 mg sodium."},
    points:{
      ko:["왕뚜껑을 끓여 먹는 봉지로","봉지면이라 국물 양을 조절할 수 있다","560kcal·나트륨 1,790mg"],
      en:["Wangttukkeong as a boiling bag","A bag noodle, so you control the broth","560 kcal, 1,790 mg sodium"]},
    reviews:[
      {u:"맵찜이", s:5, sp:3, t:{ko:"국물이 진해서 마지막 한 숟가락까지 먹게 돼요.",en:"The broth is deep enough that I finish every spoonful."}},
      {u:"주말요리사", s:5, sp:2, t:{ko:"숙취 있는 아침에 딱이에요. 속이 좀 편해져요.",en:"Just right the morning after; it settles the stomach."}},
      {u:"국물한모금", s:4, sp:3, t:{ko:"건더기가 생각보다 넉넉해서 좋았어요.",en:"More topping than I expected."}}
    ]
  },
  {
    id:"gs25-ghwahchun-jjajang", name:{ko:"GS25 공화춘 짜장",en:"GS25 Gonghwachun Jjajang"}, brand:{ko:"GS25",en:"GS25"},
    cat:"jjajang", formats:["cup"],
    posterUrl:"images/gs25-ghwahchun-jjajang.jpg",
    posterFrom:"에누리 판매처 제품컷", posterFit:"contain",
    tone:"#2A1C14",
    taste:{heat: 1, salt: 4, savor: 5, nutty: 4, sweet: 4, body: 4, noodle: 4, arom: 2},
    price:{bag:null, cup:null},
    desc:{ko:"공화춘 짜장을 컵라면으로. 195g 대용량에 춘장 소스가 진하고 불짜장 스프가 따로 들어간다. 195g 605kcal·나트륨 1,250mg.",
          en:"Gonghwachun jjajang as a cup ramen: a 195 g portion, deep chunjang sauce and a separate spicy sauce. 195 g, 605 kcal, 1,250 mg sodium."},
    points:{
      ko:["중화요리집 짜장을 컵에","큰컵이라 면과 건더기가 넉넉하다","195g 605kcal·나트륨 1,250mg"],
      en:["Restaurant-style jjajang in a cup","A big cup with more noodle and topping","195 g, 605 kcal, 1,250 mg sodium"]},
    reviews:[
      {u:"면치기장인", s:3, sp:1, t:{ko:"면이 굵어서 호불호가 갈릴 수 있어요.",en:"The thick noodle will divide people."}},
      {u:"야식탐험가", s:5, sp:1, t:{ko:"물 조절만 잘하면 진짜 짜장 같아요.",en:"Nail the water and it tastes like real jjajang."}},
      {u:"국물파", s:3, sp:1, t:{ko:"소스가 조금 달아서 물을 조금 덜 넣었어요.",en:"A bit sweet, so I used less water."}}
    ]
  },
  {
    id:"gs-ghwahchun-samseon-jjamppong", name:{ko:"공화춘 삼선짬뽕",en:"Gonghwachun Samseon Jjamppong"}, brand:{ko:"GS25",en:"GS25"},
    cat:"soup", formats:["bag"],
    posterUrl:"images/gs-ghwahchun-samseon-jjamppong.jpg",
    posterFrom:"판매처 제품컷", posterFit:"contain",
    tone:"#B03A24",
    taste:{heat: 3, salt: 4, savor: 4, nutty: 2, sweet: 1, body: 4, noodle: 3, arom: 3},
    price:{bag:null, cup:null},
    desc:{ko:"공화춘 삼선짬뽕 봉지. 오징어·새우 등 해물과 채소가 들어가 국물이 얼큰하고 진하다. 120g 490kcal·나트륨 1,770mg.",
          en:"Gonghwachun samseon jjamppong in a bag: squid, shrimp and vegetables in a hot, deep broth. 120 g, 490 kcal, 1,770 mg sodium."},
    points:{
      ko:["해물을 넣은 삼선짬뽕 봉지","봉지면이라 국물 양을 조절할 수 있다","120g 490kcal·나트륨 1,770mg"],
      en:["A bag jjamppong with mixed seafood","A bag noodle, so you control the broth","120 g, 490 kcal, 1,770 mg sodium"]},
    reviews:[
      {u:"컵라면러", s:5, sp:2, t:{ko:"숙취 있는 아침에 딱이에요. 속이 좀 편해져요.",en:"Just right the morning after; it settles the stomach."}},
      {u:"자취요리사", s:4, sp:3, t:{ko:"건더기가 생각보다 넉넉해서 좋았어요.",en:"More topping than I expected."}},
      {u:"매운맛연구소", s:5, sp:3, t:{ko:"국물이 진해서 마지막 한 숟가락까지 먹게 돼요.",en:"The broth is deep enough that I finish every spoonful."}}
    ]
  },
  {
    id:"foody-red", name:{ko:"푸디버디 빨강라면",en:"Foody Buddy Red Ramyeon"}, brand:{ko:"하림",en:"Harim"},
    cat:"soup", formats:["bag"],
    posterUrl:"images/foody-red.jpg",
    posterFrom:"에누리 판매처 제품컷", posterFit:"contain",
    tone:"#C0392B",
    taste:{heat: 2, salt: 4, savor: 4, nutty: 3, sweet: 2, body: 4, noodle: 3, arom: 2},
    price:{bag:null, cup:null},
    desc:{ko:"어린이용으로 나트륨을 1,080mg까지 낮춘 건면 라면. 닭고기 국물 베이스에 매운맛이 약하고 지방이 1.9g이다. 84g 280kcal·나트륨 1,080mg.",
          en:"A kids air-dried ramen with sodium cut to 1,080 mg: chicken broth, mild heat, 1.9 g fat. 84 g, 280 kcal, 1,080 mg sodium."},
    points:{
      ko:["아이용으로 나트륨을 낮춘 라면","봉지면이라 국물 양을 조절할 수 있다","84g 280kcal·나트륨 1,080mg"],
      en:["A kids ramen with reduced sodium","A bag noodle, so you control the broth","84 g, 280 kcal, 1,080 mg sodium"]},
    reviews:[
      {u:"가성비헌터", s:5, sp:2, t:{ko:"국물이 진해서 마지막 한 숟가락까지 먹게 돼요.",en:"The broth is deep enough that I finish every spoonful."}},
      {u:"신상헌터", s:5, sp:1, t:{ko:"숙취 있는 아침에 딱이에요. 속이 좀 편해져요.",en:"Just right the morning after; it settles the stomach."}},
      {u:"해물러버", s:4, sp:1, t:{ko:"나트륨이 높은 편이라 국물은 반만 먹습니다.",en:"Sodium runs high, so I drink only half the broth."}}
    ]
  },
  {
    id:"foody-black-jjajang-cup", name:{ko:"푸디버디 까망 짜장면 컵",en:"Foody Buddy Black Jjajang Cup"}, brand:{ko:"하림",en:"Harim"},
    cat:"jjajang", formats:["cup"],
    posterUrl:"images/foody-black-jjajang-cup.jpg",
    posterFrom:"판매처 제품컷", posterFit:"contain",
    tone:"#221A14",
    taste:{heat: 1, salt: 4, savor: 5, nutty: 4, sweet: 4, body: 4, noodle: 4, arom: 2},
    price:{bag:null, cup:null},
    desc:{ko:"어린이용 짜장면 컵. 91g 315kcal에 나트륨 960mg으로 낮고, 춘장 맛이 순하게 잡혀 있다. 91g 315kcal·나트륨 960mg.",
          en:"A kids jjajang cup: 91 g, 315 kcal, sodium low at 960 mg, with a mild chunjang flavour. 91 g, 315 kcal, 960 mg sodium."},
    points:{
      ko:["아이용 짜장면 컵","컵 하나로 바로 끓인다","91g 315kcal·나트륨 960mg"],
      en:["A kids jjajang cup","One cup, no pot needed","91 g, 315 kcal, 960 mg sodium"]},
    reviews:[
      {u:"치즈한장", s:5, sp:1, t:{ko:"밥에 얹어 먹으면 두 그릇이에요.",en:"Over rice it becomes two bowls."}},
      {u:"비빔면덕후", s:5, sp:1, t:{ko:"한 끼로 충분히 든든해요.",en:"Properly filling for a meal."}},
      {u:"아이엄마", s:4, sp:1, t:{ko:"매운맛이 거의 없어서 아이도 잘 먹어요.",en:"Almost no heat, so my kid eats it."}}
    ]
  },
  {
    id:"hururuk-chicken", name:{ko:"후루룩쌀국수 닭곰탕",en:"Hururuk Rice Noodle Chicken Gomtang"}, brand:{ko:"농심",en:"Nongshim"},
    cat:"soup", formats:["bag"],
    posterUrl:"images/hururuk-chicken.jpg", posterFrom:"농심몰", posterFit:"contain",
    tone:"#8A7A4A",
    taste:{heat: 1, salt: 3, savor: 3, nutty: 1, sweet: 1, body: 2, noodle: 3, arom: 2},
    price:{bag:null, cup:null},
    desc:{ko:"닭곰탕 국물에 쌀국수 면을 넣은 제품. 닭 육수의 구수함이 진하고 면이 가벼워 속이 편하다. 73g 255kcal·나트륨 1,310mg.",
          en:"Rice noodles in chicken gomtang: deep chicken savour and a light noodle. 73 g, 255 kcal, 1,310 mg sodium."},
    points:{
      ko:["닭곰탕에 쌀국수를","봉지면이라 국물 양을 조절할 수 있다","73g 255kcal·나트륨 1,310mg"],
      en:["Rice noodles in chicken gomtang","A bag noodle, so you control the broth","73 g, 255 kcal, 1,310 mg sodium"]},
    reviews:[
      {u:"위가약한사람", s:5, sp:1, t:{ko:"숙취 있는 아침에 딱이에요. 속이 좀 편해져요.",en:"Just right the morning after; it settles the stomach."}},
      {u:"캠핑요리사", s:4, sp:1, t:{ko:"나트륨이 높은 편이라 국물은 반만 먹습니다.",en:"Sodium runs high, so I drink only half the broth."}},
      {u:"파스타러", s:3, sp:1, t:{ko:"한 끼로는 양이 살짝 아쉬워요. 밥을 조금 말았어요.",en:"A bit light for a meal; I added some rice."}}
    ]
  },
  {
    id:"jinjjamppong-smallcup", name:{ko:"진짬뽕 컵",en:"Jin Jjamppong Cup"}, brand:{ko:"오뚜기",en:"Ottogi"},
    cat:"soup", formats:["cup"],
    posterUrl:"images/jinjjamppong-smallcup.jpg",
    posterFrom:"메가마트 제품컷", posterFit:"contain",
    tone:"#C0392B",
    taste:{heat: 4, salt: 4, savor: 4, nutty: 2, sweet: 1, body: 4, noodle: 3, arom: 3},
    price:{bag:null, cup:1267},
    desc:{ko:"진짬뽕을 75g 컵에 담았다. 불향과 해물 맛이 살아 있지만 큰컵보다 면과 건더기가 적다. 75g 300kcal.",
          en:"Jin Jjamppong in a 75 g cup: wok aroma and seafood, with less noodle and topping than the big cup 75 g, 300 kcal."},
    points:{
      ko:["진짬뽕을 75g 컵으로","컵 하나로 바로 끓인다","75g 300kcal"],
      en:["Jin Jjamppong in a 75 g cup","One cup, no pot needed","75 g, 300 kcal"]},
    reviews:[
      {u:"숙취엔라면", s:3, sp:4, t:{ko:"한 끼로는 양이 살짝 아쉬워요. 밥을 조금 말았어요.",en:"A bit light for a meal; I added some rice."}},
      {u:"면요리연구가", s:4, sp:4, t:{ko:"가격 생각하면 자주 사게 되는 맛이에요.",en:"For the price, I keep coming back."}},
      {u:"편의점단골", s:4, sp:4, t:{ko:"면이 적당히 불어서 좋아요. 계란 하나 넣으면 더 좋아져요.",en:"The noodle softens just right; an egg makes it better."}}
    ]
  },
  {
    id:"deep-carbone-jinjjamppong", name:{ko:"딥까르보 진짬뽕",en:"Deep Carbonara Jin Jjamppong"}, brand:{ko:"오뚜기",en:"Ottogi"},
    cat:"stir", formats:["cup"],
    posterUrl:"images/deep-carbone-jinjjamppong.jpg", posterFrom:"GS25", posterFit:"contain", tone:"#B23A48",
    taste:{heat:3, salt:3, savor:5, nutty:3, sweet:3, body:5, noodle:3, arom:4},
    price:{bag:null, cup:2000}, releasedAt:"2026-10-14",
    desc:{ko:"진짬뽕의 불향에 치즈와 크림을 얹어 꾸덕하게 비벼 먹는 GS25 단독 컵. 전자레인지 2분 조리로만 완성한다. 110g 505kcal·나트륨 1,460mg.",
          en:"Jin Jjamppong's wok fire with cheese and cream, stirred thick — a GS25 exclusive cup finished in the microwave. 110 g, 505 kcal, 1,460 mg sodium."},
    points:{
      ko:["진짬뽕 불향 위에 치즈·크림이 얹힌 꾸덕한 볶음형", "전자레인지 2분 뒤 유성스프까지 비벼야 완성", "110g 505kcal·나트륨 1,460mg"],
      en:["Wok fire under a thick cheese-and-cream sauce", "Microwave two minutes, then stir in the final oil pack", "110 g, 505 kcal, 1,460 mg sodium"]},
    reviews:[
      {u:"매운맛연구소", s:5, sp:3, t:{ko:"진짬뽕 매운맛은 살아 있는데 크림이 확 감싸줘요.",en:"The jjamppong heat is there; the cream wraps it right up."}}, {u:"편의점단골", s:4, sp:3, t:{ko:"전자레인지 조리라 면이 쫄깃해요. 대신 집에서는 물 조절이 어려워요.",en:"Microwave cooking keeps the noodle springy; harder to nail at home without one."}}, {u:"파스타러", s:5, sp:3, t:{ko:"짜장이 아니라 짬뽕인데 파스타 같아요.",en:"It is jjamppong, not jjajang, but it eats like pasta."}}]
  },
  {
    id:"jinmilmyeon", name:{ko:"진밀면",en:"Jin Milmyeon"}, brand:{ko:"오뚜기",en:"Ottogi"},
    cat:"mix", formats:["bag"],
    posterUrl:"images/jinmilmyeon.jpg", posterFrom:"롯데마트", posterFit:"contain", tone:"#1E5C8A",
    taste:{heat:3, salt:3, savor:3, nutty:2, sweet:4, body:2, noodle:3, arom:3},
    price:{bag:1325, cup:null}, releasedAt:"2026-04",
    desc:{ko:"부산 밀면을 라면으로 옮긴 비빔면. 진라면 양념에 겨자·식초 산미를 얹어 차갑게 비벼 먹는다. 135g 565kcal·나트륨 1,400mg.",
          en:"Busan milmyeon as a bibim noodle: Jin Ramyun seasoning with mustard and vinegar tang, tossed cold. 135 g, 565 kcal, 1,400 mg sodium."},
    points:{
      ko:["밀면처럼 차갑게 헹궈 비비는 비빔면", "겨자·식초 산미가 팔도비빔면보다 강하다", "135g 565kcal·나트륨 1,400mg"],
      en:["Rinse cold like milmyeon, then toss", "Sharper mustard-and-vinegar tang than the classic", "135 g, 565 kcal, 1,400 mg sodium"]},
    reviews:[
      {u:"여름라면", s:5, sp:3, t:{ko:"겨자 향이 확 올라와서 진짜 밀면 같아요.",en:"The mustard hits and it really tastes like milmyeon."}}, {u:"비빔면덕후", s:4, sp:3, t:{ko:"면이 가는 대신 양념이 진해요. 계란 반숙이 잘 맞아요.",en:"Thin noodle but a strong sauce — a soft egg fits."}}, {u:"면요리연구가", s:4, sp:2, t:{ko:"산미가 강해서 호불호는 갈릴 것 같아요.",en:"The acidity will divide people."}}]
  },
  {
    id:"harim-songtan", name:{ko:"하림 송탄식 부대짜글면",en:"Harim Songtan Budae Jjageulmyeon"}, brand:{ko:"하림",en:"Harim"},
    cat:"jjajang", formats:["bag"],
    posterUrl:"images/harim-songtan.jpg", posterFrom:"롯데마트", posterFit:"contain", tone:"#7A2B1F",
    taste:{heat:3, salt:4, savor:4, nutty:3, sweet:3, body:4, noodle:4, arom:3},
    price:{bag:1245, cup:null}, releasedAt:"2026-11",
    desc:{ko:"부대찌개와 짜장을 한 봉지에 겹친 짜글면. 김치찌개맛 분말에 사골·베이컨 베이스가 들어가 국물이 걸쭉하고 매콤하다. 119g 515kcal.",
          en:"Budae-jjigae meets jjajang in one bag: kimchi-stew powder over a bone-and-bacon base, thick and spicy. 119 g, 515 kcal."},
    points:{
      ko:["부대찌개 국물에 짜장을 푼 듯한 걸쭉한 소스", "김치찌개맛 분말·사골·베이컨 베이스", "롯데마트 단독, 119g 515kcal"],
      en:["Thick sauce like jjajang stirred into budae-jjigae broth", "Kimchi-stew powder, bone broth and bacon base", "Lotte Mart exclusive; 119 g, 515 kcal"]},
    reviews:[
      {u:"국물파", s:4, sp:3, t:{ko:"부대찌개 맛이 진해서 밥 말아 먹기 좋아요.",en:"Deep budae-jjigae flavour — good over rice."}}, {u:"짜장성애자", s:4, sp:3, t:{ko:"짜장이라기보다는 매콤한 부대찌개 볶음면에 가까워요.",en:"Closer to a spicy budae stir-fry than jjajang."}}, {u:"자취요리사", s:5, sp:3, t:{ko:"4입이라 자주 사게 됩니다. 치즈 올리면 더 좋아요.",en:"I keep buying the 4-pack; cheese on top makes it."}}]
  },
  {
    id:"saengsaeng-sintumba", name:{ko:"생생신툼바떡볶이면",en:"Saengsaeng Shin Toomba Tteokbokki Noodle"}, brand:{ko:"농심",en:"Nongshim"},
    cat:"stir", formats:["bag"],
    posterUrl:"images/saengsaeng-sintumba.jpg", posterFrom:"농심몰", posterFit:"contain", tone:"#C0392B",
    taste:{heat:4, salt:4, savor:4, nutty:2, sweet:4, body:5, noodle:4, arom:3},
    price:{bag:2530, cup:null}, releasedAt:"2026-09-21",
    desc:{ko:"신라면 툼바에 떡볶이 소스를 더한 생면 타입. 쫄깃한 생면에 떡과 어묵이 들어가 매콤달콤하게 볶인다. 252g 560kcal·나트륨 1,650mg.",
          en:"Shin Toomba with tteokbokki sauce on a fresh noodle: chewy noodles, rice cake and fish cake in a sweet-hot stir. 252 g, 560 kcal, 1,650 mg sodium."},
    points:{
      ko:["생면이라 삶아서 볶아야 하는 타입", "떡·어묵이 들어가 씹는 맛이 살아 있다", "252g 560kcal·나트륨 1,650mg"],
      en:["A fresh noodle — boil, then stir-fry", "Rice cake and fish cake give it something to chew", "252 g, 560 kcal, 1,650 mg sodium"]},
    reviews:[
      {u:"야식탐험가", s:5, sp:4, t:{ko:"숟가락이 계속 가요. 떡이 진짜 떡볶이 같아요.",en:"I keep going back for more; the rice cake tastes like real tteokbokki."}}, {u:"매운맛연구소", s:4, sp:4, t:{ko:"매운맛이 은근히 올라와서 물을 옆에 두고 먹어요.",en:"The heat builds quietly; I keep water nearby."}}, {u:"자취요리사", s:4, sp:3, t:{ko:"조리법이 두 단계라 귀찮지만 그만한 맛은 있어요.",en:"Two-step cooking is a bother, but worth it."}}]
  },
  {
    id:"tanggle-shrimp-bigcup", name:{ko:"탱글 갈릭쉬림프 프로틴파스타 큰컵",en:"Tanggle Garlic Shrimp Protein Pasta Big Bowl"}, brand:{ko:"삼양",en:"Samyang"},
    cat:"stir", formats:["cup"],
    posterUrl:"images/tanggle-shrimp-bigcup.jpg", posterFrom:"삼양 탱글", posterFit:"contain", tone:"#7B4B8A",
    taste:{heat:2, salt:3, savor:4, nutty:3, sweet:2, body:4, noodle:4, arom:3},
    price:{bag:null, cup:2380}, releasedAt:"2026-05",
    desc:{ko:"탱글 파스타를 큰컵으로 담은 프로틴 파스타. 새우·마늘 크림 소스에 단백질 18g, 건면이라 면이 부드럽다. 105g 380kcal·나트륨 1,250mg.",
          en:"The Tanggle protein pasta in a big bowl: garlic-shrimp cream sauce, 18 g protein, air-dried noodle. 105 g, 380 kcal, 1,250 mg sodium."},
    points:{
      ko:["단백질 18g을 담은 컵 파스타", "새우·마늘 크림 소스에 은은한 매콤함", "105g 380kcal·나트륨 1,250mg"],
      en:["A cup pasta with 18 g protein", "Garlic-shrimp cream with a mild kick", "105 g, 380 kcal, 1,250 mg sodium"]},
    reviews:[
      {u:"파스타러", s:5, sp:2, t:{ko:"컵라면인데 단백질 18g이면 운동 후에 딱이에요.",en:"18 g protein in a cup — right after a workout."}}, {u:"다이어트중", s:4, sp:2, t:{ko:"건면이라 부담이 덜하고 소스가 진해요.",en:"Air-dried noodle sits light; the sauce is rich."}}, {u:"면요리연구가", s:3, sp:2, t:{ko:"양이 적어서 한 끼로는 아쉬워요.",en:"Small portion — thin for a full meal."}}]
  },
  {
    id:"shin-rose-big", name:{ko:"신라면 로제 큰사발면",en:"Shin Ramyun Rosé Big Bowl"}, brand:{ko:"농심",en:"Nongshim"},
    cat:"stir", formats:["cup"],
    posterUrl:"images/shin-rose-big.jpg", posterFrom:"농심몰", posterFit:"contain", tone:"#C77B8E",
    taste:{heat:3, salt:3, savor:4, nutty:2, sweet:3, body:4, noodle:3, arom:3},
    price:{bag:null, cup:1540}, releasedAt:"2026-05",
    desc:{ko:"신라면 로제를 큰사발로 담았다. 물을 버리고 비비는 방식이라 크림이 진하게 남고 매운맛은 봉지보다 부드럽다. 108g 490kcal·나트륨 1,220mg.",
          en:"Shin Ramyun Rosé in a big bowl: drain and toss, so the cream stays thick and the heat lands softer than the bag. 108 g, 490 kcal, 1,220 mg sodium."},
    points:{
      ko:["물을 버리고 비비는 큰사발형", "크림이 진하게 남아 국물형보다 부드럽다", "108g 490kcal·나트륨 1,220mg"],
      en:["Big bowl, drained and tossed", "Thicker cream, softer heat than the soup version", "108 g, 490 kcal, 1,220 mg sodium"]},
    reviews:[
      {u:"신상헌터", s:5, sp:3, t:{ko:"봉지보다 크림이 진해요. 한 끼로 딱 좋아요.",en:"Creamier than the bag — just right for a meal."}}, {u:"맵찔이", s:4, sp:3, t:{ko:"매운맛이 부드러워서 끝까지 먹을 수 있었어요.",en:"Soft enough heat that I finished it."}}, {u:"국물파", s:3, sp:3, t:{ko:"국물을 기대하면 안 됩니다. 비빔형이에요.",en:"Do not expect broth — it is a toss type."}}]
  },
  {
    id:"rose-bigcup", name:{ko:"로제불닭볶음면 큰컵",en:"Rosé Buldak Big Cup"}, brand:{ko:"삼양",en:"Samyang"},
    cat:"stir", formats:["cup"],
    posterUrl:"images/rose-bigcup.jpg", posterFrom:"롯데마트", posterFit:"contain", tone:"#D0574F",
    taste:{heat:3, salt:3, savor:4, nutty:2, sweet:3, body:5, noodle:4, arom:3},
    price:{bag:null, cup:1550}, releasedAt:"2021-10",
    desc:{ko:"로제불닭볶음면을 큰컵으로. 토마토 산미와 크림이 매운맛을 감싸 봉지보다 부드럽게 넘어간다. 105g 420kcal·나트륨 910mg.",
          en:"Rosé Buldak in a big cup: tomato tang and cream wrap the heat, softer than the bag. 105 g, 420 kcal, 910 mg sodium."},
    points:{
      ko:["토마토 산미+크림으로 매운맛을 감싼 큰컵", "국물 없이 비벼 먹는 볶음형", "105g 420kcal·나트륨 910mg"],
      en:["Tomato tang and cream soften the heat", "A toss type with no broth", "105 g, 420 kcal, 910 mg sodium"]},
    reviews:[
      {u:"맵찔이", s:5, sp:3, t:{ko:"불닭인데 끝까지 먹을 수 있었어요.",en:"It is Buldak, and I finished the whole cup."}}, {u:"편의점단골", s:4, sp:3, t:{ko:"큰컵이라 양은 넉넉한데 소스가 조금 남아요.",en:"Plenty of noodle; a little sauce left over."}}, {u:"파스타러", s:4, sp:3, t:{ko:"로제 파스타 먹는 기분이에요.",en:"Feels like eating rosé pasta."}}]
  },
  {
    id:"baekje-kimchi-cup58", name:{ko:"백제 쌀국수 컵 김치맛",en:"Baekje Rice Noodle Cup Kimchi"}, brand:{ko:"백제",en:"Baekje"},
    cat:"soup", formats:["cup"],
    posterUrl:"images/baekje-kimchi-cup58.jpg", posterFrom:"코스트코", posterFit:"contain", tone:"#D9482B",
    taste:{heat:2, salt:4, savor:3, nutty:1, sweet:2, body:2, noodle:2, arom:3},
    price:{bag:null, cup:null},
    desc:{ko:"면에 쌀을 50% 넣은 건면 쌀국수 컵. 김치국물 분말과 건조김치 후레이크로 국물이 맑고 칼칼하다. 58g 215kcal·나트륨 1,270mg.",
          en:"A dried rice-noodle cup with 50% rice flour: clear, lightly sour kimchi broth from kimchi-juice powder and dried kimchi flakes. 58 g, 215 kcal, 1,270 mg sodium."},
    points:{
      ko:["쌀 50% 건면이라 면이 부드럽고 가볍다","김치국물 분말 16.9%로 국물이 맑고 칼칼하다","58g 215kcal·나트륨 1,270mg"],
      en:["Half rice flour — a soft, light noodle","Kimchi-juice powder at 16.9% keeps the broth clear and tangy","58 g, 215 kcal, 1,270 mg sodium"]},
    reviews:[
      {u:"해물러버", s:4, sp:2, t:{ko:"국물이 맑아서 숙취 아침에 부담이 없어요.",en:"Clean broth — easy the morning after."}},
      {u:"다이어트중", s:5, sp:2, t:{ko:"215kcal이라 야식으로도 죄책감이 덜해요.",en:"215 kcal, so late-night guilt is smaller."}},
      {u:"컵라면러", s:3, sp:2, t:{ko:"양이 적어서 한 끼로는 부족해요.",en:"Small portion — not enough for a meal."}}]
  },
  {
    id:"samyang-1963-pagaejang", name:{ko:"삼양1963 큰컵 우지파개장",en:"Samyang 1963 Wooji Pagaejang Big Cup"}, brand:{ko:"삼양",en:"Samyang"},
    cat:"soup", formats:["cup"],
    posterUrl:"images/samyang-1963-pagaejang.jpg",
    posterFrom:"마켓컬리 제품컷", posterFit:"contain", tone:"#D8541E",
    taste:{heat:3, salt:4, savor:4, nutty:4, sweet:2, body:4, noodle:4, arom:3},
    price:{bag:null, cup:1780},
    releasedAt:"2026-05",
    desc:{ko:"삼양1963 라인의 큰컵. 우지(호주산 7.05%)와 팜유를 섞은 골든블렌드 오일로 튀긴 면에 대파·무·청양고추로 낸 파개장 국물을 부은 해장형 컵라면이다. 115g 475kcal·나트륨 1,890mg, 컬리·롯데마트 1,780원·CU 1,950원.",
          en:"The big cup of the Samyang 1963 line: noodles fried in a golden blend of beef tallow (7.05%, Australian) and palm oil, in a pagaejang broth of scallion, radish and green chili — a hangover-style cup. 115 g, 475 kcal, 1,890 mg sodium; ₩1,780 on Kurly and at Lotte Mart, ₩1,950 at CU."},
    points:{
      ko:["우지 7.05% 골든블렌드로 튀긴 고소한 면","대파·무·청양고추의 얼큰한 파개장 국물","115g 475kcal 큰컵"],
      en:["Noodles fried in the 7.05% beef-tallow golden blend","A hot pagaejang broth of scallion, radish and green chili","A 115 g, 475 kcal big cup"]},
    reviews:[
      {u:"국물파", s:5, sp:3, t:{ko:"우지라서 국물이 진하고 고소해요. 해장으로 딱이에요.",en:"The tallow makes the broth deep and nutty — a proper hangover bowl."}},
      {u:"해장러", s:4, sp:3, t:{ko:"대파 향이 확 올라오는데 맵지는 않아요. 115g이라 든든해요.",en:"Big scallion lift without much heat, and 115 g is filling."}},
      {u:"가성비헌터", s:4, sp:3, t:{ko:"1,780원이면 큰컵 중에서는 납득해요. CU는 1,950원이에요.",en:"₩1,780 is fair for a big cup; CU sells it at ₩1,950."}}]
  },
  {
    id:"tanggle-basil-bag", name:{ko:"탱글 바질토마토 프로틴 파스타",en:"Tanggle Basil Tomato Protein Pasta"}, brand:{ko:"삼양",en:"Samyang"},
    cat:"stir", formats:["bag"],
    posterUrl:"images/tanggle-basil-bag.jpg",
    posterFrom:"탱글 공식 홈페이지 제품컷", posterFit:"contain", tone:"#E05573",
    taste:{heat:1, salt:3, savor:4, nutty:3, sweet:3, body:3, noodle:5, arom:4},
    price:{bag:null, cup:null},
    releasedAt:"2025-04",
    desc:{ko:"병아리콩 단백질과 식이섬유를 담은 건면 파스타. 링귀니 모양 면에 바질 향과 진한 토마토 소스를 붙였고, 끓는 물에 4분이면 완성된다. 105g 345kcal·나트륨 840mg·단백질 17g.",
          en:"An air-dried pasta with chickpea protein and fibre: a linguine-style noodle in basil and deep tomato sauce, four minutes in boiling water. 105 g, 345 kcal, 840 mg sodium, 17 g protein."},
    points:{
      ko:["병아리콩 단백질 17g·식이섬유 4g","버진 올리브오일 대신 바질 향을 살린 토마토 소스","105g 345kcal·나트륨 840mg"],
      en:["17 g chickpea protein and 4 g fibre","Basil-forward tomato sauce","105 g, 345 kcal, 840 mg sodium"]},
    reviews:[
      {u:"헬시플레저", s:5, sp:2, t:{ko:"단백질 17g인데 345kcal예요. 다이어트 중 파스타 당길 때 좋아요.",en:"17 g protein at 345 kcal — my pasta craving on a diet."}},
      {u:"파스타러", s:4, sp:2, t:{ko:"면이 진짜 링귀니 같아요. 소스가 조금 더 있었으면 해요.",en:"The noodle really feels like linguine; I wanted more sauce."}},
      {u:"자취요리사", s:4, sp:2, t:{ko:"4분이면 끝이라 아침에 좋아요. 물 양은 꼭 지켜야 해요.",en:"Four minutes makes it a weekday breakfast — just measure the water."}}]
  },
  {
    id:"tanggle-mushroom-bag", name:{ko:"탱글 머쉬룸크림 프로틴 파스타",en:"Tanggle Mushroom Cream Protein Pasta"}, brand:{ko:"삼양",en:"Samyang"},
    cat:"stir", formats:["bag"],
    posterUrl:"images/tanggle-mushroom-bag.jpg",
    posterFrom:"탱글 공식 홈페이지 제품컷", posterFit:"contain", tone:"#7E9BD0",
    taste:{heat:1, salt:3, savor:4, nutty:3, sweet:2, body:4, noodle:5, arom:3},
    price:{bag:null, cup:null},
    releasedAt:"2025-03",
    desc:{ko:"양송이·표고버섯과 트러플 향을 크림 소스에 담은 프로틴 파스타. 꾸덕한 소스가 링귀니 면에 붙고, 병아리콩 단백질과 식이섬유가 들어간다. 105g 370kcal·나트륨 860mg·단백질 15.8g.",
          en:"Mushroom and truffle aroma in a thick cream sauce over linguine-style air-dried pasta, with chickpea protein and fibre. 105 g, 370 kcal, 860 mg sodium, 15.8 g protein."},
    points:{
      ko:["양송이·표고·트러플 향의 꾸덕한 크림","단백질 15.8g·식이섬유 6.3g","105g 370kcal·나트륨 860mg"],
      en:["Thick cream with button, shiitake and truffle aroma","15.8 g protein and 6.3 g fibre","105 g, 370 kcal, 860 mg sodium"]},
    reviews:[
      {u:"크림러버", s:5, sp:1, t:{ko:"소스가 진짜 꾸덕해요. 물 310ml 맞추는 게 핵심이에요.",en:"Seriously thick sauce — hitting the 310 ml water mark is the trick."}},
      {u:"버섯러버", s:5, sp:1, t:{ko:"트러플 향이 은은하게 올라와요. 컵라면이 아니라 파스타예요.",en:"A gentle truffle lift; this is pasta, not instant noodles."}},
      {u:"다이어트중", s:4, sp:1, t:{ko:"370kcal에 단백질까지 챙겨서 한 끼로 좋아요.",en:"370 kcal with protein — a real meal replacement for me."}}]
  },
  {
    id:"tanggle-garlic-bag", name:{ko:"탱글 갈릭오일 프로틴 파스타",en:"Tanggle Garlic Oil Protein Pasta"}, brand:{ko:"삼양",en:"Samyang"},
    cat:"stir", formats:["bag"],
    posterUrl:"images/tanggle-garlic-bag.jpg",
    posterFrom:"탱글 공식 홈페이지 제품컷", posterFit:"contain", tone:"#E4A03A",
    taste:{heat:2, salt:3, savor:4, nutty:3, sweet:1, body:3, noodle:5, arom:4},
    price:{bag:null, cup:null},
    releasedAt:"2025-04",
    desc:{ko:"스페인산 올리브오일과 마늘, 레드페퍼로 만든 오일 파스타. 스파게티처럼 얇은 건면에 알싸한 오일 소스가 배어든다. 100g 370kcal·나트륨 960mg·단백질 16g.",
          en:"An oil pasta of Spanish olive oil, garlic and red pepper on a thin air-dried spaghetti-style noodle. 100 g, 370 kcal, 960 mg sodium, 16 g protein."},
    points:{
      ko:["스페인산 올리브오일 + 마늘·레드페퍼","얇은 면에 배는 알싸한 오일 소스","100g 370kcal·단백질 16g"],
      en:["Spanish olive oil with garlic and red pepper","A thin noodle that absorbs the peppery oil","100 g, 370 kcal, 16 g protein"]},
    reviews:[
      {u:"알리오러버", s:5, sp:2, t:{ko:"마늘 향이 진짜 강해요. 전자레인지로 돌리면 더 꾸덕해요.",en:"Seriously garlicky; the microwave makes it creamier."}},
      {u:"파스타러", s:4, sp:2, t:{ko:"오일 파스타인데 느끼하지 않아요. 물 320ml 지켜 주세요.",en:"An oil pasta that stays light — stick to 320 ml of water."}},
      {u:"야식탐험가", s:4, sp:2, t:{ko:"밤에 먹어도 부담 없어요. 레드페퍼가 칼칼해요.",en:"Easy at night, with a peppery bite from the red pepper."}}]
  },
  {
    id:"tanggle-basil-bigcup", name:{ko:"탱글 바질토마토 프로틴파스타 큰컵",en:"Tanggle Basil Tomato Protein Pasta Big Cup"}, brand:{ko:"삼양",en:"Samyang"},
    cat:"stir", formats:["cup"],
    posterUrl:"images/tanggle-basil-bigcup.jpg",
    posterFrom:"탱글 공식 홈페이지 제품컷", posterFit:"contain", tone:"#D94B6B",
    taste:{heat:1, salt:3, savor:4, nutty:3, sweet:3, body:3, noodle:5, arom:4},
    price:{bag:null, cup:1980},
    releasedAt:"2025-06",
    desc:{ko:"탱글 바질토마토를 큰컵으로. 뜨거운 물을 물선까지 붓고 3분 뒤 액상소스와 분말스프를 비벼 먹는다. 105g 345kcal·나트륨 840mg·단백질 17g, 컬리 1,980원.",
          en:"The basil-tomato pasta in a big cup: hot water to the line, three minutes, then toss with the liquid sauce and powder. 105 g, 345 kcal, 840 mg sodium, 17 g protein; ₩1,980 on Kurly."},
    points:{
      ko:["끓이지 않고 물만 부으면 되는 큰컵","단백질 17g·345kcal","컬리 1,980원"],
      en:["No boiling — just add water to the big cup","17 g protein at 345 kcal","₩1,980 on Kurly"]},
    reviews:[
      {u:"사무실러", s:5, sp:1, t:{ko:"회사에서 물만 부어 먹을 수 있어서 최고예요.",en:"Perfect at the office — water only, no stove."}},
      {u:"헬시플레저", s:4, sp:1, t:{ko:"345kcal에 단백질까지. 소스가 조금 짜요.",en:"345 kcal with protein; the sauce runs a little salty."}},
      {u:"컵라면러", s:4, sp:2, t:{ko:"3분이면 파스타가 나와요. 면이 진짜 쫄깃해요.",en:"Pasta in three minutes, and the noodle stays springy."}}]
  },
  {
    id:"pulmuone-jjajang-gochu", name:{ko:"로스팅 짜장면 고추기름",en:"Roasting Jjajangmyeon Chili Oil"}, brand:{ko:"풀무원",en:"Pulmuone"},
    cat:"jjajang", formats:["bag"],
    posterUrl:"images/pulmuone-jjajang-gochu.jpg",
    posterFrom:"풀무원 공식몰 제품컷", posterFit:"contain", tone:"#B33A2A",
    taste:{heat:3, salt:4, savor:5, nutty:4, sweet:3, body:4, noodle:4, arom:2},
    price:{bag:1245, cup:null},
    releasedAt:"2024-12",
    desc:{ko:"로스팅 짜장면의 매운 버전. 트리플 로스팅한 춘장에 불맛 나는 고추기름을 따로 붙여, 기름을 나중에 넣고 매운맛을 조절할 수 있다. 튀기지 않은 건면. 102.5g 385kcal·나트륨 1,170mg, 4입 4,980원(개당 1,245원).",
          en:"The spicy take on Pulmuone's roasting jjajangmyeon: triple-roasted chunjang with a separate chili oil so you control the heat at the end, on air-dried noodles. 102.5 g, 385 kcal, 1,170 mg sodium; ₩4,980 for four (₩1,245 each)."},
    points:{
      ko:["불맛 고추기름을 따로 붙인 매운 짜장","트리플 로스팅 춘장의 진한 맛","102.5g 385kcal·4입 4,980원"],
      en:["A separate chili oil gives it a fire-roasted heat","Deep triple-roasted chunjang","102.5 g, 385 kcal, ₩4,980 for four"]},
    reviews:[
      {u:"짜장러", s:5, sp:3, t:{ko:"고추기름을 반만 넣으면 딱 좋아요. 짜장이 진해요.",en:"Half the chili oil is my sweet spot; the jjajang is deep."}},
      {u:"매운맛연구소", s:4, sp:4, t:{ko:"다 넣으면 꽤 매워요. 건면인데도 면이 쫄깃해요.",en:"All of it is properly hot, and the air-dried noodle stays chewy."}},
      {u:"가성비헌터", s:4, sp:3, t:{ko:"개당 1,245원이면 짜장라면 중에서는 조금 비싼 편이에요.",en:"₩1,245 a pack is on the pricey side for jjajang ramyun."}}]
  },
  {
    id:"pulmuone-seoul-jjajang", name:{ko:"로스팅 서울짜장",en:"Roasting Seoul Jjajang"}, brand:{ko:"풀무원",en:"Pulmuone"},
    cat:"jjajang", formats:["bag"],
    posterUrl:"images/pulmuone-seoul-jjajang.jpg",
    posterFrom:"풀무원 공식몰 제품컷", posterFit:"contain", tone:"#22262B",
    taste:{heat:1, salt:4, savor:5, nutty:4, sweet:3, body:4, noodle:4, arom:2},
    price:{bag:1363, cup:null},
    releasedAt:"2024-01",
    desc:{ko:"서울시와 풀무원이 함께 만든 서울시 공식 짜장라면. 발효 된장·돼지고기·양파로 만든 춘장을 마늘·양배추와 함께 100℃ 직화 솥에 네 번 볶았다. 튀기지 않은 건면. 99g 360kcal·나트륨 1,190mg, 4입 5,450원.",
          en:"Seoul's official jjajang ramyun, made with the city government: chunjang of fermented soybean paste, pork and onion, stir-fried four times in a 100 °C iron pot with garlic and cabbage, on air-dried noodles. 99 g, 360 kcal, 1,190 mg sodium; ₩5,450 for four."},
    points:{
      ko:["서울시 공식 짜장라면","100℃ 직화 솥에 네 번 볶은 춘장","99g 360kcal·4입 5,450원"],
      en:["Seoul's official jjajang ramyun","Chunjang roasted four times in a 100 °C iron pot","99 g, 360 kcal, ₩5,450 for four"]},
    reviews:[
      {u:"짜장러", s:5, sp:1, t:{ko:"중국집 짜장에 가까워요. 기름지지 않고 담백해요.",en:"Close to restaurant jjajang, and not greasy."}},
      {u:"관광굿즈", s:4, sp:1, t:{ko:"포장이 예뻐서 선물용으로 좋아요. 맛도 무난해요.",en:"The pack is gift-worthy and the taste is safe."}},
      {u:"가성비헌터", s:3, sp:1, t:{ko:"개당 1,363원은 조금 비싸요. 굿즈값이 붙은 것 같아요.",en:"₩1,363 a pack is pricey — you are paying for the souvenir."}}]
  },
  {
    id:"pulmuone-jeongmyeon", name:{ko:"자연은 맛있다 정면",en:"Pulmuone Nature Is Tasty Jeongmyeon"}, brand:{ko:"풀무원",en:"Pulmuone"},
    cat:"soup", formats:["bag"],
    posterUrl:"images/pulmuone-jeongmyeon.jpg",
    posterFrom:"메가마트 제품컷", posterFit:"contain", tone:"#2E7D46",
    taste:{heat:1, salt:4, savor:5, nutty:3, sweet:2, body:4, noodle:4, arom:3},
    price:{bag:995, cup:null},
    releasedAt:"2020-09",
    desc:{ko:"튀기지 않은 건면에 12가지 채소를 로스팅해 우린 100% 식물성 탕면. 102.8g 385kcal·나트륨 1,660mg. 4입 3,980원(개당 995원)에 판다.",
          en:"A non-fried noodle in a fully plant-based broth: twelve roasted vegetables, no meat stock. 102.8 g, 385 kcal, 1,660 mg sodium; sold in four-packs at ₩3,980 (₩995 each)."},
    points:{
      ko:["100% 식물성 원료로 낸 진한 채소 국물","튀기지 않은 건면이라 국물이 맑다","고기 육수 없이도 감칠맛이 남는 몇 안 되는 라면"],
      en:["A deep vegetable broth built only from plants","Non-fried noodle keeps the broth clear","One of few meat-free ramyun that still tastes full"]},
    reviews:[
      {u:"국물파", s:5, sp:2, t:{ko:"고기 없이 이 정도 국물이면 놀랍습니다.",en:"This much broth without meat is surprising."}},
      {u:"자취요리사", s:4, sp:2, t:{ko:"건면이라 부담 없고 채소 향이 진해요.",en:"Non-fried and light, with a strong vegetable aroma."}},
      {u:"매운맛연구소", s:3, sp:1, t:{ko:"맵기는 거의 없어요. 술 다음 날 먹기 좋습니다.",en:"Basically no heat — good the morning after."}}]
  },
  {
    id:"pulmuone-baekmyeon", name:{ko:"자연은 맛있다 백면",en:"Pulmuone Nature Is Tasty Baekmyeon"}, brand:{ko:"풀무원",en:"Pulmuone"},
    cat:"soup", formats:["bag"],
    posterUrl:"images/pulmuone-baekmyeon.jpg",
    posterFrom:"판매처 제품컷", posterFit:"contain", tone:"#E8E3D6",
    taste:{heat:1, salt:4, savor:5, nutty:2, sweet:2, body:3, noodle:4, arom:2},
    price:{bag:995, cup:null},
    releasedAt:"2020-09",
    desc:{ko:"백합·바지락·새우를 로스팅해 낸 하얀 조개곰탕면. 101.5g 375kcal·나트륨 1,640mg. 4입 3,980원(개당 995원).",
          en:"A white clam-and-bone broth ramyun: roasted clam, shijimi and shrimp with a sagol base. 101.5 g, 375 kcal, 1,640 mg sodium; four-pack ₩3,980."},
    points:{
      ko:["조개와 사골을 함께 우린 하얀 국물","비린 맛 없이 시원한 해물 감칠맛","건면이라 국물이 뿌옇지 않다"],
      en:["White broth of clam and beef bone","Clean seafood savouriness without fishiness","Non-fried noodle keeps it from turning cloudy"]},
    reviews:[
      {u:"해물러버", s:5, sp:2, t:{ko:"조개 국물이 진짜 조개 맛이에요.",en:"The broth actually tastes of clam."}},
      {u:"위가약한사람", s:4, sp:1, t:{ko:"하얀 국물이라 속이 편해요.",en:"White broth sits easy on my stomach."}},
      {u:"면치기장인", s:4, sp:1, t:{ko:"건면인데도 면발이 잘 불지 않아요.",en:"Even as a dry noodle it does not go soft."}}]
  },
  {
    id:"paldofood-ari-ganjang-butter", name:{ko:"아리 모던누들 간장버터",en:"Ari Modern Noodle Soy Butter"}, brand:{ko:"팔도",en:"Paldo"},
    cat:"stir", formats:["bag"],
    posterUrl:"images/paldofood-ari-ganjang-butter.jpg",
    posterFrom:"팔도 공식 홈페이지", posterFit:"contain", tone:"#D9B676",
    taste:{heat:1, salt:4, savor:5, nutty:4, sweet:3, body:4, noodle:4, arom:3},
    price:{bag:null, cup:null},
    releasedAt:"2025-04",
    desc:{ko:"간장과 버터, 구운 마늘을 섞은 담백 고소한 볶음면. 545kcal·나트륨 1,160mg.",
          en:"A dry stir noodle dressed with soy sauce, butter and roasted garlic — savoury and mild. 545 kcal, 1,160 mg sodium."},
    points:{
      ko:["버터에 간장을 섞은 고소한 소스","구운 마늘 향이 뒤에서 받쳐 준다","국물 없이 비벼 먹는 담백한 쪽"],
      en:["Butter and soy sauce in one savoury dressing","Roasted garlic sits underneath","Mixed dry, on the mild side"]},
    reviews:[
      {u:"파스타러", s:5, sp:2, t:{ko:"버터 향이 진해서 라면 같지 않아요.",en:"So buttery it barely tastes like instant noodles."}},
      {u:"야식탐험가", s:4, sp:2, t:{ko:"맵지 않아서 아이도 먹어요.",en:"Not spicy, so my kid eats it too."}},
      {u:"가성비헌터", s:4, sp:3, t:{ko:"양은 적은데 맛은 진해요.",en:"Small portion but a strong flavour."}}]
  },
  {
    id:"paldofood-ari-bongole-cup", name:{ko:"아리 모던누들 봉골레 컵",en:"Ari Modern Noodle Vongole Cup"}, brand:{ko:"팔도",en:"Paldo"},
    cat:"stir", formats:["cup"],
    posterUrl:"images/paldofood-ari-bongole-cup.jpg",
    posterFrom:"팔도 공식 홈페이지", posterFit:"contain", tone:"#5E8C6A",
    taste:{heat:1, salt:4, savor:5, nutty:3, sweet:2, body:4, noodle:4, arom:3},
    price:{bag:null, cup:null},
    releasedAt:"2025-04",
    desc:{ko:"바지락과 마늘, 올리브 오일로 낸 봉골레 볶음면의 컵 버전. 570kcal·나트륨 1,190mg.",
          en:"The cup version of the vongole stir noodle — clam, garlic and olive oil. 570 kcal, 1,190 mg sodium."},
    points:{
      ko:["바지락 향이 살아 있는 봉골레 소스","기름에 비벼 먹는 파스타형 면","컵인데도 소스가 넉넉하다"],
      en:["Clam-forward vongole sauce","Oil-dressed pasta-style noodle","Generous sauce for a cup"]},
    reviews:[
      {u:"파스타러", s:5, sp:2, t:{ko:"컵라면에서 조개 맛이 이렇게 나다니.",en:"Clam flavour this clear from a cup."}},
      {u:"컵라면러", s:4, sp:2, t:{ko:"물 버리기 귀찮은 날 딱이에요.",en:"Perfect when you cannot be bothered draining."}},
      {u:"치즈한장", s:4, sp:1, t:{ko:"좀 짜요. 물 조금 적게 넣는 게 좋아요.",en:"A bit salty — use a little less water."}}]
  },
  {
    id:"paldofood-teumsae-ipmun", name:{ko:"틈새라면 입문용",en:"Teumsae Ramyeon Starter"}, brand:{ko:"팔도",en:"Paldo"},
    cat:"soup", formats:["bag"],
    posterUrl:"images/paldofood-teumsae-ipmun.jpg",
    posterFrom:"팔도 공식 홈페이지", posterFit:"contain", tone:"#E23B2E",
    taste:{heat:3, salt:4, savor:4, nutty:3, sweet:2, body:4, noodle:3, arom:4},
    price:{bag:null, cup:null},
    releasedAt:"2025-06",
    desc:{ko:"틈새라면의 매운맛을 낮춰 처음 먹는 사람도 들일 수 있게 만든 입문용 봉지. 120g 505kcal·나트륨 1,790mg.",
          en:"A lower-heat Teumsae bag for first-timers: the same chili-forward broth, dialled back. 120 g, 505 kcal, 1,790 mg sodium."},
    points:{
      ko:["틈새 특유의 마늘·고추 향은 그대로","매운맛만 낮춰 입문자가 먹기 좋다","국물이 진해 밥 말아 먹기 좋다"],
      en:["Keeps the garlic-and-chili aroma of Teumsae","Only the heat is lowered for beginners","Deep broth that takes rice well"]},
    reviews:[
      {u:"맵찔이", s:5, sp:3, t:{ko:"틈새는 무리였는데 이건 먹을 만해요.",en:"Teumsae was too much for me; this one works."}},
      {u:"매운맛연구소", s:4, sp:3, t:{ko:"기존 틈새보다 확실히 순해요.",en:"Clearly milder than the original."}},
      {u:"국물파", s:5, sp:3, t:{ko:"국물이 진해서 좋아요.",en:"I like how deep the broth is."}}]
  },
  {
    id:"paldofood-kimchi-kokkomyeon", name:{ko:"김치 꼬꼬면 왕컵",en:"Kimchi Kokkomyeon King Cup"}, brand:{ko:"팔도",en:"Paldo"},
    cat:"soup", formats:["cup"],
    posterUrl:"images/paldofood-kimchi-kkokkomyeon.jpg",
    posterFrom:"팔도 공식 홈페이지", posterFit:"contain", tone:"#D8261F",
    taste:{heat:3, salt:4, savor:4, nutty:2, sweet:2, body:4, noodle:3, arom:4},
    price:{bag:null, cup:null},
    releasedAt:"2023-03",
    desc:{ko:"꼬꼬면의 닭 육수에 김치를 더한 왕컵. 450kcal·나트륨 1,790mg.",
          en:"Kokkomyeon's chicken broth with kimchi in a king cup. 450 kcal, 1,790 mg sodium."},
    points:{
      ko:["닭 육수에 김치 산미가 얹힌 국물","왕컵이라 사리 추가 없이도 든든","얼큰하지만 김치 맛이 앞서지 않는다"],
      en:["Chicken broth with a kimchi tang","A king cup that fills on its own","Spicy without the kimchi taking over"]},
    reviews:[
      {u:"국물파", s:4, sp:3, t:{ko:"김치 맛이 은은하게 올라와요.",en:"The kimchi comes up gently."}},
      {u:"컵라면러", s:4, sp:3, t:{ko:"양이 많아서 저녁으로 먹었어요.",en:"Big enough that I had it for dinner."}},
      {u:"해물러버", s:3, sp:2, t:{ko:"닭 육수가 조금 약해요.",en:"The chicken broth is a little thin."}}]
  },
  {
    id:"paldofood-ilpum-haemul-cup", name:{ko:"일품 해물라면왕컵",en:"Ilpum Seafood Ramyeon King Cup"}, brand:{ko:"팔도",en:"Paldo"},
    cat:"soup", formats:["cup"],
    posterUrl:"images/paldofood-ilpum-haemul-cup.jpg",
    posterFrom:"팔도 공식 홈페이지", posterFit:"contain", tone:"#2C5C8A",
    taste:{heat:3, salt:4, savor:5, nutty:2, sweet:1, body:4, noodle:3, arom:3},
    price:{bag:null, cup:null},
    releasedAt:"2022-09",
    desc:{ko:"일품해물라면의 왕컵. 오징어·새우 건더기와 얼큰한 해물 국물. 485kcal·나트륨 1,680mg.",
          en:"The king-cup take on Ilpum seafood ramyun: squid and shrimp flakes in a hot seafood broth. 485 kcal, 1,680 mg sodium."},
    points:{
      ko:["오징어·새우 건더기가 넉넉하다","시원하고 얼큰한 해물 국물","왕컵이라 면 양이 많다"],
      en:["Plenty of squid and shrimp flakes","Bright, hot seafood broth","More noodle than a standard cup"]},
    reviews:[
      {u:"해물러버", s:5, sp:3, t:{ko:"해물 건더기가 진짜 들어 있어요.",en:"There is actual seafood in it."}},
      {u:"국물파", s:4, sp:3, t:{ko:"국물이 시원하고 얼큰해요.",en:"The broth is clean and hot."}},
      {u:"가성비헌터", s:4, sp:2, t:{ko:"왕컵 중에서는 국물이 제일 나아요.",en:"Best broth among the king cups."}}]
  },
  {
    id:"paldofood-teumsae-kimchi-cup", name:{ko:"틈새라면 매운김치 왕컵",en:"Teumsae Ramyeon Hot Kimchi King Cup"}, brand:{ko:"팔도",en:"Paldo"},
    cat:"soup", formats:["cup"],
    posterUrl:"images/paldofood-teumsae-kimchi-cup.jpg",
    posterFrom:"팔도 공식 홈페이지", posterFit:"contain", tone:"#B3241C",
    taste:{heat:5, salt:4, savor:4, nutty:2, sweet:1, body:4, noodle:3, arom:5},
    price:{bag:null, cup:null},
    releasedAt:"2024-05",
    desc:{ko:"틈새라면 매운김치의 왕컵. 김치와 고추 매운맛이 함께 오는 얼큰한 국물. 450kcal·나트륨 1,670mg.",
          en:"The king cup of Teumsae hot-kimchi: kimchi and chili heat arriving together. 450 kcal, 1,670 mg sodium."},
    points:{
      ko:["김치 산미와 고추 매운맛이 같이 온다","왕컵이라 매운 국물을 오래 먹을 수 있다","해장용으로도 쓰는 맵기"],
      en:["Kimchi tang and chili heat in the same spoon","A king cup lets the hot broth last","Hot enough to double as a hangover bowl"]},
    reviews:[
      {u:"매운맛연구소", s:5, sp:5, t:{ko:"김치 맛과 매운맛이 따로 놀지 않아요.",en:"The kimchi and the heat actually work together."}},
      {u:"숙취엔라면", s:4, sp:5, t:{ko:"다음 날 아침에 국물까지 먹었어요.",en:"I drank the broth the morning after."}},
      {u:"맵찔이", s:3, sp:4, t:{ko:"맛은 좋은데 저한테는 너무 매워요.",en:"Tastes great, too hot for me."}}]
  },
  {
    id:"paldo-kkokomyeon-wangcup", name:{ko:"꼬꼬면 왕컵",en:"Kkokkomyeon King Cup"}, brand:{ko:"팔도",en:"Paldo"},
    cat:"soup", formats:["cup"],
    posterUrl:"images/paldo-kkokomyeon-wangcup.jpg",
    posterFrom:"팔도 공식 홈페이지", posterFit:"contain", tone:"#F2C51D",
    taste:{heat:1, salt:4, savor:4, nutty:2, sweet:1, body:3, noodle:3, arom:2},
    price:{bag:null, cup:null},
    desc:{ko:"닭 육수로 낸 담백한 꼬꼬면 국물을 왕컵에 담았다. 매운맛은 거의 없고 닭 국물의 구수함과 후추 향이 중심이다. 105g 455kcal·나트륨 1,610mg.",
          en:"Kkokkomyeon's clean chicken broth in a king cup: barely any heat, all savoury chicken and pepper. 105 g, 455 kcal, 1,610 mg sodium."},
    points:{
      ko:["닭 육수와 후추 향의 담백한 국물","매운맛이 거의 없어 부담 없이 먹는다","105g 왕컵, 455kcal·나트륨 1,610mg"],
      en:["Clean chicken-and-pepper broth","Almost no heat — an easy bowl","105 g king cup: 455 kcal, 1,610 mg sodium"]},
    reviews:[
      {u:"순한맛파", s:5, sp:1, t:{ko:"닭 국물이 진짜 닭 국물이에요. 매운 거 못 먹어도 이건 먹어요.",en:"The chicken broth actually tastes like chicken; even I can eat this."}},
      {u:"숙취엔라면", s:4, sp:1, t:{ko:"해장으로 부드러워요. 후추 향이 좋아요.",en:"Gentle enough for a hangover; the pepper note is nice."}},
      {u:"매운맛연구소", s:3, sp:1, t:{ko:"맛은 깔끔한데 저는 좀 심심해요.",en:"Clean, but a bit plain for me."}}]
  },
  {
    id:"paldo-jjajangmyeon", name:{ko:"팔도짜장면",en:"Paldo Jjajangmyeon"}, brand:{ko:"팔도",en:"Paldo"},
    cat:"jjajang", formats:["bag"],
    posterUrl:"images/paldo-jjajangmyeon.jpg",
    posterFrom:"팔도 공식 홈페이지", posterFit:"contain", tone:"#5B3A24",
    taste:{heat:1, salt:4, savor:4, nutty:3, sweet:3, body:4, noodle:4, arom:3},
    price:{bag:null, cup:null},
    desc:{ko:"팔도의 오래된 짜장 봉지면. 203g 한 봉지에 면과 춘장 소스가 넉넉히 들어 담백하고 구수한 짜장 맛을 낸다. 203g 595kcal·나트륨 1,250mg으로 짜장 중 나트륨은 낮은 편이다.",
          en:"Paldo's long-running jjajang bag: a generous 203 g pack of noodles and chunjang sauce, savoury rather than sweet. 595 kcal, 1,250 mg sodium — low for jjajang."},
    points:{
      ko:["203g 한 봉지의 넉넉한 양","춘장의 구수함이 앞서는 담백한 짜장","595kcal·나트륨 1,250mg"],
      en:["A generous 203 g pack","Savoury chunjang rather than sweet","595 kcal, 1,250 mg sodium"]},
    reviews:[
      {u:"짜장파", s:4, sp:1, t:{ko:"옛날 짜장면 맛이에요. 양이 많아서 좋아요.",en:"Tastes like old-school jjajangmyeon, and there is plenty of it."}},
      {u:"자취요리사", s:4, sp:1, t:{ko:"계란 올리고 밥 말아 먹으면 두 끼예요.",en:"An egg on top and rice after — that is two meals."}},
      {u:"맵찔이", s:4, sp:1, t:{ko:"달지 않고 짭짤한 짜장이라 좋아요.",en:"Not sweet — a savoury jjajang, which I prefer."}}]
  },
  {
    id:"paldo-namja-cup", name:{ko:"남자라면컵",en:"Namja Ramyun Cup"}, brand:{ko:"팔도",en:"Paldo"},
    cat:"soup", formats:["cup"],
    posterUrl:"images/paldo-namja-cup.jpg",
    posterFrom:"팔도 공식 홈페이지", posterFit:"contain", tone:"#1C2A4A",
    taste:{heat:4, salt:5, savor:4, nutty:2, sweet:1, body:4, noodle:3, arom:4},
    price:{bag:null, cup:null},
    desc:{ko:"남자라면의 진한 고추 국물을 컵으로 옮겼다. 짠맛과 매운맛이 앞에 서는 굵직한 맛으로, 440kcal·나트륨 1,840mg이다.",
          en:"Namja Ramyun's heavy chili broth in a cup: salt and heat up front, a blunt, big-flavoured bowl at 440 kcal and 1,840 mg sodium."},
    points:{
      ko:["짠맛·매운맛이 앞서는 굵직한 국물","440kcal·나트륨 1,840mg","봉지 남자라면의 컵 버전"],
      en:["Salt and heat lead — a blunt, big broth","440 kcal, 1,840 mg sodium","The cup version of bag Namja Ramyun"]},
    reviews:[
      {u:"국물파", s:4, sp:4, t:{ko:"봉지보다 국물이 더 짜고 진해요. 해장에 좋아요.",en:"Saltier and deeper than the bag; good for a hangover."}},
      {u:"매운맛연구소", s:4, sp:4, t:{ko:"옛날 라면 맛 그대로예요. 요즘 라면보다 투박해요.",en:"Exactly the old-school taste — rougher than modern ramyun."}},
      {u:"맵찔이", s:3, sp:4, t:{ko:"맵고 짜서 물을 꼭 더 넣어야 해요.",en:"Hot and salty — you really need extra water."}}]
  },
  {
    id:"paldo-bibimmyeon-cup", name:{ko:"팔도 비빔면컵",en:"Paldo Bibimmyeon Cup"}, brand:{ko:"팔도",en:"Paldo"},
    cat:"mix", formats:["cup"],
    posterUrl:"images/paldo-bibimmyeon-cup.jpg",
    posterFrom:"팔도 공식 홈페이지", posterFit:"contain", tone:"#2E6FB7",
    taste:{heat:3, salt:3, savor:3, nutty:2, sweet:4, body:2, noodle:3, arom:3},
    price:{bag:null, cup:null},
    desc:{ko:"팔도비빔면의 새콤달콤한 양념을 컵에 담았다. 물을 버리고 비벼 먹는 115g 컵으로, 465kcal·나트륨 1,190mg이다.",
          en:"Paldo Bibimmyeon's sweet-sour sauce in a cup: drain and toss, 115 g, 465 kcal, 1,190 mg sodium."},
    points:{
      ko:["새콤달콤한 팔도비빔면 양념 그대로","물 버리고 비비는 115g 컵","465kcal·나트륨 1,190mg"],
      en:["The same sweet-sour bibimmyeon sauce","A 115 g drain-and-toss cup","465 kcal, 1,190 mg sodium"]},
    reviews:[
      {u:"비빔면덕후", s:5, sp:3, t:{ko:"봉지랑 맛이 똑같아요. 컵이라 더 편해요.",en:"Tastes exactly like the bag, only easier."}},
      {u:"여름엔비빔", s:4, sp:3, t:{ko:"찬물에 헹구면 더 쫄깃해요. 양은 조금 적어요.",en:"Rinse in cold water for more bite; the portion is small."}},
      {u:"맵찔이", s:4, sp:2, t:{ko:"달아서 먹기 편해요. 매운맛은 거의 없어요.",en:"Sweet and easy; barely any heat."}}]
  },
  {
    id:"noodlefit-jjapaguri", name:{ko:"누들핏 짜파구리맛",en:"Noodlefit Jjapaguri"}, brand:{ko:"농심",en:"Nongshim"},
    cat:"stir", formats:["cup"],
    posterUrl:"images/noodlefit-jjapaguri-cup.jpg",
    posterFrom:"농심몰", posterFit:"contain", tone:"#3E7C2E",
    taste:{heat:2, salt:4, savor:4, nutty:2, sweet:2, body:3, noodle:2, arom:3},
    price:{bag:null, cup:1650},
    desc:{ko:"농심 누들핏 라인의 짜파구리맛. 짜장과 너구리 해물 맛을 한 컵에 겹친 41.5g 소용량으로, 135kcal·나트륨 578mg이다. 농심몰 낱개 1,650원.",
          en:"The jjapaguri flavour of Nongshim's light Noodlefit line: jjajang layered with Neoguri's seafood note in a 41.5 g cup, 135 kcal and 578 mg sodium. ₩1,650 a cup on Nongshim Mall."},
    points:{
      ko:["짜장+너구리 해물 맛을 한 컵에","41.5g·135kcal·나트륨 578mg의 소용량","농심몰 낱개 1,650원"],
      en:["Jjajang plus Neoguri seafood in one cup","A small 41.5 g cup: 135 kcal, 578 mg sodium","₩1,650 a cup on Nongshim Mall"]},
    reviews:[
      {u:"다이어터", s:4, sp:2, t:{ko:"135kcal라 밤에 먹어도 부담이 없어요.",en:"At 135 kcal it is a guilt-free late snack."}},
      {u:"짜파구리팬", s:4, sp:2, t:{ko:"짜파구리 맛이 나요. 양은 진짜 적어요.",en:"It really tastes like jjapaguri — just a tiny portion."}},
      {u:"국물파", s:3, sp:2, t:{ko:"국물이 없어서 아쉽지만 맛은 좋아요.",en:"I miss the broth, but the flavour is good."}}]
  },
  {
    id:"harim-yangpun-kimchi", name:{ko:"양푼 김치찌개면",en:"Yangpun Kimchi-jjigae Myeon"}, brand:{ko:"하림",en:"Harim"},
    cat:"soup", formats:["bag","cup"],
    posterUrl:"images/harim-yangpun-kimchi.jpg",
    posterFrom:"하림 판매처 제품컷", posterFit:"contain", tone:"#B0231C",
    taste:{heat:3, salt:5, savor:4, nutty:2, sweet:2, body:4, noodle:3, arom:4},
    price:{bag:840, cup:null},
    desc:{ko:"진한 돼지 김치찌개를 그대로 옮긴 하림 양푼 라인. 봉지 112g 480kcal·나트륨 1,630mg, 컵 102g 460kcal·나트륨 1,570mg으로 김치와 돼지고기 기름의 구수함이 진하다.",
          en:"Harim's Yangpun line, built on a thick pork kimchi-jjigae: 112 g bag at 480 kcal and 1,630 mg sodium, 102 g cup at 460 kcal and 1,570 mg. Deep kimchi tang and pork fat."},
    points:{
      ko:["돼지고기 김치찌개를 옮긴 진한 국물","봉지 112g·480kcal, 컵 102g·460kcal","김치 산미와 돼지기름의 구수함"],
      en:["A thick pork kimchi-jjigae broth","112 g bag, 480 kcal; 102 g cup, 460 kcal","Kimchi tang with pork-fat savour"]},
    reviews:[
      {u:"김치찌개파", s:5, sp:3, t:{ko:"김치찌개에 라면 넣은 맛이에요. 돼지기름이 진해요.",en:"Tastes like ramyun dropped into kimchi-jjigae — the pork fat is rich."}},
      {u:"자취요리사", s:4, sp:3, t:{ko:"봉지로 끓이고 밥 말면 두 끼예요. 짭짤해요.",en:"Boil the bag, add rice, and that is two meals. Quite salty."}},
      {u:"맵찔이", s:3, sp:3, t:{ko:"맵지는 않은데 짠맛이 세서 물을 더 넣었어요.",en:"Not hot, but salty enough that I added water."}}]
  },
  {
    id:"cupnoodle-jjajang", name:{ko:"컵누들 짜장맛",en:"Cup Noodle Jjajang"}, brand:{ko:"오뚜기",en:"Ottogi"},
    cat:"jjajang", formats:["cup"],
    posterUrl:"images/cupnoodle-jjajang.jpg",
    posterFrom:"오뚜기 판매처 제품컷", posterFit:"contain", tone:"#E8C21A",
    taste:{heat:1, salt:3, savor:3, nutty:2, sweet:2, body:2, noodle:3, arom:2},
    price:{bag:null, cup:null},
    desc:{ko:"컵누들 라인의 짜장맛. 당면에 춘장 소스를 비벼 먹는 40.5g 소컵으로, 170kcal에 나트륨도 낮은 편이다. 가볍게 짜장이 당길 때 쓰는 컵.",
          en:"The jjajang flavour of Cup Noodle: glass noodles tossed in chunjang sauce, 40.5 g and 170 kcal, with low sodium. A light jjajang fix."},
    points:{
      ko:["당면에 춘장 소스를 비비는 40.5g 소컵","170kcal로 가볍다","매운맛이 거의 없는 순한 짜장"],
      en:["40.5 g cup of glass noodles in chunjang","Only 170 kcal","Almost no heat — a mild jjajang"]},
    reviews:[
      {u:"다이어터", s:4, sp:1, t:{ko:"170kcal인데 짜장 맛이 나서 좋아요.",en:"170 kcal and it still tastes like jjajang."}},
      {u:"컵누들러", s:4, sp:1, t:{ko:"당면이라 금방 불어요. 양은 적어요.",en:"Glass noodles soften fast; the portion is small."}},
      {u:"맵찔이", s:4, sp:1, t:{ko:"순하고 달지 않아서 먹기 편해요.",en:"Mild and not sweet — easy to eat."}}]
  },
  {
    id:"nobrand-jjajang-hangeureut", name:{ko:"노브랜드 짜장한그릇",en:"No Brand Jjajang Hangreut"}, brand:{ko:"이마트 노브랜드",en:"E-mart No Brand"},
    cat:"jjajang", formats:["bag"],
    posterUrl:"images/nobrand-jjajang-hangeureut.jpg",
    posterFrom:"노브랜드 판매처 제품컷", posterFit:"contain", tone:"#8A1E1E",
    taste:{heat:1, salt:4, savor:4, nutty:3, sweet:2, body:4, noodle:3, arom:3},
    price:{bag:566, cup:null},
    desc:{ko:"이마트 PB 노브랜드의 짜장 봉지면. 진한 춘장 소스와 밥에 비벼 먹기 좋은 진한 맛으로, 115g 475kcal이다. 5개입 2,830원(봉당 566원)에 판다.",
          en:"E-mart's No Brand jjajang bag: a thick chunjang sauce made to go over rice, 115 g and 475 kcal. Sold as a five-pack for ₩2,830 (₩566 each)."},
    points:{
      ko:["진한 춘장 소스의 짜장한그릇","115g·475kcal, 5개입 2,830원","밥에 비벼 먹기 좋은 진한 맛"],
      en:["A thick chunjang jjajang","115 g, 475 kcal; ₩2,830 for five","Rich enough to toss with rice"]},
    reviews:[
      {u:"가성비파", s:5, sp:1, t:{ko:"봉당 566원인데 맛이 좋아요. 밥 비벼 먹으면 최고.",en:"₩566 a pack and it tastes good — great over rice."}},
      {u:"자취요리사", s:4, sp:1, t:{ko:"소스가 진해서 양념이 모자라지 않아요.",en:"The sauce is thick enough that you never run short."}},
      {u:"짜장파", s:3, sp:1, t:{ko:"조금 짜요. 물 조절이 중요해요.",en:"A little salty — watch the water."}}]
  },
  {
    id:"nobrand-haemul-hangeureut", name:{ko:"노브랜드 라면한그릇 해물맛",en:"No Brand Ramyun Hangreut Seafood"}, brand:{ko:"이마트 노브랜드",en:"E-mart No Brand"},
    cat:"soup", formats:["bag"],
    posterUrl:"images/nobrand-haemul-hangeureut.jpg",
    posterFrom:"노브랜드 판매처 제품컷", posterFit:"contain", tone:"#E8501E",
    taste:{heat:2, salt:4, savor:4, nutty:2, sweet:2, body:3, noodle:3, arom:3},
    price:{bag:566, cup:null},
    desc:{ko:"이마트 PB 노브랜드의 건면 해물 라면. 94g 340kcal로 가볍고, 해물 국물에 건면 특유의 담백함이 살아 있다. 5개입 2,830원(봉당 566원).",
          en:"No Brand's air-dried seafood ramyun: light at 94 g and 340 kcal, with a clean seafood broth over dried noodles. ₩2,830 for five (₩566 each)."},
    points:{
      ko:["건면이라 담백하고 부담이 적다","94g·340kcal의 가벼운 한 봉지","5개입 2,830원(봉당 566원)"],
      en:["Air-dried noodles — light and clean","94 g, 340 kcal a pack","₩2,830 for five (₩566 each)"]},
    reviews:[
      {u:"가성비파", s:4, sp:2, t:{ko:"건면이라 국물이 깔끔해요. 가격도 좋아요.",en:"Dried noodles keep the broth clean, and the price is right."}},
      {u:"다이어터", s:4, sp:2, t:{ko:"340kcal이라 야식으로 부담 없어요.",en:"340 kcal makes it an easy late-night bowl."}},
      {u:"해물파", s:3, sp:2, t:{ko:"해물 향은 은은해요. 건더기는 적어요.",en:"The seafood note is subtle; not many toppings."}}]
  },
  {
    id:"nobrand-wanmyeongak-jjamppong", name:{ko:"노브랜드 완면각 짬뽕",en:"No Brand Wanmyeongak Jjamppong"}, brand:{ko:"이마트 노브랜드",en:"E-mart No Brand"},
    cat:"soup", formats:["cup"],
    posterUrl:"images/nobrand-wanmyeongak-jjamppong.jpg",
    posterFrom:"노브랜드 판매처 제품컷", posterFit:"contain", tone:"#C8391F",
    taste:{heat:3, salt:4, savor:4, nutty:2, sweet:2, body:3, noodle:3, arom:4},
    price:{bag:null, cup:970},
    desc:{ko:"이마트 PB 노브랜드의 완면각 짬뽕. 얼큰한 해물 짬뽕 국물에 넓적한 완면각 면을 쓴 105g 컵으로, 410kcal·나트륨 1,890mg이다. 에누리 최저가 970원.",
          en:"No Brand's Wanmyeongak jjamppong: a hot seafood jjamppong broth with wide wanmyeongak noodles in a 105 g cup, 410 kcal and 1,890 mg sodium; from ₩970 online."},
    points:{
      ko:["얼큰한 해물 짬뽕 국물","넓적한 완면각 면","105g·410kcal·나트륨 1,890mg, 970원"],
      en:["A hot seafood jjamppong broth","Wide wanmyeongak noodles","105 g, 410 kcal, 1,890 mg sodium, from ₩970"]},
    reviews:[
      {u:"가성비파", s:4, sp:3, t:{ko:"970원인데 짬뽕 국물이 진해요. 면도 넓적해요.",en:"₩970 and the jjamppong broth is deep; the noodles are wide."}},
      {u:"해물파", s:4, sp:3, t:{ko:"해물 건더기는 적지만 국물 맛은 좋아요.",en:"Few toppings, but the broth tastes right."}},
      {u:"맵찔이", s:3, sp:3, t:{ko:"칼칼한데 많이 맵지는 않아요.",en:"It has a kick but is not too hot."}}]
  },
  {
    id:"soon-ansung", name:{ko:"순하군 안성탕면",en:"Soonhagun Ansungtangmyun"}, brand:{ko:"농심",en:"Nongshim"},
    cat:"soup", formats:["bag"],
    posterUrl:"images/soon-ansung.jpg",
    posterFrom:"이마트몰 제품컷", tone:"#E0A94A",
    taste:{heat:1, salt:3, savor:4, nutty:3, sweet:1, body:3, noodle:3, arom:2},
    price:{bag:750, cup:null},
    desc:{ko:"안성탕면을 더 순하게 다듬어 2023년 40주년에 낸 봉지면. 125g 525kcal, 나트륨 1,790mg으로 원조와 같은 중량이지만 고추를 덜어 국물이 부드럽다. 이마트 5입 3,750원(봉당 750원).",en:"Ansungtangmyun softened for its 40th anniversary in 2023: 125 g, 525 kcal, 1,790 mg sodium. Same weight as the original, less chili, a gentler broth. ₩3,750 for five at E-mart (₩750 each).",zh:"2023年40周年推出的清淡版安城汤面。125g、525kcal、钠1,790mg，分量与原版相同，但减少了辣椒，汤更柔和。易买得5包3,750韩元（每包750韩元）。",ja:"2023年の40周年に登場した、辛さを抑えた安城タンミョン。125g・525kcal・ナトリウム1,790mgで原版と同じ量ながら唐辛子を控え、スープがやさしい。Eマート5袋3,750ウォン（1袋750ウォン）。",th:"อันซองทังมยอนรสอ่อนที่ออกในปี 2023 ฉลองครบ 40 ปี 125 กรัม 525 กิโลแคลอรี โซเดียม 1,790 มก. น้ำหนักเท่าต้นฉบับแต่ลดพริกลง น้ำซุปนุ่มนวล อีมาร์ท 5 ซอง 3,750 วอน (ซองละ 750 วอน)",vi:"Ansungtangmyun bản dịu ra mắt dịp 40 năm 2023: 125 g, 525 kcal, natri 1,790 mg. Cùng trọng lượng bản gốc nhưng bớt ớt, nước dùng êm hơn. E-mart 5 gói 3.750 won (750 won/gói).",es:"Ansungtangmyun suavizado por su 40 aniversario en 2023: 125 g, 525 kcal, 1.790 mg de sodio. Mismo peso que el original, menos chile y caldo más suave. 3.750 wones por cinco en E-mart (750 cada uno)."},
    points:{ko:["고추를 덜어 국물이 순하다","원조와 같은 125g·525kcal","아이와 매운맛이 약한 사람에게 맞는 선택"],
      en:["Less chili, a gentler broth","Same 125 g and 525 kcal as the original","The pick for kids and anyone avoiding heat"]},
    reviews:[
      {u:"아이엄마", s:5, sp:1, t:{ko:"안성탕면은 조금 매웠는데 이건 아이가 다 먹어요.",en:"Regular Ansung was a bit hot; my kid finishes this one."}},
      {u:"맵찔이", s:4, sp:1, t:{ko:"국물이 구수한데 자극이 없어서 좋아요.",en:"Savoury broth with no sting — exactly what I wanted."}},
      {u:"국물파", s:4, sp:2, t:{ko:"원조보다 힘이 빠지긴 해요. 대신 부담이 없어요.",en:"Lighter than the original, but easy on you."}}
    ]
  },
  {
    id:"saengsaeng-napjak-tteokbokki", name:{ko:"생생납작떡볶이면",en:"Saengsaeng Flat Tteokbokki Noodles"}, brand:{ko:"농심",en:"Nongshim"},
    cat:"stir", formats:["bag"],
    posterUrl:"images/saengsaeng-napjak-tteokbokki.jpg",
    posterFrom:"이마트몰 제품컷", tone:"#D64C2B",
    taste:{heat:3, salt:4, savor:4, nutty:2, sweet:4, body:3, noodle:4, arom:3},
    price:{bag:2180, cup:null},
    desc:{ko:"건면에 납작한 떡을 더해 볶아 먹는 떡볶이면. 258g 565kcal, 나트륨 1,870mg. 2025년 10월 14일 출시했고 이마트에서 2,180원에 판다.",en:"Air-dried noodles with flat rice cakes, stir-fried like tteokbokki: 258 g, 565 kcal, 1,870 mg sodium. Launched 14 October 2025; ₩2,180 at E-mart.",zh:"加入扁年糕、干面拌炒的炒年糕面。258g、565kcal、钠1,870mg。2025年10月14日上市，易买得2,180韩元。",ja:"平たいトック入りで炒めて食べるトッポッキ麺。258g・565kcal・ナトリウム1,870mg。2025年10月14日発売、Eマート2,180ウォン。",th:"บะหมี่ต็อกบกกีเส้นแบนแบบเส้นแห้ง 258 กรัม 565 กิโลแคลอรี โซเดียม 1,870 มก. เปิดตัว 14 ตุลาคม 2025 อีมาร์ท 2,180 วอน",vi:"Mì tteokbokki với bánh gạo dẹt và mì khô, ăn kiểu xào: 258 g, 565 kcal, natri 1,870 mg. Ra mắt 14/10/2025; E-mart 2.180 won.",es:"Fideos secos con pasteles de arroz planos, salteados: 258 g, 565 kcal, 1.870 mg de sodio. Lanzado el 14/10/2025; 2.180 wones en E-mart."},
    points:{ko:["납작 떡과 건면의 씹는 맛","떡볶이 양념 그대로의 달큰매콤한 맛","258g 한 봉지로 한 끼"],
      en:["Flat rice cake and dried noodle chew","Tteokbokki sauce — sweet, then spicy","258 g makes a full meal"]},
    reviews:[
      {u:"떡볶이덕후", s:5, sp:3, t:{ko:"떡이랑 면을 같이 먹는 재미가 있어요. 양도 많아요.",en:"Fun to eat rice cake and noodles together, and the portion is big."}},
      {u:"자취요리사", s:4, sp:3, t:{ko:"치즈 올리면 진짜 떡볶이처럼 돼요.",en:"Add cheese and it turns into real tteokbokki."}},
      {u:"다이어터", s:3, sp:3, t:{ko:"565kcal라 가볍진 않아요. 소스는 조금 남겼어요.",en:"565 kcal is not light; I left some sauce."}}
    ]
  },
  {
    id:"udon-sagol-gomtang", name:{ko:"우돈사골곰탕면",en:"Udon Sagol Gomtangmyeon"}, brand:{ko:"삼양",en:"Samyang"},
    cat:"soup", formats:["bag"],
    posterUrl:"images/udon-sagol-gomtang.jpg",
    posterFrom:"이마트몰 제품컷", tone:"#D9C7A7",
    taste:{heat:1, salt:3, savor:4, nutty:3, sweet:1, body:4, noodle:3, arom:2},
    price:{bag:990, cup:null},
    desc:{ko:"우족과 사골을 우린 곰탕 국물에 얇은 면을 쓴 삼양의 봉지면. 110g 480kcal, 나트륨 1,670mg. 이마트 5입 4,950원(봉당 990원).",en:"Samyang's gomtang bag: ox feet and beef-bone broth with thin noodles. 110 g, 480 kcal, 1,670 mg sodium. ₩4,950 for five at E-mart (₩990 each).",zh:"用牛蹄与牛骨熬汤配细面的三养袋面。110g、480kcal、钠1,670mg。易买得5包4,950韩元（每包990韩元）。",ja:"牛足と牛骨のコムタンスープに細麺を合わせた三養の袋麺。110g・480kcal・ナトリウム1,670mg。Eマート5袋4,950ウォン（1袋990ウォン）。",th:"บะหมี่ซองซัมยังน้ำซุปโคมทังจากขาควายและกระดูกวัว เส้นบาง 110 กรัม 480 กิโลแคลอรี โซเดียม 1,670 มก. อีมาร์ท 5 ซอง 4,950 วอน",vi:"Mì gói Samyang với nước dùng gomtang từ chân bò và xương bò, sợi mì mảnh: 110 g, 480 kcal, natri 1,670 mg. E-mart 5 gói 4.950 won.",es:"Fideos de bolsa de Samyang con caldo gomtang de pata y hueso de res y fideo fino: 110 g, 480 kcal, 1.670 mg de sodio. 4.950 wones por cinco en E-mart."},
    points:{ko:["사골·우족 국물의 진한 맛","맵지 않아 국물을 끝까지 마시게 된다","얇은 면이 국물을 잘 머금는다"],
      en:["Deep beef-bone and ox-foot broth","No heat — you drink the bowl empty","Thin noodles soak up the broth"]},
    reviews:[
      {u:"국물파", s:5, sp:1, t:{ko:"맑은 곰탕에 가까워요. 숙취에 좋아요.",en:"Close to a clear gomtang; great the morning after."}},
      {u:"아이엄마", s:4, sp:1, t:{ko:"아이도 잘 먹어요. 다만 조금 짜요.",en:"My kid likes it, though it is a little salty."}},
      {u:"면치기장인", s:4, sp:1, t:{ko:"면이 얇아서 금방 익어요.",en:"Thin noodles cook fast."}}
    ]
  },
  {
    id:"hamhung-bibim", name:{ko:"함흥비빔면",en:"Hamhung Bibimmyeon"}, brand:{ko:"오뚜기",en:"Ottogi"},
    cat:"mix", formats:["bag"],
    posterUrl:"images/hamhung-bibim.jpg",
    posterFrom:"예스24 상품컷", tone:"#C2185B",
    taste:{heat:3, salt:3, savor:3, nutty:2, sweet:4, body:3, noodle:4, arom:3},
    price:{bag:1250, cup:null},
    desc:{ko:"함흥식 비빔면을 재현한 봉지면. 135g 570kcal, 나트륨 1,250mg. 쫄깃한 면에 새콤매콤한 양념이 어울리고, 동네마트 4입 5,200원 선(봉당 1,250원)이다.",en:"Ottogi's take on Hamhung-style bibimmyeon: 135 g, 570 kcal, 1,250 mg sodium. Chewy noodles with a sour-spicy sauce; about ₩1,250 a pack in a four-pack.",zh:"再现咸兴式拌面的袋面。135g、570kcal、钠1,250mg，筋道面条配酸辣酱汁，四包装每包约1,250韩元。",ja:"咸興式ビビン麺を再現した袋麺。135g・570kcal・ナトリウム1,250mg。コシのある麺に甘酸っぱ辛いタレ。4袋で1袋約1,250ウォン。",th:"บะหมี่ซองสไตล์บิบิมมยอนฮัมฮึง 135 กรัม 570 กิโลแคลอรี โซเดียม 1,250 มก. เส้นเหนียวกับซอสเปรี้ยวเผ็ด แพ็ค 4 ประมาณซองละ 1,250 วอน",vi:"Mì gói kiểu bibimmyeon Hamhung: 135 g, 570 kcal, natri 1,250 mg. Sợi dai với sốt chua cay; khoảng 1.250 won/gói khi mua 4 gói.",es:"Bibimmyeon estilo Hamhung de Ottogi: 135 g, 570 kcal, 1.250 mg de sodio. Fideo masticable con salsa agria y picante; unos 1.250 wones el paquete en un pack de cuatro."},
    points:{ko:["새콤매콤한 함흥식 양념","쫄깃한 면발","삶은 계란·오이를 올리면 더 좋다"],
      en:["Sour-spicy Hamhung-style sauce","Chewy, springy noodles","Better with boiled egg and cucumber"]},
    reviews:[
      {u:"비빔면덕후", s:5, sp:3, t:{ko:"팔도비빔면과는 다른 결이에요. 양념이 더 진해요.",en:"Different from Paldo bibimmyeon — the sauce is deeper."}},
      {u:"여름라면", s:4, sp:3, t:{ko:"면이 쫄깃해서 좋아요. 살짝 매워요.",en:"Love the chewy noodle; a bit spicy."}},
      {u:"자취요리사", s:4, sp:3, t:{ko:"계란 하나 올리면 든든해요.",en:"One egg on top makes it a meal."}}
    ]
  },
  {
    id:"jinjja-jjolmyeon", name:{ko:"진짜쫄면",en:"Jin Jjolmyeon"}, brand:{ko:"오뚜기",en:"Ottogi"},
    cat:"mix", formats:["bag"],
    posterUrl:"images/jinjja-jjolmyeon.jpg",
    posterFrom:"에누리 판매처 컷", tone:"#B03A2E",
    taste:{heat:3, salt:3, savor:3, nutty:2, sweet:4, body:3, noodle:4, arom:3},
    price:{bag:878, cup:null},
    desc:{ko:"태양초 고추장 양념으로 쫄면의 탱글한 식감을 살린 봉지면. 150g 560kcal, 나트륨 1,250mg. 에누리 최저 878원(4입 3,510원).",en:"Ottogi's jjolmyeon with taeyangcho gochujang sauce: 150 g, 560 kcal, 1,250 mg sodium. From ₩878 a pack online (₩3,510 for four).",zh:"用太阳椒辣椒酱调味的筋道冷拌面。150g、560kcal、钠1,250mg。线上最低每包878韩元（4包3,510韩元）。",ja:"テヤンチョ醤油のコチュジャンダレでチョルミョンの弾力食感を出した袋麺。150g・560kcal・ナトリウム1,250mg。最安1袋878ウォン（4袋3,510ウォン）。",th:"บะหมี่ซองจอลมยอนซอสโคชูจังพริกแทยางโช 150 กรัม 560 กิโลแคลอรี โซเดียม 1,250 มก. ราคาต่ำสุด 878 วอน (4 ซอง 3,510 วอน)",vi:"Mì gói jjolmyeon sốt gochujang ớt taeyangcho: 150 g, 560 kcal, natri 1,250 mg. Từ 878 won/gói online (3.510 won cho 4 gói).",es:"Jjolmyeon de Ottogi con salsa de gochujang de chile taeyangcho: 150 g, 560 kcal, 1.250 mg de sodio. Desde 878 wones el paquete (3.510 por cuatro)."},
    points:{ko:["탱글한 쫄면 식감","태양초 고추장의 매콤달콤한 맛","양배추·삶은 계란을 곁들이면 좋다"],
      en:["That bouncy jjolmyeon chew","Sweet-hot taeyangcho gochujang sauce","Great with cabbage and a boiled egg"]},
    reviews:[
      {u:"쫄면러버", s:5, sp:3, t:{ko:"집에서 쫄면 먹는 기분이에요. 면이 진짜 쫄깃해요.",en:"Feels like jjolmyeon from a shop — the noodle really bounces."}},
      {u:"다이어터", s:3, sp:3, t:{ko:"560kcal라 자주는 못 먹어요. 대신 맛은 확실해요.",en:"560 kcal means not often, but the taste is there."}},
      {u:"여름라면", s:4, sp:3, t:{ko:"찬물에 헹구면 확 살아나요.",en:"Rinsing in cold water wakes it right up."}}
    ]
  },
  {
    id:"mashullang-maratang", name:{ko:"마슐랭 마라탕면",en:"Masullang Malatang Noodles"}, brand:{ko:"오뚜기",en:"Ottogi"},
    cat:"soup", formats:["cup"],
    posterUrl:"images/mashullang-maratang.jpg",
    posterFrom:"이마트몰 제품컷", tone:"#7B241C",
    taste:{heat:5, salt:4, savor:4, nutty:2, sweet:2, body:4, noodle:3, arom:5},
    price:{bag:null, cup:1980},
    desc:{ko:"마라의 얼얼함을 살린 마라탕 컵라면. 130g 585kcal, 나트륨 1,790mg. 이마트에서 1,980원에 판다.",en:"A malatang cup built around the numbing side of mala: 130 g, 585 kcal, 1,790 mg sodium. ₩1,980 at E-mart.",zh:"突出麻辣麻感的麻辣烫杯面。130g、585kcal、钠1,790mg。易买得1,980韩元。",ja:"麻辣のしびれを前面に出した麻辣湯カップ。130g・585kcal・ナトリウム1,790mg。Eマート1,980ウォン。",th:"บะหมี่ถ้วยมะละทังเน้นความชามะละ 130 กรัม 585 กิโลแคลอรี โซเดียม 1,790 มก. อีมาร์ท 1,980 วอน",vi:"Mì cốc malatang đậm vị tê cay mala: 130 g, 585 kcal, natri 1,790 mg. E-mart 1.980 won.",es:"Vaso de malatang centrado en el cosquilleo del mala: 130 g, 585 kcal, 1.790 mg de sodio. 1.980 wones en E-mart."},
    points:{ko:["혀가 얼얼한 마라 향","진한 국물과 넉넉한 130g","매운맛이 강해 우유를 곁들이면 좋다"],
      en:["A numbing, peppery mala aroma","Rich broth and a generous 130 g","Hot enough to want milk nearby"]},
    reviews:[
      {u:"마라러버", s:5, sp:5, t:{ko:"얼얼한 맛이 제대로 나요. 국물까지 마셨어요.",en:"The numbing hit is real — I drank the broth."}},
      {u:"맵찔이", s:3, sp:5, t:{ko:"맛은 좋은데 제겐 너무 매웠어요.",en:"Tastes great, but too hot for me."}},
      {u:"야식탐험가", s:4, sp:4, t:{ko:"우유랑 같이 먹으면 딱이에요.",en:"Perfect with milk on the side."}}
    ]
  },
  {
    id:"mashullang-maraxiangguo", name:{ko:"마슐랭 마라샹궈",en:"Masullang Mala Xiangguo"}, brand:{ko:"오뚜기",en:"Ottogi"},
    cat:"stir", formats:["cup"],
    posterUrl:"images/mashullang-maraxiangguo.jpg",
    posterFrom:"이마트몰 제품컷", tone:"#6E2C00",
    taste:{heat:4, salt:4, savor:4, nutty:2, sweet:3, body:4, noodle:3, arom:5},
    price:{bag:null, cup:1980},
    desc:{ko:"액상소스로 볶아 먹는 마라샹궈 컵라면. 120g 520kcal, 나트륨 1,470mg. 이마트에서 1,980원에 판다.",en:"Mala xiangguo in a cup, stir-fried with a liquid sauce: 120 g, 520 kcal, 1,470 mg sodium. ₩1,980 at E-mart.",zh:"用液态酱料拌炒的麻辣香锅杯面。120g、520kcal、钠1,470mg。易买得1,980韩元。",ja:"液体ソースで炒める麻辣香鍋カップ。120g・520kcal・ナトリウム1,470mg。Eマート1,980ウォン。",th:"บะหมี่ถ้วยมะละเซี่ยงกั๋วผัดซอสเหลว 120 กรัม 520 กิโลแคลอรี โซเดียม 1,470 มก. อีมาร์ท 1,980 วอน",vi:"Mì cốc mala xiangguo xào sốt lỏng: 120 g, 520 kcal, natri 1,470 mg. E-mart 1.980 won.",es:"Mala xiangguo en vaso, salteado con salsa líquida: 120 g, 520 kcal, 1.470 mg de sodio. 1.980 wones en E-mart."},
    points:{ko:["액상소스라 볶아도 촉촉하다","마라 향에 단맛이 살짝 얹힌다","채소를 더 넣어 볶으면 맛이 산다"],
      en:["Liquid sauce keeps it glossy","Mala aroma with a touch of sweetness","Throw in extra vegetables when you fry it"]},
    reviews:[
      {u:"마라러버", s:5, sp:4, t:{ko:"마라탕면보다 이게 더 맛있어요. 소스가 진해요.",en:"Better than the malatang version — the sauce is thicker."}},
      {u:"자취요리사", s:4, sp:4, t:{ko:"숙주 넣고 볶으면 진짜 마라샹궈예요.",en:"Fry it with bean sprouts and it is the real thing."}},
      {u:"맵찔이", s:3, sp:4, t:{ko:"양이 적어서 간식 같아요.",en:"Small portion — feels like a snack."}}
    ]
  },
  {
    id:"yeol-tteokbokki", name:{ko:"열떡볶이면 오리지널",en:"Yeol Tteokbokki Noodles Original"}, brand:{ko:"오뚜기",en:"Ottogi"},
    cat:"stir", formats:["cup"],
    posterUrl:"images/yeol-tteokbokki.jpg",
    posterFrom:"쿠팡 판매처 컷", tone:"#A93226",
    taste:{heat:4, salt:3, savor:3, nutty:2, sweet:5, body:4, noodle:3, arom:3},
    price:{bag:null, cup:2880},
    desc:{ko:"열라면 양념에 떡과 면을 함께 담은 용기면. 196g 640kcal, 나트륨 1,450mg. 이마트에브리데이에서 2,880원에 판다.",en:"A bowl of tteokbokki and noodles in Yeol Ramyun sauce: 196 g, 640 kcal, 1,450 mg sodium. ₩2,880 at E-mart Everyday.",zh:"把年糕和面一起放进热拉面调味的杯面。196g、640kcal、钠1,450mg。易买得Everyday 2,880韩元。",ja:"ヨルラーメンのタレにトックと麺を合わせたカップ麺。196g・640kcal・ナトリウム1,450mg。Eマートエブリデイ2,880ウォン。",th:"ถ้วยต็อกบกกีกับบะหมี่ในซอสยอลรามยอน 196 กรัม 640 กิโลแคลอรี โซเดียม 1,450 มก. อีมาร์ทเอฟวรีเดย์ 2,880 วอน",vi:"Tteokbokki và mì trong sốt Yeol Ramyun: 196 g, 640 kcal, natri 1,450 mg. E-mart Everyday 2.880 won.",es:"Tteokbokki y fideos en salsa Yeol Ramyun: 196 g, 640 kcal, 1.450 mg de sodio. 2.880 wones en E-mart Everyday."},
    points:{ko:["떡과 면을 한 번에","열라면 특유의 매콤달콤한 소스","196g으로 양이 넉넉하다"],
      en:["Rice cake and noodles in one bowl","That sweet-hot Yeol Ramyun sauce","196 g is a generous portion"]},
    reviews:[
      {u:"떡볶이덕후", s:4, sp:4, t:{ko:"떡이 쫄깃하고 소스가 매콤달콤해요.",en:"Chewy rice cake, sweet-hot sauce."}},
      {u:"맵찔이", s:3, sp:5, t:{ko:"생각보다 매워요. 치즈 꼭 넣으세요.",en:"Hotter than expected — add cheese."}},
      {u:"야식탐험가", s:4, sp:4, t:{ko:"한 끼로 딱 좋아요. 640kcal는 감안해야 해요.",en:"Just right for a meal, though 640 kcal is 640 kcal."}}
    ]
  },
  {
    id:"cupnoodle-highprotein-maraxiangguo", name:{ko:"고단백컵누들 마라샹궈맛",en:"High-Protein Cup Noodle Mala Xiangguo"}, brand:{ko:"오뚜기",en:"Ottogi"},
    cat:"stir", formats:["cup"],
    posterUrl:"images/cupnoodle-highprotein-maraxiangguo.jpg",
    posterFrom:"에누리 판매처 컷", tone:"#4A235A",
    taste:{heat:3, salt:3, savor:3, nutty:2, sweet:2, body:2, noodle:2, arom:4},
    price:{bag:null, cup:1680},
    desc:{ko:"두부면을 쓴 고단백 컵누들 마라샹궈맛. 41g 170kcal, 나트륨 560mg, 단백질 12g. 이마트에서 1,680원에 판다.",en:"A high-protein Cup Noodle with tofu noodles, mala xiangguo flavour: 41 g, 170 kcal, 560 mg sodium and 12 g protein. ₩1,680 at E-mart.",zh:"使用豆腐面的高蛋白杯面，麻辣香锅味。41g、170kcal、钠560mg、蛋白质12g。易买得1,680韩元。",ja:"豆腐麺を使った高タンパクカップヌードル麻辣香鍋味。41g・170kcal・ナトリウム560mg・タンパク質12g。Eマート1,680ウォン。",th:"คัพนู้ดเดิลโปรตีนสูงเส้นเต้าหู้ รสมะละเซี่ยงกั๋ว 41 กรัม 170 กิโลแคลอรี โซเดียม 560 มก. โปรตีน 12 กรัม อีมาร์ท 1,680 วอน",vi:"Cup Noodle protein cao với mì đậu hũ, vị mala xiangguo: 41 g, 170 kcal, natri 560 mg, 12 g đạm. E-mart 1.680 won.",es:"Cup Noodle alto en proteína con fideos de tofu, sabor mala xiangguo: 41 g, 170 kcal, 560 mg de sodio y 12 g de proteína. 1.680 wones en E-mart."},
    points:{ko:["170kcal·단백질 12g의 가벼운 한 끼","두부면이라 부담이 적다","마라 향은 진하게 살아 있다"],
      en:["170 kcal with 12 g protein","Tofu noodles keep it light","The mala aroma still comes through"]},
    reviews:[
      {u:"다이어터", s:5, sp:3, t:{ko:"170kcal인데 마라맛이 제대로 나요.",en:"170 kcal and it still tastes like mala."}},
      {u:"맵찔이", s:4, sp:3, t:{ko:"양은 적지만 맛은 진해요.",en:"Small portion, strong flavour."}},
      {u:"야식탐험가", s:4, sp:3, t:{ko:"야식으로 부담 없어요. 두부면 식감도 좋아요.",en:"Easy late-night bowl; the tofu noodle texture works."}}
    ]
  },
  {
    id:"royal-cup", name:{ko:"로열라면 컵",en:"Royal Ramyun Cup"}, brand:{ko:"오뚜기",en:"Ottogi"},
    cat:"stir", formats:["cup"],
    posterUrl:"images/royal-cup.jpg",
    posterFrom:"지마켓 판매처 컷", tone:"#D0574F",
    taste:{heat:3, salt:3, savor:4, nutty:3, sweet:4, body:4, noodle:3, arom:2},
    price:{bag:null, cup:1580},
    desc:{ko:"열라면에 체다·마스카포네 치즈와 크림을 더해 꾸덕하게 볶아 먹는 용기면. 100g 450kcal, 나트륨 1,000mg. 오뚜기몰 1,580원, 이마트 1,680원.",en:"The cup version of Royal Ramyun: Yeol Ramyun with cheddar, mascarpone and cream, stirred thick. 100 g, 450 kcal, 1,000 mg sodium. ₩1,580 at Ottogi Mall, ₩1,680 at E-mart.",
      zh:"在热拉面里加入切达、马斯卡彭芝士与奶油，拌得浓稠的杯面。100g、450kcal、钠1,000mg。不倒翁商城1,580韩元，易买得1,680韩元。",ja:"ヨルラーメンにチェダー・マスカルポーネとクリームを加え、濃厚に混ぜるカップ麺。100g・450kcal・ナトリウム1,000mg。オットギモール1,580ウォン、Eマート1,680ウォン。",th:"บะหมี่ถ้วยยอลรามยอนใส่เชดดาร์ มัสคาร์โปเน และครีม คลุกให้ข้น 100 กรัม 450 กิโลแคลอรี โซเดียม 1,000 มก. อตโตกิมอล 1,580 วอน อีมาร์ท 1,680 วอน",vi:"Bản cốc của Yeol Ramyun với cheddar, mascarpone và kem, trộn đặc: 100 g, 450 kcal, natri 1,000 mg. Ottogi Mall 1.580 won, E-mart 1.680 won.",es:"La versión en vaso de Yeol Ramyun con cheddar, mascarpone y crema, mezclado espeso: 100 g, 450 kcal, 1.000 mg de sodio. 1.580 wones en Ottogi Mall, 1.680 en E-mart."},
    points:{ko:["치즈와 크림으로 매운맛을 감싼 소스","꾸덕하게 볶아 먹는 조리법","매운맛은 남아 있지만 부드럽다"],
      en:["Cheese and cream wrap the heat","Stir it thick, not soupy","Still spicy, just softer"]},
    reviews:[
      {u:"크림러버", s:5, sp:3, t:{ko:"열라면이 이렇게 부드러워질 수 있네요.",en:"Did not know Yeol Ramyun could be this soft."}},
      {u:"맵찔이", s:4, sp:3, t:{ko:"매운맛이 반으로 줄어서 좋아요.",en:"The heat halves — just right for me."}},
      {u:"자취요리사", s:4, sp:3, t:{ko:"물 조절만 잘하면 진짜 로제 파스타 같아요.",en:"Nail the water and it is almost rosé pasta."}}
    ]
  },
  {
    id:"chickenking-cup", name:{ko:"하림 치킨왕 라면",en:"Harim Chicken King Ramyun"}, brand:{ko:"하림",en:"Harim"},
    cat:"soup", formats:["cup"],
    posterUrl:"images/chickenking-cup.jpg",
    posterFrom:"하림 브랜드스토어 컷", tone:"#1D6FB8",
    taste:{heat:1, salt:3, savor:4, nutty:2, sweet:2, body:3, noodle:3, arom:2},
    price:{bag:null, cup:1800},
    desc:{ko:"닭 육수로 반죽한 면에 국내산 닭육수 기반의 하얀 국물을 얹은 2026년 하림 용기면. 사골·양송이·표고버섯·풋고추·흑후추·마늘을 배합해 담백하고 시원한 감칠맛을 낸다. 102g 450kcal, 나트륨 1,560mg. 전자레인지 1,000W 2분 또는 끓는 물 4분 30초. CU·GS25 1,800원.",
          en:"Harim's 2026 cup: noodles kneaded with chicken stock under a pale, clean chicken broth, built with beef bone, button and shiitake mushrooms, green chili, black pepper and garlic. 102 g, 450 kcal, 1,560 mg sodium. Microwave 1,000 W for 2 minutes or boiling water for 4 min 30 s. ₩1,800 at CU and GS25.",
          zh:"哈林2026年杯面，面团用鸡肉高汤揉制，汤底以韩国产鸡高汤为基底，加入牛骨、香菇、青椒、黑胡椒和大蒜，味道清淡鲜爽。102g、450kcal、钠1,560mg。微波炉1,000W 2分钟或沸水4分30秒。CU、GS25售价1,800韩元。",
          ja:"ハリムの2026年カップ麺。鶏だしで練った麺に、国産鶏だしベースの白いスープを合わせた。牛骨・マッシュルーム・しいたけ・青唐辛子・黒胡椒・にんにくを配合し、あっさりしたうま味に仕上げている。102g・450kcal・ナトリウム1,560mg。電子レンジ1,000Wで2分、または熱湯4分30秒。CU・GS25で1,800ウォン。",
          th:"บะหมี่ถ้วยปี 2026 ของฮาริม เส้นนวดด้วยน้ำซุปไก่ ราดน้ำซุปไก่สีขาวจากไก่ในประเทศ ผสมกระดูกวัว เห็ดแชมปิญอง เห็ดชิอิตาเกะ พริกเขียว พริกไทยดำ และกระเทียม ให้รสอูมามิกลมกล่อม 102 กรัม 450 กิโลแคลอรี โซเดียม 1,560 มก. ไมโครเวฟ 1,000W 2 นาที หรือน้ำเดือด 4 นาที 30 วินาที CU และ GS25 1,800 วอน",
          vi:"Bản cốc năm 2026 của Harim: sợi mì nhào với nước dùng gà, chan nước dùng gà trắng trong từ gà nội địa, phối xương bò, nấm mỡ, nấm hương, ớt xanh, tiêu đen và tỏi cho vị ngọt thanh. 102 g, 450 kcal, natri 1,560 mg. Lò vi sóng 1.000 W 2 phút hoặc nước sôi 4 phút 30 giây. CU và GS25 1.800 won.",
          es:"Vaso de Harim de 2026: fideos amasados con caldo de pollo bajo un caldo blanco y limpio, con hueso de res, champiñón, shiitake, chile verde, pimienta negra y ajo. 102 g, 450 kcal, 1.560 mg de sodio. Microondas 1.000 W 2 minutos o agua hirviendo 4 min 30 s. 1.800 wones en CU y GS25."},
    points:{
      ko:["닭 육수로 반죽한 면과 하얀 닭 국물", "사골·버섯·후추로 낸 시원한 감칠맛", "102g 450kcal·나트륨 1,560mg"],
      en:["Chicken-stock dough under a pale chicken broth", "Clean umami from bone, mushrooms and pepper", "102 g, 450 kcal, 1,560 mg sodium"]},
    reviews:[
      {u:"닭육수파", s:4, sp:1, t:{ko:"맵지 않고 담백해요. 국물이 생각보다 시원해요.",en:"No heat, just clean savoury — the broth is cooler than I expected."}},
      {u:"전자레인지러", s:5, sp:1, t:{ko:"전자레인지 2분이면 면이 훨씬 쫄깃해요.",en:"Two minutes in the microwave makes the noodle far chewier."}},
      {u:"편의점탐험", s:4, sp:1, t:{ko:"1,800원에 이 국물이면 자주 사게 돼요.",en:"For ₩1,800 this broth is a repeat buy."}}]
  },
  {
    id:"maptaeng-kimchi-bibim", name:{ko:"삼양 맵탱 쿨스파이시 비빔면 김치맛",en:"Samyang Maeptaeng Cool Spicy Kimchi Bibim"}, brand:{ko:"삼양",en:"Samyang"},
    cat:"mix", formats:["bag"],
    posterUrl:"images/maptaeng-kimchi-bibim.jpg",
    posterFrom:"홈플러스 판매처 컷", tone:"#19B2A6",
    taste:{heat:3, salt:3, savor:3, nutty:1, sweet:3, body:2, noodle:3, arom:4},
    price:{bag:1400, cup:null},
    desc:{ko:"맵탱 쿨스파이시 비빔면의 김치맛. 고추장·간장·참기름·마늘 양념장에 큐베브페퍼 오일을 더해 매운맛 뒤에 시원한 쿨링감이 남고, 김치와 청경채 후레이크가 아삭하게 씹힌다. 134g 545kcal, 나트륨 1,220mg. 면을 3분 삶아 찬물에 헹군 뒤 비벼 먹는다. CU·GS25 1,400원.",
          en:"The kimchi version of Maeptaeng Cool Spicy. A gochujang, soy, sesame and garlic sauce gets cubed-pepper oil, so a cool sensation follows the heat, with crisp kimchi and bok choy flakes. 134 g, 545 kcal, 1,220 mg sodium. Boil three minutes, rinse cold, then toss. ₩1,400 at CU and GS25.",
          zh:"冷辣拌面系列的泡菜味。辣椒酱、酱油、香油、大蒜酱汁加入荜茇油，辣味之后留下清凉感，泡菜与青梗菜碎带来脆爽口感。134g、545kcal、钠1,220mg。面煮3分钟后过冷水拌匀。CU、GS25售价1,400韩元。",
          ja:"マップテン クールスパイシー ビビン麺のキムチ味。コチュジャン・醤油・ごま油・にんにくのタレにクベブペッパーオイルを加え、辛さのあとに清涼感が残る。キムチとチンゲン菜のフレークが歯ごたえを添える。134g・545kcal・ナトリウム1,220mg。3分ゆでて冷水で洗い、あえて食べる。CU・GS25で1,400ウォン。",
          th:"บิบิมมยอนรสกิมจิจากแม็บแท็ง คูลสไปซี่ ซอสโคชูจัง ซีอิ๊ว น้ำมันงา และกระเทียม ผสมน้ำมันพริกคิวบีบ ให้ความเย็นตามหลังความเผ็ด พร้อมเกล็ดกิมจิและผักกวางตุ้งกรุบ 134 กรัม 545 กิโลแคลอรี โซเดียม 1,220 มก. ต้มเส้น 3 นาที ล้างน้ำเย็น แล้วคลุก CU และ GS25 1,400 วอน",
          vi:"Bản kimchi của Maeptaeng Cool Spicy. Sốt gochujang, xì dầu, dầu mè, tỏi thêm dầu ớt cubeb nên sau vị cay là cảm giác mát, với kimchi và cải thìa sấy giòn. 134 g, 545 kcal, natri 1,220 mg. Luộc 3 phút, xả nước lạnh rồi trộn. CU và GS25 1.400 won.",
          es:"La versión kimchi de Maeptaeng Cool Spicy. Salsa de gochujang, soja, aceite de sésamo y ajo con aceite de pimienta cubeb: tras el picante queda una sensación fresca, con kimchi y hojas de bok choy crujientes. 134 g, 545 kcal, 1.220 mg de sodio. Hervir 3 minutos, refrescar y mezclar. 1.400 wones en CU y GS25."},
    points:{
      ko:["매운맛 뒤에 남는 시원한 쿨링감", "김치·청경채 후레이크의 아삭한 식감", "고추장·참기름 베이스 양념장"],
      en:["A cool finish that follows the heat", "Crisp kimchi and bok choy flakes", "Gochujang and sesame oil sauce"]},
    reviews:[
      {u:"여름비빔면", s:5, sp:3, t:{ko:"맵고 시원한 게 신기해요. 더울 때 생각나는 맛.",en:"Spicy and cooling at once — a hot-weather craving."}},
      {u:"김치러버", s:4, sp:3, t:{ko:"김치 후레이크가 진짜 아삭해요.",en:"The kimchi flakes really do crunch."}},
      {u:"호불호탐험", s:3, sp:3, t:{ko:"쿨링감은 호불호가 갈릴 것 같아요.",en:"The cooling sensation will divide people."}}]
  },
  {
    id:"rose-napjak-dangmyeon", name:{ko:"삼양 로제불닭납작당면",en:"Samyang Rosé Buldak Flat Glass Noodles"}, brand:{ko:"삼양",en:"Samyang"},
    cat:"stir", formats:["cup"],
    posterUrl:"images/rose-napjak-dangmyeon.jpg",
    posterFrom:"올리브영 판매처 컵", tone:"#E7778C",
    taste:{heat:3, salt:3, savor:4, nutty:2, sweet:4, body:4, noodle:4, arom:2},
    price:{bag:null, cup:3500},
    desc:{ko:"불닭 로제 소스에 납작당면을 비벼 먹는 전자레인지 전용 용기면. 169.4g 455kcal, 나트륨 1,480mg. 뜨거운 물을 표시선까지 붓고 전자레인지 1,000W 2분 30초(700W 3분 30초) 돌린 뒤 소스와 후첨분말을 넣고 비빈다. CU 3,500원.",
          en:"A microwave-only cup of flat glass noodles tossed in Buldak rosé sauce. 169.4 g, 455 kcal, 1,480 mg sodium. Add hot water to the line, microwave 2 min 30 s at 1,000 W (3 min 30 s at 700 W), then stir in the sauce and finishing powder. ₩3,500 at CU.",
          zh:"玫瑰火鸡酱拌宽粉的微波炉专用杯面。169.4g、455kcal、钠1,480mg。热水加到刻度线，微波炉1,000W 2分30秒（700W 3分30秒），再放入酱料和撒粉拌匀。CU售价3,500韩元。",
          ja:"ロゼブルダックのタレで平打ち春雨をあえる、電子レンジ専用カップ麺。169.4g・455kcal・ナトリウム1,480mg。熱湯を線まで注ぎ、電子レンジ1,000Wで2分30秒（700Wで3分30秒）、タレと仕上げ粉を入れて混ぜる。CUで3,500ウォン。",
          th:"บะหมี่ถ้วยสำหรับไมโครเวฟเท่านั้น เส้นใหญ่ทำจากถั่วเขียวคลุกซอสโรเซ่บุลดัก 169.4 กรัม 455 กิโลแคลอรี โซเดียม 1,480 มก. เติมน้ำร้อนถึงขีด ไมโครเวฟ 1,000W 2 นาที 30 วินาที (700W 3 นาที 30 วินาที) แล้วใส่ซอสและผงโรยคลุก CU 3,500 วอน",
          vi:"Cốc chỉ dùng lò vi sóng: miến dẹt trộn sốt rosé Buldak. 169,4 g, 455 kcal, natri 1.480 mg. Rót nước nóng đến vạch, quay 1.000 W 2 phút 30 giây (700 W 3 phút 30 giây), rồi cho sốt và bột rắc vào trộn. CU 3.500 won.",
          es:"Vaso solo para microondas: fideos anchos de glass noodles con salsa rosé Buldak. 169,4 g, 455 kcal, 1.480 mg de sodio. Añadir agua caliente hasta la línea, microondas 1.000 W 2 min 30 s (700 W 3 min 30 s) y mezclar la salsa y el polvo. 3.500 wones en CU."},
    points:{
      ko:["전자레인지로만 조리하는 납작당면", "로제 소스에 후첨분말을 두 번 넣는 구조", "169.4g 455kcal·나트륨 1,480mg"],
      en:["Flat glass noodles, microwave only", "Rosé sauce plus a finishing powder", "169.4 g, 455 kcal, 1,480 mg sodium"]},
    reviews:[
      {u:"당면러버", s:5, sp:3, t:{ko:"납작당면이라 소스가 훨씬 잘 붙어요.",en:"The flat noodle holds the sauce far better."}},
      {u:"전자레인지러", s:4, sp:3, t:{ko:"전자레인지만 되는데 조리가 더 간단해요.",en:"Microwave only, but that makes it simpler."}},
      {u:"로제덕후", s:5, sp:3, t:{ko:"로제가 진하고 면이 쫄깃해서 만족.",en:"Deep rosé, chewy noodle — satisfied."}}]
  },
  {
    id:"cupnoodle-sesame", name:{ko:"오뚜기 컵누들 참깨라면",en:"Ottogi Cup Noodle Sesame"}, brand:{ko:"오뚜기",en:"Ottogi"},
    cat:"soup", formats:["cup"],
    posterUrl:"images/cupnoodle-sesame.jpg",
    posterFrom:"홈플러스 판매처 컵", tone:"#E8B62A",
    taste:{heat:2, salt:3, savor:3, nutty:4, sweet:2, body:2, noodle:2, arom:2},
    price:{bag:null, cup:2000},
    desc:{ko:"참깨라면의 계란블럭과 참기름 유성스프를 그대로 쓰면서 감자·녹두 당면으로 칼로리를 낮춘 컵누들. 37.5g 140kcal, 나트륨 950mg. 전자레인지 겸용 용기라 그대로 데워도 된다. CU·이마트24 2,000원.",
          en:"Cup Noodle built on Chamkkae Ramyun's egg block and sesame oil, with potato-and-mung-bean glass noodles to cut the calories. 37.5 g, 140 kcal, 950 mg sodium. The container is microwave-safe too. ₩2,000 at CU and Emart24.",
          zh:"沿用芝麻拉面的鸡蛋块和香油调味油，改用马铃薯绿豆粉丝降低热量的杯面。37.5g、140kcal、钠950mg。容器可用于微波炉。CU、易买得24售价2,000韩元。",
          ja:"チャムケラーメンの卵ブロックとごま油の油スープはそのままに、ジャガイモ・緑豆春雨でカロリーを抑えたカップヌードル。37.5g・140kcal・ナトリウム950mg。電子レンジ対応容器。CU・イーマート24で2,000ウォン。",
          th:"คัพนู้ดเดิลที่ใช้ก้อนไข่และน้ำมันงาของชัมแกบะหมี่ แต่เปลี่ยนเป็นเส้นถั่วเขียวเพื่อลดแคลอรี 37.5 กรัม 140 กิโลแคลอรี โซเดียม 950 มก. ถ้วยใช้ไมโครเวฟได้ CU และอีมาร์ท24 2,000 วอน",
          vi:"Cup Noodle dùng nguyên khối trứng và dầu mè của Chamkkae Ramyun, nhưng thay bằng miến khoai tây - đậu xanh để giảm calo. 37,5 g, 140 kcal, natri 950 mg. Cốc dùng được lò vi sóng. CU và Emart24 2.000 won.",
          es:"Cup Noodle con el bloque de huevo y el aceite de sésamo de Chamkkae Ramyun, pero con fideos de patata y judía mungo para bajar calorías. 37,5 g, 140 kcal, 950 mg de sodio. El vaso vale para microondas. 2.000 wones en CU y Emart24."},
    points:{
      ko:["참깨라면의 계란블럭·참기름 스프 그대로", "감자·녹두 당면으로 140kcal", "전자레인지 겸용 용기"],
      en:["Chamkkae Ramyun's egg block and sesame oil", "Potato and mung-bean noodles at 140 kcal", "Microwave-safe container"]},
    reviews:[
      {u:"참깨라면팬", s:5, sp:2, t:{ko:"참깨라면 맛 그대로인데 140칼로리예요.",en:"Tastes like Chamkkae Ramyun at 140 kcal."}},
      {u:"다이어터", s:4, sp:2, t:{ko:"양은 적지만 국물 맛은 진해요.",en:"Small portion, but the broth is deep."}},
      {u:"야식탐험가", s:4, sp:2, t:{ko:"밤에 먹어도 부담이 적어요.",en:"Easy to eat at night."}}]
  },
  {
    id:"cj-katsuo-udon", name:{ko:"CJ 가쓰오우동 한그릇",en:"CJ Katsuo Udon"}, brand:{ko:"CJ제일제당",en:"CJ CheilJedang"},
    cat:"soup", formats:["cup"],
    posterUrl:"images/cj-katsuo-udon.jpg",
    posterFrom:"이마트24 판매처 컷", tone:"#7A6A4F",
    taste:{heat:1, salt:4, savor:4, nutty:2, sweet:3, body:3, noodle:4, arom:2},
    price:{bag:null, cup:3900},
    desc:{ko:"가쓰오부시 육수에 우동면사리를 담은 냉장 숙면 용기면. 222.5g, 열량 354kcal, 나트륨 1,990mg(롯데마트 상품고시). 우동면사리가 80%를 차지하고 액상 가쓰오 소스와 튀김볼·대파 건더기가 들어간다. 전자레인지로 데워 먹는 한 그릇 우동, CU·GS25 3,900원.",
          en:"A chilled fresh-noodle cup: udon noodles in katsuo dashi. 222.5 g, 354 kcal, 1,990 mg sodium (Lotte Mart product notice). Noodles are 80% of the pack, with liquid katsuo sauce, fried balls and scallion. Heat it in the microwave. ₩3,900 at CU and GS25.",
          zh:"鲣鱼高汤配乌冬面块的冷藏熟面杯。222.5g、354kcal、钠1,990mg（乐天玛特商品标示）。乌冬面块占80%，附液态鲣鱼酱汁与炸丸、大葱配料。微波炉加热即可。CU、GS25售价3,900韩元。",
          ja:"かつおだしにうどん玉を合わせた冷蔵生タイプのカップ麺。222.5g・354kcal・ナトリウム1,990mg（ロッテマート商品表示）。うどん玉が80%を占め、液体かつおだしソースと揚げ玉・ねぎの具が入る。電子レンジで温める一杯。CU・GS25で3,900ウォン。",
          th:"บะหมี่ถ้วยเส้นสดแช่เย็น อุด้งในน้ำซุปคัตสึโอะ 222.5 กรัม 354 กิโลแคลอรี โซเดียม 1,990 มก. (ประกาศสินค้าโลตัส มาร์ท) เส้นอุด้ง 80% พร้อมซอสคัตสึโอะเหลวและเกล็ดทอด ต้นหอม อุ่นไมโครเวฟ CU และ GS25 3,900 วอน",
          vi:"Cốc mì tươi bảo quản lạnh: udon trong nước dùng katsuo. 222,5 g, 354 kcal, natri 1.990 mg (nhãn hàng Lotte Mart). Sợi udon chiếm 80%, kèm sốt katsuo lỏng, bánh chiên và hành lá. Hâm bằng lò vi sóng. CU và GS25 3.900 won.",
          es:"Vaso de fideo fresco refrigerado: udon en caldo katsuo. 222,5 g, 354 kcal, 1.990 mg de sodio (ficha de Lotte Mart). El udon es el 80%, con salsa líquida de katsuo, bolas fritas y cebolleta. Se calienta en microondas. 3.900 wones en CU y GS25."},
    points:{
      ko:["가쓰오부시 육수의 진한 향", "우동면사리 80%의 쫄깃한 식감", "전자레인지로 데우는 냉장 숙면"],
      en:["Deep katsuo dashi aroma", "80% udon noodle, properly chewy", "Chilled fresh noodle, microwaved"]},
    reviews:[
      {u:"우동러버", s:5, sp:1, t:{ko:"가쓰오 향이 진짜 진해요. 편의점 우동 중 최고.",en:"The katsuo aroma is real — best convenience-store udon."}},
      {u:"야식탐험가", s:4, sp:1, t:{ko:"3,900원이지만 면이 진짜 우동이에요.",en:"₩3,900, but the noodle is actual udon."}},
      {u:"국물파", s:3, sp:1, t:{ko:"국물이 짠 편이라 다 마시긴 어려워요.",en:"The broth is salty enough that I cannot finish it."}}]
  },
  {
    id:"cj-eolkeun-udon", name:{ko:"CJ 얼큰우동 한그릇",en:"CJ Eolkeun Udon"}, brand:{ko:"CJ제일제당",en:"CJ CheilJedang"},
    cat:"soup", formats:["cup"],
    posterUrl:"images/cj-eolkeun-udon.jpg",
    posterFrom:"이마트24 판매처 컷", tone:"#B23B2A",
    taste:{heat:3, salt:5, savor:4, nutty:1, sweet:2, body:3, noodle:4, arom:3},
    price:{bag:null, cup:3900},
    desc:{ko:"청양고추와 홍고추를 올린 얼큰한 우동 용기면. 221g 350kcal, 나트륨 2,260mg(롯데마트 상품고시). 우동면사리 81%에 액상 소스와 칼칼한 건더기 스프를 더했고, 끓는 물 350ml를 부어 3분이면 된다. CU·GS25 3,900원.",
          en:"A hot udon cup with cheongyang and red chili. 221 g, 350 kcal, 2,260 mg sodium (Lotte Mart notice). Noodles are 81%, with liquid sauce and a peppery topping sachet; add 350 ml boiling water and wait three minutes. ₩3,900 at CU and GS25.",
          zh:"加入清阳辣椒与红辣椒的香辣乌冬杯。221g、350kcal、钠2,260mg（乐天玛特商品标示）。乌冬面块占81%，附液态酱汁与辣味配料，倒入350ml沸水等3分钟。CU、GS25售价3,900韩元。",
          ja:"チョンヤン唐辛子と赤唐辛子をのせた辛口うどんカップ。221g・350kcal・ナトリウム2,260mg（ロッテマート商品表示）。うどん玉81%に液体ソースとピリ辛具材を添え、熱湯350mlを注いで3分。CU・GS25で3,900ウォン。",
          th:"อุด้งถ้วยรสเผ็ด ใส่พริกชองยางและพริกแดง 221 กรัม 350 กิโลแคลอรี โซเดียม 2,260 มก. (ประกาศโลตัส มาร์ท) เส้นอุด้ง 81% พร้อมซอสเหลวและซองเครื่องเผ็ด เติมน้ำเดือด 350 มล. รอ 3 นาที CU และ GS25 3,900 วอน",
          vi:"Cốc udon cay với ớt Cheongyang và ớt đỏ. 221 g, 350 kcal, natri 2.260 mg (nhãn Lotte Mart). Sợi udon 81%, sốt lỏng và gói topping cay; rót 350 ml nước sôi, chờ 3 phút. CU và GS25 3.900 won.",
          es:"Vaso de udon picante con chile cheongyang y chile rojo. 221 g, 350 kcal, 2.260 mg de sodio (ficha de Lotte Mart). 81% de udon, salsa líquida y sobre de topping picante; 350 ml de agua hirviendo y tres minutos. 3.900 wones en CU y GS25."},
    points:{
      ko:["청양고추·홍고추의 칼칼한 매운맛", "우동면사리 81%에 액상 소스", "221g 350kcal·나트륨 2,260mg"],
      en:["Peppery heat from cheongyang and red chili", "81% udon noodle with liquid sauce", "221 g, 350 kcal, 2,260 mg sodium"]},
    reviews:[
      {u:"해장러", s:5, sp:3, t:{ko:"국물이 칼칼해서 해장에 딱이에요.",en:"Peppery broth — perfect hangover food."}},
      {u:"우동러버", s:4, sp:3, t:{ko:"면이 진짜 우동이라 좋아요. 국물은 짜요.",en:"Real udon noodle; the broth is salty."}},
      {u:"맵찔이", s:3, sp:3, t:{ko:"생각보다 매워요. 고추 건더기가 강해요.",en:"Hotter than expected — the chili flakes are strong."}}]
  },
  {
    id:"themisik-bibim", name:{ko:"하림 더미식 비빔면",en:"Harim The Misik Bibimmyeon"}, brand:{ko:"하림",en:"Harim"},
    cat:"mix", formats:["bag"],
    posterUrl:"images/themisik-bibim.jpg",
    posterFrom:"더미식 공식몰 컷", tone:"#C0243C",
    taste:{heat:2, salt:3, savor:3, nutty:2, sweet:2, body:3, noodle:3, arom:3},
    price:{bag:1700, cup:null},
    desc:{ko:"하림 더미식의 비빔면. 138g 545kcal, 나트륨 1,270mg. 새콤달콤한 양념장에 고명을 올려 비벼 먹는 봉지면으로, 양념이 달지 않고 개운한 쪽이다. CU 1,700원, 롯데마트 4입 6,000원.",
          en:"Harim's The Misik bibimmyeon. 138 g, 545 kcal, 1,270 mg sodium. A bag noodle tossed with a sweet-sour sauce and toppings, on the clean rather than sugary side. ₩1,700 at CU, ₩6,000 for four at Lotte Mart.",
          zh:"哈林The美食拌面。138g、545kcal、钠1,270mg。酸甜酱汁配配料拌食的袋面，调味偏清爽不甜腻。CU售价1,700韩元，乐天玛特4包6,000韩元。",
          ja:"ハリム Theミシクのビビン麺。138g・545kcal・ナトリウム1,270mg。甘酸っぱいタレと具をあえる袋麺で、甘さは控えめであっさりめ。CUで1,700ウォン、ロッテマート4袋6,000ウォン。",
          th:"บิบิมมยอนของฮาริม The Misik 138 กรัม 545 กิโลแคลอรี โซเดียม 1,270 มก. บะหมี่ซองคลุกซอสเปรี้ยวหวานพร้อมเครื่อง หวานน้อยและสดชื่น CU 1,700 วอน โลตัส มาร์ท 4 ซอง 6,000 วอน",
          vi:"Bibimmyeon The Misik của Harim. 138 g, 545 kcal, natri 1.270 mg. Mì gói trộn sốt chua ngọt cùng topping, vị ngọt nhẹ và thanh. CU 1.700 won, Lotte Mart 4 gói 6.000 won.",
          es:"Bibimmyeon The Misik de Harim. 138 g, 545 kcal, 1.270 mg de sodio. Fideo de sobre mezclado con salsa agridulce y toppings, más limpio que dulce. 1.700 wones en CU, 6.000 por cuatro en Lotte Mart."},
    points:{
      ko:["달지 않고 개운한 양념장", "138g 545kcal·나트륨 1,270mg", "CU 1,700원의 가성비"],
      en:["Clean, not overly sweet sauce", "138 g, 545 kcal, 1,270 mg sodium", "₩1,700 at CU"]},
    reviews:[
      {u:"비빔면덕후", s:4, sp:2, t:{ko:"달지 않아서 좋아요. 면이 좀 두꺼워요.",en:"Not sweet — I like that. The noodle is a bit thick."}},
      {u:"자취요리사", s:4, sp:2, t:{ko:"계란 올리면 딱 좋은 한 끼.",en:"With an egg on top it is a proper meal."}},
      {u:"신상헌터", s:4, sp:2, t:{ko:"가격 생각하면 만족도 높아요.",en:"For the price, very satisfying."}}]
  },
  {
    id:"maptaeng-cheongyang", name:{ko:"삼양 맵탱 청양고추대파라면",en:"Samyang Maeptaeng Cheongyang Chili & Scallion"}, brand:{ko:"삼양",en:"Samyang"},
    cat:"soup", formats:["bag","cup"],
    posterUrl:"images/maptaeng-cheongyang.jpg",
    posterFrom:"삼양식품 공식몰", tone:"#C43A2F",
    taste:{heat:3, salt:3, savor:3, nutty:2, sweet:2, body:3, noodle:3, arom:4},
    price:{bag:1500, cup:1800},
    desc:{ko:"청양고추와 대파를 앞세운 맵탱의 국물 라면. 110g 470kcal, 나트륨 1,800mg(봉지), 큰컵은 110g 480kcal·나트륨 1,790mg. 봉지 1,500원·큰컵 1,800원(CU·GS25).",
          en:"Maeptaeng's soup noodle built on cheongyang chili and scallion. The bag is 110 g, 470 kcal, 1,800 mg sodium; the big cup is 110 g, 480 kcal, 1,790 mg. ₩1,500 bag, ₩1,800 cup at CU and GS25.",
          zh:"以清阳辣椒和大葱为主角的汤面。袋面110g、470kcal、钠1,800mg；大杯110g、480kcal、钠1,790mg。CU、GS25袋面1,500韩元、大杯1,800韩元。",
          ja:"チョンヤン唐辛子と長ねぎを前面に出したマップテンのスープ麺。袋は110g・470kcal・ナトリウム1,800mg、大カップは110g・480kcal・1,790mg。CU・GS25で袋1,500ウォン、大カップ1,800ウォン。",
          th:"บะหมี่น้ำของแม็บแท็งที่เน้นพริกชองยางและต้นหอม ซอง 110 กรัม 470 กิโลแคลอรี โซเดียม 1,800 มก. ถ้วยใหญ่ 110 กรัม 480 กิโลแคลอรี 1,790 มก. CU และ GS25 ซอง 1,500 วอน ถ้วย 1,800 วอน",
          vi:"Mì nước Maeptaeng với ớt Cheongyang và hành lá. Gói 110 g, 470 kcal, natri 1.800 mg; cốc lớn 110 g, 480 kcal, 1.790 mg. CU và GS25: gói 1.500 won, cốc 1.800 won.",
          es:"Sopa Maeptaeng con chile cheongyang y cebolleta. Sobre de 110 g, 470 kcal, 1.800 mg de sodio; vaso grande de 110 g, 480 kcal, 1.790 mg. 1.500 wones el sobre y 1.800 el vaso en CU y GS25."},
    points:{
      ko:["청양고추의 앞선 매운맛", "대파 향이 국물에 진하게 남는다", "봉지 470kcal·큰컵 480kcal"],
      en:["Cheongyang chili leads the heat", "Scallion aroma stays in the broth", "470 kcal bag, 480 kcal big cup"]},
    reviews:[
      {u:"대파러버", s:5, sp:3, t:{ko:"대파 향이 진해서 좋아요. 국물이 깔끔해요.",en:"Strong scallion aroma and a clean broth."}},
      {u:"맵찔이", s:3, sp:3, t:{ko:"청양고추라 은근히 매워요.",en:"The cheongyang chili creeps up on you."}},
      {u:"편의점탐험", s:4, sp:3, t:{ko:"큰컵이 1,800원이면 괜찮아요.",en:"₩1,800 for the big cup is fair."}}]
  },
  {
    id:"cupnoodle-jinjjamppong", name:{ko:"오뚜기 컵누들 진짬뽕",en:"Ottogi Cup Noodle Jin Jjamppong"}, brand:{ko:"오뚜기",en:"Ottogi"},
    cat:"soup", formats:["cup"],
    posterUrl:"images/cupnoodle-jinjjamppong.jpg",
    posterFrom:"오뚜기몰 컵", tone:"#A93226",
    taste:{heat:3, salt:3, savor:3, nutty:1, sweet:2, body:2, noodle:2, arom:4},
    price:{bag:null, cup:2000},
    desc:{ko:"진짬뽕의 맛을 당면 컵누들로 옮긴 제품. 38.2g 140kcal, 나트륨 980mg. 향미유와 과·채가공품이 들어가 매콤한 짬뽕 향이 살아 있고, 뜨거운 물만 부으면 된다. CU·GS25·이마트24 2,000원.",
          en:"Jin Jjamppong moved onto Cup Noodle glass noodles. 38.2 g, 140 kcal, 980 mg sodium. Flavoured oil and dried vegetables keep the peppery jjamppong aroma; just add hot water. ₩2,000 at CU, GS25 and Emart24.",
          zh:"把真海鲜面的味道搬到粉丝杯面。38.2g、140kcal、钠980mg。加入调味油与果蔬制品，辣味海鲜香明显，只需倒热水。CU、GS25、易买得24售价2,000韩元。",
          ja:"ジンチャンポンの味を春雨カップヌードルに。38.2g・140kcal・ナトリウム980mg。香味油と野菜加工品が入り、ピリ辛のチャンポン香が立つ。熱湯を注ぐだけ。CU・GS25・イーマート24で2,000ウォン。",
          th:"รสจินจัมปงในคัพนู้ดเดิลเส้นถั่วเขียว 38.2 กรัม 140 กิโลแคลอรี โซเดียม 980 มก. มีน้ำมันหอมและผักอบแห้ง ให้กลิ่นจัมปงเผ็ดชัด เติมน้ำร้อนอย่างเดียว CU GS25 และอีมาร์ท24 2,000 วอน",
          vi:"Vị Jin Jjamppong trên miến Cup Noodle. 38,2 g, 140 kcal, natri 980 mg. Dầu hương và rau sấy giữ mùi jjamppong cay; chỉ cần nước sôi. CU, GS25 và Emart24 2.000 won.",
          es:"El sabor de Jin Jjamppong en los fideos de Cup Noodle. 38,2 g, 140 kcal, 980 mg de sodio. Aceite aromatizado y verduras secas mantienen el aroma picante; solo agua caliente. 2.000 wones en CU, GS25 y Emart24."},
    points:{
      ko:["짬뽕 향이 살아 있는 향미유", "38.2g 140kcal로 가벼운 한 끼", "당면이라 국물을 적게 먹어도 된다"],
      en:["Flavoured oil that carries the jjamppong aroma", "38.2 g, 140 kcal", "Glass noodles keep the sodium down if you skip the broth"]},
    reviews:[
      {u:"짬뽕러버", s:4, sp:3, t:{ko:"140칼로리인데 짬뽕 향이 진해요.",en:"140 kcal and the jjamppong aroma is strong."}},
      {u:"다이어터", s:5, sp:3, t:{ko:"야식으로 딱이에요. 속도 편해요.",en:"Perfect late-night bowl, easy on the stomach."}},
      {u:"맵찔이", s:3, sp:3, t:{ko:"매콤한 정도는 괜찮은데 양이 적어요.",en:"The heat is fine; the portion is small."}}]
  },
  {
    id:"chungjungone-myeolchi", name:{ko:"청정원 멸치 컵쌀국수",en:"Chungjungone Anchovy Rice Noodle Cup"}, brand:{ko:"청정원",en:"Chungjungone"},
    cat:"soup", formats:["cup"],
    posterUrl:"images/chungjungone-myeolchi.jpg",
    posterFrom:"메가마트 판매처 컵", tone:"#D9CBB6",
    taste:{heat:1, salt:4, savor:3, nutty:2, sweet:1, body:2, noodle:2, arom:2},
    price:{bag:null, cup:2000},
    desc:{ko:"국산 멸치 육수에 62시간 숙성한 쌀국수 면을 담은 컵. 92g 325kcal. 나트륨은 자료마다 1,530~1,840mg으로 갈려 단정하지 않고, 가격은 CU·이마트24 2,000원, 정원e샵 2,600원이다.",
          en:"A cup of rice noodles aged 62 hours in a domestic anchovy broth. 92 g, 325 kcal. Sodium figures differ by source (1,530–1,840 mg), so none is asserted; ₩2,000 at CU and Emart24, ₩2,600 at Jeongwon e-Shop.",
          zh:"国产鳀鱼高汤配62小时熟成米粉的杯面。92g、325kcal。钠含量各资料为1,530~1,840mg不等，故不作断定。CU、易买得24售价2,000韩元，净园eShop 2,600韩元。",
          ja:"国産煮干しだしに62時間熟成させたライスヌードルを合わせたカップ。92g・325kcal。ナトリウムは資料により1,530〜1,840mgと幅があるため断定しない。CU・イーマート24で2,000ウォン、チョンウォンeショップ2,600ウォン。",
          th:"ถ้วยเส้นหมี่ข้าวหมัก 62 ชั่วโมง ในน้ำซุปปลาไส้ตัน domestic 92 กรัม 325 กิโลแคลอรี โซเดียมแต่ละแหล่งระบุ 1,530–1,840 มก. จึงไม่สรุป CU และอีมาร์ท24 2,000 วอน จองวอนอีช็อป 2,600 วอน",
          vi:"Cốc bún gạo ủ 62 giờ trong nước dùng cá cơm nội địa. 92 g, 325 kcal. Natri mỗi nguồn ghi 1.530–1.840 mg nên không khẳng định. CU và Emart24 2.000 won, Jeongwon e-Shop 2.600 won.",
          es:"Vaso de fideos de arroz madurados 62 horas en caldo de anchoa nacional. 92 g, 325 kcal. El sodio varía según la fuente (1.530–1.840 mg), así que no se afirma. 2.000 wones en CU y Emart24, 2.600 en Jeongwon e-Shop."},
    points:{
      ko:["62시간 숙성 쌀국수 면", "국산 멸치 육수의 맑은 국물", "92g 325kcal의 가벼운 한 끼"],
      en:["62-hour aged rice noodles", "Clean domestic anchovy broth", "92 g, 325 kcal"]},
    reviews:[
      {u:"쌀국수러버", s:5, sp:1, t:{ko:"멸치 국물이 진짜 깔끔해요. 속이 편해요.",en:"The anchovy broth is genuinely clean and easy."}},
      {u:"해장러", s:4, sp:1, t:{ko:"아침 해장으로 좋아요. 면이 부드러워요.",en:"Good morning-after food; soft noodles."}},
      {u:"다이어터", s:4, sp:1, t:{ko:"325칼로리라 부담 없어요. 국물은 조금 짜요.",en:"325 kcal is easy; the broth is a little salty."}}]
  },
  {
    id:"cupnoodle-yeol", name:{ko:"오뚜기 컵누들 열라면",en:"Ottogi Cup Noodle Yeol Ramyun"}, brand:{ko:"오뚜기",en:"Ottogi"},
    cat:"soup", formats:["cup"],
    posterUrl:"images/cupnoodle-yeol.jpg",
    posterFrom:"이마트 에브리데이 판매처 컵", tone:"#D8452C",
    taste:{heat:3, salt:3, savor:3, nutty:1, sweet:2, body:2, noodle:2, arom:3},
    price:{bag:null, cup:2000},
    desc:{ko:"열라면의 얼큰한 맛을 당면 컵누들로 만든 2026년 제품. 35g 120kcal, 나트륨 890mg. 매운맛은 남기고 중량과 칼로리를 줄였다. CU·GS25·이마트24 2,000원.",
          en:"A 2026 Cup Noodle that puts Yeol Ramyun's heat on glass noodles. 35 g, 120 kcal, 890 mg sodium. The burn stays; the weight and calories come down. ₩2,000 at CU, GS25 and Emart24.",
          zh:"把热拉面的辣味做成粉丝杯面的2026年产品。35g、120kcal、钠890mg。保留辣味，减少重量与热量。CU、GS25、易买得24售价2,000韩元。",
          ja:"ヨルラーメンの辛さを春雨カップヌードルにした2026年の商品。35g・120kcal・ナトリウム890mg。辛さはそのままに、重量とカロリーを抑えた。CU・GS25・イーマート24で2,000ウォン。",
          th:"คัพนู้ดเดิลปี 2026 ที่ยกความเผ็ดของยอลรามยอนมาใส่เส้นถั่วเขียว 35 กรัม 120 กิโลแคลอรี โซเดียม 890 มก. คงความเผ็ดไว้ ลดน้ำหนักและแคลอรี CU GS25 และอีมาร์ท24 2,000 วอน",
          vi:"Cup Noodle năm 2026 đưa vị cay của Yeol Ramyun lên miến. 35 g, 120 kcal, natri 890 mg. Giữ độ cay, giảm khối lượng và calo. CU, GS25 và Emart24 2.000 won.",
          es:"Cup Noodle de 2026 que lleva el picante de Yeol Ramyun a los fideos de glass noodles. 35 g, 120 kcal, 890 mg de sodio. El ardor se queda; el peso y las calorías bajan. 2.000 wones en CU, GS25 y Emart24."},
    points:{
      ko:["열라면 특유의 얼큰한 매운맛", "35g 120kcal로 가벼운 야식", "당면이라 면발이 부드럽다"],
      en:["Yeol Ramyun's familiar hot kick", "35 g and 120 kcal for a light late-night bowl", "Soft glass noodle"]},
    reviews:[
      {u:"열라면팬", s:5, sp:3, t:{ko:"열라면 느낌이 나요. 120칼로리라 좋아요.",en:"It tastes like Yeol Ramyun at 120 kcal."}},
      {u:"맵찔이", s:3, sp:3, t:{ko:"면은 부드러운데 국물은 꽤 매워요.",en:"Soft noodle, but the broth is properly hot."}},
      {u:"다이어터", s:4, sp:3, t:{ko:"양은 적지만 맵기가 있어서 만족.",en:"Small, but the heat makes it satisfying."}}]
  },
  {
    id:"shin-toomba-big", name:{ko:"신라면 툼바 큰사발면",en:"Shin Ramyun Toomba Big Bowl"}, brand:{ko:"농심",en:"Nongshim"},
    cat:"stir", formats:["cup"],
    posterUrl:"images/shin-toomba-big.jpg",
    posterFrom:"농심몰 제품컷",
    tone:"#E2553A",
    taste:{heat:4, salt:3, savor:4, nutty:2, sweet:3, body:4, noodle:4, arom:3},
    price:{"bag":null, "cup":1900},
    desc:{ko:"신라면 툼바를 큰사발로 낸 볶음면. 신라면의 얼큰한 맛에 치즈·크림 풍미를 얹어 물을 거의 남기지 않고 꾸덕하게 비벼 먹는다. 113g 500kcal, 나트륨 1,110mg. CU 1,900원.",
          en:"Shin Ramyun Toomba in a big bowl: the familiar Shin heat with a cheese-and-cream finish, stirred thick with almost no water left. 113 g, 500 kcal, 1,110 mg sodium. ₩1,900 at CU.",
          zh:"辛拉面通巴的大碗版拌面。保留辛拉面的香辣，加入芝士与奶油风味，几乎不留水，浓稠地拌匀食用。113g、500kcal、钠1,110mg。CU售价1,900韩元。",
          ja:"シンラーメン トゥンバの大碗版・汁なし麺。シンラーメンの辛さにチーズとクリームの風味を重ね、水分をほぼ残さず濃厚に和えて食べる。113g・500kcal・ナトリウム1,110mg。CUで1,900ウォン。",
          th:"ชินรามยอน ทุมบา ถ้วยใหญ่แบบผัดแห้ง ความเผ็ดของชินรามยอนบวกกลิ่นชีสและครีม ผัดให้ข้นเกือบไม่มีน้ำ 113 กรัม 500 กิโลแคลอรี โซเดียม 1,110 มก. CU 1,900 วอน",
          vi:"Shin Ramyun Toomba bản tô lớn dạng mì trộn: vị cay quen của Shin thêm phô mai và kem, trộn đặc gần như cạn nước. 113 g, 500 kcal, natri 1.110 mg. CU 1.900 won.",
          es:"Shin Ramyun Toomba en vaso grande y sin caldo: el picante de Shin con queso y crema, salteado hasta quedar espeso y brillante. 113 g, 500 kcal, 1.110 mg de sodio. 1.900 wones en CU."},
    points:{
      ko:["신라면의 얼큰함에 치즈·크림을 더한 꾸덕한 볶음면", "물을 거의 버리지 않아 소스가 진하게 붙는다", "113g 500kcal·나트륨 1,110mg"],
      en:["Shin heat plus cheese and cream in a thick stir-fried noodle", "Barely any water drained, so the sauce clings hard", "113 g, 500 kcal, 1,110 mg sodium"]},
    reviews:[
      {u:"툼바러버", s:5, sp:4, t:{ko:"국물 없는 신라면도 이렇게 맛있네요. 치즈 향이 은근히 좋아요.",en:"Shin without broth really works — the cheese note is subtle and good."}},
      {u:"꾸덕파", s:4, sp:4, t:{ko:"물 조절만 잘하면 진짜 꾸덕해요. 큰사발이라 양도 충분.",en:"Nail the water and it goes properly thick; the big bowl is filling."}},
      {u:"편의점탐험", s:4, sp:4, t:{ko:"1,900원이면 자주 사게 되는 맛이에요.",en:"At ₩1,900 this becomes a repeat buy."}}]
  },
  {
    id:"baehongdong-big", name:{ko:"배홍동 큰사발면",en:"Bae Hong Dong Big Bowl"}, brand:{ko:"농심",en:"Nongshim"},
    cat:"mix", formats:["cup"],
    posterUrl:"images/baehongdong-big.jpg",
    posterFrom:"메가마트 제품컷",
    tone:"#2C7BC0",
    taste:{heat:3, salt:3, savor:4, nutty:2, sweet:3, body:3, noodle:3, arom:3},
    price:{"bag":null, "cup":1900},
    desc:{ko:"배홍동 비빔면의 큰사발. 홍고추·배·동치미로 만든 매콤달콤한 양념장에 김과 참깨 고명을 올려, 끓는 물 2분이면 완성된다. 116g 500kcal, 나트륨 1,190mg. CU·GS25 1,900원.",
          en:"The big-bowl version of Bae Hong Dong bibim: a sweet-hot sauce of red chili, pear and dongchimi, finished with seaweed and sesame. Two minutes with boiling water. 116 g, 500 kcal, 1,190 mg sodium. ₩1,900 at CU and GS25.",
          zh:"裴洪洞拌面的大碗版。红辣椒、梨和冬치미（萝卜水辛奇）调成的甜辣酱，加上紫菜与芝麻配料，倒入沸水两分钟即可。116g、500kcal、钠1,190mg。CU、GS25售价1,900韩元。",
          ja:"ペホンドン ビビン麺の大碗版。赤唐辛子・梨・トンチミで作った甘辛いタレに、海苔とごまをのせ、熱湯2分で完成。116g・500kcal・ナトリウム1,190mg。CU・GS25で1,900ウォン。",
          th:"แพฮงดง บิบิมมยอน ถ้วยใหญ่ ซอสหวานเผ็ดจากพริกแดง แพร์ และทงชีมี โรยสาหร่ายและงา ใช้น้ำเดือด 2 นาที 116 กรัม 500 กิโลแคลอรี โซเดียม 1,190 มก. CU และ GS25 1,900 วอน",
          vi:"Bae Hong Dong bibim bản tô lớn: sốt cay ngọt từ ớt đỏ, lê và dongchimi, rắc rong biển và mè, chỉ cần nước sôi 2 phút. 116 g, 500 kcal, natri 1.190 mg. CU và GS25 1.900 won.",
          es:"Bae Hong Dong bibim en vaso grande: salsa dulce y picante de chile rojo, pera y dongchimi, con alga y sésamo; dos minutos con agua hirviendo. 116 g, 500 kcal, 1.190 mg de sodio. 1.900 wones en CU y GS25."},
    points:{
      ko:["홍고추·배·동치미의 매콤달콤한 양념장", "김·참깨 고명이 고소함을 더한다", "116g 500kcal·나트륨 1,190mg"],
      en:["Sweet-hot sauce built on red chili, pear and dongchimi", "Seaweed and sesame add a savoury top note", "116 g, 500 kcal, 1,190 mg sodium"]},
    reviews:[
      {u:"비빔면성애자", s:5, sp:3, t:{ko:"배홍동 특유의 달큰한 맛이 큰사발에도 그대로예요.",en:"The signature sweet-savoury Bae Hong Dong taste survives the big bowl."}},
      {u:"점심한그릇", s:4, sp:3, t:{ko:"양이 넉넉해서 점심으로 딱이에요.",en:"Generous portion — a proper lunch."}},
      {u:"매콤이", s:4, sp:3, t:{ko:"맵기는 중간, 김 고명이 은근히 포인트예요.",en:"Medium heat, and the seaweed topping quietly makes it."}}]
  },
  {
    id:"gamjatang-big", name:{ko:"감자탕 큰사발면",en:"Gamjatang Big Bowl"}, brand:{ko:"농심",en:"Nongshim"},
    cat:"soup", formats:["cup"],
    posterUrl:"images/gamjatang-big.jpg",
    posterFrom:"농심 브랜드관 제품컷",
    tone:"#E06A1F",
    taste:{heat:1, salt:4, savor:4, nutty:3, sweet:1, body:4, noodle:3, arom:3},
    price:{"bag":null, "cup":1900},
    desc:{ko:"돼지고기 육수에 들깻가루를 더한 감자탕 국물에 감자·청경채 건더기를 넣은 큰사발면. 전첨·후첨 스프로 나눠 구수함을 살렸다. 92g 410kcal, 나트륨 1,500mg. 편의점 1,900원.",
          en:"A big bowl built on pork-bone gamjatang broth with perilla powder, plus potato and bok choy pieces. Split seasoning sachets keep the roasted, nutty depth. 92 g, 410 kcal, 1,500 mg sodium. ₩1,900 at convenience stores.",
          zh:"猪骨汤底加入苏子粉的土豆排骨汤（감자탕）大碗面，放入土豆和青江菜配料。前后两包调料保留浓郁的坚果香。92g、410kcal、钠1,500mg。便利店1,900韩元。",
          ja:"豚骨スープにえごま粉を加えたカムジャタン味の大碗麺。じゃがいもと青梗菜の具入りで、前入れ・後入れスープで香ばしさを残す。92g・410kcal・ナトリウム1,500mg。コンビニで1,900ウォン。",
          th:"บะหมี่ถ้วยใหญ่รสคัมจาทัง น้ำซุปกระดูกหมูผงงาเกาหลี ใส่ผักกาดเขียวและมันฝรั่ง มีซองปรุงแยกหน้า-หลัง 92 กรัม 410 กิโลแคลอรี โซเดียม 1,500 มก. ร้านสะดวกซื้อ 1,900 วอน",
          vi:"Tô lớn vị gamjatang: nước dùng xương heo với bột tía tô, thêm khoai tây và cải thìa. Gói nêm chia trước–sau giữ vị bùi rang. 92 g, 410 kcal, natri 1.500 mg. Cửa hàng tiện lợi 1.900 won.",
          es:"Vaso grande con caldo de gamjatang de hueso de cerdo y perilla, con patata y bok choy. Los sobres de sazón separados mantienen el fondo tostado. 92 g, 410 kcal, 1.500 mg de sodio. 1.900 wones en tiendas de conveniencia."},
    points:{
      ko:["돼지고기 육수와 들깻가루의 구수한 국물", "감자·청경채 건더기가 씹는 맛을 준다", "92g 410kcal·나트륨 1,500mg"],
      en:["Pork-bone broth rounded out with perilla powder", "Potato and bok choy give it something to chew", "92 g, 410 kcal, 1,500 mg sodium"]},
    reviews:[
      {u:"해장러", s:5, sp:1, t:{ko:"맵지 않고 구수해서 아침에 먹기 좋아요.",en:"No heat, just deep savoury — good in the morning."}},
      {u:"감자탕팬", s:4, sp:1, t:{ko:"국물이 진해요. 밥 말아 먹으면 딱.",en:"The broth is deep; pour in rice and it is perfect."}},
      {u:"전자레인지러", s:4, sp:1, t:{ko:"전자레인지로 돌리면 면이 더 쫄깃해요.",en:"Microwaving makes the noodle springier."}}]
  },
  {
    id:"gamja-spicy-big", name:{ko:"감자면 매운맛 큰사발면",en:"Gamja Noodle Spicy Big Bowl"}, brand:{ko:"농심",en:"Nongshim"},
    cat:"soup", formats:["cup"],
    posterUrl:"images/gamja-spicy-big.jpg",
    posterFrom:"신세계쇼핑 제품컷",
    tone:"#B8241C",
    taste:{heat:4, salt:4, savor:4, nutty:1, sweet:1, body:3, noodle:3, arom:3},
    price:{"bag":null, "cup":1800},
    desc:{ko:"감자면에 매운맛을 더한 2025년 겨울 큰사발면. 표고버섯·감자·청경채를 넣은 매운 소고기 샤브샤브 국물에 감자전분 40%를 넣은 쫄깃한 면. 92g 400kcal, 나트륨 1,480mg. GS25 1,800원, 전자레인지 조리 가능.",
          en:"A winter 2025 spicy spin on Gamja Noodle: hot beef shabu broth with shiitake, potato and bok choy, over a chewy noodle made with 40% potato starch. 92 g, 400 kcal, 1,480 mg sodium. ₩1,800 at GS25; microwave-ready.",
          zh:"2025年冬季推出的土豆面辣味大碗。香菇、土豆、青江菜配上辣牛肉涮锅汤底，面条含40%土豆淀粉，口感弹韧。92g、400kcal、钠1,480mg。GS25售价1,800韩元，可微波加热。",
          ja:"カムジャ麺に辛さを加えた2025年冬の大碗。しいたけ・じゃがいも・青梗菜入りの辛い牛しゃぶスープに、じゃがいも澱粉40%の弾力麺。92g・400kcal・ナトリウム1,480mg。GS25で1,800ウォン、電子レンジ調理可。",
          th:"คัมจามยอนรสเผ็ดถ้วยใหญ่ฤดูหนาว 2025 น้ำซุปเนื้อชาบูเผ็ดใส่เห็ดชิอิตาเกะ มันฝรั่ง และผักกาดเขียว เส้นเหนียวผสมแป้งมันฝรั่ง 40% 92 กรัม 400 กิโลแคลอรี โซเดียม 1,480 มก. GS25 1,800 วอน ใช้ไมโครเวฟได้",
          vi:"Gamja Noodle vị cay bản tô lớn mùa đông 2025: nước dùng bò shabu cay với nấm hương, khoai tây, cải thìa; sợi mì dai pha 40% tinh bột khoai tây. 92 g, 400 kcal, natri 1.480 mg. GS25 1.800 won, dùng được lò vi sóng.",
          es:"Gamja Noodle picante en vaso grande, invierno de 2025: caldo picante de shabu de res con shiitake, patata y bok choy, y fideo masticable con 40% de almidón de patata. 92 g, 400 kcal, 1.480 mg de sodio. 1.800 wones en GS25; apto para microondas."},
    points:{
      ko:["매운 소고기 샤브샤브 국물", "감자전분 40%로 쫄깃한 면", "92g 400kcal·나트륨 1,480mg"],
      en:["Spicy beef shabu broth", "Noodle with 40% potato starch for extra chew", "92 g, 400 kcal, 1,480 mg sodium"]},
    reviews:[
      {u:"감자면원조", s:4, sp:4, t:{ko:"감자면이 이렇게 매워도 되나 싶지만 국물이 중독적이에요.",en:"Did not expect Gamja Noodle to be this hot, but the broth hooks you."}},
      {u:"샤브러버", s:4, sp:4, t:{ko:"소고기 샤브 맛이 은근히 살아 있어요.",en:"The beef shabu note really comes through."}},
      {u:"GS25단골", s:3, sp:4, t:{ko:"전자레인지로 돌리면 확실히 낫습니다.",en:"Microwave it — noticeably better."}}]
  },
  {
    id:"cupnoodle-vietnam", name:{ko:"컵누들 베트남쌀국수",en:"Cup Noodle Vietnam Rice Noodle"}, brand:{ko:"오뚜기",en:"Ottogi"},
    cat:"soup", formats:["cup"],
    posterUrl:"images/cupnoodle-vietnam.jpg",
    posterFrom:"마켓컬리 제품컷",
    tone:"#C9A227",
    taste:{heat:1, salt:3, savor:3, nutty:1, sweet:1, body:2, noodle:2, arom:3},
    price:{"bag":null, "cup":2000},
    desc:{ko:"튀기지 않은 쌀면에 쇠고기 육수와 향신료를 더한 컵누들 쌀국수. 47g 140kcal, 나트륨 790mg, 지방 0g. 뜨거운 물만 부으면 된다. CU·GS25·이마트24 2,000원.",
          en:"Cup Noodle pho: an unfried rice noodle in beef broth with Vietnamese spices. 47 g, 140 kcal, 790 mg sodium, 0 g fat. Just add hot water. ₩2,000 at CU, GS25 and Emart24.",
          zh:"杯面越南米粉：非油炸米面配牛肉汤底与香料。47g、140kcal、钠790mg、脂肪0g。只需加热水。CU、GS25、易买得24售价2,000韩元。",
          ja:"カップヌードル ベトナムフォー。揚げていない米麺に牛肉だしとスパイスを合わせた。47g・140kcal・ナトリウム790mg・脂質0g。お湯を注ぐだけ。CU・GS25・イーマート24で2,000ウォン。",
          th:"คัพนู้ดเดิล เฝอเวียดนาม เส้นหมี่ข้าวไม่ทอด กับน้ำซุปเนื้อและเครื่องเทศ 47 กรัม 140 กิโลแคลอรี โซเดียม 790 มก. ไขมัน 0 กรัม เติมน้ำร้อนอย่างเดียว CU GS25 และอีมาร์ท24 2,000 วอน",
          vi:"Cup Noodle phở Việt: bánh phở không chiên với nước dùng bò và gia vị. 47 g, 140 kcal, natri 790 mg, 0 g chất béo. Chỉ cần nước sôi. CU, GS25 và Emart24 2.000 won.",
          es:"Cup Noodle pho vietnamita: fideo de arroz sin freír con caldo de res y especias. 47 g, 140 kcal, 790 mg de sodio, 0 g de grasa. Solo agua caliente. 2.000 wones en CU, GS25 y Emart24."},
    points:{
      ko:["튀기지 않은 쌀면으로 가볍다", "쇠고기 육수와 향신료의 베트남식 국물", "47g 140kcal·지방 0g"],
      en:["Unfried rice noodle keeps it light", "Beef broth with Vietnamese spice", "47 g, 140 kcal, 0 g fat"]},
    reviews:[
      {u:"쌀국수러버", s:5, sp:1, t:{ko:"향이 진짜 쌀국수예요. 고수 추가하면 더 좋아요.",en:"The aroma is proper pho; add coriander if you can."}},
      {u:"가벼운한끼", s:4, sp:1, t:{ko:"140칼로리라 야식으로 부담 없어요.",en:"140 kcal makes it an easy late-night bowl."}},
      {u:"컵누들덕후", s:4, sp:1, t:{ko:"양은 적지만 국물이 깔끔해요.",en:"Small portion, but the broth is clean."}}]
  },
  {
    id:"light-cupnoodle-yeoldak", name:{ko:"저당 컵누들 열닭맛",en:"Light & Joy Low-Sugar Cup Noodle Yeoldak"}, brand:{ko:"오뚜기",en:"Ottogi"},
    cat:"stir", formats:["cup"],
    posterUrl:"images/light-cupnoodle-yeoldak.jpg",
    posterFrom:"오뚜기몰 제품컷",
    tone:"#2E9E6B",
    taste:{heat:3, salt:3, savor:3, nutty:1, sweet:2, body:2, noodle:2, arom:2},
    price:{"bag":null, "cup":2000},
    desc:{ko:"당을 줄인 LIGHT&JOY 컵누들. 건면에 매콤한 닭고기 소스를 비벼 먹는 42g 소컵으로 130kcal, 당류 2g, 나트륨 670mg. CU·GS25·이마트24 2,000원.",
          en:"The low-sugar LIGHT&JOY Cup Noodle: a 42 g cup of unfried noodles tossed in a spicy chicken sauce, 130 kcal, 2 g sugars and 670 mg sodium. ₩2,000 at CU, GS25 and Emart24.",
          zh:"减糖版LIGHT&JOY杯面。42g小杯，非油炸面拌上香辣鸡肉酱，130kcal、糖类2g、钠670mg。CU、GS25、易买得24售价2,000韩元。",
          ja:"糖質を抑えたLIGHT&JOY カップヌードル。ノンフライ麺に辛い鶏ソースを和える42gの小カップで、130kcal・糖類2g・ナトリウム670mg。CU・GS25・イーマート24で2,000ウォン。",
          th:"คัพนู้ดเดิล LIGHT&JOY น้ำตาลต่ำ ถ้วยเล็ก 42 กรัม เส้นไม่ทอดคลุกซอสไก่เผ็ด 130 กิโลแคลอรี น้ำตาล 2 กรัม โซเดียม 670 มก. CU GS25 และอีมาร์ท24 2,000 วอน",
          vi:"Cup Noodle LIGHT&JOY ít đường: cốc 42 g mì không chiên trộn sốt gà cay, 130 kcal, 2 g đường, natri 670 mg. CU, GS25 và Emart24 2.000 won.",
          es:"Cup Noodle LIGHT&JOY bajo en azúcar: vaso de 42 g de fideo sin freír con salsa de pollo picante, 130 kcal, 2 g de azúcares y 670 mg de sodio. 2.000 wones en CU, GS25 y Emart24."},
    points:{
      ko:["130kcal·당류 2g으로 가볍게", "매콤한 닭고기 소스를 비벼 먹는 건면", "42g 소컵·나트륨 670mg"],
      en:["130 kcal and 2 g sugars", "Unfried noodle tossed in spicy chicken sauce", "42 g cup, 670 mg sodium"]},
    reviews:[
      {u:"다이어터", s:5, sp:3, t:{ko:"130칼로리인데 매콤해서 만족도가 높아요.",en:"130 kcal but properly spicy — very satisfying."}},
      {u:"야식러", s:4, sp:3, t:{ko:"양은 적어요. 대신 죄책감도 적어요.",en:"Small, yes — but so is the guilt."}},
      {u:"닭소스팬", s:4, sp:3, t:{ko:"소스가 생각보다 진해요.",en:"The sauce is deeper than I expected."}}]
  },
  {
    id:"jin-slight-smallcup", name:{ko:"진라면 약간매운맛 소컵",en:"Jin Ramyun Mild-Hot Small Cup"}, brand:{ko:"오뚜기",en:"Ottogi"},
    cat:"soup", formats:["cup"],
    posterUrl:"images/jin-slight-smallcup.jpg",
    posterFrom:"마켓컬리 제품컷",
    tone:"#C24A2A",
    taste:{heat:2, salt:4, savor:3, nutty:2, sweet:2, body:3, noodle:3, arom:3},
    price:{"bag":null, "cup":1300},
    desc:{ko:"진라면 매운맛과 순한맛 사이의 약간매운맛을 소컵으로 낸 제품. 65g 280kcal, 나트륨 1,220mg. CU·GS25 1,300원.",
          en:"The in-between Jin Ramyun heat — milder than spicy, warmer than mild — in a small cup. 65 g, 280 kcal, 1,220 mg sodium. ₩1,300 at CU and GS25.",
          zh:"真拉面在辣味与柔和之间的微辣版本小杯。65g、280kcal、钠1,220mg。CU、GS25售价1,300韩元。",
          ja:"ジンラーメンの辛口とマイルドの中間、やや辛を小カップに。65g・280kcal・ナトリウム1,220mg。CU・GS25で1,300ウォン。",
          th:"จินรามยอนระดับเผ็ดน้อย อยู่ระหว่างรสเผ็ดกับรสอ่อน ในถ้วยเล็ก 65 กรัม 280 กิโลแคลอรี โซเดียม 1,220 มก. CU และ GS25 1,300 วอน",
          vi:"Jin Ramyun vị cay nhẹ, nằm giữa bản cay và bản dịu, dạng cốc nhỏ. 65 g, 280 kcal, natri 1.220 mg. CU và GS25 1.300 won.",
          es:"El punto intermedio de Jin Ramyun, más suave que el picante y más cálido que el mild, en vaso pequeño. 65 g, 280 kcal, 1.220 mg de sodio. 1.300 wones en CU y GS25."},
    points:{
      ko:["매운맛과 순한맛 사이의 밸런스", "65g 280kcal로 부담 없는 소컵", "나트륨 1,220mg"],
      en:["The balance point between spicy and mild", "65 g, 280 kcal — an easy small cup", "1,220 mg sodium"]},
    reviews:[
      {u:"진순진매사이", s:5, sp:2, t:{ko:"매운맛은 세고 순한맛은 심심할 때 딱이에요.",en:"Perfect when spicy is too much and mild is too plain."}},
      {u:"소컵러", s:4, sp:2, t:{ko:"양이 적어서 간식으로 좋아요.",en:"Small enough for a snack."}},
      {u:"국물파", s:4, sp:2, t:{ko:"국물이 진라면 그대로예요.",en:"The broth is pure Jin Ramyun."}}]
  },
  {
    id:"cj-kkudeok-chicken", name:{ko:"꾸덕 납작누들 숯불치킨",en:"Kkudeok Flat Noodle Charcoal Chicken"}, brand:{ko:"CJ제일제당",en:"CJ CheilJedang"},
    cat:"mix", formats:["cup"],
    posterUrl:"images/cj-kkudeok-chicken.jpg",
    posterFrom:"편의점 유통 제품컷",
    tone:"#6B4A2F",
    taste:{heat:3, salt:4, savor:4, nutty:2, sweet:4, body:4, noodle:4, arom:3},
    price:{"bag":null, "cup":4500},
    desc:{ko:"우동처럼 넓적한 면에 숯불치킨 소스를 버무린 2026년 CJ 컵라면. 190.5g 365kcal, 나트륨 1,790mg. 끓는 물로 데운 뒤 소스를 비벼 먹는다. CU 4,500원.",
          en:"CJ's 2026 cup with wide, udon-style noodles tossed in a charcoal-chicken sauce. 190.5 g, 365 kcal, 1,790 mg sodium. Heat with boiling water, then mix in the sauce. ₩4,500 at CU.",
          zh:"CJ 2026年杯面，宽扁乌冬面拌上炭烤鸡酱。190.5g、365kcal、钠1,790mg。加热水泡开后拌酱食用。CU售价4,500韩元。",
          ja:"CJの2026年カップ麺。うどんのような平打ち麺に炭火焼きチキンソースを和える。190.5g・365kcal・ナトリウム1,790mg。熱湯で戻してからソースを混ぜる。CUで4,500ウォン。",
          th:"บะหมี่ถ้วย CJ ปี 2026 เส้นแบนหนาแบบอุด้งคลุกซอสไก่ย่างถ่าน 190.5 กรัม 365 กิโลแคลอรี โซเดียม 1,790 มก. ใส่น้ำเดือดแล้วคลุกซอส CU 4,500 วอน",
          vi:"Cốc mì CJ 2026: sợi mì bản dẹt kiểu udon trộn sốt gà nướng than. 190,5 g, 365 kcal, natri 1.790 mg. Chế nước sôi rồi trộn sốt. CU 4.500 won.",
          es:"Vaso de CJ de 2026: fideo ancho tipo udon mezclado con salsa de pollo a la brasa. 190,5 g, 365 kcal, 1.790 mg de sodio. Se hidrata con agua hirviendo y se mezcla la salsa. 4.500 wones en CU."},
    points:{
      ko:["우동처럼 넓적한 면의 씹는 맛", "숯불 향이 살아 있는 달큰한 치킨 소스", "190.5g 365kcal·나트륨 1,790mg"],
      en:["Wide udon-style noodle with real chew", "Sweet-savoury chicken sauce with a charcoal edge", "190.5 g, 365 kcal, 1,790 mg sodium"]},
    reviews:[
      {u:"편의점미식가", s:5, sp:3, t:{ko:"4,500원 값어치는 해요. 면이 진짜 우동 같아요.",en:"Worth the ₩4,500 — the noodle really is udon-like."}},
      {u:"숯불러버", s:4, sp:3, t:{ko:"숯불 향이 은근히 좋아요. 달짝지근합니다.",en:"That charcoal note is lovely, and it runs sweet."}},
      {u:"양많이", s:4, sp:3, t:{ko:"양이 많아서 한 끼로 충분해요.",en:"Big enough to be a full meal."}}]
  },
  {
    id:"themisik-bibim-cup", name:{ko:"더미식 비빔면 컵",en:"The Mishik Bibim Cup"}, brand:{ko:"하림",en:"Harim"},
    cat:"mix", formats:["cup"],
    posterUrl:"images/themisik-bibim-cup.jpg",
    posterFrom:"더미식 공식몰 제품컷",
    tone:"#2E6DB4",
    taste:{heat:2, salt:3, savor:4, nutty:3, sweet:3, body:3, noodle:3, arom:3},
    price:{"bag":null, "cup":2400},
    desc:{ko:"하림 더미식 비빔면의 컵 버전. 130g 490kcal, 나트륨 1,260mg. 끓는 물로 익힌 건면에 양념장과 고명을 비벼 먹는다. 더미식 공식몰 2,400원.",
          en:"The cup version of Harim's The Mishik bibim: 130 g, 490 kcal, 1,260 mg sodium. Unfried noodles hydrated with boiling water, then tossed with the sauce and toppings. ₩2,400 at the brand store.",
          zh:"하림 The美食拌面的杯装版。130g、490kcal、钠1,260mg。非油炸面用沸水泡开后拌入酱料与配料。品牌官方商城2,400韩元。",
          ja:"ハリム「ザ・ミシク」ビビン麺のカップ版。130g・490kcal・ナトリウム1,260mg。ノンフライ麺を熱湯で戻し、タレと具を和える。公式ストアで2,400ウォン。",
          th:"บะหมี่คลุก The Mishik ของฮาริม ฉบับถ้วย 130 กรัม 490 กิโลแคลอรี โซเดียม 1,260 มก. เส้นไม่ทอดชงน้ำเดือดแล้วคลุกซอสกับเครื่องเคียง ร้านทางการ 2,400 วอน",
          vi:"The Mishik bibim của Harim bản cốc: 130 g, 490 kcal, natri 1.260 mg. Mì không chiên chế nước sôi rồi trộn sốt và topping. Cửa hàng chính hãng 2.400 won.",
          es:"Versión en vaso del bibim de Harim The Mishik: 130 g, 490 kcal, 1.260 mg de sodio. Fideo sin freír hidratado con agua hirviendo y mezclado con salsa y toppings. 2.400 wones en la tienda oficial."},
    points:{
      ko:["건면이라 불지 않고 쫄깃하다", "양념장과 고명을 비비는 비빔면", "130g 490kcal·나트륨 1,260mg"],
      en:["Unfried noodle stays springy, never soggy", "A proper bibim you toss yourself", "130 g, 490 kcal, 1,260 mg sodium"]},
    reviews:[
      {u:"더미식팬", s:5, sp:2, t:{ko:"봉지보다 컵이 더 편해요. 맛은 그대로.",en:"The cup is easier than the bag, same taste."}},
      {u:"비빔러", s:4, sp:2, t:{ko:"건면이라 식감이 좋아요.",en:"The unfried noodle gives a better texture."}},
      {u:"한끼해결", s:4, sp:2, t:{ko:"2,400원이면 납득해요.",en:"At ₩2,400 it makes sense."}}]
  },
  {
    id:"wow-saewoo-smallcup", name:{ko:"WOW 새우진짬뽕 소컵",en:"WOW Shrimp Jin Jjambbong Small Cup"}, brand:{ko:"오뚜기",en:"Ottogi"},
    cat:"soup", formats:["cup"],
    posterUrl:"images/wow-saewoo-smallcup.jpg",
    posterFrom:"오뚜기몰 제품컷",
    tone:"#C0392B",
    taste:{heat:3, salt:5, savor:4, nutty:1, sweet:1, body:4, noodle:3, arom:3},
    price:{"bag":null, "cup":1900},
    desc:{ko:"진짬뽕에 새우 건더기를 넣은 WOW 라인의 소컵. 80g 360kcal, 나트륨 1,600mg. CU 1,900원.",
          en:"The small cup from Ottogi's WOW line: Jin Jjambbong with extra shrimp pieces. 80 g, 360 kcal, 1,600 mg sodium. ₩1,900 at CU.",
          zh:"WOW系列小杯，在真炒码面里加入虾仁配料。80g、360kcal、钠1,600mg。CU售价1,900韩元。",
          ja:"WOWシリーズの小カップ。ジンジャンポンに海老の具を加えた。80g・360kcal・ナトリウム1,600mg。CUで1,900ウォン。",
          th:"ถ้วยเล็กในไลน์ WOW ของอตโตกิ จินจัมปงใส่กุ้งเพิ่ม 80 กรัม 360 กิโลแคลอรี โซเดียม 1,600 มก. CU 1,900 วอน",
          vi:"Cốc nhỏ dòng WOW của Ottogi: Jin Jjambbong thêm tôm. 80 g, 360 kcal, natri 1.600 mg. CU 1.900 won.",
          es:"Vaso pequeño de la línea WOW de Ottogi: Jin Jjambbong con más gambas. 80 g, 360 kcal, 1.600 mg de sodio. 1.900 wones en CU."},
    points:{
      ko:["새우 건더기를 더한 진짬뽕", "80g 360kcal 소컵", "나트륨 1,600mg"],
      en:["Jin Jjambbong with extra shrimp", "80 g, 360 kcal small cup", "1,600 mg sodium"]},
    reviews:[
      {u:"짬뽕러버", s:5, sp:3, t:{ko:"새우가 진짜 씹혀요. 국물도 진합니다.",en:"You actually chew shrimp here, and the broth is deep."}},
      {u:"소컵단골", s:4, sp:3, t:{ko:"간식으로 딱 좋은 크기예요.",en:"Just the right size for a snack."}},
      {u:"짜장파", s:4, sp:3, t:{ko:"짬뽕인데 짜장 같은 구수함도 있어요.",en:"It is jjambbong but with a jjajang-like savoury depth."}}]
  },
  {
    id:"ottogi-chu-ramyeon", name:{ko:"추라면 큰컵",en:"Chu Ramyun Big Cup"}, brand:{ko:"오뚜기",en:"Ottogi"},
    cat:"soup", formats:["cup"],
    posterUrl:"images/ottogi-chu-ramyeon.jpg",
    posterFrom:"에누리 판매처 제품컷",
    tone:"#7A8C2A",
    taste:{heat:3, salt:5, savor:4, nutty:1, sweet:1, body:3, noodle:3, arom:3},
    price:{"bag":null, "cup":2000},
    desc:{ko:"배추·고추·후추를 앞세운 오뚜기의 얼큰한 해장 컵라면. 100g 445kcal, 나트륨 1,790mg. 이마트24 2,000원.",
          en:"Ottogi's hangover cup built on cabbage, chili and black pepper. 100 g, 445 kcal, 1,790 mg sodium. ₩2,000 at Emart24.",
          zh:"以白菜、辣椒和胡椒为主角的不倒翁解酒杯面。100g、445kcal、钠1,790mg。易买得24售价2,000韩元。",
          ja:"白菜・唐辛子・胡椒を効かせたオットギの二日酔い向けカップ麺。100g・445kcal・ナトリウム1,790mg。イーマート24で2,000ウォン。",
          th:"บะหมี่ถ้วยแก้แฮงก์ของอตโตกิ ที่ยกกะหล่ำปลี พริก และพริกไทยเป็นพระเอก 100 กรัม 445 กิโลแคลอรี โซเดียม 1,790 มก. อีมาร์ท24 2,000 วอน",
          vi:"Cốc mì giải rượu của Ottogi với cải thảo, ớt và tiêu. 100 g, 445 kcal, natri 1.790 mg. Emart24 2.000 won.",
          es:"Vaso para la resaca de Ottogi con col, chile y pimienta negra. 100 g, 445 kcal, 1.790 mg de sodio. 2.000 wones en Emart24."},
    points:{
      ko:["배추·고추·후추의 칼칼한 국물", "해장용으로 나온 얼큰한 컵라면", "100g 445kcal·나트륨 1,790mg"],
      en:["Cabbage, chili and pepper in a sharp broth", "Built as a hangover bowl", "100 g, 445 kcal, 1,790 mg sodium"]},
    reviews:[
      {u:"해장전문", s:4, sp:3, t:{ko:"속이 확 뚫리는 맛이에요. 아침 해장으로 좋아요.",en:"It clears your head — good the morning after."}},
      {u:"칼칼이", s:4, sp:3, t:{ko:"후추 향이 은근히 강해요.",en:"The pepper really comes forward."}},
      {u:"이마트24단골", s:3, sp:3, t:{ko:"2,000원이면 무난한 선택이에요.",en:"For ₩2,000 it is a solid pick."}}]
  },
  {
    id:"shin-kimchi-bokkeum", name:{ko:"신라면 김치볶음면",en:"Shin Ramyun Kimchi Stir-fry"}, brand:{ko:"농심",en:"Nongshim"},
    cat:"stir", formats:["bag"],
    posterUrl:"images/shin-kimchi-bokkeum.jpg",
    posterFrom:"이마트 에브리데이 제품컷",
    tone:"#C8452C",
    taste:{heat:3, salt:4, savor:4, nutty:3, sweet:3, body:3, noodle:3, arom:3},
    price:{"bag":1220, "cup":null},
    releasedAt:"2025-11-24",
    desc:{ko:"신라면에서 국물을 덜어내고 김치볶음으로 다시 만든 볶음면. 참기름에 볶은 김치 페이스트 액상소스에 김치·청경채 플레이크를 더했고, 면은 신라면과 같은 둥근 면을 쓴다. 137g 545kcal·나트륨 1,450mg. 2025년 11월 24일부터 이마트 단독 한정 판매였고 4봉 4,880원(봉당 1,220원)이었다.",
          en:"Shin Ramyun with the broth taken out and rebuilt as a kimchi stir-fry. A sesame-oil-fried kimchi paste sauce comes with kimchi and bok choy flakes, on the same round noodle as Shin. 137 g, 545 kcal, 1,450 mg sodium. It has been an Emart-only limited run since 24 November 2025 at ₩4,880 for four packs (₩1,220 each).",
          zh:"把辛拉面的汤去掉、做成泡菜炒面的产品。芝麻油炒制的泡菜酱汁配泡菜与青江菜配料，面条沿用辛拉面的圆面。137g、545kcal、钠1,450mg。2025年11月24日起易买得独家限量销售，四包4,880韩元（每包1,220韩元）。",
          ja:"シンラーメンからスープを抜き、キムチ炒めに作り直した汁なし麺。ごま油で炒めたキムチペーストの液状ソースに、キムチと青梗菜のフレークを合わせ、麺はシンラーメンと同じ丸麺。137g・545kcal・ナトリウム1,450mg。2025年11月24日からイーマート限定で販売、4袋4,880ウォン（1袋1,220ウォン）。",
          th:"ชินรามยอนแบบไม่มีน้ำซุป ทำเป็นบะหมี่ผัดกิมจิ ซอสกิมจิผัดน้ำมันงาใส่ผักกาดเขียวและกิมจิอบแห้ง เส้นกลมแบบเดียวกับชินรามยอน 137 กรัม 545 กิโลแคลอรี โซเดียม 1,450 มก. ขายเฉพาะอีมาร์ทตั้งแต่ 24 พ.ย. 2025 สี่ห่อ 4,880 วอน",
          vi:"Shin Ramyun bỏ nước dùng, làm lại thành mì xào kimchi. Sốt kimchi xào dầu mè kèm vụn kimchi và cải thìa, sợi mì tròn như Shin. 137 g, 545 kcal, natri 1.450 mg. Bán độc quyền tại Emart từ 24/11/2025, 4 gói 4.880 won.",
          es:"Shin Ramyun sin caldo, rehecho como fideo salteado de kimchi. Salsa de pasta de kimchi salteada en aceite de sésamo con copos de kimchi y bok choy, sobre el mismo fideo redondo de Shin. 137 g, 545 kcal, 1.450 mg de sodio. Exclusivo de Emart desde el 24/11/2025, cuatro sobres por 4.880 wones."},
    points:{
      ko:["참기름에 볶은 김치 페이스트 액상소스", "김치·청경채 플레이크로 씹는 맛", "137g 545kcal·나트륨 1,450mg"],
      en:["Sesame-fried kimchi paste sauce", "Kimchi and bok choy flakes for texture", "137 g, 545 kcal, 1,450 mg sodium"]},
    reviews:[
      {u:"김치볶음러", s:5, sp:3, t:{ko:"볶음김치 향이 진하고 참기름이 고소해요. 불닭보다 훨씬 익숙한 매운맛.",en:"Deep fried-kimchi aroma with nutty sesame — a far more familiar heat than Buldak."}},
      {u:"이마트단골", s:4, sp:3, t:{ko:"한정판이라 아쉬워요. 정식으로 계속 나왔으면.",en:"Shame it is limited — I wish it stayed on shelves."}},
      {u:"자취요리사", s:4, sp:3, t:{ko:"집 김치 조금 넣으면 훨씬 좋아요. 소스만으로도 충분히 맛있어요.",en:"A little real kimchi lifts it; the sauce alone is already good."}}]
  },
  {
    id:"shin-superstar-cup", name:{ko:"신라면 슈퍼스타컵",en:"Shin Ramyun Superstar Cup"}, brand:{ko:"농심",en:"Nongshim"},
    cat:"soup", formats:["cup"],
    posterUrl:"images/shin-superstar-cup.jpg",
    posterFrom:"이마트 에브리데이 제품컷",
    tone:"#4A2C82",
    taste:{heat:4, salt:4, savor:4, nutty:2, sweet:2, body:3, noodle:2, arom:3},
    price:{"bag":null, "cup":1063},
    releasedAt:"2025-12-01",
    desc:{ko:"넷플릭스 애니메이션 '케이팝 데몬 헌터스'의 루미를 앞세운 신라면 콜라보 소컵. 신라면 국물 그대로에 65g으로 작게 담았다. 65g 280kcal·나트륨 1,250mg. 2025년 12월 1일 출시, 이마트 6입 6,380원(개당 1,063원).",
          en:"A small Shin Ramyun cup fronted by Rumi from the Netflix animation KPop Demon Hunters. The usual Shin broth, packed small at 65 g. 65 g, 280 kcal, 1,250 mg sodium. Released 1 December 2025; ₩6,380 for six at Emart (₩1,063 each).",
          zh:"以Netflix动画《KPop 猎魔女团》的Rumi为主角的辛拉面联名小杯。保留辛拉面汤底，份量缩小到65g。65g、280kcal、钠1,250mg。2025年12月1日上市，易买得六杯6,380韩元（每杯1,063韩元）。",
          ja:"Netflixアニメ『KPop Demon Hunters』のルミを起用したシンラーメンのコラボ小カップ。シンラーメンのスープはそのままに65gへ小型化。65g・280kcal・ナトリウム1,250mg。2025年12月1日発売、イーマート6個6,380ウォン（1個1,063ウォン）。",
          th:"ถ้วยเล็กชินรามยอนคอลแล็บกับอนิเมชัน Netflix เรื่อง KPop Demon Hunters ที่มีรูมีเป็นพรีเซนเตอร์ น้ำซุปชินรามยอนแบบเดิมแต่ย่อเหลือ 65 กรัม 280 กิโลแคลอรี โซเดียม 1,250 มก. วางขาย 1 ธ.ค. 2025 อีมาร์ท 6 ถ้วย 6,380 วอน",
          vi:"Cốc nhỏ Shin Ramyun hợp tác với nhân vật Rumi trong phim hoạt hình Netflix KPop Demon Hunters. Vẫn nước dùng Shin, thu nhỏ còn 65 g. 65 g, 280 kcal, natri 1.250 mg. Ra mắt 1/12/2025, Emart 6 cốc 6.380 won.",
          es:"Vaso pequeño de Shin Ramyun con Rumi, de la animación de Netflix KPop Demon Hunters. El mismo caldo de Shin, en 65 g. 65 g, 280 kcal, 1.250 mg de sodio. Lanzado el 1/12/2025; 6.380 wones por seis en Emart."},
    points:{
      ko:["케이팝 데몬 헌터스 루미 콜라보 패키지", "65g 소컵이라 간식으로 딱", "65g 280kcal·나트륨 1,250mg"],
      en:["KPop Demon Hunters Rumi collaboration pack", "A 65 g small cup — built for a snack", "65 g, 280 kcal, 1,250 mg sodium"]},
    reviews:[
      {u:"굿즈헌터", s:5, sp:4, t:{ko:"패키지가 예뻐서 모으는 재미가 있어요. 맛은 신라면 그대로.",en:"The packaging is the draw; the taste is plain Shin."}},
      {u:"소컵파", s:4, sp:4, t:{ko:"양이 적어서 야식보다는 간식이에요.",en:"Small enough that it is a snack, not a late meal."}},
      {u:"면치기장인", s:4, sp:4, t:{ko:"6입 사면 개당 1,000원대라 부담 없어요.",en:"Buying six brings it to about ₩1,000 a cup."}}]
  },
  {
    id:"cj-seup-kimchi", name:{ko:"습 김치볶음면",en:"Seup Kimchi Stir-fried Noodle"}, brand:{ko:"CJ제일제당",en:"CJ CheilJedang"},
    cat:"stir", formats:["bag"],
    posterUrl:"images/cj-seup-kimchi.jpg",
    posterFrom:"이마트 에브리데이 제품컷",
    tone:"#B3241F",
    taste:{heat:5, salt:4, savor:4, nutty:3, sweet:2, body:3, noodle:3, arom:4},
    price:{"bag":1495, "cup":null},
    desc:{ko:"CJ제일제당의 매운맛 브랜드 '습'이 라면으로 나온 제품. 진짜 김치를 갈아 넣은 소스에 비비고김치의 32배에 달하는 매운맛을 냈고, 참깨·김 고명을 따로 붙였다. 제조는 나면이 맡았다. 147.2g 580kcal·나트륨 1,600mg. 이마트·SSG닷컴 단독으로 4입 5,980원(봉당 1,495원)에 판매한다.",
          en:"The instant-noodle entry from CJ CheilJedang's hot 'Seup' brand. The sauce uses ground real kimchi and hits roughly 32 times the heat of Bibigo kimchi, with sesame and seaweed toppings on the side; Namyeon manufactures it. 147.2 g, 580 kcal, 1,600 mg sodium. Emart and SSG only, ₩5,980 for four (₩1,495 each).",
          zh:"CJ第一制糖辣味品牌“습”推出的方便面。酱汁用真泡菜磨制，辣度约为必品阁泡菜的32倍，另附芝麻与紫菜配料，由罗面代工。147.2g、580kcal、钠1,600mg。易买得与SSG独家销售，四包5,980韩元（每包1,495韩元）。",
          ja:"CJ第一製糖の辛味ブランド「スプ」の即席麺。本物のキムチをすりおろしたソースで、ビビゴキムチの約32倍の辛さ。ごまと海苔のトッピング付きで、製造はナミョン。147.2g・580kcal・ナトリウム1,600mg。イーマートとSSG限定、4袋5,980ウォン（1袋1,495ウォン）。",
          th:"บะหมี่จากแบรนด์เผ็ด 'ซือบ' ของ CJ เชอิลเจดัง ซอสใช้กิมจิจริงบด ความเผ็ดราว 32 เท่าของกิมจิ Bibigo แถมงาและสาหร่าย ผลิตโดยนา-มยอน 147.2 กรัม 580 กิโลแคลอรี โซเดียม 1,600 มก. ขายเฉพาะอีมาร์ทและ SSG 4 ห่อ 5,980 วอน",
          vi:"Mì ăn liền của thương hiệu cay 'Seup' thuộc CJ CheilJedang. Sốt dùng kimchi thật xay, độ cay gấp khoảng 32 lần kimchi Bibigo, kèm mè và rong biển; Namyeon sản xuất. 147,2 g, 580 kcal, natri 1.600 mg. Chỉ bán ở Emart và SSG, 4 gói 5.980 won.",
          es:"El fideo instantáneo de la marca picante 'Seup' de CJ CheilJedang. La salsa lleva kimchi real triturado y alcanza unas 32 veces el picante del kimchi Bibigo, con sésamo y alga aparte; lo fabrica Namyeon. 147,2 g, 580 kcal, 1.600 mg de sodio. Solo en Emart y SSG, 5.980 wones por cuatro."},
    points:{
      ko:["진짜 김치를 갈아 넣은 소스", "비비고김치 32배 매운맛", "147.2g 580kcal·나트륨 1,600mg"],
      en:["Sauce built on ground real kimchi", "About 32× the heat of Bibigo kimchi", "147.2 g, 580 kcal, 1,600 mg sodium"]},
    reviews:[
      {u:"매운맛연구소", s:5, sp:5, t:{ko:"김치 향이 진하고 확실히 매워요. 불닭보다 김치 맛이 앞서요.",en:"Real kimchi aroma and properly hot — kimchi leads over Buldak."}},
      {u:"습시리즈팬", s:4, sp:5, t:{ko:"습김치 좋아하면 만족해요. 참깨·김 고명이 포인트.",en:"If you like Seup kimchi you will like this; the sesame and seaweed top it off."}},
      {u:"이마트단골", s:4, sp:5, t:{ko:"4입 5,980원이면 자주 사게 돼요.",en:"At ₩5,980 for four it becomes a repeat buy."}}]
  },
  {
    id:"ottogi-ttaengcho-cream", name:{ko:"콕콕콕 땡초크림파스타",en:"Kok Kok Kok Ttaengcho Cream Pasta"}, brand:{ko:"오뚜기",en:"Ottogi"},
    cat:"stir", formats:["cup"],
    posterUrl:"images/ottogi-ttaengcho-cream.jpg",
    posterFrom:"SSG 제품컷",
    tone:"#3F7A3A",
    taste:{heat:4, salt:3, savor:4, nutty:2, sweet:2, body:4, noodle:3, arom:4},
    price:{"bag":null, "cup":2200},
    releasedAt:"2025-10-21",
    desc:{ko:"콕콕콕 컵라면에 청양고추와 생크림을 얹은 비국물 파스타. 청양고추추출물 0.05%와 생크림분말 10%가 들어가 알싸함과 느끼함이 같이 온다. 100g 450kcal·나트륨 1,000mg. 세븐일레븐 단독 판매로, 2026년 9월 행사 기준 2,200원이다.",
          en:"A no-broth pasta cup from the Kok Kok Kok line, with Cheongyang chili and fresh cream. It carries 0.05% Cheongyang chili extract and 10% cream powder, so a sharp sting arrives with the richness. 100 g, 450 kcal, 1,000 mg sodium. Seven-Eleven only; ₩2,200 as of the September 2026 listing.",
          zh:"在“콕콕콕”杯面上加入青阳辣椒与鲜奶油的干拌意面。含青阳辣椒提取物0.05%、鲜奶油粉10%，辣与浓一起出现。100g、450kcal、钠1,000mg。7-Eleven独家，2026年9月标价2,200韩元。",
          ja:"コッコッコッのカップ麺にチョンヤン唐辛子と生クリームを合わせた汁なしパスタ。チョンヤン唐辛子エキス0.05%、生クリームパウダー10%で、ピリ辛とコクが同時に来る。100g・450kcal・ナトリウム1,000mg。セブン-イレブン限定で、2026年9月時点2,200ウォン。",
          th:"พาสต้าถ้วยแบบไม่มีน้ำซุปจากไลน์คกคกคก ใส่พริกชองยางและครีมสด มีสารสกัดพริกชองยาง 0.05% และผงครีม 10% ให้ทั้งความเผ็ดและความมัน 100 กรัม 450 กิโลแคลอรี โซเดียม 1,000 มก. ขายเฉพาะเซเว่นฯ ราคา 2,200 วอน ณ ก.ย. 2026",
          vi:"Mì ý cốc không nước dùng của dòng Kok Kok Kok, thêm ớt Cheongyang và kem tươi. Có 0,05% chiết xuất ớt Cheongyang và 10% bột kem, nên vị cay và béo đến cùng lúc. 100 g, 450 kcal, natri 1.000 mg. Chỉ bán ở Seven-Eleven, 2.200 won (9/2026).",
          es:"Pasta en vaso sin caldo de la línea Kok Kok Kok, con chile Cheongyang y nata. Lleva 0,05% de extracto de chile Cheongyang y 10% de nata en polvo, así que el picor llega junto a la cremosidad. 100 g, 450 kcal, 1.000 mg de sodio. Solo en Seven-Eleven, 2.200 wones (septiembre de 2026)."},
    points:{
      ko:["청양고추추출물 0.05%의 알싸함", "생크림분말 10%로 느끼하게", "100g 450kcal·나트륨 1,000mg"],
      en:["0.05% Cheongyang chili extract for the sting", "10% cream powder for richness", "100 g, 450 kcal, 1,000 mg sodium"]},
    reviews:[
      {u:"느끼매콤", s:5, sp:4, t:{ko:"느끼한데 청양고추가 잡아줘요. 물을 조금 남기고 비비면 딱 좋아요.",en:"Rich, but the chili reins it in — leave a splash of water when you mix."}},
      {u:"세븐단골", s:4, sp:4, t:{ko:"2,200원이면 한 끼로 괜찮아요. 전자레인지로 돌리면 더 꾸덕해요.",en:"At ₩2,200 it is a solid meal; microwaving makes it thicker."}},
      {u:"파스타러버", s:4, sp:4, t:{ko:"콕콕콕 스파게티보다 크림 맛이 확실해요.",en:"The cream is much clearer here than in the Kok Kok Kok spaghetti."}}]
  },
  {
    id:"harim-dak-kalguksu", name:{ko:"하림 닭칼국수",en:"Harim Chicken Kalguksu"}, brand:{ko:"하림",en:"Harim"},
    cat:"soup", formats:["bag"],
    posterUrl:"images/harim-dak-kalguksu.jpg",
    posterFrom:"홈플러스 제품컷",
    tone:"#6E7A54",
    taste:{heat:1, salt:4, savor:4, nutty:3, sweet:1, body:4, noodle:3, arom:2},
    price:{"bag":1135, "cup":null},
    releasedAt:"2026-02",
    desc:{ko:"닭 육수의 진한 맛을 앞세운 칼국수 라면. 닭 엑기스에 대파·당근·표고 건더기를 넣고, 저당으로 만들었다. 117g 515kcal·나트륨 1,640mg. 2026년 2월 출시, 4입 4,540원(봉당 1,135원)부터.",
          en:"A kalguksu noodle built on deep chicken broth: chicken extract with scallion, carrot and shiitake pieces, made low in sugar. 117 g, 515 kcal, 1,640 mg sodium. Released February 2026; from ₩4,540 for four packs (₩1,135 each).",
          zh:"以浓郁鸡高汤为主打的刀削面方便面。鸡汤提取物配上大葱、胡萝卜、香菇配料，并做成低糖。117g、515kcal、钠1,640mg。2026年2月上市，四包4,540韩元起（每包1,135韩元）。",
          ja:"鶏だしの濃さを前面に出したカルグクス麺。鶏エキスに長ねぎ・にんじん・しいたけの具を合わせ、低糖で仕上げた。117g・515kcal・ナトリウム1,640mg。2026年2月発売、4袋4,540ウォンから（1袋1,135ウォン）。",
          th:"บะหมี่คัลกุกซูที่เน้นน้ำซุปไก่เข้มข้น ใส่ผงไก่พร้อมต้นหอม แครอท และเห็ดชิอิตาเกะ ทำแบบน้ำตาลต่ำ 117 กรัม 515 กิโลแคลอรี โซเดียม 1,640 มก. วางขาย ก.พ. 2026 เริ่ม 4 ห่อ 4,540 วอน",
          vi:"Mì kalguksu với nước dùng gà đậm. Nước cốt gà kèm hành lá, cà rốt và nấm hương, làm ít đường. 117 g, 515 kcal, natri 1.640 mg. Ra mắt tháng 2/2026, từ 4.540 won cho 4 gói.",
          es:"Fideo kalguksu con caldo de pollo intenso: extracto de pollo con cebolleta, zanahoria y shiitake, bajo en azúcar. 117 g, 515 kcal, 1.640 mg de sodio. Lanzado en febrero de 2026, desde 4.540 wones por cuatro."},
    points:{
      ko:["닭 엑기스로 낸 진한 국물", "대파·당근·표고 건더기", "117g 515kcal·나트륨 1,640mg"],
      en:["Deep broth built on chicken extract", "Scallion, carrot and shiitake pieces", "117 g, 515 kcal, 1,640 mg sodium"]},
    reviews:[
      {u:"닭육수파", s:5, sp:1, t:{ko:"국물이 진하고 깔끔해요. 밥 말아 먹으면 딱.",en:"Deep, clean chicken broth — perfect with rice."}},
      {u:"아이와함께", s:4, sp:1, t:{ko:"맵지 않아서 아이도 잘 먹어요.",en:"Not spicy, so the kids eat it too."}},
      {u:"칼국수러버", s:4, sp:1, t:{ko:"면이 칼국수처럼 넓적해요. 4입 가격이면 자주 사요.",en:"The noodle is flat like real kalguksu; at that four-pack price I buy it often."}}]
  },
  {
    id:"harim-sagol-ssal", name:{ko:"하림 사골 쌀라면",en:"Harim Sagol Rice Ramyun"}, brand:{ko:"하림",en:"Harim"},
    cat:"soup", formats:["bag"],
    posterUrl:"images/harim-sagol-ssal.jpg",
    posterFrom:"홈플러스 제품컷",
    tone:"#6B4A32",
    taste:{heat:1, salt:3, savor:4, nutty:3, sweet:1, body:4, noodle:3, arom:1},
    price:{"bag":1120, "cup":null},
    releasedAt:"2025-07-16",
    desc:{ko:"사골 국물에 국내산 쌀을 넣어 만든 순한 라면. 사골의 구수한 맛을 살리고 쇠고기·대파·계란 건더기를 올렸다. 116g 515kcal·나트륨 1,540mg. 2025년 7월 출시, 4입 4,480원(봉당 1,120원).",
          en:"A mild ramyun that puts Korean rice into a beef-bone sagol broth. The roasted bone depth carries beef, scallion and egg pieces. 116 g, 515 kcal, 1,540 mg sodium. Released July 2025; ₩4,480 for four packs (₩1,120 each).",
          zh:"在牛骨汤里加入韩国产大米制成的温和拉面。突出牛骨的醇厚，配牛肉、大葱、鸡蛋配料。116g、515kcal、钠1,540mg。2025年7月上市，四包4,480韩元（每包1,120韩元）。",
          ja:"牛骨スープに国産米を加えたまろやかなラーメン。牛骨の香ばしさを生かし、牛肉・長ねぎ・卵の具をのせた。116g・515kcal・ナトリウム1,540mg。2025年7月発売、4袋4,480ウォン（1袋1,120ウォン）。",
          th:"ราเมนรสนุ่มจากน้ำซุปกระดูกวัวใส่ข้าวเกาหลี ให้กลิ่นคั่วของกระดูกพร้อมเนื้อวัว ต้นหอม และไข่ 116 กรัม 515 กิโลแคลอรี โซเดียม 1,540 มก. วางขาย ก.ค. 2025 4 ห่อ 4,480 วอน",
          vi:"Mì ramyun nhẹ với gạo Hàn Quốc trong nước dùng xương bò. Vị xương rang bùi đi cùng thịt bò, hành lá và trứng. 116 g, 515 kcal, natri 1.540 mg. Ra mắt 7/2025, 4 gói 4.480 won.",
          es:"Ramyun suave con arroz coreano en un caldo de hueso de res. El fondo tostado lleva carne, cebolleta y huevo. 116 g, 515 kcal, 1.540 mg de sodio. Lanzado en julio de 2025; 4.480 wones por cuatro."},
    points:{
      ko:["사골 국물의 구수한 맛", "국내산 쌀을 넣은 부드러운 면", "116g 515kcal·나트륨 1,540mg"],
      en:["Roasted beef-bone depth", "Korean rice in a soft noodle", "116 g, 515 kcal, 1,540 mg sodium"]},
    reviews:[
      {u:"해장러", s:5, sp:1, t:{ko:"맵지 않고 구수해서 아침에 좋아요.",en:"No heat, just savoury depth — good in the morning."}},
      {u:"쌀라면팬", s:4, sp:1, t:{ko:"면이 부드럽고 국물이 담백해요.",en:"Soft noodle and a clean broth."}},
      {u:"자취요리사", s:4, sp:1, t:{ko:"깍두기랑 먹으면 딱이에요. 4입 가격도 착해요.",en:"Perfect with kkakdugi, and the four-pack price is kind."}}]
  },
  {
    id:"ottogi-chik-naengmyeon", name:{ko:"오뚜기 칡냉면",en:"Ottogi Chik Naengmyeon"}, brand:{ko:"오뚜기",en:"Ottogi"},
    cat:"mix", formats:["bag"],
    posterUrl:"images/ottogi-chik-naengmyeon.jpg",
    posterFrom:"에누리 상품 제품컷",
    tone:"#D9A400",
    taste:{heat:2, salt:4, savor:3, nutty:2, sweet:3, body:3, noodle:4, arom:3},
    price:{"bag":8000, "cup":null},
    releasedAt:"2026-05-22",
    desc:{ko:"국내산 칡을 넣어 탄탄하게 뽑은 칡면발에 비빔장과 육수를 함께 담은 2인분 냉면. 물에 헹궈 비비거나 육수를 부어 물냉면으로 먹는다. 982g(491g당 520kcal·나트륨 2,220mg). 2026년 5월 22일 출시, 3개 24,000원(개당 8,000원)에 판매한다.",
          en:"A two-serving naengmyeon with chewy noodles made with Korean arrowroot, plus both a bibim sauce and broth. Rinse and mix, or pour the broth for mul-naengmyeon. 982 g (520 kcal and 2,220 mg sodium per 491 g serving). Released 22 May 2026; ₩24,000 for three packs (₩8,000 each).",
          zh:"加入韩国产葛根制成弹韧面条的双人份冷面，同时附拌酱与汤水。可水洗后拌食，也可加汤做水冷面。982g（每491g 520kcal、钠2,220mg）。2026年5月22日上市，三包24,000韩元（每包8,000韩元）。",
          ja:"国産葛入りで弾力のある麺に、ビビンタレとスープを添えた2人分冷麺。水で洗って和えるか、スープを注いで水冷麺に。982g（491g当たり520kcal・ナトリウム2,220mg）。2026年5月22日発売、3袋24,000ウォン（1袋8,000ウォン）。",
          th:"แฮงมยอนสองที่ ใส่กุดจีนเกาหลีให้เส้นแน่น พร้อมซอสคลุกและน้ำซุป ล้างน้ำแล้วคลุกหรือเติมน้ำซุปก็ได้ 982 กรัม (491 กรัม 520 กิโลแคลอรี โซเดียม 2,220 มก.) วางขาย 22 พ.ค. 2026 สามห่อ 24,000 วอน",
          vi:"Naengmyeon 2 phần với sợi mì dai làm từ sắn dây Hàn Quốc, kèm sốt trộn và nước dùng. Rửa rồi trộn, hoặc chan nước dùng. 982 g (520 kcal và 2.220 mg natri mỗi 491 g). Ra mắt 22/5/2026, 3 gói 24.000 won.",
          es:"Naengmyeon para dos con fideo firme de kuzu coreano, salsa para mezclar y caldo. Se aclara y se mezcla, o se añade el caldo. 982 g (520 kcal y 2.220 mg de sodio por 491 g). Lanzado el 22/5/2026; 24.000 wones por tres."},
    points:{
      ko:["국내산 칡을 넣은 탄탄한 면발", "비빔장과 육수를 함께 담아 두 가지로", "491g당 520kcal·나트륨 2,220mg"],
      en:["Firm noodle with Korean arrowroot", "Bibim sauce and broth both included", "520 kcal, 2,220 mg sodium per 491 g"]},
    reviews:[
      {u:"냉면덕후", s:4, sp:3, t:{ko:"면이 진짜 쫄깃해요. 비빔으로 먹는 게 제일 맛있어요.",en:"The noodle is properly chewy; bibim style is the best way."}},
      {u:"여름라면", s:4, sp:3, t:{ko:"육수를 넣으면 시원하고 비빔은 진해요. 취향대로 골라요.",en:"Broth makes it cooling, bibim makes it bold — pick your mood."}},
      {u:"집밥러", s:4, sp:3, t:{ko:"2인분이라 둘이 먹기 좋아요. 오이·계란 올리면 완성.",en:"Two servings suit a pair; cucumber and egg finish it."}}]
  },
  {
    id:"ottogi-jjol-naengmyeon", name:{ko:"오뚜기 쫄냉면",en:"Ottogi Jjol Naengmyeon"}, brand:{ko:"오뚜기",en:"Ottogi"},
    cat:"mix", formats:["bag"],
    posterUrl:"images/ottogi-jjol-naengmyeon.jpg",
    posterFrom:"에누리 상품 제품컷",
    tone:"#E0B400",
    taste:{heat:2, salt:3, savor:3, nutty:2, sweet:3, body:3, noodle:4, arom:3},
    price:{"bag":7750, "cup":null},
    releasedAt:"2026-05-22",
    desc:{ko:"쫄면 사리로 만든 2인분 냉면. 쫄면의 굵고 쫄깃한 면에 시원한 육수와 비빔장을 함께 담아, 물냉면과 비빔면 사이에서 고를 수 있다. 1.46kg(523g당 565kcal·나트륨 2,410mg). 2026년 5월 22일 출시, 2개 15,500원(개당 7,750원)부터.",
          en:"A two-serving naengmyeon built on jjolmyeon noodles: thick and springy, with chilled broth and bibim sauce alongside so you can go either way. 1.46 kg (565 kcal and 2,410 mg sodium per 523 g serving). Released 22 May 2026; from ₩15,500 for two (₩7,750 each).",
          zh:"用筋道粗面（쫄면）制成的双人份冷面。粗而弹的面条配冰凉汤水与拌酱，可在水冷面与拌冷面之间选择。1.46kg（每523g 565kcal、钠2,410mg）。2026年5月22日上市，两包15,500韩元起（每包7,750韩元）。",
          ja:"チョルミョン麺で作った2人分冷麺。太く弾力のある麺に冷たいスープとビビンタレを添え、水冷麺にもビビン冷麺にもできる。1.46kg（523g当たり565kcal・ナトリウム2,410mg）。2026年5月22日発売、2袋15,500ウォンから（1袋7,750ウォン）。",
          th:"แฮงมยอนสองที่ใช้เส้นจอลมยอนเส้นหนาเหนียว พร้อมน้ำซุปเย็นและซอสคลุก เลือกกินแบบน้ำหรือแบบคลุกก็ได้ 1.46 กก. (523 กรัม 565 กิโลแคลอรี โซเดียม 2,410 มก.) วางขาย 22 พ.ค. 2026 เริ่มสองห่อ 15,500 วอน",
          vi:"Naengmyeon 2 phần dùng sợi jjolmyeon dày và dai, kèm nước dùng lạnh và sốt trộn để chọn kiểu nước hay trộn. 1,46 kg (565 kcal và 2.410 mg natri mỗi 523 g). Ra mắt 22/5/2026, từ 15.500 won cho 2 gói.",
          es:"Naengmyeon para dos con fideo jjolmyeon grueso y elástico, caldo frío y salsa para mezclar, para elegir con caldo o mezclado. 1,46 kg (565 kcal y 2.410 mg de sodio por 523 g). Lanzado el 22/5/2026, desde 15.500 wones por dos."},
    points:{
      ko:["쫄면 사리의 굵고 쫄깃한 면", "육수·비빔장을 모두 담아 두 가지로", "523g당 565kcal·나트륨 2,410mg"],
      en:["Thick, springy jjolmyeon noodle", "Both broth and bibim sauce included", "565 kcal, 2,410 mg sodium per 523 g"]},
    reviews:[
      {u:"쫄면러버", s:5, sp:3, t:{ko:"쫄면 식감이 살아 있어요. 여름에 자주 사게 될 것 같아요.",en:"The jjolmyeon chew really survives — I will buy this all summer."}},
      {u:"냉면덕후", s:4, sp:3, t:{ko:"육수가 시원하고 비빔장은 달짝지근해요.",en:"Chilled broth, and the bibim sauce is sweet-savoury."}},
      {u:"집밥러", s:4, sp:3, t:{ko:"양이 넉넉해요. 겨자 조금 넣으면 더 시원해요.",en:"Generous portions; a little mustard makes it cooler."}}]
  },
  {
    id:"koko-curry-udon", name:{ko:"코코이찌방야 카레우동",en:"CoCo Ichibanya Curry Udon"}, brand:{ko:"농심",en:"Nongshim"},
    cat:"soup", formats:["bag"],
    posterUrl:"images/koko-curry-udon.jpg",
    posterFrom:"농심몰 제품컷",
    tone:"#B4882A",
    taste:{heat:2, salt:4, savor:4, nutty:2, sweet:3, body:4, noodle:4, arom:3},
    price:{"bag":7980, "cup":null},
    releasedAt:"2026-02-13",
    desc:{ko:"카레 전문점 코코이찌방야와 농심이 함께 낸 2인분 카레우동. 카레 3.7%에 카레페이스트 0.17%를 넣은 진한 카레에 굵은 우동면을 말아 먹는다. 782g(391g당 480kcal·나트륨 1,610mg, 한 봉지 전체 960kcal). 2026년 2월 출시, 롯데마트 7,980원.",
          en:"A two-serving curry udon from CoCo Ichibanya and Nongshim. The curry carries 3.7% curry and 0.17% curry paste, poured over thick udon. 782 g (480 kcal and 1,610 mg sodium per 391 g serving; 960 kcal a pack). Released February 2026; ₩7,980 at Lotte Mart.",
          zh:"与咖喱专门店CoCo壱番屋合作的双人份咖喱乌冬。咖喱含3.7%咖喱、0.17%咖喱酱，配粗乌冬面。782g（每391g 480kcal、钠1,610mg，整包960kcal）。2026年2月上市，乐天玛特7,980韩元。",
          ja:"カレー専門店ココイチバンヤと農心が組んだ2人分カレーうどん。カレー3.7%・カレーペースト0.17%の濃いカレーに太いうどんを合わせる。782g（391g当たり480kcal・ナトリウム1,610mg、1袋960kcal）。2026年2月発売、ロッテマート7,980ウォン。",
          th:"คาเรอุดงสองที่จาก CoCo Ichibanya ร่วมกับนงชิม เคอร์รีเข้มข้นมีส่วนผสมเคอร์รี 3.7% และเคอร์รีเพสต์ 0.17% กับเส้นอุดงหนา 782 กรัม (391 กรัม 480 กิโลแคลอรี โซเดียม 1,610 มก. ทั้งถุง 960 กิโลแคลอรี) วางขาย ก.พ. 2026 โลต้ามาร์ท 7,980 วอน",
          vi:"Cà ri udon 2 phần của CoCo Ichibanya và Nongshim. Cà ri đậm với 3,7% bột cà ri và 0,17% sốt cà ri, ăn cùng udon sợi dày. 782 g (480 kcal và 1.610 mg natri mỗi 391 g; cả gói 960 kcal). Ra mắt tháng 2/2026, Lotte Mart 7.980 won.",
          es:"Curry udon para dos de CoCo Ichibanya y Nongshim. El curry lleva 3,7% de curry y 0,17% de pasta de curry, con udon grueso. 782 g (480 kcal y 1.610 mg de sodio por 391 g; 960 kcal el paquete). Lanzado en febrero de 2026; 7.980 wones en Lotte Mart."},
    points:{
      ko:["코코이찌방야 카레를 그대로", "굵은 우동면에 진한 카레", "391g당 480kcal·나트륨 1,610mg"],
      en:["CoCo Ichibanya curry, straight up", "Thick udon under a deep curry", "480 kcal, 1,610 mg sodium per 391 g"]},
    reviews:[
      {u:"카레덕후", s:5, sp:2, t:{ko:"카레 맛이 진짜 코코이치 맛이에요. 우동이랑 잘 어울려요.",en:"The curry really tastes like CoCo Ichibanya, and it suits udon."}},
      {u:"집밥러", s:4, sp:2, t:{ko:"2인분이라 둘이 먹기 좋아요. 밥 추가하면 카레밥도 돼요.",en:"Two servings suit a pair; add rice and the sauce makes curry rice."}},
      {u:"편의점탐험", s:4, sp:2, t:{ko:"전자레인지 1분 30초면 카레가 따뜻해져요. 간편해요.",en:"Ninety seconds in the microwave warms the curry; very easy."}}]
  },
  {
    id:"ottogi-chamkkae-bigcup", name:{ko:"오뚜기 참깨라면 큰컵",en:"Ottogi Chamkkae Ramyun Big Cup"}, brand:{ko:"오뚜기",en:"Ottogi"},
    cat:"soup", formats:["cup"],
    posterUrl:"images/ottogi-chamkkae-bigcup.jpg",
    posterFrom:"이마트 에브리데이 제품컷",
    tone:"#E3B21A",
    taste:{heat:1, salt:4, savor:5, nutty:4, sweet:2, body:4, noodle:3, arom:2},
    price:{"bag":null, "cup":1550},
    desc:{ko:"참깨라면을 110g 큰컵으로 담은 제품. 볶은 참깨와 계란 블럭이 들어가 고소한 국물이 진하고, 전자레인지 2분(1,000W)이면 완성된다. 110g 505kcal·나트륨 1,590mg. 이마트 에브리데이 1,550원.",
          en:"Chamkkae Ramyun in a 110 g big cup: roasted sesame and an egg block make the broth deep and nutty, and 1,000 W microwaving finishes it in two minutes. 110 g, 505 kcal, 1,590 mg sodium. ₩1,550 at Emart Everyday.",
          zh:"把芝麻拉面装进110g大杯。炒芝麻与鸡蛋块让汤头浓厚，微波1,000W两分钟即可。110g、505kcal、钠1,590mg。易买得每日1,550韩元。",
          ja:"ゴマラーメンを110gの大カップに。炒りごまと卵ブロックでコクのあるスープになり、電子レンジ1,000Wで2分。110g・505kcal・ナトリウム1,590mg。イーマートエブリデイ1,550ウォン。",
          th:"ชัมเกรามยอนในถ้วยใหญ่ 110 กรัม งาคั่วและไข่ก้อนทำให้ซุปเข้มมัน ไมโครเวฟ 1,000 วัตต์ 2 นาทีก็พร้อม 110 กรัม 505 กิโลแคลอรี โซเดียม 1,590 มก. อีมาร์ทเอฟรี่เดย์ 1,550 วอน",
          vi:"Chamkkae Ramyun bản cốc lớn 110 g: mè rang và khối trứng làm nước dùng đậm bùi, lò vi sóng 1.000 W chỉ 2 phút. 110 g, 505 kcal, natri 1.590 mg. Emart Everyday 1.550 won.",
          es:"Chamkkae Ramyun en vaso grande de 110 g: sésamo tostado y un bloque de huevo dan un caldo profundo, y el microondas a 1.000 W lo termina en dos minutos. 110 g, 505 kcal, 1.590 mg de sodio. 1.550 wones en Emart Everyday."},
    points:{
      ko:["볶은 참깨와 계란 블럭", "전자레인지 2분이면 완성", "110g 505kcal·나트륨 1,590mg"],
      en:["Roasted sesame and an egg block", "Two minutes in the microwave", "110 g, 505 kcal, 1,590 mg sodium"]},
    reviews:[
      {u:"참깨러버", s:5, sp:1, t:{ko:"고소한 국물이 최고예요. 참기름 한 방울 더 넣으면 완벽.",en:"That nutty broth is the point; a drop of sesame oil makes it perfect."}},
      {u:"든든한끼", s:4, sp:1, t:{ko:"110g이라 한 끼로 충분해요.",en:"At 110 g it is a full meal."}},
      {u:"전자레인지러", s:4, sp:1, t:{ko:"전자레인지로 돌리면 면이 확실히 낫습니다.",en:"Microwaving it clearly improves the noodle."}}]
  },
  {
    id:"ottogi-chamkkaeran-bokki", name:{ko:"콕콕콕 참깨란볶이",en:"Ottogi Kokkokkok Chamkkaeran Bokki"}, brand:{ko:"오뚜기",en:"Ottogi"},
    cat:"stir", formats:["cup"],
    posterUrl:"images/ottogi-chamkkaeran.jpg",
    posterFrom:"오뚜기몰 제품컷",
    tone:"#1F7A4D",
    taste:{heat:3, salt:2, savor:5, nutty:5, sweet:3, body:4, noodle:3, arom:3},
    price:{"bag":null, "cup":2300},
    desc:{ko:"참깨라면의 고소함을 볶음면으로 옮긴 2026년 8월 신제품. 노른자 풍미를 담은 별첨 계란맛 소스를 넣어 꾸덕하게 비벼 먹는다. 110g 500kcal·나트륨 880mg. 편의점 2,300원, 오뚜기몰 2,380원.",
          en:"An August 2026 stir-fried spin on Chamkkae Ramyun, finished with a separate egg-yolk sauce for a thick, nutty bite. 110 g, 500 kcal, 880 mg sodium. ₩2,300 at convenience stores, ₩2,380 on Ottogi Mall.",
          zh:"把芝麻拉面的浓香做成拌炒面的2026年8月新品。另附蛋黄风味鸡蛋酱，拌得浓稠。110g、500kcal、钠880mg。便利店2,300韩元，不倒翁商城2,380韩元。",
          ja:"ゴマラーメンの香ばしさを炒め麺にした2026年8月の新商品。黄身風味の別添たまごソースで濃厚に和える。110g・500kcal・ナトリウム880mg。コンビニ2,300ウォン、オットギモール2,380ウォン。",
          th:"บะหมี่ผัดรุ่นใหม่เดือนสิงหาคม 2026 ที่ยกความหอมของชัมเกรามยอนมา พร้อมซอสไข่แดงแยกซองให้คลุกได้ข้น 110 กรัม 500 กิโลแคลอรี โซเดียม 880 มก. ร้านสะดวกซื้อ 2,300 วอน ออตโตกิมอล 2,380 วอน",
          vi:"Mì trộn ra mắt tháng 8/2026 lấy vị bùi của Chamkkae Ramyun, thêm sốt lòng đỏ trứng riêng để trộn đặc. 110 g, 500 kcal, natri 880 mg. Cửa hàng tiện lợi 2.300 won, Ottogi Mall 2.380 won.",
          es:"Versión salteada de Chamkkae Ramyun lanzada en agosto de 2026, con una salsa aparte de yema de huevo que la deja espesa. 110 g, 500 kcal, 880 mg de sodio. 2.300 wones en tiendas de conveniencia, 2.380 en Ottogi Mall."},
    points:{
      ko:["참깨·계란 풍미가 살아 있는 꾸덕한 볶음면", "전자레인지 4분(1,000W) 복작복작 조리", "110g 500kcal·나트륨 880mg"],
      en:["Thick stir-fried noodles built on sesame and egg yolk", "Four minutes in a 1,000 W microwave", "110 g, 500 kcal, 880 mg sodium"]},
    reviews:[
      {u:"참깨러버", s:4, sp:3, t:{ko:"참깨라면의 고소함이 볶음면에서도 살아 있어요. 계란 소스가 포인트.",en:"The sesame depth survives the stir-fry; the egg sauce makes it."}},
      {u:"꾸덕파", s:4, sp:3, t:{ko:"물을 적게 넣고 돌리면 진짜 꾸덕해져요. 2,300원 값은 해요.",en:"Less water in the microwave and it goes properly thick. Worth ₩2,300."}},
      {u:"야식탐험가", s:4, sp:3, t:{ko:"볶음면인데 나트륨이 880mg이라 부담이 덜해요.",en:"A stir-fried cup with only 880 mg sodium — lighter than expected."}}]
  },
  {
    id:"harim-hula", name:{ko:"하림 훌라면",en:"Harim Hula Ramyun"}, brand:{ko:"하림",en:"Harim"},
    cat:"soup", formats:["bag"],
    posterUrl:"images/harim-hula.jpg",
    posterFrom:"더미식 공식몰 제품컷",
    releasedAt:"2026-06-19",
    tone:"#C81E28",
    taste:{heat:3, salt:4, savor:4, nutty:2, sweet:1, body:4, noodle:3, arom:3},
    price:{"bag":1060, "cup":null},
    desc:{ko:"하와이 H마트에서 먼저 팔린 뒤 2026년 6월 19일 국내에 정식 출시된 봉지면. 소고기·닭 육수로 낸 진한 국물과 닭육수로 반죽한 면이 특징이다. 112g 485kcal·나트륨 1,750mg. 4입 4,230원(개당 약 1,060원).",
          en:"First sold at H Mart in Hawaii, then launched in Korea on 19 June 2026. Deep beef-and-chicken broth with noodles kneaded in chicken stock. 112 g, 485 kcal, 1,750 mg sodium. Four-pack from ₩4,230 (about ₩1,060 each).",
          zh:"先在美国夏威夷H Mart上市，2026年6月19日在韩国正式推出的袋面。牛骨与鸡骨熬出的浓汤，面里和了鸡汤。112g、485kcal、钠1,750mg。4包4,230韩元（每包约1,060韩元）。",
          ja:"ハワイのHマートで先に売られ、2026年6月19日に韓国で正式発売された袋麺。牛と鶏の出汁の濃いスープに、鶏出汁で練った麺。112g・485kcal・ナトリウム1,750mg。4袋4,230ウォン（1袋約1,060ウォン）。",
          th:"ซองที่ขายที่ H Mart ฮาวายก่อน แล้วเข้าตลาดเกาหลีอย่างเป็นทางการเมื่อ 19 มิถุนายน 2026 น้ำซุปเนื้อวัวและไก่เข้มข้น เส้นนวดด้วยน้ำซุปไก่ 112 กรัม 485 กิโลแคลอรี โซเดียม 1,750 มก. 4 ซอง 4,230 วอน (ซองละประมาณ 1,060 วอน)",
          vi:"Bán gói bán tại H Mart Hawaii trước, rồi chính thức về Hàn Quốc ngày 19/6/2026. Nước dùng bò và gà đậm, sợi mì nhào với nước luộc gà. 112 g, 485 kcal, natri 1.750 mg. 4 gói 4.230 won (khoảng 1.060 won/gói).",
          es:"Primero se vendió en H Mart de Hawái y llegó a Corea el 19 de junio de 2026. Caldo profundo de res y pollo con fideos amasados en caldo de pollo. 112 g, 485 kcal, 1.750 mg de sodio. Cuatro unidades desde 4.230 wones (unos 1.060 cada una)."},
    points:{
      ko:["소고기·닭 육수의 진한 국물", "닭육수로 반죽한 쫄깃한 면", "112g 485kcal·나트륨 1,750mg"],
      en:["Deep beef-and-chicken broth", "Noodles kneaded in chicken stock", "112 g, 485 kcal, 1,750 mg sodium"]},
    reviews:[
      {u:"하와이교포", s:4, sp:3, t:{ko:"H마트에서 먹던 그 맛이에요. 국물이 확실히 진해요.",en:"The same taste I had at H Mart — the broth is properly deep."}},
      {u:"가성비헌터", s:4, sp:3, t:{ko:"4입 4,230원이면 장인라면보다 훨씬 싸요.",en:"At ₩4,230 for four it undercuts the premium lines by a lot."}},
      {u:"국물파", s:4, sp:3, t:{ko:"매운맛은 중간, 국물에 밥 말면 든든해요.",en:"Medium heat, and rice in the broth makes a full meal."}}]
  },
  {
    id:"harim-hula-cup", name:{ko:"하림 훌라면 컵",en:"Harim Hula Ramyun Cup"}, brand:{ko:"하림",en:"Harim"},
    cat:"soup", formats:["cup"],
    posterUrl:"images/harim-hula-cup.jpg",
    posterFrom:"에누리 제품컷",
    tone:"#D93B2B",
    taste:{heat:3, salt:4, savor:4, nutty:2, sweet:1, body:4, noodle:2, arom:3},
    price:{"bag":null, "cup":2100},
    desc:{ko:"훌라면을 큰컵으로 담은 용기면. 같은 소고기·닭 육수 국물에 가는 유탕면을 썼다. 102g 445kcal·나트륨 1,570mg. 편의점 2,100원.",
          en:"The big-cup Hula Ramyun: the same beef-and-chicken broth with a thin fried noodle. 102 g, 445 kcal, 1,570 mg sodium. ₩2,100 at convenience stores.",
          zh:"把胡拉面装进大杯的杯面。同样的牛骨鸡汤，配上细油炸面。102g、445kcal、钠1,570mg。便利店2,100韩元。",
          ja:"フラーメンの大カップ版。同じ牛と鶏のスープに細めの油揚げ麺。102g・445kcal・ナトリウム1,570mg。コンビニ2,100ウォン。",
          th:"ฮูลารามยอนถ้วยใหญ่ น้ำซุปเนื้อวัวและไก่เหมือนกัน ใช้เส้นทอดเส้นเล็ก 102 กรัม 445 กิโลแคลอรี โซเดียม 1,570 มก. ร้านสะดวกซื้อ 2,100 วอน",
          vi:"Hula Ramyun bản cốc lớn: cùng nước dùng bò-gà với sợi mì chiên nhỏ. 102 g, 445 kcal, natri 1.570 mg. Cửa hàng tiện lợi 2.100 won.",
          es:"Hula Ramyun en vaso grande: el mismo caldo de res y pollo con un fideo frito fino. 102 g, 445 kcal, 1.570 mg de sodio. 2.100 wones en tiendas de conveniencia."},
    points:{
      ko:["봉지와 같은 소고기·닭 육수 국물", "가는 유탕면으로 4분 조리", "102g 445kcal·나트륨 1,570mg"],
      en:["Same beef-and-chicken broth as the bag", "Thin fried noodle, four minutes", "102 g, 445 kcal, 1,570 mg sodium"]},
    reviews:[
      {u:"편의점탐험", s:3, sp:3, t:{ko:"국물은 좋은데 2,100원은 조금 비싸요.",en:"Good broth, but ₩2,100 is a little steep."}},
      {u:"야식탐험가", s:4, sp:3, t:{ko:"2+1 행사할 때 사면 괜찮아요. 국물이 진해요.",en:"Worth it on a 2+1 — the broth is deep."}},
      {u:"매운맛연구소", s:3, sp:3, t:{ko:"맵기는 신라면보다 약해요. 무난한 편.",en:"Milder than Shin; easy going down."}}]
  },
  {
    id:"maeil-double-beef", name:{ko:"따블라면 얼큰소고기맛",en:"Double Ramyun Spicy Beef"}, brand:{ko:"매일식품",en:"Maeil Foods"},
    cat:"soup", formats:["cup"],
    posterUrl:"images/maeil-double-beef.jpg",
    posterFrom:"이마트24 제품컷",
    tone:"#E2431C",
    taste:{heat:4, salt:4, savor:4, nutty:2, sweet:1, body:4, noodle:3, arom:3},
    price:{"bag":null, "cup":2000},
    desc:{ko:"면 두 개를 넣은 대용량 컵라면. 얼큰한 소고기 육수에 고춧가루 향을 더했고, 190g 840kcal·나트륨 4,148mg으로 한 끼 이상의 양이다. 이마트24 2,000원.",
          en:"A double-noodle cup: spicy beef broth with chili, 190 g and 840 kcal (4,148 mg sodium) — more than one meal. ₩2,000 at Emart24.",
          zh:"放两团面的大容量杯面。香辣牛肉汤加辣椒粉香，190g、840kcal、钠4,148mg，超过一餐的量。易买得24 2,000韩元。",
          ja:"麺2玉入りの大容量カップ。辛い牛肉スープに唐辛子の香り。190g・840kcal・ナトリウム4,148mgで一食以上。イーマート24 2,000ウォン。",
          th:"ถ้วยใหญ่ที่ใส่เส้นสองก้อน น้ำซุปเนื้อวัวเผ็ดหอมพริกป่น 190 กรัม 840 กิโลแคลอรี โซเดียม 4,148 มก. มากกว่าหนึ่งมื้อ อีมาร์ท24 2,000 วอน",
          vi:"Cốc cỡ lớn với hai vắt mì: nước dùng bò cay thơm ớt bột, 190 g và 840 kcal (4.148 mg natri) — hơn một bữa. Emart24 2.000 won.",
          es:"Vaso grande con dos porciones de fideo: caldo de res picante con chile, 190 g y 840 kcal (4.148 mg de sodio), más de una comida. 2.000 wones en Emart24."},
    points:{
      ko:["면 2개가 들어간 대용량", "얼큰한 소고기 육수에 고춧가루 향", "190g 840kcal·나트륨 4,148mg"],
      en:["Two noodle blocks in one cup", "Spicy beef broth with chili", "190 g, 840 kcal, 4,148 mg sodium"]},
    reviews:[
      {u:"대식가", s:4, sp:4, t:{ko:"두 명이 나눠 먹어도 될 양이에요. 국물도 칼칼해요.",en:"Enough for two — and the broth has a proper kick."}},
      {u:"야식탐험가", s:3, sp:4, t:{ko:"나트륨이 4,148mg이라 국물은 남기는 게 좋아요.",en:"4,148 mg of sodium, so leave some broth behind."}},
      {u:"가성비헌터", s:4, sp:4, t:{ko:"2,000원에 이 양이면 가성비는 최고예요.",en:"₩2,000 for this much is the best value around."}}]
  },
  {
    id:"maeil-double-jjajang", name:{ko:"따블라면 짜장",en:"Double Ramyun Jjajang"}, brand:{ko:"매일식품",en:"Maeil Foods"},
    cat:"jjajang", formats:["cup"],
    posterUrl:"images/maeil-double-jjajang.jpg",
    posterFrom:"이마트24 제품컷",
    tone:"#3A2A22",
    taste:{heat:1, salt:4, savor:4, nutty:2, sweet:3, body:4, noodle:3, arom:2},
    price:{"bag":null, "cup":2350},
    desc:{ko:"면 두 개를 넣은 대용량 짜장 컵라면. 춘장 소스의 달고 고소한 맛이 중심이고, 232g 1,000kcal·나트륨 2,432mg. 이마트24 2,350원.",
          en:"A double-noodle jjajang cup with a sweet-savoury chunjang sauce. 232 g, 1,000 kcal, 2,432 mg sodium. ₩2,350 at Emart24.",
          zh:"放两团面的大容量炸酱杯面。以春酱酱料的甜香为主，232g、1,000kcal、钠2,432mg。易买得24 2,350韩元。",
          ja:"麺2玉入りの大容量ジャジャンカップ。チュンジャンソースの甘く香ばしい味。232g・1,000kcal・ナトリウム2,432mg。イーマート24 2,350ウォン。",
          th:"ถ้วยจาจังใหญ่สองก้อนเส้น ซอสชุนจังหวานมัน 232 กรัม 1,000 กิโลแคลอรี โซเดียม 2,432 มก. อีมาร์ท24 2,350 วอน",
          vi:"Cốc jjajang cỡ lớn hai vắt mì, sốt chunjang ngọt bùi. 232 g, 1.000 kcal, natri 2.432 mg. Emart24 2.350 won.",
          es:"Vaso de jjajang con dos porciones de fideo y salsa chunjang dulce y sabrosa. 232 g, 1.000 kcal, 2.432 mg de sodio. 2.350 wones en Emart24."},
    points:{
      ko:["면 2개가 들어간 대용량", "춘장 소스의 달고 고소한 맛", "232g 1,000kcal·나트륨 2,432mg"],
      en:["Two noodle blocks in one cup", "Sweet-savoury chunjang sauce", "232 g, 1,000 kcal, 2,432 mg sodium"]},
    reviews:[
      {u:"짜장러", s:4, sp:1, t:{ko:"양이 정말 많아요. 2~3분 불렸다 먹으면 더 좋다는 후기도 있어요.",en:"Huge portion — some say letting it sit two or three minutes improves it."}},
      {u:"대식가", s:4, sp:1, t:{ko:"1,000kcal라 한 끼로는 확실해요.",en:"At 1,000 kcal this is definitely a meal."}},
      {u:"가성비헌터", s:3, sp:1, t:{ko:"2,350원이면 납득해요. 다만 나트륨은 높아요.",en:"₩2,350 is fair, though sodium runs high."}}]
  },
  {
    id:"ottogi-bunsik-kim", name:{ko:"분식집 김라면",en:"Bunsikjip Gim Ramyun"}, brand:{ko:"오뚜기",en:"Ottogi"},
    cat:"soup", formats:["cup"],
    posterUrl:"images/ottogi-bunsik-kim.jpg",
    posterFrom:"CU 상품 이미지",
    tone:"#F2C21B",
    taste:{heat:1, salt:4, savor:4, nutty:3, sweet:1, body:3, noodle:3, arom:2},
    price:{"bag":null, "cup":2000},
    desc:{ko:"분식집 김라면을 용기면으로 낸 제품. 멸치 육수에 김가루를 듬뿍 올린 담백한 국물이 중심이고, 100g 450kcal·나트륨 1,540mg. CU 2,000원.",
          en:"The snack-shop seaweed noodle as a cup: a light anchovy broth piled with shredded laver. 100 g, 450 kcal, 1,540 mg sodium. ₩2,000 at CU.",
          zh:"把小吃店的紫菜拉面做成杯面。鳀鱼汤上撒满紫菜，口味清爽。100g、450kcal、钠1,540mg。CU 2,000韩元。",
          ja:"粉食店の海苔ラーメンをカップに。煮干しスープに海苔をたっぷりのせた淡麗な味。100g・450kcal・ナトリウム1,540mg。CU 2,000ウォン。",
          th:"บะหมี่สาหร่ายสไตล์ร้านบุนซิกในถ้วย น้ำซุปปลาเล็กปลาน้อยโรยสาหร่ายเต็ม 100 กรัม 450 กิโลแคลอรี โซเดียม 1,540 มก. CU 2,000 วอน",
          vi:"Mì rong biển kiểu quán bunsik dạng cốc: nước dùng cá cơm thanh với rong biển rắc đầy. 100 g, 450 kcal, natri 1.540 mg. CU 2.000 won.",
          es:"El fideo de alga de los puestos coreanos en vaso: caldo ligero de anchoa con alga picada por encima. 100 g, 450 kcal, 1.540 mg de sodio. 2.000 wones en CU."},
    points:{
      ko:["멸치 육수에 김가루를 듬뿍", "맵지 않아 아이도 먹기 좋은 담백한 국물", "100g 450kcal·나트륨 1,540mg"],
      en:["Anchovy broth with plenty of laver", "Mild enough for kids", "100 g, 450 kcal, 1,540 mg sodium"]},
    reviews:[
      {u:"분식러", s:4, sp:1, t:{ko:"분식집 김라면 그 맛이에요. 매운 게 부담스러울 때 좋아요.",en:"Tastes like the snack shop version — perfect when you want no heat."}},
      {u:"아이엄마", s:4, sp:1, t:{ko:"맵지 않아서 아이가 잘 먹어요.",en:"Not spicy, so my kid finishes it."}},
      {u:"국물파", s:3, sp:1, t:{ko:"담백한데 조금 밋밋할 수 있어요. 후추를 추천.",en:"Clean but a little plain — add pepper."}}]
  },
  {
    id:"kimzzi-myeon", name:{ko:"김찌면",en:"Kimjjimyeon Kimchi Jjigae Ramyun"}, brand:{ko:"이마트24",en:"Emart24"},
    cat:"soup", formats:["cup"],
    posterUrl:"images/kimzzi-myeon.jpg",
    posterFrom:"이마트24 제품컷",
    releasedAt:"2026-09-01",
    tone:"#B31217",
    taste:{heat:3, salt:4, savor:4, nutty:2, sweet:2, body:4, noodle:3, arom:3},
    price:{"bag":null, "cup":2200},
    desc:{ko:"건조 김치 대신 김치 원물을 레토르트 파우치에 담은 김치찌개 라면. 동치미 엑기스를 넣은 액상소스로 칼칼하고 맑은 국물을 낸다. 140g 480kcal·나트륨 1,840mg. 이마트24 2,200원.",
          en:"A kimchi-jjigae cup that uses real kimchi in a retort pouch instead of dried flakes, with dongchimi extract in the liquid base for a clean, sharp broth. 140 g, 480 kcal, 1,840 mg sodium. ₩2,200 at Emart24.",
          zh:"用蒸煮袋装的真泡菜代替干泡菜碎的泡菜汤拉面。液体酱里加了萝卜水辛奇浓缩液，汤头爽辣清亮。140g、480kcal、钠1,840mg。易买得24 2,200韩元。",
          ja:"乾燥キムチの代わりに本物のキムチをレトルトパウチに入れたキムチチゲ麺。トンチミエキスの液体ソースで澄んだ辛さ。140g・480kcal・ナトリウム1,840mg。イーマート24 2,200ウォン。",
          th:"บะหมี่กิมจีชิเกที่ใช้กิมจิจริงในซองรีทอร์ตแทนกิมจิอบแห้ง ซอสเหลวผสมน้ำทงชีมีให้รสเผ็ดสะอาด 140 กรัม 480 กิโลแคลอรี โซเดียม 1,840 มก. อีมาร์ท24 2,200 วอน",
          vi:"Mì kimchi jjigae dùng kimchi thật trong túi retort thay vì kimchi sấy, sốt lỏng có nước dongchimi cho vị cay trong. 140 g, 480 kcal, natri 1.840 mg. Emart24 2.200 won.",
          es:"Vaso de kimchi jjigae con kimchi real en bolsa retortable en vez de escamas secas, y extracto de dongchimi en la salsa para un caldo limpio y picante. 140 g, 480 kcal, 1.840 mg de sodio. 2.200 wones en Emart24."},
    points:{
      ko:["김치 원물을 레토르트 파우치에", "동치미 엑기스로 맑고 칼칼한 국물", "140g 480kcal·나트륨 1,840mg"],
      en:["Real kimchi in a retort pouch", "Dongchimi extract keeps the broth clean and sharp", "140 g, 480 kcal, 1,840 mg sodium"]},
    reviews:[
      {u:"김치덕후", s:4, sp:3, t:{ko:"김치 원물이 씹혀서 좋아요. 오모리보다 맑은 타입이에요.",en:"You can chew the actual kimchi — cleaner than Omori."}},
      {u:"전자레인지러", s:4, sp:3, t:{ko:"1분 30초면 끝이라 아침에 좋아요.",en:"Ninety seconds and it is done — great in the morning."}},
      {u:"국물파", s:4, sp:3, t:{ko:"칼칼한데 텁텁하지 않아 끝까지 먹게 돼요.",en:"Sharp without being heavy — I finish the bowl."}}]
  },
  {
    id:"emart24-ttangs-budae", name:{ko:"땅스 부대찌개라면",en:"Ttangs Budae Jjigae Ramyun"}, brand:{ko:"이마트24",en:"Emart24"},
    cat:"soup", formats:["cup"],
    posterUrl:"images/emart24-ttangs-budae.jpg",
    posterFrom:"이마트24 제품컷",
    releasedAt:"2026-08-21",
    tone:"#E23A2E",
    taste:{heat:3, salt:4, savor:4, nutty:2, sweet:2, body:4, noodle:3, arom:3},
    price:{"bag":null, "cup":1800},
    desc:{ko:"부대찌개 전문점 땅스와 이마트24가 손잡고 2026년 8월 21일 내놓은 컵라면(제조 하림). 사골 육수에 햄·소시지 건더기를 넣었고, 110g 470kcal·나트륨 1,800mg. 1,800원.",
          en:"A cup made with the budae-jjigae chain Ttangs, launched 21 August 2026 (produced by Harim): beef-bone broth with ham and sausage pieces. 110 g, 470 kcal, 1,800 mg sodium. ₩1,800.",
          zh:"与部队锅专门店Ttangs合作、2026年8月21日推出的杯面（Harim制造）。牛骨汤里加了火腿和香肠配料，110g、470kcal、钠1,800mg。1,800韩元。",
          ja:"プデチゲ専門店トゥンスとイーマート24が組んだ2026年8月21日発売のカップ麺（ハリム製造）。牛骨スープにハム・ソーセージ具材。110g・470kcal・ナトリウム1,800mg。1,800ウォン。",
          th:"ถ้วยที่ร่วมกับร้านพูแดชิเก ทังซึ ออกเมื่อ 21 สิงหาคม 2026 (ผลิตโดยฮาริม) น้ำซุปกระดูกวัวใส่แฮมและไส้กรอก 110 กรัม 470 กิโลแคลอรี โซเดียม 1,800 มก. 1,800 วอน",
          vi:"Cốc hợp tác với chuỗi budae jjigae Ttangs, ra ngày 21/8/2026 (Harim sản xuất): nước dùng xương bò với thịt nguội và xúc xích. 110 g, 470 kcal, natri 1.800 mg. 1.800 won.",
          es:"Vaso hecho con la cadena de budae jjigae Ttangs, lanzado el 21 de agosto de 2026 (fabricado por Harim): caldo de hueso de res con jamón y salchicha. 110 g, 470 kcal, 1.800 mg de sodio. 1.800 wones."},
    points:{
      ko:["사골 육수에 햄·소시지 건더기", "전자레인지 2분(1,000W)", "110g 470kcal·나트륨 1,800mg"],
      en:["Beef-bone broth with ham and sausage", "Two minutes in a 1,000 W microwave", "110 g, 470 kcal, 1,800 mg sodium"]},
    reviews:[
      {u:"부대찌개러버", s:4, sp:3, t:{ko:"햄 향이 진해요. 부대찌개 맛은 나는데 조금 짜요.",en:"Strong ham aroma — tastes of budae jjigae, but salty."}},
      {u:"편의점탐험", s:4, sp:3, t:{ko:"1,800원이면 납득. 2+1 하면 자주 사게 돼요.",en:"Fair at ₩1,800, and a 2+1 makes it a habit."}},
      {u:"국물파", s:3, sp:3, t:{ko:"깔끔한 편이라 특색을 기대하면 조금 밋밋해요.",en:"Clean rather than bold — don't expect a punch."}}]
  },
  {
    id:"emart24-daebak-bulgmat", name:{ko:"대박각 불맛짬뽕라면",en:"Daebakgak Bulmat Jjamppong Ramyun"}, brand:{ko:"이마트24",en:"Emart24"},
    cat:"soup", formats:["cup"],
    posterUrl:"images/emart24-daebak-bulgmat.jpg",
    posterFrom:"이마트24 제품컷",
    releasedAt:"2026-08-29",
    tone:"#E86A17",
    taste:{heat:3, salt:4, savor:5, nutty:2, sweet:2, body:4, noodle:3, arom:4},
    price:{"bag":null, "cup":1800},
    desc:{ko:"일산 중식당 대박각과 협업한 짬뽕 컵라면. 고기 육수에 직화 불맛을 더하고 후레이크를 넉넉히 넣었다. 104g 450kcal·나트륨 1,800mg. 이마트24 1,800원.",
          en:"A jjamppong cup made with the Ilsan Chinese restaurant Daebakgak: meat broth with a direct-fire char and generous garnish. 104 g, 450 kcal, 1,800 mg sodium. ₩1,800 at Emart24.",
          zh:"与一山中餐厅大朴阁合作的炒码面杯面。肉汤加直火焦香，配料丰富。104g、450kcal、钠1,800mg。易买得24 1,800韩元。",
          ja:"一山の中華食堂デバクカクと組んだチャンポンカップ。肉スープに直火の香ばしさ、具材もたっぷり。104g・450kcal・ナトリウム1,800mg。イーマート24 1,800ウォン。",
          th:"ถ้วยจัมปงร่วมกับร้านอาหารจีนแดบักกัก ย่านอิลซัน น้ำซุปเนื้อแต่งกลิ่นไฟแรงและเครื่องเคียงแน่น 104 กรัม 450 กิโลแคลอรี โซเดียม 1,800 มก. อีมาร์ท24 1,800 วอน",
          vi:"Cốc jjamppong hợp tác với nhà hàng Hoa Daebakgak ở Ilsan: nước dùng thịt có mùi lửa trực tiếp và topping đầy. 104 g, 450 kcal, natri 1.800 mg. Emart24 1.800 won.",
          es:"Vaso de jjamppong con el restaurante chino Daebakgak de Ilsan: caldo de carne con toque de fuego directo y buena guarnición. 104 g, 450 kcal, 1.800 mg de sodio. 1.800 wones en Emart24."},
    points:{
      ko:["직화 불맛을 더한 고기 육수", "넉넉한 후레이크", "104g 450kcal·나트륨 1,800mg"],
      en:["Meat broth with a direct-fire char", "Generous garnish", "104 g, 450 kcal, 1,800 mg sodium"]},
    reviews:[
      {u:"짬뽕러버", s:4, sp:3, t:{ko:"불맛이 확 살아 있어요. 1,800원 짜리 중엔 괜찮아요.",en:"The char is unmistakable — good for ₩1,800."}},
      {u:"중식덕후", s:3, sp:3, t:{ko:"국물은 좋은데 나트륨이 1,800mg이라 조심해야 해요.",en:"Good broth, but 1,800 mg of sodium means go easy."}},
      {u:"편의점탐험", s:4, sp:3, t:{ko:"전자레인지 2분이면 완성이라 회사에서 먹기 좋아요.",en:"Two minutes in the microwave — handy at work."}}]
  },
  {
    id:"emart24-daebak-gochu", name:{ko:"대박각 고추짜장라면",en:"Daebakgak Gochu Jjajang Ramyun"}, brand:{ko:"이마트24",en:"Emart24"},
    cat:"jjajang", formats:["cup"],
    posterUrl:"images/emart24-daebak-gochu.jpg",
    posterFrom:"이마트24 제품컷",
    releasedAt:"2026-08-28",
    tone:"#7A2E1E",
    taste:{heat:3, salt:3, savor:4, nutty:3, sweet:3, body:4, noodle:3, arom:3},
    price:{"bag":null, "cup":1800},
    desc:{ko:"대박각의 고추짜장을 컵라면으로 옮긴 제품. 진한 짜장 소스에 청양고추를 더해 매콤하다. 106g 460kcal·나트륨 1,240mg. 이마트24 1,800원.",
          en:"Daebakgak's chili jjajang as a cup: a thick black-bean sauce sharpened with cheongyang chili. 106 g, 460 kcal, 1,240 mg sodium. ₩1,800 at Emart24.",
          zh:"把大朴阁的辣椒炸酱做成杯面。浓炸酱酱料加青阳辣椒，香辣够味。106g、460kcal、钠1,240mg。易买得24 1,800韩元。",
          ja:"デバクカクのコチュジャジャンをカップに。濃いジャジャンソースにチョンヤン唐辛子。106g・460kcal・ナトリウム1,240mg。イーマート24 1,800ウォン。",
          th:"จาจังพริกของแดบักกักในถ้วย ซอสจาจังเข้มข้นเติมพริกชองยาง 106 กรัม 460 กิโลแคลอรี โซเดียม 1,240 มก. อีมาร์ท24 1,800 วอน",
          vi:"Jjajang cay của Daebakgak dạng cốc: sốt đậu đen đậm thêm ớt cheongyang. 106 g, 460 kcal, natri 1.240 mg. Emart24 1.800 won.",
          es:"El jjajang picante de Daebakgak en vaso: salsa espesa de alubia negra con chile cheongyang. 106 g, 460 kcal, 1.240 mg de sodio. 1.800 wones en Emart24."},
    points:{
      ko:["진한 짜장 소스에 청양고추", "국물을 따라내고 비비는 조리", "106g 460kcal·나트륨 1,240mg"],
      en:["Thick black-bean sauce with cheongyang chili", "Drain and mix to finish", "106 g, 460 kcal, 1,240 mg sodium"]},
    reviews:[
      {u:"짜장러", s:4, sp:3, t:{ko:"청양고추 향이 은근히 매워요. 짜장인데 깔끔해요.",en:"The cheongyang heat sneaks up — clean for a jjajang."}},
      {u:"매운맛연구소", s:3, sp:3, t:{ko:"맵기는 중간. 소스가 면에 잘 붙어요.",en:"Medium heat, and the sauce clings well."}},
      {u:"가성비헌터", s:4, sp:3, t:{ko:"나트륨 1,240mg이면 짜장 중엔 낮은 편이에요.",en:"1,240 mg sodium is low for a jjajang cup."}}]
  },
  {
    id:"samlip-haimyeon-onmyeon", name:{ko:"삼립 하이면 안동식 얼큰 온면",en:"SAMLIP Haimyeon Andong Spicy Onmyeon"}, brand:{ko:"삼립",en:"SAMLIP"},
    cat:"soup", formats:["cup"],
    posterUrl:"images/samlip-haimyeon-onmyeon.jpg",
    posterFrom:"이마트24 제품컷",
    releasedAt:"2026-01-21",
    tone:"#D8451E",
    taste:{heat:3, salt:4, savor:4, nutty:2, sweet:1, body:3, noodle:4, arom:4},
    price:{"bag":null, "cup":3800},
    desc:{ko:"1974년부터 이어진 삼립 하이면의 온면을 컵으로 낸 2026년 1월 제품. 고춧가루에 튀긴 마늘·파·흑후추를 더해 얼큰하고 칼칼하다. 192g 346kcal·나트륨 1,530mg. 편의점 3,800원.",
          en:"SAMLIP's Haimyeon onmyeon, a noodle line running since 1974, in a cup (January 2026). Chili powder with fried garlic, scallion and black pepper makes it hot and clean. 192 g, 346 kcal, 1,530 mg sodium. ₩3,800 at convenience stores.",
          zh:"把1974年延续至今的三立海面温面做成杯面的2026年1月产品。辣椒粉加炸蒜、葱和黑胡椒，香辣清亮。192g、346kcal、钠1,530mg。便利店3,800韩元。",
          ja:"1974年から続くサムリプ「ハイミョン」の温麺をカップにした2026年1月の商品。唐辛子に揚げニンニク・ネギ・黒胡椒で辛くすっきり。192g・346kcal・ナトリウム1,530mg。コンビニ3,800ウォン。",
          th:"อนมยอนของไฮมยอน ซัมลิป ที่มีมาตั้งแต่ปี 1974 ออกเป็นถ้วยเมื่อมกราคม 2026 พริกป่นกับกระเทียมเจียว ต้นหอม และพริกไทยดำ เผ็ดสะอาด 192 กรัม 346 กิโลแคลอรี โซเดียม 1,530 มก. ร้านสะดวกซื้อ 3,800 วอน",
          vi:"Onmyeon Haimyeon của SAMLIP (dòng từ 1974) ra bản cốc tháng 1/2026. Ớt bột với tỏi phi, hành lá và tiêu đen cho vị cay trong. 192 g, 346 kcal, natri 1.530 mg. Cửa hàng tiện lợi 3.800 won.",
          es:"El onmyeon Haimyeon de SAMLIP (una línea desde 1974) en vaso, enero de 2026. Chile en polvo con ajo frito, cebolleta y pimienta negra: picante y limpio. 192 g, 346 kcal, 1.530 mg de sodio. 3.800 wones en tiendas de conveniencia."},
    points:{
      ko:["튀긴 마늘·파·흑후추의 향", "기름에 튀기지 않은 숙면", "192g 346kcal·나트륨 1,530mg"],
      en:["Fried garlic, scallion and black pepper", "Steamed noodle, not fried", "192 g, 346 kcal, 1,530 mg sodium"]},
    reviews:[
      {u:"해장러", s:4, sp:3, t:{ko:"칼칼해서 해장에 좋아요. 면이 우동처럼 굵어요.",en:"Sharp enough for a hangover, and the noodle is udon-thick."}},
      {u:"온면러버", s:4, sp:3, t:{ko:"3,800원은 비싸지만 2+1 하면 자주 사요.",en:"₩3,800 is steep, but the 2+1 makes it regular."}},
      {u:"국물파", s:4, sp:3, t:{ko:"나트륨 1,530mg인데도 국물이 깔끔해요.",en:"Clean broth for 1,530 mg of sodium."}}]
  },
  {
    id:"harim-tsuyang-ginaesik", name:{ko:"쯔양 기내식라면",en:"Tsuyang In-flight Ramyun"}, brand:{ko:"하림",en:"Harim"},
    cat:"soup", formats:["cup"],
    posterUrl:"images/harim-tsuyang-ginaesik.jpg",
    posterFrom:"에누리 제품컷",
    releasedAt:"2026-07-01",
    tone:"#2E5C8A",
    taste:{heat:3, salt:4, savor:4, nutty:2, sweet:1, body:4, noodle:3, arom:3},
    price:{"bag":null, "cup":1950},
    desc:{ko:"GS25가 먹방 크리에이터 쯔양과 손잡고 2026년 7월 내놓은 큰사발면. 북어 블록과 북어채, 북어엑기스 분말에 무·대파를 더해 시원한 국물을 내고 청양고추 플레이크로 칼칼함을 얹었다. 쯔양의 대식가 이미지를 살려 면 중량을 일반 용기면보다 약 35% 늘렸다. 132g 575kcal·나트륨 1,900mg, GS25 1,950원. 출시 두 달 만에 30만 개가 넘게 팔렸다.",
          en:"A big bowl GS25 made with the mukbang creator Tsuyang, out in July 2026. Pollack blocks, shredded pollack and pollack extract with radish and scallion give a clean broth, and cheongyang chili flakes add the sting. The noodle block runs about 35% heavier than a standard cup to match her big-appetite image. 132 g, 575 kcal, 1,900 mg sodium; ₩1,950 at GS25. More than 300,000 sold in two months.",
          zh:"GS25与吃播创作者쯔양合作、2026年7月推出的大碗面。明太鱼块、明太鱼丝和明太鱼浓缩粉加萝卜与大葱熬出清爽汤头，再用青阳辣椒碎提辣。为呼应大胃王形象，面量比普通杯面多约35%。132g、575kcal、钠1,900mg，GS25售价1,950韩元，上市两个月售出30万个以上。",
          ja:"GS25が大食いクリエイターの쯔양（ツヤン）と組んで2026年7月に発売した大判カップ。スケトウダラのブロック・ほぐし身・エキスに大根とネギを合わせた澄んだスープに、チョンヤン唐辛子フレークで辛みを足した。大食いのイメージに合わせて麺量は通常カップより約35%増。132g・575kcal・ナトリウム1,900mg、GS25で1,950ウォン。発売2か月で30万個以上。",
          th:"ถ้วยใหญ่ที่ GS25 ร่วมกับนักกินสายมุกแป้ง ซือยาง ออกเมื่อกรกฎาคม 2026 ปลาพอลแล็คทั้งก้อน เส้น และผงสกัด ผสมหัวไชเท้ากับต้นหอมให้น้ำซุปใส เติมเกล็ดพริกชองยางให้เผ็ด เนื้อเส้นมากกว่าถ้วยปกติราว 35% 132 กรัม 575 กิโลแคลอรี โซเดียม 1,900 มก. GS25 1,950 วอน ขายได้กว่า 300,000 ชิ้นในสองเดือน",
          vi:"Cốc lớn GS25 hợp tác cùng mukbang Tsuyang ra mắt tháng 7/2026. Cá minh thái dạng khối, sợi và bột chiết cùng củ cải, hành lá cho nước dùng trong, thêm vụn ớt cheongyang. Sợi mì nhiều hơn cốc thường khoảng 35%. 132 g, 575 kcal, natri 1.900 mg, GS25 1.950 won. Bán hơn 300.000 cốc trong hai tháng.",
          es:"Vaso grande que GS25 lanzó en julio de 2026 con la creadora de mukbang Tsuyang. Bloques de abadejo, abadejo desmenuzado y extracto con rábano y cebolleta dan un caldo limpio, y los copos de chile cheongyang ponen el picante. El fideo pesa un 35% más que un vaso normal. 132 g, 575 kcal, 1.900 mg de sodio; 1.950 wones en GS25. Más de 300.000 en dos meses."},
    points:{
      ko:["북어 블록·북어채로 낸 시원한 해장 국물", "일반 용기면보다 35% 늘린 면 중량", "132g 575kcal·나트륨 1,900mg, GS25 1,950원"],
      en:["Clean hangover broth from pollack blocks and shreds", "A noodle block 35% heavier than a standard cup", "132 g, 575 kcal, 1,900 mg sodium; ₩1,950 at GS25"]},
    reviews:[
      {u:"해장러", s:4, sp:3, t:{ko:"북어 국물이 진짜 시원해요. 다음 날 아침에 딱이에요.",en:"The pollack broth is properly clean — perfect the morning after."}},
      {u:"대식가", s:5, sp:3, t:{ko:"면이 확실히 많아요. 1,950원이면 납득합니다.",en:"Noticeably more noodles; ₩1,950 is fair."}},
      {u:"국물파", s:3, sp:3, t:{ko:"나트륨 1,900mg이라 국물은 반만 마셔야 해요.",en:"1,900 mg of sodium, so I stop at half the broth."}}]
  },
  {
    id:"baek-kimchi-jjigae-cup", name:{ko:"백종원의 김치찌개라면",en:"Baek Jong-won's Kimchi Jjigae Ramyun"}, brand:{ko:"더본코리아",en:"TheBorn Korea"},
    cat:"soup", formats:["cup"],
    posterUrl:"images/baek-kimchi-jjigae-cup.jpg",
    posterFrom:"에누리 제품컷",
    releasedAt:"2024-04-09",
    tone:"#B3271E",
    taste:{heat:3, salt:4, savor:4, nutty:2, sweet:2, body:4, noodle:4, arom:3},
    price:{"bag":null, "cup":2200},
    desc:{ko:"더본코리아가 CU와 함께 2024년 4월 9일 내놓은 김치찌개 컵라면. 토핑의 62%를 국내산 김치로 채우고 쉽게 퍼지지 않는 굵은 사리면을 썼다. 밥과 곁들이기 좋은 얼큰하고 시원한 국물이 중심이다. 140g 460kcal·나트륨 1,880mg, CU 2,200원. 출시 보름 만에 25만 개가 팔렸다.",
          en:"A kimchi-jjigae cup TheBorn Korea launched with CU on 9 April 2024. Domestic kimchi makes up 62% of the topping, and a thick noodle holds up without going soft. The broth is hot and clean, built to go with rice. 140 g, 460 kcal, 1,880 mg sodium; ₩2,200 at CU. 250,000 sold in a fortnight.",
          zh:"THE BORN KOREA与CU合作、2024年4月9日推出的泡菜汤杯面。配料62%为韩国产泡菜，使用不易泡软的粗面。香辣爽口的汤头适合配饭。140g、460kcal、钠1,880mg，CU售价2,200韩元，上市半个月售出25万个。",
          ja:"ザ・ボンコリアがCUと組んで2024年4月9日に出したキムチチゲ味カップ。具材の62%を国産キムチが占め、のびにくい太麺を使う。ご飯に合う辛く澄んだスープ。140g・460kcal・ナトリウム1,880mg、CUで2,200ウォン。半月で25万個。",
          th:"ถ้วยกิมจิชิเกที่เดอะบอนโคเรียออกร่วมกับ CU เมื่อ 9 เมษายน 2024 กิมจิเกาหลีคิดเป็น 62% ของเครื่องเคียง ใช้เส้นหนาที่ไม่เละง่าย น้ำซุปเผ็ดสะอาดกินกับข้าว 140 กรัม 460 กิโลแคลอรี โซเดียม 1,880 มก. CU 2,200 วอน ขายได้ 250,000 ถ้วยในครึ่งเดือน",
          vi:"Cốc kimchi jjigae TheBorn Korea ra mắt cùng CU ngày 9/4/2024. Kimchi nội địa chiếm 62% phần topping, sợi mì dày không bị mềm nhũn. Nước dùng cay trong, hợp ăn với cơm. 140 g, 460 kcal, natri 1.880 mg, CU 2.200 won. Bán 250.000 cốc trong nửa tháng.",
          es:"Vaso de kimchi jjigae que TheBorn Korea lanzó con CU el 9 de abril de 2024. El kimchi nacional es el 62% de la guarnición y el fideo grueso aguanta sin ablandarse. Caldo picante y limpio, hecho para acompañar arroz. 140 g, 460 kcal, 1.880 mg de sodio; 2.200 wones en CU. 250.000 en quince días."},
    points:{
      ko:["토핑의 62%가 국내산 김치", "쉽게 퍼지지 않는 굵은 사리면", "140g 460kcal·나트륨 1,880mg, CU 2,200원"],
      en:["Domestic kimchi at 62% of the topping", "A thick noodle that holds its bite", "140 g, 460 kcal, 1,880 mg sodium; ₩2,200 at CU"]},
    reviews:[
      {u:"김치덕후", s:5, sp:2, t:{ko:"김치가 진짜로 씹혀요. 오모리보다 진한 편이에요.",en:"You actually chew the kimchi — deeper than Omori."}},
      {u:"혼밥러", s:4, sp:2, t:{ko:"밥 말아 먹으라고 만든 맛이에요. 2,200원 값은 해요.",en:"Made for pouring over rice, and worth ₩2,200."}},
      {u:"전자레인지러", s:4, sp:2, t:{ko:"2분 30초 돌리면 끝이라 회사 점심에 좋아요.",en:"Two and a half minutes in the microwave — good office lunch."}}]
  },
  {
    id:"odeng-budae-cup", name:{ko:"오뎅식당 부대찌개라면",en:"Odeng Sikdang Budae Jjigae Ramyun"}, brand:{ko:"오뚜기",en:"Ottogi"},
    cat:"soup", formats:["cup"],
    posterUrl:"images/odeng-budae-cup.jpg",
    posterFrom:"에누리 제품컷",
    tone:"#C33A2C",
    taste:{heat:3, salt:4, savor:4, nutty:2, sweet:2, body:4, noodle:3, arom:3},
    price:{"bag":null, "cup":2000},
    desc:{ko:"부대찌개 1호점으로 알려진 의정부 오뎅식당과 CU가 손잡고 2023년 12월 내놓은 컵라면(제조 오뚜기). 오뎅식당의 부대찌개를 옮겨 햄·소시지 건더기와 진한 사골 국물을 담았다. 105g 456kcal·나트륨 1,750mg, CU 2,000원. 같은 협업으로 부대찌개 덮밥도 함께 나왔다.",
          en:"A cup CU made with Uijeongbu's Odeng Sikdang — the budae-jjigae house known as store number one — in December 2023 (produced by Ottogi). Ham and sausage pieces sit in a deep beef-bone broth. 105 g, 456 kcal, 1,750 mg sodium; ₩2,000 at CU. A budae-jjigae rice bowl came out of the same collaboration.",
          zh:"CU与被称为部队锅一号店的议政府오뎅식당合作、2023年12月推出的杯面（不倒翁制造）。还原部队锅风味，加入火腿、香肠配料与浓厚牛骨汤。105g、456kcal、钠1,750mg，CU售价2,000韩元。同系列还推出了部队锅盖饭。",
          ja:"部隊チゲ1号店として知られる議政府のオデン食堂とCUが組んで2023年12月に出したカップ麺（オットギ製造）。ハム・ソーセージ具材と濃い牛骨スープ。105g・456kcal・ナトリウム1,750mg、CUで2,000ウォン。同じ企画でプデチゲ丼も出た。",
          th:"ถ้วยที่ CU ร่วมกับร้านพูแดชิเกชื่อดังในอึยจองบู โอเด็งชิกดัง ออกเมื่อธันวาคม 2023 (ผลิตโดยออตโตกิ) แฮมและไส้กรอกในน้ำซุปกระดูกวัวเข้มข้น 105 กรัม 456 กิโลแคลอรี โซเดียม 1,750 มก. CU 2,000 วอน มีข้าวหน้าพูแดชิเกออกมาด้วย",
          vi:"Cốc CU hợp tác với Odeng Sikdang ở Uijeongbu — quán budae jjigae số 1 — ra tháng 12/2023 (Ottogi sản xuất). Thịt nguội và xúc xích trong nước dùng xương bò đậm. 105 g, 456 kcal, natri 1.750 mg, CU 2.000 won. Cùng đợt có cả cơm budae jjigae.",
          es:"Vaso que CU lanzó en diciembre de 2023 con Odeng Sikdang de Uijeongbu, el local de budae jjigae conocido como el número uno (fabricado por Ottogi). Jamón y salchicha en un caldo profundo de hueso de res. 105 g, 456 kcal, 1.750 mg de sodio; 2.000 wones en CU. Del mismo acuerdo salió un bol de arroz."},
    points:{
      ko:["의정부 오뎅식당 부대찌개의 재현", "햄·소시지 건더기와 사골 국물", "105g 456kcal·나트륨 1,750mg, CU 2,000원"],
      en:["A rebuild of Odeng Sikdang's budae jjigae", "Ham and sausage in beef-bone broth", "105 g, 456 kcal, 1,750 mg sodium; ₩2,000 at CU"]},
    reviews:[
      {u:"부대찌개러버", s:4, sp:2, t:{ko:"햄 향이 진하고 국물이 얼큰해요. 라면 사리 느낌.",en:"Strong ham aroma and a spicy broth — tastes like ramyeon sari in budae jjigae."}},
      {u:"편의점단골", s:4, sp:2, t:{ko:"2+1 할 때 사면 가성비 좋아요.",en:"Good value on a 2+1."}},
      {u:"국물파", s:3, sp:2, t:{ko:"기대만큼 진하지는 않지만 무난해요.",en:"Not as deep as I hoped, but solid."}}]
  },
  {
    id:"seven-daepa-yeol-cup", name:{ko:"세븐셀렉트 대파열라면",en:"7-Select Daepa Yeol Ramyun"}, brand:{ko:"세븐일레븐",en:"7-Eleven"},
    cat:"soup", formats:["cup"],
    posterUrl:"images/seven-daepa-yeol-cup.jpg",
    posterFrom:"에누리 제품컷",
    releasedAt:"2023-09-04",
    tone:"#D22B1E",
    taste:{heat:4, salt:4, savor:4, nutty:2, sweet:1, body:3, noodle:3, arom:4},
    price:{"bag":null, "cup":2000},
    desc:{ko:"세븐일레븐의 자체 브랜드 대파라면에 오뚜기 열라면을 접목해 2023년 9월 4일 내놓은 큰컵. 대파 건더기의 시원함에 열라면의 얼큰함을 얹었고, 스코빌은 열라면 오리지널(4,500SHU)보다 높은 5,000SHU다. 105g 475kcal·나트륨 1,700mg, 세븐일레븐 2,000원(온라인 12개 묶음 1,503원/개).",
          en:"7-Eleven grafted Ottogi's Yeol Ramyun onto its own daepa (scallion) cup, released 4 September 2023. The cool scallion garnish meets Yeol's heat, and it runs 5,000 SHU — hotter than the original Yeol Ramyun at 4,500. 105 g, 475 kcal, 1,700 mg sodium; ₩2,000 at 7-Eleven (₩1,503 each in a 12-pack online).",
          zh:"7-ELEVEN把不倒翁열라면嫁接到自有大葱面，2023年9月4日推出的大杯。大葱配料的清爽配上열라면的辛辣，辣度5,000SHU，高于原版4,500SHU。105g、475kcal、钠1,700mg，7-ELEVEN售价2,000韩元（线上12个装每个1,503韩元）。",
          ja:"セブン-イレブンが自社ブランドのネギラーメンにオットギのヨルラーメンを掛け合わせ、2023年9月4日に発売した大カップ。ネギの清涼感にヨルの辛さ、スコヴィルは本家4,500SHUより高い5,000SHU。105g・475kcal・ナトリウム1,700mg、店頭2,000ウォン（通販12個で1個1,503ウォン）。",
          th:"ถ้วยใหญ่ที่เซเว่น-อีเลฟเว่นนำบะหมี่ต้นหอมของตัวเองมาผสมยอลรามยอนของออตโตกิ ออก 4 กันยายน 2023 ความสดชื่นของต้นหอมเจอความเผ็ดของยอลรามยอน ความเผ็ด 5,000SHU สูงกว่าต้นฉบับ 4,500SHU 105 กรัม 475 กิโลแคลอรี โซเดียม 1,700 มก. 2,000 วอน (ออนไลน์ 12 ถ้วย ตกถ้วยละ 1,503 วอน)",
          vi:"Cốc lớn 7-Eleven ghép Yeol Ramyun của Ottogi vào dòng mì hành lá của mình, ra ngày 4/9/2023. Vị hành tươi mát gặp độ cay Yeol, 5.000 SHU — cao hơn bản gốc 4.500. 105 g, 475 kcal, natri 1.700 mg, 2.000 won (mua 12 cốc online còn 1.503 won/cốc).",
          es:"Vaso grande en el que 7-Eleven injertó el Yeol Ramyun de Ottogi en su fideo de cebolleta, lanzado el 4 de septiembre de 2023. La cebolleta fresca se encuentra con el picante Yeol, a 5.000 SHU frente a 4.500 del original. 105 g, 475 kcal, 1.700 mg de sodio; 2.000 wones (1.503 por vaso en caja de 12 online)."},
    points:{
      ko:["대파 건더기의 시원함 + 열라면의 얼큰함", "스코빌 5,000SHU로 열라면보다 매움", "105g 475kcal·나트륨 1,700mg, 2,000원"],
      en:["Cool scallion garnish with Yeol's heat", "5,000 SHU — hotter than Yeol Ramyun itself", "105 g, 475 kcal, 1,700 mg sodium; ₩2,000"]},
    reviews:[
      {u:"매운맛연구소", s:4, sp:2, t:{ko:"열라면보다 확실히 매워요. 대파가 달래줘요.",en:"Hotter than Yeol for sure, and the scallion calms it."}},
      {u:"해장러", s:4, sp:2, t:{ko:"국물이 칼칼해서 해장에 좋아요.",en:"A sharp broth — good for a hangover."}},
      {u:"가성비헌터", s:3, sp:2, t:{ko:"2,000원이면 조금 비싼데 2+1 하면 사요.",en:"₩2,000 is a bit much; I buy on 2+1."}}]
  },
  {
    id:"nobrand-geonmyeon-original", name:{ko:"노브랜드 라면한그릇 건면 오리지널맛",en:"No Brand Ramyun Hangreut Dried Noodle Original"}, brand:{ko:"이마트 노브랜드",en:"E-mart No Brand"},
    cat:"soup", formats:["bag"],
    posterUrl:"images/nobrand-geonmyeon-original.jpg",
    posterFrom:"에누리 제품컷",
    releasedAt:"2024-12",
    tone:"#1F1F1F",
    taste:{heat:2, salt:4, savor:3, nutty:2, sweet:1, body:3, noodle:3, arom:2},
    price:{"bag":708, "cup":null},
    desc:{ko:"이마트 PB 노브랜드의 건면 라면한그릇 오리지널맛. 기름에 튀기지 않은 건면이라 국물이 담백하고 94g 340kcal로 가볍다. 4개입 2,830원(봉당 708원)에 판다. 같은 라인의 해물맛·짜장한그릇과 함께 노브랜드 건면 3종을 이룬다.",
          en:"E-mart's No Brand dried-noodle original: an air-dried, unfried noodle keeps the broth clean, and at 94 g and 340 kcal it stays light. Sold as a four-pack for ₩2,830 (₩708 each), alongside the seafood and jjajang versions of the same line.",
          zh:"易买得自有品牌 No Brand 的干面一碗原味。非油炸干面让汤头清爽，94g、340kcal，负担轻。4包2,830韩元（每包708韩元）。同系列还有海鲜味与炸酱一碗。",
          ja:"イーマートPB「No Brand」の乾麺ラーメン一杯、オリジナル味。揚げていない乾麺でスープは淡麗、94g・340kcalで軽い。4袋2,830ウォン（1袋708ウォン）。同ラインに海鮮味とジャジャンもある。",
          th:"เส้นแห้งหนึ่งถ้วยของโนแบรนด์ (อีมาร์ท) รสออริจินัล ไม่ทอดจึงน้ำซุปใส 94 กรัม 340 กิโลแคลอรี เบา 4 ซอง 2,830 วอน (ซองละ 708 วอน) มีรสซีฟู้ดและจาจังในไลน์เดียวกัน",
          vi:"Mì sợi khô No Brand của E-mart vị nguyên bản. Sợi không chiên giữ nước dùng thanh, 94 g và 340 kcal nên nhẹ. Bán 4 gói 2.830 won (708 won/gói), cùng dòng với vị hải sản và jjajang.",
          es:"Fideo seco No Brand de E-mart, sabor original. Al no ser frito el caldo queda limpio, y con 94 g y 340 kcal es ligero. Se vende en packs de cuatro por 2.830 wones (708 cada uno), junto a las versiones de marisco y jjajang."},
    points:{
      ko:["기름에 튀기지 않은 건면", "94g 340kcal의 가벼운 한 봉지", "4개입 2,830원(봉당 708원)"],
      en:["An air-dried, unfried noodle", "Light at 94 g and 340 kcal", "₩2,830 for four (₩708 each)"]},
    reviews:[
      {u:"다이어터", s:4, sp:1, t:{ko:"340kcal라 야식으로 부담 없어요. 국물도 깔끔해요.",en:"340 kcal makes it an easy late-night bowl, and the broth is clean."}},
      {u:"가성비파", s:4, sp:1, t:{ko:"봉당 708원이면 건면 중엔 싼 편이에요.",en:"₩708 a pack is cheap for a dried noodle."}},
      {u:"건면러", s:3, sp:1, t:{ko:"건더기가 거의 없어서 계란은 꼭 넣어야 해요.",en:"Barely any garnish — add an egg."}}]
  },
  {
    id:"ichunsam-jjajang", name:{ko:"심플러스 이춘삼 짜장라면",en:"Simplus Ichunsam Jjajang Ramyun"}, brand:{ko:"홈플러스",en:"Homeplus"},
    cat:"jjajang", formats:["bag"],
    posterUrl:"images/ichunsam-jjajang.jpg",
    posterFrom:"홈플러스 제품컷",
    releasedAt:"2022-12-29",
    tone:"#2E7D32",
    taste:{heat:1, salt:4, savor:4, nutty:3, sweet:3, body:4, noodle:3, arom:3},
    price:{"bag":575, "cup":null},
    desc:{ko:"'이것이 리얼 춘장 39.6%'의 앞 글자를 딴 홈플러스 PB 짜장라면(제조 삼양식품). 과립이 아닌 액상 춘장 스프를 써서 뭉치지 않고 진한 맛이 남는다. 128g 510kcal·나트륨 1,290mg, 4입 2,300원(봉당 575원). 2022년 12월 출시 뒤 누적 1,500만 봉이 팔린 홈플러스 대표 PB다.",
          en:"Homeplus's own jjajang (made by Samyang), named for 'this is real chunjang, 39.6%'. A liquid chunjang sauce rather than granules means no clumping and a deeper finish. 128 g, 510 kcal, 1,290 mg sodium; four for ₩2,300 (₩575 each). Launched December 2022, it has passed 15 million packs.",
          zh:"取“真正春酱39.6%”首字母命名的易买得自有品牌炸酱面（三养食品制造）。使用液态春酱而非颗粒，不结块、味道浓。128g、510kcal、钠1,290mg，4包2,300韩元（每包575韩元）。2022年12月上市后累计售出1,500万包。",
          ja:"「これが本物のチュンジャン39.6%」の頭文字を取ったホームプラスPBのジャジャン麺（サムヤン食品製造）。顆粒ではなく液体チュンジャンソースで、だまにならず濃い味が残る。128g・510kcal・ナトリウム1,290mg、4袋2,300ウォン（1袋575ウォン）。2022年12月発売、累計1,500万袋。",
          th:"จาจังของโฮมพลัส (ผลิตโดยซัมยาง) ชื่อย่อจาก “ชุนจังแท้ 39.6%” ใช้ซอสชุนจังเหลวไม่เป็นก้อน รสเข้ม 128 กรัม 510 กิโลแคลอรี โซเดียม 1,290 มก. 4 ซอง 2,300 วอน (ซองละ 575 วอน) ออกธันวาคม 2022 ขายได้ 15 ล้านซอง",
          vi:"Mì jjajang nhãn riêng Homeplus (Samyang sản xuất), tên viết tắt của “chunjang thật 39,6%”. Sốt chunjang lỏng không vón, vị đậm. 128 g, 510 kcal, natri 1.290 mg, 4 gói 2.300 won (575 won/gói). Ra tháng 12/2022, đã bán 15 triệu gói.",
          es:"Jjajang de marca propia de Homeplus (fabricado por Samyang), llamado así por «chunjang real, 39,6%». La salsa líquida no se apelmaza y deja un sabor profundo. 128 g, 510 kcal, 1.290 mg de sodio; cuatro por 2.300 wones (575 cada uno). Desde diciembre de 2022 lleva 15 millones de packs."},
    points:{
      ko:["액상 춘장 39.6%로 뭉치지 않는 소스", "128g 510kcal·나트륨 1,290mg", "4입 2,300원(봉당 575원), 누적 1,500만 봉"],
      en:["39.6% liquid chunjang that never clumps", "128 g, 510 kcal, 1,290 mg sodium", "₩2,300 for four (₩575 each); 15 million packs sold"]},
    reviews:[
      {u:"가성비파", s:5, sp:1, t:{ko:"봉당 575원인데 춘장 맛이 진해요. 최고의 가성비.",en:"₩575 a pack with real chunjang depth — best value around."}},
      {u:"짜장러", s:4, sp:1, t:{ko:"건더기 스프가 없는 게 아쉽지만 소스는 훌륭해요.",en:"No garnish pack, but the sauce is excellent."}},
      {u:"자취요리사", s:4, sp:1, t:{ko:"양파 넣고 볶으면 집에서도 간짜장 느낌이에요.",en:"Fry onion in and it feels like gan-jjajang at home."}}]
  },
  {
    id:"ihaebong-jjamppong", name:{ko:"심플러스 이해봉 짬뽕라면",en:"Simplus Ihaebong Jjamppong Ramyun"}, brand:{ko:"홈플러스",en:"Homeplus"},
    cat:"soup", formats:["bag"],
    posterUrl:"images/ihaebong-jjamppong.jpg",
    posterFrom:"홈플러스 제품컷",
    releasedAt:"2023-09",
    tone:"#C62828",
    taste:{heat:3, salt:4, savor:5, nutty:2, sweet:2, body:4, noodle:3, arom:4},
    price:{"bag":700, "cup":null},
    desc:{ko:"'이것이 리얼 해물 짬뽕'의 앞 글자를 딴 홈플러스 PB 짬뽕라면(제조 삼양식품). 오징어·새우·홍합·미역·가다랑어·바지락 6가지 해물에 불맛을 더했다. 114g 485kcal·나트륨 1,740mg, 4입 2,800원(봉당 700원). 2023년 9월 출시 뒤 누적 400만 봉이 팔렸다.",
          en:"Homeplus's own jjamppong (made by Samyang), short for 'this is real seafood jjamppong'. Six seafoods — squid, shrimp, mussel, seaweed, bonito, clam — plus a wok char. 114 g, 485 kcal, 1,740 mg sodium; four for ₩2,800 (₩700 each). Launched September 2023, past four million packs.",
          zh:"取“真正海鲜炒码面”首字母的易买得自有品牌（三养食品制造）。鱿鱼、虾、贻贝、海带、鲣鱼、蛤蜊六种海鲜加锅气。114g、485kcal、钠1,740mg，4包2,800韩元（每包700韩元）。2023年9月上市后累计售出400万包。",
          ja:"「これが本物の海鮮チャンポン」の頭文字を取ったホームプラスPB（サムヤン食品製造）。イカ・エビ・ムール貝・ワカメ・カツオ・アサリの6種に中華鍋の香ばしさ。114g・485kcal・ナトリウム1,740mg、4袋2,800ウォン（1袋700ウォン）。2023年9月発売、累計400万袋。",
          th:"จัมปงของโฮมพลัส (ผลิตโดยซัมยาง) ย่อจาก “จัมปงซีฟู้ดแท้” ปลาหมึก กุ้ง หอยแมลงภู่ สาหร่าย คัตสึโอะ หอยลาย รวมหกอย่างพร้อมกลิ่นกระทะ 114 กรัม 485 กิโลแคลอรี โซเดียม 1,740 มก. 4 ซอง 2,800 วอน (ซองละ 700 วอน) ออกกันยายน 2023 ขายได้ 4 ล้านซอง",
          vi:"Mì jjamppong nhãn riêng Homeplus (Samyang sản xuất), viết tắt của “jjamppong hải sản thật”. Sáu loại hải sản — mực, tôm, trai, rong biển, cá bào, nghêu — thêm mùi chảo nóng. 114 g, 485 kcal, natri 1.740 mg, 4 gói 2.800 won (700 won/gói). Ra 9/2023, đã bán 4 triệu gói.",
          es:"Jjamppong de marca propia de Homeplus (fabricado por Samyang), abreviatura de «jjamppong de marisco real». Seis mariscos — calamar, gamba, mejillón, alga, bonito y almeja — con un toque de wok. 114 g, 485 kcal, 1.740 mg de sodio; cuatro por 2.800 wones (700 cada uno). Desde septiembre de 2023 lleva cuatro millones de packs."},
    points:{
      ko:["6가지 해물에 불맛을 더한 국물", "114g 485kcal·나트륨 1,740mg", "4입 2,800원(봉당 700원), 누적 400만 봉"],
      en:["Six seafoods with a wok char", "114 g, 485 kcal, 1,740 mg sodium", "₩2,800 for four (₩700 each); four million packs"]},
    reviews:[
      {u:"짬뽕러버", s:5, sp:2, t:{ko:"봉당 700원인데 해물 향이 진해요. 불맛도 살아 있어요.",en:"₩700 a pack and the seafood is deep, with real wok char."}},
      {u:"중식덕후", s:4, sp:2, t:{ko:"너구리보다 진하고 얼큰해요. 국물이 좋아요.",en:"Deeper and hotter than Neoguri — the broth wins."}},
      {u:"국물파", s:4, sp:2, t:{ko:"나트륨 1,740mg이라 국물은 조금 남겨요.",en:"1,740 mg of sodium, so I leave some broth."}}]
  },
  {
    id:"ijinguk-sogogi", name:{ko:"심플러스 이진국 소고기라면",en:"Simplus Ijinguk Beef Ramyun"}, brand:{ko:"홈플러스",en:"Homeplus"},
    cat:"soup", formats:["bag"],
    posterUrl:"images/ijinguk-sogogi.jpg",
    posterFrom:"홈플러스 보도사진", posterFit:"contain",
    releasedAt:"2025-07-24",
    tone:"#8D6E3A",
    taste:{heat:1, salt:4, savor:4, nutty:2, sweet:1, body:4, noodle:3, arom:2},
    price:{"bag":500, "cup":null},
    desc:{ko:"'이것이 리얼 진한 소고기 국물 라면'의 앞 글자를 딴 홈플러스 PB 3탄(제조 팔도). 소고기맛 분말에 소고기장국 분말과 엑기스 분말을 더해 진하고 부드러운 국물을 냈고, 면발에 감자 전분을 넣어 쫄깃하게 만들었다. 115g 475kcal·나트륨 1,770mg, 4입 2,000원(봉당 500원). 2025년 7월 24일 출시.",
          en:"The third Homeplus own-brand ramyun (made by Paldo), short for 'this is real deep beef broth'. Beef seasoning is backed with beef-and-soy broth powder and extract for a deep, soft broth, and potato starch in the dough adds chew. 115 g, 475 kcal, 1,770 mg sodium; four for ₩2,000 (₩500 each). Launched 24 July 2025.",
          zh:"取“这是真正浓郁的牛肉汤面”首字母的易买得自有品牌第三弹（八道制造）。牛肉调味粉加牛肉清汤粉与浓缩汁，汤头浓郁柔和，面团加土豆淀粉更弹。115g、475kcal、钠1,770mg，4包2,000韩元（每包500韩元）。2025年7月24日上市。",
          ja:"「これが本物の濃厚牛肉スープ麺」の頭文字を取ったホームプラスPB第3弾（パルド製造）。牛肉調味に牛肉だし粉とエキスを加えた濃厚でやさしいスープ、生地にじゃがいも澱粉で弾力。115g・475kcal・ナトリウム1,770mg、4袋2,000ウォン（1袋500ウォン）。2025年7月24日発売。",
          th:"รามยอนแบรนด์โฮมพลัสตัวที่สาม (ผลิตโดยพัลโด) ย่อจาก “ซุปเนื้อวัวเข้มข้นแท้” ผงปรุงรสเนื้อเสริมด้วยผงซุปและสารสกัดเนื้อให้รสกลมกล่อม แป้งมันฝรั่งในเส้นเพิ่มความหนึบ 115 กรัม 475 กิโลแคลอรี โซเดียม 1,770 มก. 4 ซอง 2,000 วอน (ซองละ 500 วอน) ออก 24 กรกฎาคม 2025",
          vi:"Ramyun nhãn riêng thứ ba của Homeplus (Paldo sản xuất), viết tắt của “nước dùng bò đậm thật”. Bột nêm bò thêm bột nước dùng và chiết xuất bò cho vị sâu mà mềm, bột khoai tây trong sợi mì tạo độ dai. 115 g, 475 kcal, natri 1.770 mg, 4 gói 2.000 won (500 won/gói). Ra 24/7/2025.",
          es:"El tercer ramyun de marca propia de Homeplus (fabricado por Paldo), abreviatura de «caldo de res profundo de verdad». Al condimento de res se suman caldo en polvo y extracto para un sabor profundo y suave, y el almidón de patata da elasticidad. 115 g, 475 kcal, 1.770 mg de sodio; cuatro por 2.000 wones (500 cada uno). Lanzado el 24 de julio de 2025."},
    points:{
      ko:["소고기장국 분말·엑기스로 낸 진한 국물", "감자 전분을 넣은 쫄깃한 면", "115g 475kcal·나트륨 1,770mg, 봉당 500원"],
      en:["Deep broth from beef-and-soy powder and extract", "Potato starch for a springier noodle", "115 g, 475 kcal, 1,770 mg sodium; ₩500 a pack"]},
    reviews:[
      {u:"국물파", s:5, sp:2, t:{ko:"500원인데 국물이 진해요. 소고기장국 느낌이 나요.",en:"₩500 and the broth is deep — tastes of beef-and-soy soup."}},
      {u:"가성비헌터", s:5, sp:2, t:{ko:"봉당 500원은 충격이에요. 계란 넣으면 완벽.",en:"₩500 a pack is shocking. An egg makes it perfect."}},
      {u:"매운맛연구소", s:3, sp:2, t:{ko:"맵지 않아서 심심해요. 후추를 뿌려야 해요.",en:"No heat, so it feels plain — add pepper."}}]
  },
  {
    id:"emart24-minsaeng-ramen", name:{ko:"민생라면",en:"Minsaeng Ramyun"}, brand:{ko:"이마트24",en:"Emart24"},
    cat:"soup", formats:["bag"],
    releasedAt:"2018-10-26",
    tone:"#2C7A4B",
    taste:{heat:2, salt:4, savor:3, nutty:2, sweet:1, body:3, noodle:2, arom:2},
    price:{"bag":390, "cup":null},
    desc:{ko:"이마트24가 2018년 10월 26일 내놓은 자체 브랜드 봉지라면(제조 팔도). 2019년 2월 550원에서 390원으로 내려 국내 정상가 기준 최저가 봉지라면이 됐고, 5입 1,950원에 연중 판다. 얼큰한 쇠고기 국물에 미역 건더기가 들어간 단순한 구성으로, 115g 480kcal·나트륨 1,800mg이다.",
          en:"Emart24's own-brand bag ramyun, launched 26 October 2018 (made by Paldo). Cut from ₩550 to ₩390 in February 2019, it became the cheapest bag ramyun at list price in Korea and sells year-round at ₩1,950 for five. A simple build: spicy beef broth with dried seaweed, 115 g, 480 kcal, 1,800 mg sodium.",
          zh:"易买得24于2018年10月26日推出的自有品牌袋面（八道制造）。2019年2月由550韩元降至390韩元，成为韩国标价最低的袋面，5包1,950韩元常年销售。香辣牛肉汤加海带，构成简单，115g、480kcal、钠1,800mg。",
          ja:"イーマート24が2018年10月26日に出したPB袋麺（パルド製造）。2019年2月に550ウォンから390ウォンへ下げ、定価ベースで韓最安の袋麺に。5袋1,950ウォンで通年販売。辛い牛肉スープにワカメだけのシンプル構成、115g・480kcal・ナトリウム1,800mg。",
          th:"บะหมี่ซองแบรนด์อีมาร์ท24 ออก 26 ตุลาคม 2018 (ผลิตโดยพัลโด) ลดจาก 550 เป็น 390 วอนในกุมภาพันธ์ 2019 กลายเป็นบะหมี่ซองราคาถูกที่สุดในเกาหลี ขาย 5 ซอง 1,950 วอนตลอดปี น้ำซุปเนื้อเผ็ดใส่สาหร่าย 115 กรัม 480 กิโลแคลอรี โซเดียม 1,800 มก.",
          vi:"Mì gói nhãn riêng của Emart24, ra ngày 26/10/2018 (Paldo sản xuất). Giảm từ 550 xuống 390 won tháng 2/2019, thành mì gói rẻ nhất Hàn Quốc theo giá niêm yết, bán 5 gói 1.950 won quanh năm. Nước dùng bò cay với rong biển, 115 g, 480 kcal, natri 1.800 mg.",
          es:"Mì gói de marca propia de Emart24, lanzado el 26 de octubre de 2018 (fabricado por Paldo). Bajó de 550 a 390 wones en febrero de 2019 y pasó a ser el más barato de Corea a precio de lista; se vende todo el año a 1.950 wones los cinco. Caldo de res picante con alga, 115 g, 480 kcal, 1.800 mg de sodio."},
    points:{
      ko:["국내 정상가 최저가 봉지라면 390원", "5입 1,950원 연중 상시 판매", "115g 480kcal·나트륨 1,800mg"],
      en:["The cheapest list-price bag ramyun at ₩390", "₩1,950 for five, sold year-round", "115 g, 480 kcal, 1,800 mg sodium"]},
    reviews:[
      {u:"가성비헌터", s:5, sp:1, t:{ko:"390원인데 맛이 안성탕면 계열이에요. 이 가격이면 최고.",en:"₩390 and it tastes like Ansungtangmyun — unbeatable at this price."}},
      {u:"자취요리사", s:4, sp:1, t:{ko:"스프 하나뿐이라 계란·파는 필수예요.",en:"Only one soup pack, so egg and scallion are a must."}},
      {u:"라면연구소", s:3, sp:1, t:{ko:"면이 얇아서 금방 불어요. 끓자마자 먹어야 해요.",en:"The noodle is thin and softens fast — eat it straight away."}}]
  },
];
/* =========================================================
   단종·재출시 청원 데이터
   실제로 단종된 한국 라면 7종. (꼬꼬면은 2025년 봄 새 포장으로 돌아와 RAMEN 현역으로 옮겼습니다)
   판매 종료 제품이라 공식 판매몰 상품 이미지가 없어, 옛 포장 실물 사진·옛 광고·보도사진을
   data URI(base64)로 심어 단일 HTML에서도 인터넷 없이 뜨게 했습니다. (출처는 POSTERS.md)
   seed = 예시 공감 수(내 공감은 이 기기에 따로 저장)
   ========================================================= */
const DISC = [
  {
    id:"ibaeknyang", name:{ko:"이백냥",en:"200 Won (Ibaeknyang)"},
    brand:{ko:"삼양",en:"Samyang"}, years:{ko:"1987–1990년대",en:"1987–1990s"}, status:"off", seed:18760, tone:"#B23A2A",
    posterUrl:"data:image/jpeg;base64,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",
    posterFrom:"삼양 이백냥 매콤한 맛 봉지(복각판 실물 사진)",
    desc:{ko:"이름값 200원. 신라면에 맞서 내놓은 매운 쇠고기 국물 라면이었지만 오래가지 못했어요. 2020년 봄 한정판으로 잠깐 돌아왔다가 다시 사라졌고, 지금도 재출시 요청이 많은 이름입니다.",
          en:"Named for its 200-won price. A spicy beef-broth answer to Shin Ramyun that never lasted. A limited run in spring 2020 came and went, and it still tops re-release wish lists."}
  },
  {
    id:"giseumyeon", name:{ko:"기스면",en:"Giseumyeon"},
    brand:{ko:"오뚜기",en:"Ottogi"}, years:"2011–2014", status:"off", seed:12840, tone:"#D9C9A3",
    posterUrl:"data:image/jpeg;base64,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AnaRyeKUdoR7H5iWP639oE0B4nvAaDOCL8Jt9W2m7k+qc7+Nz4XPiU+KT4ZPjk+CT4kiuLYn3oOpc+OgVp/5h//aAAwDAQACAAMAAAAQ888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888GC2MuW+2018888888888rR3xJ8qydU888888888890t/4ueGT888888888888raPALMj7888886+qXaX8IhWVrEvw8tjffpDZVAnee1eMUS7p8qABSgszmHibZqg/n5i58shmB1cKuat9u0s5zPN488eQcz0wagFKqt6SVtCz88chlBhtWayuHcnuS6AB+8cW6n1mlFCLYr5cCDq6/8uZbs8dNPPNd9ueOOeOc88888888888888888888888888888888888888888888888888888888888888888888888888888888/8QAKREBAAICAQIFAwUBAAAAAAAAAQARITFBUfAQYXGRoYHR8SAwYLHB4f/aAAgBAwEBPxD+NCFWqnmvCdwnYJT8JT8JT8JT8JYXv9t6BgHMXqUbhCDmUlwemI0MuP2ytZAJIQLL1WOXydYeNjfStoiLz+N1XLwb1ejQe8yT95Q394436QqfusSoNRoRYq5QaZ6xjEpW5t/UrqEbZdy9pzC+/KLU3GvFzgsdswEtVEQvd1zWrjthi8EJG8qWN+CtKiaNfZmBfH7zUQz6P9TdzrRx9Jk4fxHZvGTr66jtUg6YjtCj1uclfJ94JWDxTT5Zy0qKzJ/v/sZBiy3jLDMMPohKhRmJb+IpYvowcx6yzde0yhdL0o/olBA1BfKu++k2u345hVq+7947ou0MRtGJsubKqLuo6RD531iA0QzCVGXB08bBTHSPp2z6vfxUnSXQ9ZtPOFZqTPff+Q2m15vnfd597iO0OmYR5Ud18pTdSqpK3GEzeZUxEuPA+Kypx7c/MrMBvF3ym/Pf1jLdgjz8VqArU6Ads2ZOr1NcwiMXZ6MFgAxhKXJK6dagBI9ft36QaLaluiLVspq4JPOPmU8QgPUSAR5jbTUYiYCDjZLhgrO8dlecVgyTAKuvp1hAH5Ygo7zBoaZ0UnKI9BcGkYGjkZRtzNeFFmhBrdPMK9/8fiDItY3zGOci9egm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",
    posterFrom:"오뚜기 기스면 출시 보도사진(뉴스핌 2012)",
    desc:{ko:"하얀 국물에 부드러운 면, 고기 고명까지. 2011년 하얀 라면 바람의 한 축이었지만 3년을 넘기지 못했어요. 오뚜기는 2019년 기준 “5~6년 전에 단종됐다”고 확인했습니다.",
          en:"White broth, soft noodles, a little meat garnish — one leg of the 2011 white-ramyun boom, gone inside three years. Ottogi confirmed in 2019 it had been discontinued 'five or six years' earlier."}
  },
  {
    id:"uyu", name:{ko:"우유라면",en:"Milk Ramyun"},
    brand:{ko:"삼양",en:"Samyang"}, years:"1980–", status:"off", seed:9240, tone:"#E8DCC8",
    posterUrl:"data:image/jpeg;base64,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",
    posterFrom:"1980년대 삼양 우유라면 박스 실물 사진",
    desc:{ko:"면 반죽에 우유를 섞어 국물이 부드럽게 우러나는 순한 라면. 신라면 이후 매운맛이 대세가 되면서 1980년대에 자리를 잃었어요.",
          en:"A mild ramyun with milk in the dough, so the broth turned creamy. When heat became the trend after Shin Ramyun, it lost its place in the 1980s."}
  },
  {
    id:"donramyeon", name:{ko:"돈라면",en:"Don Ramyeon"},
    brand:{ko:"삼양",en:"Samyang"}, years:"2012–2013", status:"off", seed:4120, tone:"#C98B8B",
    posterUrl:"data:image/jpeg;base64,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",
    posterFrom:"삼양 돈라면 봉지 실물 사진",
    desc:{ko:"돼지 사골과 로스팅 마늘을 밀어붙인 돈코츠 스타일. 진한 마늘 맛이 호불호를 갈랐고 2013년 단종됐어요. 지금은 팔도 상남자라면이 이 계보를 잇고 있습니다.",
          en:"Pork-bone and roasted garlic, pushed hard — a tonkotsu-style bowl. The heavy garlic split opinions and it was discontinued in 2013. Paldo's Sangnamja carries the torch now."}
  },
  {
    id:"maeunkong", name:{ko:"매운콩라면",en:"Spicy Bean Ramyun"},
    brand:{ko:"빙그레",en:"Binggrae"}, years:"1998–2003", status:"off", seed:3760, tone:"#8A6B3A",
    posterUrl:"data:image/jpeg;base64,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",
    posterFrom:"빙그레 매운콩라면 옛 봉지 실물 사진",
    desc:{ko:"빙그레가 100% 콩기름을 앞세워 라면 시장에 들고 나온 매운 콩 국물. 2003년 빙그레가 라면 사업을 접으면서 같이 역사로 갔어요.",
          en:"Binggrae's spicy bean-broth entry, fronted by 100% soy oil. When Bingrae quit the ramyun business in 2003, this went with it."}
  },
  {
    id:"ppalgaenmyeon", name:{ko:"빨개면",en:"Ppalgaenmyeon"},
    brand:{ko:"오뚜기",en:"Ottogi"}, years:{ko:"2000년대 초",en:"early 2000s"}, status:"off", seed:2450, tone:"#D6202F",
    posterUrl:"data:image/jpeg;base64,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",
    posterFrom:"오뚜기 빨개면(김치볶음면) 옛 봉지 실물 사진",
    desc:{ko:"2000년대 초 매운맛을 앞세웠던 오뚜기의 도전. 열라면·불닭으로 이어지는 매운 라면 계보의 잊힌 한 페이지예요.",
          en:"Ottogi's early-2000s push on heat — a forgotten page in the spicy-ramyun lineage that leads to Yeol Ramyun and Buldak."}
  },
  {
    id:"walsunma", name:{ko:"왈순마",en:"Walsunma"},
    brand:{ko:"롯데공업(현 농심)",en:"Lotte Industrial (now Nongshim)"}, years:"1968–", status:"off", seed:1580, tone:"#7A4B2A",
    posterUrl:"data:image/jpeg;base64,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",
    posterFrom:"왈순마 옛 광고 속 포장 이미지(수집가 아카이브)",
    desc:{ko:"농심의 전신 롯데공업이 야심 차게 내놓은 라면. 만화 ‘왈순아지매’와의 상표 분쟁으로 법원에서 사용금지 결정을 받고 사라졌어요. 베트남전 군수 물자로도 나갔습니다.",
          en:"The ambitious first ramyun of Lotte Industrial, Nongshim's predecessor. A trademark fight with the comic 'Walsun Ajimae' ended in a court ban, and it vanished. It was also shipped to Vietnam as military supplies."}
  }
];

/* =========================================================
   재출시 성공 아카이브 (v25)
   단종됐다가 실제로 다시 판매가 시작된 라면. 확정된 사실만 적는다.
   catalogId = 지금 도감(RAMEN)에서 볼 수 있는 항목 id
   ========================================================= */
const REVIVED = [
  {catalogId:"nongshim-bokkeum-neoguri", name:{ko:"볶음너구리",en:"Bokkeum Neoguri"}, brand:{ko:"농심",en:"Nongshim"},
   off:{ko:"2000년대 단종",en:"Off the shelf since the 2000s"},
   back:{ko:"2026년 10월 한정 재출시 후 11월 17일 정식 판매",en:"Limited return in Oct 2026, regular sale from 17 Nov 2026"}},
  {catalogId:"kokomen", name:{ko:"꼬꼬면",en:"Kkokkomyeon"}, brand:{ko:"팔도",en:"Paldo"},
   off:{ko:"2010년대 단종",en:"Off the shelf since the 2010s"},
   back:{ko:"2025년 봄 새 포장으로 재출시",en:"Back in spring 2025 in new packaging"}}
];

/* =========================================================
   라면도감 · Ramen Dex  — v2 logic
   ========================================================= */
(function(){
"use strict";

/* ---------- i18n ---------- */
const S = {
  appTitle:["라면도감","Ramen Dex"],
  appTag:["한국 라면, 한 봉지씩 뜯어보기","Korean ramen, bowl by bowl"],
  tabDex:["도감","Dex"],
  tabRank:["순위","Ranking"],
  tabTop5:["내 TOP5","TOP 5"],
  tabPrice:["가격","Price"],
  searchPh:["라면 이름, 제조사로 검색","Search by name or brand"],
  histTitle:["최근 검색어","Recent searches"],
  histClear:["전체 삭제","Clear all"],
  histDel:["검색어 삭제","Remove search"],
  cookCupSoup:["컵 · 뜨거운 물 3~5분","Cup · hot water 3–5 min"],
  cookCupDry:["컵 · 물 버리고 비비기","Cup · drain & mix"],
  cookCupMicro:["컵 · 전자레인지 {min}분","Cup · microwave {min} min"],
  cookCupMicroOk:["컵 · 전자레인지 조리 가능","Cup · microwave-safe"],
  clear:["지우기","Clear"],
  kicker:["오늘의 도전","TODAY'S PICK"],
  hook:["늘 먹던 라면 말고 이거 어때요?","Tired of the usual? Try this one."],
  heroView:["자세히 보기","View details"],
  heroShuffle:["다른 라면 뽑기","Shuffle"],
  picked:["새 라면을 뽑았어요","New pick, check it out"],
  /* v12: 오늘 뭐 먹지? 조건 뽑기 + 비슷한 라면 */
  cmpBar:["비교","Compare"],
  cmpPick:["비교할 라면 2개를 고르세요","Pick two ramen to compare"],
  cmpAdd:["비교에 담기","Add to compare"],
  cmpAdded:["비교에 담김","In compare"],
  cmpOpen:["나란히 비교","Compare side by side"],
  cmpClear:["비우기","Clear"],
  cmpFull:["2개까지 담을 수 있어요","Up to two only"],
  cmpTitle:["2종 비교","Compare two"],
  cmpRowBrand:["제조사","Brand"],
  cmpRowCat:["종류","Type"],
  cmpRowForm:["형태","Format"],
  cmpRowPrice:["가격","Price"],
  cmpRowKcal:["칼로리","Calories"],
  cmpRowNa:["나트륨","Sodium"],
  cmpRowHeat:["맵기","Heat"],
  cmpRowScore:["평점","Rating"],
  cmpRowReview:["리뷰","Reviews"],
  cmpNone:["확인된 값 없음","Not listed"],
  cmpClose:["닫기","Close"],
  /* v28: 비교 우세 표시 */
  cmpWinTally:["우세 항목 A {a} · B {b}","Rows won — A {a} · B {b}"],
  cmpWinHint:["표시한 쪽이 그 항목에서 우세해요. 칼로리·나트륨은 제품 1개 기준이에요.","The marked side wins that row. Calories and sodium are per pack."],
  /* v23: 내 취향 요약 */
  tasteBtn:["내 취향 요약","My taste"],
  tasteTitle:["내 라면 취향 요약","My ramen taste"],
  tasteNeed:["먹어봤어요·찜한 라면이 3종 이상 쌓이면 취향을 요약해 드려요.","Mark at least three bowls as eaten or saved and I can summarise your taste."],
  tasteBased:["{n}종 기준","from {n} bowls"],
  tasteBrand:["가장 많이 고른 제조사","Most-picked brand"],
  tasteForm:["자주 먹는 형태","Usual format"],
  tasteHeat:["평균 맵기","Average heat"],
  tasteKcal:["평균 칼로리","Average calories"],
  tasteFlavor:["입맛의 중심","Flavour centre"],
  tasteRec:["이런 라면 어때요","Try these next"],
  tasteRecSub:["아직 안 먹어본 것 중 취향에 가까운 순","Closest to your taste among ones you have not marked"],
  tasteNone:["확인된 값 없음","Not listed"],
  tastePick:["이 취향으로 오늘 뭐 먹지?","Pick today's bowl from my taste"],
  tastePickSub:["자주 먹는 형태·맵기로 조건을 걸어 한 종 뽑아 드려요","I will set format and heat from your habit and draw one"],
  tasteEmpty:["아직 요약할 기록이 없어요","Nothing recorded yet"],
  pkTitle:["오늘 뭐 먹지?","What should I eat today?"],
  pkSub:["먹던 것만 고르지 않도록 조건을 걸고 한 봉지 뽑아 드려요.",
    "Set a few conditions and draw a bowl you would not usually pick."],
  pkFormat:["형태","Format"],
  pkCat:["종류","Type"],
  pkHeat:["맵기","Heat"],
  pkAny:["상관없음","Any"],
  pkMild:["순한 맛","Mild"],
  pkMid:["보통","Medium"],
  pkHot:["매운 맛","Hot"],
  pkUnseen:["아직 평가 안 한 것만","Only ones I haven't rated"],
  pkRecent:["최근 본 라면 빼고","Hide ones I viewed recently"],
  pkMicro:["전자레인지만","Microwave only"],
  pkRoll:["한 봉지 뽑기","Draw one"],
  pkAgain:["다시 뽑기","Draw again"],
  pkPool:["조건에 맞는 {n}종","{n} match your filters"],
  pkNone:["조건에 맞는 라면이 없어요. 조건을 하나 풀어 보세요.",
    "No ramen matches. Loosen one condition."],
  pkPicked:["오늘은 이거!","Today's pick"],
  simTitle:["이 라면이 좋다면","If you like this"],
  simSub:["맛 지표가 가까운 다른 라면이에요.","Similar taste profile, a different bowl."],
  /* v27: 같은 맛, 더 가벼운 선택 */
  lighterTitle:["같은 맛, 더 가벼운 선택","Same taste, lighter bowl"],
  lighterSub:["맛 지표가 비슷한데 칼로리나 나트륨이 더 낮은 라면이에요.","Similar taste profile with fewer calories or less sodium."],
  lighterKcal:["{n}kcal 적음","{n} kcal less"],
  lighterNa:["나트륨 {n}mg 적음","{n} mg less sodium"],
  /* v27: 필터 초기화 */
  filterReset:["필터 초기화","Reset filters"],
  filterResetToast:["검색·필터를 모두 풀었어요","Search and filters cleared"],
  all:["전체","All"],
  fNew:["신제품","New"],
  fSoup:["국물","Soup"],
  fStir:["볶음·비빔","Stir·Mix"],
  fJjajang:["짜장","Black bean"],
  fHot:["매운맛순","Hottest"],
  /* v13: 먹어본 라면 기록 + 제조사 필터 */
  eatenOnly:["먹어본 것만","Tried only"],
  /* v28: 아직 안 먹어본 라면만 */
  uneatenOnly:["안 먹어본 것만","Untried only"],
  eatenBadge:["먹어봄","Tried"],
  eatBtn:["먹어봤어요","I tried this"],
  eatBtnOn:["먹어봄","Tried"],
  collectLine:["{done}/{total}종 먹어봄 · {pct}%","{done}/{total} tried · {pct}%"],
  brandLbl:["제조사","Brand"],
  fmtLbl:["형태","Format"],
  eatSaved:["도감에 기록했어요","Saved to your dex"],
  eatRemoved:["기록에서 뺐어요","Removed from your dex"],
  catSoup:["국물","Soup"],
  catStir:["볶음","Stir-fried"],
  catMix:["비빔","Mixed"],
  catJjajang:["짜장","Black bean"],
  emptyT:["조건에 맞는 라면이 없어요","No ramen matches that"],
  emptyP:["검색어를 바꾸거나 필터를 ‘전체’로 돌려보세요.","Try another word, or set the filter back to All."],
  points:["매력 포인트","Why it works"],
  taste:["맛 프로필 · 8각","Taste profile · 8 axes"],
  spice:["맵기","Heat"],
  reviews:["리뷰","Reviews"],
  reviewUnit:["개"," reviews"],
  me:["나","Me"],
  mineShort:["내 리뷰","Mine"],
  delete:["삭제","Delete"],
  delConfirm:["내 리뷰를 삭제할까요?","Delete your review?"],
  delDone:["삭제했어요","Review deleted"],
  formTitle:["내 평가 남기기","Rate this ramen"],
  formHint:["별점은 필수, 나머지는 자유롭게.","Stars are required — the rest is up to you."],
  starLbl:["별점","Stars"],
  starUnit:["점"," star"],
  spiceLbl:["체감 맵기","Heat felt"],
  taPh:["한줄평 (예: 국물이 진하고 면이 쫄깃해요)","One line (e.g. deep broth, chewy noodles)"],
  taFoot:["한줄평은 선택이에요","The note is optional"],
  submit:["평가 등록하기","Post my rating"],
  note:["등록하면 평균 별점과 순위에 바로 반영되고 이 기기에 저장돼요.","Updates the average and ranking instantly, saved on this device."],
  noStore:["이 브라우저에선 저장이 막혀 있어요. 새로고침하면 리뷰가 사라져요.","This browser blocked saving — reviews reset on reload."],
  thanks:["평가를 등록했어요!","Your rating is in!"],
  fmtBag:["봉지","Bag"],
  fmtCup:["컵","Cup"],
  sibTitle:["다른 형태 보기","Other forms"],
  sibBigBowl:["큰사발","Big bowl"],
  sibSmallCup:["소컵","Small cup"],
  sibBigCup:["큰컵","Big cup"],
  sibBowl:["사발","Bowl"],
  fmtBothNote:["봉지·컵 두 가지로 나와요","Comes as both bag and cup"],
  legendB:["비교","Compare"],
  compareLbl:["비교할 라면","Compare with"],
  compareNone:["비교 안 함","No comparison"],
  colAxis:["지표","Axis"],
  colDiff:["차이","Diff"],
  close:["닫기","Close"],
  cmpEmpty:["다른 라면을 고르면 8각형이 겹쳐서 나와요. 아래 표에서 항목별 차이도 볼 수 있어요.","Pick another ramen to overlay its octagon — the table below shows the gap per axis."],
  price:["가격","Price"],
  posterMall:["공식 판매몰 상품 이미지","Brand store image"],
  posterNone:["포스터 준비 중","Poster coming"],
  posterSlot:["제조사 공식 포스터 등록","Maker poster slot"],
  posterToast:["제조사가 공식 포스터를 주면 이 틀에 그대로 걸리도록 자리를 비워 뒀어요.","When a maker sends an official poster, it drops into this frame."],
  posterAlt:["제품 포스터","Product poster"],
  priceConv:["편의점 기준가","Convenience-store price"],
  rrpNote:["라면은 오픈프라이스 대상이라 희망소비자가격 표기가 의무가 아니에요. 그래서 제품에 가격이 찍혀 나오지 않고, 편의점 판매가를 기준가로 씁니다.","Ramen falls under Korea's open-price system, so a printed recommended retail price is not required. The convenience-store price stands in as the reference."],
  lowest:["최저가","Lowest"],
  unitSort:["환산가순","unit price, lowest first"],
  perBag:["봉당","per bag"],
  perCup:["개당","per cup"],
  perBagShort:["봉","bag"],
  perCupShort:["개","cup"],
  priceNote:["가격은 프로토타입 예시 데이터예요. 실제 판매가와 다를 수 있어요.","Prices are prototype sample data — not live prices."],
  priceTitle:["최저가 비교","Lowest price"],
  priceSub:["같은 라면이라도 봉지·컵, 구성(몇 입)에 따라 값이 달라서 봉당·개당 가격으로 줄을 세웠어요.","Prices differ by bag or cup and pack size, so everything is ranked by unit price."],
  priceTabNotice:["희망소비자가격 대신 편의점 기준가를 쓰고, 구매 사이트 최저가는 예시 데이터로 채웠어요.","We use convenience-store prices as the reference and fill purchase-site lows with sample data."],
  rankTitle:["평가 순위","Ranking"],
  rankSub:["사람들이 남긴 평가를 모아 일간·주간·월간으로 정리했어요. 순위를 누르면 바로 상세로 갑니다.","Ratings gathered into daily, weekly and monthly charts. Tap a row to open it."],
  rankDay:["일간","Daily"],
  rankWeek:["주간","Weekly"],
  rankMonth:["월간","Monthly"],
  colNo:["순위","#"],
  colRamen:["라면","Ramen"],
  colScore:["점수","Score"],
  colDelta:["변동","Change"],
  rankNote:["점수는 평균 별점·리뷰 수·기간별 흐름에 내 TOP 5 가중 점수를 더한 예시 값이에요. 실제 집계가 아닙니다.","Each score mixes average stars, review count and a period trend, plus your TOP 5 points. Sample data, not a real tally."],
  rankReviews:["리뷰","reviews"],
  rankAll:["전체","All"],
  rankSoup:["국물라면","Soup"],
  rankStir:["볶음·비빔면","Stir-fry·Bibim"],
  rankSpicy:["맵기 순","Spiciness"],
  rankHeatCol:["매운맛","Heat"],
  rankHeatOf:["매운맛 {v}/5","Heat {v}/5"],
  rankSubSoup:["국물라면만 모아 1위부터 다시 매겼어요. 내 TOP 5 가중 점수도 그대로 더해집니다.","Soup ramen only, re-ranked from #1. Your TOP 5 points still count."],
  rankSubStir:["볶음·비빔·짜장처럼 국물 없는 면만 모아 1위부터 다시 매겼어요. 내 TOP 5 가중 점수도 그대로 더해집니다.","Only brothless noodles — stir-fry, bibim and black bean — from #1. Your TOP 5 points still count."],
  rankSubSpicy:["기간과 상관없이 매운맛 수치로만 줄을 세운 순위예요. 기간 선택은 잠시 꺼집니다.","Ordered by heat alone, whatever the period — the period tabs are off while you are here."],
  rankSpicyNote:["맵기 순은 8각 맛 지표의 매운맛 수치(1~5)로 줄을 세웁니다. 동점이면 순위 점수·평균 별점 순이고, 기간은 쓰지 않아요.","Spiciness order sorts on the Heat value (1–5) from the 8-axis profile. Ties go to ranking score, then average stars, and no period applies."],
  rankCatNote:["점수는 평균 별점·리뷰 수·기간별 흐름에 내 TOP 5 가중 점수를 더한 예시 값이에요. 이 목록은 고른 분류 안에서만 1위부터 다시 매긴 순위입니다.","Scores mix average stars, review count and a period trend plus your TOP 5 points. This list is re-ranked from #1 within the chosen category only."],
  /* --- discontinued petition --- */
  tabPetition:["단종 청원","Petition"],
  petTitle:["단종·재출시 청원","Discontinued · Petition"],
  petSub:["사라진 라면에 공감을 눌러 재출시 청원을 모아 보세요. 공감이 많은 순서로 줄을 세우고, 추억 한마디도 남길 수 있어요.","Add your cheer to a ramyun that is gone. The list ranks by cheers, and you can leave a line of memory."],
  petSumMine:["내 공감 <b>{n}</b>곳","Your cheers <b>{n}</b>"],
  petSumTotal:["전체 <b>{n}</b>표","<b>{n}</b> cheers total"],
  petSort:["공감 많은 순","Most cheered"],
  petCheer:["재출시 공감","Cheer"],
  petCheered:["공감했어요. 청원 순위가 다시 매겨집니다.","Cheered — the petition re-ranks."],
  petUncheered:["공감을 취소했어요","Cheer removed"],
  petMemo:["추억 한마디","A memory"],
  petMemoPh:["이 라면의 추억을 한 줄로 (최대 60자)","One line of memory (max 60)"],
  petMemoSend:["남기기","Post"],
  petMemoSaved:["추억을 남겼어요","Memory saved"],
  petMemoEmpty:["한마디를 먼저 적어 주세요","Write something first"],
  petMemos:["내 추억","My memory"],
  petNoMemo:["아직 남긴 추억이 없어요","No memory left yet"],
  petNote:["공감 수는 예시로 채운 값이고, 내 공감과 추억 한마디는 이 기기에 저장돼요. 단종 라면은 지금 팔지 않아 최저가 비교와 현역 TOP 5 대상이 아니에요.","Cheer counts are sample figures; your cheers and memories are saved on this device. Discontinued ramyun are not sold, so they stay out of the price list and TOP 5."],
  petBackTitle:["이미 돌아온 라면","Already back"],
  petBackBody:["청원이 실제로 이뤄진 사례도 있어요. 보글보글 찌개면이 1999년 출시 뒤 2011년 단종됐다가 2016년 보글보글 부대찌개면으로 다시 나와 지금도 팔리고, 삼양라면 골드는 1982년 제품이 2020년 한정판으로 돌아왔습니다. 꼬꼬면도 2015년 무렵 매대에서 사라졌다가 2025년 봄 새 포장으로 돌아와서, 청원 목록에서 빼고 현역 도감으로 옮겼어요.","Petitions have worked before: Bogle Bogle Jjigae Myeon (1999) was discontinued in 2011 and came back in 2016 as Bogle Bogle Budae-jjigae Myeon, still sold today; Samyang Ramyun Gold (1982) returned as a limited run in 2020. Kokomen vanished around 2015 too and came back in spring 2025 in a new pack, so it moved out of this list and into the live dex."],
  petStatusOff:["단종","Discontinued"],
  petStatusOrig:["오리지널 종료","Original retired"],
  tfTitle:["8지표로도 평가하기","Rate the 8 axes too"],
  tfHint:["선택","optional"],
  globalTitle:["해외 구매 · 제조사 입점 예정","Global orders · brand stores coming"],
  globalSub:["해외 라면과 해외 유저까지 넓힐 준비 중이에요","Stretching to global ramen and global eaters"],
  globalToast:["해외 라면 확장과 제조사 직접 구매(커머스)를 준비 중인 단계예요.","We're building toward global ramen and buying direct from makers."],
  visionTitle:["지금은 1단계 — 한국 라면 도감","Step 1 today — the Korean ramen dex"],
  visionBody:["먹던 것만 먹지 않도록 라면을 하나씩 설명하고, 제품 포스터와 8각 맛 지표·가격·사람들의 평가를 한 화면에 모으는 중이에요. 데이터가 쌓이면 해외 라면으로 넓히고, 제조사가 자기 제품 포스터를 직접 올리고 구매까지 이어지는 단계로 갈 계획이에요.","We explain each bowl and gather its product poster, 8-axis profile, price and real ratings in one place, so you stop eating only the usual. As data builds we widen to global ramen — then to makers posting their own posters and selling direct."],
  step1:["한국 라면 도감 · 맛 평가","Korean ramen dex · ratings"],
  step2:["해외 라면 확장","Global ramen"],
  step3:["제조사 컨택 · 공식 포스터","Makers · official posters"],
  foot:["Ramen Dex · v29","Ramen Dex · v29"],
  footSub:["형태·가격·순위·단종 청원 공감 수는 예시 데이터예요. 현역 포스터는 각 제조사 공식 판매몰 이미지, 단종 라면은 옛 포장 실물 사진을 씁니다.","Formats, prices, rankings and cheer counts are sample data. Live posters use each maker's official store image; discontinued bowls use period packaging photos."],

  /* --- my top 5 --- */
  t5Title:["나만의 TOP 5","My TOP 5"],
  t5Sub:["먹어 본 라면 중 최대 5개를 골라 순서를 정해 보세요. 1위 5점부터 5위 1점까지 순위 탭 점수에 그대로 더해집니다.","Pick up to five favourites and rank them. 1st is worth 5 points down to 1 for 5th — added straight into the ranking."],
  t5LegendRank:["{n}위 {p}점","#{n} = {p} pt"],
  t5Count:["{n}/5 담김","{n} of 5 picked"],
  t5Live:["순위에 반영됨","counted in the ranking"],
  t5Add:["라면 담기","Add ramen"],
  t5Save:["저장","Save"],
  t5Saved:["저장했어요 · 순위에 반영됐어요","Saved — ranking updated"],
  t5Clear:["전체 비우기","Clear all"],
  t5ClearConfirm:["내 TOP 5를 비울까요? 순위에 더해지던 점수도 함께 빠져요.","Clear your TOP 5? The bonus points leave the ranking too."],
  t5Cleared:["TOP 5를 비웠어요","TOP 5 cleared"],
  t5EmptySlot:["아직 비어 있어요","Still empty"],
  t5Pick:["담기","Pick"],
  t5Picked:["{name} · {n}위에 담았어요","{name} added at #{n}"],
  t5Removed:["{name} 뺐어요","Removed {name}"],
  t5Moved:["순서를 바꿨어요","Order changed"],
  t5Already:["이미 담겨 있어요","Already in your TOP 5"],
  t5Full:["TOP 5가 다 찼어요. 하나를 빼고 담아 주세요.","Your TOP 5 is full — remove one first."],
  t5MoveUp:["위로","Move up"],
  t5MoveDown:["아래로","Move down"],
  t5Remove:["빼기","Remove"],
  t5PickTitle:["담을 라면 고르기","Pick a ramen"],
  t5SearchPh:["라면 이름, 제조사로 찾기","Find by name or brand"],
  t5PickerEmpty:["담을 수 있는 라면이 없어요","No ramen left to pick"],
  t5BadgeOn:["내 TOP 5 반영 중","Your TOP 5 is counted"],
  t5BadgeOff:["내 TOP 5가 비어 있어요","Your TOP 5 is empty"],
  t5BadgeOffSub:["담으면 순위에 점수가 바로 더해져요. 1위 5점·5위 1점.","Pick a few and the points land in the ranking — 5 for 1st, 1 for 5th."],
  t5Edit:["수정","Edit"],
  t5Make:["TOP 5 만들기","Build your TOP 5"],
  t5RankFlag:["내 {n}위 {p}","Mine #{n} {p}"],
  t5SheetAdd:["내 TOP 5에 담기","Add to my TOP 5"],
  t5SheetAt:["내 TOP 5 {n}위 · 빼기","My TOP 5 #{n} · remove"],
  t5Pts:["점","pt"],
  badgeNew:["신제품","NEW"],
  userTag:["이용자 제보","User report"],
  releasedOn:["출시 {d}","Released {d}"],
  rpOpen:["라면 추가 제보","Report a ramen"],
  adOpen:["관리자 검수","Admin review"],
  adBadgeAria:["대기 {n}건","{n} pending"],
  rpTitle:["라면 추가 제보","Report a ramen"],
  rpSub:["제보한 라면은 바로 도감에 올라가지 않고 관리자 승인 대기열로 들어갑니다.","Your report does not go live immediately — it waits in the admin approval queue."],
  rpName:["라면 이름","Ramen name"],
  rpNamePh:["예: 사천짜파게티","e.g. Sacheon Jjapagetti"],
  rpBrand:["제조사","Maker"],
  rpBrandPh:["예: 농심","e.g. Nongshim"],
  rpForms:["형태","Format"],
  rpCat:["종류","Type"],
  rpDate:["출시일","Release date"],
  rpOpt:["선택","optional"],
  rpDesc:["한줄 특징","One line"],
  rpDescPh:["예: 마라 향을 더한 매운 짜장","e.g. spicy black bean with mala"],
  rpImg:["이미지 URL","Image URL"],
  rpNote:["이미지는 제조사 공식몰·공식 페이지 주소만 넣어 주세요. 비워 두면 브랜드 색 포스터로 대신 나옵니다.","Use an official store or brand page image address. Leave it blank and a brand-colour poster stands in."],
  rpSubmit:["관리자 승인 요청","Send for approval"],
  rpFoot:["제보는 이 기기에 저장되고, 관리자 검수에서 승인하면 도감에 올라갑니다.","Reports are saved on this device and join the dex once an admin approves them."],
  rpDone:["관리자 승인 대기열에 올렸어요","Added to the admin approval queue"],
  rpNeed:["라면 이름과 제조사를 적어 주세요","Please fill in the name and maker"],
  rpNeedFmt:["형태를 하나 이상 골라 주세요","Pick at least one format"],
  rpBadImg:["이미지 URL은 http(s)로 시작해야 해요","The image URL must start with http(s)"],
  adTitle:["관리자 검수","Admin review"],
  adPin:["관리자 PIN","Admin PIN"],
  adPinSub:["대기 중인 제보를 확인하려면 PIN을 입력하세요.","Enter the PIN to review pending reports."],
  adPinHint:["프로토타입 체험용 PIN은 0000입니다.","The prototype PIN is 0000."],
  adPinGo:["확인","Unlock"],
  adPinWrong:["PIN이 맞지 않아요","That PIN is not right"],
  adPinOk:["관리자 모드를 열었어요","Admin mode unlocked"],
  adPinFoot:["이 PIN은 프로토타입용 자리표시자이고, 실제 서비스에서는 계정 권한으로 대체됩니다.","This PIN is a prototype placeholder; a real service would use account permissions."],
  adSkip:["PIN 없이 바로 열기 (체험용)","Skip the PIN (prototype)"],
  adListSub:["대기 중인 제보 {n}건을 승인하거나 반려할 수 있어요.","Approve or reject the {n} pending report(s)."],
  adEmpty:["대기 중인 제보가 없어요","No reports waiting"],
  adApprove:["승인해서 도감에 올리기","Approve and add to dex"],
  adReject:["반려","Reject"],
  adApproved:["{name} 승인 완료 · 도감 {n}종","Approved {name} — {n} ramyun in the dex"],
  adRejected:["{name} 반려했어요","Rejected {name}"],
  adFoot:["승인하면 검색·순위·TOP 5·상세 화면에 바로 반영되고 이 기기에 저장됩니다.","Approved items work in search, ranking, TOP 5 and detail at once, and are saved on this device."],
  t5Note:["순위 점수 = 평균 별점·리뷰 수·기간별 흐름에 내 TOP 5 가중 점수를 더한 값이에요. TOP 5를 바꾸면 순위와 등락이 그 자리에서 다시 계산됩니다.","Score = average stars, review count and a period trend, plus your TOP 5 points. Change your TOP 5 and the ranking and its movement are recalculated on the spot."],
  /* --- ramen olympics (이상형 월드컵) --- */
  tabOlympics:["올림픽","Olympics"],
  olyTitle:["라면 올림픽","Ramen Olympics"],
  olySub:["종목과 강수를 고르면 토너먼트 대진이 짜여요. 한 경기씩 눌러 우승 라면을 가려 보세요.","Pick an event and a bracket size, then tap through one match at a time until one bowl is left."],
  olyCatLbl:["종목","Event"],
  olySizeLbl:["강수","Bracket"],
  olyAll:["전체 라면","All ramen"],
  olySoup:["국물라면","Soup ramen"],
  olyStir:["볶음·비빔면","Stir-fry · Bibim"],
  olyAllShort:["전체","All"],
  olySoupShort:["국물","Soup"],
  olyStirShort:["볶음·비빔","Stir"],
  olyCnt:["{n}종","{n} bowls"],
  olyHintFull:["{n}종 중 {s} 대진을 뽑아요. 한 경기씩 눌러 결승까지 가면 우승 라면이 정해져요.","{s} bowls are drawn from {n} — tap through every match to the final."],
  olyHintStir:["볶음·비빔면은 {n}종이라 가장 큰 대진이 {s}예요. 32강은 잠겨 있어요.","Only {n} brothless noodles, so the biggest bracket is {s} — Top 32 stays locked."],
  olyStart:["올림픽 시작하기","Start the bracket"],
  olyMatchOf:["{a} / {b} 경기","Match {a} of {b}"],
  olyPickHint:["이거 선택","Pick this"],
  olyPickAria:["{name} 선택","Pick {name}"],
  olyAdvance:["{name} · {round} 진출","{name} through to the {round}"],
  olyQuit:["그만두기","Quit bracket"],
  olyQuitToast:["올림픽을 그만뒀어요","Bracket abandoned"],
  olyWinKicker:["우승","Champion"],
  olyWinMeta:["{cat} · {size} 우승","{cat} · {size} champion"],
  olyWinComment:["{ax} {v}/5가 무기였어요. {n}경기를 버티고 마지막에 남은 한 그릇.","{ax} at {v}/5 was the weapon — {n} matches later, this is the bowl left standing."],
  olyMore:["자세히 보기","See details"],
  olyAgain:["다시 하기","Run it again"],
  olyOther:["다른 종목 고르기","Pick another event"],
  olyRunner:["준우승 · {name}","Runner-up · {name}"],
  olyHistTitle:["역대 우승 기록","Past champions"],
  olyHistCount:["총 {n}회","{n} runs"],
  olyHistCount1:["총 {n}회","{n} run"],
  olyHistEmpty:["아직 우승 기록이 없어요. 첫 올림픽을 시작해 보세요.","No champion yet — start your first bracket."],
  olyChampCount:["{n}회 우승","{n} wins"],
  olyChampCount1:["{n}회 우승","{n} win"],
  olyClear:["기록 지우기","Clear history"],
  olyClearConfirm:["올림픽 우승 기록을 모두 지울까요?","Clear every past champion?"],
  olyCleared:["우승 기록을 지웠어요","Champion history cleared"],
  olyNote:["대진과 우승 기록은 이 기기에 저장되고, 기록은 최근 40회까지 남아요. 우승 라면은 8각 맛 지표가 가장 높은 항목으로 코멘트를 붙입니다.","Draws and champions are saved on this device, up to the last 40 runs. The winning note quotes the bowl's highest 8-axis score."],
  olyShort:["{n}종뿐이라 이 강수는 열 수 없어요","Only {n} bowls — this bracket cannot open"]
};
const LS3 = "ramenDex:v3";
const LS2 = "ramenDex:v2";
const LS1 = "ramenDex:v1";
/* 로컬 모드에서 개발자에게 온 한마디를 쌓아 두는 키 (도감 저장분과 분리) */
const LSFB = "ramenDex:feedback:v1";
const FB_MAX = 200;
/* ---------- v9 계정·클라우드 문구 ---------- */
Object.assign(S, {
  acctLogin:["로그인","Log in"],
  acctOff:["로컬 모드","Local"],
  acctOpen:["내 계정 · {name}","My account · {name}"],
  authTitle:["계정","Account"],
  authSubCloud:["구글·카카오 로그인이나 이메일 매직링크로 시작하면 리뷰, 내 TOP5, 청원 공감, 올림픽 기록이 계정에 저장되고 모든 이용자의 순위에 함께 반영돼요.",
    "Sign in with Google, Kakao or an email magic link. Your reviews, TOP 5, cheers and draws live in your account and count toward everyone's ranking."],
  authSubLocal:["지금은 로컬 미리보기 모드예요. config.js에 Supabase 주소와 anon key를 넣으면 계정 기능이 켜집니다.",
    "This is the local preview. Add your Supabase URL and anon key to config.js to switch accounts on."],
  authLocalNote:["Supabase 설정이 비어 있어 리뷰·TOP5·청원·제보가 이 브라우저에만 저장됩니다.",
    "No Supabase config yet, so reviews, TOP 5, petitions and reports stay in this browser."],
  authLocalFoot:["배포하려면 config.js의 두 값을 채우고 supabase/schema.sql, supabase/seed.sql을 실행하세요. (DEPLOY.md 참고)",
    "To deploy, fill the two values in config.js and run supabase/schema.sql and supabase/seed.sql. See DEPLOY.md."],
  authGoogle:["Google로 계속하기","Continue with Google"],
  authKakao:["카카오로 계속하기","Continue with Kakao"],
  authOr:["또는","or"],
  authEmailLbl:["이메일 매직링크","Email magic link"],
  authEmailPh:["you@example.com","you@example.com"],
  authEmailGo:["매직링크 보내기","Send magic link"],
  authSending:["보내는 중…","Sending…"],
  authEmailHint:["메일로 온 링크를 누르면 바로 로그인돼요. 처음이면 계정이 만들어집니다.",
    "Tap the link in the mail and you are in. A new account is created on first use."],
  authLinkSent:["{email}로 로그인 링크를 보냈어요. 메일함을 확인해 주세요.","Sent a login link to {email}. Check your inbox."],
  authNeedEmail:["이메일 주소를 확인해 주세요","Please check the email address"],
  authSignedIn:["로그인했어요 · {name}","Signed in · {name}"],
  authSignedOut:["로그아웃했어요. 이 기기 저장으로 돌아갑니다.","Signed out — back to this device's storage."],
  authSignOut:["로그아웃","Sign out"],
  authAdmin:["검수 대기열 열기","Open review queue"],
  authAdminBadge:["관리자","Admin"],
  authStats:["내 리뷰 {r}개 · TOP5 {t}/5 · 청원 공감 {c}개","My reviews {r} · TOP 5 {t}/5 · cheers {c}"],
  authError:["동기화 오류: {msg}","Sync error: {msg}"],
  linkSent:["로그인 링크를 보냈어요","Login link sent"],
  cloudOff:["Supabase 설정이 비어 있어 계정 기능이 꺼져 있어요","Accounts are off until Supabase is configured"],
  syncFail:["서버 저장에 실패했어요. 잠시 후 다시 시도해 주세요.","Could not reach the server. Please try again."],
  rpFail:["제보를 보내지 못했어요. 잠시 후 다시 시도해 주세요.","Could not send the report. Please try again."],
  adApproveFail:["승인하지 못했어요. 관리자 권한과 연결을 확인해 주세요.","Approval failed. Check your admin rights and connection."],
  adRejectFail:["반려하지 못했어요. 잠시 후 다시 시도해 주세요.","Rejection failed. Please try again."],
  adSignSub:["관리자 검수는 로그인한 계정의 권한으로 열립니다.","Admin review opens with the rights of your signed-in account."],
  adSignHint:["먼저 로그인한 뒤, admin_users에 등록된 계정인지 확인합니다.","Sign in first — we then check whether the account is listed in admin_users."],
  adSignIn:["로그인하기","Sign in"],
  adNoAdmin:["이 계정에는 관리자 권한이 없어요.","This account has no admin rights."],
  adNoAdminFoot:["admin_users 테이블에 {email}을(를) 추가하면 검수 대기열이 열립니다.","Add {email} to the admin_users table to open the review queue."]
});

/* ---------- v10 다국어 · 나라별 순위 문구 ---------- */
Object.assign(S, {
  langLbl:["언어","Language"],
  metaCount:["{n}종의 라면","{n} ramen"],
  metaMine:["내 리뷰 {n}","your reviews {n}"],
  ctryAll:["전체","All"],
  ctryKR:["한국","Korea"],
  ctryUS:["미국","USA"],
  ctryCN:["중국","China"],
  ctryJP:["일본","Japan"],
  ctryTH:["태국","Thailand"],
  ctryVN:["베트남","Vietnam"],
  ctryMX:["멕시코·중남미","Mexico & LatAm"],
  ctryEU:["유럽","Europe"],
  ctrySub:["국가를 고르면 그 나라에서 잘 팔리는 순서로 다시 매깁니다. 각 줄의 🇰🇷 배지는 같은 라면의 한국 순위예요.",
    "Pick a country to re-rank by what sells there. The 🇰🇷 badge on each row is that bowl's Korean rank."],
  ctryNote:["국가별 순위는 각 시장의 실제 K-라면 인기 경향을 시드 가중치로 깔고, 그 나라 이용자의 TOP5·리뷰 점수를 더해 계산합니다. 초기라 예시 값이 섞여 있어요.",
    "Each country chart starts from that market's real K-ramen popularity weights, then adds that country's TOP 5 and review scores. Early on, sample data is mixed in."],
  ctryHeadTop:["{name} 1위 {ramen} · 한국 {kr}위","{name} #1 {ramen} · Korea #{kr}"],
  ctryKrRank:["🇰🇷 {n}위","🇰🇷 #{n}"],
  ctryDiffUp:["한국보다 {n}계단 위","{n} places higher than Korea"],
  ctryDiffDown:["한국보다 {n}계단 아래","{n} places lower than Korea"],
  ctryDiffSame:["한국과 같은 순위","Same rank as Korea"],
  ctrySaved:["내 국가를 {name}로 바꿨어요","Country set to {name}"],
  ctryHint:["내 리뷰와 TOP 5가 이 나라 순위에 반영됩니다","Your reviews and TOP 5 count on this country's chart"],
  ctryColVs:["한국 순위","vs Korea"],
  t5Country:["내 국가 · TOP 5","My country · TOP 5"],
  rvCountry:["평가 국가","Reviewing as"],
  priceNoteGl:["가격은 프로토타입 예시 값이고, 링크는 해외 몰 검색으로 연결됩니다. 실제 판매가·배송비는 다를 수 있어요.",
    "Prices are prototype samples; links open overseas store searches. Real prices and shipping differ."]
});

/* ---------- v14 찜 · 정렬 문구 ---------- */
Object.assign(S, {
  fFav:["찜한 것만","Favorites only"],
  priceUnknown:["미공개","TBA"],
  priceUnknownNote:["공식 판매가가 아직 공개되지 않아 가격 비교를 잠시 쉽니다.","No official price has been published yet, so price comparison is skipped."],
  favBtn:["찜","Save"],
  favBtnOn:["찜함","Saved"],
  favSaved:["찜한 라면에 담았어요","Added to favorites"],
  favRemoved:["찜에서 뺐어요","Removed from favorites"],
  favLine:["찜 {n}종","{n} saved"],
  recentTitle:["최근 본 라면","Recently viewed"],
  recentClear:["기록 지우기","Clear history"],
  recentCleared:["최근 본 기록을 지웠어요","Recently viewed cleared"],
  sortLbl:["정렬","Sort"],
  sortDefault:["기본순","Default"],
  sortPrice:["가격 낮은 순","Lowest price"],
  sortRating:["평점 높은 순","Top rated"],
  sortHeat:["맵기 순","Spiciest"],
  /* v21: 영양 기준 정렬·필터 + 검색 자동완성 */
  sortKcal:["칼로리 낮은 순","Fewest calories"],
  sortSodium:["나트륨 낮은 순","Least sodium"],
  fLight:["가벼운 한 끼","Light meal"],
  fMicro:["전자레인지","Microwave"],
  pbLbl:["가격대","Price"],
  pbAll:["전체 가격","Any price"],
  pbLow:["1,000원 이하","₩1,000 or less"],
  pbMid:["1,000~1,500원","₩1,000–1,500"],
  pbHigh:["1,500원 초과","Over ₩1,500"],
  shareBtn:["공유","Share"],
  shareCopy:["이 라면 링크 복사","Copy link to this ramen"],
  shareCopied:["링크를 복사했어요. 붙여넣으면 이 라면이 바로 열려요.","Link copied — paste it and this ramen opens right away."],
  shareManual:["링크: {url}","Link: {url}"],
  revTitle:["재출시 성공","Back from discontinuation"],
  revSub:["단종 청원이 이뤄진 라면 — 지금 도감에서 볼 수 있어요","Petitions that worked — these are back on the shelf"],
  revBadge:["재출시 성공","Revived"],
  pkShare:["이 결과 공유","Share this pick"],
  pkShareHead:["오늘의 라면: {name}","Today’s pick: {name}"],
  t5Share:["TOP 5 공유","Share my TOP 5"],
  t5ShareHead:["나만의 라면 TOP 5","My ramen TOP 5"],
  nutriLine:["{kcal}kcal · 나트륨 {na}mg","{kcal} kcal · {na} mg sodium"],
  nutriKcal:["{kcal}kcal","{kcal} kcal"],
  suggHead:["추천 검색어","Suggestions"]
});

/* ---------- v11 간편 제보 · 관리자 편집 · 개발자 피드백 문구 ---------- */
Object.assign(S, {
  rpSub:["사진 한 장이나 한 줄이면 충분해요. 자세한 내용은 아는 만큼만 밑에서 채워 주세요.",
    "A photo or one line is enough. Fill in the rest below only if you know it."],
  rpPhotoLbl:["라면 사진","Ramen photo"],
  rpPhotoPick:["사진 선택","Choose a photo"],
  rpPhotoChange:["사진 바꾸기","Change"],
  rpPhotoDel:["사진 빼기","Remove"],
  rpPhotoHint:["봉지·컵 앞면이 보이게 찍은 사진이면 충분해요. 크기는 자동으로 줄여서 저장합니다.",
    "A shot of the front of the pack or cup is enough. The photo is resized automatically."],
  rpMemoLbl:["한 줄 제보","One line"],
  rpMemoPh:["예: 옛날에 먹던 ㅇㅇ라면 찾아주세요 / 편의점에서 본 신상이에요",
    "e.g. Looking for a ramen I ate as a kid / saw a new one at the store"],
  rpNeed2:["사진이나 한 줄 제보 중 하나는 있어야 해요","Add a photo or a one-line note"],
  rpPhotoFail:["사진을 읽지 못했어요. 다른 사진으로 다시 시도해 주세요.","Could not read that photo. Please try another one."],
  rpMoreOpen:["상세 정보 직접 입력하기 (선택)","Add details (optional)"],
  rpMoreClose:["상세 정보 접기","Hide details"],
  rpDetailNote:["이름·제조사를 적어 두면 관리자 검토가 빨라져요.","Adding the name and maker helps the admin review go faster."],
  rpPhotoOnlyName:["사진 제보","Photo report"],
  rpSubmit:["제보 보내기","Send report"],
  adTabQueue:["검수 대기 {n}","Queue {n}"],
  adTabDex:["도감 편집","Edit dex"],
  adTabFb:["유저 피드백 {n}","Feedback {n}"],
  adEdit:["검토·수정","Review"],
  adApproveNow:["그대로 승인","Approve"],
  adEditorTitle:["제보 검토·수정","Review report"],
  adEditorItemTitle:["라면 정보 수정","Edit ramen"],
  adEditorSub:["값을 고친 뒤 승인하면 그 내용 그대로 도감에 올라갑니다.","Edit the values first — the bowl joins the dex exactly as saved here."],
  adEditorItemSub:["사진을 넣거나 교체하고, 이름·가격·맛 지표를 고쳐 저장하세요.","Add or replace the photo, fix the name, price and taste, then save."],
  adRepPhoto:["제보 사진","Reported photo"],
  adRepMemo:["제보 메모","Reporter note"],
  adUsePhoto:["이 사진을 포스터로 쓰기","Use as poster"],
  adNoRepPhoto:["제보 사진 없음","No photo attached"],
  adNameKo:["이름 · 한국어","Name · Korean"],
  adNameEn:["이름 · 영어","Name · English"],
  adBrandKo:["제조사 · 한국어","Maker · Korean"],
  adBrandEn:["제조사 · 영어","Maker · English"],
  adCatLbl:["종류","Type"],
  adDateLbl:["출시일","Release date"],
  adDescKo:["설명 · 한국어","Description · Korean"],
  adDescEn:["설명 · 영어","Description · English"],
  adPosterLbl:["포스터","Poster"],
  adPosterUrlLbl:["포스터 이미지 URL","Poster image URL"],
  adPosterUrlPh:["https:// (제조사 공식 이미지)","https:// (official brand image)"],
  adPosterFile:["파일에서 고르기","Choose a file"],
  adPriceBag:["봉지 기준가","Bag price"],
  adPriceCup:["컵 기준가","Cup price"],
  adPricePh:["예: 1200","e.g. 1200"],
  adTasteLbl:["8축 맛 지표","8-axis taste"],
  adSaveApprove:["저장하고 승인","Save & approve"],
  adSaveItem:["저장","Save"],
  adCancel:["취소","Cancel"],
  adNeedName:["라면 이름을 적어 주세요","Add the ramen name"],
  adSavedApprove:["{name} 승인했어요 · 도감 {n}종","Approved {name} — {n} ramyun in the dex"],
  adSavedItem:["{name} 정보를 저장했어요","Saved {name}"],
  adSaveFail:["저장하지 못했어요. 관리자 권한과 연결을 확인해 주세요.","Could not save. Check your admin rights and connection."],
  adDexSearch:["수정할 라면 찾기","Find a ramen to edit"],
  adDexEmpty:["찾는 라면이 없어요","No ramen found"],
  adNoPoster:["포스터 없음","No poster"],
  adNeedPoster:["사진을 넣을 라면을 고르세요","Pick a ramen to add a photo to"],
  adNoEdit:["수정할 항목을 찾지 못했어요","That entry could not be found"],
  adBack:["‹ 목록으로","‹ Back to list"],
  adFbTitle:["유저 피드백","User feedback"],
  adFbSub:["이용자가 보낸 기능 요청과 한마디는 관리자만 볼 수 있어요.","Feature requests and notes from users are visible to admins only."],
  adFbEmpty:["아직 받은 피드백이 없어요","No feedback yet"],
  adFbAnon:["익명","Anonymous"],
  adFbCount:["{n}건","{n}"],
  adFbLoad:["불러오는 중…","Loading…"],
  adFbFail:["피드백을 불러오지 못했어요. app_feedback 테이블과 권한을 확인해 주세요.",
    "Could not load feedback. Check the app_feedback table and its policies."],
  fbOpen:["개발자에게 한마디","Message the developer"],
  fbTitle:["개발자에게 한마디","Message the developer"],
  fbSub:["불편한 점이나 원하는 기능을 편하게 적어 주세요. 적어 주신 내용은 관리자 화면으로 바로 전달됩니다.",
    "Tell us what is awkward or what you want next. Your note goes straight to the admin screen."],
  fbContact:["닉네임 또는 이메일","Nickname or email"],
  fbContactPh:["선택 · 답장 받을 주소가 있으면 적어 주세요","Optional · leave a way to reply"],
  fbBody:["하고 싶은 말","Your message"],
  fbBodyPh:["예: 컵라면만 모아 보는 필터가 있으면 좋겠어요","e.g. A filter that shows cup ramyun only"],
  fbSubmit:["보내기","Send"],
  fbDone:["잘 받았어요. 고마워요!","Got it — thank you!"],
  fbNeed:["내용을 한 줄이라도 적어 주세요","Write at least a line"],
  fbFoot:["보내 주신 글은 관리자 화면에서만 확인해요.","Your note is only visible on the admin screen."],
  fbFail:["보내지 못했어요. 잠시 후 다시 시도해 주세요.","Could not send it. Please try again."]
});

const CAT = {soup:"catSoup", stir:"catStir", mix:"catMix", jjajang:"catJjajang"};
const FILTERS = [
  {id:"all", key:"all"},
  {id:"eaten", key:"eatenOnly", eaten:true},
  {id:"untried", key:"uneatenOnly", untried:true},
  {id:"fav", key:"fFav", fav:true},
  {id:"new", key:"fNew"},
  {id:"soup", key:"fSoup"},
  {id:"stir", key:"fStir"},
  {id:"jjajang", key:"fJjajang"},
  {id:"hot", key:"fHot", hot:true},
  {id:"light", key:"fLight", light:true},
  {id:"micro", key:"fMicro", micro:true}
];
/* ---------- 가격대 필터 (v24) ----------
   가격이 확인된 라면만 대상으로 한다. bag/cup 중 싼 쪽을 기준으로
   1,000원 이하 · 1,000~1,500원 · 1,500원 초과 세 구간으로 나눈다.
   가격이 미공개(null)인 라면은 어느 구간에도 넣지 않고 '전체'에서만 보인다. */
const PRICE_BANDS = [
  {id:"all", key:"pbAll"},
  {id:"low", key:"pbLow", max:1000},
  {id:"mid", key:"pbMid", min:1000, max:1500},
  {id:"high", key:"pbHigh", min:1500}
];
function priceUnit(item) {
  /* 카드에 보이는 '최저가'와 같은 값을 쓴다. 그래야 필터 결과가 화면 가격과 어긋나지 않는다. */
  try {
    const c = cheapest(item);
    if (c && typeof c.unit === "number" && isFinite(c.unit) && c.unit > 0) return c.unit;
  } catch (e) {}
  const p = (item && item.price) || {};
  const vals = [p.bag, p.cup].filter(v => typeof v === "number" && isFinite(v) && v > 0);
  return vals.length ? Math.min.apply(null, vals) : null;
}
function inPriceBand(item, band) {
  if (!band || band === "all") return true;
  const def = PRICE_BANDS.filter(b => b.id === band)[0];
  if (!def) return true;
  const v = priceUnit(item);
  if (v === null) return false;
  if (def.max !== undefined && v > def.max) return false;
  if (def.min !== undefined && v <= def.min) return false;
  return true;
}
function priceBandCount(id) {
  return RAMEN.filter(r => inPriceBand(r, id)).length;
}
/* ---------- 먹어본 라면 기록 (v13) ----------
   리뷰·TOP5와 별개로 '이건 먹어봤다'만 모은다. 기기 저장 전용이라
   localStorage 키를 따로 두어 저장 구조(ramenDex:v3)를 건드리지 않는다. */
const EAT_KEY = "ramenDex:eaten:v1";
const EAT = (() => {
  try {
    const o = JSON.parse(localStorage.getItem(EAT_KEY) || "{}");
    return (o && typeof o === "object" && !Array.isArray(o)) ? o : {};
  } catch (e) { return {}; }
})();
function saveEat() { try { localStorage.setItem(EAT_KEY, JSON.stringify(EAT)); } catch (e) {} }
const isEaten = id => !!EAT[id];
const eatenCount = () => RAMEN.filter(r => !!EAT[r.id]).length;
const untriedCount = () => RAMEN.length - eatenCount();
/* ---------- 찜 (v14) ----------
   리뷰·TOP5·먹어봄과 별개로 '나중에 사 볼' 라면만 모은다.
   마찬가지로 기기 저장 전용 키를 따로 둔다. */
const FAV_KEY = "ramenDex:fav:v1";
const FAV = (() => {
  try {
    const o = JSON.parse(localStorage.getItem(FAV_KEY) || "{}");
    return (o && typeof o === "object" && !Array.isArray(o)) ? o : {};
  } catch (e) { return {}; }
})();
function saveFav() { try { localStorage.setItem(FAV_KEY, JSON.stringify(FAV)); } catch (e) {} }
const isFav = id => !!FAV[id];
const favCount = () => RAMEN.filter(r => !!FAV[r.id]).length;
/* ---------- 최근 본 라면 (v16) ----------
   상세 시트를 열었던 라면을 최대 8종 기억해 도감 위에 작은 포스터로 보여 준다.
   다른 기록과 마찬가지로 기기 저장 전용 키를 따로 둔다. */
const RECENT_KEY = "ramenDex:recent:v1";
const RECENT_MAX = 8;
let RECENT = (() => {
  try {
    const a = JSON.parse(localStorage.getItem(RECENT_KEY) || "[]");
    return Array.isArray(a) ? a.filter(x => typeof x === "string").slice(0, RECENT_MAX) : [];
  } catch (e) { return []; }
})();
function saveRecent() { try { localStorage.setItem(RECENT_KEY, JSON.stringify(RECENT)); } catch (e) {} }
function pushRecent(id) {
  RECENT = [id].concat(RECENT.filter(x => x !== id)).slice(0, RECENT_MAX);
  saveRecent();
  renderRecent();
}
function clearRecent() {
  RECENT = [];
  saveRecent();
  renderRecent();
  toast(t("recentCleared"));
}
/* ---------- v18: 최근 검색어 (최대 5개, 기기 저장) ---------- */
const HIST_KEY = "ramenDex:searchhist:v1";
const HIST_MAX = 5;
let HIST = (() => {
  try {
    const a = JSON.parse(localStorage.getItem(HIST_KEY) || "[]");
    return Array.isArray(a) ? a.filter(x => typeof x === "string" && x.trim()).slice(0, HIST_MAX) : [];
  } catch (e) { return []; }
})();
function saveHist() { try { localStorage.setItem(HIST_KEY, JSON.stringify(HIST)); } catch (e) {} }
function addHist(term) {
  const q = String(term || "").trim().replace(/\s+/g, " ");
  if (q.length < 2) return;
  /* 더 길게 이어 친 검색어가 있으면 짧은 중간 입력은 지운다 */
  const next = [q].concat(HIST.filter(x => x !== q && q.indexOf(x) !== 0)).slice(0, HIST_MAX);
  if (next.length === HIST.length && next.every((x, i) => x === HIST[i])) return;
  HIST = next;
  saveHist();
  renderSearchHist();
}
function removeHist(term) {
  HIST = HIST.filter(x => x !== term);
  saveHist();
  renderSearchHist();
}
function clearHist() {
  if (!HIST.length) return;
  HIST = [];
  saveHist();
  renderSearchHist();
}
/* ---------- 검색 자동완성 (v21) ----------
   입력한 글자로 시작하는 라면 이름과 제조사를 최대 6개 보여 준다. */
function suggList() {
  const q = ui.q.trim().toLowerCase();
  if (!q) return [];
  const out = [], seen = {};
  const add = (label, val, kind) => {
    const key = kind + "|" + val;
    if (seen[key] || out.length >= 6) return;
    seen[key] = 1;
    out.push({label:label, val:val, kind:kind});
  };
  RAMEN.forEach(r => {
    const hay = [r.name.ko, r.name.en, r.name[store.lang] || ""].filter(Boolean);
    const hit = hay.filter(x => String(x).toLowerCase().indexOf(q) === 0)[0];
    if (hit) add(nm(r.name), String(hit), "name");
  });
  BRANDS.forEach(b => {
    const lab = nm({ko:b.ko, en:b.en});
    if (String(lab).toLowerCase().indexOf(q) === 0) add(lab, lab, "brand");
  });
  return out;
}
function renderSugg() {
  if (!el.sugg) return;
  const list = suggList();
  if (!list.length) { el.sugg.innerHTML = ""; el.sugg.hidden = true; return; }
  el.sugg.innerHTML = '<div class="sugg-head">' + esc(t("suggHead")) + '</div>' + list.map(s =>
    '<button class="sugg-item" type="button" data-sugg="' + esc(s.val) + '">' +
      '<span class="sugg-kind">' + esc(s.kind === "brand" ? t("brandLbl") : "R") + '</span>' +
      '<span class="sugg-txt">' + esc(s.label) + '</span></button>'
  ).join("");
  el.sugg.hidden = false;
}
function hideSugg() {
  if (!el.sugg) return;
  el.sugg.innerHTML = "";
  el.sugg.hidden = true;
}
function renderSearchHist() {
  if (!el.hist) return;
  if (el.histLbl) el.histLbl.textContent = t("histTitle");
  if (el.histClear) el.histClear.textContent = t("histClear");
  if (el.histRow) {
    el.histRow.innerHTML = HIST.map(q =>
      '<span class="hist-chip"><button class="hist-term" type="button" data-hist="' + esc(q) + '">' + esc(q) + '</button>' +
      '<button class="hist-x" type="button" data-histdel="' + esc(q) + '" aria-label="' + esc(t("histDel")) + '">✕</button></span>'
    ).join("");
  }
  el.hist.hidden = !HIST.length;
}
/* ---------- 영양 정보 (v21) ----------
   각 항목 설명(desc.ko)에 적어 둔 '###g ###kcal·나트륨 ###mg' 표기에서
   칼로리와 나트륨을 읽어 정렬·필터에 쓴다. 확인된 값이 없는 항목은
   미확인으로 두고 정렬에서 뒤로 보낸다(가격 미공개와 같은 방식). */
const NUTRI = (() => {
  const out = {};
  RAMEN.forEach(r => {
    const src = r.desc.ko || "";
    const k = /(\d[\d,]*)\s*kcal/.exec(src);
    const n = /나트륨\s*([\d,]+)\s*mg/.exec(src);
    if (!k && !n) return;
    out[r.id] = {kcal: k ? Number(k[1].replace(/,/g, "")) : null,
                 na: n ? Number(n[1].replace(/,/g, "")) : null};
  });
  return out;
})();
const nutriOf = item => (item && NUTRI[item.id]) || null;
const kcalOf = item => { const v = nutriOf(item); return v ? v.kcal : null; };
const LIGHT_MAX = 400;
function lightCount() {
  return RAMEN.filter(r => { const k = kcalOf(r); return k !== null && k <= LIGHT_MAX; }).length;
}
function nutriTagHTML(item) {
  const v = nutriOf(item);
  if (!v) return "";
  if (v.kcal && v.na) return '<span class="tag tag-nutri">' + esc(t("nutriLine").replace("{kcal}", v.kcal).replace("{na}", v.na)) + '</span>';
  if (v.kcal) return '<span class="tag tag-nutri">' + esc(t("nutriKcal").replace("{kcal}", v.kcal)) + '</span>';
  return "";
}
/* 상세 시트 조리 팁 배지 (컵라면)
   전자레인지 조리 여부는 상품 설명(desc.ko)에서 확인된 것만 인정한다.
   설명에 적힌 조리 시간(예: "전자레인지 2분")을 그대로 배지에 넣고,
   시간이 적혀 있지 않으면 '조리 가능'으로만 표시한다. */
const MICRO = (() => {
  const out = {};
  RAMEN.forEach(r => {
    const d = (r.desc && r.desc.ko) || "";
    if (d.indexOf("전자레인지") < 0) return;
    const m = /전자레인지[^.]{0,24}?(\d+)\s*분/.exec(d);
    out[r.id] = m ? Number(m[1]) : true;
  });
  return out;
})();
const isMicro = item => !!(item && MICRO[item.id]);
const microCount = () => RAMEN.filter(r => isMicro(r)).length;
function cookTipHTML(item) {
  if (!item || item.formats.indexOf("cup") < 0) return "";
  const dry = item.cat === "stir" || item.cat === "mix" || item.cat === "jjajang";
  if (isMicro(item)) {
    const v = MICRO[item.id];
    const txt = v === true ? t("cookCupMicroOk") : t("cookCupMicro").replace("{min}", v);
    return '<span class="tag tag-cook tag-micro">' + esc(txt) + '</span>';
  }
  const key = dry ? "cookCupDry" : "cookCupSoup";
  return '<span class="tag tag-cook">' + esc(t(key)) + '</span>';
}
/* 도감 정렬 (v14) */
const SORTS = [
  {id:"default", key:"sortDefault"},
  {id:"price", key:"sortPrice"},
  {id:"rating", key:"sortRating"},
  {id:"heat", key:"sortHeat"},
  {id:"kcal", key:"sortKcal"},
  {id:"sodium", key:"sortSodium"}
];
/* 제조사 칩은 도감에 많이 담긴 순서로 */
const BRANDS = (() => {
  const out = [];
  RAMEN.forEach(r => {
    const hit = out.filter(b => b.ko === r.brand.ko)[0];
    if (hit) hit.n++;
    else out.push({ko:r.brand.ko, en:r.brand.en, n:1});
  });
  return out.sort((a, b) => (b.n - a.n) || a.ko.localeCompare(b.ko, "ko"));
})();
const RANK_CATS = [
  {id:"all",   key:"rankAll"},
  {id:"soup",  key:"rankSoup"},
  {id:"stir",  key:"rankStir"},
  {id:"spicy", key:"rankSpicy", spicy:true}
];
const PERIODS = [
  {id:"day", key:"rankDay", w:4},
  {id:"week", key:"rankWeek", w:2.5},
  {id:"month", key:"rankMonth", w:1.5}
];
/* ---------- 구매처: 한국어는 국내 몰, 그 외 언어는 해외 배송 몰 ---------- */
const SITES_KO = [
  {id:"coupang", ko:"쿠팡", en:"Coupang", f:0.82, pack:{bag:20, cup:16}, url: q => "https://www.coupang.com/np/search?q=" + encodeURIComponent(q)},
  {id:"naver", ko:"네이버쇼핑", en:"Naver", f:0.88, pack:{bag:5, cup:6}, url: q => "https://search.shopping.naver.com/search/all?query=" + encodeURIComponent(q)},
  {id:"gmarket", ko:"G마켓", en:"Gmarket", f:0.90, pack:{bag:5, cup:4}, url: q => "https://browse.gmarket.co.kr/search?keyword=" + encodeURIComponent(q)},
  {id:"11st", ko:"11번가", en:"11st", f:0.97, pack:{bag:1, cup:1}, url: q => "https://search.11st.co.kr/Search.tmall?kwd=" + encodeURIComponent(q)}
];
const SITES_GL = [
  {id:"amazon", ko:"아마존", en:"Amazon", f:0.93, pack:{bag:5, cup:6}, url: q => "https://www.amazon.com/s?k=" + encodeURIComponent(q)},
  {id:"yamibuy", ko:"야미바이", en:"Yamibuy", f:0.88, pack:{bag:5, cup:6}, url: q => "https://www.yamibuy.com/en/search?q=" + encodeURIComponent(q)},
  {id:"yesstyle", ko:"예스스타일", en:"YesStyle", f:0.99, pack:{bag:5, cup:5}, url: q => "https://www.yesstyle.com/en/search.html?q=" + encodeURIComponent(q)}
];
const sitesFor = () => (isKO() ? SITES_KO : SITES_GL);

/* ---------- 나라별 인기 순위 ----------
   CSW: 시장별 실제 K-라면 인기 경향을 점수 가산치로 표현한 시드.
   여기에 그 나라 이용자의 TOP5 가중치·리뷰 점수가 더해진다. */
const COUNTRIES = [
  {id:"ALL", flag:"🌍", key:"ctryAll"},
  {id:"KR",  flag:"🇰🇷", key:"ctryKR"},
  {id:"US",  flag:"🇺🇸", key:"ctryUS"},
  {id:"CN",  flag:"🇨🇳", key:"ctryCN"},
  {id:"JP",  flag:"🇯🇵", key:"ctryJP"},
  {id:"TH",  flag:"🇹🇭", key:"ctryTH"},
  {id:"VN",  flag:"🇻🇳", key:"ctryVN"},
  {id:"MX",  flag:"🇲🇽", key:"ctryMX"},
  {id:"EU",  flag:"🇪🇺", key:"ctryEU"}
];
const COUNTRY_IDS = COUNTRIES.map(c => c.id);
const ctryMeta = id => COUNTRIES.filter(c => c.id === id)[0] || COUNTRIES[0];
const ctryName = id => t(ctryMeta(id).key);
const CSW = {
  KR: {shin:2.5, "jjapagetti":2, "jin-spicy":1.8, buldak:1.2, bibim:1.2, samyang:1, "shin-black":0.8},
  US: {"carbonara":17, buldak:14, "shin-toomba":12.5, "buldak-cheese":9.5, shin:9, "cream-carbonara":8.5,
       "shin-black":7.5, "buldak-extreme":7.5, "jjapagetti":6.5, "four-cheese":6.5, rose:5.5, "jin-spicy":5.5,
       "buldak-mala":5, "shin-tomyum":4, "buldak-corn":4, "buldak-curry":3.5, neoguri:3, "buldak-yakisoba":3, "shin-red":2.5},
  CN: {"buldak-mala":15, buldak:14.5, shin:10.5, "jjapagetti":9, "jjajang-buldak":8, "jin-spicy":7.5,
       "noodlefitw-maratang":7, "buldak-cheese":6, "jjapagetti-black":5.5, "shin-toomba":5, "buldak-curry":5,
       "jin-jjajang":5, "shin-black":4.5, "jjawang":3.5, sangnamja:3, "jjasullang":3, carbonara:3},
  JP: {"buldak-yakisoba":17, "shin-toomba":12, shin:10.5, carbonara:9.5, buldak:8.5, "shin-black":7.5,
       "jjapagetti":7.5, "buldak-cheese":6.5, "jjajang-buldak":6, "jin-spicy":4.5, kokomen:4, "buldak-curry":3.5,
       "shin-red":3, "jjapagetti-black":3, "four-cheese":2.5, "jjajang":2},
  TH: {"shin-tomyum":20, buldak:11.5, "buldak-mala":11, shin:9.5, carbonara:8, "jin-spicy":6, "kimchi-ramyeon":6,
       "buldak-cheese":5.5, "kongnamul-kimchi":4.5, "buldak-extreme":4, "jjapagetti":4, "shin-red":3.5,
       "buldak-tang":3.5, "jjareureu":3, "teumsae-kimchi":2.5},
  VN: {shin:13, buldak:11.5, "shin-tomyum":9.5, "jin-spicy":8.5, carbonara:8, "buldak-mala":7.5,
       "buldak-cheese":6, "kimchi-ramyeon":5.5, "jjapagetti":4.5, "shin-toomba":4, rose:3.5, "buldak-yakisoba":3},
  MX: {buldak:16, "buldak-extreme":10.5, carbonara:9.5, shin:8.5, "shin-toomba":7.5, "buldak-cheese":6.5,
       habanero:6.5, "buldak-mala":5.5, "jin-spicy":5, "buldak-corn":4.5, "teumsae":3.5, "shin-red":3},
  EU: {"carbonara":17, buldak:10.5, shin:9.5, "shin-toomba":8.5, "buldak-cheese":7.5, "four-cheese":6.5,
       "jin-spicy":5.5, rose:5.5, "buldak-yakisoba":5, "jjapagetti":4.5, "ari-truffle-bulgogi":4.5,
       "ari-bongole":4, "cream-carbonara":4, "shin-black":3.5, "ari-gochujang-butter":3}
};
function seedW(cid, id) {
  const m = CSW[cid];
  return (m && m[id]) || 0;
}
/* 서버/기기 어느 쪽이든 내 기록의 국가를 모른다면 기기 설정으로 추정 */
function guessCountry() {
  const byLang = {ko:"KR", en:"US", zh:"CN", ja:"JP", th:"TH", vi:"VN", es:"MX"};
  try {
    const tz = String(Intl.DateTimeFormat().resolvedOptions().timeZone || "");
    if (/^Asia\/Seoul|^Asia\/Pyongyang/.test(tz)) return "KR";
    if (/^Asia\/Shanghai|^Asia\/Chongqing|^Asia\/Urumqi|^Asia\/Hong_Kong|^Asia\/Taipei|^Asia\/Macau/.test(tz)) return "CN";
    if (/^Asia\/Tokyo/.test(tz)) return "JP";
    if (/^Asia\/Bangkok/.test(tz)) return "TH";
    if (/^Asia\/Ho_Chi_Minh|^Asia\/Saigon/.test(tz)) return "VN";
    if (/^America\/Mexico_City|^America\/Monterrey|^America\/Tijuana|^America\/Bogota|^America\/Lima|^America\/Santiago|^America\/Sao_Paulo|^America\/Argentina/.test(tz)) return "MX";
    if (/^America\/|^US\/|^Canada\//.test(tz)) return "US";
    if (/^Europe\/|^Atlantic\//.test(tz)) return "EU";
  } catch (e) {}
  const nav = (typeof navigator !== "undefined" && navigator) ? String(navigator.language || "").slice(0, 2).toLowerCase() : "";
  if (byLang[nav]) return byLang[nav];
  return byLang[store.lang] || "KR";
}
function setCountry(id, quiet) {
  if (COUNTRY_IDS.indexOf(id) < 0 || id === "ALL") return;
  if (store.country === id && store.countryPicked) return;
  store.country = id;
  store.countryPicked = true;
  save();
  if (cloudLive() && top5List().length) cloudSaveTop5(top5List());
  renderTop5();
  renderRank();
  if (openId) renderSheet(true);
  if (!quiet) toast(t("ctrySaved").replace("{name}", ctryName(id)));
}

/* ---------- state ---------- */
const store = {lang:"ko", country:"KR", countryPicked:false, reviews:{}, top5:[], petition:{cheers:{}, memos:{}, counts:{}},
  olympics:{history:[]}, peerReviews:{}, t5Agg:{}, cAgg:{cRev:{}, cTop:{}},
  pending:[], approved:[], rejected:[], adminOk:false, adminSkip:false,
  /* v11: 관리자가 고친 라면 정보(item id -> patch), 개발자에게 온 한마디 */
  itemEdits:{}, feedback:[]};
const ui = {
  q:"", filter:"all", brand:"all", fmt:"all", priceBand:"all", sort:"default", heroId:null, tab:"dex", rankPeriod:"day", rankCat:"all", rankCountry:"ALL",
  priceFmt:"bag", t5q:"", langOpen:false,
  petMemo:null, petDraft:"",
  compareId:"", form:{stars:0, spice:1, taste:null, base:null, touched:false},
  /* v11 간편 제보 · 관리자 편집 · 피드백 */
  rphoto:"", rmore:false, rfmt:{bag:true, cup:false},
  adTab:"queue", adEdit:null, adSearch:"", adFmt:{bag:true, cup:false}, adPhoto:"",
  adFbLoaded:false, adFbErr:false, fbSent:false,
  /* v12 조건 뽑기: 형태·종류·맵기·미평가만 */
  pk:{fmt:"any", cat:"any", heat:"any", unseen:false, recent:false, micro:false, id:null}
};
let openId = null, lastFocus = null, uid = 0, toastTimer = null, shuffling = false, firstList = true;

/* ---------- tiny helpers ---------- */
const $ = (s, root) => (root || document).querySelector(s);
const $$ = (s, root) => Array.prototype.slice.call((root || document).querySelectorAll(s));
/* ---------- 언어 · 국가 ----------
   7개 언어: ko(기본) en zh ja th vi es — S 는 [ko,en] 짝을 기본으로 두고
   나머지 5개 언어는 i18n.js 의 window.RAMEN_I18N.ui 에서 가져와 덮어쓴다.
   번역이 없는 키는 영어로 fallback 한다. */
const LANGS = [
  {code:"ko", flag:"🇰🇷", label:"한국어",     short:"KO"},
  {code:"en", flag:"🇺🇸", label:"English",    short:"EN"},
  {code:"zh", flag:"🇨🇳", label:"中文",        short:"ZH"},
  {code:"ja", flag:"🇯🇵", label:"日本語",      short:"JA"},
  {code:"th", flag:"🇹🇭", label:"ไทย",         short:"TH"},
  {code:"vi", flag:"🇻🇳", label:"Tiếng Việt", short:"VI"},
  {code:"es", flag:"🇪🇸", label:"Español",    short:"ES"}
];
const LANG_CODES = LANGS.map(l => l.code);
const LANG_I = {ko:0, en:1};
const I18N = (typeof window !== "undefined" && window.RAMEN_I18N) ? window.RAMEN_I18N : {};
const SX = (I18N && I18N.ui) ? I18N.ui : {};
const langOf = code => LANGS.filter(l => l.code === code)[0] || LANGS[0];
const isKO = () => store.lang === "ko";
/* UI 문자열 */
const t = k => {
  const row = S[k];
  if (!row) return k;
  const i = LANG_I[store.lang];
  if (i !== undefined) return row[i] === undefined || row[i] === null ? row[0] : row[i];
  const tr = SX[k];
  if (tr && typeof tr[store.lang] === "string") return tr[store.lang];
  return row[1] === undefined ? row[0] : row[1];
};
/* 라면 이름·제조사·설명·포인트처럼 언어별 사전이 붙은 값: 없으면 영어, 그다음 한국어 */
const nm = o => {
  if (o == null) return "";
  if (typeof o === "string") return o;
  const v = o[store.lang];
  if (v !== undefined && v !== null && v !== "") return v;
  if (o.en !== undefined && o.en !== "") return o.en;
  return o.ko !== undefined ? o.ko : "";
};
const fm = v => (Math.round(v * 10) / 10).toFixed(1);
const esc = s => String(s == null ? "" : s).replace(/[&<>"']/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
const num = n => String(Math.round(n)).replace(/\B(?=(\d{3})+(?!\d))/g, ",");
const money = n => (isKO() ? num(n) + "원" : "\u20A9" + num(n));
const find = id => RAMEN.filter(r => r.id === id)[0] || null;
const packLabel = n => (isKO() ? (n === 1 ? "낱개" : n + "입") : (n === 1 ? "single" : n + "-pack"));
const perUnit = f => t(f === "cup" ? "perCup" : "perBag");
/* 상세 시트에서 보여 줄 다른 언어 이름(한국어면 영문, 그 외면 한국어) */
const altName = item => {
  const m = item.name || {};
  const want = isKO() ? "en" : "ko";
  const other = m[want];
  if (!other) return "";
  return other === nm(m) ? "" : other;
};
/* i18n.js 의 라면 이름·제조사 현지 표기를 데이터에 심는다 (없는 항목은 영문 fallback) */
function applyLexicon() {
  const NAMES = (I18N && I18N.names) ? I18N.names : null;
  const BRANDS = (I18N && I18N.brands) ? I18N.brands : null;
  const KEYS = ["zh", "ja", "th", "vi", "es"];
  if (NAMES) {
    RAMEN.forEach(it => {
      const m = NAMES[it.id];
      if (!m || !it.name) return;
      KEYS.forEach(k => { if (m[k]) it.name[k] = m[k]; });
    });
  }
  if (BRANDS) {
    RAMEN.forEach(it => {
      const m = it.brand ? BRANDS[it.brand.ko] : null;
      if (!m || !it.brand) return;
      KEYS.forEach(k => { if (m[k]) it.brand[k] = m[k]; });
    });
  }
}
function hash32(str) {
  let h = 2166136261;
  for (let i = 0; i < str.length; i++) { h ^= str.charCodeAt(i); h = Math.imul(h, 16777619) >>> 0; }
  return h >>> 0;
}

/* =========================================================
   Supabase 클라우드 레이어
   ---------------------------------------------------------
   config.js 의 RAMEN_CONFIG.SUPABASE_URL / SUPABASE_ANON_KEY 가
   채워져 있으면 계정 로그인과 리뷰·TOP5·청원·제보·올림픽 기록을
   Supabase에 저장·조회한다.
   두 값이 비어 있으면(로컬 미리보기) 이 블록은 아무 일도 하지 않고
   v8과 똑같이 localStorage로만 동작한다.
   ========================================================= */
const CFG = (typeof window !== "undefined" && window.RAMEN_CONFIG) ? window.RAMEN_CONFIG : {};
const SUPA_URL = String(CFG.SUPABASE_URL || "").trim().replace(/\/+$/, "");
const SUPA_KEY = String(CFG.SUPABASE_ANON_KEY || "").trim();
const CLOUD_ON = /^https?:\/\//i.test(SUPA_URL) && SUPA_KEY.length >= 20;
const SDK_SRC = "https://cdn.jsdelivr.net/npm/@supabase/supabase-js@2/dist/umd/supabase.js";
const CLOUD = {
  on: CLOUD_ON, ready: false, admin: false, busy: false,
  email: "", sentTo: "", linkSent: false, error: ""
};
let sb = null;
let session = null;
let localSnapshot = null;
let lastSyncToast = 0;
const cloudLive = () => (CLOUD.on && CLOUD.ready && !!sb);
const cloudUser = () => (session && session.user ? session.user : null);

function authorName() {
  const u = cloudUser();
  if (!u) return store.lang === "ko" ? "손님" : "Guest";
  const m = u.user_metadata || {};
  let raw = m.full_name || m.name || m.preferred_username || m.user_name || m.nickname || "";
  if (!raw && u.email) raw = String(u.email).split("@")[0];
  const name = String(raw || "").trim();
  if (!name) return store.lang === "ko" ? "이용자" : "User";
  return name.slice(0, 20);
}
function authRedirect() {
  const fallback = (typeof location !== "undefined") ? location.origin + location.pathname : "";
  return String(CFG.SITE_URL || fallback).replace(/#.*$/, "");
}
function syncFail(err) {
  CLOUD.error = (err && err.message) ? err.message : String(err || "sync error");
  const now = Date.now();
  if (now - lastSyncToast > 4000) {
    lastSyncToast = now;
    if (el.toast) toast(t("syncFail"));
  }
  if (window.console && console.warn) console.warn("[ramen] supabase:", CLOUD.error);
  renderAccount();
}

/* ---------- SDK · 세션 ---------- */
function loadSDK() {
  return new Promise((resolve, reject) => {
    if (window.supabase && typeof window.supabase.createClient === "function") { resolve(window.supabase); return; }
    const tag = document.createElement("script");
    tag.src = SDK_SRC;
    tag.async = true;
    tag.crossOrigin = "anonymous";
    tag.onload = () => {
      if (window.supabase && typeof window.supabase.createClient === "function") resolve(window.supabase);
      else reject(new Error("supabase SDK를 불러오지 못했어요"));
    };
    tag.onerror = () => reject(new Error("supabase SDK를 불러오지 못했어요 (CDN 차단·오프라인)"));
    document.head.appendChild(tag);
  });
}
async function cloudStart() {
  if (!CLOUD.on) { renderAccount(); paintAll(); return; }
  if ((typeof navigator !== "undefined") && navigator.onLine === false) {
    syncFail(new Error("offline"));
    paintAll();
    return;
  }
  try {
    const sdk = await loadSDK();
    sb = sdk.createClient(SUPA_URL, SUPA_KEY, {
      auth: {
        persistSession: true,
        autoRefreshToken: true,
        detectSessionInUrl: true,
        flowType: "implicit",
        storageKey: "ramenDex.auth"
      }
    });
    const got = await sb.auth.getSession();
    session = (got && got.data && got.data.session) ? got.data.session : null;
    sb.auth.onAuthStateChange((evt, next) => {
      const prevId = cloudUser() ? cloudUser().id : null;
      session = next || null;
      const nextId = cloudUser() ? cloudUser().id : null;
      if (prevId === nextId) { renderAccount(); renderAuth(); return; }
      if (nextId) cloudAfterSignIn();
      else cloudAfterSignOut();
    });
    CLOUD.ready = true;
    await pullAll();
    await maybeMigrate();
    applyCloudCopy();
  } catch (e) {
    CLOUD.ready = false;
    syncFail(e);
  }
  renderAccount();
  paintAll();
}
let signingIn = false;
async function cloudAfterSignIn() {
  if (signingIn) return;
  signingIn = true;
  CLOUD.linkSent = false;
  renderAuth();
  try {
    await pullAll();
    await maybeMigrate();
    applyCloudCopy();
    paintAll();
    if (el.authSheet && el.authSheet.classList.contains("open")) closeAuth();
    toast(t("authSignedIn").replace("{name}", authorName()));
  } finally {
    signingIn = false;
  }
}
function cloudAfterSignOut() {
  clearLocalCache();
  resetUserData();
  applyCloudCopy();
  renderAuth();
  paintAll();
  pullAll().then(paintAll).catch(syncFail);
  toast(t("authSignedOut"));
}
function resetUserData() {
  store.reviews = {};
  store.top5 = [];
  store.peerReviews = {};
  store.t5Agg = {};
  store.petition = {cheers:{}, memos:{}, counts:{}};
  store.olympics = {history:[]};
  store.pending = [];
  store.approved = [];
  store.rejected = [];
  store.adminOk = false;
  store.adminSkip = false;
  CLOUD.admin = false;
  CLOUD.email = "";
}
function clearLocalCache() {
  [LS3, LS2, LS1].forEach(k => { try { localStorage.removeItem(k); } catch (e) {} });
}

/* ---------- 읽기 ---------- */
async function pullAll() {
  if (!sb) return;
  const u = cloudUser();
  const uid = u ? u.id : null;
  try {
    const jobs = [
      sb.from("ramen_items").select("*").order("sort_no", {ascending:true}).order("created_at", {ascending:true}),
      sb.from("ramen_reviews").select("id,item_id,user_id,author_name,stars,heat,body,taste,created_at,country").order("created_at", {ascending:false}).limit(5000),
      sb.from("user_top5").select("user_id,item_id,rank,weight,country"),
      sb.from("discontinued_vote_counts").select("disc_id,votes"),
      sb.from("discontinued_memos").select("disc_id,author_name,body,created_at").order("created_at", {ascending:true}).limit(2000)
    ];
    if (uid) jobs.push(sb.from("discontinued_votes").select("disc_id").eq("user_id", uid));
    if (uid) jobs.push(sb.from("olympics_history").select("winner_id,winner_name_ko,winner_name_en,cat,size,created_at").eq("user_id", uid).order("created_at", {ascending:false}).limit(40));
    const out = await Promise.all(jobs);
    const itemsR = out[0], revsR = out[1], t5R = out[2], votesR = out[3], memosR = out[4];
    const mineVotesR = uid ? out[5] : null;
    const olyR = uid ? out[6] : null;
    if (itemsR.error) throw itemsR.error;
    applyItems(itemsR.data || []);
    if (!revsR.error) applyReviews(revsR.data || [], uid);
    else syncFail(revsR.error);
    if (!t5R.error) applyTop5(t5R.data || [], uid);
    if (!votesR.error) applyVoteCounts(votesR.data || []);
    if (!memosR.error) applyMemos(memosR.data || []);
    if (mineVotesR && !mineVotesR.error) applyMyVotes(mineVotesR.data || []);
    if (olyR && !olyR.error) applyOlympics(olyR.data || []);
    CLOUD.ready = true;
    CLOUD.error = "";
    await loadAdmin();
  } catch (e) {
    syncFail(e);
  }
}
function applyItems(rows) {
  if (!rows || !rows.length) return;
  const list = [];
  rows.forEach(r => { const it = rowToItem(r); if (it) list.push(it); });
  if (!list.length) return;
  RAMEN.length = 0;
  list.forEach(it => RAMEN.push(it));
  applyLexicon();
}
function rowToItem(r) {
  if (!r || !r.id) return null;
  const cat = REPORT_CATS.indexOf(r.cat) >= 0 ? r.cat : "soup";
  const fmts = (Array.isArray(r.formats) ? r.formats : []).filter(f => f === "bag" || f === "cup");
  const dflt = DEFAULT_TASTE[cat] || DEFAULT_TASTE.soup;
  const taste = {};
  AXES.forEach(ax => {
    const raw = (r.taste && typeof r.taste === "object") ? Number(r.taste[ax.k]) : NaN;
    taste[ax.k] = isFinite(raw) ? Math.max(0, Math.min(5, Math.round(raw))) : (dflt[ax.k] || 3);
  });
  const price = {};
  if (r.price && typeof r.price === "object") {
    ["bag", "cup"].forEach(f => {
      const v = Number(r.price[f]);
      if (isFinite(v) && v > 0) price[f] = Math.round(v);
    });
  }
  const pts = (r.points && typeof r.points === "object") ? r.points : {};
  const seeds = Array.isArray(r.reviews_seed) ? r.reviews_seed : [];
  return {
    id: String(r.id),
    name: {ko: String(r.name_ko || ""), en: String(r.name_en || r.name_ko || "")},
    brand: {ko: String(r.brand_ko || ""), en: String(r.brand_en || r.brand_ko || "")},
    cat: cat,
    formats: fmts.length ? fmts : ["bag"],
    posterUrl: String(r.poster_url || ""),
    posterFrom: String(r.poster_from || ""),
    posterFit: r.poster_fit ? String(r.poster_fit) : undefined,
    tone: String(r.tone || "#222226"),
    taste: taste,
    price: price,
    desc: {ko: String(r.desc_ko || ""), en: String(r.desc_en || r.desc_ko || "")},
    points: {ko: Array.isArray(pts.ko) ? pts.ko : [], en: Array.isArray(pts.en) ? pts.en : []},
    reviews: seeds.map(s => ({
      u: String(s && s.u ? s.u : ""),
      s: Number(s && s.s) || 0,
      sp: Number(s && s.sp) || 1,
      t: {
        ko: String(s && s.t && s.t.ko ? s.t.ko : ""),
        en: String(s && s.t && (s.t.en || s.t.ko) ? (s.t.en || s.t.ko) : "")
      }
    })),
    releasedAt: r.released_at ? String(r.released_at).slice(0, 10) : "",
    user: r.source === "submission"
  };
}
const normCountry = c => (COUNTRY_IDS.indexOf(String(c || "").toUpperCase()) >= 0 && String(c).toUpperCase() !== "ALL")
  ? String(c).toUpperCase() : "KR";
function applyReviews(rows, uid) {
  if (uid) store.reviews = {};
  store.peerReviews = {};
  const cRev = {};
  rows.forEach(r => {
    if (!r || !r.item_id) return;
    const id = String(r.item_id);
    const stars = Math.max(0, Math.min(5, Math.round(Number(r.stars) || 0)));
    const heat = Math.max(0, Math.min(5, Math.round(Number(r.heat) || 0)));
    const at = Date.parse(r.created_at) || 0;
    const ctry = normCountry(r.country);
    const bucket = cRev[ctry] || (cRev[ctry] = {});
    bucket[id] = (bucket[id] || 0) + revWeight(stars);
    if (uid && r.user_id === uid) {
      const own = store.reviews[id] || (store.reviews[id] = []);
      own.push({
        id: String(r.id), s: stars, sp: heat, t: String(r.body || ""), country: ctry,
        taste: (r.taste && typeof r.taste === "object") ? r.taste : undefined, at: at
      });
    } else {
      const peers = store.peerReviews[id] || (store.peerReviews[id] = []);
      peers.push({
        u: String(r.author_name || (store.lang === "en" ? "Someone" : "어떤 이")),
        s: stars, sp: heat, t: {ko: String(r.body || ""), en: String(r.body || "")}, peer: true, country: ctry, at: at
      });
    }
  });
  if (!store.cAgg) store.cAgg = {cRev:{}, cTop:{}};
  store.cAgg.cRev = cRev;
}
function applyTop5(rows, uid) {
  const agg = {};
  const cTop = {};
  rows.forEach(r => {
    if (!r || !r.item_id) return;
    const id = String(r.item_id);
    const w = Number(r.weight) || 0;
    agg[id] = (agg[id] || 0) + w;
    const ctry = normCountry(r.country);
    const bucket = cTop[ctry] || (cTop[ctry] = {});
    bucket[id] = (bucket[id] || 0) + w;
  });
  store.t5Agg = agg;
  if (!store.cAgg) store.cAgg = {cRev:{}, cTop:{}};
  store.cAgg.cTop = cTop;
  if (!uid) return;
  const mine = rows.filter(r => r && r.user_id === uid)
    .sort((a, b) => (Number(a.rank) || 9) - (Number(b.rank) || 9))
    .map(r => String(r.item_id));
  store.top5 = mine.filter(id => !!find(id)).slice(0, 5);
}
function applyVoteCounts(rows) {
  const counts = {};
  rows.forEach(r => {
    if (!r || !r.disc_id) return;
    counts[String(r.disc_id)] = Number(r.votes) || 0;
  });
  store.petition.counts = counts;
}
function applyMyVotes(rows) {
  const cheers = {};
  rows.forEach(r => {
    if (r && r.disc_id && DISC.some(d => d.id === r.disc_id)) cheers[String(r.disc_id)] = true;
  });
  store.petition.cheers = cheers;
}
function applyMemos(rows) {
  const map = {};
  rows.forEach(r => {
    if (!r || !r.disc_id) return;
    const id = String(r.disc_id);
    if (!DISC.some(d => d.id === id)) return;
    const list = map[id] || (map[id] = []);
    list.push({
      t: String(r.body || "").slice(0, 60),
      d: String(r.created_at || "").slice(0, 10),
      u: String(r.author_name || "")
    });
  });
  const cur = (store.petition.memos && typeof store.petition.memos === "object") ? store.petition.memos : {};
  Object.keys(cur).forEach(id => {
    if (!map[id]) map[id] = [];
    map[id] = map[id].concat(cur[id] || []);
  });
  Object.keys(map).forEach(id => {
    const seen = {};
    const out = [];
    map[id].forEach(m => {
      const key = String(m.t || "") + "|" + String(m.d || "");
      if (!m || !m.t || seen[key]) return;
      seen[key] = 1;
      out.push({t: String(m.t).slice(0, 60), d: String(m.d || "").slice(0, 10), u: String(m.u || "")});
    });
    map[id] = out.slice(-5);
  });
  store.petition.memos = map;
}
function applyOlympics(rows) {
  const list = [];
  rows.forEach(r => {
    if (!r || !r.winner_id) return;
    list.push({
      w: String(r.winner_id),
      n: {ko: String(r.winner_name_ko || ""), en: String(r.winner_name_en || r.winner_name_ko || "")},
      c: ["all", "soup", "stir"].indexOf(r.cat) >= 0 ? r.cat : "all",
      s: Number(r.size) || 8,
      at: Date.parse(r.created_at) || Date.now()
    });
  });
  store.olympics.history = list.slice(0, 40);
}

/* ---------- 관리자 ---------- */
function rowToReport(r) {
  if (!r) return null;
  const fmts = (Array.isArray(r.formats) ? r.formats : []).filter(f => f === "bag" || f === "cup");
  const photo = String(r.photo_data || "");
  return {
    id: String(r.id || ""),
    name: String(r.name || "").slice(0, 24),
    brand: String(r.brand || "").slice(0, 12),
    formats: fmts.length ? fmts : ["bag"],
    cat: REPORT_CATS.indexOf(r.cat) >= 0 ? r.cat : "soup",
    releasedAt: r.released_at ? String(r.released_at).slice(0, 10) : "",
    desc: String(r.desc || "").slice(0, 80),
    posterUrl: /^https?:\/\//i.test(String(r.poster_url || "")) ? String(r.poster_url) : "",
    memo: String(r.memo || "").trim().slice(0, 140),
    photoData: /^data:image\//i.test(photo) ? photo : "",
    at: Date.parse(r.created_at) || Date.now()
  };
}
async function loadAdmin() {
  const u = cloudUser();
  CLOUD.email = (u && u.email) ? String(u.email) : "";
  CLOUD.admin = false;
  if (!u) { store.pending = []; ui.adEdit = null; return; }
  try {
    const res = await sb.rpc("is_admin");
    CLOUD.admin = !res.error && res.data === true;
    if (res.error && window.console) console.warn("[ramen] is_admin:", res.error.message);
  } catch (e) {
    CLOUD.admin = false;
  }
  if (CLOUD.admin) await loadPending();
  else { store.pending = []; ui.adEdit = null; }
}
async function loadPending() {
  if (!cloudLive() || !CLOUD.admin) return;
  const res = await sb.from("ramen_submissions").select("*").eq("status", "pending").order("created_at", {ascending:false});
  if (res.error) { syncFail(res.error); return; }
  const list = [];
  (res.data || []).forEach(r => { const rep = rowToReport(r); if (rep && rep.id) list.push(rep); });
  store.pending = list;
  renderAdminBadge();
  if (el.adminSheet && el.adminSheet.classList.contains("open")) renderAdminShell();
}
async function cloudApprove(id, patch) {
  const rep = store.pending.filter(r => r.id === id)[0] || null;
  if (!cloudLive() || !CLOUD.admin) { toast(t("adNoAdmin")); return; }
  const res = await sb.rpc("approve_submission", {p_id:id, p_patch: patch || {}});
  if (res.error) { toast(t("adApproveFail")); syncFail(res.error); return; }
  ui.adEdit = null;
  ui.adTab = "queue";
  await pullAll();
  if (!ui.heroId) pickHero();
  refreshAfterApproval();
  renderAdmin();
  toast(t("adApproved").replace("{name}", rep ? (patch && patch.name_ko ? patch.name_ko : rep.name) : "").replace("{n}", String(RAMEN.length)));
}
async function cloudSaveItem(id, patch) {
  if (!cloudLive() || !CLOUD.admin) { toast(t("adNoAdmin")); return false; }
  const res = await sb.rpc("update_ramen_item", {p_id:id, p_patch: patch || {}});
  if (res.error) { toast(t("adSaveFail")); syncFail(res.error); return false; }
  await pullAll();
  refreshAfterApproval();
  return true;
}
async function cloudReject(id) {
  const rep = store.pending.filter(r => r.id === id)[0] || null;
  if (!cloudLive() || !CLOUD.admin) { toast(t("adNoAdmin")); return; }
  const res = await sb.rpc("reject_submission", {p_id:id});
  if (res.error) { toast(t("adRejectFail")); syncFail(res.error); return; }
  await loadPending();
  renderAdmin();
  toast(t("adRejected").replace("{name}", rep ? rep.name : ""));
}

/* ---------- 쓰기 ---------- */
async function cloudUpsertReview(itemId, rec) {
  const u = cloudUser();
  if (!cloudLive() || !u) return;
  const row = {
    id: String(rec.id), item_id: String(itemId), user_id: u.id, author_name: authorName(),
    stars: rec.s, heat: rec.sp, body: String(rec.t || "").slice(0, 200),
    country: normCountry(rec.country || store.country),
    taste: rec.taste || null, created_at: new Date(rec.at || Date.now()).toISOString()
  };
  const res = await sb.from("ramen_reviews").upsert(row, {onConflict:"id"});
  if (res.error) syncFail(res.error);
}
async function cloudDeleteReview(id) {
  const u = cloudUser();
  if (!cloudLive() || !u) return;
  const res = await sb.from("ramen_reviews").delete().eq("id", String(id)).eq("user_id", u.id);
  if (res.error) syncFail(res.error);
}
async function cloudSaveTop5(list) {
  const u = cloudUser();
  if (!cloudLive() || !u) return;
  const ids = (list || []).filter(id => !!find(id)).slice(0, 5);
  const del = await sb.from("user_top5").delete().eq("user_id", u.id);
  if (del.error) { syncFail(del.error); return; }
  if (ids.length) {
    const country = normCountry(store.country);
    const rows = ids.map((id, i) => ({user_id: u.id, item_id: id, rank: i + 1, weight: T5W[i], country: country}));
    const ins = await sb.from("user_top5").insert(rows);
    if (ins.error) { syncFail(ins.error); return; }
  }
  const all = await sb.from("user_top5").select("user_id,item_id,rank,weight,country");
  if (!all.error) applyTop5(all.data || [], u.id);
  renderRank();
  renderTop5Badge();
}
async function cloudSetCheer(id, on) {
  const u = cloudUser();
  if (!cloudLive() || !u) return;
  if (on) {
    const res = await sb.from("discontinued_votes").upsert({disc_id:id, user_id:u.id}, {onConflict:"disc_id,user_id"});
    if (res.error) syncFail(res.error);
  } else {
    const res = await sb.from("discontinued_votes").delete().eq("disc_id", id).eq("user_id", u.id);
    if (res.error) syncFail(res.error);
  }
  const counts = await sb.from("discontinued_vote_counts").select("disc_id,votes");
  if (!counts.error) { applyVoteCounts(counts.data || []); renderPetition(); }
}
async function cloudAddMemo(id, txt) {
  const u = cloudUser();
  if (!cloudLive() || !u) return;
  const res = await sb.from("discontinued_memos").insert({disc_id:id, user_id:u.id, author_name:authorName(), body:String(txt).slice(0, 60)});
  if (res.error) { syncFail(res.error); return; }
  const rows = await sb.from("discontinued_memos").select("disc_id,author_name,body,created_at").order("created_at", {ascending:true}).limit(2000);
  if (!rows.error) { applyMemos(rows.data || []); renderPetition(); }
}
async function cloudAddOlympic(rec) {
  const u = cloudUser();
  if (!cloudLive() || !u || !rec) return;
  const res = await sb.from("olympics_history").insert({
    user_id: u.id, winner_id: rec.w,
    winner_name_ko: rec.n ? rec.n.ko : "", winner_name_en: rec.n ? rec.n.en : "",
    cat: rec.c, size: rec.s
  });
  if (res.error) syncFail(res.error);
}
async function cloudClearOlympics() {
  const u = cloudUser();
  if (!cloudLive() || !u) return;
  const res = await sb.from("olympics_history").delete().eq("user_id", u.id);
  if (res.error) syncFail(res.error);
}
async function cloudSubmitReport(rec) {
  if (!sb) return;
  const u = cloudUser();
  const res = await sb.from("ramen_submissions").insert({
    name: rec.name, brand: rec.brand, formats: rec.formats, cat: rec.cat,
    released_at: rec.releasedAt ? rec.releasedAt : null,
    desc: rec.desc, poster_url: rec.posterUrl || "",
    memo: rec.memo || "", photo_data: rec.photoData || "",
    user_id: u ? u.id : null, reporter_name: authorName(), status: "pending"
  });
  if (res.error) { toast(t("rpFail")); syncFail(res.error); return; }
  closeReport();
  toast(t("rpDone"));
  if (CLOUD.admin) loadPending();
}
async function cloudSubmitFeedback(rec) {
  if (!cloudLive()) return false;
  const u = cloudUser();
  const res = await sb.from("app_feedback").insert({
    user_id: u ? u.id : null,
    author_name: String(rec.name || (u ? authorName() : "")).slice(0, 60),
    contact: String(rec.contact || "").slice(0, 80),
    body: String(rec.body || "").slice(0, 1000),
    lang: store.lang,
    country: normCountry(store.country),
    status: "new"
  });
  if (res.error) { toast(t("fbFail")); syncFail(res.error); return false; }
  return true;
}
async function loadFeedbackCloud() {
  if (!cloudLive() || !CLOUD.admin) return;
  const res = await sb.from("app_feedback").select("*").order("created_at", {ascending:false}).limit(FB_MAX);
  ui.adFbLoaded = true;
  if (res.error) {
    ui.adFbErr = true;
    if (window.console) console.warn("[ramen] app_feedback:", res.error.message);
  } else {
    ui.adFbErr = false;
    store.feedback = (res.data || []).map(r => ({
      id: String(r.id || ""),
      name: String(r.author_name || ""),
      contact: String(r.contact || ""),
      body: String(r.body || ""),
      lang: String(r.lang || ""),
      at: Date.parse(r.created_at) || 0
    })).filter(x => x.body);
  }
  if (el.adminSheet && el.adminSheet.classList.contains("open") && ui.adTab === "fb") renderAdmin();
}

/* ---------- 처음 로그인 시 기기 저장분 올리기 ---------- */
async function maybeMigrate() {
  const u = cloudUser();
  if (!cloudLive() || !u || !localSnapshot) return;
  const key = "ramenDex:cloudMigrated:" + u.id;
  try { if (localStorage.getItem(key)) return; } catch (e) {}
  const revIds = Object.keys(localSnapshot.reviews || {});
  const localTop = localSnapshot.top5 || [];
  const localCheers = localSnapshot.cheers || [];
  const haveLocal = revIds.length > 0 || localTop.length > 0 || localCheers.length > 0;
  const remoteEmpty = myCount() === 0 && (store.top5 || []).length === 0 && Object.keys(store.petition.cheers || {}).length === 0;
  if (!haveLocal || !remoteEmpty) {
    try { localStorage.setItem(key, "1"); } catch (e) {}
    return;
  }
  const rows = [];
  revIds.forEach(itemId => {
    if (!find(itemId)) return;
    (localSnapshot.reviews[itemId] || []).forEach(r => {
      if (!r || typeof r.s !== "number" || r.s < 1) return;
      rows.push({
        id: "m" + Math.random().toString(36).slice(2, 10),
        item_id: itemId, user_id: u.id, author_name: authorName(),
        stars: Math.max(1, Math.min(5, Math.round(r.s))),
        heat: Math.max(0, Math.min(5, Math.round(r.sp || 1))),
        body: String(r.t || "").slice(0, 200),
        country: normCountry(r.country || store.country),
        taste: r.taste || null,
        created_at: new Date(r.at || Date.now()).toISOString()
      });
    });
  });
  if (rows.length) {
    const res = await sb.from("ramen_reviews").upsert(rows, {onConflict:"id"});
    if (res.error) { syncFail(res.error); return; }
  }
  const top = localTop.filter(id => !!find(id));
  if (top.length) await cloudSaveTop5(top);
  const cheers = localCheers.filter(id => DISC.some(d => d.id === id));
  if (cheers.length) {
    const res = await sb.from("discontinued_votes").upsert(cheers.map(id => ({disc_id:id, user_id:u.id})), {onConflict:"disc_id,user_id"});
    if (res.error) syncFail(res.error);
  }
  try { localStorage.setItem(key, "1"); } catch (e) {}
  await pullAll();
}

/* ---------- 계정 UI ---------- */
function renderAccount() {
  if (!el.acctTxt) return;
  const u = cloudUser();
  let label;
  if (!CLOUD.on) label = t("acctOff");
  else if (!u) label = t("acctLogin");
  else label = authorName();
  el.acctTxt.textContent = label;
  if (el.acctAv) el.acctAv.textContent = u ? String(authorName()).slice(0, 1) : "·";
  if (el.acctBtn) {
    el.acctBtn.classList.toggle("on", !!u);
    el.acctBtn.classList.toggle("off", !CLOUD.on);
    el.acctBtn.setAttribute("aria-label", u ? t("acctOpen").replace("{name}", authorName()) : t("authTitle"));
  }
}
function openAuth() {
  if (!el.authSheet) return;
  renderAuth();
  el.authSheet.classList.add("open");
  el.authSheet.setAttribute("aria-hidden", "false");
  syncScrollLock();
  if (el.authInner) el.authInner.scrollTop = 0;
}
function closeAuth() {
  if (!el.authSheet) return;
  el.authSheet.classList.remove("open");
  el.authSheet.setAttribute("aria-hidden", "true");
  syncScrollLock();
}
function authHTML() {
  const u = cloudUser();
  let head = '<div class="rp-head">' +
    '<button class="d-close" type="button" data-authclose aria-label="' + esc(t("close")) + '">' + XICON + '</button>' +
    '<h2 id="auTitle">' + esc(t("authTitle")) + '</h2>' +
    '<p>' + esc(CLOUD.on ? t("authSubCloud") : t("authSubLocal")) + '</p>' +
  '</div>';
  let body = '<div class="rp-body auth-body">';
  if (!CLOUD.on) {
    body += '<div class="auth-note">' + esc(t("authLocalNote")) + '</div>' +
      '<pre class="auth-code">SUPABASE_URL = "https://xxxx.supabase.co"\nSUPABASE_ANON_KEY = "eyJhbGciOi..."</pre>' +
      '<p class="rp-foot">' + esc(t("authLocalFoot")) + '</p>';
  } else if (u) {
    const meta = u.user_metadata || {};
    const provider = (u.app_metadata && u.app_metadata.provider) ? String(u.app_metadata.provider) : (meta.provider || "email");
    const myReviews = myCount();
    const myTop = top5List().length;
    const myCheers = myCheerCount();
    body += '<div class="auth-user">' +
      '<span class="auth-av">' + esc(String(authorName()).slice(0, 1)) + '</span>' +
      '<span class="auth-who"><b>' + esc(authorName()) + '</b>' +
        '<span>' + esc(u.email || provider) + '</span></span>' +
      (CLOUD.admin ? '<span class="auth-badge adm">' + esc(t("authAdminBadge")) + '</span>' : '<span class="auth-badge">' + esc(provider) + '</span>') +
    '</div>' +
    '<div class="auth-stats">' + esc(t("authStats").replace("{r}", String(myReviews)).replace("{t}", String(myTop)).replace("{c}", String(myCheers))) + '</div>' +
    (CLOUD.error ? '<div class="auth-err">' + esc(t("authError").replace("{msg}", CLOUD.error)) + '</div>' : '') +
    '<button class="auth-btn ghost" type="button" data-auth="signout">' + esc(t("authSignOut")) + '</button>' +
    (CLOUD.admin ? '<button class="auth-btn ghost" type="button" data-auth="admin">' + esc(t("authAdmin")) + '</button>' : '');
  } else {
    body +=
      '<button class="auth-btn google" type="button" data-auth="google">' +
        '<span class="auth-ico" aria-hidden="true">G</span>' + esc(t("authGoogle")) + '</button>' +
      '<button class="auth-btn kakao" type="button" data-auth="kakao">' +
        '<span class="auth-ico" aria-hidden="true">K</span>' + esc(t("authKakao")) + '</button>' +
      '<div class="auth-or"><span>' + esc(t("authOr")) + '</span></div>' +
      '<label class="rp-field"><span class="rp-lab">' + esc(t("authEmailLbl")) + '</span>' +
        '<input class="rp-in" id="authEmail" type="email" inputmode="email" autocomplete="email" placeholder="' + esc(t("authEmailPh")) + '" value="' + esc(CLOUD.email) + '"></label>' +
      '<button class="auth-btn mail" type="button" data-auth="email"' + (CLOUD.busy ? " disabled" : "") + '>' + esc(CLOUD.busy ? t("authSending") : t("authEmailGo")) + '</button>' +
      '<p class="rp-hint">' + esc(t("authEmailHint")) + '</p>' +
      (CLOUD.linkSent ? '<div class="auth-ok">' + esc(t("authLinkSent").replace("{email}", CLOUD.sentTo || CLOUD.email)) + '</div>' : '') +
      (CLOUD.error ? '<div class="auth-err">' + esc(t("authError").replace("{msg}", CLOUD.error)) + '</div>' : '');
  }
  body += '</div>';
  return head + body;
}
function renderAuth() {
  if (!el.authInner) return;
  el.authInner.innerHTML = authHTML();
}
async function signInOAuth(provider) {
  if (!cloudLive()) { toast(t(CLOUD.on ? "cloudFail" : "cloudOff")); return; }
  const res = await sb.auth.signInWithOAuth({provider: provider, options: {redirectTo: authRedirect()}});
  if (res && res.error) { toast(res.error.message); syncFail(res.error); }
}
async function sendMagicLink() {
  if (!cloudLive()) { toast(t(CLOUD.on ? "cloudFail" : "cloudOff")); return; }
  const email = String(CLOUD.email || "").trim();
  if (!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(email)) { toast(t("authNeedEmail")); return; }
  CLOUD.busy = true;
  renderAuth();
  const res = await sb.auth.signInWithOtp({email: email, options: {emailRedirectTo: authRedirect(), shouldCreateUser: true}});
  CLOUD.busy = false;
  if (res.error) { toast(res.error.message); syncFail(res.error); renderAuth(); return; }
  CLOUD.linkSent = true;
  CLOUD.sentTo = email;
  renderAuth();
  toast(t("linkSent"));
}
async function signOutNow() {
  if (!sb) return;
  const res = await sb.auth.signOut();
  if (res && res.error) { toast(res.error.message); return; }
  renderAuth();
}

function renderAdminCloud() {
  if (!el.adminInner) return;
  if (!CLOUD.on) { renderAdminPin(); return; }
  const u = cloudUser();
  if (!u) {
    el.adminInner.innerHTML = adminHead(t("adSignSub")) +
      '<div class="rp-body">' +
        '<p class="rp-hint">' + esc(t("adSignHint")) + '</p>' +
        '<button class="auth-btn mail" type="button" data-auth="adminlogin">' + esc(t("adSignIn")) + '</button>' +
      '</div>';
    return;
  }
  if (!CLOUD.admin) {
    el.adminInner.innerHTML = adminHead(t("adTitle")) +
      '<div class="rp-body">' +
        '<p class="rp-hint">' + esc(t("adNoAdmin")) + '</p>' +
        '<p class="rp-foot">' + esc(t("adNoAdminFoot").replace("{email}", CLOUD.email || "-")) + '</p>' +
      '</div>';
    return;
  }
  renderAdmin();
}
function wireCloud() {
  if (el.acctBtn) el.acctBtn.addEventListener("click", () => openAuth());
  if (el.adminInner) {
    el.adminInner.addEventListener("click", e => {
      if (e.target.closest("[data-auth]")) { closeAdmin(); openAuth(); }
    });
  }
  if (el.authSheet) {
    el.authSheet.addEventListener("click", e => {
      if (e.target === el.authSheet) { closeAuth(); return; }
      if (e.target.closest("[data-authclose]")) { closeAuth(); return; }
      const btn = e.target.closest("[data-auth]");
      if (!btn) return;
      const act = btn.dataset.auth;
      if (act === "google") signInOAuth("google");
      else if (act === "kakao") signInOAuth("kakao");
      else if (act === "email") sendMagicLink();
      else if (act === "signout") signOutNow();
      else if (act === "admin") { closeAuth(); openAdmin(); }
    });
  }
  if (el.authInner) {
    el.authInner.addEventListener("input", e => {
      if (e.target && e.target.id === "authEmail") CLOUD.email = e.target.value;
    });
    el.authInner.addEventListener("keydown", e => {
      if (e.key === "Enter" && e.target && e.target.id === "authEmail") { e.preventDefault(); sendMagicLink(); }
    });
  }
  document.addEventListener("keydown", e => {
    if (e.key === "Escape" && el.authSheet && el.authSheet.classList.contains("open")) closeAuth();
  });
}
function cacheCloud() {
  el.acctBtn = $("#acctBtn");
  el.acctTxt = $("#acctTxt");
  el.acctAv = $("#acctAv");
  el.authSheet = $("#authSheet");
  el.authInner = $("#authInner");
}
function paintAll() {
  if (!el.grid) return;
  renderChrome();
  renderChips();
  renderHero();
  renderList();
  renderRecent();
  renderRank();
  renderPrice();
  renderTop5();
  renderTop5Badge();
  renderPetition();
  renderAccount();
  renderAdminBadge();
  if (openId) renderSheet(true);
  if (el.adminSheet && el.adminSheet.classList.contains("open")) renderAdminShell();
  if (ui.tab === "olympics") renderOlympics();
}
function applyCloudCopy() {
  if (!cloudLive()) return;
  S.foot = ["Ramen Dex · Vercel + Supabase", "Ramen Dex · Vercel + Supabase"];
  S.footSub = [
    "리뷰·TOP5·청원·제보·올림픽 기록은 로그인한 계정에 저장되고, 모든 이용자의 평가와 TOP5 가중치가 순위에 함께 합산됩니다.",
    "Reviews, TOP 5, petitions, reports and draws live in your account; every logged-in user's ratings and TOP 5 weights count toward the ranking."
  ];
  S.note = [
    "등록하면 계정에 저장되고 모든 이용자의 평균 별점과 순위에 바로 반영돼요.",
    "Saved to your account and counted toward everyone's average and ranking."
  ];
  S.petNote = [
    "공감 수는 모든 이용자의 공감이 합산된 값이에요. 단종 라면은 지금 팔지 않아 최저가 비교와 현역 TOP 5 대상이 아니에요.",
    "Cheer counts add up every user's cheer. Discontinued ramyun are not sold, so they stay out of the price list and TOP 5."
  ];
  S.rpFoot = [
    "제보는 검수 대기열에 올라가고, 관리자가 승인하면 도감에 등록됩니다.",
    "Reports go to the review queue and join the dex once an admin approves them."
  ];
  S.adFoot = [
    "승인하면 검색·순위·TOP 5·상세 화면에 바로 반영되고 모든 이용자에게 보입니다.",
    "Approved items show up in search, ranking, TOP 5 and detail for every user."
  ];
  S.olyNote = [
    "대진과 우승 기록은 계정에 저장되고, 최근 40회까지 남아요. 우승 라면은 8각 맛 지표가 가장 높은 항목으로 코멘트를 붙입니다.",
    "Draws and champions are saved to your account, up to the last 40 runs. The winning note quotes the bowl's highest 8-axis score."
  ];
  if (!cloudUser()) {
    S.note = [
      "지금은 이 기기에만 저장돼요. 로그인하면 모든 이용자의 평균과 순위에 반영됩니다.",
      "Saved on this device only. Sign in to count toward everyone's average and ranking."
    ];
  }
}

/* ---------- persistence ---------- */
function loadStore() {
  const read = key => {
    try {
      const raw = localStorage.getItem(key);
      if (!raw) return null;
      const p = JSON.parse(raw);
      return p && typeof p === "object" ? p : null;
    } catch (e) { return null; }
  };
  let p = read(LS3);
  if (!p) p = read(LS2);
  if (!p) p = read(LS1);
  if (!p) { seedPending(); return; }
  if (p.lang === "en" || p.lang === "ko") store.lang = p.lang;
  else if (LANG_CODES.indexOf(p.lang) >= 0) store.lang = p.lang;
  store._langSaved = LANG_CODES.indexOf(p.lang) >= 0;
  if (COUNTRY_IDS.indexOf(p.country) >= 0 && p.country !== "ALL") {
    store.country = p.country;
    store.countryPicked = p.countryPicked === true;
  }
  if (p.reviews && typeof p.reviews === "object") store.reviews = p.reviews;
  if (Array.isArray(p.top5)) store.top5 = p.top5.filter(id => typeof id === "string").slice(0, 5);
  if (p.petition && typeof p.petition === "object") {
    const pt = p.petition;
    if (pt.cheers && typeof pt.cheers === "object") {
      Object.keys(pt.cheers).forEach(k => { if (pt.cheers[k] && DISC.some(d => d.id === k)) store.petition.cheers[k] = true; });
    }
    if (pt.memos && typeof pt.memos === "object") {
      Object.keys(pt.memos).forEach(k => {
        if (!DISC.some(d => d.id === k) || !Array.isArray(pt.memos[k])) return;
        store.petition.memos[k] = pt.memos[k]
          .filter(m => m && typeof m.t === "string")
          .map(m => ({t:String(m.t).slice(0, 60), d:String(m.d || "").slice(0, 10)}))
          .slice(-5);
      });
    }
  }
  if (p.olympics && Array.isArray(p.olympics.history)) {
    store.olympics.history = p.olympics.history.filter(h => h && typeof h.w === "string" &&
      ["all", "soup", "stir"].indexOf(h.c) >= 0 && OLY_SIZES.indexOf(h.s) >= 0)
      .map(h => ({
        w: h.w,
        n: {ko: String((h.n && h.n.ko) || "").slice(0, 40), en: String((h.n && h.n.en) || "").slice(0, 60)},
        c: h.c, s: h.s, at: typeof h.at === "number" ? h.at : Date.now()
      })).slice(0, 40);
  }
  if (Array.isArray(p.pending)) {
    store.pending = p.pending.map(cleanReport).filter(Boolean);
  } else {
    seedPending();
  }
  if (Array.isArray(p.approved)) store.approved = p.approved.map(cleanReport).filter(Boolean);
  if (Array.isArray(p.rejected)) {
    store.rejected = p.rejected.filter(x => x && typeof x.id === "string")
      .map(x => ({id: x.id, name: String(x.name || "").slice(0, 24), at: typeof x.at === "number" ? x.at : Date.now()}));
  }
  if (p.adminOk === true) store.adminOk = true;
  if (p.adminSkip === true) store.adminSkip = true;
  if (p.itemEdits && typeof p.itemEdits === "object") {
    Object.keys(p.itemEdits).forEach(k => {
      const patch = p.itemEdits[k];
      if (k && patch && typeof patch === "object") store.itemEdits[k] = patch;
    });
  }
  loadFeedback();
  store.approved.forEach(r => { if (r && !find(r.id)) RAMEN.push(reportToItem(r, store.itemEdits[r.id])); });
}
function seedPending() {
  store.pending = seedReports().map(cleanReport).filter(Boolean);
}
let storageWarned = false;
function save() {
  const rec = {
    lang: store.lang, country: store.country, countryPicked: store.countryPicked,
    reviews: store.reviews, top5: store.top5,
    petition: {cheers: store.petition.cheers, memos: store.petition.memos},
    olympics: store.olympics,
    pending: store.pending, approved: store.approved, rejected: store.rejected,
    adminOk: store.adminOk, adminSkip: store.adminSkip
  };
  /* 관리자가 고친 항목이 있을 때만 저장해 둔다 (없으면 예전과 같은 모양) */
  if (Object.keys(store.itemEdits || {}).length) rec.itemEdits = store.itemEdits;
  try {
    localStorage.setItem(LS3, JSON.stringify(rec));
  }
  catch (e) {
    if (!storageWarned) {
      storageWarned = true;
      if (el.toast) toast(t("noStore"));
    }
  }
}
/* ---------- 개발자에게 온 한마디 (로컬 모드 저장분) ---------- */
function loadFeedback() {
  const list = [];
  try {
    const raw = localStorage.getItem(LSFB);
    const arr = raw ? JSON.parse(raw) : null;
    if (Array.isArray(arr)) {
      arr.forEach(r => {
        if (!r || !r.body) return;
        list.push({
          id: String(r.id || ""),
          name: String(r.name || "").slice(0, 60),
          contact: String(r.contact || "").slice(0, 80),
          body: String(r.body || "").slice(0, 1000),
          at: typeof r.at === "number" ? r.at : Date.now()
        });
      });
    }
  } catch (e) {}
  store.feedback = list.slice(0, FB_MAX);
}
function saveFeedback() {
  try { localStorage.setItem(LSFB, JSON.stringify((store.feedback || []).slice(0, FB_MAX))); } catch (e) {}
}
function addLocalFeedback(rec) {
  store.feedback.unshift(rec);
  store.feedback = store.feedback.slice(0, FB_MAX);
  saveFeedback();
}
function mineOf(id) {
  const list = store.reviews[id];
  if (!Array.isArray(list)) return [];
  return list.filter(r => r && typeof r.s === "number" && r.s >= 1 && r.s <= 5);
}
function myCount() {
  return Object.keys(store.reviews).reduce((n, k) => n + mineOf(k).length, 0);
}
function peerOf(id) {
  const list = (store.peerReviews && store.peerReviews[id]) ? store.peerReviews[id] : [];
  return list.filter(r => r && typeof r.s === "number");
}
function allReviews(item) {
  const base = item.reviews.map(r => ({u:r.u, s:r.s, sp:r.sp, t:r.t, base:true}));
  return mineOf(item.id).concat(peerOf(item.id)).concat(base);
}
function avgOf(item) {
  const rs = allReviews(item);
  if (!rs.length) return 0;
  return rs.reduce((a, r) => a + r.s, 0) / rs.length;
}

/* ---------- taste axes ---------- */
const axName = ax => nm(ax.n);
const axShort = ax => nm(ax.s);
function tasteCopy(t2) {
  const o = {};
  AXES.forEach(a => { o[a.k] = t2[a.k]; });
  return o;
}
function tasteDiffers(a, b) {
  if (!a || !b) return false;
  for (let i = 0; i < AXES.length; i++) if (a[AXES[i].k] !== b[AXES[i].k]) return true;
  return false;
}

/* ---------- icons & illustration ---------- */
const FLAME = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2.1c0 0-6.7 6.7-6.7 12a6.7 6.7 0 0 0 13.4 0C18.7 8.8 12 2.1 12 2.1Zm0 7c0 0-2.9 3.1-2.9 5.4a2.9 2.9 0 0 0 5.8 0c0-2.3-2.9-5.4-2.9-5.4Z"/></svg>';
const XICON = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round"><path d="M6 6l12 12M18 6L6 18"/></svg>';
const LINKICON = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" aria-hidden="true"><path d="M10.5 13.5a3.5 3.5 0 0 0 5 0l2.5-2.5a3.5 3.5 0 0 0-5-5L11.8 7"/><path d="M13.5 10.5a3.5 3.5 0 0 0-5 0L6 13a3.5 3.5 0 0 0 5 5l1.2-1.2"/></svg>';
const HEART = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 20.4 4.7 13a4.8 4.8 0 0 1 0-6.8 4.8 4.8 0 0 1 6.8 0l.5.5.5-.5a4.8 4.8 0 0 1 6.8 0 4.8 4.8 0 0 1 0 6.8L12 20.4Z"/></svg>';
const GLOBE = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.6 2.5 2.6 15 0 18-2.6-3-2.6-15.5 0-18Z"/></svg>';
const INFO = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="12" cy="12" r="9"/><path d="M12 8h.01M11 12h1v4h1"/></svg>';
const CHEV = '<svg class="chev" viewBox="0 0 24 24" width="13" height="13" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" aria-hidden="true"><path d="M6 9l6 6 6-6"/></svg>';
const BAG_ICON = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round" aria-hidden="true"><path d="M7 8h10c1.15 0 1.9 1.05 1.7 2.1l-1.4 8.6A2 2 0 0 1 15.32 20H8.68a2 2 0 0 1-1.98-1.3L5.3 10.1C5.1 9.05 5.85 8 7 8Z"/><path d="M6.4 8 8 3.6h8L17.6 8"/><path d="M9.2 12.4c1.7 1 3.9 1 5.6 0"/></svg>';
const CUP_ICON = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round" aria-hidden="true"><path d="M6.2 7h11.6l-1.1 12.1a1.8 1.8 0 0 1-1.8 1.6H9.1a1.8 1.8 0 0 1-1.8-1.6L6.2 7Z"/><path d="M5 5.5a1 1 0 0 1 1-1h12a1 1 0 0 1 1 1V7H5V5.5Z"/><path d="M9.4 11.4h5.2"/></svg>';
const EMPTY = '<svg viewBox="0 0 120 120" fill="none" stroke="#C9CDD4" stroke-width="3" stroke-linecap="round"><path d="M18 62h84c0 23-18 36-42 36S18 85 18 62Z" fill="#F4F5F7"/><ellipse cx="60" cy="62" rx="42" ry="10" fill="#ECEEF1"/><path d="M40 52c-6-6 6-9 0-15M60 48c-6-6 6-9 0-15M80 52c-6-6 6-9 0-15"/></svg>';

const BROTH = {
  soup:    ["#B8112C", "#E2543F"],
  stir:    ["#9E3317", "#D9612C"],
  mix:     ["#AE1F2B", "#DF4A40"],
  jjajang: ["#4F311C", "#8A5A34"]
};
function bowl(item, size) {
  const c = BROTH[item.cat] || BROTH.soup;
  const k = "k" + (++uid);
  const s = size || 70;
  return '<svg viewBox="0 0 120 120" width="' + s + '" height="' + s + '" aria-hidden="true">' +
    '<defs>' +
      '<linearGradient id="rim' + k + '" x1="0" y1="0" x2="0.3" y2="1">' +
        '<stop offset="0" stop-color="#FFFFFF"/><stop offset="1" stop-color="#EFDDC7"/></linearGradient>' +
      '<linearGradient id="br' + k + '" x1="0.1" y1="0" x2="0.9" y2="1">' +
        '<stop offset="0" stop-color="' + c[1] + '"/><stop offset="1" stop-color="' + c[0] + '"/></linearGradient>' +
    '</defs>' +
    '<g stroke="#C99565" stroke-width="3" stroke-linecap="round" fill="none" opacity="0.5">' +
      '<path d="M44 30c-6-6 6-10 0-17"/><path d="M60 26c-6-6 6-10 0-17"/><path d="M76 30c-6-6 6-10 0-17"/></g>' +
    '<ellipse cx="60" cy="106" rx="31" ry="5" fill="#7A4A2A" opacity="0.14"/>' +
    '<path d="M16 58h88c0 24-19 39-44 39S16 82 16 58Z" fill="url(#rim' + k + ')"/>' +
    '<path d="M16 58h88c0 4-0.7 7.7-1.9 11H17.9C16.7 65.7 16 62 16 58Z" fill="#F7EADB"/>' +
    '<ellipse cx="60" cy="58" rx="44" ry="12" fill="#FFFCF7"/>' +
    '<ellipse cx="60" cy="58" rx="40" ry="10" fill="url(#br' + k + ')"/>' +
    '<g stroke="#F7D79C" stroke-width="3" fill="none" stroke-linecap="round">' +
      '<path d="M28 56c6-4 12 3 18-1s12 3 18-1 12 3 18-1"/>' +
      '<path d="M31 62c6-4 12 3 18-1s12 3 18-1 11 3 17-1"/>' +
      '<path d="M37 68c7-3 12 2 19-2s12 3 17-1"/></g>' +
    '<ellipse cx="45" cy="55" rx="10" ry="8" fill="#FFFDF3" stroke="#F0DEC0" stroke-width="1.4"/>' +
    '<circle cx="45" cy="55" r="4.4" fill="#F2A13A"/>' +
    '<g fill="#4E9A4F">' +
      '<rect x="65" y="49" width="9" height="3" rx="1.5" transform="rotate(-14 69 50)"/>' +
      '<rect x="72" y="57" width="8" height="3" rx="1.5" transform="rotate(20 76 58)"/>' +
      '<rect x="33" y="64" width="7" height="3" rx="1.5" transform="rotate(-22 36 65)"/></g>' +
    '<path d="M62 63c5-2 9 0 10 3-4 2-8 1-10-3Z" fill="#C4122F"/>' +
    '<g stroke="#C9A176" stroke-width="2.6" stroke-linecap="round" opacity="0.85">' +
      '<path d="M100 10 84 46"/><path d="M108 15 92 48"/></g>' +
    '</svg>';
}
/* ---------- poster ---------- */
const ONERR = "onerror=\"this.closest('.poster').classList.add('p-fail')\"";
function posterHTML(item, opts) {
  const o = opts || {};
  const tone = item.tone || "#222226";
  const name = nm(item.name);
  const cls = "poster" + (o.cls ? " " + o.cls : "") + (item.posterUrl ? "" : " p-fail");
  let h = '<span class="' + cls + '" style="--tone:' + esc(tone) + '">' +
    '<span class="p-art" aria-hidden="true"><span class="p-initial">' + esc(name) + '</span></span>';
  if (item.posterUrl) {
    const fit = item.posterFit === "contain" ? "contain" : "cover";
    h += '<img class="p-img" style="object-fit:' + fit + '" src="' + esc(item.posterUrl) + '" alt="' + esc(name + " " + t("posterAlt")) +
      '" loading="lazy" decoding="async" referrerpolicy="no-referrer" ' + ONERR + '>';
  }
  if (isNewItem(item) && o.newTag !== false) h += '<span class="p-new">' + esc(t("badgeNew")) + '</span>';
  return h + '</span>';
}
function flames(n) {
  let out = "";
  for (let i = 1; i <= 5; i++) out += '<span style="color:' + (i <= n ? "#E0492D" : "#EADCCB") + '">' + FLAME + '</span>';
  return out;
}
function starRow(v) {
  const pct = Math.max(0, Math.min(100, (v / 5) * 100));
  return '<span style="position:relative;display:inline-block;color:#DCDFE4;letter-spacing:1px;font-size:12px;line-height:1">' +
    '★★★★★<span style="position:absolute;left:0;top:0;overflow:hidden;white-space:nowrap;color:#F2A33C;width:' + pct.toFixed(1) + '%">★★★★★</span></span>';
}
function fmtPills(item, big) {
  const cls = "fmt-pill" + (big ? " big" : "");
  let out = '<span class="fmt">';
  if (item.formats.indexOf("bag") >= 0) out += '<span class="' + cls + ' bag">' + BAG_ICON + '<span>' + t("fmtBag") + '</span></span>';
  if (item.formats.indexOf("cup") >= 0) out += '<span class="' + cls + ' cup">' + CUP_ICON + '<span>' + t("fmtCup") + '</span></span>';
  return out + '</span>';
}

/* ---------- price offers (sample) ---------- */
function offersFor(item, fmt) {
  const base = item.price[fmt];
  if (!base) return [];
  const koMode = isKO();
  const q = (koMode ? item.name.ko : (item.name.en || item.name.ko)) +
    (fmt === "cup" ? (koMode ? " 컵라면" : " cup") : (koMode ? "" : " ramen"));
  const out = sitesFor().map(s => {
    const jitter = 0.96 + (hash32(item.id + fmt + s.ko) % 7) / 100;
    const unit = Math.max(200, Math.round(base * s.f * jitter / 10) * 10);
    const count = s.pack[fmt];
    return {site: koMode ? s.ko : s.en, count: count, unit: unit, price: unit * count, url: s.url(q)};
  });
  out.sort((a, b) => a.unit - b.unit);
  return out;
}
function bestOffer(item, fmt) {
  const o = offersFor(item, fmt);
  return o.length ? o[0] : null;
}
function cheapest(item) {
  let best = null;
  item.formats.forEach(f => {
    const o = bestOffer(item, f);
    if (o && (!best || o.unit < best.unit)) best = {unit:o.unit, fmt:f, site:o.site, count:o.count, price:o.price};
  });
  return best;
}

/* ---------- my top 5 ---------- */
const T5W = [5, 4, 3, 2, 1];
function top5List() {
  const raw = Array.isArray(store.top5) ? store.top5 : [];
  const out = [];
  for (let i = 0; i < raw.length && out.length < 5; i++) {
    const id = raw[i];
    if (!find(id)) continue;
    if (out.indexOf(id) >= 0) continue;
    out.push(id);
  }
  return out;
}
function top5Rank(id) {
  const i = top5List().indexOf(id);
  return i < 0 ? 0 : i + 1;
}
function top5Weight(id) {
  const r = top5Rank(id);
  return r ? T5W[r - 1] : 0;
}

/* ---------- ranking (sample) ---------- */
function baseScore(item, periodId) {
  const p = PERIODS.filter(x => x.id === periodId)[0] || PERIODS[0];
  const avg = avgOf(item), n = allReviews(item).length;
  const noise = (hash32(item.id + ":" + periodId) % 1000) / 1000;
  return avg * 10 + Math.min(n, 30) * 0.3 + noise * p.w;
}
/* 클라우드 모드에서는 모든 이용자의 TOP5 가중치 합계가 점수에 더해진다 */
function top5AggWeight(id) {
  if (cloudLive()) return ((store.t5Agg && store.t5Agg[id]) || 0) + (session ? 0 : top5Weight(id));
  return top5Weight(id);
}
function scoreOf(item, periodId) {
  return baseScore(item, periodId) + top5AggWeight(item.id);
}
/* 리뷰 하나가 그 나라 점수에 더하는 가중치 (별점 좋을수록 조금 더) */
const revWeight = stars => 0.8 + (Number(stars) - 3) * 0.5;
/* 그 나라 이용자들이 남긴 TOP5 가중치 + 리뷰 점수 */
function ctryUserWeight(cid, id) {
  let w = 0;
  const agg = store.cAgg || {};
  const pours = (agg.cRev && agg.cRev[cid]) || null;
  if (pours && pours[id]) w += pours[id];
  const put = (agg.cTop && agg.cTop[cid]) || null;
  if (put && put[id]) w += put[id];
  if (!cloudLive()) {
    /* 로컬 모드: 이 기기에 쌓인 내 리뷰·TOP5 를 내 국가 점수로 합산 */
    if (store.country === cid) {
      mineOf(id).forEach(r => { w += revWeight(r.s); });
      w += top5Weight(id);
    }
  }
  return w;
}
function ctryScoreOf(item, periodId, cid) {
  if (!cid || cid === "ALL") return scoreOf(item, periodId);
  return scoreOf(item, periodId) + seedW(cid, item.id) + ctryUserWeight(cid, item.id);
}
function rankRows(periodId, catId, cid) {
  const cat = catId || "all";
  const country = cid || "ALL";
  const byScore = (a, b) => (b.score - a.score) || (avgOf(b.it) - avgOf(a.it)) || (a.it.name.ko < b.it.name.ko ? -1 : 1);
  const pool = RAMEN.filter(it => inRankCat(it, cat));
  const rows = pool.map(it => ({it:it, score:ctryScoreOf(it, periodId, country)}));
  rows.sort(byScore);
  const prev = pool.map(it => ({it:it, score:baseScore(it, periodId + "p")}));
  prev.sort(byScore);
  const prevRank = {};
  prev.forEach((r, i) => { prevRank[r.it.id] = i + 1; });
  /* 다른 나라 순위를 볼 때는 같은 분류의 한국 순위를 함께 계산해 배지로 붙인다 */
  let krRank = null;
  if (country !== "ALL") {
    krRank = {};
    const krRows = pool.map(it => ({it:it, score:ctryScoreOf(it, periodId, "KR")}));
    krRows.sort(byScore);
    krRows.forEach((r, i) => { krRank[r.it.id] = i + 1; });
  }
  return rows.map((r, i) => ({it:r.it, rank:i + 1, score:r.score, weight:top5Weight(r.it.id),
    t5:top5Rank(r.it.id), heat:r.it.taste.heat, kr:krRank ? krRank[r.it.id] : 0,
    delta:(prevRank[r.it.id] || 0) - (i + 1)}));
}
/* 국물라면 = cat "soup", 볶음·비빔면 = 국물 없는 면(볶음·비빔·짜장) */
function inRankCat(item, catId) {
  if (catId === "soup") return item.cat === "soup";
  if (catId === "stir") return item.cat === "stir" || item.cat === "mix" || item.cat === "jjajang";
  return true;
}
/* 맵기 순: 8각 지표의 매운맛(spicy = taste.heat) 내림차순, 동점이면 순위 점수 → 평균 별점 */
function heatRows(periodId, cid) {
  const country = cid || "ALL";
  const rows = RAMEN.map(it => ({it:it, heat:it.taste.heat, score:ctryScoreOf(it, periodId, country),
    weight:top5Weight(it.id), t5:top5Rank(it.id)}));
  rows.sort((a, b) => (b.heat - a.heat) || (b.score - a.score) || (avgOf(b.it) - avgOf(a.it)) ||
    (a.it.name.ko < b.it.name.ko ? -1 : 1));
  return rows.map((r, i) => ({it:r.it, rank:i + 1, heat:r.heat, score:r.score, weight:r.weight, t5:r.t5, delta:0}));
}
/* 매운맛 5칸 게이지 */
function heatBar(v) {
  let s = '<span class="heat-bar" aria-hidden="true">';
  for (let i = 1; i <= 5; i++) s += '<i class="' + (i <= v ? "on" : "") + '"></i>';
  return s + '</span>';
}
function priceRows(fmt) {
  return RAMEN.filter(it => !!it.price[fmt])
    .map(it => ({it:it, offer:bestOffer(it, fmt)}))
    .filter(r => !!r.offer)
    .sort((a, b) => (a.offer.unit - b.offer.unit) || (b.it.taste.heat - a.it.taste.heat));
}

/* ---------- radar chart ---------- */
const RADAR = {w:300, h:244, cx:150, cy:124, r:74};
const ALL5 = {heat:5, salt:5, savor:5, nutty:5, sweet:5, body:5, noodle:5, arom:5};
function axisPoint(i, v) {
  const ang = (-90 + i * 45) * Math.PI / 180;
  const rr = RADAR.r * (v / 5);
  return [RADAR.cx + rr * Math.cos(ang), RADAR.cy + rr * Math.sin(ang)];
}
function polyPoints(taste) {
  const pts = [];
  for (let i = 0; i < AXES.length; i++) {
    const p = axisPoint(i, taste[AXES[i].k]);
    pts.push(p[0].toFixed(1) + "," + p[1].toFixed(1));
  }
  return pts.join(" ");
}
function radarSVG(a, b) {
  const C = RADAR;
  let s = '<svg class="radar-svg" viewBox="0 0 ' + C.w + ' ' + C.h + '" role="img" aria-label="' + esc(t("taste")) + '">';
  s += '<polygon points="' + polyPoints(ALL5) + '" fill="#FFFCF5" stroke="#E8D5BC" stroke-width="1"/>';
  for (let l = 2; l <= 4; l++) {
    const ring = {};
    AXES.forEach(ax => { ring[ax.k] = l; });
    s += '<polygon points="' + polyPoints(ring) + '" fill="none" stroke="#F1E4D1" stroke-width="0.8"/>';
  }
  for (let i = 0; i < AXES.length; i++) {
    const p = axisPoint(i, 5);
    s += '<line x1="' + C.cx + '" y1="' + C.cy + '" x2="' + p[0].toFixed(1) + '" y2="' + p[1].toFixed(1) + '" stroke="#F1E4D1" stroke-width="0.8"/>';
  }
  if (b) {
    s += '<polygon points="' + polyPoints(b) + '" fill="rgba(44,110,143,0.17)" stroke="#2C6E8F" stroke-width="1.7" stroke-linejoin="round"/>';
    for (let i = 0; i < AXES.length; i++) {
      const p = axisPoint(i, b[AXES[i].k]);
      s += '<circle cx="' + p[0].toFixed(1) + '" cy="' + p[1].toFixed(1) + '" r="2.1" fill="#2C6E8F"/>';
    }
  }
  s += '<polygon points="' + polyPoints(a) + '" fill="rgba(196,18,47,0.20)" stroke="#C4122F" stroke-width="1.9" stroke-linejoin="round"/>';
  for (let i = 0; i < AXES.length; i++) {
    const p = axisPoint(i, a[AXES[i].k]);
    s += '<circle cx="' + p[0].toFixed(1) + '" cy="' + p[1].toFixed(1) + '" r="2.4" fill="#C4122F"/>';
  }
  for (let i = 0; i < AXES.length; i++) {
    const p = axisPoint(i, 5);
    const ang = (-90 + i * 45) * Math.PI / 180;
    const lx = C.cx + (C.r + 16) * Math.cos(ang);
    const ly = C.cy + (C.r + 15) * Math.sin(ang);
    const anchor = Math.cos(ang) > 0.35 ? "start" : (Math.cos(ang) < -0.35 ? "end" : "middle");
    s += '<text x="' + lx.toFixed(1) + '" y="' + ly.toFixed(1) + '" text-anchor="' + anchor +
      '" dy="0.34em" font-size="10" font-weight="700" fill="#7B6555">' + esc(axShort(AXES[i])) + '</text>';
  }
  s += '</svg>';
  return s;
}
function cmpTableHTML(item, b) {
  if (!b) {
    return '<table class="ctable"><tbody>' + AXES.map(ax =>
      '<tr><td class="lbl">' + esc(axName(ax)) + '</td><td class="v">' +
        '<span class="dot a"></span>' + item.taste[ax.k] + '</td></tr>'
    ).join("") + '</tbody></table>';
  }
  return '<table class="ctable"><thead><tr>' +
      '<th class="lbl">' + esc(t("colAxis")) + '</th>' +
      '<th>A</th><th>B</th><th>' + esc(t("colDiff")) + '</th></tr></thead><tbody>' +
    AXES.map(ax => {
      const va = item.taste[ax.k], vb = b.taste[ax.k], d = va - vb;
      const dCls = d > 0 ? "d-pos" : (d < 0 ? "d-neg" : "d-zero");
      const dTxt = d > 0 ? "+" + d : (d < 0 ? String(d) : "–");
      return '<tr><td class="lbl">' + esc(axName(ax)) + '</td>' +
        '<td class="v"><span class="dot a"></span>' + va + '</td>' +
        '<td class="v"><span class="dot b"></span>' + vb + '</td>' +
        '<td class="d ' + dCls + '">' + dTxt + '</td></tr>';
    }).join("") + '</tbody></table>';
}
function tasteHTML(item) {
  const b = ui.compareId ? find(ui.compareId) : null;
  const opts = RAMEN.filter(r => r.id !== item.id)
    .slice().sort((x, y) => (nm(x.name) < nm(y.name) ? -1 : 1))
    .map(r => '<option value="' + r.id + '"' + (ui.compareId === r.id ? " selected" : "") + '>' + esc(nm(r.name)) + '</option>').join("");
  return '<div class="radar-card">' +
    '<div class="radar-top"><div class="legend">' +
      '<span class="a"><i></i>' + esc(shortName(nm(item.name))) + '</span>' +
      '<span class="b" id="legendB"><i></i>' + esc(b ? shortName(nm(b.name)) : t("legendB")) + '</span>' +
    '</div></div>' +
    '<div id="chartWrap">' + radarSVG(item.taste, b ? b.taste : null) + '</div>' +
    '<div class="cmp-row"><label for="cmpSel">' + esc(t("compareLbl")) + '</label>' +
      '<select class="sel" id="cmpSel"><option value="">' + esc(t("compareNone")) + '</option>' + opts + '</select></div>' +
    '<div id="tblWrap">' + cmpTableHTML(item, b) + '</div>' +
    '<p class="cmp-empty" id="cmpEmpty"' + (b ? ' hidden' : '') + '>' + esc(t("cmpEmpty")) + '</p>' +
  '</div>';
}
function shortName(n) {
  const str = String(n);
  return str.length > 14 ? str.slice(0, 13) + "…" : str;
}
function unitShort(f) {
  return t(f === "cup" ? "perCupShort" : "perBagShort");
}

/* ---------- 신제품 판정 (출시 90일) ---------- */
const NEW_DAYS = 90;
function refNow() {
  const ov = (typeof window !== "undefined" && window.RAMEN_TODAY) ? String(window.RAMEN_TODAY) : "";
  if (ov) {
    const d0 = new Date(ov + "T00:00:00");
    if (!isNaN(d0.getTime())) return d0;
  }
  return new Date();
}
function parseReleased(s) {
  if (!s) return null;
  const m = /^(\d{4})-(\d{2})(?:-(\d{2}))?$/.exec(String(s).trim());
  if (!m) return null;
  const d = new Date(Number(m[1]), Number(m[2]) - 1, m[3] ? Number(m[3]) : 1);
  return isNaN(d.getTime()) ? null : d;
}
function daysSinceRelease(item) {
  const d = parseReleased(item && item.releasedAt);
  if (!d) return Infinity;
  const now = refNow();
  const a = new Date(d.getFullYear(), d.getMonth(), d.getDate()).getTime();
  const b = new Date(now.getFullYear(), now.getMonth(), now.getDate()).getTime();
  return Math.round((b - a) / 86400000);
}
function isNewItem(item) {
  const n = daysSinceRelease(item);
  return n >= 0 && n <= NEW_DAYS;
}
function fmtReleased(s) {
  const m = /^(\d{4})-(\d{2})(?:-(\d{2}))?$/.exec(String(s == null ? "" : s).trim());
  if (!m) return "";
  return m[1] + "." + m[2] + (m[3] ? "." + m[3] : "");
}

/* ---------- 이용자 제보 · 관리자 승인 ---------- */
const REPORT_CATS = ["soup", "stir", "mix", "jjajang"];
const DEFAULT_TASTE = {
  soup:    {heat:3, salt:4, savor:4, nutty:2, sweet:1, body:3, noodle:3, arom:3},
  stir:    {heat:4, salt:3, savor:3, nutty:2, sweet:3, body:4, noodle:4, arom:3},
  mix:     {heat:3, salt:4, savor:3, nutty:2, sweet:3, body:3, noodle:4, arom:3},
  jjajang: {heat:1, salt:4, savor:4, nutty:3, sweet:3, body:4, noodle:4, arom:2}
};
const BRAND_TONE = {"농심":"#C8102F","오뚜기":"#D8431C","삼양":"#17181A","팔도":"#215F9A","풀무원":"#5C7A55","하림":"#B03A2A"};

function seedReports() {
  return [
    {id:"seed-sacheon", name:"사천짜파게티", brand:"농심", formats:["bag"], cat:"jjajang",
     releasedAt:"2022-03", desc:"짜파게티에 사천식 마라 향과 고추기름을 더한 매운 짜장. 출시 당시 ‘마라짜장’ 유행을 만든 제품.",
     posterUrl:"", at: Date.now() - 3600 * 1000 * 26},
    {id:"seed-rolyeol", name:"로열라면", brand:"오뚜기", formats:["bag", "cup"], cat:"stir",
     releasedAt:"2026-05-18", desc:"열라면 30주년 기념 볶음면. 열라면을 우유·치즈로 끓이던 레시피를 제품으로 옮긴 K-로제 스타일.",
     posterUrl:"", at: Date.now() - 3600 * 1000 * 5}
  ];
}
function cleanReport(r) {
  if (!r || typeof r !== "object") return null;
  const name = String(r.name || "").trim().slice(0, 24);
  if (!name) return null;
  const fmts = (Array.isArray(r.formats) ? r.formats : []).filter(f => f === "bag" || f === "cup");
  const cat = REPORT_CATS.indexOf(r.cat) >= 0 ? r.cat : "soup";
  const img = String(r.posterUrl || "").trim();
  const memo = String(r.memo || "").trim().slice(0, 140);
  const photo = String(r.photoData || "");
  const out = {
    id: String(r.id || ("r" + Math.random().toString(36).slice(2, 8))),
    name: name,
    brand: String(r.brand || "").trim().slice(0, 12),
    formats: fmts.length ? fmts : ["bag"],
    cat: cat,
    releasedAt: parseReleased(r.releasedAt) ? String(r.releasedAt).slice(0, 10) : "",
    desc: String(r.desc || "").trim().slice(0, 80),
    posterUrl: /^https?:\/\//i.test(img) ? img : "",
    at: typeof r.at === "number" ? r.at : Date.now()
  };
  /* 간편 제보에서만 붙는 값. 비어 있으면 예전 제보와 똑같은 모양으로 둔다. */
  if (memo) out.memo = memo;
  if (/^data:image\//i.test(photo)) out.photoData = photo;
  return out;
}
/* 관리자가 고친 값(patch)을 라면 항목에 덮어쓴다. patch가 없으면 그대로 둔다. */
function applyItemPatch(item, patch) {
  if (!item || !patch || typeof patch !== "object") return item;
  const s = (v, n) => String(v == null ? "" : v).trim().slice(0, n);
  const nk = s(patch.name_ko, 24);
  const ne = s(patch.name_en, 60);
  if (nk) item.name = Object.assign({}, item.name, {ko: nk, en: ne || nk});
  else if (ne) item.name = Object.assign({}, item.name, {en: ne});
  const bk = s(patch.brand_ko, 12);
  const be = s(patch.brand_en, 30);
  if (bk) item.brand = Object.assign({}, item.brand, {ko: bk, en: be || bk});
  else if (be) item.brand = Object.assign({}, item.brand, {en: be});
  if (REPORT_CATS.indexOf(patch.cat) >= 0) item.cat = patch.cat;
  if (Array.isArray(patch.formats)) {
    const fm = patch.formats.filter(f => f === "bag" || f === "cup").slice(0, 2);
    if (fm.length) item.formats = fm;
  }
  if (typeof patch.poster_url === "string") item.posterUrl = patch.poster_url;
  if (patch.price && typeof patch.price === "object") {
    const price = {};
    ["bag", "cup"].forEach(f => {
      const v = Number(patch.price[f]);
      if (isFinite(v) && v > 0) price[f] = Math.round(v);
    });
    if (Object.keys(price).length) item.price = price;
  }
  if (patch.taste && typeof patch.taste === "object") {
    const taste = {};
    AXES.forEach(ax => {
      const v = Number(patch.taste[ax.k]);
      taste[ax.k] = isFinite(v) ? Math.max(0, Math.min(5, Math.round(v))) : 3;
    });
    item.taste = taste;
  }
  const dk = s(patch.desc_ko, 200);
  const de = s(patch.desc_en, 200);
  if (dk || de) item.desc = {ko: dk, en: de || dk};
  if (typeof patch.released_at === "string" && parseReleased(patch.released_at)) item.releasedAt = patch.released_at.slice(0, 10);
  return item;
}
function reportToItem(r, patch) {
  const cat = REPORT_CATS.indexOf(r.cat) >= 0 ? r.cat : "soup";
  const fmts = r.formats.slice();
  const brand = r.brand || (isKO() ? "기타" : "Other");
  const line = r.desc || r.memo || (isKO()
    ? "이용자가 제보하고 관리자가 승인한 라면입니다."
    : "A ramyun reported by a user and approved by the admin.");
  const p1 = isKO() ? "이용자 제보 · 관리자 승인으로 등록" : "Added by user report · approved by admin";
  const p2 = isKO() ? "맛 지표와 가격은 기본값이니 리뷰로 채워 주세요" : "Taste and price start at defaults — fill them with reviews";
  const item = {
    id: r.id,
    name: {ko: r.name, en: r.name},
    brand: {ko: brand, en: brand},
    cat: cat,
    formats: fmts,
    releasedAt: r.releasedAt || "",
    posterUrl: r.posterUrl || r.photoData || "",
    posterFrom: isKO() ? "이용자 제보 이미지" : "User-submitted image",
    tone: BRAND_TONE[r.brand] || "#4A4E57",
    taste: tasteCopy(DEFAULT_TASTE[cat] || DEFAULT_TASTE.soup),
    price: {},
    desc: {ko: line, en: line},
    points: {ko: [p1, p2], en: [p1, p2]},
    reviews: [],
    user: true
  };
  return patch ? applyItemPatch(item, patch) : item;
}
function pendingCount() { return store.pending.length; }
function pendingCount() { return store.pending.length; }
/* 실제 배포 모드(CLOUD.on)에서 관리자가 아니면 관리자 화면 자체를 열지 않는다.
   로컬 미리보기(CLOUD.on === false)는 예전처럼 PIN 0000으로 체험한다. */
function adminGated() { return CLOUD.on && !CLOUD.admin; }
function renderAdminBadge() {
  if (!el.adminBadge) return;
  const n = pendingCount();
  const gated = adminGated();
  el.adminBadge.textContent = n > 9 ? "9+" : String(n);
  el.adminBadge.hidden = n === 0 || gated;
  if (el.openAdmin) {
    el.openAdmin.classList.toggle("has", n > 0 && !gated);
    el.openAdmin.hidden = gated;
    el.openAdmin.setAttribute("aria-hidden", gated ? "true" : "false");
  }
  if (el.addReportTxt) el.addReportTxt.textContent = t("rpOpen");
  if (el.adminTxt) el.adminTxt.textContent = t("adOpen");
  if (el.adminBadge) el.adminBadge.setAttribute("aria-label", t("adBadgeAria").replace("{n}", String(n)));
  if (gated && el.adminSheet && el.adminSheet.classList.contains("open")) closeAdmin();
}

function syncScrollLock() {
  const any = !!openId ||
    (el.reportSheet && el.reportSheet.classList.contains("open")) ||
    (el.authSheet && el.authSheet.classList.contains("open")) ||
    (el.fbSheet && el.fbSheet.classList.contains("open")) ||
    (el.adminSheet && el.adminSheet.classList.contains("open"));
  document.body.style.overflow = any ? "hidden" : "";
}

/* ---------- 제보 시트 ---------- */
function openReport() {
  ui.rfmt = {bag: true, cup: false};
  ui.rphoto = "";
  ui.rmore = false;
  ui.rcat = "soup";
  renderReport();
  el.reportSheet.classList.add("open");
  el.reportSheet.setAttribute("aria-hidden", "false");
  syncScrollLock();
  el.reportInner.scrollTop = 0;
  const n = $("#rpMemo", el.reportInner);
  if (n && n.focus) n.focus({preventScroll: true});
}
function closeReport() {
  el.reportSheet.classList.remove("open");
  el.reportSheet.setAttribute("aria-hidden", "true");
  syncScrollLock();
}
function rpField(label, hint, inner) {
  return '<label class="rp-field"><span class="rp-lab">' + esc(label) +
    (hint ? '<i class="rp-opt">' + esc(hint) + '</i>' : '') + '</span>' + inner + '</label>';
}
function catOptionsHTML(cur) {
  return REPORT_CATS.map(c =>
    '<option value="' + c + '"' + (cur === c ? " selected" : "") + '>' + esc(t(CAT[c])) + '</option>').join("");
}
function todayISO() {
  const d = refNow();
  const p2 = n => (n < 10 ? "0" + n : String(n));
  return d.getFullYear() + "-" + p2(d.getMonth() + 1) + "-" + p2(d.getDate());
}
/* 간편 제보: 사진 한 장이나 한 줄이면 올라간다. 자세한 입력은 접어 둔다. */
function rpPhotoInner() {
  const photo = ui.rphoto;
  return '<div class="rp-photo-box' + (photo ? " has" : "") + '">' +
      (photo
        ? '<img src="' + esc(photo) + '" alt="" loading="lazy">'
        : '<span class="rp-photo-ic" aria-hidden="true">' + BAG_ICON + '</span>') +
    '</div>' +
    '<span class="rp-photo-btns">' +
      '<button class="btn btn-ghost" type="button" data-rphoto>' + esc(t(photo ? "rpPhotoChange" : "rpPhotoPick")) + '</button>' +
      (photo ? '<button class="btn btn-ghost" type="button" data-rphotodel>' + esc(t("rpPhotoDel")) + '</button>' : '') +
    '</span>';
}
function renderReport() {
  const maxD = todayISO();
  el.reportInner.innerHTML =
    '<div class="rp-head">' +
      '<button class="d-close" type="button" data-rclose aria-label="' + esc(t("close")) + '">' + XICON + '</button>' +
      '<h2 id="rpTitle">' + esc(t("rpTitle")) + '</h2>' +
      '<p>' + esc(t("rpSub")) + '</p>' +
    '</div>' +
    '<div class="rp-body">' +
      '<div class="rp-field"><span class="rp-lab">' + esc(t("rpPhotoLbl")) + '<i class="rp-opt">' + esc(t("rpOpt")) + '</i></span>' +
        '<div class="rp-photo" id="rpPhotoBox">' + rpPhotoInner() + '</div>' +
        '<p class="rp-hint">' + esc(t("rpPhotoHint")) + '</p></div>' +
      rpField(t("rpMemoLbl"), t("rpOpt"), '<input class="rp-in" id="rpMemo" maxlength="120" autocomplete="off" placeholder="' + esc(t("rpMemoPh")) + '">') +
      '<button class="rp-more" type="button" data-rmore aria-expanded="' + (ui.rmore ? "true" : "false") + '">' +
        '<span>' + esc(t(ui.rmore ? "rpMoreClose" : "rpMoreOpen")) + '</span>' + CHEV +
      '</button>' +
      '<div class="rp-morebody" id="rpMore"' + (ui.rmore ? "" : " hidden") + '>' +
        '<p class="rp-hint">' + esc(t("rpDetailNote")) + '</p>' +
        rpField(t("rpName"), t("rpOpt"), '<input class="rp-in" id="rpName" maxlength="24" autocomplete="off" placeholder="' + esc(t("rpNamePh")) + '">') +
        rpField(t("rpBrand"), t("rpOpt"), '<input class="rp-in" id="rpBrand" maxlength="12" autocomplete="off" placeholder="' + esc(t("rpBrandPh")) + '">') +
        '<div class="rp-field"><span class="rp-lab">' + esc(t("rpForms")) + '</span>' +
          '<span class="rp-chips">' +
            '<button class="chip' + (ui.rfmt.bag ? " on" : "") + '" type="button" data-rfmt="bag" aria-pressed="' + (!!ui.rfmt.bag) + '">' + esc(t("fmtBag")) + '</button>' +
            '<button class="chip' + (ui.rfmt.cup ? " on" : "") + '" type="button" data-rfmt="cup" aria-pressed="' + (!!ui.rfmt.cup) + '">' + esc(t("fmtCup")) + '</button>' +
          '</span></div>' +
        '<div class="rp-field"><span class="rp-lab">' + esc(t("rpCat")) + '</span>' +
          '<select class="rp-in rp-sel" id="rpCat">' + catOptionsHTML(ui.rcat) + '</select></div>' +
        rpField(t("rpDate"), t("rpOpt"), '<input class="rp-in" id="rpDate" type="date" min="1963-09-01" max="' + maxD + '">') +
        rpField(t("rpDesc"), t("rpOpt"), '<input class="rp-in" id="rpDesc" maxlength="80" autocomplete="off" placeholder="' + esc(t("rpDescPh")) + '">') +
        rpField(t("rpImg"), t("rpOpt"), '<input class="rp-in" id="rpImg" inputmode="url" autocomplete="off" spellcheck="false" placeholder="https://">') +
        '<p class="rp-note">' + esc(t("rpNote")) + '</p>' +
      '</div>' +
      '<button class="submit" type="button" id="rpSubmit">' + esc(t("rpSubmit")) + '</button>' +
      '<p class="rp-foot">' + esc(t("rpFoot")) + '</p>' +
    '</div>' +
    '<input type="file" id="rpPhotoFile" accept="image/*" hidden>';
}
function paintReportPhoto() {
  const box = $("#rpPhotoBox", el.reportInner);
  if (box) box.innerHTML = rpPhotoInner();
}
function toggleReportMore() {
  const ids = ["rpMemo", "rpName", "rpBrand", "rpCat", "rpDate", "rpDesc", "rpImg"];
  const snap = {};
  ids.forEach(id => {
    const n = $("#" + id, el.reportInner);
    if (n) snap[id] = String(n.value || "");
  });
  ui.rmore = !ui.rmore;
  renderReport();
  ids.forEach(id => {
    const n = $("#" + id, el.reportInner);
    if (n && snap[id] !== undefined) n.value = snap[id];
  });
}
function rpVal(sel) {
  const n = $(sel, el.reportInner);
  return n ? String(n.value || "").trim() : "";
}
function submitReport() {
  const memo = rpVal("#rpMemo").slice(0, 120);
  const nameIn = rpVal("#rpName");
  const brand = rpVal("#rpBrand");
  const img = rpVal("#rpImg");
  if (img && !/^https?:\/\//i.test(img)) { toast(t("rpBadImg")); return; }
  if (!ui.rphoto && !memo && !nameIn) { toast(t("rpNeed2")); return; }
  const fmts = ["bag", "cup"].filter(f => ui.rfmt[f]);
  if (!fmts.length) { toast(t("rpNeedFmt")); return; }
  const cat = rpVal("#rpCat");
  const rec = cleanReport({
    id: "r" + Date.now().toString(36),
    name: nameIn || memo || t("rpPhotoOnlyName"),
    brand: brand,
    formats: fmts,
    cat: cat,
    releasedAt: rpVal("#rpDate"),
    desc: rpVal("#rpDesc") || (memo ? memo.slice(0, 80) : ""),
    memo: memo,
    photoData: ui.rphoto,
    posterUrl: img,
    at: Date.now()
  });
  if (!rec) { toast(t("rpNeed2")); return; }
  if (cloudLive()) { cloudSubmitReport(rec); return; }
  store.pending.push(rec);
  save();
  renderAdminBadge();
  closeReport();
  toast(t("rpDone"));
}

/* ---------- 사진: 파일 -> 리사이즈된 dataURL ----------
   요청받은 사진은 브라우저에서 긴 변 900px, JPEG 품질 0.72로 줄여
   data URL 하나로 저장한다 (DB에는 text, 로컬에는 localStorage). */
const PHOTO_MAX = 900;
const PHOTO_LIMIT = 1400 * 1024;
function shrinkImage(img) {
  try {
    let w = Math.round(Number(img.naturalWidth || img.width) || 0);
    let h = Math.round(Number(img.naturalHeight || img.height) || 0);
    if (!w || !h) return "";
    const sc = Math.min(1, PHOTO_MAX / Math.max(w, h));
    w = Math.max(1, Math.round(w * sc));
    h = Math.max(1, Math.round(h * sc));
    const cv = document.createElement("canvas");
    cv.width = w;
    cv.height = h;
    const ctx = cv.getContext && cv.getContext("2d");
    if (!ctx) return "";
    ctx.drawImage(img, 0, 0, w, h);
    const out = String(cv.toDataURL("image/jpeg", 0.72) || "");
    return out.indexOf("data:image/jpeg") === 0 ? out : "";
  } catch (e) { return ""; }
}
function readPhoto(file, done) {
  const cb = typeof done === "function" ? done : function () {};
  if (!file || !/^image\//i.test(String(file.type || ""))) { cb(""); return; }
  if (typeof FileReader !== "function" || typeof Image !== "function") { cb(""); return; }
  const fr = new FileReader();
  fr.onload = () => {
    const raw = String(fr.result || "");
    if (!raw) { cb(""); return; }
    const img = new Image();
    img.onload = () => {
      const out = shrinkImage(img);
      cb(out && out.length <= PHOTO_LIMIT ? out : "");
    };
    img.onerror = () => cb("");
    img.src = raw;
  };
  fr.onerror = () => cb("");
  fr.readAsDataURL(file);
}

/* ---------- 관리자 검수 시트 ----------
   로컬 미리보기: PIN 0000 (체험용, 예전과 같음)
   실제 배포(CLOUD.on): PIN 없음. admin_users에 등록된 계정으로 로그인해야만
   버튼·탭·검수 화면이 열린다. */
const ADMIN_PIN = "0000";
function openAdmin() {
  if (adminGated()) { toast(t("adNoAdmin")); return; }
  ui.adEdit = null;
  ui.adTab = "queue";
  if (CLOUD.on) ui.adFbLoaded = false;
  renderAdminShell();
  el.adminSheet.classList.add("open");
  el.adminSheet.setAttribute("aria-hidden", "false");
  syncScrollLock();
  el.adminInner.scrollTop = 0;
}
function closeAdmin() {
  ui.adEdit = null;
  el.adminSheet.classList.remove("open");
  el.adminSheet.setAttribute("aria-hidden", "true");
  syncScrollLock();
}
function renderAdminShell() {
  if (!el.adminInner) return;
  if (CLOUD.on) { renderAdminCloud(); return; }
  if (store.adminOk) renderAdmin();
  else renderAdminPin();
}
function adminHead(sub) {
  return '<div class="rp-head">' +
    '<button class="d-close" type="button" data-aclose aria-label="' + esc(t("close")) + '">' + XICON + '</button>' +
    '<h2 id="adTitle">' + esc(t("adTitle")) + '</h2>' +
    '<p>' + esc(sub) + '</p>' +
  '</div>';
}
function renderAdminPin() {
  el.adminInner.innerHTML = adminHead(t("adPinSub")) +
    '<div class="rp-body">' +
      '<label class="rp-field"><span class="rp-lab">' + esc(t("adPin")) + '</span>' +
        '<input class="rp-in rp-pin" id="adPin" inputmode="numeric" maxlength="4" autocomplete="off" placeholder="••••"></label>' +
      '<p class="rp-hint">' + esc(t("adPinHint")) + '</p>' +
      '<button class="submit" type="button" id="adPinGo">' + esc(t("adPinGo")) + '</button>' +
      '<label class="rp-check"><input type="checkbox" id="adSkip"' + (store.adminSkip ? " checked" : "") + '>' +
        '<span>' + esc(t("adSkip")) + '</span></label>' +
      '<p class="rp-foot">' + esc(t("adPinFoot")) + '</p>' +
    '</div>';
}
function adminTryPin() {
  /* 배포 모드에서는 PIN 자체를 쓰지 않는다 */
  if (CLOUD.on) return;
  const inp = $("#adPin", el.adminInner);
  const v = inp ? String(inp.value || "").trim() : "";
  if (v === ADMIN_PIN) {
    store.adminOk = true;
    save();
    renderAdmin();
    toast(t("adPinOk"));
  } else {
    toast(t("adPinWrong"));
    if (inp && inp.focus) { inp.value = ""; inp.focus(); }
  }
}
function adTabsHTML() {
  const n = pendingCount();
  const fb = (store.feedback || []).length;
  const mk = (id, label) => '<button class="ad-tab' + (ui.adTab === id ? " on" : "") + '" type="button" role="tab" data-adtab="' + id +
    '" aria-selected="' + (ui.adTab === id ? "true" : "false") + '">' + esc(label) + '</button>';
  return '<div class="ad-tabs" role="tablist">' +
    mk("queue", t("adTabQueue").replace("{n}", String(n))) +
    mk("dex", t("adTabDex")) +
    mk("fb", ui.adFbLoaded ? t("adTabFb").replace("{n}", String(fb)) : t("adTabFb").replace("{n}", "").trim()) +
  '</div>';
}
function adQueueHTML() {
  const list = store.pending;
  if (!list.length) return '<div class="ad-empty">' + EMPTY + '<p>' + esc(t("adEmpty")) + '</p></div>';
  return list.slice().sort((a, b) => b.at - a.at).map(r => {
    const fm = r.formats.map(f => f === "cup" ? t("fmtCup") : t("fmtBag")).join(" · ");
    const photo = r.photoData || (/^https?:\/\//i.test(r.posterUrl) ? r.posterUrl : "");
    return '<div class="ad-card" data-rcard="' + esc(r.id) + '">' +
      '<div class="ad-card-top"><span class="ad-name">' + esc(r.name) + '</span>' +
        (r.brand ? '<span class="ad-brand">' + esc(r.brand) + '</span>' : '') + '</div>' +
      '<div class="ad-meta">' + esc(fm) + '<i>·</i>' + esc(t(CAT[r.cat] || "catSoup")) +
        (r.releasedAt ? '<i>·</i>' + esc(t("releasedOn").replace("{d}", fmtReleased(r.releasedAt))) : '') + '</div>' +
      (r.memo && r.memo !== r.name ? '<p class="ad-memo">“' + esc(r.memo) + '”</p>' : '') +
      (r.desc && r.desc !== r.memo ? '<p class="ad-desc">' + esc(r.desc) + '</p>' : '') +
      (photo ? '<div class="ad-img"><img src="' + esc(photo) + '" alt="" loading="lazy" referrerpolicy="no-referrer" onerror="this.parentNode.style.display=\'none\'"></div>' : '') +
      '<div class="ad-btns">' +
        '<button class="btn btn-light" type="button" data-adedit="' + esc(r.id) + '">' + esc(t("adEdit")) + '</button>' +
        '<button class="btn btn-ghost" type="button" data-approve="' + esc(r.id) + '">' + esc(t("adApproveNow")) + '</button>' +
        '<button class="btn btn-ghost" type="button" data-reject="' + esc(r.id) + '">' + esc(t("adReject")) + '</button>' +
      '</div></div>';
  }).join("");
}
function adDexListHTML() {
  const q = ui.adSearch.trim().toLowerCase();
  let list = RAMEN.slice();
  if (q) {
    list = list.filter(it => {
      const hay = [it.name.ko, it.name.en, it.brand.ko, it.brand.en, it.name[store.lang] || "", it.brand[store.lang] || ""]
        .join(" ").toLowerCase();
      return hay.indexOf(q) >= 0;
    });
  }
  list = list.slice(0, 200);
  if (!list.length) return '<p class="ad-desc">' + esc(t("adDexEmpty")) + '</p>';
  return list.map(it => '<button class="ad-item" type="button" data-aditem="' + esc(it.id) + '">' +
    '<span class="ad-item-poster' + (it.posterUrl ? " has" : "") + '">' +
      (it.posterUrl ? '<img src="' + esc(it.posterUrl) + '" alt="" loading="lazy" referrerpolicy="no-referrer" onerror="this.style.display=\'none\'">' : '') +
    '</span>' +
    '<span class="ad-item-txt"><b>' + esc(nm(it.name)) + '</b>' +
      '<i>' + esc(it.brand.ko || "—") + ' · ' + esc(t(CAT[it.cat] || "catSoup")) + '</i></span>' +
    '<span class="ad-item-go' + (it.posterUrl ? "" : " warn") + '">' + esc(it.posterUrl ? t("adEdit") : t("adNoPoster")) + '</span>' +
  '</button>').join("");
}
function adDexHTML() {
  return '<label class="rp-field"><span class="rp-lab">' + esc(t("adDexSearch")) + '</span>' +
    '<input class="rp-in" id="adSearch" type="search" autocomplete="off" placeholder="' + esc(t("adDexSearch")) + '" value="' + esc(ui.adSearch) + '"></label>' +
    '<div class="ad-list" id="adDexList">' + adDexListHTML() + '</div>';
}
function adFbHTML() {
  if (CLOUD.on && ui.adFbErr) return '<p class="rp-hint">' + esc(t("adFbFail")) + '</p>';
  if (CLOUD.on && !ui.adFbLoaded) return '<p class="rp-hint">' + esc(t("adFbLoad")) + '</p>';
  const list = store.feedback || [];
  if (!list.length) return '<div class="ad-empty">' + EMPTY + '<p>' + esc(t("adFbEmpty")) + '</p></div>';
  return list.map(f => '<div class="ad-fb">' +
    '<div class="ad-fb-top"><b>' + esc(f.name || t("adFbAnon")) + '</b>' +
      (f.contact && f.contact !== f.name ? '<span class="ad-brand">' + esc(f.contact) + '</span>' : '') +
      (f.at ? '<i>' + esc(String(new Date(f.at).toISOString()).slice(0, 10)) + '</i>' : '') + '</div>' +
    '<p class="ad-fb-body">' + esc(f.body) + '</p></div>').join("");
}
let adFbBusy = false;
function ensureFeedback() {
  if (!CLOUD.on) { ui.adFbLoaded = true; ui.adFbErr = false; return; }
  if (adFbBusy) return;
  adFbBusy = true;
  loadFeedbackCloud().then(() => { adFbBusy = false; }, () => { adFbBusy = false; });
}
function renderAdmin() {
  if (!el.adminInner) return;
  if (adminGated()) { el.adminInner.innerHTML = adminHead(t("adTitle")) + '<div class="rp-body"><p class="rp-hint">' + esc(t("adNoAdmin")) + '</p></div>'; return; }
  if (ui.adEdit) { el.adminInner.innerHTML = adminEditorHTML(); return; }
  const sub = ui.adTab === "dex" ? t("adEditorItemSub")
    : ui.adTab === "fb" ? t("adFbSub")
    : t("adListSub").replace("{n}", String(pendingCount()));
  el.adminInner.innerHTML = adminHead(sub) +
    '<div class="rp-body ad-body">' +
      adTabsHTML() +
      (ui.adTab === "dex" ? adDexHTML() : ui.adTab === "fb" ? adFbHTML() : adQueueHTML()) +
      (ui.adTab === "fb" ? '' : '<p class="rp-foot">' + esc(t("adFoot")) + '</p>') +
    '</div>';
  if (ui.adTab === "fb" && !ui.adFbLoaded && CLOUD.on) ensureFeedback();
}
function adminEditorSource() {
  const ed = ui.adEdit;
  if (!ed) return null;
  if (ed.kind === "item") {
    const it = find(ed.id);
    return it ? {kind: "item", item: it} : null;
  }
  const rep = store.pending.filter(r => r.id === ed.id)[0];
  return rep ? {kind: "pending", rep: rep} : null;
}
function adPosterInner(url) {
  if (!url) return '<span class="ad-poster-ph">' + esc(t("adNoPoster")) + '</span>';
  return '<img src="' + esc(url) + '" alt="" loading="lazy" referrerpolicy="no-referrer" onerror="this.parentNode.innerHTML=\'<span class=&quot;ad-poster-ph&quot;>' + esc(t("adNoPoster")) + '</span>\'">';
}
function repPhotoHTML(rep) {
  const photo = rep.photoData || (/^https?:\/\//i.test(rep.posterUrl) ? rep.posterUrl : "");
  return '<div class="ad-rep">' +
    '<span class="rp-lab">' + esc(t("adRepPhoto")) + '</span>' +
    (photo
      ? '<div class="ad-rep-photo"><img src="' + esc(photo) + '" alt="" loading="lazy" referrerpolicy="no-referrer"></div>' +
        '<button class="btn btn-ghost" type="button" data-aduseposter>' + esc(t("adUsePhoto")) + '</button>'
      : '<p class="rp-hint">' + esc(t("adNoRepPhoto")) + '</p>') +
    (rep.memo ? '<p class="ad-memo">“' + esc(rep.memo) + '”</p>' : '') +
  '</div>';
}
function adAxRow(ax, v) {
  const n = Math.max(0, Math.min(5, Number(v) || 0));
  return '<div class="ad-ax"><span class="ad-ax-n">' + esc(axName(ax)) + '</span>' +
    '<input class="ad-range" type="range" min="0" max="5" step="1" id="adAx-' + ax.k + '" data-adax="' + ax.k + '" value="' + n + '">' +
    '<b id="adAxv-' + ax.k + '">' + n + '</b></div>';
}
function adFieldVal(sel, dflt) {
  const n = $(sel, el.adminInner);
  if (!n) return dflt === undefined ? "" : String(dflt);
  const v = (n.value === undefined || n.value === null || n.value === "") ? (n.getAttribute("value") || "") : n.value;
  return String(v);
}
function adminEditorHTML() {
  const src = adminEditorSource();
  if (!src) {
    ui.adEdit = null;
    return adminHead(t("adTitle")) + '<div class="rp-body"><p class="rp-hint">' + esc(t("adNoEdit")) + '</p></div>';
  }
  const it = src.kind === "item" ? src.item : null;
  const rep = src.kind === "pending" ? src.rep : null;
  const cat = it ? it.cat : rep.cat;
  const nameKo = it ? it.name.ko : rep.name;
  const nameEn = it ? (it.name.en === it.name.ko ? "" : it.name.en) : "";
  const brandKo = it ? it.brand.ko : rep.brand;
  const brandEn = it ? (it.brand.en === it.brand.ko ? "" : it.brand.en) : "";
  const descKo = it ? it.desc.ko : rep.desc;
  const descEn = it ? (it.desc.en === it.desc.ko ? "" : it.desc.en) : "";
  const taste = it ? it.taste : (DEFAULT_TASTE[cat] || DEFAULT_TASTE.soup);
  const rawPoster = it ? it.posterUrl : (ui.adPhoto || rep.photoData || rep.posterUrl || "");
  const poster = ui.adPhoto || rawPoster;
  const pUrl = /^data:/i.test(String(poster)) ? "" : poster;
  const price = (it && it.price) ? it.price : {};
  const released = (it ? it.releasedAt : rep.releasedAt) || "";
  return adminHead(t(it ? "adEditorItemTitle" : "adEditorTitle")) +
    '<div class="rp-body ad-ed">' +
      '<button class="ad-back" type="button" data-adback>' + esc(t("adBack")) + '</button>' +
      (rep ? repPhotoHTML(rep) : '') +
      '<p class="rp-hint">' + esc(t(it ? "adEditorItemSub" : "adEditorSub")) + '</p>' +
      '<div class="rp-field"><span class="rp-lab">' + esc(t("adNameKo")) + '</span>' +
        '<input class="rp-in" id="adNameKo" maxlength="24" autocomplete="off" value="' + esc(nameKo) + '"></div>' +
      '<div class="rp-field"><span class="rp-lab">' + esc(t("adNameEn")) + '</span>' +
        '<input class="rp-in" id="adNameEn" maxlength="60" autocomplete="off" value="' + esc(nameEn) + '"></div>' +
      '<div class="rp-field"><span class="rp-lab">' + esc(t("adBrandKo")) + '</span>' +
        '<input class="rp-in" id="adBrandKo" maxlength="12" autocomplete="off" value="' + esc(brandKo) + '"></div>' +
      '<div class="rp-field"><span class="rp-lab">' + esc(t("adBrandEn")) + '</span>' +
        '<input class="rp-in" id="adBrandEn" maxlength="30" autocomplete="off" value="' + esc(brandEn) + '"></div>' +
      '<div class="rp-field"><span class="rp-lab">' + esc(t("rpForms")) + '</span>' +
        '<span class="rp-chips">' +
          '<button class="chip' + (ui.adFmt.bag ? " on" : "") + '" type="button" data-adfmt="bag" aria-pressed="' + (!!ui.adFmt.bag) + '">' + esc(t("fmtBag")) + '</button>' +
          '<button class="chip' + (ui.adFmt.cup ? " on" : "") + '" type="button" data-adfmt="cup" aria-pressed="' + (!!ui.adFmt.cup) + '">' + esc(t("fmtCup")) + '</button>' +
        '</span></div>' +
      '<div class="rp-field"><span class="rp-lab">' + esc(t("adCatLbl")) + '</span>' +
        '<select class="rp-in rp-sel" id="adCat">' + catOptionsHTML(cat) + '</select></div>' +
      '<div class="rp-field"><span class="rp-lab">' + esc(t("adDateLbl")) + '<i class="rp-opt">' + esc(t("rpOpt")) + '</i></span>' +
        '<input class="rp-in" id="adDate" type="date" min="1963-09-01" max="' + todayISO() + '" value="' + esc(released) + '"></div>' +
      '<div class="rp-field"><span class="rp-lab">' + esc(t("adDescKo")) + '</span>' +
        '<input class="rp-in" id="adDescKo" maxlength="200" autocomplete="off" value="' + esc(descKo) + '"></div>' +
      '<div class="rp-field"><span class="rp-lab">' + esc(t("adDescEn")) + '</span>' +
        '<input class="rp-in" id="adDescEn" maxlength="200" autocomplete="off" value="' + esc(descEn) + '"></div>' +
      '<div class="rp-field"><span class="rp-lab">' + esc(t("adPosterLbl")) + '</span>' +
        '<div class="ad-poster" id="adPosterBox">' + adPosterInner(poster) + '</div>' +
        '<span class="rp-chips ad-poster-btns">' +
          '<button class="btn btn-ghost" type="button" data-adposter>' + esc(t("adPosterFile")) + '</button>' +
        '</span></div>' +
      '<div class="rp-field"><span class="rp-lab">' + esc(t("adPosterUrlLbl")) + '</span>' +
        '<input class="rp-in" id="adPosterUrl" inputmode="url" autocomplete="off" spellcheck="false" placeholder="' + esc(t("adPosterUrlPh")) + '" value="' + esc(pUrl) + '"></div>' +
      '<div class="ad-prices">' +
        '<div class="rp-field"><span class="rp-lab">' + esc(t("adPriceBag")) + '</span>' +
          '<input class="rp-in" id="adPriceBag" type="number" min="0" max="20000" step="10" inputmode="numeric" placeholder="' + esc(t("adPricePh")) + '" value="' + esc(price.bag || "") + '"></div>' +
        '<div class="rp-field"><span class="rp-lab">' + esc(t("adPriceCup")) + '</span>' +
          '<input class="rp-in" id="adPriceCup" type="number" min="0" max="20000" step="10" inputmode="numeric" placeholder="' + esc(t("adPricePh")) + '" value="' + esc(price.cup || "") + '"></div>' +
      '</div>' +
      '<div class="rp-field"><span class="rp-lab">' + esc(t("adTasteLbl")) + '</span>' +
        AXES.map(ax => adAxRow(ax, taste[ax.k])).join("") + '</div>' +
      '<button class="submit" type="button" id="' + (it ? "adSave" : "adApprove") + '">' +
        esc(t(it ? "adSaveItem" : "adSaveApprove")) + '</button>' +
      '<button class="btn btn-ghost ad-cancel" type="button" data-adback>' + esc(t("adCancel")) + '</button>' +
      '<input type="file" id="adPhotoFile" accept="image/*" hidden>' +
    '</div>';
}
function openAdminEditor(kind, id) {
  if (adminGated()) { toast(t("adNoAdmin")); return; }
  if (kind === "item") {
    const it = find(id);
    if (!it) return;
    ui.adFmt = {bag: it.formats.indexOf("bag") >= 0, cup: it.formats.indexOf("cup") >= 0};
    ui.adPhoto = /^data:image\//i.test(it.posterUrl || "") ? it.posterUrl : "";
  } else {
    const rep = store.pending.filter(r => r.id === id)[0];
    if (!rep) return;
    ui.adFmt = {bag: rep.formats.indexOf("bag") >= 0, cup: rep.formats.indexOf("cup") >= 0};
    ui.adPhoto = "";
  }
  ui.adEdit = {kind: kind, id: id};
  renderAdmin();
  if (el.adminInner) el.adminInner.scrollTop = 0;
}
function collectAdminPatch() {
  const src = adminEditorSource();
  const it = src && src.kind === "item" ? src.item : null;
  const rep = src && src.kind === "pending" ? src.rep : null;
  const taste = {};
  AXES.forEach(ax => {
    const raw = Number(adFieldVal("#adAx-" + ax.k, "3"));
    taste[ax.k] = Math.max(0, Math.min(5, Math.round(isFinite(raw) ? raw : 3)));
  });
  const fmts = ["bag", "cup"].filter(f => ui.adFmt[f]);
  const price = {};
  const pb = Math.round(Number(adFieldVal("#adPriceBag", "0")));
  const pc = Math.round(Number(adFieldVal("#adPriceCup", "0")));
  if (isFinite(pb) && pb > 0) price.bag = Math.min(20000, pb);
  if (isFinite(pc) && pc > 0) price.cup = Math.min(20000, pc);
  const fallback = it ? it.posterUrl : (rep ? (rep.photoData || rep.posterUrl || "") : "");
  const poster = ui.adPhoto || adFieldVal("#adPosterUrl", "").trim() || fallback || "";
  return {
    name_ko: adFieldVal("#adNameKo", "").trim().slice(0, 24),
    name_en: adFieldVal("#adNameEn", "").trim().slice(0, 60),
    brand_ko: adFieldVal("#adBrandKo", "").trim().slice(0, 12),
    brand_en: adFieldVal("#adBrandEn", "").trim().slice(0, 30),
    cat: adFieldVal("#adCat", "soup"),
    formats: fmts.length ? fmts : ["bag"],
    released_at: adFieldVal("#adDate", "").trim().slice(0, 10),
    desc_ko: adFieldVal("#adDescKo", "").trim().slice(0, 200),
    desc_en: adFieldVal("#adDescEn", "").trim().slice(0, 200),
    poster_url: poster,
    price: price,
    taste: taste
  };
}
function adminSaveApprove() {
  if (adminGated()) { toast(t("adNoAdmin")); return; }
  const src = adminEditorSource();
  if (!src || src.kind !== "pending") return;
  const patch = collectAdminPatch();
  if (!patch.name_ko) { toast(t("adNeedName")); return; }
  approveReport(src.rep.id, patch);
}
function adminSaveItem() {
  if (adminGated()) { toast(t("adNoAdmin")); return; }
  const src = adminEditorSource();
  if (!src || src.kind !== "item") return;
  const patch = collectAdminPatch();
  if (!patch.name_ko) { toast(t("adNeedName")); return; }
  saveItemEdit(src.item.id, patch);
}
function saveItemEdit(id, patch) {
  const it = find(id);
  if (!it) return;
  if (cloudLive()) {
    cloudSaveItem(id, patch).then(ok => {
      if (!ok) return;
      ui.adEdit = null;
      ui.adTab = "dex";
      renderAdmin();
      toast(t("adSavedItem").replace("{name}", nm(it.name)));
    });
    return;
  }
  applyItemPatch(it, patch);
  store.itemEdits[id] = patch;
  save();
  ui.adEdit = null;
  ui.adTab = "dex";
  refreshAfterApproval();
  renderAdmin();
  toast(t("adSavedItem").replace("{name}", nm(it.name)));
}
function refreshAfterApproval() {
  if (!ui.heroId) pickHero();
  renderHero();
  renderList();
  renderRank();
  renderPrice();
  renderTop5();
  renderOlympics();
  if (el.t5Picker && !el.t5Picker.hidden) renderTop5Picker();
  renderAdminBadge();
  if (el.adminSheet && el.adminSheet.classList.contains("open")) renderAdmin();
}
function approveReport(id, patch) {
  if (adminGated()) { toast(t("adNoAdmin")); return; }
  if (cloudLive()) { cloudApprove(id, patch); return; }
  const i = store.pending.findIndex(r => r.id === id);
  if (i < 0) return;
  const r = store.pending[i];
  if (find(r.id)) { store.pending.splice(i, 1); save(); renderAdminBadge(); renderAdmin(); return; }
  const item = reportToItem(r, patch);
  RAMEN.push(item);
  if (patch) store.itemEdits[r.id] = patch;
  store.approved.push(r);
  store.pending.splice(i, 1);
  ui.adEdit = null;
  ui.adTab = "queue";
  save();
  refreshAfterApproval();
  renderAdmin();
  toast(t("adApproved").replace("{name}", (patch && patch.name_ko) ? patch.name_ko : r.name).replace("{n}", String(RAMEN.length)));
}
function rejectReport(id) {
  if (adminGated()) { toast(t("adNoAdmin")); return; }
  if (cloudLive()) { cloudReject(id); return; }
  const i = store.pending.findIndex(r => r.id === id);
  if (i < 0) return;
  const r = store.pending[i];
  store.rejected.push({id: r.id, name: r.name, at: Date.now()});
  store.pending.splice(i, 1);
  ui.adEdit = null;
  save();
  renderAdminBadge();
  renderAdmin();
  toast(t("adRejected").replace("{name}", r.name));
}

/* ---------- 개발자에게 한마디 ---------- */
function openFb() {
  ui.fbSent = false;
  renderFb();
  el.fbSheet.classList.add("open");
  el.fbSheet.setAttribute("aria-hidden", "false");
  syncScrollLock();
  el.fbInner.scrollTop = 0;
  const n = $("#fbBody", el.fbInner);
  if (n && n.focus) n.focus({preventScroll: true});
}
function closeFb() {
  if (!el.fbSheet) return;
  el.fbSheet.classList.remove("open");
  el.fbSheet.setAttribute("aria-hidden", "true");
  syncScrollLock();
}
function renderFb() {
  if (!el.fbInner) return;
  const head = '<div class="rp-head">' +
    '<button class="d-close" type="button" data-fbclose aria-label="' + esc(t("close")) + '">' + XICON + '</button>' +
    '<h2 id="fbTitle">' + esc(t("fbTitle")) + '</h2>' +
    '<p>' + esc(t("fbSub")) + '</p>' +
  '</div>';
  if (ui.fbSent) {
    el.fbInner.innerHTML = head +
      '<div class="rp-body"><div class="fb-done">' + EMPTY + '<p>' + esc(t("fbDone")) + '</p></div>' +
      '<button class="submit" type="button" data-fbclose>' + esc(t("close")) + '</button>' +
      '<p class="rp-foot">' + esc(t("fbFoot")) + '</p></div>';
    return;
  }
  el.fbInner.innerHTML = head +
    '<div class="rp-body">' +
      rpField(t("fbContact"), t("rpOpt"), '<input class="rp-in" id="fbContact" maxlength="80" autocomplete="off" placeholder="' + esc(t("fbContactPh")) + '">') +
      '<label class="rp-field"><span class="rp-lab">' + esc(t("fbBody")) + '</span>' +
        '<textarea class="rp-in rp-area" id="fbBody" rows="3" maxlength="1000" placeholder="' + esc(t("fbBodyPh")) + '"></textarea></label>' +
      '<button class="submit" type="button" id="fbSubmit">' + esc(t("fbSubmit")) + '</button>' +
      '<p class="rp-foot">' + esc(t("fbFoot")) + '</p>' +
    '</div>';
}
function submitFeedback() {
  const bodyEl = $("#fbBody", el.fbInner);
  const contactEl = $("#fbContact", el.fbInner);
  const body = String(bodyEl ? bodyEl.value : "").trim().slice(0, 1000);
  const contact = String(contactEl ? contactEl.value : "").trim().slice(0, 80);
  if (!body) { toast(t("fbNeed")); return; }
  const rec = {id: "f" + Date.now().toString(36), name: contact, contact: contact, body: body, at: Date.now()};
  if (cloudLive()) {
    cloudSubmitFeedback(rec).then(ok => {
      if (!ok) return;
      ui.fbSent = true;
      renderFb();
    });
    return;
  }
  addLocalFeedback(rec);
  ui.fbSent = true;
  renderFb();
}

/* ---------- render: static chrome ---------- */
const el = {};
function cache() {
  el.appTitle = $("#app-title"); el.appTag = $("#appTag");
  el.tabs = $("#tabs"); el.chips = $("#chips"); el.grid = $("#grid");
  el.q = $("#q"); el.qClear = $("#qClear"); el.sugg = $("#sugg");
  el.hist = $("#searchHist"); el.histRow = $("#searchHistRow");
  el.histLbl = $("#searchHistLbl"); el.histClear = $("#searchHistClear");
  el.metaLeft = $("#metaLeft"); el.metaRight = $("#metaRight"); el.filterReset = $("#filterReset");
  el.brandChips = $("#brandChips"); el.brandLbl = $("#brandLbl"); el.collect = $("#collect");
  el.fmtChips = $("#fmtChips"); el.fmtLbl = $("#fmtLbl");
  el.priceBandChips = $("#priceBandChips"); el.pbandLbl = $("#pbandLbl");
  el.recent = $("#recent"); el.recentRow = $("#recentRow"); el.recentLbl = $("#recentLbl"); el.recentClear = $("#recentClear");
  el.sortSel = $("#sortSel"); el.sortLbl = $("#sortLbl");
  el.heroName = $("#heroName"); el.heroLine = $("#heroLine");
  el.heroMeta = $("#heroMeta"); el.heroArt = $("#heroArt");
  el.heroKicker = $("#heroKicker"); el.heroView = $("#heroView"); el.heroShuffle = $("#heroShuffle");
  el.picker = $("#picker"); el.pkResult = $("#pkResult");
  el.visionTitle = $("#visionTitle"); el.visionBody = $("#visionBody");
  el.steps = $("#steps"); el.foot = $("#footNote"); el.footSub = $("#footSub");
  el.rankTitle = $("#rankTitle"); el.rankSub = $("#rankSub"); el.rankList = $("#rankList");
  el.rankNote = $("#rankNote"); el.segRank = $("#segRank"); el.colNo = $("#colNo");
  el.rankChips = $("#rankChips"); el.rankWrap = $("#rankWrap");
  el.colRamen = $("#colRamen"); el.colScore = $("#colScore"); el.colDelta = $("#colDelta");
  el.priceTitle = $("#priceTitle"); el.priceSub = $("#priceSub"); el.priceList = $("#priceList");
  el.priceNotice = $("#priceNotice"); el.priceNote = $("#priceNote"); el.segPrice = $("#segPrice");
  el.tabDex = $("#tabDex"); el.tabRank = $("#tabRank"); el.tabPrice = $("#tabPrice"); el.tabTop5 = $("#tabTop5"); el.tabPetition = $("#tabPetition");
  el.tabOlympics = $("#tabOlympics");
  el.viewDex = $("#view-dex"); el.viewRank = $("#view-rank"); el.viewPrice = $("#view-price"); el.viewTop5 = $("#view-top5");
  el.viewPetition = $("#view-petition"); el.viewOlympics = $("#view-olympics");
  el.olyTitle = $("#olyTitle"); el.olySub = $("#olySub"); el.olyNote = $("#olyNote");
  el.olyCatLbl = $("#olyCatLbl"); el.olySizeLbl = $("#olySizeLbl");
  el.olyHome = $("#olyHome"); el.olyPlay = $("#olyPlay"); el.olyWin = $("#olyWin");
  el.olyCats = $("#olyCats"); el.olySizes = $("#olySizes"); el.olyHint = $("#olyHint");
  el.olyStart = $("#olyStart"); el.olyHist = $("#olyHist");
  el.petTitle = $("#petTitle"); el.petSub = $("#petSub"); el.petList = $("#petList"); el.revArch = $("#revArch"); el.t5ShareRow = $("#t5ShareRow");
  el.petSum = $("#petSum"); el.petBack = $("#petBack"); el.petNote = $("#petNote");
  el.t5Badge = $("#t5Badge"); el.t5List = $("#t5List"); el.t5Legend = $("#t5Legend"); el.t5Sum = $("#t5Sum");
  el.t5Picker = $("#t5Picker"); el.t5PickerList = $("#t5PickerList"); el.t5q = $("#t5q"); el.t5PickClose = $("#t5PickClose");
  el.t5Title = $("#t5Title"); el.t5Sub = $("#t5Sub"); el.t5Add = $("#t5Add"); el.t5Save = $("#t5Save");
  el.t5Clear = $("#t5Clear"); el.t5PickTitle = $("#t5PickTitle"); el.t5Note = $("#t5Note");
  el.sheet = $("#sheet"); el.sheetInner = $("#sheetInner"); el.toast = $("#toast");
  el.reportSheet = $("#reportSheet"); el.reportInner = $("#reportInner");
  el.adminSheet = $("#adminSheet"); el.adminInner = $("#adminInner");
  el.fbSheet = $("#fbSheet"); el.fbInner = $("#fbInner"); el.fbOpen = $("#fbOpen");
  el.addReport = $("#addReport"); el.addReportTxt = $("#addReportTxt");
  el.openAdmin = $("#openAdmin"); el.adminTxt = $("#adminTxt"); el.adminBadge = $("#adminBadge");
  el.langWrap = $("#langWrap"); el.langCur = $("#langCur"); el.langMenu = $("#langMenu");
  el.langCurFlag = $("#langCurFlag"); el.langCurCode = $("#langCurCode");
  el.ctryChips = $("#ctryChips"); el.ctryHead = $("#ctryHead"); el.t5Ctry = $("#t5Ctry");
}
function renderLangUI() {
  const m = langOf(store.lang);
  if (el.langCurFlag) el.langCurFlag.textContent = m.flag;
  if (el.langCurCode) el.langCurCode.textContent = m.short;
  if (el.langCur) {
    el.langCur.setAttribute("aria-label", t("langLbl") + " · " + m.label);
    el.langCur.setAttribute("aria-expanded", ui.langOpen ? "true" : "false");
  }
  if (el.langMenu) {
    el.langMenu.hidden = !ui.langOpen;
    $$("[data-lang]", el.langMenu).forEach(b => {
      const on = b.dataset.lang === store.lang;
      b.classList.toggle("on", on);
      b.setAttribute("aria-selected", on ? "true" : "false");
    });
  }
  if (el.langWrap) el.langWrap.classList.toggle("open", !!ui.langOpen);
}
function renderChrome() {
  document.documentElement.lang = store.lang;
  document.title = t("appTitle") + " · Ramen Dex";
  el.appTitle.textContent = t("appTitle");
  el.appTag.textContent = t("appTag");
  el.q.setAttribute("placeholder", t("searchPh"));
  el.q.setAttribute("aria-label", t("searchPh"));
  el.qClear.setAttribute("aria-label", t("clear"));
  el.heroKicker.textContent = t("kicker");
  el.heroView.textContent = t("heroView");
  el.heroShuffle.textContent = t("heroShuffle");
  renderPicker();
  el.visionTitle.textContent = t("visionTitle");
  el.visionBody.textContent = t("visionBody");
  el.foot.textContent = t("foot");
  el.footSub.textContent = t("footSub");
  el.tabDex.textContent = t("tabDex");
  el.tabRank.textContent = t("tabRank");
  el.tabPrice.textContent = t("tabPrice");
  el.tabTop5.textContent = t("tabTop5");
  el.tabPetition.textContent = t("tabPetition");
  el.tabOlympics.textContent = t("tabOlympics");
  el.olyCatLbl.textContent = t("olyCatLbl");
  el.olySizeLbl.textContent = t("olySizeLbl");
  el.petTitle.textContent = t("petTitle");
  el.petSub.textContent = t("petSub");
  el.t5Title.textContent = t("t5Title");
  el.t5Sub.textContent = t("t5Sub");
  el.t5Add.textContent = t("t5Add");
  el.t5Save.textContent = t("t5Save");
  el.t5Clear.textContent = t("t5Clear");
  el.t5PickTitle.textContent = t("t5PickTitle");
  el.t5q.setAttribute("placeholder", t("t5SearchPh"));
  el.t5q.setAttribute("aria-label", t("t5SearchPh"));
  if (el.t5PickClose) el.t5PickClose.setAttribute("aria-label", t("cmpClose"));
  el.t5Note.textContent = t("t5Note");
  el.rankTitle.textContent = t("rankTitle");
  el.rankSub.textContent = t("rankSub");
  el.rankNote.textContent = t("rankNote");
  el.colNo.textContent = t("colNo");
  el.colRamen.textContent = t("colRamen");
  el.colScore.textContent = t("colScore");
  el.colDelta.textContent = t("colDelta");
  el.priceTitle.textContent = t("priceTitle");
  el.priceSub.textContent = t("priceSub");
  el.priceNotice.textContent = t("priceTabNotice");
  el.priceNote.textContent = t(isKO() ? "priceNote" : "priceNoteGl");
  el.steps.innerHTML = ["step1", "step2", "step3"].map((k, i) =>
    '<li class="' + (i === 0 ? "on" : "") + '"><span class="n">' + (i + 1) + '</span><span>' + t(k) + '</span></li>'
  ).join("");
  if (el.fbOpen) el.fbOpen.textContent = t("fbOpen");
  if (el.fbSheet && el.fbSheet.classList.contains("open")) renderFb();
  $$(".lang-btn").forEach(b => {
    b.classList.toggle("on", b.dataset.lang === store.lang);
    b.setAttribute("aria-pressed", b.dataset.lang === store.lang ? "true" : "false");
  });
  renderLangUI();
  renderSegs();
  renderSort();
  renderAdminBadge();
  if (el.reportSheet && el.reportSheet.classList.contains("open")) renderReport();
  if (el.adminSheet && el.adminSheet.classList.contains("open")) renderAdminShell();
  const periodKey = {day:"rankDay", week:"rankWeek", month:"rankMonth"};
  $$("[data-period]", el.segRank).forEach(b => { b.textContent = t(periodKey[b.dataset.period]); });
  const fmtKey = {bag:"fmtBag", cup:"fmtCup"};
  $$("[data-fmt]", el.segPrice).forEach(b => { b.textContent = t(fmtKey[b.dataset.fmt]); });
}
function renderSegs() {
  const spicy = ui.rankCat === "spicy";
  $$("[data-period]", el.segRank).forEach(b => {
    const on = b.dataset.period === ui.rankPeriod;
    b.classList.toggle("on", on);
    b.setAttribute("aria-selected", on ? "true" : "false");
    b.disabled = spicy;
    b.setAttribute("aria-disabled", spicy ? "true" : "false");
  });
  if (el.segRank && el.segRank.classList) el.segRank.classList.toggle("off", spicy);
  $$("[data-fmt]", el.segPrice).forEach(b => {
    const on = b.dataset.fmt === ui.priceFmt;
    b.classList.toggle("on", on);
    b.setAttribute("aria-selected", on ? "true" : "false");
  });
}
function renderChips() {
  el.chips.innerHTML = FILTERS.map(f =>
    '<button class="chip' + (ui.filter === f.id ? " on" : "") + '" type="button" data-filter="' + f.id + '" aria-pressed="' +
    (ui.filter === f.id) + '">' + esc(t(f.key)) + (f.light ? '<span class="chip-n">' + lightCount() + '</span>' : '') + (f.micro ? '<span class="chip-n">' + microCount() + '</span>' : '') + (f.hot ? '<span class="hot">↑</span>' : '') + (f.eaten ? '<span class="ck" aria-hidden="true">✓</span>' : '') + (f.untried ? '<span class="chip-n">' + untriedCount() + '</span>' : '') + (f.fav ? '<span class="ck fav-ck" aria-hidden="true">♥</span>' : '') + '</button>'
  ).join("");
  renderBrandChips();
  renderFmtChips();
  renderPriceBands();
}
/* ---------- 필터 초기화 (v27) ----------
   검색어·종류·제조사·형태·가격대·정렬 중 하나라도 걸려 있으면 목록 위에 초기화 버튼을 보여 준다. */
function activeFilterCount() {
  let n = 0;
  if (ui.q) n++;
  if (ui.filter !== "all") n++;
  if (ui.brand !== "all") n++;
  if (ui.fmt !== "all") n++;
  if (ui.priceBand !== "all") n++;
  if (ui.sort !== "default") n++;
  return n;
}
function renderResetBtn() {
  if (!el.filterReset) return;
  const n = activeFilterCount();
  el.filterReset.hidden = n === 0;
  el.filterReset.textContent = t("filterReset") + (n ? " " + n : "");
  el.filterReset.setAttribute("aria-label", t("filterReset") + (n ? " (" + n + ")" : ""));
}
function resetFilters() {
  ui.q = ""; ui.filter = "all"; ui.brand = "all"; ui.fmt = "all"; ui.priceBand = "all"; ui.sort = "default";
  if (el.q) el.q.value = "";
  if (el.qClear) el.qClear.hidden = true;
  hideSugg();
  renderChips();
  renderSort();
  renderList();
  toast(t("filterResetToast"));
}
/* v24: 가격대 칩. 제조사·형태 줄과 같은 모양을 쓰고, 칩 옆에 그 구간의 종수를 붙인다. */
function renderPriceBands() {
  if (!el.priceBandChips) return;
  el.priceBandChips.innerHTML = PRICE_BANDS.map(b =>
    '<button class="chip brand-chip' + (ui.priceBand === b.id ? " on" : "") + '" type="button" data-pband="' + b.id +
    '" aria-pressed="' + (ui.priceBand === b.id) + '">' + esc(t(b.key)) +
    (b.id === "all" ? '' : '<span class="chip-n">' + priceBandCount(b.id) + '</span>') + '</button>'
  ).join("");
  if (el.pbandLbl) el.pbandLbl.textContent = t("pbLbl");
  if (el.priceBandChips.setAttribute) el.priceBandChips.setAttribute("aria-label", t("pbLbl"));
}
/* v15: 봉지·컵 빠른 필터. 제조사 칩과 같은 줄 모양을 쓰고,
   칩 이름 옆에 그 형태의 도감 수를 붙여 지금 몇 종인지 바로 보이게 한다. */
function fmtCount(f) {
  return RAMEN.filter(r => r.formats.indexOf(f) >= 0).length;
}
function renderFmtChips() {
  if (!el.fmtChips) return;
  const items = [{id:"all", key:"all", n:RAMEN.length}, {id:"bag", key:"fmtBag", n:fmtCount("bag")},
                 {id:"cup", key:"fmtCup", n:fmtCount("cup")}];
  el.fmtChips.innerHTML = items.map(f => {
    const on = ui.fmt === f.id;
    return '<button class="chip brand-chip' + (on ? " on" : "") + '" type="button" data-dexfmt="' + f.id +
      '" aria-pressed="' + on + '">' + esc(t(f.key)) + '<span class="chip-n">' + f.n + '</span></button>';
  }).join("");
  if (el.fmtLbl) el.fmtLbl.textContent = t("fmtLbl");
  if (el.fmtChips.setAttribute) el.fmtChips.setAttribute("aria-label", t("fmtLbl"));
}
/* v16: 최근 본 라면 줄 — 상세를 열었던 라면을 작은 포스터로 보여 준다. */
function renderRecent() {
  if (!el.recent) return;
  const list = RECENT.map(find).filter(Boolean);
  if (el.recentRow) {
    el.recentRow.innerHTML = list.map(it =>
      '<button class="recent-item" type="button" data-recent="' + esc(it.id) + '" aria-label="' + esc(nm(it.name)) + '">' +
        posterHTML(it, {cls:"recent-poster", newTag:false}) +
        '<span class="recent-name">' + esc(nm(it.name)) + '</span></button>'
    ).join("");
  }
  if (el.recentLbl) el.recentLbl.textContent = t("recentTitle");
  if (el.recentClear) el.recentClear.textContent = t("recentClear");
  el.recent.hidden = !list.length;
}
function renderBrandChips() {
  if (!el.brandChips) return;
  const items = [{ko:"", key:"all"}].concat(BRANDS);
  el.brandChips.innerHTML = items.map(b => {
    const on = ui.brand === (b.ko || "all");
    const label = b.ko ? nm({ko:b.ko, en:b.en}) : t("all");
    return '<button class="chip brand-chip' + (on ? " on" : "") + '" type="button" data-brand="' + esc(b.ko || "all") +
      '" aria-pressed="' + on + '">' + esc(label) + '</button>';
  }).join("");
  if (el.brandLbl) el.brandLbl.textContent = t("brandLbl");
  if (el.brandChips.setAttribute) el.brandChips.setAttribute("aria-label", t("brandLbl"));
}
function renderSort() {
  if (!el.sortSel) return;
  el.sortSel.innerHTML = SORTS.map(s =>
    '<option value="' + s.id + '"' + (ui.sort === s.id ? " selected" : "") + '>' + esc(t(s.key)) + '</option>'
  ).join("");
  if (el.sortLbl) el.sortLbl.textContent = t("sortLbl");
  el.sortSel.setAttribute("aria-label", t("sortLbl"));
}
function renderCollect() {
  if (!el.collect) return;
  const total = RAMEN.length, done = eatenCount(), saved = favCount();
  const pct = total ? Math.round(done / total * 100) : 0;
  el.collect.innerHTML = '<div class="c-line"><span class="c-bar" aria-hidden="true"><i style="width:' + pct + '%"></i></span>' +
    '<span class="c-txt">' + esc(t("collectLine").replace("{done}", done).replace("{total}", total).replace("{pct}", pct)) + '</span>' +
    (saved ? '<span class="c-fav" aria-live="polite">' + esc(t("favLine").replace("{n}", saved)) + '</span>' : '') +
    '<button class="t-btn" type="button" data-taste="1">' + esc(t("tasteBtn")) + '</button></div>';
}
function renderRankChips() {
  if (!el.rankChips) return;
  el.rankChips.innerHTML = RANK_CATS.map(c =>
    '<button class="chip' + (c.spicy ? " heat-chip" : "") + (ui.rankCat === c.id ? " on" : "") +
    '" type="button" data-rankcat="' + c.id + '" aria-pressed="' + (ui.rankCat === c.id) + '">' +
    esc(t(c.key)) + '</button>'
  ).join("");
}
function setRankCat(id) {
  if (!RANK_CATS.some(c => c.id === id)) return;
  if (ui.rankCat === id) return;
  ui.rankCat = id;
  renderRank();
}
function renderCtryChips() {
  if (!el.ctryChips) return;
  el.ctryChips.innerHTML = COUNTRIES.map(c =>
    '<button class="chip ctry-chip' + (ui.rankCountry === c.id ? " on" : "") +
    '" type="button" data-ctry="' + c.id + '" aria-pressed="' + (ui.rankCountry === c.id) + '">' +
    '<span class="cf" aria-hidden="true">' + c.flag + '</span>' + esc(t(c.key)) + '</button>'
  ).join("");
}
function setRankCountry(id) {
  if (COUNTRY_IDS.indexOf(id) < 0 || ui.rankCountry === id) return;
  ui.rankCountry = id;
  renderRank();
  /* 칩 줄이 가로로 스크롤되므로 고른 칩이 보이게 맞춰 준다 */
  const on = el.ctryChips ? $(".ctry-chip.on", el.ctryChips) : null;
  if (on && on.scrollIntoView) on.scrollIntoView({block:"nearest", inline:"center"});
}
/* 한국 순위 대비 배지: 이 나라에서 더 잘 나가면 ▲, 한국에서 더 인기면 ▼ */
function ctryBadgeHTML(r, cid) {
  if (!cid || cid === "ALL" || !r.kr) return "";
  const diff = r.kr - r.rank;
  let cls = "ctry-badge";
  if (diff >= 5) cls += " up";
  else if (diff <= -5) cls += " down";
  const tip = diff > 0 ? t("ctryDiffUp").replace("{n}", diff)
    : (diff < 0 ? t("ctryDiffDown").replace("{n}", -diff) : t("ctryDiffSame"));
  const mark = diff >= 5 ? '<i aria-hidden="true">▲</i>' : (diff <= -5 ? '<i aria-hidden="true">▼</i>' : '');
  return '<span class="' + cls + '" title="' + esc(tip) + '">' + esc(t("ctryKrRank").replace("{n}", r.kr)) + mark + '</span>';
}
function ctryHeadHTML(rows) {
  const cid = ui.rankCountry;
  if (!cid || cid === "ALL" || !rows || !rows.length) return "";
  const m = ctryMeta(cid), top = rows[0];
  return '<div class="ctry-head"><span class="ch-flag" aria-hidden="true">' + m.flag + '</span>' +
    '<span class="ch-txt">' + esc(t("ctryHeadTop").replace("{name}", ctryName(cid))
      .replace("{ramen}", nm(top.it.name)).replace("{kr}", String(top.kr || 0))) + '</span></div>';
}

/* ---------- render: hero ---------- */
function pickHero() {
  const pool = RAMEN.filter(r => r.id !== ui.heroId);
  const unseen = pool.filter(r => mineOf(r.id).length === 0);
  const arr = unseen.length ? unseen : pool;
  const pick = arr[Math.floor(Math.random() * arr.length)];
  ui.heroId = pick.id;
  return pick;
}
function renderHero() {
  const item = find(ui.heroId) || pickHero();
  el.heroName.style.opacity = "1";
  el.heroName.textContent = nm(item.name);
  el.heroLine.innerHTML = '<strong style="color:var(--ink);font-weight:800">' + esc(t("hook")) + '</strong><br>' + esc(nm(item.desc));
  el.heroArt.innerHTML = posterHTML(item);
  const avg = avgOf(item), n = allReviews(item).length;
  el.heroMeta.innerHTML = fmtPills(item, false) +
    '<span class="pill-mini">' + esc(t(CAT[item.cat])) + '</span>' +
    '<span class="pill-mini">' + t("spice") + ' ' + item.taste.heat + '/5</span>' +
    '<span class="pill-mini">★ ' + fm(avg) + ' (' + n + ')</span>';
}

/* ---------- render: 오늘 뭐 먹지? (조건 뽑기) ---------- */
function pickerPool() {
  const p = ui.pk;
  return RAMEN.filter(r => {
    if (p.fmt !== "any" && r.formats.indexOf(p.fmt) < 0) return false;
    if (p.cat !== "any" && r.cat !== p.cat) return false;
    if (p.heat === "mild" && r.taste.heat > 2) return false;
    if (p.heat === "mid" && r.taste.heat !== 3) return false;
    if (p.heat === "hot" && r.taste.heat < 4) return false;
    if (p.unseen && (mineOf(r.id).length > 0 || top5Rank(r.id))) return false;
    if (p.recent && RECENT.indexOf(r.id) >= 0) return false;
    if (p.micro && !isMicro(r)) return false;
    return true;
  });
}
function pickerRow(key, label, opts) {
  return '<div class="pk-row"><span class="pk-lbl">' + esc(label) + '</span><div class="pk-segs" role="group" aria-label="' +
    esc(label) + '">' + opts.map(o =>
      '<button class="pk-seg' + (ui.pk[key] === o.v ? " on" : "") + '" type="button" data-pk="' + key + '" data-pkv="' + o.v +
      '" aria-pressed="' + (ui.pk[key] === o.v) + '">' + esc(o.t) + '</button>'
    ).join("") + '</div></div>';
}
function renderPicker() {
  if (!el.picker) return;
  const pool = pickerPool();
  const seg = (key, label, list) => pickerRow(key, label, list);
  const fmtOpts = [{v:"any",t:t("pkAny")},{v:"bag",t:t("fmtBag")},{v:"cup",t:t("fmtCup")}];
  const catOpts = [{v:"any",t:t("pkAny")},{v:"soup",t:t("catSoup")},{v:"stir",t:t("catStir")},
    {v:"mix",t:t("catMix")},{v:"jjajang",t:t("catJjajang")}];
  const heatOpts = [{v:"any",t:t("pkAny")},{v:"mild",t:t("pkMild")},{v:"mid",t:t("pkMid")},{v:"hot",t:t("pkHot")}];
  const picked = ui.pk.id ? find(ui.pk.id) : null;
  let res = '';
  if (!pool.length) {
    res = '<p class="pk-none">' + esc(t("pkNone")) + '</p>';
  } else if (picked && pool.some(r => r.id === picked.id)) {
    const best = cheapest(picked);
    res = '<div class="pk-card" data-pkopen="' + picked.id + '" role="button" tabindex="0">' +
      '<span class="pk-art">' + posterHTML(picked, {cls:"pk-poster"}) + '</span>' +
      '<span class="pk-body"><span class="pk-kicker">' + esc(t("pkPicked")) + '</span>' +
        '<span class="pk-name">' + esc(nm(picked.name)) + '</span>' +
        '<span class="pk-brand">' + esc(nm(picked.brand)) + ' · ' + esc(t(CAT[picked.cat])) +
          ' · ' + esc(t("spice")) + ' ' + picked.taste.heat + '/5' +
          (best ? ' · ' + esc(money(best.unit)) + '/' + esc(unitShort(best.fmt)) : '') + '</span>' +
        '<span class="pk-desc">' + esc(nm(picked.desc)) + '</span></span>' +
      '<span class="pk-go" aria-hidden="true">›</span></div>';
  }
  el.picker.innerHTML =
    '<div class="pk-head"><h3 id="pkTitleTxt">' + esc(t("pkTitle")) + '</h3>' +
      '<p>' + esc(t("pkSub")) + '</p></div>' +
    '<div class="pk-rows">' + seg("fmt", t("pkFormat"), fmtOpts) + seg("cat", t("pkCat"), catOpts) + seg("heat", t("pkHeat"), heatOpts) + '</div>' +
    '<div class="pk-foot">' +
      '<button class="pk-toggle' + (ui.pk.unseen ? " on" : "") + '" type="button" data-pktoggle="unseen" aria-pressed="' + (!!ui.pk.unseen) + '">' +
        '<span class="box" aria-hidden="true">' + (ui.pk.unseen ? "✓" : "") + '</span>' + esc(t("pkUnseen")) + '</button>' +
      '<button class="pk-toggle' + (ui.pk.recent ? " on" : "") + '" type="button" data-pktoggle="recent" aria-pressed="' + (!!ui.pk.recent) + '">' +
        '<span class="box" aria-hidden="true">' + (ui.pk.recent ? "✓" : "") + '</span>' + esc(t("pkRecent")) + '</button>' +
      '<button class="pk-toggle' + (ui.pk.micro ? " on" : "") + '" type="button" data-pktoggle="micro" aria-pressed="' + (!!ui.pk.micro) + '">' +
        '<span class="box" aria-hidden="true">' + (ui.pk.micro ? "✓" : "") + '</span>' + esc(t("pkMicro")) + '</button>' +
      '<button class="btn btn-light pk-roll" type="button" id="pkRoll">' + esc(t(picked && pool.length ? "pkAgain" : "pkRoll")) + '</button>' +
    '</div>' +
    (pool.length ? '<p class="pk-pool">' + esc(t("pkPool").replace("{n}", pool.length)) + '</p>' : '') +
    '<div class="pk-result" id="pkResult" aria-live="polite">' + res +
      (picked && pool.some(r => r.id === picked.id) ? '<button class="pk-share" type="button" data-pkshare="' + picked.id + '">' + LINKICON + esc(t("pkShare")) + '</button>' : '') + '</div>';
}
function rollPicker() {
  const pool = pickerPool();
  if (!pool.length) { ui.pk.id = null; renderPicker(); return; }
  const others = pool.filter(r => r.id !== ui.pk.id);
  const arr = others.length ? others : pool;
  ui.pk.id = arr[Math.floor(Math.random() * arr.length)].id;
  renderPicker();
}
function setPk(key, val) {
  if (key === "unseen" || key === "recent" || key === "micro") {
    ui.pk[key] = !ui.pk[key];
  } else {
    ui.pk[key] = val;
  }
  if (ui.pk.id) {
    const it = find(ui.pk.id);
    if (!it || pickerPool().every(r => r.id !== it.id)) ui.pk.id = null;
  }
  renderPicker();
}

/* ---------- 비슷한 맛 라면 (상세 시트) ---------- */
function similarTo(item, n) {
  const keys = AXES.map(a => a.k);
  const scored = RAMEN.filter(r => r.id !== item.id).map(r => {
    let d = 0;
    for (let i = 0; i < keys.length; i++) d += Math.abs(r.taste[keys[i]] - item.taste[keys[i]]);
    if (r.cat !== item.cat) d += 2;
    return { r: r, d: d };
  });
  scored.sort((a, b) => (a.d - b.d) || (b.r.taste.heat - a.r.taste.heat));
  /* 같은 브랜드 안에서만 맴돌지 않도록 다른 브랜드를 먼저 채우고, 모자랄 때만 같은 브랜드를 보탠다. */
  const other = scored.filter(x => x.r.brand.ko !== item.brand.ko).map(x => x.r);
  const same = scored.filter(x => x.r.brand.ko === item.brand.ko).map(x => x.r);
  const out = [], seen = {};
  const all = other.concat(same);
  for (let i = 0; i < all.length && out.length < n; i++) {
    const r = all[i];
    if (seen[r.id]) continue;
    seen[r.id] = 1;
    out.push(r);
  }
  return out;
}
function simHTML(item) {
  const list = similarTo(item, 3);
  if (!list.length) return "";
  return '<h3 class="sec-t">' + t("simTitle") + '</h3>' +
    '<p class="sim-sub">' + esc(t("simSub")) + '</p>' +
    '<div class="sims">' + list.map(r =>
      '<button class="sim" type="button" data-sim="' + r.id + '">' +
        '<span class="sim-art">' + posterHTML(r, {cls:"sim-poster"}) + '</span>' +
        '<span class="sim-txt"><span class="sim-name">' + esc(nm(r.name)) + '</span>' +
          '<span class="sim-brand">' + esc(nm(r.brand)) + ' · ' + esc(t(CAT[r.cat])) + ' · ' + esc(t("spice")) + ' ' + r.taste.heat + '/5</span>' +
        '</span></button>'
    ).join("") + '</div>';
}

/* ---------- 같은 맛, 더 가벼운 선택 (v27) ----------
   맛 지표가 가까운(같은 분류 우선) 라면 중 칼로리나 나트륨이 눈에 띄게 낮은 것만 고른다.
   영양 정보가 확인된 라면끼리만 비교하므로, 수치가 없는 라면은 후보에서 빠진다. */
const LIGHTER_KCAL = 40, LIGHTER_NA = 150, LIGHTER_DIST = 10;
function lighterThan(item, n) {
  const base = nutriOf(item);
  if (!base || (!base.kcal && !base.na)) return [];
  const keys = AXES.map(a => a.k);
  const out = [];
  RAMEN.forEach(r => {
    if (r.id === item.id) return;
    const nut = nutriOf(r);
    if (!nut) return;
    const dk = (base.kcal && nut.kcal) ? base.kcal - nut.kcal : 0;
    const dn = (base.na && nut.na) ? base.na - nut.na : 0;
    if (dk < LIGHTER_KCAL && dn < LIGHTER_NA) return;
    let d = 0;
    for (let i = 0; i < keys.length; i++) d += Math.abs(r.taste[keys[i]] - item.taste[keys[i]]);
    if (r.cat !== item.cat) d += 2;
    if (d > LIGHTER_DIST) return;
    out.push({r:r, d:d, dk:dk > 0 ? dk : 0, dn:dn > 0 ? dn : 0});
  });
  out.sort((a, b) => (a.d - b.d) || ((b.dk + b.dn / 15) - (a.dk + a.dn / 15)));
  return out.slice(0, n);
}
function lighterHTML(item) {
  const list = lighterThan(item, 2);
  if (!list.length) return "";
  return '<h3 class="sec-t">' + t("lighterTitle") + '</h3>' +
    '<p class="sim-sub">' + esc(t("lighterSub")) + '</p>' +
    '<div class="sims">' + list.map(x => {
      const r = x.r, tags = [];
      if (x.dk) tags.push(t("lighterKcal").replace("{n}", x.dk));
      if (x.dn) tags.push(t("lighterNa").replace("{n}", x.dn));
      return '<button class="sim" type="button" data-sim="' + r.id + '">' +
        '<span class="sim-art">' + posterHTML(r, {cls:"sim-poster"}) + '</span>' +
        '<span class="sim-txt"><span class="sim-name">' + esc(nm(r.name)) + '</span>' +
          '<span class="sim-brand">' + esc(nm(r.brand)) + ' · ' + esc(t(CAT[r.cat])) + ' · ' + esc(t("spice")) + ' ' + r.taste.heat + '/5</span>' +
          '<span class="sim-delta">' + tags.map(g => '<span class="tag tag-light">' + esc(g) + '</span>').join("") + '</span>' +
        '</span></button>';
    }).join("") + '</div>';
}

/* ---------- render: list ---------- */
function matches(item, f) {
  if (f === "new") return isNewItem(item);
  if (f === "soup") return item.cat === "soup";
  if (f === "stir") return item.cat === "stir" || item.cat === "mix";
  if (f === "jjajang") return item.cat === "jjajang";
  if (f === "eaten") return isEaten(item.id);
  if (f === "untried") return !isEaten(item.id);
  if (f === "fav") return isFav(item.id);
  if (f === "light") { const k = kcalOf(item); return k !== null && k <= LIGHT_MAX; }
  if (f === "micro") return isMicro(item);
  return true;
}
function sortList(list) {
  if (ui.sort === "price") {
    return list.slice().sort((a, b) => {
      const pa = cheapest(a), pb = cheapest(b);
      if (!pa && !pb) return 0;
      if (!pa) return 1;
      if (!pb) return -1;
      return (pa.unit - pb.unit) || (avgOf(b) - avgOf(a));
    });
  }
  if (ui.sort === "rating") {
    return list.slice().sort((a, b) => (avgOf(b) - avgOf(a)) || (b.taste.heat - a.taste.heat));
  }
  if (ui.sort === "heat") {
    return list.slice().sort((a, b) => (b.taste.heat - a.taste.heat) || (avgOf(b) - avgOf(a)));
  }
  if (ui.sort === "kcal" || ui.sort === "sodium") {
    const key = ui.sort === "kcal" ? "kcal" : "na";
    return list.slice().sort((a, b) => {
      const va = nutriOf(a) ? nutriOf(a)[key] : null, vb = nutriOf(b) ? nutriOf(b)[key] : null;
      if (va === null && vb === null) return avgOf(b) - avgOf(a);
      if (va === null) return 1;
      if (vb === null) return -1;
      return (va - vb) || (avgOf(b) - avgOf(a));
    });
  }
  return list;
}
function visibleList() {
  const q = ui.q.trim().toLowerCase();
  let list = RAMEN.filter(r => matches(r, ui.filter) && (ui.brand === "all" || r.brand.ko === ui.brand)
    && (ui.fmt === "all" || r.formats.indexOf(ui.fmt) >= 0) && inPriceBand(r, ui.priceBand));
  if (q) {
    list = list.filter(r => {
      const hay = [r.name.ko, r.name.en, r.name[store.lang] || "", r.brand.ko, r.brand.en, r.brand[store.lang] || "",
        r.desc.ko, r.desc.en, r.desc[store.lang] || ""]
        .concat(r.points.ko, r.points.en, r.points[store.lang] || []).join(" ").toLowerCase();
      return hay.indexOf(q) !== -1;
    });
  }
  if (ui.filter === "hot") {
    list = list.slice().sort((a, b) => (b.taste.heat - a.taste.heat) || (avgOf(b) - avgOf(a)));
  } else {
    list = sortList(list);
  }
  return list;
}
function renderList() {
  const list = visibleList();
  if (!list.length) {
    el.grid.innerHTML = '<div class="empty">' + EMPTY + '<h3>' + esc(t("emptyT")) + '</h3><p>' + esc(t("emptyP")) + '</p></div>';
  } else {
    el.grid.innerHTML = list.map((item, i) => {
      const rs = allReviews(item), mine = mineOf(item.id).length, best = cheapest(item), r5 = top5Rank(item.id);
      return '<div class="card' + (isEaten(item.id) ? " eaten" : "") + (isFav(item.id) ? " fav" : "") + '" role="button" tabindex="0" data-open="' + item.id + '" style="animation-delay:' + (i * 16) + 'ms">' +
        '<span class="card-art">' + posterHTML(item, {cls:"card-poster"}) +
          '<button class="card-fav' + (isFav(item.id) ? " on" : "") + '" type="button" data-fav="' + item.id + '" aria-pressed="' +
            (isFav(item.id) ? "true" : "false") + '" aria-label="' + esc(t(isFav(item.id) ? "favBtnOn" : "favBtn")) + '">' + HEART + '</button>' +
          '<button class="card-t5' + (r5 ? " on" : "") + '" type="button" data-t5toggle="' + item.id + '" aria-pressed="' +
            (r5 ? "true" : "false") + '" aria-label="' + esc(t(r5 ? "t5SheetAt" : "t5SheetAdd").replace("{n}", r5)) + '">' +
            (r5 ? r5 : "★") + '</button>' +
          '<button class="card-cmp' + (cmpHas(item.id) ? " on" : "") + '" type="button" data-cmp="' + item.id +
            '" aria-pressed="' + (cmpHas(item.id) ? "true" : "false") + '" aria-label="' + esc(t(cmpHas(item.id) ? "cmpAdded" : "cmpAdd")) + '">⇄</button>' +
        '</span>' +
        '<span class="card-body">' +
          '<span class="card-top"><span class="card-name">' + esc(nm(item.name)) + '</span>' +
            '<span class="card-brand">' + esc(nm(item.brand)) + '</span></span>' +
          '<span class="card-sub"><span class="rate"><span class="st">★</span>' + fm(avgOf(item)) + '</span>' +
            '<span class="cnt">' + rs.length + t("reviewUnit") + '</span><span style="color:#D5D8DE">·</span>' +
            '<span>' + esc(t(CAT[item.cat])) + '</span>' +
            (r5 ? '<span class="t5-flag">' + esc(t("t5RankFlag").replace("{n}", r5).replace("{p}", "+" + T5W[r5 - 1])) + '</span>' : '') +
            (isEaten(item.id) ? '<span class="eat-flag">✓ ' + esc(t("eatenBadge")) + '</span>' : '') +
            (mine ? '<span class="mine-flag">' + esc(t("mineShort")) + '</span>' : '') + '</span>' +
          '<span class="card-desc">' + esc(nm(item.desc)) + '</span>' +
          '<span class="card-bottom">' + fmtPills(item, false) +
            '<span class="card-tail"><span class="heats">' + flames(item.taste.heat) + '</span>' +
            (best ? '<span class="card-price">' + esc(t("lowest")) + ' <b>' + money(best.unit) + '</b>/' + esc(unitShort(best.fmt)) + '</span>' : '') +
            '</span>' +
          '</span>' +
        '</span></div>';
    }).join("");
  }
  el.metaLeft.innerHTML = '<b>' + list.length + '</b>' + esc(t("metaCount").replace("{n}", ""));
  el.metaRight.textContent = t("metaMine").replace("{n}", myCount());
  renderResetBtn();
  renderCollect();
  if (typeof renderCmpTray === "function") renderCmpTray();
  if (firstList) firstList = false;
  else el.grid.classList.add("still");
}

/* ---------- render: ranking ---------- */
const RANK_SUB = {all:"rankSub", soup:"rankSubSoup", stir:"rankSubStir", spicy:"rankSubSpicy"};
const RANK_NOTE = {all:"rankNote", soup:"rankCatNote", stir:"rankCatNote", spicy:"rankSpicyNote"};
function renderRank() {
  renderSegs();
  renderRankChips();
  renderCtryChips();
  renderTop5Badge();
  const spicy = ui.rankCat === "spicy";
  const cid = COUNTRY_IDS.indexOf(ui.rankCountry) >= 0 ? ui.rankCountry : "ALL";
  const ctryMode = cid !== "ALL";
  el.rankSub.textContent = t(ctryMode ? "ctrySub" : (RANK_SUB[ui.rankCat] || "rankSub"));
  el.rankNote.textContent = t(ctryMode ? "ctryNote" : (RANK_NOTE[ui.rankCat] || "rankNote"));
  el.colScore.textContent = spicy ? t("rankHeatCol") : t("colScore");
  el.colDelta.textContent = ctryMode ? t("ctryColVs") : t("colDelta");
  if (el.rankWrap && el.rankWrap.classList) {
    el.rankWrap.classList.toggle("spicy", spicy);
    el.rankWrap.classList.toggle("ctry", ctryMode && !spicy);
  }
  const rows = spicy ? heatRows(ui.rankPeriod, cid) : rankRows(ui.rankPeriod, ui.rankCat, cid);
  if (el.ctryHead) {
    el.ctryHead.innerHTML = ctryHeadHTML(rows);
    el.ctryHead.hidden = !ctryMode;
  }
  el.rankList.innerHTML = rows.map(r => {
    const it = r.it, n = allReviews(it).length;
    let dCls = "flat", dTxt = "–";
    if (!spicy) {
      if (isNewItem(it)) { dCls = ""; dTxt = '<span class="new">' + esc(t("badgeNew")) + '</span>'; }
      else if (r.delta > 0) { dCls = "up"; dTxt = "▲" + r.delta; }
      else if (r.delta < 0) { dCls = "down"; dTxt = "▼" + Math.abs(r.delta); }
    }
    const flag = r.t5 ? '<span class="t5-flag">' +
      esc(t("t5RankFlag").replace("{n}", r.t5).replace("{p}", "+" + r.weight)) + '</span>' : '';
    const sub = spicy
      ? fmtPills(it, false) + heatBar(r.heat) + '<span>' + esc(t(CAT[it.cat])) + '</span>' +
        '<span>★' + fm(avgOf(it)) + ' · ' + t("rankReviews") + ' ' + n + '</span>' + flag
      : fmtPills(it, false) + '<span>' + esc(t(CAT[it.cat])) + '</span>' + flag + ctryBadgeHTML(r, cid);
    const score = spicy
      ? '<span class="rank-score heat"><span class="sc"><span class="fl" aria-hidden="true">🌶️</span>' + r.heat + '</span>' +
        '<small class="heat-lbl">' + esc(t("rankHeatOf").replace("{v}", r.heat)) + '</small></span>'
      : '<span class="rank-score"><span class="sc">' + fm(r.score) + '</span>' +
        '<small><span style="color:#DE8B1A">★</span>' + fm(avgOf(it)) +
        (ctryMode ? '' : ' · ' + t("rankReviews") + ' ' + n) + '</small></span>';
    return '<button class="rank-row' + (spicy ? " heat-row" : "") + (r.rank <= 3 ? " top" + r.rank : "") +
      (r.t5 ? " has-t5" : "") + (ctryMode ? " ctry-row" : "") + '" type="button" data-open="' + it.id + '">' +
      '<span class="rank-no">' + r.rank + '</span>' +
      '<span class="rank-main"><span class="rank-name">' + esc(nm(it.name)) + '</span>' +
        '<span class="rank-sub">' + sub + '</span></span>' +
      score +
      '<span class="rank-delta ' + dCls + '">' + dTxt + '</span></button>';
  }).join("");
}

/* ---------- render: discontinued petition ---------- */
function petCount(d) {
  if (!cloudLive()) return d.seed + (store.petition.cheers[d.id] ? 1 : 0);
  const counts = store.petition.counts || {};
  const extra = (!session && store.petition.cheers[d.id]) ? 1 : 0;
  return d.seed + (counts[d.id] || 0) + extra;
}
function myCheerCount() { return DISC.reduce((n, d) => n + (store.petition.cheers[d.id] ? 1 : 0), 0); }
function totalCheers() { return DISC.reduce((n, d) => n + petCount(d), 0); }
function memosOf(id) { return Array.isArray(store.petition.memos[id]) ? store.petition.memos[id] : []; }
/* 공감 수 내림차순 = 청원 랭킹 (동점이면 기본 공감 수, 이름순) */
function petRows() {
  return DISC.slice()
    .sort((a, b) => (petCount(b) - petCount(a)) || (a.seed - b.seed) || (a.name.ko < b.name.ko ? -1 : 1))
    .map((d, i) => ({d:d, rank:i + 1, count:petCount(d)}));
}
function petRowHTML(r) {
  const d = r.d, on = !!store.petition.cheers[d.id], memoOpen = ui.petMemo === d.id, memos = memosOf(d.id);
  const yrs = typeof d.years === "string" ? d.years : nm(d.years);
  const form = memoOpen
    ? '<span class="pet-memoform"><input class="pet-input" id="petInput" type="text" maxlength="60" value="' + esc(ui.petDraft) +
      '" placeholder="' + esc(t("petMemoPh")) + '" aria-label="' + esc(t("petMemoPh")) + '">' +
      '<button class="pet-send" type="button" data-petsend="' + d.id + '">' + esc(t("petMemoSend")) + '</button></span>'
    : '';
  const memoTail = memos.length
    ? '<span class="pet-memos">' + memos.slice(-2).reverse().map(m =>
        '<span class="pet-memo"><b>' + esc(t("petMemos")) + '</b>' + esc(m.t) + '</span>').join("") + '</span>'
    : '';
  return '<article class="pet-card' + (on ? " mine" : "") + (r.rank <= 3 ? " top" + r.rank : "") + '" data-pet="' + d.id + '">' +
    '<span class="pet-rank">' + r.rank + '</span>' +
    '<span class="pet-thumb">' + posterHTML(d, {cls:"pet-poster", newTag:false}) + '</span>' +
    '<span class="pet-main">' +
      '<span class="pet-top"><b class="pet-name">' + esc(nm(d.name)) + '</b>' +
        '<span class="pet-brand">' + esc(nm(d.brand)) + '</span></span>' +
      '<span class="pet-meta"><span class="pet-status ' + d.status + '">' +
        esc(t(d.status === "orig" ? "petStatusOrig" : "petStatusOff")) + '</span>' +
        '<span class="pet-years">' + esc(yrs) + '</span>' +
        (memos.length ? '<span class="pet-years">· ' + esc(t("petMemos")) + ' ' + memos.length + '</span>' : '') + '</span>' +
      '<span class="pet-desc">' + esc(nm(d.desc)) + '</span>' +
      '<span class="pet-foot">' +
        '<button class="pet-cheer' + (on ? " on" : "") + '" type="button" data-cheer="' + d.id + '" aria-pressed="' + on + '">' +
          '<span class="emo" aria-hidden="true">👍</span><span>' + esc(t("petCheer")) + '</span>' +
          '<span class="cnt">' + num(r.count) + '</span></button>' +
        '<button class="pet-memobtn' + (memoOpen ? " on" : "") + '" type="button" data-memo="' + d.id + '">✎ ' + esc(t("petMemo")) + '</button>' +
      '</span>' + form + memoTail +
    '</span></article>';
}
/* 재출시 성공 사례 — 단종 청원 탭 맨 위에 붙인다 */
function revArchiveHTML() {
  const rows = REVIVED.map(r =>
    '<button class="rev-row" type="button" data-open="' + r.catalogId + '">' +
      '<span class="rev-badge">' + esc(t("revBadge")) + '</span>' +
      '<span class="rev-main"><b>' + esc(nm(r.name)) + '</b>' +
        '<span class="rev-meta">' + esc(nm(r.brand)) + ' · ' + esc(nm(r.off)) + ' → ' + esc(nm(r.back)) + '</span></span>' +
      '<span class="rev-go" aria-hidden="true">›</span></button>').join("");
  return '<div class="rev-arch"><div class="rev-hd"><b>' + esc(t("revTitle")) + '</b><span>' + esc(t("revSub")) + '</span></div>' +
    '<div class="rev-rows">' + rows + '</div></div>';
}
function renderPetition() {
  if (!el.petList) return;
  el.petSum.innerHTML = '<span>' + t("petSumMine").replace("{n}", myCheerCount()) + '</span>' +
    '<span class="dotsep">·</span><span>' + t("petSumTotal").replace("{n}", num(totalCheers())) + '</span>' +
    '<span class="sortpill">▲ ' + esc(t("petSort")) + '</span>';
  if (el.revArch) el.revArch.innerHTML = revArchiveHTML();
  el.petList.innerHTML = petRows().map(petRowHTML).join("");
  el.petBack.innerHTML = '<b>' + esc(t("petBackTitle")) + '</b><p>' + esc(t("petBackBody")) + '</p>';
  el.petNote.textContent = t("petNote");
}
function toggleCheer(id) {
  const d = DISC.filter(x => x.id === id)[0];
  if (!d) return;
  const on = !!store.petition.cheers[id];
  if (on) delete store.petition.cheers[id]; else store.petition.cheers[id] = true;
  if (cloudLive() && session) {
    const counts = store.petition.counts || (store.petition.counts = {});
    counts[id] = Math.max(0, (counts[id] || 0) + (on ? -1 : 1));
  }
  save();
  if (cloudLive()) cloudSetCheer(id, !on);
  renderPetition();
  toast(t(on ? "petUncheered" : "petCheered"));
}
function openPetMemo(id) {
  if (!DISC.some(d => d.id === id)) return;
  ui.petMemo = ui.petMemo === id ? null : id;
  ui.petDraft = "";
  renderPetition();
  const inp = $("#petInput");
  if (ui.petMemo && inp && inp.focus) inp.focus();
}
function savePetMemo(id) {
  if (!DISC.some(d => d.id === id)) return;
  const txt = String(ui.petDraft || "").trim().slice(0, 60);
  if (!txt) { toast(t("petMemoEmpty")); return; }
  const list = memosOf(id).slice();
  list.push({t:txt, d:new Date().toISOString().slice(0, 10)});
  store.petition.memos[id] = list.slice(-5);
  ui.petDraft = "";
  if (cloudLive()) cloudAddMemo(id, txt);
  ui.petMemo = null;
  save();
  renderPetition();
  toast(t("petMemoSaved"));
}

/* ---------- render: my top 5 ---------- */
function renderTop5Badge() {
  if (!el.t5Badge) return;
  const list = top5List();
  if (!list.length) {
    el.t5Badge.innerHTML = '<div class="t5-badge off">' +
      '<div class="t5-badge-top"><span class="dot" style="background:#C3C8CF"></span><b>' + esc(t("t5BadgeOff")) + '</b></div>' +
      '<p>' + esc(t("t5BadgeOffSub")) + '</p>' +
      '<button class="btn btn-light t5-make" type="button" data-tab="top5">' + esc(t("t5Make")) + '</button></div>';
    return;
  }
  const chips = list.map((id, i) => '<span class="t5-chip"><b>' + (i + 1) + '</b>' + esc(nm(find(id).name)) +
    '<i>+' + T5W[i] + '</i></span>').join("");
  el.t5Badge.innerHTML = '<div class="t5-badge on">' +
    '<div class="t5-badge-top"><span class="dot"></span><b>' + esc(t("t5BadgeOn")) + '</b>' +
      '<span class="cnt">' + list.length + '/5</span>' +
      '<button class="t5-edit" type="button" data-tab="top5">' + esc(t("t5Edit")) + '</button></div>' +
    '<div class="t5-chips">' + chips + '</div></div>';
}
function ctryOptionsHTML(cur) {
  return COUNTRIES.filter(c => c.id !== "ALL").map(c =>
    '<option value="' + c.id + '"' + (c.id === cur ? " selected" : "") + '>' + c.flag + ' ' + esc(t(c.key)) + '</option>'
  ).join("");
}
function renderTop5() {
  if (!el.t5List) return;
  const list = top5List();
  if (el.t5Ctry) {
    el.t5Ctry.innerHTML = '<span class="tc-lbl">' + esc(t("t5Country")) + '</span>' +
      '<select class="ctry-sel" id="t5Country" aria-label="' + esc(t("t5Country")) + '">' + ctryOptionsHTML(store.country) + '</select>' +
      '<span class="tc-hint">' + esc(t("ctryHint")) + '</span>';
  }
  const rows = [];
  for (let i = 0; i < 5; i++) {
    const id = list[i];
    const rk = '<span class="t5-rk"><span class="n">' + (i + 1) + '</span><span class="p">' +
      T5W[i] + esc(t("t5Pts")) + '</span></span>';
    if (id) {
      const it = find(id);
      rows.push('<div class="t5-row" data-t5row="' + it.id + '">' + rk +
        '<span class="t5-thumb">' + posterHTML(it, {cls:"t5-poster", newTag:false}) + '</span>' +
        '<span class="t5-main"><span class="t5-name">' + esc(nm(it.name)) + '</span>' +
          '<span class="t5-sub">' + esc(nm(it.brand)) + ' · ★' + fm(avgOf(it)) + '</span></span>' +
        '<span class="t5-btns">' +
          '<button class="t5-ib" type="button" data-t5up="' + it.id + '" aria-label="' + esc(t("t5MoveUp")) +
            '"' + (i === 0 ? " disabled" : "") + '>▲</button>' +
          '<button class="t5-ib" type="button" data-t5down="' + it.id + '" aria-label="' + esc(t("t5MoveDown")) +
            '"' + (i === list.length - 1 ? " disabled" : "") + '>▼</button>' +
          '<button class="t5-ib del" type="button" data-t5del="' + it.id + '" aria-label="' + esc(t("t5Remove")) + '">✕</button>' +
        '</span></div>');
    } else {
      rows.push('<div class="t5-row t5-blank">' + rk +
        '<span class="t5-main"><span class="t5-empty">' + esc(t("t5EmptySlot")) + '</span></span>' +
        '<button class="t5-addbtn" type="button" data-t5open="1">' + esc(t("t5Pick")) + '</button></div>');
    }
  }
  el.t5List.innerHTML = rows.join("");
  el.t5Legend.innerHTML = T5W.map((p, i) => '<span class="t5-w' + (list.length > i ? "" : " off") + '">' +
    esc(t("t5LegendRank").replace("{n}", i + 1).replace("{p}", p)) + '</span>').join("");
  el.t5Sum.innerHTML = '<span class="cnt">' + esc(t("t5Count").replace("{n}", list.length)) + '</span>' +
    (list.length ? '<span class="live"><i></i>' + esc(t("t5Live")) + '</span>' : '');
  if (el.t5ShareRow) el.t5ShareRow.innerHTML = list.length
    ? '<button class="t5-share" type="button" data-t5share="1">' + LINKICON + esc(t("t5Share")) + '</button>' : '';
}
function renderTop5Picker() {
  if (!el.t5PickerList) return;
  const picked = top5List();
  const q = (ui.t5q || "").trim().toLowerCase();
  let list = RAMEN.filter(r => picked.indexOf(r.id) < 0);
  if (q) list = list.filter(r => [r.name.ko, r.name.en, r.name[store.lang] || "", r.brand.ko, r.brand.en, r.brand[store.lang] || ""]
    .join(" ").toLowerCase().indexOf(q) >= 0);
  if (!list.length) {
    el.t5PickerList.innerHTML = '<p class="t5-pk-empty">' + esc(t("t5PickerEmpty")) + '</p>';
    return;
  }
  el.t5PickerList.innerHTML = list.map(it =>
    '<button class="t5-pk" type="button" data-t5pick="' + it.id + '">' +
      '<span class="t5-pk-th">' + posterHTML(it, {cls:"t5-poster", newTag:false}) + '</span>' +
      '<span class="t5-pk-main"><span class="t5-pk-name">' + esc(nm(it.name)) + '</span>' +
        '<span class="t5-pk-sub">' + esc(nm(it.brand)) + ' · ★' + fm(avgOf(it)) + '</span></span>' +
      '<span class="t5-pk-add">' + esc(t("t5Pick")) + '</span></button>').join("");
}

/* ---------- render: price view ---------- */
function renderPrice() {
  renderSegs();
  const rows = priceRows(ui.priceFmt);
  if (!rows.length) {
    el.priceList.innerHTML = '<div class="pr-empty">' + esc(t("emptyT")) + '</div>';
    return;
  }
  el.priceList.innerHTML = rows.map((r, i) => {
    const it = r.it, o = r.offer;
    return '<button class="pr-row" type="button" data-open="' + it.id + '">' +
      '<span class="pr-no">' + (i + 1) + '</span>' +
      '<span class="pr-main"><span class="pr-name">' + esc(nm(it.name)) + '</span>' +
        '<span class="pr-sub">' + (i === 0 ? '<span class="low-badge">' + esc(t("lowest")) + '</span>' : '') +
          esc(o.site) + ' ' + esc(packLabel(o.count)) + ' · ' + esc(t("priceConv")) + ' ' + money(it.price[ui.priceFmt]) + '</span></span>' +
      '<span class="pr-price"><b>' + money(o.unit) + '</b><span>' + esc(perUnit(ui.priceFmt)) + ' · ' + money(o.price) + '</span></span>' +
      '</button>';
  }).join("");
}
/* ---------- render: ramen olympics (이상형 월드컵) ---------- */
const OLY_SIZES = [32, 16, 8];
const OLY_CATS = [
  {id:"all",  key:"olyAll",  short:"olyAllShort"},
  {id:"soup", key:"olySoup", short:"olySoupShort"},
  {id:"stir", key:"olyStir", short:"olyStirShort"}
];
/* 대진 상태: 종목·강수 선택(oly.cat/oly.size) → 진행 중(players·match·winners) → 결과(result) */
const oly = {cat:"all", size:32, players:[], match:0, winners:[], result:null};

function olyPool(catId) {
  if (catId === "soup") return RAMEN.filter(r => r.cat === "soup");
  if (catId === "stir") return RAMEN.filter(r => r.cat !== "soup");
  return RAMEN.slice();
}
/* 종목별 보유 종 수에 맞는 강수만 남긴다 (볶음·비빔은 25종 → 16강·8강) */
function olySizes(catId) {
  const n = olyPool(catId).length;
  return OLY_SIZES.filter(s => n >= s);
}
function olySizeLabel(n) {
  if (n === 2) return isKO() ? "결승" : "Final";
  if (n === 4) return isKO() ? "4강" : "Semis";
  return isKO() ? n + "강" : "Top " + n;
}
function olyCatLabel(catId) {
  const c = OLY_CATS.filter(x => x.id === catId)[0];
  return t(c ? c.key : "olyAll");
}
function olyCatShort(catId) {
  const c = OLY_CATS.filter(x => x.id === catId)[0];
  return t(c ? c.short : "olyAllShort");
}
function olyHistory() {
  return (store.olympics && Array.isArray(store.olympics.history)) ? store.olympics.history : [];
}
/* 저장된 우승 라면 이름: 도감에 아직 있으면 현재 언어 이름을 쓴다 */
function olyName(rec) {
  if (!rec) return "";
  const it = rec.w ? find(rec.w) : null;
  if (it) return nm(it.name);
  if (rec.n) return nm(rec.n);
  return "";
}
/* 통산 우승 횟수: 많이 이긴 순, 같으면 최근 우승순 */
function olyChamps() {
  const map = {};
  olyHistory().forEach(h => {
    if (!map[h.w]) map[h.w] = {w:h.w, n:h.n, c:0, at:0};
    map[h.w].c++;
    map[h.w].at = Math.max(map[h.w].at, h.at || 0);
    if (h.n) map[h.w].n = h.n;
  });
  return Object.keys(map).map(k => map[k])
    .sort((a, b) => (b.c - a.c) || (b.at - a.at));
}
function olyDate(at) {
  const d = new Date(at || 0);
  const p = n => (n < 10 ? "0" + n : String(n));
  return p(d.getMonth() + 1) + "." + p(d.getDate());
}

function renderOlyHist() {
  if (!el.olyHist) return;
  const list = olyHistory();
  if (!list.length) {
    el.olyHist.innerHTML = '<div class="oly-histhead"><h3>' + esc(t("olyHistTitle")) + '</h3></div>' +
      '<div class="oly-empty">' + esc(t("olyHistEmpty")) + '</div>';
    return;
  }
  const champs = olyChamps().slice(0, 5);
  let s = '<div class="oly-histhead"><h3>' + esc(t("olyHistTitle")) + '</h3>' +
    '<span>' + esc(t(list.length === 1 ? "olyHistCount1" : "olyHistCount").replace("{n}", list.length)) + '</span></div>';
  s += '<div class="oly-champs">' + champs.map(c =>
    '<div class="oly-champ"><span class="cup" aria-hidden="true">🏆</span>' +
    '<span class="nm">' + esc(olyName(c)) + '</span>' +
    '<span class="ct">' + esc(t(c.c === 1 ? "olyChampCount1" : "olyChampCount").replace("{n}", c.c)) + '</span></div>'
  ).join("") + '</div>';
  s += '<div class="oly-recent">' + list.slice(0, 6).map(r =>
    '<div class="oly-row"><span class="cat">' + esc(olyCatShort(r.c)) + ' · ' + esc(olySizeLabel(r.s)) + '</span>' +
    '<span class="nm">' + esc(olyName(r)) + '</span>' +
    '<span class="d">' + esc(olyDate(r.at)) + '</span></div>'
  ).join("") + '</div>';
  s += '<button class="oly-clear" type="button" data-olyclear>' + esc(t("olyClear")) + '</button>';
  el.olyHist.innerHTML = s;
}

function renderOlyHome() {
  if (!el.olyCats) return;
  const pool = olyPool(oly.cat).length;
  const avail = olySizes(oly.cat);
  if (avail.indexOf(oly.size) < 0) oly.size = avail[0] || 0;
  el.olyCatLbl.textContent = t("olyCatLbl");
  el.olySizeLbl.textContent = t("olySizeLbl");
  el.olyCats.innerHTML = OLY_CATS.map(c => {
    const n = olyPool(c.id).length;
    const on = oly.cat === c.id;
    return '<button class="oly-cat' + (on ? " on" : "") + '" type="button" data-olycat="' + c.id +
      '" aria-pressed="' + on + '">' +
      '<span class="ico" aria-hidden="true">' + (c.id === "soup" ? "🍜" : (c.id === "stir" ? "🥢" : "🏁")) + '</span>' +
      '<span class="nm">' + esc(t(c.key)) + '</span>' +
      '<span class="ct">' + esc(t("olyCnt").replace("{n}", n)) + '</span></button>';
  }).join("");
  el.olySizes.innerHTML = OLY_SIZES.map(s => {
    const ok = pool >= s;
    const on = oly.size === s;
    return '<button class="oly-size' + (on ? " on" : "") + '" type="button" data-olysize="' + s +
      '" aria-pressed="' + on + '"' + (ok ? "" : ' disabled aria-disabled="true"') +
      (ok ? "" : ' title="' + esc(t("olyShort").replace("{n}", pool)) + '"') + '>' +
      esc(olySizeLabel(s)) + '</button>';
  }).join("");
  el.olyHint.textContent = (avail.length < OLY_SIZES.length)
    ? t("olyHintStir").replace("{n}", pool).replace("{s}", olySizeLabel(avail[0] || 0))
    : t("olyHintFull").replace("{n}", pool).replace("{s}", olySizeLabel(oly.size));
  el.olyStart.innerHTML = '<span class="emo" aria-hidden="true">🏆</span><span>' + esc(t("olyStart")) + '</span>';
  renderOlyHist();
}

function olyCardHTML(it) {
  return '<button class="oly-card" type="button" data-oly="' + esc(it.id) + '" aria-label="' +
    esc(t("olyPickAria").replace("{name}", nm(it.name))) + '">' +
    '<span class="oly-art">' + posterHTML(it, {cls:"oly-poster"}) + '</span>' +
    '<span class="oly-name">' + esc(nm(it.name)) + '</span>' +
    '<span class="oly-brand">' + esc(nm(it.brand)) + '</span>' +
    '<span class="oly-fmt">' + fmtPills(it, false) + '</span>' +
    '<span class="oly-desc">' + esc(nm(it.desc)) + '</span>' +
    '<span class="oly-pick">' + esc(t("olyPickHint")) + '</span></button>';
}

function renderOlyMatch() {
  if (!el.olyPlay) return;
  const players = oly.players;
  if (players.length < 2) return;
  const a = find(players[oly.match * 2]), b = find(players[oly.match * 2 + 1]);
  if (!a || !b) { oly.players = []; oly.winners = []; oly.result = null; renderOlympics(); return; }
  const matches = players.length / 2;
  const pct = Math.round((oly.match / matches) * 100);
  /* 키보드로 고른 경우 다음 경기의 첫 카드로 초점을 이어 준다 */
  const kb = !!(document.activeElement && el.olyPlay.contains && el.olyPlay.contains(document.activeElement) &&
    document.activeElement.matches && document.activeElement.matches(":focus-visible"));
  el.olyPlay.innerHTML =
    '<div class="oly-playhead">' +
      '<span class="oly-round">' + esc(olySizeLabel(players.length)) + '</span>' +
      '<span class="oly-catpill">' + esc(olyCatLabel(oly.cat)) + '</span>' +
      '<span class="oly-prog">' + esc(t("olyMatchOf").replace("{a}", oly.match + 1).replace("{b}", matches)) + '</span>' +
    '</div>' +
    '<div class="oly-bar" role="progressbar" aria-valuemin="0" aria-valuemax="100" aria-valuenow="' + pct +
      '" aria-label="' + esc(olySizeLabel(players.length)) + '"><i style="width:' + pct + '%"></i></div>' +
    '<div class="oly-vs">' + olyCardHTML(a) +
      '<span class="oly-vsbadge" aria-hidden="true">VS</span>' + olyCardHTML(b) + '</div>' +
    '<div class="oly-foot"><button class="oly-quit" type="button" data-olyquit>' + esc(t("olyQuit")) + '</button></div>';
  if (kb) {
    const c = $(".oly-card", el.olyPlay);
    if (c && c.focus) c.focus({preventScroll:true});
  }
}

function renderOlyWin() {
  if (!el.olyWin) return;
  const r = oly.result;
  const it = r ? find(r.winner) : null;
  if (!it) { el.olyWin.innerHTML = ""; return; }
  const top = AXES.map(ax => ({ax:ax, v:it.taste[ax.k]})).sort((x, y) => y.v - x.v)[0];
  const comment = t("olyWinComment").replace("{ax}", axName(top.ax)).replace("{v}", top.v)
    .replace("{n}", r.size - 1);
  const runner = r.runner ? find(r.runner) : null;
  el.olyWin.innerHTML =
    '<div class="oly-trophy" aria-hidden="true">🏆</div>' +
    '<p class="oly-wkicker">' + esc(t("olyWinKicker")) + '</p>' +
    '<div class="oly-winposter">' + posterHTML(it, {cls:"win-poster"}) + '</div>' +
    '<h3 class="oly-winname">' + esc(nm(it.name)) + '</h3>' +
    '<p class="oly-winbrand">' + esc(nm(it.brand)) + '</p>' +
    '<p class="oly-winmeta">' + esc(t("olyWinMeta").replace("{cat}", olyCatLabel(r.cat)).replace("{size}", olySizeLabel(r.size))) + '</p>' +
    '<p class="oly-wincomment">' + esc(comment) + '</p>' +
    '<div class="oly-acts">' +
      '<button class="btn btn-light" type="button" data-olydetail>' + esc(t("olyMore")) + '</button>' +
      '<button class="btn btn-ghost" type="button" data-olyagain>' + esc(t("olyAgain")) + '</button>' +
      '<button class="btn btn-ghost" type="button" data-olyother>' + esc(t("olyOther")) + '</button>' +
    '</div>' +
    (runner ? '<p class="oly-runner">' + esc(t("olyRunner").replace("{name}", nm(runner.name))) + '</p>' : '');
}

function renderOlympics() {
  if (!el.viewOlympics) return;
  el.olyTitle.textContent = t("olyTitle");
  el.olySub.textContent = t("olySub");
  el.olyNote.textContent = t("olyNote");
  const playing = oly.players.length >= 2 && !oly.result;
  const done = !!oly.result;
  el.olyHome.hidden = playing || done;
  el.olyPlay.hidden = !playing;
  el.olyWin.hidden = !done;
  if (playing) { el.olyWin.innerHTML = ""; renderOlyMatch(); }
  else if (done) { el.olyPlay.innerHTML = ""; renderOlyWin(); }
  else { el.olyPlay.innerHTML = ""; el.olyWin.innerHTML = ""; renderOlyHome(); }
}

/* ---------- actions: ramen olympics ---------- */
function startOly(cat, size) {
  const avail = olySizes(cat);
  let s = size;
  if (avail.indexOf(s) < 0) s = avail[0] || 0;
  if (!s) return;
  oly.cat = cat;
  oly.size = s;
  const pool = olyPool(cat).slice();
  for (let i = pool.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1));
    const tmp = pool[i]; pool[i] = pool[j]; pool[j] = tmp;
  }
  oly.players = pool.slice(0, s).map(r => r.id);
  oly.match = 0;
  oly.winners = [];
  oly.result = null;
  renderOlympics();
  window.scrollTo(0, 0);
}
function finishOly(winnerId) {
  const runner = oly.players.filter(id => id !== winnerId)[0] || null;
  const r = {winner:winnerId, runner:runner, cat:oly.cat, size:oly.size};
  const it = find(winnerId);
  if (it) {
    const list = olyHistory().slice();
    list.unshift({w:winnerId, n:{ko:it.name.ko, en:it.name.en}, c:oly.cat, s:oly.size, at:Date.now()});
    store.olympics.history = list.slice(0, 40);
    save();
    if (cloudLive()) cloudAddOlympic(list[0]);
  }
  oly.result = r;
  oly.players = [];
  oly.winners = [];
  oly.match = 0;
  if (el.toast) el.toast.classList.remove("show");
  renderOlympics();
}
function olyPick(id) {
  if (oly.result || oly.players.length < 2) return;
  const pair = oly.players.slice(oly.match * 2, oly.match * 2 + 2);
  if (pair.indexOf(id) < 0) return;
  const matches = oly.players.length / 2;
  const it = find(id);
  oly.winners.push(id);
  if (matches === 1) { finishOly(id); return; }
  const next = olySizeLabel(matches);
  if (oly.winners.length >= matches) {
    oly.players = oly.winners.slice();
    oly.winners = [];
    oly.match = 0;
  } else {
    oly.match++;
  }
  renderOlyMatch();
  if (it) toast(t("olyAdvance").replace("{name}", nm(it.name)).replace("{round}", next));
}
function quitOly() {
  oly.players = []; oly.winners = []; oly.match = 0; oly.result = null;
  renderOlympics();
  toast(t("olyQuitToast"));
}
function clearOlyHistory() {
  if (!olyHistory().length) return;
  if (!window.confirm(t("olyClearConfirm"))) return;
  store.olympics.history = [];
  save();
  if (cloudLive() && session) cloudClearOlympics();
  renderOlyHist();
  toast(t("olyCleared"));
}

/* ---------- render: detail sheet ---------- */
function priceBlockHTML(item) {
  const anyPrice = item.formats.some(f => !!item.price[f]);
  const fmtVals = item.formats.map(f => '<span class="cv">' + esc(t(f === "cup" ? "fmtCup" : "fmtBag")) +
    ' <b>' + (item.price[f] ? money(item.price[f]) : esc(t("priceUnknown"))) + '</b></span>').join("");
  let s = '<div class="price-card">';
  s += '<div class="conv"><div><div class="conv-k">' + esc(t("priceConv")) + '</div>' +
    '<div class="conv-fmt">' + fmtVals + '</div></div></div>';
  s += '<div class="rrp">' + INFO + '<p>' + esc(t(anyPrice ? "rrpNote" : "priceUnknownNote")) + '</p></div>';
  item.formats.forEach(f => {
    const offs = offersFor(item, f);
    if (!offs.length) return;
    s += '<div class="offers"><div class="conv-k" style="padding:4px 0 5px">' +
      esc(t(f === "cup" ? "fmtCup" : "fmtBag")) + ' · ' + esc(perUnit(f)) + ' ' + esc(t("unitSort")) + '</div>';
    offs.forEach((o, idx) => {
      s += '<a class="offer' + (idx === 0 ? " first" : "") + '" href="' + esc(o.url) + '" target="_blank" rel="noopener noreferrer">' +
        '<span class="off-site">' + esc(o.site) + '</span>' +
        '<span class="off-pack">' + esc(packLabel(o.count)) +
          (idx === 0 ? ' <span class="low-badge">' + esc(t("lowest")) + '</span>' : '') + '</span>' +
        '<span class="off-price"><b>' + money(o.unit) + '</b><span>' + esc(perUnit(f)) + ' · ' + money(o.price) + '</span></span>' +
        '<span class="off-go" aria-hidden="true">↗</span>' +
      '</a>';
    });
    s += '</div>';
  });
  s += '<p class="price-note">' + esc(t(isKO() ? "priceNote" : "priceNoteGl")) + '</p></div>';
  return s;
}
function tasteChips(tst) {
  if (!tst) return "";
  const top = AXES.map(ax => ({ax:ax, v:tst[ax.k]})).sort((a, b) => b.v - a.v).slice(0, 3);
  return '<span class="rv-taste">' + top.map(o =>
    '<span class="tchip">' + esc(axShort(o.ax)) + ' ' + o.v + '</span>').join("") + '</span>';
}
function rvHTML(r) {
  const mine = !r.base && !r.peer;
  const name = mine ? t("me") : r.u;
  const txt = mine ? r.t : nm(r.t);
  const stars = "★★★★★".slice(0, r.s) + '<span class="off">' + "★★★★★".slice(0, 5 - r.s) + '</span>';
  return '<div class="rv' + (mine ? " mine" : "") + '">' +
    '<span class="av">' + esc(String(name).slice(0, 1)) + '</span>' +
    '<span class="rv-main"><span class="rv-top"><span class="rv-name">' + esc(name) + '</span>' +
      '<span class="rv-stars">' + stars + '</span>' +
      '<span class="rv-spice">' + t("spice") + ' ' + r.sp + '</span>' +
      (mine ? '<button class="rv-del" type="button" data-del="' + esc(r.id) + '">' + t("delete") + '</button>' : '') +
    '</span>' + (txt ? '<span class="rv-txt">' + esc(txt) + '</span>' : '') +
    (mine ? tasteChips(r.taste) : '') + '</span></div>';
}
function formHTML(item) {
  return '<div class="form">' +
    '<h4>' + t("formTitle") + '</h4>' +
    '<div class="hint">' + esc(t("formHint")) + '</div>' +
    '<div class="f-row"><span class="f-label">' + t("starLbl") + '</span>' +
      '<span class="star-row">' + [1,2,3,4,5].map(i =>
        '<button class="star-btn" type="button" data-star="' + i + '" aria-label="' + i + esc(t("starUnit")) + '">★</button>'
      ).join("") + '</span></div>' +
    '<div class="f-row"><span class="f-label">' + t("spiceLbl") + '</span>' +
      '<span class="spice-row">' + [1,2,3,4,5].map(i =>
        '<button class="spice-btn" type="button" data-sp="' + i + '" aria-label="' + t("spice") + ' ' + i + '">' + FLAME + '</button>'
      ).join("") + '</span><span class="spice-val" id="spiceVal"></span></div>' +
    '<div class="f-row f-ctry"><span class="f-label">' + esc(t("rvCountry")) + '</span>' +
      '<select class="ctry-sel" id="rvCountry" aria-label="' + esc(t("rvCountry")) + '">' + ctryOptionsHTML(store.country) + '</select>' +
      '<span class="ctry-hint">' + esc(t("ctryHint")) + '</span></div>' +
    '<details class="tf"><summary>' + t("tfTitle") + '<span class="tf-hint">' + t("tfHint") + '</span>' + CHEV + '</summary>' +
      AXES.map(ax => '<div class="tf-row"><span class="tf-lab">' + esc(axName(ax)) + '</span>' +
        '<span class="dots">' + [1,2,3,4,5].map(v =>
          '<button class="dotb" type="button" data-t="' + ax.k + ':' + v + '" aria-label="' + esc(axName(ax)) + ' ' + v + '"></button>'
        ).join("") + '</span><span class="tf-val" id="tfv-' + ax.k + '"></span></div>').join("") +
    '</details>' +
    '<textarea class="ta" id="rvText" rows="2" maxlength="80" placeholder="' + esc(t("taPh")) + '"></textarea>' +
    '<div class="ta-foot"><span>' + esc(t("taFoot")) + '</span><span id="taCnt">0/80</span></div>' +
    '<button class="submit" type="button" id="submitReview" disabled>' + t("submit") + '</button>' +
    '<p class="note">' + esc(t("note")) + '</p>' +
  '</div>';
}
/* =========================================================
   같은 제품의 다른 형태(봉지·큰컵·소컵 등) 묶기
   이름에서 형태 단어를 뺀 키로 묶어, 상세 시트에서 바로 이동할 수 있게 한다.
   ========================================================= */
const FMT_WORDS = ["큰사발면","큰사발","큰컵","소컵","작은컵","사발면","사발","컵","용기","봉지","멀티팩","대형컵"];
function seriesKey(it) {
  let s = String(it.name.ko || "").replace(/\([^)]*\)/g, " ").replace(/\[[^\]]*\]/g, " ");
  FMT_WORDS.forEach(w => {
    s = s.split(" ").filter(tok => tok !== w).join(" ");
    if (s.endsWith(w) && s.length > w.length + 1) s = s.slice(0, -w.length);
  });
  return String(it.brand.ko || "") + "|" + s.replace(/\s+/g, "").toLowerCase();
}
const SERIES = (() => {
  const m = {};
  RAMEN.forEach(it => { const k = seriesKey(it); (m[k] = m[k] || []).push(it); });
  return m;
})();
function siblingItems(item) {
  const grp = SERIES[seriesKey(item)] || [];
  return grp.filter(x => x.id !== item.id).slice(0, 4);
}
function formLabelKey(it) {
  const s = it.name.ko || "";
  if (/큰사발/.test(s)) return "sibBigBowl";
  if (/소컵|작은컵/.test(s)) return "sibSmallCup";
  if (/큰컵|대형컵/.test(s)) return "sibBigCup";
  if (/사발/.test(s)) return "sibBowl";
  if (/용기|컵/.test(s)) return "fmtCup";
  if (/봉지/.test(s)) return "fmtBag";
  return it.formats.indexOf("cup") >= 0 ? "fmtCup" : "fmtBag";
}
function sibHTML(item) {
  const sibs = siblingItems(item);
  if (!sibs.length) return "";
  return '<div class="d-sib"><span class="d-sib-t">' + esc(t("sibTitle")) + '</span>' +
    sibs.map(x => '<button class="sib-chip" type="button" data-sib="' + x.id + '">' +
      '<span class="sib-f">' + esc(t(formLabelKey(x))) + '</span>' +
      '<span class="sib-n">' + esc(nm(x.name)) + '</span></button>').join("") + '</div>';
}
function renderSheet(keepDraft) {
  const item = find(openId);
  if (!item) return;
  const prevTa = keepDraft ? $("#rvText", el.sheetInner) : null;
  const draft = prevTa ? prevTa.value : "";
  const rs = allReviews(item), avg = avgOf(item), both = item.formats.length > 1;
  el.sheetInner.innerHTML =
    '<div class="d-hero">' +
      '<button class="d-close" type="button" data-close aria-label="' + esc(t("close")) + '">' + XICON + '</button>' +
      '<div class="d-poster">' + posterHTML(item) + '</div>' +
      '<div class="d-poster-meta">' +
        '<span>' + esc(nm(item.brand)) + '</span><span class="dot"></span>' +
        '<span>' + esc(item.posterUrl ? (isKO() && item.posterFrom ? item.posterFrom : t("posterMall")) : t("posterNone")) + '</span>' +
        '<button class="slot-btn" type="button" data-poster-slot>' + esc(t("posterSlot")) +
          '<span class="soon">SOON</span></button>' +
      '</div>' +
      '<div class="d-head">' +
        '<h2 id="dTitle">' + esc(nm(item.name)) + '</h2>' +
        (altName(item) ? '<p class="d-en">' + esc(altName(item)) + '</p>' : '') +
        '<div class="d-forms">' + fmtPills(item, true) + '</div>' +
        (both ? '<span class="d-forms-note">' + esc(t("fmtBothNote")) + '</span>' : '') +
        sibHTML(item) +
        '<div class="d-badges">' +
          (isNewItem(item) ? '<span class="tag tag-new">' + esc(t("badgeNew")) + '</span>' : '') +
          (item.releasedAt ? '<span class="tag tag-date">' + esc(t("releasedOn").replace("{d}", fmtReleased(item.releasedAt))) + '</span>' : '') +
          (item.user ? '<span class="tag tag-user">' + esc(t("userTag")) + '</span>' : '') +
          cookTipHTML(item) +
          nutriTagHTML(item) +
          '<span class="tag tag-brand">' + esc(nm(item.brand)) + '</span>' +
          '<span class="tag tag-cat">' + esc(t(CAT[item.cat])) + '</span>' +
        '</div>' +
        '<div class="d-t5">' + t5SheetBtn(item) + eatSheetBtn(item) + favSheetBtn(item) + shareSheetBtn(item) + '</div>' +
        '<div class="d-rate">' + starRow(avg) + '<span class="num">' + fm(avg) + '</span>' +
          '<span style="color:#D5D8DE">·</span><span>' + rs.length + t("reviewUnit") + '</span></div>' +
      '</div>' +
    '</div>' +
    '<div class="d-body">' +
      '<p class="d-desc">' + esc(nm(item.desc)) + '</p>' +
      '<h3 class="sec-t">' + t("points") + '</h3>' +
      '<ul class="points">' + nm(item.points).map(p => '<li>' + esc(p) + '</li>').join("") + '</ul>' +
      '<h3 class="sec-t">' + t("taste") + '</h3>' +
      '<div id="tasteWrap">' + tasteHTML(item) + '</div>' +
      '<h3 class="sec-t">' + t("price") + '</h3>' +
      '<div id="priceWrap">' + priceBlockHTML(item) + '</div>' +
      simHTML(item) +
      lighterHTML(item) +
      '<h3 class="sec-t">' + t("reviews") + ' <span class="num">' + rs.length + '</span></h3>' +
      '<div class="rvs">' + rs.map(rvHTML).join("") + '</div>' +
      formHTML(item) +
      '<div class="global" data-global role="button" tabindex="0">' +
        '<span class="globe">' + GLOBE + '</span>' +
        '<span class="g-txt"><span class="g-t">' + esc(t("globalTitle")) + '</span>' +
          '<span class="g-s">' + esc(t("globalSub")) + '</span></span>' +
        '<span class="soon">SOON</span>' +
      '</div>' +
    '</div>';
  paintForm();
  const ta = $("#rvText", el.sheetInner);
  if (ta) {
    if (draft) {
      ta.value = draft;
      const tc = $("#taCnt", el.sheetInner);
      if (tc) tc.textContent = draft.length + "/80";
    }
    ta.addEventListener("input", () => { $("#taCnt").textContent = ta.value.length + "/80"; });
  }
}
function t5SheetBtn(item) {
  const r = top5Rank(item.id);
  return '<button class="t5-sheetbtn' + (r ? " on" : "") + '" type="button" data-t5toggle="' + item.id +
    '" aria-pressed="' + (r ? "true" : "false") + '"><span class="st">★</span>' +
    esc(r ? t("t5SheetAt").replace("{n}", r) : t("t5SheetAdd")) + '</button>';
}
function eatSheetBtn(item) {
  const on = isEaten(item.id);
  return '<button class="eat-sheetbtn' + (on ? " on" : "") + '" type="button" data-eat="' + item.id +
    '" aria-pressed="' + (on ? "true" : "false") + '"><span class="ck" aria-hidden="true">✓</span>' +
    esc(t(on ? "eatBtnOn" : "eatBtn")) + '</button>';
}
function toggleEat(id) {
  if (!find(id)) return;
  if (EAT[id]) delete EAT[id];
  else EAT[id] = 1;
  saveEat();
  renderList();
  if (openId === id) renderSheet(true);
  toast(t(EAT[id] ? "eatSaved" : "eatRemoved"));
}
function favSheetBtn(item) {
  const on = isFav(item.id);
  return '<button class="fav-sheetbtn' + (on ? " on" : "") + '" type="button" data-fav="' + item.id +
    '" aria-pressed="' + (on ? "true" : "false") + '">' + HEART + esc(t(on ? "favBtnOn" : "favBtn")) + '</button>';
}
/* v24: 상세 시트 공유 링크. ?ramen=<id> 딥링크로 열면 그 라면 상세가 바로 열린다. */
function shareURL(id) {
  try {
    const base = (typeof location !== "undefined" && location && location.origin && location.pathname)
      ? location.origin + location.pathname : "https://ten-gilt-86.vercel.app/";
    return base + "?lang=" + encodeURIComponent(store.lang) + "&ramen=" + encodeURIComponent(id);
  } catch (e) { return "?ramen=" + encodeURIComponent(id); }
}
function shareSheetBtn(item) {
  return '<button class="t5-sheetbtn share-sheetbtn" type="button" data-share="' + item.id +
    '" aria-label="' + esc(t("shareCopy")) + '">' + LINKICON + esc(t("shareBtn")) + '</button>';
}
function copyText(txt) {
  try {
    if (typeof navigator !== "undefined" && navigator && navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(txt);
      return true;
    }
  } catch (e) {}
  try {
    if (typeof document !== "undefined" && document && document.createElement && document.body && document.execCommand) {
      const ta = document.createElement("textarea");
      ta.value = txt;
      ta.setAttribute("readonly", "");
      ta.style.position = "fixed";
      ta.style.opacity = "0";
      document.body.appendChild(ta);
      ta.select();
      const ok = document.execCommand("copy");
      document.body.removeChild(ta);
      return !!ok;
    }
  } catch (e) {}
  return false;
}
function shareItem(id) {
  if (!find(id)) return;
  const url = shareURL(id);
  const ok = copyText(url);
  toast(ok ? t("shareCopied") : t("shareManual").replace("{url}", url));
}
/* v25: ‘오늘 뭐 먹지?’ 결과와 나만의 TOP 5를 글로 공유한다. */
function siteBase() {
  try {
    return (typeof location !== "undefined" && location && location.origin && location.pathname)
      ? location.origin + location.pathname : "https://ten-gilt-86.vercel.app/";
  } catch (e) { return "https://ten-gilt-86.vercel.app/"; }
}
function pickShareText() {
  const it = find(ui.pk.id);
  if (!it) return "";
  const best = cheapest(it);
  const lines = [t("pkShareHead").replace("{name}", nm(it.name)),
    nm(it.brand) + " · " + t(CAT[it.cat]) + " · " + t("spice") + " " + it.taste.heat + "/5" +
      (best ? " · " + money(best.unit) + "/" + unitShort(best.fmt) : ""),
    shareURL(it.id)];
  return lines.join("\n");
}
function t5ShareText() {
  const list = top5List();
  if (!list.length) return "";
  const lines = [t("t5ShareHead")];
  list.forEach((id, i) => { const it = find(id); if (it) lines.push((i + 1) + ". " + nm(it.name) + " (" + nm(it.brand) + ")"); });
  lines.push(siteBase());
  return lines.join("\n");
}
function shareTextNow(txt) {
  if (!txt) return;
  const ok = copyText(txt);
  toast(ok ? t("shareCopied") : t("shareManual").replace("{url}", txt));
}
function toggleFav(id) {
  if (!find(id)) return;
  if (FAV[id]) delete FAV[id];
  else FAV[id] = 1;
  saveFav();
  renderList();
  if (openId === id) renderSheet(true);
  toast(t(FAV[id] ? "favSaved" : "favRemoved"));
}
function paintForm() {
  $$("[data-star]", el.sheetInner).forEach(b => { b.classList.toggle("on", Number(b.dataset.star) <= ui.form.stars); });
  $$("[data-sp]", el.sheetInner).forEach(b => { b.classList.toggle("on", Number(b.dataset.sp) <= ui.form.spice); });
  const sv = $("#spiceVal", el.sheetInner);
  if (sv) sv.textContent = ui.form.spice + "/5";
  $$("[data-t]", el.sheetInner).forEach(b => {
    const parts = String(b.dataset.t).split(":");
    const ax = parts[0], v = Number(parts[1]);
    b.classList.toggle("on", !!ui.form.taste && v <= ui.form.taste[ax]);
  });
  AXES.forEach(ax => {
    const v = $("#tfv-" + ax.k, el.sheetInner);
    if (v) v.textContent = ui.form.taste ? ui.form.taste[ax.k] : "-";
  });
  const sub = $("#submitReview", el.sheetInner);
  if (sub) sub.disabled = ui.form.stars < 1;
}
function refreshTaste() {
  const item = find(openId);
  if (!item) return;
  const b = ui.compareId ? find(ui.compareId) : null;
  const c = $("#chartWrap", el.sheetInner);
  if (c) c.innerHTML = radarSVG(item.taste, b ? b.taste : null);
  const tw = $("#tblWrap", el.sheetInner);
  if (tw) tw.innerHTML = cmpTableHTML(item, b);
  const lg = $("#legendB", el.sheetInner);
  if (lg) lg.innerHTML = '<i></i>' + esc(b ? shortName(nm(b.name)) : t("legendB"));
  const ce = $("#cmpEmpty", el.sheetInner);
  if (ce) ce.hidden = !!b;
}

/* ---------- open / close ---------- */
function openDetail(id) {
  const item = find(id);
  if (!item) return;
  openId = id;
  pushRecent(id);
  lastFocus = document.activeElement;
  ui.compareId = "";
  ui.form = {stars:0, spice:item.taste.heat, taste:tasteCopy(item.taste), base:tasteCopy(item.taste), touched:false};
  renderSheet();
  el.sheet.classList.add("open");
  el.sheet.setAttribute("aria-hidden", "false");
  syncScrollLock();
  el.sheetInner.scrollTop = 0;
  const c = $(".d-close", el.sheetInner);
  if (c) c.focus({preventScroll:true});
}
function closeDetail() {
  el.sheet.classList.remove("open");
  el.sheet.setAttribute("aria-hidden", "true");
  openId = null;
  syncScrollLock();
  if (lastFocus && lastFocus.focus) lastFocus.focus({preventScroll:true});
  lastFocus = null;
}

/* ---------- actions ---------- */
function toast(msg) {
  el.toast.textContent = msg;
  el.toast.classList.add("show");
  clearTimeout(toastTimer);
  toastTimer = setTimeout(() => el.toast.classList.remove("show"), 1900);
}
function submitReview() {
  const item = find(openId);
  if (!item || ui.form.stars < 1) return;
  const ta = $("#rvText", el.sheetInner);
  const text = (ta ? ta.value : "").trim().slice(0, 80);
  const list = mineOf(item.id).slice();
  const heat = ui.form.taste ? ui.form.taste.heat : ui.form.spice;
  const rec = {id:"m" + Date.now().toString(36), s:ui.form.stars, sp:heat, t:text, country:store.country, at:Date.now()};
  if (tasteDiffers(ui.form.taste, ui.form.base)) rec.taste = tasteCopy(ui.form.taste);
  list.unshift(rec);
  store.reviews[item.id] = list;
  save();
  cloudUpsertReview(item.id, rec);
  ui.form = {stars:0, spice:item.taste.heat, taste:tasteCopy(item.taste), base:tasteCopy(item.taste), touched:false};
  renderSheet();
  renderList();
  renderRank();
  renderPrice();
  const rvs = $(".rvs", el.sheetInner);
  if (rvs) {
    const top = rvs.getBoundingClientRect().top - el.sheetInner.getBoundingClientRect().top + el.sheetInner.scrollTop - 16;
    el.sheetInner.scrollTo({top:Math.max(0, top), behavior:"smooth"});
  }
  toast(t("thanks"));
}
function deleteReview(rid) {
  const item = find(openId);
  if (!item) return;
  if (!window.confirm(t("delConfirm"))) return;
  store.reviews[item.id] = mineOf(item.id).filter(r => r.id !== rid);
  save();
  cloudDeleteReview(rid);
  renderSheet();
  renderList();
  renderRank();
  renderPrice();
  toast(t("delDone"));
}
/* ---------- actions: my top 5 ---------- */
function afterTop5() {
  renderTop5();
  renderTop5Badge();
  renderRank();
  renderList();
  if (openId) renderSheet(true);
}
function t5Set(list, msg) {
  store.top5 = list.slice(0, 5);
  save();
  cloudSaveTop5(store.top5);
  afterTop5();
  if (msg) toast(msg);
}
function addTop5(id) {
  const item = find(id);
  if (!item) return;
  const list = top5List();
  if (list.indexOf(id) >= 0) { toast(t("t5Already")); return; }
  if (list.length >= 5) { toast(t("t5Full")); return; }
  list.push(id);
  t5Set(list, t("t5Picked").replace("{name}", nm(item.name)).replace("{n}", list.length));
}
function removeTop5(id) {
  const item = find(id);
  const list = top5List(), i = list.indexOf(id);
  if (!item || i < 0) return;
  list.splice(i, 1);
  t5Set(list, t("t5Removed").replace("{name}", nm(item.name)));
}
function moveTop5(id, dir) {
  const list = top5List(), i = list.indexOf(id), j = i + dir;
  if (i < 0 || j < 0 || j >= list.length) return;
  const swap = list[i]; list[i] = list[j]; list[j] = swap;
  t5Set(list, t("t5Moved"));
}
function toggleTop5(id) {
  if (top5Rank(id)) removeTop5(id);
  else addTop5(id);
}
function clearTop5() {
  if (!top5List().length) return;
  if (!window.confirm(t("t5ClearConfirm"))) return;
  t5Set([], t("t5Cleared"));
}
function saveTop5() {
  save();
  afterTop5();
  toast(t("t5Saved"));
}
function openTop5Picker() {
  if (top5List().length >= 5) { toast(t("t5Full")); return; }
  el.t5Picker.hidden = false;
  ui.t5q = "";
  if (el.t5q) el.t5q.value = "";
  renderTop5Picker();
  if (el.t5q && el.t5q.focus) el.t5q.focus();
}
function closeTop5Picker() {
  el.t5Picker.hidden = true;
  ui.t5q = "";
}
function shuffleHero() {
  if (shuffling) return;
  shuffling = true;
  pickHero();
  let n = 0;
  const iv = setInterval(() => {
    const r = RAMEN[Math.floor(Math.random() * RAMEN.length)];
    el.heroName.textContent = nm(r.name);
    el.heroName.style.opacity = "0.5";
    if (++n >= 7) {
      clearInterval(iv);
      shuffling = false;
      el.heroName.style.opacity = "1";
      renderHero();
      toast(t("picked"));
    }
  }, 70);
}
function setLang(l) {
  if (LANG_CODES.indexOf(l) < 0) return;
  if (store.lang === l) { ui.langOpen = false; renderLangUI(); return; }
  store.lang = l;
  /* 아직 직접 고른 적이 없으면 접속 언어에 맞춰 내 국가도 따라간다 */
  if (!store.countryPicked) store.country = guessCountry();
  save();
  syncLangURL();
  ui.langOpen = false;
  renderChrome();
  renderChips();
  renderHero();
  renderList();
  renderRecent();
  renderSearchHist();
  renderRank();
  renderPetition();
  renderPrice();
  renderTop5();
  renderOlympics();
  if (el.t5Picker && !el.t5Picker.hidden) renderTop5Picker();
  if (openId) renderSheet();
  renderAccount();
  if (el.reportSheet && el.reportSheet.classList.contains("open")) renderReport();
  if (el.authSheet && el.authSheet.classList.contains("open")) renderAuth();
  if (el.adminSheet && el.adminSheet.classList.contains("open")) renderAdminShell();
}
function detectLang() {
  try {
    const nav = (typeof navigator !== "undefined" && navigator) ? String(navigator.language || "").toLowerCase() : "";
    const two = nav.slice(0, 2);
    if (LANG_CODES.indexOf(two) >= 0) return two;
  } catch (e) {}
  return "ko";
}
function langFromQuery() {
  try {
    const s = (typeof location !== "undefined" && location && location.search) ? String(location.search) : "";
    if (!s) return null;
    const q = /[?&]lang=([A-Za-z-]+)/.exec(s);
    if (!q) return null;
    const v = String(q[1]).toLowerCase().slice(0, 2);
    return LANG_CODES.indexOf(v) >= 0 ? v : null;
  } catch (e) { return null; }
}
function ramenFromQuery() {
  try {
    const s = (typeof location !== "undefined" && location && location.search) ? String(location.search) : "";
    if (!s) return null;
    const q = /[?&]ramen=([A-Za-z0-9_-]+)/.exec(s);
    if (!q) return null;
    const id = q[1];
    return find(id) ? id : null;
  } catch (e) { return null; }
}
function syncLangURL() {
  try {
    if (typeof history === "undefined" || !history || !history.replaceState) return;
    if (typeof location === "undefined" || !location) return;
    const parts = String(location.search || "").replace(/^\?/, "").split("&")
      .filter(p => p && p.indexOf("lang=") !== 0);
    parts.push("lang=" + store.lang);
    history.replaceState(null, "", location.pathname + "?" + parts.join("&") + (location.hash || ""));
  } catch (e) {}
}
function setTab(tab) {
  if (["dex", "rank", "price", "top5", "petition", "olympics"].indexOf(tab) < 0) return;
  ui.tab = tab;
  $$("[data-tab]").forEach(b => {
    const on = b.dataset.tab === tab;
    b.classList.toggle("on", on);
    b.setAttribute("aria-selected", on ? "true" : "false");
  });
  el.viewDex.hidden = tab !== "dex";
  el.viewRank.hidden = tab !== "rank";
  el.viewPrice.hidden = tab !== "price";
  el.viewTop5.hidden = tab !== "top5";
  el.viewPetition.hidden = tab !== "petition";
  el.viewOlympics.hidden = tab !== "olympics";
  if (tab !== "top5") closeTop5Picker();
  if (tab === "petition") renderPetition();
  if (tab === "olympics") renderOlympics();
  window.scrollTo(0, 0);
}


/* ---------- 2종 비교 (v22) ---------- */
const cmpState = { ids: [] };
function cmpHas(id) { return cmpState.ids.indexOf(id) >= 0; }
function toggleCmp(id) {
  if (!find(id)) return;
  const i = cmpState.ids.indexOf(id);
  if (i >= 0) cmpState.ids.splice(i, 1);
  else if (cmpState.ids.length < 2) cmpState.ids.push(id);
  else { toast(t("cmpFull")); return; }
  renderCmpTray();
  renderList();
}
function cmpTrayEl() {
  let d = document.getElementById("cmpTray");
  if (!d) {
    d = document.createElement("div");
    d.id = "cmpTray";
    if (d.setAttribute) d.setAttribute("id", "cmpTray");
    d.className = "cmp-tray";
    if (d.setAttribute) d.setAttribute("class", "cmp-tray");
    document.body.appendChild(d);
  }
  return d;
}
function renderCmpTray() {
  const d = cmpTrayEl();
  const items = cmpState.ids.map(find).filter(Boolean);
  if (!items.length) { d.classList.remove("show"); d.innerHTML = ""; return; }
  const chips = items.map(it =>
    '<button class="cmp-chip" type="button" data-cmpdel="' + it.id + '">' + esc(shortName(nm(it.name))) +
    ' <span aria-hidden="true">✕</span></button>').join("");
  d.innerHTML =
    '<span class="cmp-lead">⇄ ' + esc(t("cmpBar")) + ' <b>' + items.length + '/2</b></span>' + chips +
    '<button class="cmp-go" type="button" data-cmpopen="1"' + (items.length < 2 ? " disabled" : "") + '>' +
    esc(t("cmpOpen")) + '</button>' +
    '<button class="cmp-reset" type="button" data-cmpclear="1" aria-label="' + esc(t("cmpClear")) + '">✕</button>';
  d.classList.add("show");
}
function cmpModalEl() {
  let d = document.getElementById("cmpModal");
  if (!d) {
    d = document.createElement("div");
    d.id = "cmpModal";
    if (d.setAttribute) d.setAttribute("id", "cmpModal");
    d.className = "cmp-modal";
    if (d.setAttribute) d.setAttribute("class", "cmp-modal");
    d.innerHTML = '<div class="cmp-card" role="dialog" aria-modal="true"></div>';
    d.addEventListener("click", e => {
      if (e.target === d || e.target.closest("[data-cmpclose]")) closeCmpModal();
    });
    document.body.appendChild(d);
  }
  return d;
}
function closeCmpModal() {
  const d = document.getElementById("cmpModal");
  if (d) d.classList.remove("open");
}
function cmpPrice(it) {
  const p = it.price || {};
  const out = [];
  if (p.bag) out.push(money(p.bag) + "/" + esc(unitShort("bag")));
  if (p.cup) out.push(money(p.cup) + "/" + esc(unitShort("cup")));
  return out.length ? out.join(" · ") : "";
}
/* ---------- 비교 우세 표시 (v28) ----------
   두 라면을 나란히 놓으면 항목마다 어느 쪽이 나은지 표를 칠해 준다.
   칼로리·나트륨은 포장에 적힌 제품 1개 기준 값이라 두 제품 모두 값이 있을 때만
   같은 기준끼리 견준다. 가격은 두 제품에 공통으로 있는 형태(봉지/컵)의
   최저가끼리만 비교해, 형태가 다른 값을 섞어 싸다고 말하지 않는다. */
function cmpPairWin(va, vb, lower) {
  if (va === null || vb === null || va === undefined || vb === undefined) return null;
  if (va === vb) return null;
  return (lower ? va < vb : va > vb) ? "a" : "b";
}
function cmpCommonPrice(a, b) {
  const common = (a.formats || []).filter(f => (b.formats || []).indexOf(f) >= 0);
  let best = null;
  common.forEach(f => {
    const oa = bestOffer(a, f), ob = bestOffer(b, f);
    if (!oa || !ob) return;
    if (!best || (oa.unit + ob.unit) < (best[1] + best[2])) best = [f, oa.unit, ob.unit];
  });
  return best;
}
function openCmpModal() {
  const a = find(cmpState.ids[0]), b = find(cmpState.ids[1]);
  if (!a || !b) { toast(t("cmpPick")); return; }
  const pair = [a, b];
  const head = pair.map(it =>
    '<th><span class="cmp-shot">' + posterHTML(it, {cls:"cmp-poster"}) + '</span>' +
    '<span class="cmp-name">' + esc(nm(it.name)) + '</span>' +
    '<span class="cmp-brand">' + esc(nm(it.brand)) + '</span></th>').join("");
  const wins = {a:0, b:0};
  const row = (label, fn, side) => {
    if (side === "a") wins.a++; else if (side === "b") wins.b++;
    return '<tr><th scope="row">' + esc(t(label)) + '</th>' +
      pair.map((it, i) => '<td' + (side && side === (i ? "b" : "a") ? ' class="cmp-better"' : '') + '>' + fn(it) + '</td>').join("") + '</tr>';
  };
  const na = '<span class="cmp-na">' + esc(t("cmpNone")) + '</span>';
  const pr = cmpCommonPrice(a, b);
  const nutA = nutriOf(a) || {}, nutB = nutriOf(b) || {};
  const kcalA = nutA.kcal === undefined ? null : nutA.kcal;
  const kcalB = nutB.kcal === undefined ? null : nutB.kcal;
  const naA = nutA.na === undefined ? null : nutA.na;
  const naB = nutB.na === undefined ? null : nutB.na;
  const rows = [
    row("cmpRowBrand", it => esc(nm(it.brand))),
    row("cmpRowCat", it => esc(t(CAT[it.cat]))),
    row("cmpRowForm", it => it.formats.map(f => esc(unitShort(f))).join(" · ")),
    row("cmpRowPrice", it => { const v = cmpPrice(it); return v || na; },
        pr ? cmpPairWin(pr[1], pr[2], true) : null),
    row("cmpRowKcal", it => { const n = nutriOf(it); return n && n.kcal ? n.kcal + " kcal" : na; },
        cmpPairWin(kcalA, kcalB, true)),
    row("cmpRowNa", it => { const n = nutriOf(it); return n && n.na ? n.na + " mg" : na; },
        cmpPairWin(naA, naB, true)),
    row("cmpRowHeat", it => '<span class="heats">' + flames(it.taste.heat) + '</span> <small>' + it.taste.heat + '/5</small>',
        cmpPairWin(a.taste.heat, b.taste.heat, false)),
    row("cmpRowScore", it => '★' + fm(avgOf(it)), cmpPairWin(avgOf(a), avgOf(b), false)),
    row("cmpRowReview", it => String(allReviews(it).length))
  ].join("");
  const tally = '<p class="cmp-sum">' + esc(t("cmpWinTally").replace("{a}", wins.a).replace("{b}", wins.b)) +
    '<span class="cmp-hint">' + esc(t("cmpWinHint")) + '</span></p>';
  cmpModalEl().querySelector(".cmp-card").innerHTML =
    '<div class="cmp-head"><h3>' + esc(t("cmpTitle")) + '</h3>' +
    '<button class="cmp-close" type="button" data-cmpclose="1" aria-label="' + esc(t("cmpClose")) + '">✕</button></div>' +
    '<table class="cmp-table"><thead><tr><th></th>' + head + '</tr></thead><tbody>' + rows + '</tbody></table>' + tally;
  cmpModalEl().classList.add("open");
}

/* ---------- 내 라면 취향 요약 (v23) ----------
   먹어봤어요(EAT)·찜(FAV)에 남긴 기록만 모아 제조사·형태·평균 맵기·평균 칼로리·
   입맛의 중심 축을 내고, 아직 표시하지 않은 라면 중 취향 벡터에 가까운 3종을 권한다. */
function tasteIds() {
  const out = [];
  RAMEN.forEach(r => { if (EAT[r.id] || FAV[r.id]) out.push(r.id); });
  return out;
}
function tasteStats() {
  const ids = tasteIds();
  const items = ids.map(find).filter(Boolean);
  if (items.length < 3) return null;
  const brandN = {}, formN = {bag:0, cup:0}, catN = {};
  let heat = 0, kcal = 0, kcalN = 0;
  const vec = {};
  AXES.forEach(a => { vec[a.k] = 0; });
  items.forEach(it => {
    brandN[it.brand.ko] = (brandN[it.brand.ko] || 0) + 1;
    (it.formats || []).forEach(f => { if (formN[f] !== undefined) formN[f]++; });
    catN[it.cat] = (catN[it.cat] || 0) + 1;
    heat += it.taste.heat || 0;
    const n = nutriOf(it);
    if (n && n.kcal) { kcal += n.kcal; kcalN++; }
    AXES.forEach(a => { vec[a.k] += (it.taste[a.k] || 0); });
  });
  const brand = Object.keys(brandN).sort((a, b) => brandN[b] - brandN[a] || a.localeCompare(b, "ko"))[0];
  const form = formN.cup > formN.bag ? "cup" : "bag";
  const cat = Object.keys(catN).sort((a, b) => catN[b] - catN[a] || a.localeCompare(b))[0] || "soup";
  let topAxis = AXES[0], topVal = -1;
  AXES.forEach(a => { const v = vec[a.k] / items.length; if (v > topVal) { topVal = v; topAxis = a; } });
  const seen = {};
  ids.forEach(id => { seen[id] = 1; });
  const recs = RAMEN.filter(r => !seen[r.id])
    .map(r => {
      let d = 0;
      AXES.forEach(a => { const df = (r.taste[a.k] || 0) - vec[a.k] / items.length; d += df * df; });
      if (r.brand.ko === brand) d -= 0.7;
      return { r:r, d:d };
    })
    .sort((x, y) => x.d - y.d)
    .slice(0, 3)
    .map(x => x.r);
  return { n:items.length, brand:brand, form:form, cat:cat, heat:heat / items.length,
           kcal: kcalN ? Math.round(kcal / kcalN) : null, axis:topAxis, recs:recs };
}
function tasteModalEl() {
  let d = document.getElementById("tasteModal");
  if (!d) {
    d = document.createElement("div");
    d.id = "tasteModal";
    if (d.setAttribute) d.setAttribute("id", "tasteModal");
    d.className = "cmp-modal";
    if (d.setAttribute) d.setAttribute("class", "cmp-modal");
    d.innerHTML = '<div class="cmp-card taste-card" role="dialog" aria-modal="true"></div>';
    d.addEventListener("click", e => {
      const rec = e.target.closest("[data-trec]");
      if (rec) {
        e.stopPropagation();
        closeTasteModal();
        openDetail(rec.dataset.trec);
        return;
      }
      if (e.target.closest("[data-tastepick]")) {
        e.stopPropagation();
        closeTasteModal();
        applyTastePick();
        return;
      }
      if (e.target === d || e.target.closest("[data-tasteclose]")) closeTasteModal();
    });
    document.body.appendChild(d);
  }
  return d;
}
function closeTasteModal() {
  const d = document.getElementById("tasteModal");
  if (d) d.classList.remove("open");
}
function axisLabel(a) {
  if (!a || !a.n) return "";
  return nm(a.n);
}
function openTaste() {
  const s = tasteStats();
  const card = tasteModalEl().querySelector(".taste-card");
  if (!s) {
    card.innerHTML = '<div class="cmp-head"><h3>' + esc(t("tasteTitle")) + '</h3>' +
      '<button class="cmp-close" type="button" data-tasteclose="1" aria-label="' + esc(t("cmpClose")) + '">✕</button></div>' +
      '<p class="taste-empty">' + esc(t("tasteNeed")) + '</p>';
    tasteModalEl().classList.add("open");
    return;
  }
  const na = '<span class="cmp-na">' + esc(t("tasteNone")) + '</span>';
  const tiles = [
    ['tasteBrand', esc(nm({ko:s.brand, en:(RAMEN.filter(r => r.brand.ko === s.brand)[0] || {brand:{en:s.brand}}).brand.en}))],
    ['tasteForm', esc(t(s.form === "cup" ? "fmtCup" : "fmtBag"))],
    ['tasteHeat', '<span class="heats">' + flames(Math.round(s.heat)) + '</span> <small>' + fm(s.heat) + '/5</small>'],
    ['tasteKcal', s.kcal ? s.kcal + " kcal" : na],
    ['tasteFlavor', esc(axisLabel(s.axis))]
  ].map(x => '<div class="t-tile"><b>' + esc(t(x[0])) + '</b><span>' + x[1] + '</span></div>').join("");
  const recCards = s.recs.map(r =>
    '<button class="t-rec" type="button" data-trec="' + r.id + '">' +
    '<span class="t-rec-shot">' + posterHTML(r, {cls:"t-rec-poster"}) + '</span>' +
    '<span class="t-rec-name">' + esc(nm(r.name)) + '</span>' +
    '<span class="t-rec-brand">' + esc(nm(r.brand)) + '</span>' +
    '<span class="t-rec-heat"><span class="heats">' + flames(r.taste.heat) + '</span></span></button>').join("");
  card.innerHTML =
    '<div class="cmp-head"><h3>' + esc(t("tasteTitle")) + '</h3>' +
    '<button class="cmp-close" type="button" data-tasteclose="1" aria-label="' + esc(t("cmpClose")) + '">✕</button></div>' +
    '<p class="taste-based">' + esc(t("tasteBased").replace("{n}", s.n)) + '</p>' +
    '<div class="t-grid">' + tiles + '</div>' +
    '<div class="t-rec-head"><b>' + esc(t("tasteRec")) + '</b><span>' + esc(t("tasteRecSub")) + '</span></div>' +
    '<div class="t-recs">' + recCards + '</div>' +
    '<div class="t-pick-wrap"><button class="btn btn-light t-pick-btn" type="button" data-tastepick="1">' +
      esc(t("tastePick")) + '</button><span class="t-pick-sub">' + esc(t("tastePickSub")) + '</span></div>';
  tasteModalEl().classList.add("open");
}

/* v26: 취향 요약 → 오늘 뭐 먹지? 조건 자동 설정 후 한 종 뽑기 */
function applyTastePick() {
  const s = tasteStats();
  if (!s) return;
  ui.pk.cat = s.cat || "any";
  ui.pk.fmt = s.form;
  ui.pk.heat = s.heat < 2.5 ? "mild" : (s.heat < 3.5 ? "mid" : "hot");
  ui.pk.unseen = true;
  ui.pk.recent = false;
  if (ui.tab !== "dex") setTab("dex");
  rollPicker();
  if (el.picker && el.picker.scrollIntoView) el.picker.scrollIntoView({block:"start"});
}

/* ---------- events ---------- */
function wire() {
  document.addEventListener("click", e => {
    if (e.target.closest("#langCur")) {
      ui.langOpen = !ui.langOpen;
      renderLangUI();
      return;
    }
    if (ui.langOpen && !e.target.closest("#langWrap")) {
      ui.langOpen = false;
      renderLangUI();
    }
    const langBtn = e.target.closest("[data-lang]");
    if (langBtn) { setLang(langBtn.dataset.lang); return; }

    const tasteBtn = e.target.closest("[data-taste]");
    if (tasteBtn) { openTaste(); return; }

    const ctryBtn = e.target.closest("[data-ctry]");
    if (ctryBtn) { setRankCountry(ctryBtn.dataset.ctry); return; }

    const tabBtn = e.target.closest("[data-tab]");
    if (tabBtn) { setTab(tabBtn.dataset.tab); return; }

    const periodBtn = e.target.closest("[data-period]");
    if (periodBtn) {
      if (ui.rankCat === "spicy") return;   /* 맵기 순에서는 기간을 쓰지 않음 */
      ui.rankPeriod = periodBtn.dataset.period;
      renderRank();
      return;
    }

    const catBtn = e.target.closest("[data-rankcat]");
    if (catBtn) { setRankCat(catBtn.dataset.rankcat); return; }

    const cheerBtn = e.target.closest("[data-cheer]");
    if (cheerBtn) { toggleCheer(cheerBtn.dataset.cheer); return; }
    const memoBtn = e.target.closest("[data-memo]");
    if (memoBtn) { openPetMemo(memoBtn.dataset.memo); return; }
    const petSend = e.target.closest("[data-petsend]");
    if (petSend) { savePetMemo(petSend.dataset.petsend); return; }

    const fmtBtn = e.target.closest("[data-fmt]");
    if (fmtBtn) { ui.priceFmt = fmtBtn.dataset.fmt; renderPrice(); return; }

    const shareBtn = e.target.closest("[data-share]");
    if (shareBtn) { shareItem(shareBtn.dataset.share); return; }

    const pkShare = e.target.closest("[data-pkshare]");
    if (pkShare) { shareTextNow(pickShareText()); return; }

    const t5Share = e.target.closest("[data-t5share]");
    if (t5Share) { shareTextNow(t5ShareText()); return; }

    const pband = e.target.closest("[data-pband]");
    if (pband) {
      ui.priceBand = pband.dataset.pband;
      renderPriceBands();
      renderList();
      return;
    }

    const chip = e.target.closest("[data-filter]");
    if (chip) {
      ui.filter = chip.dataset.filter;
      /* 맵기 순 칩은 자체적으로 정렬하므로 정렬 선택은 기본으로 돌린다 */
      if (ui.filter === "hot" && ui.sort !== "default") { ui.sort = "default"; renderSort(); }
      renderChips();
      renderList();
      return;
    }

    const brandBtn = e.target.closest("[data-brand]");
    if (brandBtn) {
      ui.brand = brandBtn.dataset.brand;
      renderBrandChips();
      renderList();
      return;
    }

    const fmtChip = e.target.closest("[data-dexfmt]");
    if (fmtChip) {
      ui.fmt = fmtChip.dataset.dexfmt;
      renderFmtChips();
      renderList();
      return;
    }

    const recentBtn = e.target.closest("[data-recent]");
    if (recentBtn) { openDetail(recentBtn.dataset.recent); return; }
    const sibBtn = e.target.closest("[data-sib]");
    if (sibBtn) { openDetail(sibBtn.dataset.sib); return; }
    if (e.target.closest("#recentClear")) { clearRecent(); return; }

    const eatBtn = e.target.closest("[data-eat]");
    if (eatBtn) { toggleEat(eatBtn.dataset.eat); return; }

    const favBtn = e.target.closest("[data-fav]");
    if (favBtn) { toggleFav(favBtn.dataset.fav); return; }
    const cmpBtn = e.target.closest("[data-cmp]");
    if (cmpBtn) { toggleCmp(cmpBtn.dataset.cmp); return; }
    const cmpDel = e.target.closest("[data-cmpdel]");
    if (cmpDel) { toggleCmp(cmpDel.dataset.cmpdel); return; }
    if (e.target.closest("[data-cmpopen]")) { openCmpModal(); return; }
    if (e.target.closest("[data-cmpclear]")) { cmpState.ids = []; renderCmpTray(); renderList(); return; }

    const t5t = e.target.closest("[data-t5toggle]");
    if (t5t) { toggleTop5(t5t.dataset.t5toggle); return; }
    const t5u = e.target.closest("[data-t5up]");
    if (t5u) { moveTop5(t5u.dataset.t5up, -1); return; }
    const t5n = e.target.closest("[data-t5down]");
    if (t5n) { moveTop5(t5n.dataset.t5down, 1); return; }
    const t5d = e.target.closest("[data-t5del]");
    if (t5d) { removeTop5(t5d.dataset.t5del); return; }
    const t5p = e.target.closest("[data-t5pick]");
    if (t5p) {
      addTop5(t5p.dataset.t5pick);
      if (top5List().length >= 5) closeTop5Picker();
      else renderTop5Picker();
      return;
    }
    if (e.target.closest("[data-t5open]") || e.target.closest("#t5Add")) { openTop5Picker(); return; }
    if (e.target.closest("#t5Save")) { saveTop5(); return; }
    if (e.target.closest("#t5Clear")) { clearTop5(); return; }
    if (e.target.closest("#t5PickClose")) { closeTop5Picker(); return; }

    const ocat = e.target.closest("[data-olycat]");
    if (ocat) {
      oly.cat = ocat.dataset.olycat;
      const sizes = olySizes(oly.cat);
      if (sizes.indexOf(oly.size) < 0) oly.size = sizes[0] || 0;
      renderOlyHome();
      return;
    }
    const osize = e.target.closest("[data-olysize]");
    if (osize) {
      if (osize.disabled) return;
      oly.size = Number(osize.dataset.olysize);
      renderOlyHome();
      return;
    }
    if (e.target.closest("#olyStart")) { startOly(oly.cat, oly.size); return; }
    const ocard = e.target.closest("[data-oly]");
    if (ocard) { olyPick(ocard.dataset.oly); return; }
    if (e.target.closest("[data-olyquit]")) { quitOly(); return; }
    if (e.target.closest("[data-olydetail]")) { if (oly.result) openDetail(oly.result.winner); return; }
    if (e.target.closest("[data-olyagain]")) { if (oly.result) startOly(oly.result.cat, oly.result.size); return; }
    if (e.target.closest("[data-olyother]")) { oly.result = null; renderOlympics(); return; }
    if (e.target.closest("[data-olyclear]")) { clearOlyHistory(); return; }

    const pkSeg = e.target.closest("[data-pk]");
    if (pkSeg) { setPk(pkSeg.dataset.pk, pkSeg.dataset.pkv); return; }
    const pkTog = e.target.closest("[data-pktoggle]");
    if (pkTog) { setPk(pkTog.dataset.pktoggle, null); return; }
    if (e.target.closest("#pkRoll")) { rollPicker(); return; }
    const pkOpen = e.target.closest("[data-pkopen]");
    if (pkOpen) { openDetail(pkOpen.dataset.pkopen); return; }
    const simBtn = e.target.closest("[data-sim]");
    if (simBtn) { openDetail(simBtn.dataset.sim); return; }

    const openBtn = e.target.closest("[data-open]");
    if (openBtn) { openDetail(openBtn.dataset.open); return; }

    if (e.target.closest("#heroView")) { if (ui.heroId) openDetail(ui.heroId); return; }
    if (e.target.closest("#heroShuffle")) { shuffleHero(); return; }
    if (e.target.closest("#qClear")) { el.q.value = ""; ui.q = ""; el.qClear.hidden = true; hideSugg(); renderList(); el.q.focus(); return; }
    if (e.target.closest("#filterReset")) { resetFilters(); return; }
    const suggBtn = e.target.closest("[data-sugg]");
    if (suggBtn) {
      const q = suggBtn.dataset.sugg;
      el.q.value = q; ui.q = q; el.qClear.hidden = false;
      hideSugg();
      renderList();
      addHist(q);
      el.q.focus();
      return;
    }
    if (e.target.closest("#searchHistClear")) { clearHist(); return; }
    const hdel = e.target.closest("[data-histdel]");
    if (hdel) { removeHist(hdel.dataset.histdel); return; }
    const hterm = e.target.closest("[data-hist]");
    if (hterm) {
      const q = hterm.dataset.hist;
      el.q.value = q; ui.q = q; el.qClear.hidden = false;
      renderList();
      addHist(q);
      el.q.focus();
      return;
    }

    if (e.target.closest("#addReport")) { openReport(); return; }
    if (e.target.closest("#openAdmin")) { openAdmin(); return; }
    if (e.target.closest("#fbOpen")) { openFb(); return; }
    const rfmt = e.target.closest("[data-rfmt]");
    if (rfmt) {
      const f = rfmt.dataset.rfmt;
      ui.rfmt[f] = !ui.rfmt[f];
      rfmt.classList.toggle("on", !!ui.rfmt[f]);
      rfmt.setAttribute("aria-pressed", String(!!ui.rfmt[f]));
      return;
    }
    if (e.target.closest("[data-rmore]")) { toggleReportMore(); return; }
    if (e.target.closest("[data-rphoto]")) {
      const f = $("#rpPhotoFile", el.reportInner);
      if (f && f.click) f.click();
      return;
    }
    if (e.target.closest("[data-rphotodel]")) { ui.rphoto = ""; paintReportPhoto(); return; }
  });

  let histTimer = null;
  el.q.addEventListener("input", () => {
    ui.q = el.q.value;
    el.qClear.hidden = !el.q.value;
    renderList();
    renderSugg();
    if (histTimer) clearTimeout(histTimer);
    const v = el.q.value;
    /* 손을 잠깐 멈추면 그때 친 검색어를 최근 검색어로 남긴다 */
    histTimer = setTimeout(() => { addHist(v); }, 1000);
  });
  el.q.addEventListener("keydown", e => {
    if (e.key === "Escape") { hideSugg(); return; }
    if (e.key === "Enter") {
      if (histTimer) clearTimeout(histTimer);
      addHist(el.q.value);
      hideSugg();
    }
  });
  el.q.addEventListener("blur", () => { setTimeout(hideSugg, 400); });

  if (el.sortSel) el.sortSel.addEventListener("change", () => {
    ui.sort = SORTS.some(s => s.id === el.sortSel.value) ? el.sortSel.value : "default";
    /* 정렬을 직접 고르면 맵기 순 필터는 풀어, 화면의 정렬 라벨과 실제 순서를 맞춘다 */
    if (ui.sort !== "default" && ui.filter === "hot") { ui.filter = "all"; renderChips(); }
    renderList();
  });

  if (el.t5q) el.t5q.addEventListener("input", () => {
    ui.t5q = el.t5q.value;
    renderTop5Picker();
  });

  if (el.petList) el.petList.addEventListener("input", e => {
    if (e.target && e.target.id === "petInput") ui.petDraft = e.target.value;
  });

  /* sheet interactions */
  el.sheet.addEventListener("click", e => {
    if (e.target === el.sheet) { closeDetail(); return; }
    if (e.target.closest("[data-close]")) { closeDetail(); return; }
    const st = e.target.closest("[data-star]");
    if (st) { ui.form.stars = Number(st.dataset.star); paintForm(); return; }
    const sp = e.target.closest("[data-sp]");
    if (sp) {
      const v = Number(sp.dataset.sp);
      ui.form.spice = v;
      if (ui.form.taste) ui.form.taste.heat = v;
      paintForm();
      return;
    }
    const tp = e.target.closest("[data-t]");
    if (tp) {
      const parts = String(tp.dataset.t).split(":");
      if (ui.form.taste) ui.form.taste[parts[0]] = Number(parts[1]);
      paintForm();
      return;
    }
    if (e.target.closest("#submitReview")) { submitReview(); return; }
    const del = e.target.closest("[data-del]");
    if (del) { deleteReview(del.dataset.del); return; }
    if (e.target.closest("[data-global]")) { toast(t("globalToast")); return; }
    if (e.target.closest("[data-poster-slot]")) { toast(t("posterToast")); return; }
  });
  el.reportSheet.addEventListener("click", e => {
    if (e.target === el.reportSheet) { closeReport(); return; }
    if (e.target.closest("[data-rclose]")) { closeReport(); return; }
    if (e.target.closest("#rpSubmit")) { submitReport(); return; }
  });
  el.reportSheet.addEventListener("change", e => {
    if (!e.target || e.target.id !== "rpPhotoFile") return;
    const file = e.target.files && e.target.files[0];
    if (!file) return;
    readPhoto(file, data => {
      if (!data) { toast(t("rpPhotoFail")); return; }
      ui.rphoto = data;
      paintReportPhoto();
    });
  });
  el.fbSheet.addEventListener("click", e => {
    if (e.target === el.fbSheet) { closeFb(); return; }
    if (e.target.closest("[data-fbclose]")) { closeFb(); return; }
    if (e.target.closest("#fbSubmit")) { submitFeedback(); return; }
  });
  el.adminSheet.addEventListener("click", e => {
    if (e.target === el.adminSheet) { closeAdmin(); return; }
    if (e.target.closest("[data-aclose]")) { closeAdmin(); return; }
    if (e.target.closest("#adPinGo")) { adminTryPin(); return; }
    const adTab = e.target.closest("[data-adtab]");
    if (adTab) {
      ui.adTab = adTab.dataset.adtab;
      ui.adEdit = null;
      if (ui.adTab === "fb") ensureFeedback();
      renderAdmin();
      if (el.adminInner) el.adminInner.scrollTop = 0;
      return;
    }
    const adEdit = e.target.closest("[data-adedit]");
    if (adEdit) { openAdminEditor("pending", adEdit.dataset.adedit); return; }
    const adItem = e.target.closest("[data-aditem]");
    if (adItem) { openAdminEditor("item", adItem.dataset.aditem); return; }
    if (e.target.closest("[data-adback]")) { ui.adEdit = null; renderAdmin(); return; }
    if (e.target.closest("#adApprove")) { adminSaveApprove(); return; }
    if (e.target.closest("#adSave")) { adminSaveItem(); return; }
    const adFmt = e.target.closest("[data-adfmt]");
    if (adFmt) {
      const k = adFmt.dataset.adfmt;
      ui.adFmt[k] = !ui.adFmt[k];
      adFmt.classList.toggle("on", !!ui.adFmt[k]);
      adFmt.setAttribute("aria-pressed", String(!!ui.adFmt[k]));
      return;
    }
    if (e.target.closest("[data-adposter]")) {
      const f = $("#adPhotoFile", el.adminInner);
      if (f && f.click) f.click();
      return;
    }
    if (e.target.closest("[data-aduseposter]")) {
      const src = adminEditorSource();
      const rep = src && src.kind === "pending" ? src.rep : null;
      const photo = rep ? (rep.photoData || (/^https?:\/\//i.test(rep.posterUrl) ? rep.posterUrl : "")) : "";
      if (photo) {
        ui.adPhoto = photo;
        const box = $("#adPosterBox", el.adminInner);
        if (box) box.innerHTML = adPosterInner(photo);
      }
      return;
    }
    const ap = e.target.closest("[data-approve]");
    if (ap) { approveReport(ap.dataset.approve); return; }
    const rj = e.target.closest("[data-reject]");
    if (rj) { rejectReport(rj.dataset.reject); return; }
  });
  el.adminInner.addEventListener("change", e => {
    if (e.target && e.target.id === "adSkip") {
      store.adminSkip = !!e.target.checked;
      save();
      if (store.adminSkip) { store.adminOk = true; renderAdmin(); }
      return;
    }
    if (e.target && e.target.id === "adPhotoFile") {
      const file = e.target.files && e.target.files[0];
      if (!file) return;
      readPhoto(file, data => {
        if (!data) { toast(t("rpPhotoFail")); return; }
        ui.adPhoto = data;
        const box = $("#adPosterBox", el.adminInner);
        if (box) box.innerHTML = adPosterInner(data);
      });
    }
  });
  el.adminInner.addEventListener("input", e => {
    if (e.target && e.target.id === "adSearch") {
      ui.adSearch = String(e.target.value || "");
      const list = $("#adDexList", el.adminInner);
      if (list) list.innerHTML = adDexListHTML();
      return;
    }
    const ax = e.target && e.target.dataset ? e.target.dataset.adax : "";
    if (ax) {
      const lb = $("#adAxv-" + ax, el.adminInner);
      if (lb) lb.textContent = String(e.target.value);
    }
  });
  el.adminInner.addEventListener("keydown", e => {
    if (e.key === "Enter" && e.target && e.target.id === "adPin") { e.preventDefault(); adminTryPin(); }
  });
  el.sheetInner.addEventListener("change", e => {
    if (e.target && e.target.id === "cmpSel") {
      ui.compareId = e.target.value;
      refreshTaste();
    }
    if (e.target && e.target.id === "rvCountry") setCountry(e.target.value);
  });
  document.addEventListener("change", e => {
    if (e.target && e.target.id === "t5Country") setCountry(e.target.value);
  });
  el.sheetInner.addEventListener("keydown", e => {
    if ((e.key === "Enter" || e.key === " ") && e.target.matches("[data-global]")) {
      e.preventDefault(); toast(t("globalToast"));
    }
  });
  document.addEventListener("keydown", e => {
    if (e.key === "Escape" && openId) closeDetail();
    if (e.key === "Escape" && ui.langOpen) { ui.langOpen = false; renderLangUI(); }
    if (e.key === "Escape" && el.t5Picker && !el.t5Picker.hidden) closeTop5Picker();
    if (e.key === "Escape" && el.reportSheet && el.reportSheet.classList.contains("open")) closeReport();
    if (e.key === "Escape" && el.adminSheet && el.adminSheet.classList.contains("open")) closeAdmin();
    if (e.key === "Escape" && el.fbSheet && el.fbSheet.classList.contains("open")) closeFb();
    if ((e.key === "Enter" || e.key === " ") && e.target && e.target.closest) {
      const card = e.target.closest("[data-open]");
      if (card && card.dataset && card.dataset.open && !e.target.closest("[data-t5toggle]") && !e.target.closest("[data-fav]")) {
        e.preventDefault(); openDetail(card.dataset.open);
      }
      const pkOpen = e.target.closest("[data-pkopen]");
      if (pkOpen && pkOpen.dataset && pkOpen.dataset.pkopen) {
        e.preventDefault(); openDetail(pkOpen.dataset.pkopen);
      }
    }
  });
}

/* ---------- boot ---------- */
function boot() {
  cache();
  loadStore();
  /* 관리자가 고쳐 둔 라면 정보를 다시 입힌다 */
  Object.keys(store.itemEdits || {}).forEach(id => {
    const it = find(id);
    if (it) applyItemPatch(it, store.itemEdits[id]);
  });
  /* 접속 언어: ?lang=xx > 기기에 저장한 언어 > 브라우저 언어 */
  const qLang = langFromQuery();
  if (qLang) store.lang = qLang;
  else if (!store._langSaved) store.lang = detectLang();
  if (!store.countryPicked) store.country = guessCountry();
  applyLexicon();
  cacheCloud();
  /* 클라우드 로그인 전 기기 저장분: 첫 로그인 때 계정으로 옮긴다 */
  try {
    localSnapshot = {
      reviews: JSON.parse(JSON.stringify(store.reviews || {})),
      top5: (store.top5 || []).slice(),
      cheers: Object.keys(store.petition.cheers || {})
    };
  } catch (e) { localSnapshot = null; }
  pickHero();
  renderChrome();
  renderChips();
  renderHero();
  renderPicker();
  renderList();
  renderRecent();
  renderSearchHist();
  renderRank();
  renderPrice();
  renderTop5();
  renderPetition();
  setTab("dex");
  wire();
  wireCloud();
  renderAccount();
  /* ?ramen=<id> 로 들어오면 그 라면 상세를 바로 연다 (v24 공유 링크) */
  const qRamen = ramenFromQuery();
  if (qRamen) openDetail(qRamen);
  /* Supabase 설정이 있으면 SDK를 불러와 계정·서버 데이터를 붙인다 */
  if (CLOUD.on) cloudStart();
}
if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", boot);
else boot();
})();