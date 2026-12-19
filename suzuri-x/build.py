import json,re
URL="https://suzuri.jp/tomoz0927/17079804/t-shirt/s/tropicalpink"
L=[
("日本語","くまの「kuMa」がピンクのTシャツになりました🧸💗 カラフルでかわいい毎日に。色とサイズも選べます✨ by art510335","#kawaii #かわいい #くま #SUZURI"),
("English","Meet kuMa, the crayon bear 🧸💗 Now on a hot pink, kawaii T-shirt by art510335. Pick your color and size ✨","#kawaii #cute #teddybear #SUZURI"),
("简体中文","小熊「kuMa」登上粉红T恤啦🧸💗 色彩缤纷、超可爱！颜色和尺码都能选✨ by art510335","#kawaii #可爱 #小熊 #SUZURI"),
("繁體中文","小熊「kuMa」登上粉紅T恤🧸💗 繽紛又可愛！顏色和尺寸都能選✨ by art510335","#kawaii #可愛 #小熊 #SUZURI"),
("한국어","곰돌이 「kuMa」가 핑크 티셔츠에 나왔어요🧸💗 알록달록 귀여운 하루를! 색상과 사이즈도 고를 수 있어요✨ by art510335","#kawaii #귀여워 #곰 #SUZURI"),
("Español","¡Conoce a kuMa, el osito de crayón! 🧸💗 En una camiseta rosa, colorida y kawaii de art510335. Elige color y talla ✨","#kawaii #lindo #osito #SUZURI"),
("Français","Voici kuMa, l'ourson au crayon 🧸💗 Sur un t-shirt rose, coloré et kawaii signé art510335. Choisis ta couleur et ta taille ✨","#kawaii #mignon #ourson #SUZURI"),
("Deutsch","Das ist kuMa, der Wachsmalbär 🧸💗 Auf einem pinken Kawaii-T-Shirt von art510335. Farbe und Größe frei wählbar ✨","#kawaii #süß #teddy #SUZURI"),
("Italiano","Ecco kuMa, l'orsetto a pastello 🧸💗 Su una t-shirt rosa, colorata e kawaii di art510335. Scegli colore e taglia ✨","#kawaii #carino #orsetto #SUZURI"),
("Português","Conheça o kuMa, o ursinho de giz de cera 🧸💗 Numa camiseta rosa e kawaii da art510335. Escolha a cor e o tamanho ✨","#kawaii #fofo #ursinho #SUZURI"),
("Русский","Знакомьтесь: kuMa — мишка, нарисованный мелками 🧸💗 Яркая розовая каваий-футболка от art510335. Можно выбрать цвет и размер ✨","#kawaii #мило #мишка #SUZURI"),
("العربية","تعرّفوا على kuMa الدبدوب المرسوم بالألوان 🧸💗 على تيشيرت وردي لطيف من art510335. اختر اللون والمقاس ✨","#kawaii #لطيف #دبدوب #SUZURI"),
("हिन्दी","मिलिए kuMa से, क्रेयॉन वाला भालू 🧸💗 art510335 की गुलाबी, प्यारी टी-शर्ट पर। रंग और साइज़ चुनें ✨","#kawaii #प्यारा #भालू #SUZURI"),
("ไทย","มาแล้ว! น้องหมี kuMa บนเสื้อยืดสีชมพู 🧸💗 สีสันสดใส น่ารักสุดๆ เลือกสีและไซซ์ได้ ✨ by art510335","#kawaii #น่ารัก #น้องหมี #SUZURI"),
("Tiếng Việt","Gặp gỡ kuMa, chú gấu vẽ bằng bút sáp 🧸💗 Trên áo thun hồng siêu kawaii của art510335. Chọn màu và size tùy thích ✨","#kawaii #dễthương #gấubông #SUZURI"),
("Bahasa Indonesia","Kenalan sama kuMa, si beruang krayon 🧸💗 Di kaos pink yang kawaii dari art510335. Bisa pilih warna dan ukuran ✨","#kawaii #lucu #beruang #SUZURI"),
("Bahasa Melayu","Inilah kuMa, beruang lukisan krayon 🧸💗 Pada baju-T merah jambu yang comel oleh art510335. Pilih warna dan saiz ✨","#kawaii #comel #beruang #SUZURI"),
("Filipino","Kilalanin si kuMa, ang osong iginuhit sa krayola 🧸💗 Nasa pink at kawaii na T-shirt ni art510335. Pumili ng kulay at size ✨","#kawaii #cute #oso #SUZURI"),
("Türkçe","Pastel boya ayıcık kuMa ile tanışın 🧸💗 art510335'ten pembe, kawaii bir tişört. Renk ve beden seçebilirsiniz ✨","#kawaii #tatlı #ayıcık #SUZURI"),
("Nederlands","Maak kennis met kuMa, het waskrijtbeertje 🧸💗 Op een roze kawaii-T-shirt van art510335. Kies je kleur en maat ✨","#kawaii #schattig #beertje #SUZURI"),
("Polski","Poznaj kuMa, misia narysowanego kredkami 🧸💗 Różowa koszulka w stylu kawaii od art510335. Wybierz kolor i rozmiar ✨","#kawaii #słodkie #miś #SUZURI"),
("Svenska","Möt kuMa, björnen ritad med krita 🧸💗 På en rosa kawaii-t-shirt av art510335. Välj färg och storlek ✨","#kawaii #söt #nalle #SUZURI"),
("Norsk","Møt kuMa, bjørnen tegnet med fargestift 🧸💗 På en rosa kawaii-t-skjorte fra art510335. Velg farge og størrelse ✨","#kawaii #søt #bjørn #SUZURI"),
("Dansk","Mød kuMa, bjørnen tegnet med farvekridt 🧸💗 På en lyserød kawaii-T-shirt fra art510335. Vælg farve og størrelse ✨","#kawaii #sød #bjørn #SUZURI"),
("Suomi","Tässä kuMa, väriliiduilla piirretty nalle 🧸💗 Vaaleanpunaisessa kawaii-T-paidassa, tekijänä art510335. Valitse väri ja koko ✨","#kawaii #söpö #nalle #SUZURI"),
("Ελληνικά","Γνωρίστε τον kuMa, το αρκουδάκι με κηρομπογιές 🧸💗 Σε ένα ροζ, kawaii μπλουζάκι από τον art510335. Διαλέξτε χρώμα και μέγεθος ✨","#kawaii #χαριτωμένο #αρκουδάκι #SUZURI"),
("עברית","הכירו את kuMa, הדובי המצויר בצבעי פנדה 🧸💗 על חולצת טי ורודה וחמודה של art510335. אפשר לבחור צבע ומידה ✨","#kawaii #חמוד #דובי #SUZURI"),
("Українська","Знайомтеся: kuMa — ведмедик, намальований крейдою 🧸💗 Яскрава рожева кавайна футболка від art510335. Можна обрати колір і розмір ✨","#kawaii #мило #ведмедик #SUZURI"),
("Čeština","Seznamte se s kuMa, medvídkem kresleným pastelkami 🧸💗 Růžové kawaii tričko od art510335. Vyberte si barvu a velikost ✨","#kawaii #roztomilé #medvídek #SUZURI"),
("Magyar","Ismerd meg kuMát, a zsírkrétás macit 🧸💗 Rózsaszín, kawaii póló az art510335-től. Válassz színt és méretet ✨","#kawaii #cuki #maci #SUZURI"),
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
