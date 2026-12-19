import json,re
URL="https://suzuri.jp/tomoz0927/17079804/t-shirt/s/tropicalpink"
L=[
("日本語","ピンクのくま「kuMa」のTシャツができました🧸💗 カラフルでかわいい毎日に。色とサイズも選べます✨ by art510335","#kawaii #かわいい #くま #SUZURI"),
("English","Meet kuMa, the pink bear 🧸💗 A colorful, kawaii T-shirt by art510335. Pick your color and size ✨","#kawaii #cute #pinkbear #SUZURI"),
("简体中文","粉红小熊「kuMa」T恤来啦🧸💗 色彩缤纷、超可爱！颜色和尺码都能选✨ by art510335","#kawaii #可爱 #小熊 #SUZURI"),
("繁體中文","粉紅小熊「kuMa」T恤登場🧸💗 繽紛又可愛！顏色和尺寸都能選✨ by art510335","#kawaii #可愛 #小熊 #SUZURI"),
("한국어","핑크 곰 「kuMa」 티셔츠가 나왔어요🧸💗 알록달록 귀여운 하루를! 색상과 사이즈도 고를 수 있어요✨ by art510335","#kawaii #귀여워 #곰 #SUZURI"),
("Español","¡Conoce a kuMa, el osito rosa! 🧸💗 Una camiseta colorida y kawaii de art510335. Elige color y talla ✨","#kawaii #lindo #ositorosa #SUZURI"),
("Français","Voici kuMa, l'ourson rose 🧸💗 Un t-shirt coloré et kawaii signé art510335. Choisis ta couleur et ta taille ✨","#kawaii #mignon #oursonrose #SUZURI"),
("Deutsch","Das ist kuMa, der rosa Bär 🧸💗 Ein buntes Kawaii-T-Shirt von art510335. Farbe und Größe frei wählbar ✨","#kawaii #süß #rosabär #SUZURI"),
("Italiano","Ecco kuMa, l'orsetto rosa 🧸💗 Una t-shirt colorata e kawaii di art510335. Scegli colore e taglia ✨","#kawaii #carino #orsettorosa #SUZURI"),
("Português","Conheça o kuMa, o ursinho rosa 🧸💗 Uma camiseta colorida e kawaii da art510335. Escolha a cor e o tamanho ✨","#kawaii #fofo #ursinhorosa #SUZURI"),
("Русский","Знакомьтесь: kuMa — розовый мишка 🧸💗 Яркая каваий-футболка от art510335. Можно выбрать цвет и размер ✨","#kawaii #мило #мишка #SUZURI"),
("العربية","تعرّفوا على kuMa الدبدوب الوردي 🧸💗 تيشيرت ملوّن ولطيف من art510335. اختر اللون والمقاس ✨","#kawaii #لطيف #دبدوب #SUZURI"),
("हिन्दी","मिलिए kuMa से, गुलाबी भालू 🧸💗 art510335 की रंग-बिरंगी, प्यारी टी-शर्ट। रंग और साइज़ चुनें ✨","#kawaii #प्यारा #भालू #SUZURI"),
("ไทย","มาแล้ว! เสื้อยืดหมีสีชมพู kuMa 🧸💗 สีสันสดใส น่ารักสุดๆ เลือกสีและไซซ์ได้ ✨ by art510335","#kawaii #น่ารัก #หมีชมพู #SUZURI"),
("Tiếng Việt","Gặp gỡ kuMa, chú gấu hồng 🧸💗 Áo thun nhiều màu sắc, siêu kawaii của art510335. Chọn màu và size tùy thích ✨","#kawaii #dễthương #gấuhồng #SUZURI"),
("Bahasa Indonesia","Kenalan sama kuMa, si beruang pink 🧸💗 Kaos warna-warni yang kawaii dari art510335. Bisa pilih warna dan ukuran ✨","#kawaii #lucu #beruangpink #SUZURI"),
("Bahasa Melayu","Inilah kuMa, beruang merah jambu 🧸💗 Baju-T berwarna-warni dan comel oleh art510335. Pilih warna dan saiz ✨","#kawaii #comel #beruang #SUZURI"),
("Filipino","Kilalanin si kuMa, ang pink na oso 🧸💗 Makulay at kawaii na T-shirt ni art510335. Pumili ng kulay at size ✨","#kawaii #cute #oso #SUZURI"),
("Türkçe","Pembe ayıcık kuMa ile tanışın 🧸💗 art510335'ten rengârenk, kawaii bir tişört. Renk ve beden seçebilirsiniz ✨","#kawaii #tatlı #pembeayı #SUZURI"),
("Nederlands","Maak kennis met kuMa, het roze beertje 🧸💗 Een kleurrijk kawaii-T-shirt van art510335. Kies je kleur en maat ✨","#kawaii #schattig #roze #SUZURI"),
("Polski","Poznaj kuMa, różowego misia 🧸💗 Kolorowa koszulka w stylu kawaii od art510335. Wybierz kolor i rozmiar ✨","#kawaii #słodkie #miś #SUZURI"),
("Svenska","Möt kuMa, den rosa björnen 🧸💗 En färgglad kawaii-t-shirt av art510335. Välj färg och storlek ✨","#kawaii #söt #rosabjörn #SUZURI"),
("Norsk","Møt kuMa, den rosa bjørnen 🧸💗 En fargerik kawaii-t-skjorte fra art510335. Velg farge og størrelse ✨","#kawaii #søt #bjørn #SUZURI"),
("Dansk","Mød kuMa, den lyserøde bjørn 🧸💗 En farverig kawaii-T-shirt fra art510335. Vælg farve og størrelse ✨","#kawaii #sød #bjørn #SUZURI"),
("Suomi","Tässä kuMa, vaaleanpunainen nalle 🧸💗 Värikäs kawaii-T-paita, tekijänä art510335. Valitse väri ja koko ✨","#kawaii #söpö #nalle #SUZURI"),
("Ελληνικά","Γνωρίστε τον kuMa, το ροζ αρκουδάκι 🧸💗 Ένα πολύχρωμο, kawaii μπλουζάκι από τον art510335. Διαλέξτε χρώμα και μέγεθος ✨","#kawaii #χαριτωμένο #αρκουδάκι #SUZURI"),
("עברית","הכירו את kuMa, הדובי הוורוד 🧸💗 חולצת טי צבעונית וחמודה של art510335. אפשר לבחור צבע ומידה ✨","#kawaii #חמוד #דובי #SUZURI"),
("Українська","Знайомтеся: kuMa — рожевий ведмедик 🧸💗 Яскрава кавайна футболка від art510335. Можна обрати колір і розмір ✨","#kawaii #мило #ведмедик #SUZURI"),
("Čeština","Seznamte se s kuMa, růžovým medvídkem 🧸💗 Barevné kawaii tričko od art510335. Vyberte si barvu a velikost ✨","#kawaii #roztomilé #medvídek #SUZURI"),
("Magyar","Ismerd meg kuMát, a rózsaszín macit 🧸💗 Színes, kawaii póló az art510335-től. Válassz színt és méretet ✨","#kawaii #cuki #maci #SUZURI"),
]
def weight(t):
    t2=re.sub(r'https?://\S+','x'*23,t)
    w=0
    for c in t2:
        o=ord(c)
        w+= 1 if (o<=0x10FF or 0x2000<=o<=0x200D or 0x2010<=o<=0x201F or 0x2032<=o<=0x2037) else 2
    return w
posts=[]
for i,(lang,body,tags) in enumerate(L,1):
    text=f"{body}\n{URL}\n\n{tags}"
    posts.append({"n":i,"lang":lang,"text":text,"weight":weight(text)})
assert len(posts)==30
json.dump(posts,open('posts.json','w'),ensure_ascii=False,indent=1)
for p in posts: print(p['n'],p['lang'],p['weight'])
