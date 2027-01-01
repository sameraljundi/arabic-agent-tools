"""Merge raw question files, dedupe, assign one category + linked places with strict matching.
Usage: python3 -I categorize.py <tourism_dir>"""
import json, re, sys, os, unicodedata, yaml, collections
base = sys.argv[1]
# Ordered by priority: first category whose keyword matches wins (specific before generic).
CATS = [
 ("out_of_scope", "Not about travelling to Syria (e.g. Syrians emigrating elsewhere, other countries)", {
   "en": ["asylum in germany", "resettlement", "green card"], "ar": ["لجوء في", "الهجرة إلى كندا"]}),
 ("expatriates", "Syrians abroad visiting or returning: passports, military service, status settlement, refugee status", {
   "en": ["syrian passport", "military service", "conscription", "refugee", "returnee", "return to syria", "dual citizen", "syrian citizen", "diaspora", "expat", "unhcr", "my family in syria"],
   "ar": ["مغترب", "المغتربين", "خدمة العلم", "البدل", "تسوية", "جواز سفر سوري", "الجواز السوري", "العودة إلى سوريا", "العودة الى سوريا", "لاجئ", "اللاجئين", "العائدين", "السوريين في", "الجنسية", "إقامة الحماية", "حماية"],
   "de": ["eingebürgerte syrer", "schutzstatus", "flüchtling", "wehrdienst"], "fr": ["réfugié", "service militaire"], "tr": ["geçici koruma", "bayram izni", "suriyeli"], "es": ["refugiado"]}),
 ("borders", "Land border crossings into/out of Syria", {
   "en": ["border", "crossing", "masnaa", "nasib", "jaber", "bab al-hawa", "bab al hawa", "kilis", "cilvegozu", "cilvegözü", "overland", "by land", "from lebanon", "from jordan", "from turkey", "from iraq", "from beirut", "from amman", "al-tanf", "abu kamal"],
   "ar": ["معبر", "المعابر", "الحدود", "الحدودي", "المصنع", "نصيب", "جابر", "باب الهوى", "باب السلامة", "برا", "براً", "من لبنان", "من الأردن", "من الاردن", "من تركيا", "من العراق"],
   "fr": ["frontière", "par la route", "depuis le liban", "depuis la jordanie", "depuis la turquie", "passage"], "es": ["frontera", "por tierra", "desde líbano", "desde jordania", "desde turquía"],
   "de": ["grenze", "grenzübergang", "landweg"], "tr": ["sınır", "sinir kapısı", "kapısı", "karayolu"], "it": ["frontiera", "confine", "via terra"], "ru": ["границ", "погранпереход"], "pt": ["fronteira"]}),
 ("entry_visa", "Visas, entry permits, passport stamps, entry requirements", {
   "en": ["visa", "visas", "voa", "visa on arrival", "e-visa", "evisa", "entry requirement", "passport stamp", "israeli stamp", "permit", "pre-approval", "security clearance", "allowed to enter", "can i enter", "passport valid", "immigration"],
   "ar": ["تأشيرة", "تاشيرة", "فيزا", "الفيزا", "موافقة أمنية", "الموافقة المسبقة", "موافقة مسبقة", "دخول سوريا", "شروط الدخول", "ختم", "إذن دخول", "سمة"],
   "fr": ["visa"], "es": ["visado", "visa"], "de": ["visum", "einreise"], "tr": ["vize"], "it": ["visto"], "ru": ["виза", "визу", "въезд"], "pt": ["visto"], "nl": ["visum"], "fa": ["ویزا", "روادید"]}),
 ("safety", "Is it safe, security situation, advisories, kidnapping, checkpoints, women/solo safety", {
   "en": ["safe", "avoid", "safer", "unsafe", "safety", "dangerous", "danger", "security", "kidnap", "terror", "isis", "war", "checkpoint", "travel advisory", "advisory", "travel warning", "insurance", "unrest", "conflict", "bomb", "attack", "solo female", "woman alone", "women travel"],
   "ar": ["آمن", "امن", "أمان", "الأمان", "خطر", "خطير", "الوضع الأمني", "أمنية", "حواجز", "حاجز", "خطف", "تحذير", "مخاطر"],
   "fr": ["sécurité", "dangereux", "danger", "sûr", "risque", "guerre", "assurance"], "es": ["seguro", "segura", "seguridad", "peligro", "peligroso", "guerra"],
   "de": ["sicher", "sicherheit", "gefährlich", "reisewarnung", "krieg"], "tr": ["güvenli", "güvenlik", "tehlike", "tehlikeli", "savaş"], "it": ["sicuro", "sicura", "sicurezza", "pericol", "guerra"], "ru": ["безопас", "опасно", "войн"], "pt": ["seguro", "segura", "segurança", "perigo"], "nl": ["veilig"], "fa": ["امن", "امنیت", "خطرناک"]}),
 ("danger_nature", "Landmines, unexploded ordnance, heat, earthquakes, wildfires, wildlife", {
   "en": ["landmine", "mine field", "unexploded", "ordnance", "earthquake", "wildfire", "sandstorm", "heatwave", "snake", "scorpion"],
   "ar": ["ألغام", "الغام", "لغم", "مخلفات الحرب", "زلزال", "حرائق", "عاصفة رملية", "عقارب", "أفاعي"],
   "fr": ["mines antipersonnel", "séisme"], "de": ["landmine", "erdbeben"], "es": ["minas", "terremoto"], "tr": ["mayın", "deprem"]}),
 ("money", "Currency, cash, cards, ATMs, exchange, costs, prices, budget", {
   "en": ["money", "cash", "costs", "prices", "cards", "atms", "atm", "credit card", "debit card", "visa card", "mastercard", "exchange", "currency", "dollar", "usd", "euro", "lira", "pound", "syp", "cost", "price", "budget", "expensive", "cheap", "how much", "tip", "tipping", "western union", "bank", "pay "],
   "ar": ["تصريف", "صرف", "الدولار", "دولار", "الليرة", "ليرة", "العملة", "بطاقة", "البطاقات", "ماستركارد", "فيزا كارد", "صراف", "الصراف", "تكلفة", "تكاليف", "سعر", "أسعار", "اسعار", "كم يكلف", "ميزانية", "الدفع", "بنك", "حوالة", "الحوالات"],
   "fr": ["argent", "carte bancaire", "distributeur", "change", "dollars", "euros", "budget", "prix", "coût", "combien"], "es": ["dinero", "tarjeta", "cajero", "cambio", "dólares", "euros", "presupuesto", "precio", "cuánto cuesta", "cuesta"],
   "de": ["geld", "kreditkarte", "geldautomat", "wechseln", "kosten", "preis", "bargeld"], "tr": ["para", "kredi kartı", "döviz", "dolar", "fiyat", "ücret", "masraf"], "it": ["soldi", "denaro", "carta di credito", "bancomat", "cambio", "costo", "prezzo", "quanto costa"], "ru": ["деньги", "денег", "карт", "доллар", "обмен", "стоимость", "цена", "сколько стоит"], "pt": ["dinheiro", "cartão", "câmbio", "custo", "preço"], "fa": ["هزینه", "قیمت", "پول", "ارز"]}),
 ("internet_power", "SIM cards, mobile data, internet, VPN, electricity cuts, phone charging", {
   "en": ["sim", "esim", "internet", "wifi", "wi-fi", "mobile data", "data plan", "vpn", "syriatel", "mtn", "phone", "electricity", "power cut", "power outage", "blackout", "generator", "whatsapp", "roaming", "plug", "adapter"],
   "ar": ["شريحة", "شرائح", "الإنترنت", "الانترنت", "انترنت", "إنترنت", "واي فاي", "سيريتل", "ام تي ان", "إم تي إن", "الكهرباء", "كهرباء", "التقنين", "انقطاع", "مولدة", "رومينغ", "تجوال", "VPN", "في بي إن", "الاتصالات", "الهاتف"],
   "fr": ["carte sim", "internet", "électricité", "coupure", "téléphone", "wifi"], "es": ["tarjeta sim", "internet", "electricidad", "teléfono", "wifi"], "de": ["sim-karte", "simkarte", "internet", "strom", "handy"], "tr": ["hat", "internet", "elektrik", "telefon"], "it": ["sim", "internet", "elettricità", "telefono"], "ru": ["сим", "интернет", "электричеств", "связь"], "pt": ["chip", "internet", "eletricidade"]}),
 ("transport", "Flights, airports, buses, taxis, car hire, driving, getting around", {
   "en": ["flight", "ferry", "fly", "airline", "airport", "bus", "taxi", "uber", "car rental", "rent a car", "hire a car", "drive", "driving", "train", "transport", "get around", "getting around", "get to", "how to get", "how do i get", "from damascus to", "minibus", "microbus", "service taxi", "driver", "route"],
   "ar": ["رحلة طيران", "رحلات", "طيران", "طائرة", "الطيران", "مطار", "المطار", "تذكرة", "تذاكر", "باص", "حافلة", "حافلات", "تكسي", "تاكسي", "سيارة", "استئجار سيارة", "قيادة", "القطار", "قطار", "المواصلات", "مواصلات", "النقل", "كيف أصل", "كيف اصل", "كيفية الوصول", "الطريق إلى", "السفر برا", "سرفيس", "كم تبعد", "المسافة"],
   "fr": ["vol", "avion", "aéroport", "bus", "taxi", "voiture", "location", "train", "transport", "se déplacer", "aller à", "conduire"], "es": ["vuelo", "avión", "aeropuerto", "autobús", "bus", "taxi", "coche", "alquiler", "tren", "transporte", "moverse", "llegar a", "cómo llegar", "conducir"],
   "de": ["flug", "flughafen", "bus", "taxi", "mietwagen", "auto", "zug", "anreise", "fahren"], "tr": ["uçak", "uçuş", "havalimanı", "havaalanı", "otobüs", "taksi", "araç", "araba", "tren", "ulaşım", "nasıl gidilir", "bilet"], "it": ["volo", "aereo", "aeroporto", "autobus", "pullman", "taxi", "auto", "treno", "trasport", "come arrivare"], "ru": ["рейс", "самолет", "самолёт", "аэропорт", "автобус", "такси", "машин", "поезд", "добраться", "транспорт"], "pt": ["voo", "avião", "aeroporto", "ônibus", "táxi", "carro", "transporte", "chegar"], "fa": ["پرواز", "فرودگاه", "بلیط", "اتوبوس"], "nl": ["vlucht", "vliegen", "bus"]}),
 ("stay", "Hotels, hostels, guesthouses, Airbnb, booking accommodation", {
   "en": ["hotel", "stay", "hotels", "hostels", "rooms", "hostel", "guesthouse", "guest house", "airbnb", "accommodation", "where to stay", "booking.com", "room", "homestay", "couchsurf"],
   "ar": ["فندق", "فنادق", "الفنادق", "الفندق", "إقامة", "الإقامة", "اقامة", "شقق", "شقة", "نزل", "حجز", "أين أقيم", "اين اقيم", "منتجع", "منتجعات"],
   "fr": ["hôtel", "hotel", "auberge", "hébergement", "logement", "dormir", "chambre"], "es": ["hotel", "hostal", "alojamiento", "dormir", "habitación"], "de": ["hotel", "unterkunft", "hostel", "übernachten"], "tr": ["otel", "konaklama", "pansiyon"], "it": ["hotel", "albergo", "alloggio", "dormire", "ostello"], "ru": ["отел", "гостиниц", "хостел", "жиль"], "pt": ["hotel", "hospedagem", "pousada", "albergue"], "fa": ["هتل"], "nl": ["hotel", "overnachten"]}),
 ("food", "Food, restaurants, drinks, alcohol, water, vegetarian, Ramadan eating", {
   "en": ["food", "foods", "eat", "eating", "restaurant", "dish", "cuisine", "vegetarian", "vegan", "halal", "alcohol", "beer", "wine", "drink", "tap water", "coffee", "shawarma", "falafel", "kibbeh", "ice cream", "bakdash", "sweets", "breakfast"],
   "ar": ["أكل", "اكل", "أكلات", "اكلات", "طعام", "مطعم", "مطاعم", "المطاعم", "الطعام", "أطباق", "مأكولات", "نباتي", "كحول", "الكحول", "مشروبات", "ماء الشرب", "مياه الشرب", "قهوة", "شاورما", "فلافل", "كبة", "بكداش", "حلويات", "فطور", "شاي"],
   "fr": ["manger", "nourriture", "restaurant", "cuisine", "plat", "végétarien", "alcool", "bière", "vin", "eau du robinet"], "es": ["comer", "comida", "restaurante", "gastronomía", "plato", "vegetariano", "alcohol", "cerveza", "vino", "agua del grifo"],
   "de": ["essen", "restaurant", "küche", "gericht", "vegetarisch", "alkohol", "bier", "wein", "leitungswasser"], "tr": ["yemek", "restoran", "mutfak", "lezzet", "alkol", "içki", "su "], "it": ["mangiare", "cibo", "ristorant", "cucina", "piatt", "vegetarian", "alcol", "birra", "vino"], "ru": ["еда", "ресторан", "кухн", "блюд", "алкогол", "пиво", "вино"], "pt": ["comida", "comer", "restaurante", "culinária", "álcool"], "fa": ["غذا", "رستوران"]}),
 ("health", "Vaccinations, medicine, hospitals, pharmacies, illness, medical care", {
   "en": ["vaccin", "vaccine", "medicine", "medication", "hospital", "pharmacy", "doctor", "health", "cholera", "malaria", "covid", "sick", "medical", "first aid"],
   "ar": ["لقاح", "لقاحات", "تطعيم", "دواء", "أدوية", "ادوية", "مستشفى", "مشفى", "صيدلية", "طبيب", "صحة", "الصحية", "كوليرا", "كورونا", "مرض"],
   "fr": ["vaccin", "médicament", "hôpital", "pharmacie", "santé", "médecin"], "es": ["vacuna", "medicamento", "hospital", "farmacia", "salud", "médico"], "de": ["impfung", "medikament", "krankenhaus", "apotheke", "gesundheit", "arzt"], "tr": ["aşı", "ilaç", "hastane", "eczane", "sağlık"], "it": ["vaccin", "medicin", "ospedale", "farmacia", "salute"], "ru": ["прививк", "вакцин", "лекарств", "больниц", "аптек", "здоров"], "pt": ["vacina", "remédio", "hospital", "farmácia", "saúde"]}),
 ("law_customs", "Laws, customs rules, photography and drone rules, what you can bring, police, registration", {
   "en": ["drone", "photograph", "photo", "camera", "customs", "allowed to bring", "bring into", "duty free", "law", "legal", "illegal", "police", "arrest", "register", "binoculars", "starlink", "satellite phone", "confiscat", "declare"],
   "ar": ["درون", "الدرون", "طائرة مسيرة", "تصوير", "التصوير", "كاميرا", "الجمارك", "جمرك", "جمركي", "قانون", "القانون", "مسموح", "ممنوع", "يسمح", "الشرطة", "مصادرة", "التصريح عن", "إدخال", "ادخال"],
   "fr": ["drone", "photo", "appareil photo", "douane", "loi", "interdit", "police"], "es": ["dron", "fotograf", "cámara", "aduana", "ley", "prohibido", "policía"], "de": ["drohne", "fotografieren", "kamera", "zoll", "gesetz", "verboten", "polizei"], "tr": ["drone", "fotoğraf", "gümrük", "yasak", "kanun", "polis"], "it": ["drone", "fotograf", "dogana", "legge", "vietato", "polizia"], "ru": ["дрон", "фото", "таможн", "закон", "запрещ", "полици"], "pt": ["drone", "fotograf", "alfândega", "proibido"]}),
 ("culture", "Dress code, religion, etiquette, language, Ramadan, holidays, people, women's dress", {
   "en": ["dress", "wear", "clothes", "clothing", "hijab", "headscarf", "veil", "modest", "religion", "religious", "christian", "muslim", "mosque etiquette", "ramadan", "eid", "holiday", "culture", "custom", "etiquette", "language", "arabic", "english spoken", "speak english", "people friendly", "locals", "gift", "lgbt", "gay", "couple", "unmarried"],
   "ar": ["لباس", "اللباس", "ملابس", "الملابس", "الحجاب", "حجاب", "ارتداء", "رمضان", "العيد", "عيد", "الأعياد", "الأعياد", "عطلة", "العطل", "ثقافة", "عادات", "تقاليد", "اللغة", "لغة", "المسيحي", "الديني", "الدينية", "الشعب السوري", "السوريين"],
   "fr": ["s'habiller", "tenue", "vêtements", "voile", "foulard", "religion", "ramadan", "culture", "coutume", "langue", "anglais", "femme"], "es": ["vestir", "ropa", "velo", "pañuelo", "religión", "ramadán", "cultura", "costumbre", "idioma", "inglés", "mujer"],
   "de": ["kleidung", "anziehen", "kopftuch", "religion", "ramadan", "kultur", "sprache", "englisch", "frau"], "tr": ["kıyafet", "giyim", "başörtüsü", "türban", "ramazan", "bayram", "kültür", "dil"], "it": ["vestir", "abbigliamento", "velo", "religion", "ramadan", "cultura", "lingua", "inglese", "donna"], "ru": ["одежд", "одеваться", "хиджаб", "платок", "религи", "рамадан", "культур", "язык"], "pt": ["roupa", "vestir", "véu", "religião", "ramadã", "cultura", "idioma", "mulher"], "fa": ["حجاب", "پوشش"]}),
 ("activities", "Things to do: hiking, tours, guides, beaches, museums, nightlife, shopping, festivals", {
   "en": ["tour", "tours", "guide", "guides", "guided", "hike", "hikes", "hiking", "trek", "beach", "swim", "museum", "nightlife", "bar", "club", "shopping", "souvenir", "souk", "market", "hammam", "festival", "ski", "camping", "things to do", "what to do", "attraction", "sightseeing", "excursion", "day trip"],
   "ar": ["جولة", "جولات", "دليل سياحي", "مرشد", "المرشد", "رحلة يوم", "شاطئ", "شواطئ", "سباحة", "متحف", "متاحف", "سهر", "تسوق", "التسوق", "هدايا", "سوق", "أسواق", "حمام", "مهرجان", "تزلج", "تخييم", "أنشطة", "نشاطات", "ماذا أفعل", "أفضل الأماكن", "معالم", "المعالم", "السياحية", "سياحية", "أماكن سياحية", "زيارة", "نزهة"],
   "fr": ["visite", "guide", "randonnée", "plage", "musée", "souk", "excursion", "que faire", "à voir", "activités", "circuit"], "es": ["tour", "guía", "excursión", "senderismo", "playa", "museo", "zoco", "qué hacer", "qué ver", "actividades", "visitar"],
   "de": ["tour", "führer", "reiseführer", "wandern", "strand", "museum", "souk", "ausflug", "sehenswürdigkeit", "besichtigen", "rundreise"], "tr": ["tur", "rehber", "gezi", "gezilecek", "plaj", "müze", "çarşı", "görülecek", "yapılacak"], "it": ["tour", "guida", "escursion", "spiaggia", "museo", "suk", "cosa fare", "cosa vedere", "visitare"], "ru": ["экскурс", "гид", "тур", "пляж", "музей", "что посмотреть", "достопримечательност"], "pt": ["passeio", "guia", "excursão", "praia", "museu", "o que fazer", "o que ver"], "fa": ["دیدنی", "جاذبه", "تور"], "nl": ["rondreis", "bezienswaardig"]}),
 ("planning", "Itineraries, how many days, best time to visit, weather, what to pack, trip planning, solo/group", {
   "en": ["itinerary", "hot", "cold", "august", "do-able", "doable", "how many days", "how long", "best time", "weather", "climate", "temperature", "pack", "what to bring", "plan", "planning", "trip", "week in", "days in", "route", "season", "winter", "summer", "solo", "group", "agency", "travel agent", "advice", "tips", "recommend"],
   "ar": ["برنامج", "خطة", "كم يوم", "أيام", "افضل وقت", "أفضل وقت", "أفضل موسم", "الطقس", "طقس", "الجو", "المناخ", "حرارة", "الشتاء", "الصيف", "ماذا أحمل", "نصائح", "مكتب سياحي", "شركة سياحية", "وكالة سفر", "رحلة إلى", "السفر إلى سوريا", "السفر الى سوريا"],
   "fr": ["itinéraire", "combien de jours", "meilleure période", "météo", "climat", "préparer", "conseils", "circuit", "voyage", "agence"], "es": ["itinerario", "cuántos días", "mejor época", "clima", "tiempo", "preparar", "consejos", "viaje", "agencia"],
   "de": ["reiseroute", "wie viele tage", "beste reisezeit", "wetter", "klima", "planen", "tipps", "reise", "reisebüro"], "tr": ["rota", "kaç gün", "ne zaman", "hava durumu", "iklim", "öneri", "tavsiye", "seyahat", "gezi planı"], "it": ["itinerario", "quanti giorni", "periodo migliore", "meteo", "clima", "consigli", "viaggio", "agenzia"], "ru": ["маршрут", "сколько дней", "лучшее время", "погод", "климат", "совет", "поездк", "путешеств", "агентств"], "pt": ["roteiro", "quantos dias", "melhor época", "clima", "dicas", "viagem"], "fa": ["سفر", "برنامه"], "nl": ["reis", "weer"]}),
]
EXACT = {"tour","plan","pack","trip","bank","tip","sim","bus","eat","bar","war","ski","fly","law","club","drive","pay ","mari","hat","para","dil","rota","tur","vol","su "}
AR_PREFIX = "(?:^|[\\s\\W])(?:و|ف|ب|ل|ك)?"
def norm(s):
    s = unicodedata.normalize("NFKC", s).lower()
    return s
def ar_norm(s):
    s = re.sub("[\u064B-\u0652\u0640]", "", s)
    return s.replace("أ","ا").replace("إ","ا").replace("آ","ا").replace("ة","ه").replace("ى","ي")
def is_ar(w): return bool(re.search("[\u0600-\u06FF]", w))
def compile_kw(w):
    if is_ar(w):
        w1 = ar_norm(w)
        if w1.startswith("ال") and len(w1) > 4: w1 = w1[2:]
        w2 = re.escape(w1)
        return re.compile(AR_PREFIX + "(?:ال)?" + w2 + "(?:$|[\\s\\W]|ها|هم|ات|ين|ون)")
    w2 = re.escape(norm(w))
    # Latin/Cyrillic: start at word boundary; allow suffixes only for stems written without trailing space
    return re.compile(r"(?<![\w])" + w2 + (r"" if w.endswith(" ") else r"\w{0,4}(?![\w])" if (len(w) >= 4 and norm(w) not in EXACT) else r"(?![\w])"))
CAT_RX = [(cid, [compile_kw(w) for lst in kws.values() for w in lst]) for cid, _, kws in CATS]
places = yaml.safe_load(open(os.path.join(base, "data/places.yaml"), encoding="utf-8"))
PL_RX = []
for p in places:
    names = [p["en"], p["ar"]] + (p.get("aliases") or [])
    PL_RX.append((p, [compile_kw(n.split(" / ")[0]) if is_ar(n) else re.compile(r"(?<![\w])" + re.escape(norm(n.split(" / ")[0])) + r"(?:'s|s)?(?![\w])") for n in names if n]))
def text_key(t):
    t = ar_norm(norm(t)); return re.sub(r"[\W_]+", " ", t).strip()
def match_text(t):
    return ar_norm(norm(t))
seen, out = set(), []
for fn in sorted(os.listdir(os.path.join(base, "raw"))):
    if not fn.endswith(".jsonl"): continue
    for line in open(os.path.join(base, "raw", fn), encoding="utf-8"):
        line = line.strip()
        if not line: continue
        try: r = json.loads(line)
        except Exception: continue
        t = (r.get("text") or "").strip()
        if len(t) < 6: continue
        k = text_key(t)
        if k in seen: continue
        seen.add(k)
        mt = match_text(t); low = norm(t)
        cat = None
        for cid, rxs in CAT_RX:
            if any(rx.search(mt) for rx in rxs):
                cat = cid; break
        linked = []
        for p, rxs in PL_RX:
            if any(rx.search(mt) for rx in rxs):
                if p.get("exclude") and any(x in low for x in p["exclude"]): continue
                if p["id"] == "damascus" and re.search("بلاد الشام|levant|fly ?sham|فلاي شام", low): 
                    if not re.search("دمشق|damas", low): continue
                if p.get("exclude_unless") and not any(x in low for x in p["exclude_unless"]): continue
                linked.append(p["id"])
        if cat is None: cat = "places" if linked else "general"
        r["category"] = cat; r["places"] = linked; r["raw_file"] = fn
        r["id"] = "q%05d" % (len(out) + 1)
        out.append(r)
with open(os.path.join(base, "data/questions.jsonl"), "w", encoding="utf-8") as f:
    for r in out: f.write(json.dumps(r, ensure_ascii=False) + "\n")
with open(os.path.join(base, "data/categories.yaml"), "w", encoding="utf-8") as f:
    yaml.safe_dump([{"id": c, "description": d, "keywords": k} for c, d, k in CATS] + [
        {"id": "places", "description": "Questions about specific cities, sites and regions (assigned when a place is named and no other category matched)", "keywords": "see places.yaml"},
        {"id": "general", "description": "General questions about Syria travel that fit no other category"}], f, allow_unicode=True, sort_keys=False)
cc = collections.Counter(r["category"] for r in out); lc = collections.Counter(r["lang"] for r in out)
print(len(out)); print(cc.most_common()); print(lc.most_common())
