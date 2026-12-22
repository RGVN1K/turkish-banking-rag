# Answers on dev questions

## G001 - Kartım ile yurt dışı alışveriş yaparken bazen kabul olmuyor, ama online alışverişe ve yurt dışına açık.

Expected: **partial**, answer among the passages: False

K1. Banka Kartları ve Kredi Kartları Hakkında Yönetmelik, Madde 9 - Türkiye’de kurulu kart kuruluşlarının yurt dışında şube veya temsilcilik açmaları, ortaklık kurmaları veya kurulmuş ortaklıklara katılmaları
K2. Banka Kartları ve Kredi Kartları Kanunu, Madde 17 - Kartın kontrol ve kabulü
K3. Banka Kartları ve Kredi Kartları Hakkında Yönetmelik, Madde 8 - Merkezi yurt dışında bulunan kartlı sistem kuruluşlarının Türkiye’de temsilcilik açmaları
K4. Banka Kartları ve Kredi Kartları Hakkında Yönetmelik, Madde 6 - Yurt dışında kurulu banka veya mali kurumların Türkiye’de kart kuruluşu kurmaları veya pay devralmaları
K5. Banka Kartları ve Kredi Kartları Hakkında Yönetmelik, Madde 7 - Merkezi yurt dışında bulunan kartlı sistem kuruluşlarının Türkiye’de şube açmaları

**gemini-lite** (yok): Verilen kaynaklarda kartınızın yurt dışı alışverişlerinde kabul edilmeme nedenine ilişkin bir bilgi bulunmamaktadır.


**qwen** (kismi): Kartınızın yurt dışında fiziki olarak kullanılmaması veya bazı işyerlerinde kabul görmemesi, ilgili mevzuatla doğrudan bir sorun değildir. Mevzuatta kartların yurt dışına açılması ve kullanım hakkı düzenlenmiştir ancak bu durumun teknik veya işyeri politikasına bağlı olduğu belirtilmemiştir [K1].


## G002 - Paramı tamamen kullanılamaz hale getirmeden yine de faize koyabilir miyim, günlük faiz gibi?

Expected: **partial**, answer among the passages: False

K1. Banka Kartları ve Kredi Kartları Hakkında Yönetmelik, Madde 20 - Faiz hesaplaması
K2. Banka Kartları ve Kredi Kartları Kanunu, Madde 26 - Faiz hesaplaması
K3. Tüketicinin Korunması Hakkında Kanun, Madde 24 - Cayma hakkı
K4. Tüketicinin Korunması Hakkında Kanun, Madde 36 - Faiz oranı
K5. Tüketicinin Korunması Hakkında Kanun, Madde 25 - Faiz oranı

**gemini-lite** (yok): Verilen kaynaklarda paranızı faize koyma, yatırım yapma veya günlük faiz getirisi elde etme yöntemleriyle ilgili bir düzenleme bulunmamaktadır. Kaynaklar yalnızca kredi kartı faiz hesaplamaları, tüketici kredisi cayma hakkı ve faiz oranlarıyla ilgilidir.


**qwen** (kismi): Hayır, paramı tamamen kullanılamaz hale getirmeden günlük faize koyamazsınız. Kredi kartından doğan borçlarda bileşik faiz uygulanmaz [K1]. Faiz oranlarını Merkez Bankası belirler ve hesap kesiminden son ödeme tarihine en az 10 gün süre bırakılır [K2].

- [K1] "Temerrüt hali de dahil olmak üzere, kart uygulamasından doğan borçlarda bileşik faiz uygulanmaz."
- [K2] "Türkiye Cumhuriyet Merkez Bankası, azami akdi ve gecikme faiz oranlarını tespit ve ilan etmeye yetkilidir."

## G005 - Borcumun asgarisini ödemek ile tamamını ödemek arasındaki fark ne, ne avantajları oluyor?

Expected: **full**, answer among the passages: True

K1. Banka Kartları ve Kredi Kartları Hakkında Yönetmelik, Madde 17 - Sözleşme şartları
K2. Banka Kartları ve Kredi Kartları Hakkında Yönetmelik, Madde 22 - Kredi kartı limiti ve asgari tutar
K3. Banka Kartları ve Kredi Kartları Hakkında Yönetmelik, Madde 20 - Faiz hesaplaması
K4. Banka Kartları ve Kredi Kartları Kanunu, Madde 3 - Tanımlar
K5. Banka Kartları ve Kredi Kartları Kanunu, Madde 26 - Faiz hesaplaması

**gemini-lite** (tam): Dönem borcunun tamamı yerine sadece asgari tutar veya bir kısmını ödediğinizde, kalan hesap bakiyesi üzerinden faiz hesaplanır [K3]. Asgari tutar ve üzerinde ödeme yapılması durumunda kalan tutara akdi faiz uygulanır [K3]. Asgari tutarın altında ödeme yapılması durumunda ise asgari tutarın ödenmeyen kısmı için gecikme faizi, asgari tutarı aşan kısım için ise akdi faiz uygulanır [K3].

- [K3] "Dönem borcunun bir kısmının ödenmesi halinde kalan hesap bakiyesi üzerinden faiz hesaplanır. Kalan hesap bakiyesine, asgarî tutar ve üzerinde ödeme yapılması durumunda akdi faiz; asgari tutarın altında ödeme yapılması durumunda ise asgari tutarın ödenmeyen kısmı için gecikme faizi, kalan hesap bakiyesinin asgari tutarı aşan kısmı için akdi faiz uygulanır."

**qwen** (kismi): Asgari tutarı ödemekle borcunuz tamamen silinmez; sadece en az ödeme yükümlülüğünü yerine getirmiş olursunuz. Tamamını ödemek ise borcunuzu sıfırlar ve faizden kurtulmanızı sağlar. Asgari tutar, dönem borcunun ödenmesi gereken en az tutarıdır [K4]. Borcun tamamının ödenmesi durumunda faiz artışından etkilenmezsiniz ancak asgari tutar ödemede sadece akdi veya gecikme faizi uygulanır [K1].


## G008 - Hesabımda beklenmeyen hareketler var, çalınmış olabilir. Bunlardan ben mi sorumlu tutulurum?

Expected: **full**, answer among the passages: True

K1. Banka Kartları ve Kredi Kartları Kanunu, Madde 12 - Kartın haksız kullanımı ve sigortalanması
K2. Banka Kartları ve Kredi Kartları Hakkında Yönetmelik, Madde 23 - Kartın haksız kullanımı ve sigortalanması
K3. Banka Kartları ve Kredi Kartları Hakkında Yönetmelik, Madde 17 - Sözleşme şartları
K4. Bankacılık Kanunu, Madde 161 - Diğer kanunlara aykırılıklar
K5. Tüketicinin Korunması Hakkında Kanun, Madde 14 - Ayıplı hizmetten sorumluluk

**gemini-lite** (tam): Kartınızın çalınması halinde, bankaya yapacağınız bildirimden önceki yirmidört saat içinde gerçekleşen hukuka aykırı kullanımlardan yüzelli Yeni Türk Lirası ile sınırlı olarak sorumlu tutulursunuz [K1]. Ancak, hukuka aykırı kullanımın sizin ağır ihmalinize veya kastınıza dayanması ya da bildirim yapılmaması durumlarında bu 150 liralık sınır uygulanmaz [K1].

- [K1] "Kartın ya da 16 ncı maddede belirtilen bilgilerin kaybolması veya çalınması halinde kart hamili, yapacağı bildirimden önceki yirmidört saat içinde gerçekleşen hukuka aykırı kullanımdan doğan zararlardan yüzelli Yeni Türk Lirası ile sınırlı olmak üzere sorumludur."
- [K1] "Hukuka aykırı kullanımın, hamilin ağır ihmaline veya kastına dayanması veya bildirimin yapılmaması hallerinde bu sınır uygulanmaz."

**qwen** (tam): Çalınmış kartınızdan kaynaklanan beklenmeyen hareketlerde, bildirimden önceki 24 saat içinde gerçekleşen işlemlerden sadece 100 Yeni Türk Lirası tutarında sorumlusunuz. Ancak bildirimi yapmazsanız veya şifrenizi kötü niyetli bir şekilde kaybetmişseniz tüm zararlar için sorumlu olursunuz.

- [K1] "kartın ya da 16 ncı maddede belirtilen bilgilerin kaybolması veya çalınması halinde kart hamili, yapacağı bildirimden önceki yirmidört saat içinde gerçekleşen hukuka aykırı kullanımdan doğan zararlardan yüzelli Yeni Türk Lirası ile sınırlı olmak üzere sorumludur."
- [K1] "Hukuka aykırı kullanımın, hamilin ağır ihmaline veya kastına dayanması veya bildirimin yapılmaması hallerinde bu sınır uygulanmaz."
- WARNING, number not in the articles: 100

## G014 - Kartımı kaybettim. Kart yenileme için ücret öder miyim?

Expected: **full**, answer among the passages: True

K1. Finansal Tüketicilerden Alınacak Ücretlere İlişkin Usûl ve Esaslar Hakkında Tebliğ (2020/7), Madde 11 - Banka ve kredi kartı ücretleri
K2. Banka Kartları ve Kredi Kartları Hakkında Yönetmelik, Madde 17 - Sözleşme şartları
K3. Banka Kartları ve Kredi Kartları Kanunu, Madde 9 - Kredi kartı limiti
K4. Banka Kartları ve Kredi Kartları Hakkında Yönetmelik, Madde 23 - Kartın haksız kullanımı ve sigortalanması
K5. Banka Kartları ve Kredi Kartları Kanunu, Madde 12 - Kartın haksız kullanımı ve sigortalanması

**gemini-lite** (tam): Bir takvim yılı içinde kayıp, çalıntı gibi nedenlerle yapılan ilk iki kart yenilemesi için ücret ödemezsiniz [K1]. Ancak, ikiden sonraki kart yenilemelerinde finansal tüketiciden maliyet kadar ücret alınabilir [K1].

- [K1] "Hesap özeti gönderimi, sanal kart oluşturma ve kullanımı ile bir takvim yılı içerisinde kayıp, çalıntı ve benzeri nedenler dolayısıyla gerçekleştirilen iki adede kadar kart yenileme karşılığında ücret alınamaz."
- [K1] "İkiden sonraki kart yenilemelerinde ise finansal tüketiciden maliyet kadar ücret alınabilir."

**qwen** (kismi): Kayıp nedeniyle kart yenileme için ilk iki kart ücretsizdir. Ancak üçüncü ve sonrası için ücret ödemek zorundasınız.

- [K1] "Hesap özeti gönderimi, sanal kart oluşturma ve kullanımı ile bir takvim yılı içerisinde kayıp, çalıntı ve benzeri nedenler dolayısıyla gerçekleştirilen iki adede kadar kart yenileme karşılığında ücret alınamaz."
- [K1] "İkiden sonraki kart yenilemelerinde ise finansal tüketiciden maliyet kadar ücret alınabilir."

## G015 - Ek kart için üyelik ücreti öder miyim?

Expected: **full**, answer among the passages: True

K1. Finansal Tüketicilerden Alınacak Ücretlere İlişkin Usûl ve Esaslar Hakkında Tebliğ (2020/7), Madde 11 - Banka ve kredi kartı ücretleri
K2. Tüketicinin Korunması Hakkında Kanun, Madde 31 - Diğer hususlar
K3. Banka Kartları ve Kredi Kartları Kanunu, Madde 9 - Kredi kartı limiti
K4. Banka Kartları ve Kredi Kartları Kanunu, Madde 21 - Üye işyeri anlaşması yapan kuruluşlar
K5. Banka Kartları ve Kredi Kartları Kanunu, Madde 17 - Kartın kontrol ve kabulü

**gemini-lite** (tam): Asıl karta bağlı ek kredi kartları için yıllık üyelik ücreti ödersiniz, ancak bu ücret asıl kartın yıllık üyelik ücretinin yüzde ellisini geçemez [K1].

- [K1] "Asıl karta bağlı olarak sunulan her bir ek kredi kartının yıllık üyelik ücreti, asıl kartın yıllık üyelik ücretinin yüzde ellisini geçemez."

**qwen** (tam): Evet, ek kart için yıllık üyelik ücreti ödemeniz gerekebilir. Ancak bu ücret en fazla asıl kartın yıllık üyelik ücretinin yüzde 50'sini geçemez. Ayrıca, kredi kartı sadece finansal tüketiciyi borçlandırıcı nitelikteki ilk kullanımı müteakip ve yıllık olarak tahakkuk ettirilebilir.

- [K1] "Birinci ve ikinci fıkralarda yer verilen kartlar dışındaki kredi kartları özelliklerine göre yıllık olarak belirlenen tutar kadar ücretlendirilebilir."
- [K1] "Asıl karta bağlı olarak sunulan her bir ek kredi kartının yıllık üyelik ücreti, asıl kartın yıllık üyelik ücretinin yüzde ellisini geçemez."

## G020 - Yaptığım havale/ EFT yanlış hesaba gönderildiğinden iade oldu, ama banka benden havale/ EFT işlem ücreti alabilir mi?

Expected: **full**, answer among the passages: True

K1. Finansal Tüketicilerden Alınacak Ücretlere İlişkin Usûl ve Esaslar Hakkında Tebliğ (2020/7), Madde 12 - Para ve kıymetli maden transfer işlemleri
K2. Bankacılık Kanunu, Madde 76 - Müşteri hakları
K3. Finansal Tüketicilerden Alınacak Ücretlere İlişkin Usûl ve Esaslar Hakkında Tebliğ (2020/7), Madde 4 - Tanımlar
K4. Finansal Tüketicilerden Alınacak Ücretlere İlişkin Usûl ve Esaslar Hakkında Tebliğ (2020/7), Madde 8 - Ücretlerin iadesi
K5. Banka Kartları ve Kredi Kartları Hakkında Yönetmelik, Madde 17 - Sözleşme şartları

**gemini-lite** (tam): Yanlış hesap nedeniyle yapılan EFT iadelerinde, müşterinin hatası varsa yalnızca Merkez Bankasına ödenen masraflar alınabilir; havale iadelerinde ise yalnızca kamu kurum ve kuruluşlarına veya üçüncü kişilere ödenen ücretler alınabilir, bunların dışındaki işlem ücretleri alınamaz.

- [K1] "Gelen veya giden elektronik fon transfer sistemi işlemlerinde, finansal tüketicinin hatası nedeniyle para iadesi gereken durumlarda, Merkez Bankasına ödenen masraflar dışında finansal tüketiciden herhangi bir ücret alınamaz."
- [K1] "Havalenin iadesi, reddi, devri ya da havale işlemine dair bilgi değişikliği işlemlerinden bir kamu kurum ve kuruluşuna veya üçüncü kişilere ödenen ücretler dışında ücret alınamaz."

**qwen** (tam): Hayır, banka size havale/EFT ücreti alamaz. Hatalı gönderim nedeniyle iade durumunda, Merkez Bankasına ödenen masraflar dışında finansal tüketiciden herhangi bir ücret alınamaz [K1]. Ancak iade işleminden doğan kamu kurumuna veya üçüncü kişilere ödenen ücretler hariçtir [K1].

- [K1] "(2) Gelen veya giden elektronik fon transfer sistemi işlemlerinde, finansal tüketicinin hatası nedeniyle para iadesi gereken durumlarda, Merkez Bankasına ödenen masraflar dışında finansal tüketiciden herhangi bir ücret alınamaz."
- [K1] "(2) Havalenin iadesi, reddi, devri ya da havale işlemine dair bilgi değişikliği işlemlerinden bir kamu kurum ve kuruluşuna veya üçüncü kişilere ödenen ücretler dışında ücret alınamaz."
- WARNING, quote not in the article: "(2) Havalenin iadesi, reddi, devri ya da havale işlemine dair bilgi değişikliği işlemlerinden bir kamu kurum ve kuruluşuna veya üçüncü kişilere ödenen ücretler dışında ücret alınamaz."

## G021 - Banka kira ödemelerim için ev sahibimin hesabına yatırdığım paradan ücret kesebilir mi?

Expected: **full**, answer among the passages: True

K1. Finansal Tüketicilerden Alınacak Ücretlere İlişkin Usûl ve Esaslar Hakkında Tebliğ (2020/7), Madde 14 - ATM kullanımı ve kiralık kasa hizmeti
K2. Finansal Tüketicilerden Alınacak Ücretlere İlişkin Usûl ve Esaslar Hakkında Tebliğ (2020/7), Madde 12 - Para ve kıymetli maden transfer işlemleri
K3. Banka Kartları ve Kredi Kartları Hakkında Yönetmelik, Madde 17 - Sözleşme şartları
K4. Finansal Tüketicilerden Alınacak Ücretlere İlişkin Usûl ve Esaslar Hakkında Tebliğ (2020/7), Madde 10 - Tüketici ve konut finansmanı kredilerine ilişkin ücretler
K5. Finansal Tüketicilerden Alınacak Ücretlere İlişkin Usûl ve Esaslar Hakkında Tebliğ (2020/7), Madde 4 - Tanımlar

**gemini-lite** (kismi): Hesaptan hesaba işyeri ödemelerinde gönderenden ücret alınamaz [K2].

- [K2] "Hesaptan hesaba işyeri ödemelerinde gönderenden ücret alınamaz."

**qwen** (tam): Evet, ev sahibinize para yatırmak için banka size ücret kesebilir. Bu işlem 'hesaptan hesaba işyeri ödemesi' olarak tanımlanır ve bu tür ödemelerde gönderenden ücret alınmaz [K2]. Ancak, eğer bu işlem bir kredi kartı ile yapılmışsa veya başka bir ücret türü (örneğin havale) kullanılmışsa durum değişebilir. Ayrıca, ev sahibinizden para çekmek için ATM kullanmak ücretsizdir ancak bu işlemde ev sahibinize para yatırmak söz konusu değildir [K1].

- [K2] "Hesaptan hesaba işyeri ödemelerinde gönderenden ücret alınamaz."

## G022 - Kendi bankamın ATM'sinden yaptığım işlemler için ücret öder miyim?

Expected: **full**, answer among the passages: True

K1. Finansal Tüketicilerden Alınacak Ücretlere İlişkin Usûl ve Esaslar Hakkında Tebliğ (2020/7), Madde 14 - ATM kullanımı ve kiralık kasa hizmeti
K2. Finansal Tüketicilerden Alınacak Ücretlere İlişkin Usûl ve Esaslar Hakkında Tebliğ (2020/7), Madde 12 - Para ve kıymetli maden transfer işlemleri
K3. Finansal Tüketicilerden Alınacak Ücretlere İlişkin Usûl ve Esaslar Hakkında Tebliğ (2020/7), Madde 4 - Tanımlar
K4. Finansal Tüketicilerden Alınacak Ücretlere İlişkin Usûl ve Esaslar Hakkında Tebliğ (2020/7), Madde 9 - Bilgilendirme
K5. Banka Kartları ve Kredi Kartları Hakkında Yönetmelik, Madde 17 - Sözleşme şartları

**gemini-lite** (tam): Kendi bankanızın ATM'sinden kendi hesabınız için para yatırma, bakiye sorgulama ve bankanın belirlediği limit dahilinde para çekme işlemlerinden ücret ödemezsiniz [K1].

- [K1] "Finansal tüketicinin hesabının bulunduğu kuruluşa ait ATM’lerden kendi hesabı için para yatırma, bakiye sorgulama ve ilgili kuruluş tarafından belirlenen limit dâhilinde yapılan para çekme işlemlerinden ücret alınamaz."

**qwen** (tam): Kendi bankanızın ATM'sinden yaptığınız işlemlerde ücret ödemiyorsunuz. Hesabınızda bulunan kuruluşa ait cihazlardan kendi hesabınıza para yatırma, bakiye sorgulama ve belirlenen limit dahilinde çekme işlemi için ücret talep edilemez [K1].

- [K1] "(1) Finansal tüketicinin hesabının bulunduğu kuruluşa ait ATM'lerden kendi hesabı için para yatırma, bakiye sorgulama ve ilgili kuruluş tarafından belirlenen limit dâhilinde yapılan para çekme işlemlerinden ücret alınamaz."

## G023 - Başka banka ATM'sinden yaptığım işlemler için ücret öder miyim?

Expected: **full**, answer among the passages: True

K1. Finansal Tüketicilerden Alınacak Ücretlere İlişkin Usûl ve Esaslar Hakkında Tebliğ (2020/7), Madde 14 - ATM kullanımı ve kiralık kasa hizmeti
K2. Finansal Tüketicilerden Alınacak Ücretlere İlişkin Usûl ve Esaslar Hakkında Tebliğ (2020/7), Madde 12 - Para ve kıymetli maden transfer işlemleri
K3. Finansal Tüketicilerden Alınacak Ücretlere İlişkin Usûl ve Esaslar Hakkında Tebliğ (2020/7), Madde 4 - Tanımlar
K4. Banka Kartları ve Kredi Kartları Hakkında Yönetmelik, Madde 17 - Sözleşme şartları
K5. Finansal Tüketicilerden Alınacak Ücretlere İlişkin Usûl ve Esaslar Hakkında Tebliğ (2020/7), Madde 9 - Bilgilendirme

**gemini-lite** (tam): Yurt içi başka banka ATM'sinden yapılan işlemler için ücret ödeyebilirsiniz. Bu ücret, diğer kuruluşa ödenen tutar ile bu tutarın azami yüzde onbeşine kadar belirlenebilecek tutar toplamını aşmayacak şekilde, bankanızla aranızdaki sözleşmeye göre belirlenir veya işlem anında onayın alınmasıyla tahsil edilebilir [K1].

- [K1] "Yurtiçi başka kuruluş ATM’si vasıtası ile gerçekleştirilen işlemlerden alınabilecek ücret, diğer kuruluşa işlem karşılığı ödenen tutar ile bu tutarın azami yüzde onbeşine kadar belirlenebilecek tutar toplamını aşmayacak şekilde, finansal tüketici ile ilgili kuruluş arasında düzenlenen sözleşme çerçevesinde belirlenir veya işlem anında finansal tüketicinin onayı alınarak tahsil edilebilir."

**qwen** (kismi): Evet, başka bankanın ATM'sinden yaptığınız işlemler için ücret ödeyebilirsiniz. Bu ücretler, işlem tutarınızla birlikte sözleşmenizdeki şartlara veya onayınıza göre belirlenir. Ancak kiralık kasaya gittiğinizde herhangi bir ücret alınamaz.

- [K1] "(2) Yurtiçi başka kuruluş ATM'si vasıtası ile gerçekleştirilen işlemlerden alınabilecek ücret, diğer kuruluşa işlem karşılığı ödenen tutar ile bu tutarın azami yüzde onbeşine kadar belirlenebilecek tutar toplamını aşmayacak şekilde, finansal tüketici ile ilgili kuruluş arasında düzenlenen sözleşme çerçevesinde belirlenir veya işlem anında finansal tüketicinin onayı alınarak tahsil edilebilir."
- [K1] "(3) Kiralık kasa ziyaretine ilişkin herhangi bir ücret alınamaz."

## G029 - Kredi sözleşmesine ilişkin hesap açılması durumunda bu hesaptan ücret alınabilir mi?

Expected: **full**, answer among the passages: True

K1. Finansal Tüketicilerden Alınacak Ücretlere İlişkin Usûl ve Esaslar Hakkında Tebliğ (2020/7), Madde 10 - Tüketici ve konut finansmanı kredilerine ilişkin ücretler
K2. Tüketicinin Korunması Hakkında Kanun, Madde 31 - Diğer hususlar
K3. Tüketicinin Korunması Hakkında Kanun, Madde 39 - Diğer hususlar
K4. Banka Kartları ve Kredi Kartları Hakkında Yönetmelik, Madde 17 - Sözleşme şartları
K5. Finansal Tüketicilerden Alınacak Ücretlere İlişkin Usûl ve Esaslar Hakkında Tebliğ (2020/7), Madde 13 - Mevduat ve katılım fonu işlemleri

**gemini-lite** (tam): Belirli süreli kredi sözleşmesine ilişkin bir hesap açılması ve bu hesaptan sadece kredi ile ilgili işlemler yapılması durumunda, bu hesaba ilişkin herhangi bir ücret veya masraf talep edilemez [K1, K2]. Bu hesap, finansal tüketicinin aksine yazılı talebi olmaması hâlinde kredinin ödenmesi ile kapanır [K1].

- [K1] "Belirli süreli kredi sözleşmesine ilişkin bir hesap açılması ve bu hesaptan sadece kredi ile ilgili işlemler yapılması durumunda, bu hesaba ilişkin herhangi bir ücret alınamaz."
- [K2] "Belirli süreli kredi sözleşmesine ilişkin bir hesap açılması ve bu hesaptan sadece kredi ile ilgili işlemler yapılması durumunda, tüketiciden bu hesaba ilişkin herhangi bir isim altında ücret veya masraf talep edilemez."

**qwen** (tam): Evet, belirli süreli kredi sözleşmesine ilişkin hesap açılabilir ancak bu hesaptan hiçbir ücret alınmaz. Bu hesap sadece kredi işlemleri için kullanılmalı ve tüketicinin aksine yazılı talebi yoksa kredi ödenince kapanır [K1].

- [K1] "(7) Belirli süreli kredi sözleşmesine ilişkin bir hesap açılması ve bu hesaptan sadece kredi ile ilgili işlemler yapılması durumunda, bu hesaba ilişkin herhangi bir ücret alınamaz."
- [K2] "(1) Belirli süreli kredi sözleşmesine ilişkin bir hesap açılması ve bu hesaptan sadece kredi ile ilgili işlemler yapılması durumunda, tüketiciden bu hesaba ilişkin herhangi bir isim altında ücret veya masraf talep edilemez."
- [K3] "(1) Konut finansmanı sözleşmesine ilişkin bir hesap açılması ve bu hesaptan sadece kredi ile ilgili işlemler yapılması durumunda, tüketiciden bu hesaba ilişkin herhangi bir isim altında ücret veya masraf talep edilemez."

## G032 - Mesafeli yolla (telefon, internet vb. aracılığıyla) kullanılan krediden cayma hakkı var mıdır?

Expected: **full**, answer among the passages: True

K1. Tüketicinin Korunması Hakkında Kanun, Madde 49 - Finansal hizmetlere ilişkin mesafeli sözleşmeler
K2. Tüketicinin Korunması Hakkında Kanun, Madde 48 - Mesafeli sözleşmeler
K3. Tüketicinin Korunması Hakkında Kanun, Madde 50 - Devre tatil ve uzun süreli tatil hizmeti sözleşmeleri
K4. Tüketicinin Korunması Hakkında Kanun, Madde 24 - Cayma hakkı
K5. Tüketicinin Korunması Hakkında Kanun, Madde 18 - Cayma hakkı

**gemini-lite** (tam): Mesafeli yolla kullanılan krediler dahil olmak üzere finansal hizmetlere ilişkin mesafeli sözleşmelerden on dört gün içinde herhangi bir gerekçe göstermeksizin ve cezai şart ödemeksizin cayma hakkı bulunmaktadır [K1]. Bu hakkın kullanılabilmesi için cayma bildiriminin bu süre içinde sağlayıcıya yöneltilmiş olması yeterlidir [K1]. Sağlayıcı, cayma hakkı konusunda tüketicinin bilgilendirildiğini ispat etmekle yükümlüdür [K1].

- [K1] "Tüketici, finansal hizmetlere ilişkin mesafeli sözleşmelerden on dört gün içinde herhangi bir gerekçe göstermeksizin ve cezai şart ödemeksizin cayma hakkına sahiptir."

**qwen** (tam): Evet, mesafeli yolla alınan kredisinizden 14 gün içinde hiçbir gerekçe göstermeden cayma hakkınız vardır. Bu süre içinde kredi verene bildirim göndermeniz yeterlidir. Ancak dikkat etmeniz gereken önemli bir durum şudur: Eğer kredi borcunun tamamını cayma bildiriminizden önce öderseniz, bu haklarınızın uygulanması için ayrıca bir bildirim yapmanız gerekmez.

- [K1] "Tüketici, on dört gün içinde herhangi bir gerekçe göstermeksizin ve cezai şart ödemeksizin sözleşmenin kâğıt üzerinde yazılı bir örneğini talep edebilir."
- [K4] "Tüketici, on dört gün içinde herhangi bir gerekçe göstermeksizin ve cezai şart ödemeksizin tüketici kredisi sözleşmesinden cayma hakkına sahiptir."
- WARNING, quote not in the article: "Tüketici, on dört gün içinde herhangi bir gerekçe göstermeksizin ve cezai şart ödemeksizin sözleşmenin kâğıt üzerinde yazılı bir örneğini talep edebilir."

## G034 - Tüketici kredisinin vadesinden önce ödenmesi durumunda herhangi bir indirim söz konusu mudur?

Expected: **full**, answer among the passages: True

K1. Tüketicinin Korunması Hakkında Kanun, Madde 37 - Erken ödeme
K2. Tüketicinin Korunması Hakkında Kanun, Madde 27 - Erken ödeme
K3. Tüketicinin Korunması Hakkında Kanun, Madde 20 - Erken ödeme
K4. Finansal Tüketicilerden Alınacak Ücretlere İlişkin Usûl ve Esaslar Hakkında Tebliğ (2020/7), Madde 10 - Tüketici ve konut finansmanı kredilerine ilişkin ücretler
K5. Tüketicinin Korunması Hakkında Kanun, Madde 30 - Bağlı krediler

**gemini-lite** (tam): Tüketici kredisinin vadesinden önce ödenmesi durumunda kredi veren, erken ödenen miktara göre gerekli tüm faiz ve diğer maliyet unsurlarına ilişkin indirim yapmakla yükümlüdür [K2].

- [K2] "Tüketici, vadesi gelmemiş bir veya birden çok taksit ödemesinde bulunabilir veya kredi borcunun tamamını erken ödeyebilir."
- [K2] "Bu hâllerde kredi veren, erken ödenen miktara göre gerekli tüm faiz ve diğer maliyet unsurlarına ilişkin indirim yapmakla yükümlüdür."

**qwen** (tam): Evet, tüketici kredisinin vadesinden önce ödenmesi durumunda indirim söz konusudur. Tüketici erken ödeme yaparsa, kredi veren veya satıcı/faiz ve diğer maliyet unsurlarına ilişkin indirim yapmakla yükümlüdür [K1][K2][K3].

- [K1] "(1) Tüketici, vadesi gelmemiş bir veya birden çok taksit ödemesinde bulunabileceği gibi, konut finansmanı borcunun tamamını erken ödeyebilir. Bu hâllerde, konut finansmanı kuruluşu, erken ödenen miktara göre gerekli tüm faiz ve diğer maliyet unsurlarına ilişkin indirim yapmakla yükümlüdür."
- [K2] "(1) Tüketici, vadesi gelmemiş bir veya birden çok taksit ödemesinde bulunabilir veya kredi borcunun tamamını erken ödeyebilir. Bu hâllerde kredi veren, erken ödenen miktara göre gerekli tüm faiz ve diğer maliyet unsurlarına ilişkin indirim yapmakla yükümlüdür."
- [K3] "(1) Tüketici, borçlandığı toplam miktarı önceden ödeyebileceği gibi vadesi gelmemiş bir ya da birden çok taksit ödemesinde de bulunabilir. Her iki durumda da satıcı veya sağlayıcı, faiz veya komisyon aldığı durumlarda ödenen miktara göre gerekli tüm faiz ve komisyon indirimini yapmakla yükümlüdür."

## G036 - Bağlı kredi kullanılması durumunda malın veya hizmetin hiç ya da gereği gibi teslim veya ifa edilmemesinden ötürü satıcı/sağlayıcı ile birlikte banka da sorumlu mudur?

Expected: **full**, answer among the passages: True

K1. Tüketicinin Korunması Hakkında Kanun, Madde 30 - Bağlı krediler
K2. Tüketicinin Korunması Hakkında Kanun, Madde 35 - Bağlı krediler
K3. Tüketicinin Korunması Hakkında Kanun, Madde 48 - Mesafeli sözleşmeler
K4. Tüketicinin Korunması Hakkında Kanun, Madde 8 - Ayıplı mal
K5. Tüketicinin Korunması Hakkında Kanun, Madde 17 - Taksitle satış sözleşmeleri

**gemini-lite** (tam): Bağlı kredi kullanılması durumunda, mal veya hizmetin hiç ya da gereği gibi teslim veya ifa edilmemesi halinde satıcı, sağlayıcı ve kredi veren banka müteselsilen sorumludur [K1]. Kredi verenin sorumluluğu, kullanılan kredi miktarı ile sınırlı olmak üzere bir yıldır [K1].

- [K1] "Bağlı kredilerde, mal veya hizmet hiç ya da gereği gibi teslim veya ifa edilmez ise satıcı, sağlayıcı ve kredi veren, tüketicinin satış sözleşmesinden dönme veya bedelden indirim hakkını kullanması hâlinde müteselsilen sorumludur."

**qwen** (kismi): Evet, malın hiç ya da gereği gibi teslim edilmemesi durumunda banka (kredi veren) satıcı/sağlayıcı ile birlikte sorumlu olabilir. Ancak bu sorumluluk sadece bağlı kredi sözleşmesi geçerliyse ve mal ayıplıysa veya teslim edilmezse söz konusu olur. Sorumluluk süresi, malın teslim edilmediği durumlarda teslim tarihinden itibaren bir yıldır [K4].

- [K4] "(3) Sözleşmeye konu olan malın, sözleşmede kararlaştırılan süre içinde teslim edilmemesi veya montajının satıcı tarafından veya onun sorumluluğu altında gerçekleştirildiği durumlarda gereği gibi monte edilmemesi sözleşmeye aykırı ifa olarak değerlendirilir."
- [K4] "(2) Ambalajında, etiketinde, tanıtma ve kullanma kılavuzunda, internet portalında ya da reklam ve ilanlarında yer alan özelliklerinden bir veya birden fazlasını taşımayan; satıcı tarafından bildirilen veya teknik düzenlemesinde tespit edilen niteliğe aykırı olan; muadili olan malların kullanım amacını karşılamayan, tüketicinin makul olarak beklediği faydaları azaltan veya ortadan kaldıran maddi, hukuki veya ekonomik eksiklikler içeren mallar da ayıplı olarak kabul edilir."
- [K4] "(1) Ayıplı mal, tüketiciye teslimi anında, taraflarca kararlaştırılmış olan örnek ya da modele uygun olmaması ya da objektif olarak sahip olması gereken özellikleri taşımaması nedeniyle sözleşmeye aykırı olan maldır."
- [K4] "(3) Sözleşmeye konu olan malın, sözleşmede kararlaştırılan süre içinde teslim edilmemesi veya montajının satıcı tarafından veya onun sorumluluğu altında gerçekleştirildiği durumlarda gereği gibi monte edilmemesi sözleşmeye aykırı ifa olarak değerlendirilir."

## G037 - Tüketicinin bilgisi dışında hesabından ve kredi kartından 3. şahıslar tarafından çekilen veya harcanan ücretlerin iadesi taleplerinde ne yapılmalıdır? Bankalarda oluşan güvenlik zafiyeti ile tüketicilerin 3D secure şifresini gönderememeleri ve tüketicilerin hesabından para tahsil edilmesi halinde tüketiciler bankaya başvurabilir mi?

Expected: **full**, answer among the passages: False

K1. Finansal Tüketicilerden Alınacak Ücretlere İlişkin Usûl ve Esaslar Hakkında Tebliğ (2020/7), Madde 8 - Ücretlerin iadesi
K2. Tüketicinin Korunması Hakkında Kanun, Madde 31 - Diğer hususlar
K3. Banka Kartları ve Kredi Kartları Hakkında Yönetmelik, Madde 17 - Sözleşme şartları
K4. Bankacılık Kanunu, Madde 76 - Müşteri hakları
K5. Banka Kartları ve Kredi Kartları Kanunu, Madde 3 - Tanımlar

**gemini-lite** (kismi): Tüketiciler, iradeleri dışında gerçekleşen herhangi bir işlemi öğrenmeleri durumunda kart çıkaran kuruluşa derhal bildirim yapmak zorundadır [K3]. Kaynaklarda güvenlik zafiyeti veya 3D secure şifresiyle ilgili özel bir düzenleme bulunmamaktadır.

- [K3] "Kart hamilinin, kartı ve kartın kullanılması için gerekli şifre bilgilerini güvenli bir şekilde koruması ve bu bilgilerin başkaları tarafından kullanılmasına engel olacak önlemleri alması gerektiği, bunların kaybolması, çalınması halinde veya iradesi dışında gerçekleşmiş herhangi bir işlemi öğrenmesi durumunda kart çıkaran kuruluşa derhal bildirim yapmak zorunda olduğuna"

**qwen** (kismi): Tüketicinin bilgisi dışında hesaplarından çekilen ücretlerin iadesi için, tüketicin şifre bilgilerini koruma yükümlülüğüne rağmen ihmal etmemiş olması ve kuruluşa 24 saat içinde bildirimde bulunması gerekir. Bildirim 24 saat içinde yapılmazsa veya tüketicinde ağır ihmal/kast varsa zarar tazmini sınırlı değildir. Ayrıca, bildirimin 24 saat içinde yapılması durumunda tüketicin sorumlu tutulacak zarar miktarı Yeni Türk Lirası ile sınırlıdır [K3].

- [K3] "Kart hamilinin, kartı ve kartın kullanılması için gerekli şifre bilgilerini güvenli bir şekilde koruması ve bu bilgilerin başkaları tarafından kullanılmasına engel olacak önlemleri alması gerektiği, bunların kaybolması, çalınması halinde veya iradesi dışında gerçekleşmiş herhangi bir işlemi öğrenmesi durumunda kart çıkaran kuruluşa derhal bildirim yapmak zorunda olduğuna,"
- [K3] "Kart hamilinin, kart çıkaran kuruluşa yapacağı bildirimden önceki yirmidört saat içinde gerçekleşen hukuka aykırı kullanımdan doğan zararlardan yüzelli Yeni Türk Lirası ile sınırlı olmak üzere sorumlu olduğuna,"
- [K3] "Hukuka aykırı kullanımın, hamilin ağır ihmaline veya kastına dayanması veya bildirimin yirmidört saat içinde yapılmaması hallerinde bu sınırın uygulanmayacağına,"

## G042 - Kredi kartı faiz oranları nelerdir?

Expected: **partial**, answer among the passages: False

K1. Banka Kartları ve Kredi Kartları Kanunu, Madde 26 - Faiz hesaplaması
K2. Banka Kartları ve Kredi Kartları Hakkında Yönetmelik, Madde 28/A - İntibak
K3. Banka Kartları ve Kredi Kartları Hakkında Yönetmelik, Madde 20 - Faiz hesaplaması
K4. Banka Kartları ve Kredi Kartları Hakkında Yönetmelik, Madde 24 - İlgili kuruluşlarca temin edilecek bilgiler
K5. Banka Kartları ve Kredi Kartları Kanunu, Geçici Madde 5

**gemini-lite** (tam): Kredi kartı akdi ve gecikme faiz oranlarını Türkiye Cumhuriyet Merkez Bankası belirler ve ilan eder [K1].

- [K1] "Türkiye Cumhuriyet Merkez Bankası, azami akdi ve gecikme faiz oranlarını tespit ve ilan etmeye yetkilidir."

**qwen** (kismi): Kredi kartı için akdi ve gecikme faiz oranlarını Türkiye Cumhuriyet Merkez Bankası tespit ve ilan eder. Bu oranlar her zaman aynı değildir ve kaynaklarda belirtilmemiştir. Ayrıca, temerrüt hali dahil olmak üzere kredi kartından doğan borçlarda bileşik faiz uygulanmaz.

- [K1] "Türkiye Cumhuriyet Merkez Bankası, azami akdi ve gecikme faiz oranlarını tespit ve ilan etmeye yetkilidir."
- [K3] "Temerrüt hali de dahil olmak üzere, kart uygulamasından doğan borçlarda bileşik faiz uygulanmaz."

## G043 - Faiz nasıl hesaplanır ve limit aşım faizi nedir?

Expected: **full**, answer among the passages: True

K1. Banka Kartları ve Kredi Kartları Kanunu, Madde 26 - Faiz hesaplaması
K2. Banka Kartları ve Kredi Kartları Hakkında Yönetmelik, Madde 20 - Faiz hesaplaması
K3. Banka Kartları ve Kredi Kartları Hakkında Yönetmelik, Madde 24 - İlgili kuruluşlarca temin edilecek bilgiler
K4. Banka Kartları ve Kredi Kartları Hakkında Yönetmelik, Madde 17 - Sözleşme şartları
K5. Tüketicinin Korunması Hakkında Kanun, Madde 24 - Cayma hakkı

**gemini-lite** (tam): Dönem borcunun bir kısmının ödenmesi durumunda, kalan hesap bakiyesi üzerinden faiz hesaplanır. Asgari tutar ve üzerinde ödeme yapıldığında akdi faiz, asgari tutarın altında ödeme yapıldığında gecikme faizi uygulanır [K1]. Kart limitinin aşılması durumunda ise, limitin yüzde yirmisini geçmemesi, bir sonraki hesap döneminde kapatılması ve bir takvim yılında ikiden fazla olmaması koşuluyla, aşılan miktara işlem tarihi ile ödeme tarihi arasındaki süre için akdi faiz uygulanır [K4].

- [K1] "Dönem borcunun bir kısmının ödenmesi halinde kalan hesap bakiyesi üzerinden faiz hesaplanır."
- [K1] "Kalan hesap bakiyesine, asgarî tutar ve üzerinde ödeme yapılması durumunda akdi faiz, asgarî tutarın altında ödeme yapılması durumunda ise gecikme faizi uygulanır."
- [K4] "tahsis edilen limitin yüzde yirmisini geçmemesi ve bir sonraki hesap döneminde kapatılması koşuluyla, bir takvim yılında ikiden fazla olmamak üzere, kart limitinde aşım oluşması halinde, aşılan miktara işlem tarihi ile ödeme tarihi arasındaki süre için akdi faiz yürütüleceğine"

**qwen** (tam): Faiz hesaplamasında borcun bir kısmı ödenirse kalan tutar üzerinden hesaplanır. Ödeme asgari tutarı geçerse akdi, geçmezse gecikme faizi uygulanır. Limit aşımı durumunda ise aşılan miktara işlem tarihi ile ödeme tarihi arasındaki süre için akdi faiz yürütülür.

- [K1] "Dönem borcunun bir kısmının ödenmesi halinde kalan hesap bakiyesi üzerinden faiz hesaplanır."
- [K2] "Kalan hesap bakiyesine, asgarî tutar ve üzerinde ödeme yapılması durumunda akdi faiz; asgari tutarın altında ödeme yapılması durumunda ise asgari tutarın ödenmeyen kısmı için gecikme faizi, kalan hesap bakiyesinin asgari tutarı aşan kısmı için akdi faiz uygulanır."
- [K4] "f) Kanunun 9 uncu maddesi uyarınca belirlenecek kredi kartı limitinin kart çıkaran kuruluşun insiyatifi dışında kart hamilinin harcamalarıyla aşılması durumunda veya tahsis edilen limitin yüzde yirmisini geçmemesi ve bir sonraki hesap döneminde kapatılması koşuluyla, bir takvim yılında ikiden fazla olmamak üzere, kart limitinde aşım oluşması halinde, aşılan miktara işlem tarihi ile ödeme tarihi arasındaki süre için akdi faiz yürütüleceğine,"

## G044 - Kredi kartımın kaybolması veya çalınması durumunda ne yapmam gerekiyor?

Expected: **full**, answer among the passages: True

K1. Banka Kartları ve Kredi Kartları Hakkında Yönetmelik, Madde 23 - Kartın haksız kullanımı ve sigortalanması
K2. Banka Kartları ve Kredi Kartları Kanunu, Madde 12 - Kartın haksız kullanımı ve sigortalanması
K3. Banka Kartları ve Kredi Kartları Kanunu, Madde 16 - Bildirim zorunluluğu
K4. Banka Kartları ve Kredi Kartları Hakkında Yönetmelik, Madde 17 - Sözleşme şartları
K5. Banka Kartları ve Kredi Kartları Kanunu, Madde 37 - Gerçeğe aykırı beyan, sözleşme ve eki belgelerde sahtecilik

**gemini-lite** (tam): Kredi kartınızın kaybolması, çalınması veya iradesiniz dışında bir işlem gerçekleşmesi durumunda kart çıkaran kuruluşa derhal bildirimde bulunmanız gerekmektedir [K3].

- [K3] "Kart hamili, kendisine tevdi edilen kartı ve kartın kullanılması bir kod numarası, şifre veya kimliği belirleyici başka bir yöntemin kullanılmasını gerektiriyorsa bu bilgileri güvenli bir şekilde korumak ve başkaları tarafından kullanılmasına engel olacak önlemleri almak, kartın kaybolması, çalınması veya iradesi dışında gerçekleşmiş herhangi bir işlemi öğrenmesi halinde kart çıkaran kuruluşa derhal haberdar etmek zorundadır."
- WARNING, quote not in the article: "Kart hamili, kendisine tevdi edilen kartı ve kartın kullanılması bir kod numarası, şifre veya kimliği belirleyici başka bir yöntemin kullanılmasını gerektiriyorsa bu bilgileri güvenli bir şekilde korumak ve başkaları tarafından kullanılmasına engel olacak önlemleri almak, kartın kaybolması, çalınması veya iradesi dışında gerçekleşmiş herhangi bir işlemi öğrenmesi halinde kart çıkaran kuruluşa derhal haberdar etmek zorundadır."

**qwen** (tam): Kredi kartınız kaybolduysa veya çalındıysa, kartı ve şifrenizi başkaları tarafından kullanılmaması için güvenli tutmakla yükümlüsünüz. Kartınızı kaybettiğiniz veya çalıntı olduğunuzu öğrenmeniz durumunda kart çıkaran kuruluşa derhal bildirim yapmanız gerekir.

- [K3] "Kart hamili, kendisine tevdi edilen kartı ve kartın kullanılması bir kod numarası, şifre veya kimliği belirleyici başka bir yöntemin kullanılmasını gerektiriyorsa bu bilgileri güvenli bir şekilde korumak ve başkaları tarafından kullanılmasına engel olacak önlemleri almak, kartın kaybolması, çalınması veya iradesi dışında gerçekleşmiş herhangi bir işlemi öğrenmesi halinde kart çıkaran kuruluşu derhal haberdar etmek zorundadır."
- [K4] "b) Kart hamilinin, kartı ve kartın kullanılması için gerekli şifre bilgilerini güvenli bir şekilde koruması ve bu bilgilerin başkaları tarafından kullanılmasına engel olacak önlemleri alması gerektiği, bunların kaybolması, çalınması halinde veya iradesi dışında gerçekleşmiş herhangi bir işlemi öğrenmesi durumunda kart çıkaran kuruluşa derhal bildirim yapmak zorunda olduğu,"

## G046 - Kişisel Veri Nedir?

Expected: **full**, answer among the passages: True

K1. Kişisel Verilerin Korunması Kanunu, Madde 3 - Tanımlar
K2. Kişisel Verilerin Korunması Kanunu, Madde 6 - Özel nitelikli kişisel verilerin işlenme şartları
K3. Kişisel Verilerin Korunması Kanunu, Madde 8 - Kişisel verilerin aktarılması
K4. Kişisel Verilerin Korunması Kanunu, Madde 9 - Kişisel verilerin yurt dışına aktarılması
K5. Kişisel Verilerin Korunması Kanunu, Madde 4 - Genel ilkeler

**gemini-lite** (tam): Kişisel veri, kimliği belirli veya belirlenebilir gerçek kişiye ilişkin her türlü bilgidir [K1].

- [K1] "Kişisel veri: Kimliği belirli veya belirlenebilir gerçek kişiye ilişkin her türlü bilgiyi, ifade eder."
- WARNING, quote not in the article: "Kişisel veri: Kimliği belirli veya belirlenebilir gerçek kişiye ilişkin her türlü bilgiyi, ifade eder."

**qwen** (tam): Kişisel veri, kimliği belirli veya belirlenebilir bir gerçek kişiyle ilgili her türlü bilgi olarak tanımlanır [K1].

- [K1] ""Kişisel veri: Kimliği belirli veya belirlenebilir gerçek kişiye ilişkin her türlü bilgiyi""

## G048 - Açık Rıza Geri Alınabilir mi?

Expected: **none**, answer among the passages: False

K1. Kişisel Verilerin Korunması Kanunu, Madde 3 - Tanımlar
K2. Kişisel Verilerin Korunması Kanunu, Madde 8 - Kişisel verilerin aktarılması
K3. Kişisel Verilerin Korunması Kanunu, Madde 9 - Kişisel verilerin yurt dışına aktarılması
K4. Kişisel Verilerin Korunması Kanunu, Madde 5 - Kişisel verilerin işlenme şartları
K5. Bankacılık Kanunu, Madde 61 - Mevduatın ve katılım fonunun çekilmesi

**gemini-lite** (yok): Verilen kaynaklarda açık rızanın geri alınmasına ilişkin herhangi bir bilgi bulunmamaktadır.


**qwen** (kismi): Açık rıza geri alınamaz. Kişisel verilerin yurt dışına aktarılması için gerekli olan yeterlilik kararı bulunmuyorsa, bu durumun dışında açık rıza ile veri aktarımı yapılabilir [K3]. Ancak genel kişisel veri işleme şartlarında açık riza aranmazsa, veriler işlenemez [K4].

- [K1] ""Açık rıza: Belirli bir konuya ilişkin, bilgilendirilmeye dayanan ve özgür iradeyle açıklanan rızayı,""
- [K2] ""Kişisel veriler, ilgili kişinin açık rızası olmaksızın aktarılamaz.""

## G049 - Kişisel Verilerin İşlenme Şartları Nelerdir?

Expected: **full**, answer among the passages: True

K1. Kişisel Verilerin Korunması Kanunu, Madde 5 - Kişisel verilerin işlenme şartları
K2. Kişisel Verilerin Korunması Kanunu, Madde 6 - Özel nitelikli kişisel verilerin işlenme şartları
K3. Kişisel Verilerin Korunması Kanunu, Madde 4 - Genel ilkeler
K4. Kişisel Verilerin Korunması Kanunu, Madde 11 - İlgili kişinin hakları
K5. Kişisel Verilerin Korunması Kanunu, Madde 28 - İstisnalar

**gemini-lite** (tam): Kişisel verileriniz kural olarak açık rızanız olmadan işlenemez [K1]. Ancak kanunlarda açıkça öngörülmesi, bir sözleşmenin kurulması veya ifasıyla doğrudan ilgili olması, bankanın hukuki yükümlülüğünü yerine getirebilmesi, verinin kendiniz tarafından alenileştirilmiş olması veya bir hakkın tesisi, korunması ya da veri sorumlusunun meşru menfaatleri için zorunlu olması gibi durumlarda açık rızanız aranmaksızın işlenebilir [K1].

- [K1] "Kişisel veriler ilgili kişinin açık rızası olmaksızın işlenemez."
- [K1] "Aşağıdaki şartlardan birinin varlığı hâlinde, ilgili kişinin açık rızası aranmaksızın kişisel verilerinin işlenmesi mümkündür:"

**qwen** (tam): Kişisel veriler ilgili kişinin açık rızası olmadan işlenemez [K1]. Özel nitelikli veriler için de aynı kural geçerlidir ancak kanunda açıkça öngörüldüğü veya hukuki yükümlülük gerektirdiği gibi özel istisnalar da mevcuttur [K2].

- [K1] "Kişisel veriler ilgili kişinin açık rızası olmaksızın işlenemez."
- [K2] "Özel nitelikli kişisel verilerin işlenmesi yasaktır. Ancak bu verilerin işlenmesi; İlgili kişinin açık rızasının olması, Kanunlarda açıkça öngörülmesi..."
- WARNING, quote not in the article: "Özel nitelikli kişisel verilerin işlenmesi yasaktır. Ancak bu verilerin işlenmesi; İlgili kişinin açık rızasının olması, Kanunlarda açıkça öngörülmesi..."

## G051 - Veri Sorumlusunun Aydınlatma Yükümlülüğünün Kapsamı Nedir?

Expected: **full**, answer among the passages: True

K1. Kişisel Verilerin Korunması Kanunu, Madde 10 - Veri sorumlusunun aydınlatma yükümlülüğü
K2. Kişisel Verilerin Korunması Kanunu, Madde 28 - İstisnalar
K3. Kişisel Verilerin Korunması Kanunu, Madde 18 - Kabahatler
K4. Kişisel Verilerin Korunması Kanunu, Madde 12 - Veri güvenliğine ilişkin yükümlülükler
K5. Kişisel Verilerin Korunması Kanunu, Madde 22 - Kurulun görev ve yetkileri

**gemini-lite** (tam): Veri sorumlusu veya yetkilendirdiği kişi, kişisel verilerin elde edilmesi sırasında ilgili kişilere; kendi kimliği ve varsa temsilcisinin kimliği, verilerin hangi amaçla işleneceği, kimlere ve hangi amaçla aktarılabileceği, toplama yöntemi ve hukuki sebebi ile diğer hakları konusunda bilgi vermekle yükümlüdür [K1].

- [K1] "Kişisel verilerin elde edilmesi sırasında veri sorumlusu veya yetkilendirdiği kişi, ilgili kişilere; veri sorumlusunun ve varsa temsilcisinin kimliği, kişisel verilerin hangi amaçla işleneceği, işlenen kişisel verilerin kimlere ve hangi amaçla aktarılabileceği, kişisel veri toplamanın yöntemi ve hukuki sebebi, 11 inci maddede sayılan diğer hakları, konusunda bilgi vermekle yükümlüdür."
- WARNING, quote not in the article: "Kişisel verilerin elde edilmesi sırasında veri sorumlusu veya yetkilendirdiği kişi, ilgili kişilere; veri sorumlusunun ve varsa temsilcisinin kimliği, kişisel verilerin hangi amaçla işleneceği, işlenen kişisel verilerin kimlere ve hangi amaçla aktarılabileceği, kişisel veri toplamanın yöntemi ve hukuki sebebi, 11 inci maddede sayılan diğer hakları, konusunda bilgi vermekle yükümlüdür."

**qwen** (tam): Veri sorumlusu, kişisel verilerin elde edilirken müşterilerine kimlikleri, veri işleme amacını, aktarım bilgilerini, toplama yöntemi ve hukuki sebeplerini bildirmek zorundadır. Bu yükümlülük, üçüncü kişilerle ilgili özel yaşam faaliyetleri veya resmi istatistik gibi istisnalarda uygulanmaz [K2].

- [K1] "Kişisel verilerin elde edilmesi sırasında veri sorumlusu veya yetkilendirdiği kişi, ilgili kişilere; a) Veri sorumlusunun ve varsa temsilcisinin kimliği, b) Kişisel verilerin hangi amaçla işleneceği, c) İşlenen kişisel verilerin kimlere ve hangi amaçla aktarılabileceği, ç) Kişisel veri toplamanın yöntemi ve hukuki sebebi, d) 11 inci maddede sayılan diğer hakları konusunda bilgi vermekle yükümlüdür."
- WARNING, quote not in the article: "Kişisel verilerin elde edilmesi sırasında veri sorumlusu veya yetkilendirdiği kişi, ilgili kişilere; a) Veri sorumlusunun ve varsa temsilcisinin kimliği, b) Kişisel verilerin hangi amaçla işleneceği, c) İşlenen kişisel verilerin kimlere ve hangi amaçla aktarılabileceği, ç) Kişisel veri toplamanın yöntemi ve hukuki sebebi, d) 11 inci maddede sayılan diğer hakları konusunda bilgi vermekle yükümlüdür."

## G052 - İlgili Kişinin Hakları Nelerdir?

Expected: **full**, answer among the passages: True

K1. Kişisel Verilerin Korunması Kanunu, Madde 11 - İlgili kişinin hakları
K2. Kişisel Verilerin Korunması Kanunu, Madde 14 - Kurula şikâyet
K3. Kişisel Verilerin Korunması Kanunu, Madde 3 - Tanımlar
K4. Kişisel Verilerin Korunması Kanunu, Madde 5 - Kişisel verilerin işlenme şartları
K5. Kişisel Verilerin Korunması Kanunu, Madde 28 - İstisnalar

**gemini-lite** (tam): Kişisel verisi işlenen herkes, veri sorumlusuna başvurarak veri işlenip işlenmediğini öğrenme, bilgi talep etme, işlenme amacını öğrenme, üçüncü kişileri bilme, verilerin düzeltilmesini, silinmesini veya yok edilmesini isteme, bu işlemlerin üçüncü kişilere bildirilmesini isteme, otomatik sistemlerle aleyhe sonuç çıkmasına itiraz etme ve zararın giderilmesini talep etme haklarına sahiptir [K1].

- [K1] "Herkes, veri sorumlusuna başvurarak kendisiyle ilgili; a) Kişisel veri işlenip işlenmediğini öğrenme, b) Kişisel verileri işlenmişse buna ilişkin bilgi talep etme, c) Kişisel verilerin işlenme amacını ve bunların amacına uygun kullanılıp kullanılmadığını öğrenme, ç) Yurt içinde veya yurt dışında kişisel verilerin aktarıldığı üçüncü kişileri bilme, d) Kişisel verilerin eksik veya yanlış işlenmiş olması hâlinde bunların düzeltilmesini isteme, e) 7 nci maddede öngörülen şartlar çerçevesinde kişisel verilerin silinmesini veya yok edilmesini isteme, f) (d) ve (e) bentleri uyarınca yapılan işlemlerin, kişisel verilerin aktarıldığı üçüncü kişilere bildirilmesini isteme, g) İşlenen verilerin münhasıran otomatik sistemler vasıtasıyla analiz edilmesi suretiyle kişinin kendisi aleyhine bir sonucun ortaya çıkmasına itiraz etme, ğ) Kişisel verilerin kanuna aykırı olarak işlenmesi sebebiyle zarara uğraması hâlinde zararın giderilmesini talep etme, haklarına sahiptir."

**qwen** (tam): İlgili kişi, kişisel verileri işleyen banka veya kurumdan kendisiyle ilgili bilgilerin öğrenilmesini, düzeltilmesini ve silinmesini isteyebilir. Ayrıca otomatik sistemler tarafından çıkarılan kötüye sonuçlara itiraz edebilir ve zarar gördüğünde tazminat talep edebilir [K1].

- [K1] "Herkes, veri sorumlusuna başvurarak kendisiyle ilgili; a) Kişisel veri işlenip işlenmediğini öğrenme, b) Kişisel verileri işlenmişse buna ilişkin bilgi talep etme, c) Kişisel verilerin işlenme amacını ve bunların amacına uygun kullanılıp kullanılmadığını öğrenme, ç) Yurt içinde veya yurt dışında kişisel verilerin aktarıldığı üçüncü kişileri bilme, d) Kişisel verilerin eksik veya yanlış işlenmiş olması hâlinde bunların düzeltilmesini isteme, e) 7 nci maddede öngörülen şartlar çerçevesinde kişisel verilerin silinmesini veya yok edilmesini isteme, f) (d) ve (e) bentleri uyarınca yapılan işlemlerin, kişisel verilerin aktarıldığı üçüncü kişilere bildirilmesini isteme, g) İşlenen verilerin münhasıran otomatik sistemler vasıtasıyla analiz edilmesi suretiyle kişinin kendisi aleyhine bir sonucun ortaya çıkmasına itiraz etme, ğ) Kişisel verilerin kanuna aykırı olarak işlenmesi sebebiyle zarara uğraması hâlinde zararın giderilmesini talep etme haklarına sahiptir."
- WARNING, quote not in the article: "Herkes, veri sorumlusuna başvurarak kendisiyle ilgili; a) Kişisel veri işlenip işlenmediğini öğrenme, b) Kişisel verileri işlenmişse buna ilişkin bilgi talep etme, c) Kişisel verilerin işlenme amacını ve bunların amacına uygun kullanılıp kullanılmadığını öğrenme, ç) Yurt içinde veya yurt dışında kişisel verilerin aktarıldığı üçüncü kişileri bilme, d) Kişisel verilerin eksik veya yanlış işlenmiş olması hâlinde bunların düzeltilmesini isteme, e) 7 nci maddede öngörülen şartlar çerçevesinde kişisel verilerin silinmesini veya yok edilmesini isteme, f) (d) ve (e) bentleri uyarınca yapılan işlemlerin, kişisel verilerin aktarıldığı üçüncü kişilere bildirilmesini isteme, g) İşlenen verilerin münhasıran otomatik sistemler vasıtasıyla analiz edilmesi suretiyle kişinin kendisi aleyhine bir sonucun ortaya çıkmasına itiraz etme, ğ) Kişisel verilerin kanuna aykırı olarak işlenmesi sebebiyle zarara uğraması hâlinde zararın giderilmesini talep etme haklarına sahiptir."

## G053 - Veri Sorumlusuna Başvuru İçin Herhangi Bir Ücret Öngörülmüş müdür?

Expected: **full**, answer among the passages: True

K1. Kişisel Verilerin Korunması Kanunu, Madde 13 - Veri sorumlusuna başvuru
K2. Kişisel Verilerin Korunması Kanunu, Madde 18 - Kabahatler
K3. Kişisel Verilerin Korunması Kanunu, Madde 11 - İlgili kişinin hakları
K4. Kişisel Verilerin Korunması Kanunu, Madde 16 - Veri Sorumluları Sicili
K5. Kişisel Verilerin Korunması Kanunu, Geçici Madde 1 - Geçiş hükümleri

**gemini-lite** (tam): Veri sorumlusuna yapılan başvurular kural olarak ücretsiz bir şekilde sonuçlandırılır [K1]. Ancak, yapılan işlemin ayrıca bir maliyet gerektirmesi durumunda, Kurul tarafından belirlenen tarifeye göre ücret alınabilir [K1]. Öte yandan, başvurunun veri sorumlusunun hatasından kaynaklanması halinde alınan bu ücret ilgili kişiye iade edilir [K1].

- [K1] "Veri sorumlusu başvuruda yer alan talepleri, talebin niteliğine göre en kısa sürede ve en geç otuz gün içinde ücretsiz olarak sonuçlandırır."
- [K1] "Ancak, işlemin ayrıca bir maliyeti gerektirmesi hâlinde, Kurulca belirlenen tarifedeki ücret alınabilir."

**qwen** (tam): Veri sorumlusuna başvuru için genel kural olarak herhangi bir ücret öngörülmemiştir ve başvurular ücretsiz sonuçlandırılır. Ancak, işlemin ayrıca bir maliyeti gerektirmesi durumunda Kurulca belirlenen tarifedeki ücret alınabilir [K1].

- [K1] "(2) Veri sorumlusu başvuruda yer alan talepleri, talebin niteliğine göre en kısa sürede ve en geç otuz gün içinde ücretsiz olarak sonuçlandırır. Ancak, işlemin ayrıca bir maliyeti gerektirmesi hâlinde, Kurulca belirlenen tarifedeki ücret alınabilir."

## G059 - EFT işleminde karşı hesaba para gecikmeli geldi/gelmedi. Ne yapabilirim?

Expected: **none**, answer among the passages: False

K1. Finansal Tüketicilerden Alınacak Ücretlere İlişkin Usûl ve Esaslar Hakkında Tebliğ (2020/7), Madde 12 - Para ve kıymetli maden transfer işlemleri
K2. Finansal Tüketicilerden Alınacak Ücretlere İlişkin Usûl ve Esaslar Hakkında Tebliğ (2020/7), Madde 4 - Tanımlar
K3. Banka Kartları ve Kredi Kartları Hakkında Yönetmelik, Madde 19 - Hesap özeti
K4. Banka Kartları ve Kredi Kartları Kanunu, Geçici Madde 4
K5. Banka Kartları ve Kredi Kartları Kanunu, Geçici Madde 5

**gemini-lite** (kismi): EFT işlemlerinde yaşanan gecikme veya para iadesi durumlarında, tüketicinin hatasından kaynaklanan iadelerde yalnızca Merkez Bankasına ödenen masraflar alınabilir [K1]. Kaynaklarda geciken veya gelmeyen transferlerin takibi ya da şikayet süreciyle ilgili başka bir açıklama bulunmamaktadır.

- [K1] "Gelen veya giden elektronik fon transfer sistemi işlemlerinde, finansal tüketicinin hatası nedeniyle para iadesi gereken durumlarda, Merkez Bankasına ödenen masraflar dışında finansal tüketiciden herhangi bir ücret alınamaz."

**qwen** (kismi): EFT işleminde para gecikmeli gelirse veya gelmezse, finansal tüketicinizden herhangi bir ücret alınamaz. Ancak bu durumun sebebi Merkez Bankasına ödenen masraflar ise bu masraf hariç tutulur. Ayrıca işlem reddedilirse veya bilgi değiştirilirse üçüncü kişilere ödenen ücretler de istisnadır.

- [K1] "(2) Gelen veya giden elektronik fon transfer sistemi işlemlerinde, finansal tüketicinin hatası nedeniyle para iadesi gereken durumlarda, Merkez Bankasına ödenen masraflar dışında finansal tüketiciden herhangi bir ücret alınamaz."
- [K1] "(2) Havalenin iadesi, reddi, devri ya da havale işlemine dair bilgi değişikliği işlemlerinden bir kamu kurum ve kuruluşuna veya üçüncü kişilere ödenen ücretler dışında ücret alınamaz."
- WARNING, quote not in the article: "(2) Havalenin iadesi, reddi, devri ya da havale işlemine dair bilgi değişikliği işlemlerinden bir kamu kurum ve kuruluşuna veya üçüncü kişilere ödenen ücretler dışında ücret alınamaz."

## G061 - Faktoring şirketleri hangi alacakların tahsilini üstlenebilir?

Expected: **none**, answer among the passages: False

K1. Bankacılık Kanunu, Geçici Madde 32
K2. Bankacılık Kanunu, Madde 134 - Fonun alacaklarının tahsiline ilişkin diğer yetkiler
K3. Bankacılık Kanunu, Madde 143 - Varlık yönetim şirketi
K4. Bankacılık Kanunu, Madde 139 - Fonun iştirakleri ile ilgili yetkileri
K5. Bankacılık Kanunu, Madde 136 - Fon alacaklarının yasal teminatı

**gemini-lite** (yok): Kaynaklarda faktoring şirketlerinin hangi alacakların tahsilini üstlenebileceğine dair bir bilgi bulunmamaktadır.


**qwen** (kismi): Faktoring şirketleri, kredi ilişkisinde bulunan ve Çerçeve Anlaşmalarda belirlenen borçlulara kullandıkları kredilerin tahsilini üstlenebilir. Bu yetki, Kurum tarafından çıkarılan yönetmelik hükümleri çerçevesinde hazırlanan Çerçeve Anlaşmalar ile belirlenir.

- [K1] "Türkiye'de faaliyette bulunan bankalar, finansal kiralama şirketleri, faktoring şirketleri ve finansman şirketleri ile bu maddede tanımlanan diğer finansal kuruluşlarla kredi ilişkisinde bulunan ve Kurum tarafından çıkarılan yönetmeliğe göre hazırlanan Çerçeve Anlaşmalarda belirlenen borçlular, bu kuruluşlar tarafından kullandırılmış olan kredilere ilişkin olarak alınacak tedbirlerle, geri ödeme yükümlülüklerini yerine getirebilmelerine ve istihdama katkıda bulunmaya devam etmelerine imkân verilmesini sağlamak amacıyla, dahiloldukları risk grubundaki diğer borçlularla bir bütün olarak veya kısmen yeniden yapılandırmaya tabi tutulabilir."
- [K1] "Alacaklı kuruluşlar: Bu Kanunun 3 üncü maddesinde geçen bankalar, 21/11/2012 tarihli ve 6361 sayılı Finansal Kiralama, Faktoring ve Finansman Şirketleri Kanununun 3 üncü maddesinde geçen şirketler..."
- WARNING, quote not in the article: "Türkiye'de faaliyette bulunan bankalar, finansal kiralama şirketleri, faktoring şirketleri ve finansman şirketleri ile bu maddede tanımlanan diğer finansal kuruluşlarla kredi ilişkisinde bulunan ve Kurum tarafından çıkarılan yönetmeliğe göre hazırlanan Çerçeve Anlaşmalarda belirlenen borçlular, bu kuruluşlar tarafından kullandırılmış olan kredilere ilişkin olarak alınacak tedbirlerle, geri ödeme yükümlülüklerini yerine getirebilmelerine ve istihdama katkıda bulunmaya devam etmelerine imkân verilmesini sağlamak amacıyla, dahiloldukları risk grubundaki diğer borçlularla bir bütün olarak veya kısmen yeniden yapılandırmaya tabi tutulabilir."

## G067 - Dükkan kartla ödeyince benden fazladan para istedi, buna hakkı var mı?

Expected: **full**, answer among the passages: True

K1. Banka Kartları ve Kredi Kartları Kanunu, Madde 22 - İşlem limiti
K2. Banka Kartları ve Kredi Kartları Kanunu, Madde 17 - Kartın kontrol ve kabulü
K3. Banka Kartları ve Kredi Kartları Hakkında Yönetmelik, Madde 17 - Sözleşme şartları
K4. Banka Kartları ve Kredi Kartları Kanunu, Geçici Madde 5
K5. Banka Kartları ve Kredi Kartları Kanunu, Madde 19 - Harcama ve alacak belgesi

**gemini-lite** (tam): Üye işyerlerinin kart kullanılması nedeniyle ilave bir ödeme istemeye hakkı yoktur. İş yerleri, kart hamilinden kartın kullanılması dolayısıyla komisyon veya benzeri bir isim altında ilave bir ödemede bulunmasını isteyemez [K2]. Bu kurala aykırı davranılması durumunda, üye işyeri anlaşması yapan kuruluşlar tarafından üye işyeri sözleşmesi feshedilir ve bir yıl süreyle yeni bir sözleşme yapılamaz [K2].

- [K2] "Üye işyerleri, kart hamilinden kartın kullanılması dolayısıyla komisyon veya benzeri bir isim altında ilave bir ödemede bulunmasını isteyemez."
- [K2] "Bu hükme aykırı davranılması halinde, üye işyeri anlaşması yapan kuruluşlar tarafından üye işyeri sözleşmesi feshedilir ve bir yıl süreyle yeni bir sözleşme yapılamaz."

**qwen** (tam): Dükkanınız size ekstra para istiyorsa bu yasa dışıdır. Kanun gereği dükkanlar kart kullanımından dolayı ek ödeme talep edemez [K2]. Ancak dükkan, imza kontrolü veya kartın geçerliliğini teyit etmek için kimlik belgenizi göstermenizi isteyebilir [K2].

- [K2] "Üye işyerleri, kart hamilinden kartın kullanılması dolayısıyla komisyon veya benzeri bir isim altında ilave bir ödemede bulunmasını isteyemez."

## G070 - Kredi kartımı kapattırmak istiyorum, banka bunu kaç gün içinde yapmak zorunda?

Expected: **full**, answer among the passages: True

K1. Banka Kartları ve Kredi Kartları Kanunu, Madde 11 - Şikâyet ve itirazlar
K2. Banka Kartları ve Kredi Kartları Hakkında Yönetmelik, Madde 18 - Sözleşme değişiklikleri
K3. Banka Kartları ve Kredi Kartları Kanunu, Madde 25 - Sözleşme değişiklikleri
K4. Banka Kartları ve Kredi Kartları Hakkında Yönetmelik, Madde 17 - Sözleşme şartları
K5. Banka Kartları ve Kredi Kartları Kanunu, Geçici Madde 5

**gemini-lite** (tam): Kredi kartınızın iptal edilmesi veya sözleşmenin feshedilmesi için yapacağınız talep, banka tarafından en geç yedi gün içinde yerine getirilmek zorundadır [K2].

- [K2] "Kart limitinin veya toplam kart limitinin azaltılmasına, kartın iptal edilmesine ve sözleşmenin feshine ilişkin kart hamilince yapılan talebin en geç yedi gün içinde kart çıkaran kuruluşça yerine getirilmesi zorunludur."

**qwen** (tam): Banka kredi kartınızı kapattırmak için en geç 7 gün içinde işlemi tamamlamalıdır. Ancak banka, bu işleminizi yapmadan önce size açık beyan alarak talebinizin gerçekten kart iptaline yönelik olduğundan emin olmalıdır.

- [K2] "Kart hamili, talep etmek suretiyle kart limiti veya toplam kart limitini azaltmak, kartı iptal ettirmek ve sözleşmeyi feshetmek hakkına sahiptir."
- [K2] "Kart limitinin veya toplam kart limitinin azaltılmasına, kartın iptal edilmesine ve sözleşmenin feshine ilişkin kart hamilince yapılan talebin en geç yedi gün içinde kart çıkaran kuruluşça yerine getirilmesi zorunludur."

## G072 - Bankadan arayıp kampanya anlattılar, hakkımda hangi bilgileri tuttuklarını sorabilir miyim?

Expected: **full**, answer among the passages: False

K1. Bankacılık Kanunu, Madde 73 - Sırların saklanması
K2. Tüketicinin Korunması Hakkında Kanun, Madde 48 - Mesafeli sözleşmeler
K3. Banka Kartları ve Kredi Kartları Hakkında Yönetmelik, Madde 27 - Bilgi alışverişi
K4. Tüketicinin Korunması Hakkında Kanun, Madde 77 - Yaptırım hükümleri
K5. Bankacılık Kanunu, Madde 76 - Müşteri hakları

**gemini-lite** (yok): Verilen kaynaklarda bankaların hakkinizda hangi bilgileri tuttugunu ve bunlari ogrenip ogrenemeyeceginize dair bir bilgi bulunmamaktadir. Kaynaklar yalnizca banka sirri, musteri sirri, bilgi alisverisi, mesafeli sozlesmeler ve musteri haklariyla ilgili bazi duzenlemeleri icermektedir.


**qwen** (tam): Evet, kampanya hakkında bilgi isteme hakkınız vardır. Bankalar, müşterilerinin hizmetlerden kaynaklanan her türlü sorularına cevap verecek bir sistem kurmakla ve bu hizmetle ilgili bilgiyi müşterilere bildirmekle yükümlüdür [K5].

- [K5] "Bankalar, müşterilerinin, verilen hizmetlerden kaynaklanan her türlü sorularına cevap verecek bir sistem kurmakla ve bu hizmetle ilgili bilgiyi müşterilere bildirmekle yükümlüdür."
- WARNING, quote not in the article: "Bankalar, müşterilerinin, verilen hizmetlerden kaynaklanan her türlü sorularına cevap verecek bir sistem kurmakla ve bu hizmetle ilgili bilgiyi müşterilere bildirmekle yükümlüdür."

## G073 - Banka benim bilgilerimi bana sormadan başka bir şirkete verebilir mi?

Expected: **full**, answer among the passages: True

K1. Banka Kartları ve Kredi Kartları Kanunu, Madde 23 - Bilgilerin saklanması
K2. Banka Kartları ve Kredi Kartları Hakkında Yönetmelik, Madde 25 - Üye işyerleri
K3. Bankacılık Kanunu, Ek Madde 1 - Risk Merkezi
K4. Bankacılık Kanunu, Madde 73 - Sırların saklanması
K5. Banka Kartları ve Kredi Kartları Hakkında Yönetmelik, Madde 27 - Bilgi alışverişi

**gemini-lite** (tam): Bankalar, müşteriden gelen bir talep ya da talimat olmaksızın müşteri sırrı niteliğindeki bilgileri yurt içindeki ve yurt dışındaki üçüncü kişilerle paylaşamaz ve aktaramaz; bu durum Kişisel Verilerin Korunması Kanunu uyarınca müşterinin açık rızası alınsa dahi geçerlidir [K4]. Ancak kanunlarda belirtilen istisnai haller ve sır saklama yükümlülüğünün dışatutulduğu durumlar bu kuralın haricindedir [K4].

- [K4] "Diğer kanunların emredici hükümleri saklı kalmak kaydıyla, müşteri sırrı niteliğindeki bilgiler, bu maddede belirtilen sır saklama yükümlülüğünden istisna tutulan hâller haricinde, 24/3/2016 tarihli ve 6698 sayılı Kişisel Verilerin Korunması Kanunu uyarınca müşterinin açık rızası alınsa dahi, müşteriden gelen bir talep ya da talimat olmaksızın yurt içindeki ve yurt dışındaki üçüncü kişilerle paylaşılamaz ve bunlara aktarılamaz."

**qwen** (tam): Hayır, banka sizin izni olmadan bilgileri başka bir şirkete veremez. Müşteri sırrı niteliğindeki bilgiler, müşteriden talep veya talimat gelmeden üçüncü kişilerle paylaşılamaz ve sadece belirtilen amaçlarla ölçülülük ilkesine uygun olarak paylaşılabilir [K4].

- [K4] "Diğer kanunların emredici hükümleri saklı kalmak kaydıyla, müşteri sırrı niteliğindeki bilgiler, bu maddede belirtilen sır saklama yükümlülüğünden istisna tutulan hâller haricinde, 24/3/2016 tarihli ve 6698 sayılı Kişisel Verilerin Korunması Kanunu uyarınca müşterinin açık rızası alınsa dahi, müşteriden gelen bir talep ya da talimat olmaksızın yurt içindeki ve yurt dışındaki üçüncü kişilerle paylaşılamaz ve bunlara aktarılamaz."
- [K4] "Bu maddede belirtilen sır saklama yükümlülüğünden istisna tutulan hâllerde yapılacak paylaşımlar da dâhil olmak üzere, müşteri sırrı ve banka sırrı niteliğindeki bilgiler, sadece belirtilen amaçlarla sınırlı olmak ve ölçülülük ilkesine uygun olarak bu amaçların gerektirdiği kadar veriyi içermek kaydıyla paylaşılabilir."

## G074 - Kredi taksitimi bir ay geciktirdim, banka hemen bütün borcu isteyebilir mi?

Expected: **full**, answer among the passages: True

K1. Tüketicinin Korunması Hakkında Kanun, Madde 27 - Erken ödeme
K2. Banka Kartları ve Kredi Kartları Kanunu, Geçici Madde 5
K3. Tüketicinin Korunması Hakkında Kanun, Madde 28 - Temerrüt
K4. Banka Kartları ve Kredi Kartları Kanunu, Geçici Madde 4
K5. Tüketicinin Korunması Hakkında Kanun, Madde 19 - Temerrüt

**gemini-lite** (tam): Banka hemen bütün borcu isteyemez. Borcun tamamının istenebilmesi için tüketicinin birbirini izleyen en az iki taksidi ödemede temerrüde düşmesi ve bankanın tüketiciye en az otuz gün süre vererek muacceliyet uyarısında bulunması zorunludur [K3].

- [K3] "Belirli süreli kredi sözleşmelerinde tüketicinin taksitleri ödemede temerrüde düşmesi durumunda, kredi veren, borcun tamamının ifasını talep etme hakkını saklı tutmuşsa, bu hak ancak kredi verenin bütün edimlerini ifa etmiş olması, tüketicinin de birbirini izleyen en az iki taksidi ödemede temerrüde düşmesi hâlinde kullanılabilir."
- [K3] "Kredi verenin bu hakkı kullanabilmesi için tüketiciye en az otuz gün süre vererek muacceliyet uyarısında bulunması zorunludur."

**qwen** (kismi): Hayır, banka hemen bütün borcu talep edemez. Borcun tamamını isteme hakkı kullanabilmek için en az otuz gün süre vermeniz ve birbirini izleyen en az iki taksidi temerrüte düşmeniz gerekir [K3]. Ayrıca kredi verenin bütün edimlerini ifa etmiş olması da şarttır [K3].

- [K1] "Tüketici, vadesi gelmemiş bir veya birden çok taksit ödemesinde bulunabilir veya kredi borcunun tamamını erken ödeyebilir. Bu hâllerde kredi veren, erken ödenen miktara göre gerekli tüm faiz ve diğer maliyet unsurlarına ilişkin indirim yapmakla yükümlüdür."
- [K3] "Belirli süreli kredi sözleşmelerinde tüketicinin taksitleri ödemede temerrüde düşmesi durumunda, kredi veren, borcun tamamının ifasını talep etme hakkını saklı tutmuşsa, bu hak ancak kredi verenin bütün edimlerini ifa etmiş olması, tüketicinin de birbirini izleyen en az iki taksidi ödemede temerrüde düşmesi hâlinde kullanılabilir."
- [K5] "Taksitle satış sözleşmelerinde tüketicinin taksitleri ödemede temerrüde düşmesi durumunda, satıcı veya sağlayıcı, kalan borcun tümünün ifasını talep etme hakkını saklı tutmuşsa, bu hak ancak satıcı veya sağlayıcının bütün edimlerini ifa etmiş olması, tüketicinin de sözleşmede yer alan bedelin en az onda birini oluşturan ve birbirini izleyen en az iki taksidi veya en az dörtte birini oluşturan bir taksidi ödemede temerrüde düşmesi hâlinde kullanılabilir."

## G078 - Bankayla anlaşamadım, mahkemeye gitmeden nereye başvurabilirim?

Expected: **full**, answer among the passages: True

K1. Bankacılık Kanunu, Geçici Madde 31
K2. Tüketicinin Korunması Hakkında Kanun, Madde 73/A - Dava şartı olarak arabuluculuk
K3. Bankacılık Kanunu, Madde 162 - Yazılı başvuru ve müdahale
K4. Bankacılık Kanunu, Madde 132 - Fon alacaklarının takip ve tahsiline ilişkin yetki ve usûller
K5. Tüketicinin Korunması Hakkında Kanun, Madde 68 - Başvuru

**gemini-lite** (tam): Değeri otuz bin Türk Lirasının altında bulunan uyuşmazlıklarda tüketici hakem heyetlerine başvuru zorunludur [K5]. Ayrıca, tüketici mahkemelerinde görülen uyuşmazlıklarda dava açılmadan önce arabulucuya başvurulmuş olması dava şartıdır [K2]. Tüketici hakem heyetinin görevi kapsamında olan uyuşmazlıklar, bu kararlara yapılan itirazlar ve taşınmazın aynından doğan uyuşmazlıklar gibi bazı istisnai durumlarda ise arabuluculuk şartı uygulanmaz [K2].

- [K5] "değeri otuz bin Türk Lirasının altında bulunan uyuşmazlıklarda tüketici hakem heyetlerine başvuru zorunludur."
- [K2] "Tüketici mahkemelerinde görülen uyuşmazlıklarda dava açılmadan önce arabulucuya başvurulmuş olması dava şartıdır."

**qwen** (kismi): Bankayla anlaşamadığınızda, dava açmadan önce arabulucuya başvurmanız şarttır. Ancak bu zorunluluk, uyuşmazlığın değeri otuz bin Türk Lirasının altında ise tüketici hakem heyetlerine başvuru ile de sağlanabilir. Banka suç işlemişse Cumhuriyet savcılığına yazılı başvuru yapabilirsiniz.

- [K2] "(1) Tüketici mahkemelerinde görülen uyuşmazlıklarda dava açılmadan önce arabulucuya başvurulmuş olması dava şartıdır."
- [K5] "(1) Tarafların İcra ve İflas Kanunundaki hakları saklı kalmak kaydıyla; değeri otuz bin Türk Lirasının altında bulunan uyuşmazlıklarda tüketici hakem heyetlerine başvuru zorunludur."
