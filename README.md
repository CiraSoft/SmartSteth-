# 1. Rezime

SmartSteth donosi revoluciju u ranoj dijagnostici kardiovaskularnih bolesti kombinujući moć veštačke inteligencije i telemedicine. Naš proizvod je softversko-hardverski pametni stetoskop koji u realnom vremenu snima, analizira i prepoznaje nepravilnosti u radu srca, omogućavajući svakom pojedincu brzu, jeftinu i visoko pouzdanu proveru zdravlja iz udobnosti svog doma, dok lekarima opšte prakse pruža napredni alat za trijažu.

**NAŠA VIZIJA** je da u svakom domu i svakoj lokalnoj ambulanti postoji pristupačan, digitalni asistent za brzu i tačnu proveru zdravlja srca, smanjujući time procenat zakasnelih dijagnoza kardiovaskularnih problema.

**NAŠA MISIJA** je da kroz modernu tehnologiju i AI inspirišemo poverenje u telemedicinu, obezbedimo preventivnu dijagnostiku i olakšamo svakodnevni rad medicinskih radnika, uz minimalne troškove opreme.

# 2. Kompanijski pregled

Svrha naše kompanije je smanjenje smrtnosti usled kardiovaskularnih bolesti kroz ranu prevenciju. Ideja za SmartSteth nastala je u školskom Mejkers Labu, podstaknuta problemom dugih lista čekanja na kardiološke preglede i nedostupnosti specijalista u ruralnim sredinama. Započeli smo rad sa open-source kodovima, pokušavajući da nateramo računar da preslušava rad srca. Prvi pokušaji sa običnim mikrofonima bili su neuspešni zbog ambijentalnog šuma, ali smo daljim radom razvili sopstvene "bandpass" filtere i istrenirali duboke neuronske mreže na proverenim medicinskim bazama podataka.

Trenutno se nalazimo u fazi potpuno funkcionalnog prototipa (Desktop softver sa integrisanim AI modelom). Program u sekundi daje rezultat klasifikacije srčanih ritmova uz visok procenat pouzdanosti, a u toku su pripreme za prebacivanje sistema na mobilne platforme (Android/iOS).

# 3. Proizvod ili usluga

Naš glavni proizvod, **SmartSteth**, je digitalni stetoskop koji funkcioniše spajanjem specifično prilagođenog mikrofona i softvera na računaru (uskoro i na mobilnom telefonu). Zvuk srca se u realnom vremenu filtrira od spoljašnjih šumova, dok konvolutivne neuronske mreže (AI) izvlače audio-karakteristike (MFCC, Mel spektrogram) i daju dijagnozu u jednoj od sledećih kategorija:
- **Normalan rad srca** (uz opšte preporuke)
- **Ekstrasistola** (preskakanje srca, preuranjeni otkucaji)
- **Šum na srcu** (indikacija mogućih valvularnih mana)

Pored dijagnoze, aplikacija iscrtava EKG-oliki prikaz srčanog signala uživo i meri broj otkucaja u minuti (BPM). 
**Prednosti u odnosu na konkurenciju:** Tradicionalni elektronski stetoskopi (poput Littmann Core uređaja) koštaju od 300 do 500 evra. SmartSteth košta delić te cene, a zahvaljujući naprednom softveru nudi automatsku AI analizu koju većina basnoslovno skupih uređaja u startu nema. Ovo je rešenje koje bukvalno pretvara običan PC u moćnu dijagnostičku opremu.

# 4. Poslovanje

Proces proizvodnje SmartStetha deli se na softverski i hardverski deo. Hardverski deo (prilagođeni mikrofon i rezonator priljubljen uz kožu) dizajnirali smo tako da se može proizvoditi tehnikom 3D štampe po izuzetno niskoj ceni, uz jednostavnu nabavku standardnih elektronskih komponenti (mikrofonskih kapsula). Sklapanje će se u početku obavljati "in-house". 
Softverski deo se isporučuje digitalno, putem licencnih ključeva na našoj platformi. 

Ulaganja su pretežno usmerena ka zakupljivanju i održavanju cloud servera potrebnih za trening kompleksnijih neuronskih mreža i skladištenje baze korisnika. Troškovi proizvodnje pojedinačnog hardverskog senzora iznose oko 10 evra materijala, dok prodajna cena kompleta (Senzor + Softverska doživotna licenca) iznosi 49 evra, čime ostvarujemo visoku profitnu maržu koja omogućava dalje investicije u R&D.

# 5. Tržište i marketing strategija

Tržište digitalnog zdravstva (Digital Health) doživljava eksponencijalni rast nakon pandemije, a svest ljudi o neophodnosti redovnih zdravstvenih provera nikada nije bila veća. Osluškujući potrebe tržišta, uvideli smo dve primarne ciljne grupe:
1. **Pojedinci zabrinuti za zdravlje (B2C)**: Žele uređaj lak za korišćenje kod kuće, koji će im dati trenutni "peace of mind" ili im signalizirati da je vreme za lekara.
2. **Medicinske ustanove i studenti (B2B)**: Telemedicinske klinike, lekari opšte prakse u domovima zdravlja (kojima on služi za precizniju trijažu pacijenata) i edukativni centri za studente medicine.

Naša marketinška strategija bazira se na podizanju svesti o ranom otkrivanju srčanih bolesti, oglašavajući se prevashodno na platformama fokusiranim na zdravlje, medicinskim portalima, i putem "Google Ads" kampanja. Planiramo i agresivnu kampanju na društvenim mrežama, uz fokus na video klipove koji demonstriraju neverovatnu lakoću upotrebe uređaja ("Pritisneš na grudi i softver uradi ostalo").

# 6. Unapređenje prodaje

Naš cilj za prvu godinu je prodaja 1000 licenci/uređaja, prvenstveno fokusirano na domaće tržište.
Naša prodajna strategija počiva na freemium modelu kombinovanom sa direktnom prodajom:
- Besplatna osnovna aplikacija koja omogućava vizuelizaciju rada srca (BPM i snimanje grafika bez AI analize).
- "Premium" nadogradnja koja otključava naprednu AI klasifikaciju i čuvanje istorije pregleda za svog lekara.

Kao metode za unapređenje prodaje planiramo snažne promotivne akcije tokom svetskog dana srca, partnerstva sa uticajnim lekarima (health influencers) i uspostavljanje distributerske mreže preko online apoteka i prodavnica specijalizovanih za zdravu opremu. Učešće na domaćim i regionalnim sajmovima inovacija omogućiće nam "live" demonstracije uređaja prolaznicima, što se pokazalo kao najači alat za brzu prodaju ("Zastani i poslušaj svoje srce").

# 7. Menadžment/upravljanje

Našu kompaniju vodi strukturisan, međunarodni i multidisciplinarni tim podeljen u jasne sektore odgovornosti, uz nadzor poslovnog i stručnog (tehničkog) mentora:
- **Generalni menadžer (CEO)**: Koordinacija timova, direktan kontakt sa investorima i B2B partnerima.
- **Sektor za razvoj softvera (CTO & AI/Data Scientist)**: Kreiranje AI algoritama, nadogradnja i zaštita PyTorch modela, rešavanje bagova i proširenje interfejsa.
- **Sektor za marketing i prodaju**: Istraživanje tržišta, vođenje društvenih mreža, uspostavljanje cenovne politike i upravljanje onlajn oglašavanjem.
- **Sektor za finansije**: Osiguranje stabilnog cash-flowa i nadzor nad utroškom operativnih troškova.

Kanali komunikacije sa našim operaterima i dizajnerima idu direktno preko kompanijskog Trello i Slack radnog prostora, čime održavamo visoku agilnost.

# 8. Celokupan utisak i profitabilnost poslovanja

Poslovanje kompanije pokazuje visok potencijal profitabilnosti prvenstveno zbog prirode softverskog proizvoda gde marginalni trošak dodavanja novog korisnika nakon kompletiranja razvoja teži nuli. Analiza isplativosti pokazuje da uz vrlo konzervativne projekcije prodaje, projektovani troškovi (serveri, licenčna zaštita, inicijalni marketing u iznosu od oko 20.000 EUR godišnje) bivaju anulirani prodajom probijajući "Break-even" tačku već u devetom mesecu operativnog rada prodajom 600 paketa. 

Softver naplaćen kroz SaaS (Software as a Service) model bi kasnije omogućio predvidljive mesečne prihode (na primer, bolnice plaćaju mesečnu pretplatu za korišćenje neograničenog broja analiza po pacijentima), čineći temelj dugoročne i eksponencijalne profitabilnosti.

# 9. Budućnost kompanije

Investicioni potencijal SmartStetha je izuzetan. Naš proizvod je dokaz koncepta koji uz dalja ulaganja može preobraziti celokupan pristup telemedicini. Kratkoročni cilj nam je pokretanje "Kickstarter" kampanje (koja bi obuhvatala rane entuzijaste za naš hardver) i konkurisani na nacionalnim startap grantovima.

Srednjoročni plan predviđa kliničku sertifikaciju, čime bi tehnologiji bio omogućen status zvaničnog medicinskog uređaja ("Medical Device"), što bi otvorilo vrata direktnoj saradnji sa ministarstvima zdravlja.

Dugoročno, naš potencijal je u potpunoj migraciji koda na pametne telefone koji već poseduju visoko osetljive mikrofone i senzore. To bi ukinulo potrebu za dodatnim hardverom. Pored integrisanja softvera za detekciju srčanih mana, naš AI model ćemo proširiti na analizu plućnih tegoba (npr. detekcija asme i rane pneumonije preko zvuka disanja), čime bi SmartSteth postao esencijalni porodični doktor nove generacije, koji nam leži u džepu.
