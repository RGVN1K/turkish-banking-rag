# Answers on test questions

## G003 - Kredi kartımın limitini nasıl arttırırım?

Expected: **full**, answer among the passages: True

K1. Banka Kartları ve Kredi Kartları Hakkında Yönetmelik, Madde 22 - Kredi kartı limiti ve asgari tutar
K2. Banka Kartları ve Kredi Kartları Kanunu, Madde 9 - Kredi kartı limiti
K3. Banka Kartları ve Kredi Kartları Hakkında Yönetmelik, Madde 17 - Sözleşme şartları
K4. Banka Kartları ve Kredi Kartları Hakkında Yönetmelik, Madde 18 - Sözleşme değişiklikleri
K5. Banka Kartları ve Kredi Kartları Kanunu, Madde 24 - Sözleşme şartları

**gemini-lite** (tam): Kredi kartı limitinizi artırmak için bankanıza talepte bulunmanız gerekir; bankalar siz talep etmedikçe limitinizi artıramaz [K1]. Ayrıca, genel nitelikteki bir talimat vererek periyodik limit artırımı yapılmasını da isteyebilirsiniz [K1]. Limit artışı yapılabilmesi için gelir düzeyiniz kontrol edilir ve toplam kredi kartı limitinizin gelirinizin dört katını aşmaması şartı aranır [K1].

- [K1] "Kart çıkaran kuruluşlar, kart hamilleri talep etmedikçe kredi kartı kart limitlerini artıramazlar."
- [K1] "Kart çıkaran kuruluşlarca Kanunun 9 uncu maddesi hükümleri çerçevesinde değerlendirme yapılması şartıyla, kart hamillerinden Kanunun 8 inci maddesi hükümleri çerçevesinde belirlenmiş yer ve kanallardan alınacak genel nitelikteki talimat üzerine periyodik limit artırımı yapılabilir."
- WARNING, quote not in the article: "Kart çıkaran kuruluşlarca Kanunun 9 uncu maddesi hükümleri çerçevesinde değerlendirme yapılması şartıyla, kart hamillerinden Kanunun 8 inci maddesi hükümleri çerçevesinde belirlenmiş yer ve kanallardan alınacak genel nitelikteki talimat üzerine periyodik limit artırımı yapılabilir."

**qwen** (kismi): Kredi kart limitinizi banka tek başına artıramaz, siz kendiniz talepte bulunmalısınız. Banka, size istediğiniz kadar limit vermez; mevcut gelir durumunuza göre bir miktar tanır. Ayrıca toplam kredi kartı limitinizin aylık gelirin dört katını geçmemesi gerekir [K2].

- [K2] "Kart çıkaran kuruluşlar, kart hamilleri talep etmedikçe kredi kartı kart limitlerini artıramazlar."
- [K3] "b) Kart hamilinden talep alınmadıkça kart limitlerinin artırılamayacağına,"
- WARNING, quote not in the article: "Kart çıkaran kuruluşlar, kart hamilleri talep etmedikçe kredi kartı kart limitlerini artıramazlar."

## G004 - Banka kartım ile taksitli alışveriş yapabilir miyim?

Expected: **none**, answer among the passages: False

K1. Banka Kartları ve Kredi Kartları Hakkında Yönetmelik, Geçici Madde 2
K2. Banka Kartları ve Kredi Kartları Kanunu, Geçici Madde 4
K3. Banka Kartları ve Kredi Kartları Hakkında Yönetmelik, Madde 22 - Kredi kartı limiti ve asgari tutar
K4. Banka Kartları ve Kredi Kartları Kanunu, Geçici Madde 5
K5. Tüketicinin Korunması Hakkında Kanun, Madde 22 - Tüketici kredisi sözleşmeleri

**gemini-lite** (tam): Banka kartınız ile mal ve hizmet alımlarında taksitlendirme yapabilirsiniz. Kart çıkaran kuruluşlar, mal ve hizmet alımlarında taksitlendirme yapılması durumunda, kart limitinden yapılan toplam harcama tutarının düşülmesine yönelik tedbirleri almakla yükümlüdür [K3].

- [K3] "Kart çıkaran kuruluşlar, mal ve hizmet alımlarında taksitlendirme yapılması durumunda, kart limitinden, yapılan toplam harcama tutarının düşülmesine yönelik tedbirleri almakla yükümlüdür."

**qwen** (kismi): Evet, banka kartınızla taksitli alışveriş yapabilirsiniz. Ancak kredi kartı borcunuzun ihtar çekilmiş olması veya temerrüde düşmüş olması durumunda, belirli koşullar altında yeniden yapılandırma yapılabilir. Bu durumda borçlar onsekiz eşit taksitte ödenir ve faiz oranı %18'dir [K2]. Ayrıca 36 aylık vade için ödeme planı oluşturulabilirken, ilk taksit peşin olarak ödenmelidir [K4].

- [K1] "(1) Bu maddenin yayımı tarihi itibarıyla kredi kartlarının mevcut borç bakiyeleri kart hamilleri tarafından talep edilmesi durumunda en fazla yetmiş iki ay ile sınırlı olmak üzere taksitlendirilebilir."
- [K2] "Bu Kanunun yürürlüğe girdiği tarih itibariyle, kendisine dönem sonu borcunun ödenmesi için ihtar çekilmiş veya haklarında icra takibi başlatılmış ya da 31/1/2006 tarihine kadar temerrüde düşmüş olan kredi kartı borçluları..."
- [K4] "İkinci fıkraya göre hesaplanan ödeme planına esas borç tutarının müracaat tarihinden itibaren otuz gün içerisinde defaten ya da taksitler halinde ödenmesi durumunda herhangi bir ilave borç hesaplamasına gidilmez."

## G006 - Kredi çekmek için ne koşul var? Bana verecekleri miktarı ve faiz oranını ne belirliyor?

Expected: **partial**, answer among the passages: False

K1. Tüketicinin Korunması Hakkında Kanun, Madde 36 - Faiz oranı
K2. Tüketicinin Korunması Hakkında Kanun, Madde 25 - Faiz oranı
K3. Tüketicinin Korunması Hakkında Kanun, Madde 26 - Sözleşmede değişiklik yapılması
K4. Banka Kartları ve Kredi Kartları Kanunu, Madde 26 - Faiz hesaplaması
K5. Banka Kartları ve Kredi Kartları Kanunu, Madde 9 - Kredi kartı limiti

**gemini-lite** (kismi): Belirli süreli tüketici kredilerinde faiz oranı sabit olarak belirlenir [K2]. Konut finansmanına yönelik kredilerde ise faiz oranı sözleşmede belirtilmek suretiyle sabit veya değişken olarak ya da her iki yöntem esas alınarak belirlenebilir [K1].

- [K1] "Sözleşmede belirtilmek suretiyle konut finansmanına yönelik kredilerde ve finansal kiralama işlemlerinde faiz oranı sabit veya değişken olarak ya da aynı kredi için her iki yöntem esas alınmak suretiyle belirlenebilir."
- [K2] "Belirli süreli tüketici kredisi sözleşmelerinde faiz oranı sabit olarak belirlenir."

**qwen** (kismi): Kredi çekmek için banka müşterinin talebi ve gelir durumu esas alınır. Banka, aylık veya yıllık ortalama gelirin iki katını aşan limiti veremez. Faiz oranı ve kredi tutarı sözleşmede belirlenir; değişken faizde en düşük endeks baz alınır. Kart limitleri artırılabilir ancak müşterinin talebi olmadan yapılamaz.

- [K5] "Kart hamillerinin harcamalarıyla kart limitlerini aşmaları halinde, aşılan miktara işlem tarihi ile ödeme tarihi arasındaki süre için, akdi faizden başka herhangi bir ücret talep edilemez."
- [K5] "Kart çıkaran kuruluşlar, kart hamilleri talep etmedikçe kart limitlerini artıramazlar."

## G007 - Çocuğuma ek kart çıkarırsam harcamalarını kontrol edebilir miyim?

Expected: **partial**, answer among the passages: False

K1. Banka Kartları ve Kredi Kartları Kanunu, Madde 9 - Kredi kartı limiti
K2. Banka Kartları ve Kredi Kartları Kanunu, Madde 22 - İşlem limiti
K3. Banka Kartları ve Kredi Kartları Kanunu, Madde 11 - Şikâyet ve itirazlar
K4. Banka Kartları ve Kredi Kartları Kanunu, Madde 8 - Kart çıkarma ve buna ilişkin yükümlülükler
K5. Banka Kartları ve Kredi Kartları Hakkında Yönetmelik, Madde 21 - Kart çıkarma ve buna ilişkin yükümlülükler

**gemini-lite** (tam): Kart hamilinin talebi üzerine üçüncü kişiler adına asıl karta bağlı ve asıl kart limitini aşmamak kaydı ile ek kredi kartı düzenlenebilir [K1]. Ek kart, asıl kart limitini aşamayacağı için bu sayede harcamalar asıl kart limitiyle sınırlandırılmış olur [K1].

- [K1] "Kart hamilinin talebi üzerine üçüncü kişiler adına asıl karta bağlı ve asıl kart limitini aşmamak kaydı ile ek kredi kartı düzenlenebilir."

**qwen** (kismi): Evet, çocuğunuz adına ek kart çıkarmak için asıl kart sahibinin (sizin) talebi şarttır. Ancak reşit olmayan çocukların adına kart düzenlenemez ve bu kartlar sadece asıl kart sahibi tarafından teslim edilebilir. Çocuğunuzun harcamalarını kontrol etmek için banka kartı ile kredi kartı kullanımından dolayı adli cezaların uygulanması halinde kartın iptal edilmesi gibi durumlar da söz konusu olabilir [K4].


## G009 - Bankamdaki para bankaya bir şey olursa ne olur, tamamen yok mu olacak?

Expected: **full**, answer among the passages: False

K1. Bankacılık Kanunu, Madde 134 - Fonun alacaklarının tahsiline ilişkin diğer yetkiler
K2. Bankacılık Kanunu, Madde 135 - Sigortaya tâbi mevduat ve katılım fonu tutarının eksik beyanı hâlinde uygulanacak takip ve tahsil usulleri
K3. Bankacılık Kanunu, Madde 160 - Zimmet
K4. Bankacılık Kanunu, Madde 159 - Sırların açıklanması
K5. Banka Kartları ve Kredi Kartları Hakkında Yönetmelik, Madde 23 - Kartın haksız kullanımı ve sigortalanması

**gemini-lite** (yok): Kaynaklarda bankanın batması veya paranın tamamen yok olması durumunda mevduatın akıbetiyle ilgili doğrudan bir bilgi bulunmamaktadır.


**qwen** (kismi): Banka bir şey olursa zararını tazmin etmek zorunda kalır. Ancak banka mevzuatına uygun kredi işlemleri zimmet sayılmaz ve zararın ödenmesi gerekir. Zararın tazmini için ceza indirimi koşulları da vardır [K3].

- [K3] "bankanın uğradığı zararı tazmine mahkûm edilirler."
- [K3] "Bankacılık mevzuatı ile bankacılık usul ve prensiplerine uygun kredi kullandırma, bu kredileri temdit etme veya ek kredi kullandırma, taksitlendirme, teminata bağlama yahut sair yöntemlerle yeniden yapılandırma işlemleri zimmet suçunu oluşturmaz."

## G010 - Dolar/euro/ruble ile alışveriş yaparken kuru neye göre hesaplıyor?

Expected: **partial**, answer among the passages: False

K1. Bankacılık Kanunu, Madde 76/A - Finansal piyasalarda manipülasyon ve yanıltıcı işlemler
K2. Banka Kartları ve Kredi Kartları Hakkında Yönetmelik, Madde 20 - Faiz hesaplaması
K3. Finansal Tüketicilerden Alınacak Ücretlere İlişkin Usûl ve Esaslar Hakkında Tebliğ (2020/7), Madde 4 - Tanımlar
K4. Bankacılık Kanunu, Madde 44 - Ödenmiş sermaye, yedek akçeler ve özkaynak
K5. Finansal Tüketicilerden Alınacak Ücretlere İlişkin Usûl ve Esaslar Hakkında Tebliğ (2020/7), Madde 12 - Para ve kıymetli maden transfer işlemleri

**gemini-lite** (yok): Kaynaklarda döviz alışverişlerinde kurun neye göre hesaplandığına dair bir bilgi bulunmamaktadır.


**qwen** (yok): Verilen kaynaklarda döviz kuruna göre hesaplama yöntemi veya manipülasyonun nasıl belirlendiği açıkça belirtilmemiştir. [K1] finansal piyasalarda yanıltıcı işlemlerin tanımlanır ancak kuru neye göre hesaplandığını söylemez. [K2] sadece nakit kullanımını ve faiz hesaplama esaslarını, [K3] ücret tanımı, [K4] sermaye ve [K5] transfer ücretlerini içerir. Dolayısıyla sorunuzun cevabı kaynaklarda bulunmamaktadır.


## G011 - Kredi kartı yıllık üyelik ücreti ödemek istemiyorsam, ne yapabilirim?

Expected: **full**, answer among the passages: True

K1. Finansal Tüketicilerden Alınacak Ücretlere İlişkin Usûl ve Esaslar Hakkında Tebliğ (2020/7), Madde 11 - Banka ve kredi kartı ücretleri
K2. Tüketicinin Korunması Hakkında Kanun, Madde 31 - Diğer hususlar
K3. Banka Kartları ve Kredi Kartları Kanunu, Madde 17 - Kartın kontrol ve kabulü
K4. Banka Kartları ve Kredi Kartları Kanunu, Geçici Madde 5
K5. Banka Kartları ve Kredi Kartları Kanunu, Madde 9 - Kredi kartı limiti

**gemini-lite** (tam): Bankalar, yıllık üyelik ücreti almadıkları bir kredi kartı türü sunmak zorundadır [K1]. Yıllık üyelik ücreti ödemek istemiyorsanız, mevcut kredi kartınızı limitiniz aynı kalacak şekilde yıllık üyelik ücreti bulunmayan bir kredi kartıyla değiştirmesini bankanızdan talep edebilirsiniz [K1]. Bankalar bu talebi yerine getirmek zorundadır [K1].

- [K1] "Kart çıkaran kuruluşlar, yıllık üyelik ücreti ve benzeri ad altında ücret tahsil etmedikleri bir kredi kartı türü sunmak zorundadır."
- [K1] "Finansal tüketicilerin yıllık üyelik ücreti bulunan kredi kartını limiti aynı kalmak kaydıyla yıllık üyelik ücreti bulunmayan kredi kartı ile değiştirme talepleri, kart çıkaran kuruluşlar tarafından yerine getirilmek zorundadır."

**qwen** (tam): Banka kartları veya sanal kredi kartlarından yıllık üyelik ücreti ödemek zorunda değilsiniz [K1]. Kurumlar size yıllık aidatı tahsil etmedikleri bir kredi kartı türü sunmak zorundadır [K2]. Ancak, yıllık üyelik ücreti bulunan kredi kartlarını kullanmak istiyorsanız bu ücreti ödemelisiniz. Ayrıca, en az 180 gün hareket görmeyen kartlar hareketsiz kabul edilir ve bunlara ücret yansıtılamaz [K1].

- [K1] "(3) Banka kartları ile sanal kredi kartlarından yıllık üyelik ücreti alınamaz."
- [K2] "(3) Kart çıkaran kuruluşlar, tüketicilere yıllık üyelik aidatı ve benzeri isim altında ücret tahsil etmedikleri bir kredi kartı türü sunmak zorundadır."

## G012 - Bankanın alacağı kredi kartı yıllık üyelik ücreti tutarını nereden öğrenebilirim?

Expected: **full**, answer among the passages: False

K1. Finansal Tüketicilerden Alınacak Ücretlere İlişkin Usûl ve Esaslar Hakkında Tebliğ (2020/7), Madde 11 - Banka ve kredi kartı ücretleri
K2. Banka Kartları ve Kredi Kartları Hakkında Yönetmelik, Madde 24 - İlgili kuruluşlarca temin edilecek bilgiler
K3. Banka Kartları ve Kredi Kartları Hakkında Yönetmelik, Madde 17 - Sözleşme şartları
K4. Banka Kartları ve Kredi Kartları Hakkında Yönetmelik, Madde 19 - Hesap özeti
K5. Tüketicinin Korunması Hakkında Kanun, Madde 31 - Diğer hususlar

**gemini-lite** (tam): Bankaların kredi kartı yıllık ücretlerini kurumun internet sitesinde yayımlanan bilgilerden öğrenebilirsiniz [K2].

- [K2] "Kredi kartlarına uyguladıkları akdi faiz oranı, gecikme faiz oranı, yıllık ücret ve diğer adlar altında tahsil ettikleri veya edecekleri bedeller,"

**qwen** (tam): Bankanın kredi kartı yıllık üyelik ücretini internet sitesinden veya hesap özeti üzerinden öğrenebilirsiniz. Banka bu bilgileri hem web sitesi üzerinde yayımlamalı hem de hesap özetlerinde belirtmelidir.

- [K2] "Kurumun internet sitesinde yayımlanmak üzere; a) Kredi kartlarına uyguladıkları akdi faiz oranı, gecikme faiz oranı, yıllık ücret ve diğer adlar altında tahsil ettikleri veya edecekleri bedeller,"
- [K4] "Kredi kartıyla yapılan işlemlere ilişkin dönem borcuna; ... ı) Kredi kartlarına ilişkin olarak ilgili hesap özetinde tahakkuk ettirilen yıllık ücret, faiz ve diğer her türlü ücret ve komisyon tutarlarına;"
- WARNING, quote not in the article: "Kredi kartıyla yapılan işlemlere ilişkin dönem borcuna; ... ı) Kredi kartlarına ilişkin olarak ilgili hesap özetinde tahakkuk ettirilen yıllık ücret, faiz ve diğer her türlü ücret ve komisyon tutarlarına;"

## G013 - Kullanmadığım kredi kartı için yıllık üyelik ücreti ödemek zorunda mıyım?

Expected: **full**, answer among the passages: True

K1. Finansal Tüketicilerden Alınacak Ücretlere İlişkin Usûl ve Esaslar Hakkında Tebliğ (2020/7), Madde 11 - Banka ve kredi kartı ücretleri
K2. Tüketicinin Korunması Hakkında Kanun, Madde 31 - Diğer hususlar
K3. Banka Kartları ve Kredi Kartları Kanunu, Madde 17 - Kartın kontrol ve kabulü
K4. Banka Kartları ve Kredi Kartları Kanunu, Madde 9 - Kredi kartı limiti
K5. Banka Kartları ve Kredi Kartları Hakkında Yönetmelik, Madde 24 - İlgili kuruluşlarca temin edilecek bilgiler

**gemini-lite** (tam): Kesintisiz olarak en az 180 gün süreyle hareket görmeyen (kullanılmayan) kredi kartları hareketsiz kart kabul edilir ve bu kartlara hareketsiz kaldıkları müddetçe yıllık üyelik ücreti yansıtılamaz [K1].

- [K1] "Kesintisiz olarak, en az yüzseksen gün süreyle hareket görmeyen kredi kartları hareketsiz kart kabul edilir ve bu kartlara hareketsiz kaldığı müddetçe yıllık üyelik ücreti yansıtılamaz."

**qwen** (tam): Evet, kullanmadığınız kredi kartı için yıllık üyelik ücreti ödemek zorundasınız. Ancak kart en az 180 gün hareketsiz kaldığında 'hareketsiz kart' kabul edilir ve bu durumda ücret yansıtılmaz. Bu ücretler en fazla 12 ay bekletilebilir; 12. ay sonunda tahsil edilemezse iptal edilir.

- [K1] "Kesintisiz olarak, en az yüzseksen gün süreyle hareket görmeyen kredi kartları hareketsiz kart kabul edilir ve bu kartlara hareketsiz kaldığı müddetçe yıllık üyelik ücreti yansıtılamaz."
- [K1] "Hareketsiz kartlarda tahsil edilemeyen kredi kartı yıllık üyelik ücretleri, tahakkuk tarihinden itibaren en fazla son oniki aylık dönem için sonradan tahsil edilmek üzere bekletilebilir."
- [K1] "Anılan oniki aylık dönem sonunda kredi kartı yıllık ücretlerinin tahsil edilememesi hâlinde ise bu ücretler iptal edilir."
- WARNING, quote not in the article: "Anılan oniki aylık dönem sonunda kredi kartı yıllık ücretlerinin tahsil edilememesi hâlinde ise bu ücretler iptal edilir."

## G016 - Kredi kartımdan taksitli nakit avans kullandım. Banka bana hangi ücretleri yansıtabilir?

Expected: **full**, answer among the passages: True

K1. Finansal Tüketicilerden Alınacak Ücretlere İlişkin Usûl ve Esaslar Hakkında Tebliğ (2020/7), Madde 10 - Tüketici ve konut finansmanı kredilerine ilişkin ücretler
K2. Banka Kartları ve Kredi Kartları Hakkında Yönetmelik, Madde 20 - Faiz hesaplaması
K3. Finansal Tüketicilerden Alınacak Ücretlere İlişkin Usûl ve Esaslar Hakkında Tebliğ (2020/7), Madde 11 - Banka ve kredi kartı ücretleri
K4. Banka Kartları ve Kredi Kartları Kanunu, Madde 26 - Faiz hesaplaması
K5. Banka Kartları ve Kredi Kartları Hakkında Yönetmelik, Madde 24 - İlgili kuruluşlarca temin edilecek bilgiler

**gemini-lite** (tam): Kredi kartınızdan taksitli nakit avans kullandığınızda, taksitli nakit avans işlemleri için herhangi bir ücret tahsil edilemez [K1]. Ancak genel olarak nakit avans kullanılması durumunda tahsil edilen ücret, avans tutarının yüzde birini geçemez [K1].

- [K1] "Kredili mevduat hesaplarından kullandırılan krediler ile kredi kartlarından yapılan taksitli nakit avans işlemleri için ücret tahsil edilemez. Nakit avans kullanılması durumunda tahsil edilen ücret, avans tutarının yüzde birini geçemez."

**qwen** (tam): Kredi kartından taksitli nakit avansı için banka size herhangi bir ücret yansıtamaz. Ayrıca hesap özeti gönderimi, sanal kart oluşturma veya kayıp/çalınma nedeniyle yapılan iki adet kart yenileme için de ücret alınmaz. [K1][K3]

- [K1] "Kredili mevduat hesaplarından kullandırılan krediler ile kredi kartından yapılan taksitli nakit avans işlemleri için ücret tahsil edilemez."
- [K3] "Hesap özeti gönderimi, sanal kart oluşturma ve kullanımı ile bir takvim yılı içerisinde kayıp, çalıntı ve benzeri nedenler dolayısıyla gerçekleştirilen iki adede kadar kart yenileme karşılığında ücret alınamaz."
- WARNING, quote not in the article: "Kredili mevduat hesaplarından kullandırılan krediler ile kredi kartından yapılan taksitli nakit avans işlemleri için ücret tahsil edilemez."

## G017 - Mevduat/ Katılma/ Özel Cari hesabım için hesap işletim ücreti alınabilir mi?

Expected: **full**, answer among the passages: True

K1. Finansal Tüketicilerden Alınacak Ücretlere İlişkin Usûl ve Esaslar Hakkında Tebliğ (2020/7), Madde 13 - Mevduat ve katılım fonu işlemleri
K2. Finansal Tüketicilerden Alınacak Ücretlere İlişkin Usûl ve Esaslar Hakkında Tebliğ (2020/7), Madde 4 - Tanımlar
K3. Bankacılık Kanunu, Madde 144 - Faiz oranları ile diğer menfaatler
K4. Bankacılık Kanunu, Madde 3 - Tanımlar ve kısaltmalar
K5. Tüketicinin Korunması Hakkında Kanun, Madde 31 - Diğer hususlar

**gemini-lite** (tam): Mevduat ve katılım fonu hesaplarınızın açılışı, işletimi, saklanması veya bilgi işlem yatırımları gibi işlemler için bankalar sizden herhangi bir ücret alamaz [K1].

- [K1] "Finansal tüketicilerin açtıkları mevduat ve katılım fonu hesaplarının açılış işlemlerinde katlanılan operasyonel süreçler ve hesapların işletimi, hesapların işletime hazır bulundurulması, saklama hizmeti verilmesi ve bilgi işlem sistemi yatırımları kapsamında ücret alınamaz."

**qwen** (tam): Hayır, finansal tüketicilerin açtıkları mevduat veya katılım fonu hesapları için hesap işletim ücreti alınamaz. Bu kural, hesapların işletimi, saklanması ve bilgi işlem sistemi yatırımları kapsamında geçerlidir [K1].

- [K1] "(1) Finansal tüketicilerin açtıkları mevduat ve katılım fonu hesaplarının açılış işlemlerinde katlanılan operasyonel süreçler ve hesapların işletimi, hesapların işletime hazır bulundurulması, saklama hizmeti verilmesi ve bilgi işlem sistemi yatırımları kapsamında ücret alınamaz."

## G018 - Banka aldığım kredi ile ilgili olarak benden rehin, ipotek ve ekspertiz ücreti alabilir mi?

Expected: **full**, answer among the passages: True

K1. Finansal Tüketicilerden Alınacak Ücretlere İlişkin Usûl ve Esaslar Hakkında Tebliğ (2020/7), Madde 10 - Tüketici ve konut finansmanı kredilerine ilişkin ücretler
K2. Bankacılık Kanunu, Madde 56 - Ortaklık paylarına ilişkin sınırlamalar
K3. Bankacılık Kanunu, Madde 61 - Mevduatın ve katılım fonunun çekilmesi
K4. Finansal Tüketicilerden Alınacak Ücretlere İlişkin Usûl ve Esaslar Hakkında Tebliğ (2020/7), Madde 2 - Kapsam
K5. Banka Kartları ve Kredi Kartları Hakkında Yönetmelik, Madde 22 - Kredi kartı limiti ve asgari tutar

**gemini-lite** (tam): Banka, rehin, ipotek ve ekspertiz işlemleri için yalnızca üçüncü kişilere ödenen ücretleri alabilir [K1]. Başka bir ek ücret talep edilemez.

- [K1] "Taşınır ve taşınmazlara ilişkin rehin, ipotek ve ekspertiz işlemlerinde yalnızca üçüncü kişilere ödenen ücretler alınabilir."

**qwen** (tam): Banka size kredi için rehin, ipotek veya ekspertiz ücreti alamaz. Bu ücretler sadece üçüncü kişilere ödenirse tahsil edilebilir [K1].

- [K1] "Taşınır ve taşınmazlara ilişkin rehin, ipotek ve ekspertiz işlemlerinde yalnızca üçüncü kişilere ödenen ücretler alınabilir."

## G019 - Konut kredisi taksitlerim bitti, buna ilişkin bankadan alacağım borcu yoktur kağıdı için banka benden ücret tahsil edebilir mi?

Expected: **full**, answer among the passages: True

K1. Finansal Tüketicilerden Alınacak Ücretlere İlişkin Usûl ve Esaslar Hakkında Tebliğ (2020/7), Madde 10 - Tüketici ve konut finansmanı kredilerine ilişkin ücretler
K2. Finansal Tüketicilerden Alınacak Ücretlere İlişkin Usûl ve Esaslar Hakkında Tebliğ (2020/7), Madde 11 - Banka ve kredi kartı ücretleri
K3. Tüketicinin Korunması Hakkında Kanun, Madde 34 - Temerrüt
K4. Tüketicinin Korunması Hakkında Kanun, Madde 28 - Temerrüt
K5. Finansal Tüketicilerden Alınacak Ücretlere İlişkin Usûl ve Esaslar Hakkında Tebliğ (2020/7), Madde 2 - Kapsam

**gemini-lite** (tam): Konut kredisi taksitleriniz bittikten sonra borcunuzun bulunmadığına dair talep edeceğiniz bilgi yazısı için banka bir defaya mahsus olmak üzere ücret alamaz [K1].

- [K1] "Finansal tüketicilerin ilgili kuruluşlardan borçlarının bulunmadığına dair talep ettikleri bilgi yazıları için bir defaya mahsus olmak üzere ücret alınamaz."

**qwen** (tam): Hayır, kredi taksitlerin bitmesi nedeniyle banka size ücret tahsil edemez. Reddedilen kredi taleplerinden başka herhangi bir ücret alınamaz [K1]. Bu tebliğ bankalar ve tüketici kredisi veren kuruluşları kapsar [K5].

- [K1] "(3) Reddedilen kredi taleplerinden bir kamu kurum ve kuruluşuna veya üçüncü kişilere ödenen ücretler hariç olmak üzere herhangi bir ücret alınamaz."
- [K5] "(1) Bu Tebliğ bankalar, tüketici kredisi veren finansal kuruluşlar ve kart çıkaran kuruluşlar ile bu kuruluşlar tarafından finansal tüketiciye sunulan ürün veya hizmetleri kapsar."

## G024 - Banka, müşterilerine ilişkin bilgi ve belgeleri ne kadar süre ile saklamak zorundadır ve talep ettiğim evrak için benden ücret isteyebilir mi?

Expected: **full**, answer among the passages: True

K1. Bankacılık Kanunu, Madde 42 - Belgelerin saklanması
K2. Bankacılık Kanunu, Madde 76 - Müşteri hakları
K3. Bankacılık Kanunu, Madde 73 - Sırların saklanması
K4. Bankacılık Kanunu, Madde 96 - Bilgi ve belge isteme
K5. Bankacılık Kanunu, Madde 123 - Fonun bilgi ve belge isteme yetkisi

**gemini-lite** (kismi): Bankalar, alınan yazılar ve faaliyetlerle ilgili belgelerin asıllarını veya kopyalarını on yıl süreyle saklamak zorundadır [K1]. Talep ettiğiniz evraklar için ücret istenip istenemeyeceği konusunda kaynaklarda herhangi bir bilgi bulunmamaktadır.

- [K1] "Alınan yazılar ve faaliyetler ile ilgili belgelerin asılları veya bunun mümkün olmadığı hâllerde sıhhatlerinden şüpheye mahal vermeyecek kopyaları ve yazılan yazıların makine ile alınmış, tarih ve numara sırası verilerek düzenlenecek suretleri, usûlleri çerçevesinde ilgili banka nezdinde on yıl süreyle saklanır."

**qwen** (tam): Banka müşterilerinizin bilgilerini en az on yıl süreyle saklamak zorundadır [K1]. Ancak bu belgeleri talep ettiğinizde banka size ücret talep edemez; sadece ilgili kuruma bilgiyi vermeniz gerekir [K4].

- [K1] "Alınan yazılar ve faaliyetler ile ilgili belgelerin asılları veya bunun mümkün olmadığı hâllerde sıhhatlerinden şüpheye mahal vermeyecek kopyaları ve yazılan yazıların makine ile alınmış, tarih ve numara sırası verilerek düzenlenecek suretleri, usûlleri çerçevesinde ilgili banka nezdinde on yıl süreyle saklanır."
- [K4] "Bu Kanunun 93 üncü maddesinin birinci fıkrasının (a) bendinde belirtilen kuruluşlar ile ortakları, bunların bağlı ortaklıkları, nitelikli paya sahip olduğu ortaklıkları, birlikte kontrol ettiği ortaklıkları, şubeleri ile temsilcilikleri, bağımsız denetim, değerleme ve destek hizmeti kuruluşları gizli dahi olsa bu Kanunun uygulanması ile ilgili olarak her türlü bilgi ve belgeyi Kurumun talebi üzerine Kuruma tevdi etmekle yükümlüdür."

## G025 - Tüketici Kredisi sözleşmesi nedir?

Expected: **full**, answer among the passages: True

K1. Tüketicinin Korunması Hakkında Kanun, Madde 22 - Tüketici kredisi sözleşmeleri
K2. Tüketicinin Korunması Hakkında Kanun, Madde 30 - Bağlı krediler
K3. Tüketicinin Korunması Hakkında Kanun, Madde 25 - Faiz oranı
K4. Tüketicinin Korunması Hakkında Kanun, Madde 29 - Sigorta, yan finansal ürün ve hizmet sunumu
K5. Tüketicinin Korunması Hakkında Kanun, Madde 31 - Diğer hususlar

**gemini-lite** (tam): Tüketici kredisi sözleşmesi, kredi verenin tüketiciye faiz veya benzeri bir menfaat karşılığında ödemenin ertelenmesi, ödünç veya benzeri finansman şekilleri aracılığıyla kredi verdiği veya kredi vermeyi taahhüt ettiği sözleşmedir [K1]. Ayrıca kredi kartı sözleşmeleri, ödemenin üç aydan daha uzun süre ertelenmesi veya taksitle ödeme imkânı sağlanması hâlinde tüketici kredisi sözleşmesi olarak değerlendirilir [K1].

- [K1] "Tüketici kredisi sözleşmesi, kredi verenin tüketiciye faiz veya benzeri bir menfaat karşılığında ödemenin ertelenmesi, ödünç veya benzeri finansman şekilleri aracılığıyla kredi verdiği veya kredi vermeyi taahhüt ettiği sözleşmeyi ifade eder."

**qwen** (tam): Tüketici kredisi sözleşmesi, faiz karşılığında borcun ertelenmesi veya finansman sağlanması için yapılan yazılı anlaşmadır. Kredi kartı ile üç aydan uzun süreli taksitlerde de bu sayılır ancak faiz oranı kredi kartı şartnamesinde belirtilen orandan fazla olamaz.

- [K1] "Tüketici kredisi sözleşmesi, kredi verenin tüketiciye faiz veya benzeri bir menfaat karşılığında ödemenin ertelenmesi, ödünç veya benzeri finansman şekilleri aracılığıyla kredi verdiği veya kredi vermeyi taahhüt ettiği sözleşmeyi ifade eder."

## G026 - Tüketici kredilerinde sigorta yaptırmak zorunlu mudur?

Expected: **full**, answer among the passages: True

K1. Tüketicinin Korunması Hakkında Kanun, Madde 29 - Sigorta, yan finansal ürün ve hizmet sunumu
K2. Tüketicinin Korunması Hakkında Kanun, Madde 38 - Sigorta, yan finansal ürün ve hizmet sunumu
K3. Tüketicinin Korunması Hakkında Kanun, Madde 42 - Teminat
K4. Tüketicinin Korunması Hakkında Kanun, Madde 49 - Finansal hizmetlere ilişkin mesafeli sözleşmeler
K5. Finansal Tüketicilerden Alınacak Ücretlere İlişkin Usûl ve Esaslar Hakkında Tebliğ (2020/7), Madde 5 - Sözleşme esasları

**gemini-lite** (tam): Tüketici kredilerinde sigorta yaptırılması için tüketicinin yazılı veya kalıcı veri saklayıcısı aracılığıyla açık talebi gereklidir [K1]. Kredi veren, sigorta içermeyen bir sözleşmeyi de tüketiciye teklif etmek koşuluyla sigortalı kredi sözleşmesi sunabilir [K1].

- [K1] "Tüketicinin yazılı veya kalıcı veri saklayıcısı aracılığıyla açık talebi olmaksızın kredi bağlantılı sigorta yaptırılamaz."
- [K1] "Kredi veren, kredi bağlantılı sigorta içermeyen bir sözleşmeyi de tüketiciye teklif etmek koşuluyla kredi bağlantılı sigorta yaptırılmasını içeren bir kredi sözleşmesini tüketiciye sunabilir."

**qwen** (tam): Evet, kredi sözleşmesi yaparken sigorta yaptırmanız gerekebilir ancak banka bunu sizin izniniz olmadan yapamaz. Banka size önce sigortasız bir teklif sunup onayınızı almalı ve istediğiniz sigorta şirketinden teminatı kabul etmelidir [K1][K2].

- [K1] "Tüketicinin yazılı veya kalıcı veri saklayıcısı aracılığıyla açık talebi olmaksızın kredi bağlantılı sigorta yaptırılamaz."
- [K2] "Tüketicinin istediği sigorta şirketinden sağladığı teminat, konut finansmanı kuruluşu tarafından kabul edilmek zorundadır."

## G027 - Tüketici kredilerinde sözleşmesi yan finansal ürün alım şartına bağlanabilir mi?

Expected: **full**, answer among the passages: True

K1. Tüketicinin Korunması Hakkında Kanun, Madde 29 - Sigorta, yan finansal ürün ve hizmet sunumu
K2. Tüketicinin Korunması Hakkında Kanun, Madde 38 - Sigorta, yan finansal ürün ve hizmet sunumu
K3. Tüketicinin Korunması Hakkında Kanun, Madde 22 - Tüketici kredisi sözleşmeleri
K4. Finansal Tüketicilerden Alınacak Ücretlere İlişkin Usûl ve Esaslar Hakkında Tebliğ (2020/7), Madde 5 - Sözleşme esasları
K5. Tüketicinin Korunması Hakkında Kanun, Madde 4 - Temel ilkeler

**gemini-lite** (tam): Tüketici kredisi sözleşmesi, kredi ile ilgili olanlar hariç yan finansal ürün ve hizmetlerin satın alınması şartına bağlanamaz [K1].

- [K1] "Tüketici kredisi sözleşmesi, kredi ile ilgili olanlar hariç yan finansal ürün ve hizmetlerin satın alınması şartına bağlanamaz."

**qwen** (tam): Hayır, tüketici kredisi sözleşmesi yan finansal ürün alım şartına bağlanamaz. Kredi sözleşmesi sadece kredi borcunun geri ödenmesini temin etmek üzere düzenlenmelidir. Buna ek olarak, kredi bağlantılı sigorta da tüketicinin açık talebi olmadan zorunlu yapılamaz ve istenen sigorta kabul edilmelidir.

- [K1] "Tüketici kredisi sözleşmesi, kredi ile ilgili olanlar hariç yan finansal ürün ve hizmetlerin satın alınması şartına bağlanamaz."
- [K2] "Konut finansmanı sözleşmesi, kredi ile ilgili olanlar hariç yan finansal ürün ve hizmetlerin satın alınması şartına bağlanamaz."

## G028 - Kullanılan kredilerde tahsil edilen tahsis ücreti, istihbarat ücreti vb. kesintiler yasal mıdır?

Expected: **full**, answer among the passages: True

K1. Finansal Tüketicilerden Alınacak Ücretlere İlişkin Usûl ve Esaslar Hakkında Tebliğ (2020/7), Madde 10 - Tüketici ve konut finansmanı kredilerine ilişkin ücretler
K2. Bankacılık Kanunu, Madde 102 - Ücretler, malî ve diğer sosyal haklar
K3. Banka Kartları ve Kredi Kartları Hakkında Yönetmelik, Madde 17 - Sözleşme şartları
K4. Bankacılık Kanunu, Madde 125 - Fon Kurulu Başkan ve üyeleri ile Fon personelinin ücretleri, malî ve diğer sosyal hakları
K5. Finansal Tüketicilerden Alınacak Ücretlere İlişkin Usûl ve Esaslar Hakkında Tebliğ (2020/7), Madde 11 - Banka ve kredi kartı ücretleri

**gemini-lite** (tam): Krediler için sadece kredi tahsis ücreti alınabilir, bunun dışında istihbarat ücreti, işlem fişi ücreti gibi her ne ad altında olursa olsun başkaca bir ücret alınması yasal değildir [K1]. Kredi tahsis ücreti ise kullandırılan kredi anaparasının binde beşini geçemez [K1].

- [K1] "Finansal tüketicilere kullandırılacak krediler için kredi ihtiyacının karşılanmasına olanak sağlayan sistemin işletilmesi ve operasyonel süreçlerin yönetilmesi amacıyla alınan tahsis ücreti dışında, istihbarat ücreti, kredi işlem fişi ücreti, ödeme planı değiştirme ücreti, değişken taksitli ödeme planı ücreti gibi her ne ad altında olursa olsun başkaca bir ücret alınamaz."
- [K1] "Kredi tahsis ücreti, kullandırılan kredi anaparasının binde beşini geçemez."

**qwen** (tam): Hayır, kullanılan kredilerde tahsis ücreti dışında istihbarat, işlem fişi veya ödeme planı değiştirme gibi başkaca ücretler yasal değildir. Sadece kredi ihtiyacını karşılayan sistemin işletilmesi için alınan tahsis ücreti alınabilir ve bu da anaparanın binde beşini geçemez [K1]. Reddedilen talepler hariç olmak üzere herhangi bir ücret talep edilemez [K1].

- [K1] "(1) Finansal tüketicilere kullandırılacak krediler için kredi ihtiyacının karşılanmasına olanak sağlayan sistemin işletilmesi ve operasyonel süreçlerin yönetilmesi amacıyla alınan tahsis ücreti dışında, istihbarat ücreti, kredi işlem fişi ücreti, ödeme planı değiştirme ücreti, değişken taksitli ödeme planı ücreti gibi her ne ad altında olursa olsun başkaca bir ücret alınamaz."
- [K1] "(3) Reddedilen kredi taleplerinden bir kamu kurum ve kuruluşuna veya üçüncü kişilere ödenen ücretler hariç olmak üzere herhangi bir ücret alınamaz."

## G030 - Tüketici kredilerinde tüketicinin temerrüde düşmesi durumunda kalan borcun tamamı hangi şartlarda talep edilebilir?

Expected: **full**, answer among the passages: True

K1. Tüketicinin Korunması Hakkında Kanun, Madde 28 - Temerrüt
K2. Tüketicinin Korunması Hakkında Kanun, Madde 34 - Temerrüt
K3. Tüketicinin Korunması Hakkında Kanun, Madde 19 - Temerrüt
K4. Tüketicinin Korunması Hakkında Kanun, Madde 37 - Erken ödeme
K5. Banka Kartları ve Kredi Kartları Hakkında Yönetmelik, Madde 17 - Sözleşme şartları

**gemini-lite** (tam): Belirli süreli kredi sözleşmelerinde borcun tamamının talep edilebilmesi için kredi verenin tüm edimlerini yerine getirmiş olması ve tüketicinin birbirini izleyen en az iki taksidi ödemede temerrüde düşmesi gerekir [K1]. Ayrıca kredi veren bu hakkı kullanabilmek için tüketiciye en az otuz gün süre vererek muacceliyet uyarısında bulunmak zorundadır [K1].

- [K1] "Belirli süreli kredi sözleşmelerinde tüketicinin taksitleri ödemede temerrüde düşmesi durumunda, kredi veren, borcun tamamının ifasını talep etme hakkını saklı tutmuşsa, bu hak ancak kredi verenin bütün edimlerini ifa etmiş olması, tüketicinin de birbirini izleyen en az iki taksidi ödemede temerrüde düşmesi hâlinde kullanılabilir."
- [K1] "Kredi verenin bu hakkı kullanabilmesi için tüketiciye en az otuz gün süre vererek muacceliyet uyarısında bulunması zorunludur."

**qwen** (tam): Tüketici kredilerinde borcun tamamının ifası, satıcı veya sağlayıcının bütün yükümlülüklarını yerine getirmiş olması ve tüketicinin birbirini izleyen en az iki taksidi ödemede temerrüde düşmesi durumunda talep edilebilir. Ayrıca tüketiciye en az otuz gün süre vererek muacceliyet uyarısında bulunulması zorunludur. [K3]


## G031 - Tüketici kredisi kullanımından caymak mümkün müdür?

Expected: **full**, answer among the passages: True

K1. Tüketicinin Korunması Hakkında Kanun, Madde 24 - Cayma hakkı
K2. Tüketicinin Korunması Hakkında Kanun, Madde 43 - Cayma hakkı
K3. Tüketicinin Korunması Hakkında Kanun, Madde 30 - Bağlı krediler
K4. Tüketicinin Korunması Hakkında Kanun, Madde 31 - Diğer hususlar
K5. Tüketicinin Korunması Hakkında Kanun, Madde 50 - Devre tatil ve uzun süreli tatil hizmeti sözleşmeleri

**gemini-lite** (tam): Tüketici, on dört gün içinde herhangi bir gerekçe göstermeksizin ve cezai şart ödemeksizin tüketici kredisi sözleşmesinden cayma hakkına sahiptir [K1]. Cayma hakkını kullanan tüketicinin krediden faydalandığı hâllerde, tüketici, anaparayı ve kredinin kullanıldığı tarihten anaparanın geri ödendiği tarihe kadar olan sürede tahakkuk eden faizi en geç cayma bildirimini kredi verene göndermesinden sonra otuz gün içinde geri öder [K1].

- [K1] "Tüketici, on dört gün içinde herhangi bir gerekçe göstermeksizin ve cezai şart ödemeksizin tüketici kredisi sözleşmesinden cayma hakkına sahiptir."

**qwen** (tam): Evet, tüketici kredisinden cayma hakkınız vardır. Bu hak için gerekçe göstermenize veya ceza ödemenize gerek yoktur. Cayma bildiriminizi kredi verene on dört gün içinde yöneltilmeniz yeterlidir.

- [K1] "Tüketici, on dört gün içinde herhangi bir gerekçe göstermeksizin ve cezai şart ödemeksizin tüketici kredisi sözleşmesinden cayma hakkına sahiptir."

## G033 - Bankalar hangi hizmetler için masraf ya da ücret talep edebilir?

Expected: **full**, answer among the passages: False

K1. Tüketicinin Korunması Hakkında Kanun, Madde 4 - Temel ilkeler
K2. Finansal Tüketicilerden Alınacak Ücretlere İlişkin Usûl ve Esaslar Hakkında Tebliğ (2020/7), Madde 4 - Tanımlar
K3. Finansal Tüketicilerden Alınacak Ücretlere İlişkin Usûl ve Esaslar Hakkında Tebliğ (2020/7), Madde 15 - Kampanyalar ve özel hizmetler
K4. Finansal Tüketicilerden Alınacak Ücretlere İlişkin Usûl ve Esaslar Hakkında Tebliğ (2020/7), Madde 2 - Kapsam
K5. Bankacılık Kanunu, Madde 144 - Faiz oranları ile diğer menfaatler

**gemini-lite** (tam): Bankaların tüketiciye sundukları ürün veya hizmetlerde faiz dışında alabilecekleri her türlü ücret, komisyon ve masraf türleri ile usul ve esaslar Türkiye Cumhuriyet Merkez Bankası tarafından belirlenir [K1]. Ayrıca bankalar, tüketici yararına düzenlenen kampanyalar kapsamındaki ürün veya hizmetlerden [K3] ve tüketicinin talebi ile bilgilendirilmesi suretiyle sunulan özellikli ürün veya hizmetlerden mutabık kalarak ücret tahsil edebilir [K3].

- [K1] "Bankalar, tüketici kredisi veren finansal kuruluşlar ve kart çıkaran kuruluşlar tarafından tüketiciye sunulan ürün veya hizmetlerde ise tüketiciden faiz dışında alınacak her türlü ücret, komisyon ve masraf türleri ile bunlara ilişkin usul ve esaslar Bakanlığın görüşü alınarak bu Kanunun ruhuna uygun olarak ve tüketiciyi koruyacak şekilde Türkiye Cumhuriyet Merkez Bankası tarafından belirlenir."
- [K3] "Ayrıca, kuruluşlar çeşitli ürün veya hizmetlerini finansal tüketici yararına özellikler barındıracak şekilde kampanya düzenleyebilirler. Bu kampanyalar kapsamında finansal tüketicinin talebine sunulan ürün veya hizmetlerden ücret tahsil edilebilir."
- [K3] "Bunların dışında kuruluşlar finansal tüketicinin talebi ve bilgilendirilmesi suretiyle sundukları özellikli ürün veya hizmetlerden de finansal tüketici ile mutabık kalarak ücret tahsil edebilirler."

**qwen** (tam): Bankalar, kampanya kapsamında sunulan ürün ve hizmetlerden, ayrıca müşterinin talebi ve bilgilendirilmesi üzerine sunduğu özel ürün ve hizmetlerden ücret talep edebilir. Ayrıca birden fazla ürünü paket halinde sunarken ayrı ayrı sunulması durumunda elde edilen toplamdan fazlasını alamazlar. Ancak taahhütlerin yerine getirilememesi durumunda ceza bedeli kesilemez [K3].

- [K3] "(2) Kuruluşların finansal tüketicinin harcama, talimat gibi taahhütler karşılığı belirli bir ürün veya hizmetten faydalanmasını sağlayan uygulamalarında, ilgili taahhüdün yerine getirilememesi hâlinde peşin olarak verilen puan veya faydalanılan ürün veya hizmet bedelinin taahhütle karşılanamayan kısmı dışında herhangi bir ceza bedeli tahsil edilemez."
- [K3] "(1) Kuruluşların birden fazla ürün veya hizmeti bir arada sunmalarına imkan veren ürün veya hizmet paketlerinde ürün veya hizmetlerin ayrı ayrı sunulmasında elde edilebilecek ücret toplamını aşmayacak şekilde ücret tahsil edilebilir."
- [K3] "(1) Ayrıca, kuruluşlar çeşitli ürün veya hizmetlerini finansal tüketici yararına özellikler barındıracak şekilde kampanya düzenleyebilirler. Bu kampanyalar kapsamında finansal tüketicinin talebine sunulan ürün veya hizmetlerden ücret tahsil edilebilir."
- [K3] "(1) Bunların dışında kuruluşlar finansal tüketicinin talebi ve bilgilendirilmesi suretiyle sundukları özellikli ürün veya hizmetlerden de finansal tüketici ile mutabık kalarak ücret tahsil edebilirler."
- WARNING, quote not in the article: "(1) Ayrıca, kuruluşlar çeşitli ürün veya hizmetlerini finansal tüketici yararına özellikler barındıracak şekilde kampanya düzenleyebilirler. Bu kampanyalar kapsamında finansal tüketicinin talebine sunulan ürün veya hizmetlerden ücret tahsil edilebilir."
- WARNING, quote not in the article: "(1) Bunların dışında kuruluşlar finansal tüketicinin talebi ve bilgilendirilmesi suretiyle sundukları özellikli ürün veya hizmetlerden de finansal tüketici ile mutabık kalarak ücret tahsil edebilirler."

## G035 - Bağlı kredi sözleşmesi nedir?

Expected: **full**, answer among the passages: True

K1. Tüketicinin Korunması Hakkında Kanun, Madde 30 - Bağlı krediler
K2. Tüketicinin Korunması Hakkında Kanun, Madde 35 - Bağlı krediler
K3. Tüketicinin Korunması Hakkında Kanun, Madde 43 - Cayma hakkı
K4. Tüketicinin Korunması Hakkında Kanun, Madde 50 - Devre tatil ve uzun süreli tatil hizmeti sözleşmeleri
K5. Tüketicinin Korunması Hakkında Kanun, Madde 31 - Diğer hususlar

**gemini-lite** (tam): Bağlı kredi sözleşmesi, tüketici kredisinin belirli bir mal veya hizmetin tedariki için verilmesi ve bu iki sözleşmenin ekonomik birlik oluşturması durumudur [K1]. Ayrıca, konut finansmanı kredisinin belirli bir konutun satın alınması amacıyla verilmesi ve ekonomik birlik oluşturması da bağlı kredi sözleşmesi olarak kabul edilir [K2].

- [K1] "Bağlı kredi sözleşmesi; tüketici kredisinin münhasıran belirli bir malın veya hizmetin tedarikine ilişkin bir sözleşmenin finansmanı için verildiği ve bu iki sözleşmenin objektif açıdan ekonomik birlik oluşturduğu sözleşmedir."
- [K2] "Bağlı kredi sözleşmesi; konut finansmanı kredisinin münhasıran belirli bir konutun satın alınması durumunda bir sözleşmenin finansmanı için verildiği ve bu iki sözleşmenin objektif açıdan ekonomik bir birlik oluşturduğu sözleşmedir."

**qwen** (tam): Bağlı kredi, tüketiciye verilen kredi ile belirli bir mal veya hizmetin alınıp teslimi arasındaki ilişki nedeniyle birbirine bağlıdır. Bu iki sözleşme arasında ekonomik bir birlik olmalıdır. Ancak satıcı ve kredi veren arasında doğrudan bir sözleşme yoksa da bu durum oluşabilir.

- [K1] "(1) Bağlı kredi sözleşmesi; tüketici kredisinin münhasıran belirli bir malın veya hizmetin tedarikine ilişkin bir sözleşmenin finansmanı için verildiği ve bu iki sözleşmenin objektif açıdan ekonomik birlik oluşturduğu sözleşmedir."
- [K2] "(1) Bağlı kredi sözleşmesi; konut finansmanı kredisinin münhasıran belirli bir konutun satın alınması durumunda bir sözleşmenin finansmanı için verildiği ve bu iki sözleşmenin objektif açıdan ekonomik bir birlik oluşturduğu sözleşmedir."

## G038 - Banka ile sorun yaşıyorum ne yapmalıyım, bankaya yaptığım şikayet ve itiraz başvurularına banka ne kadar sürede cevap verir?

Expected: **partial**, answer among the passages: False

K1. Banka Kartları ve Kredi Kartları Kanunu, Madde 11 - Şikâyet ve itirazlar
K2. Kişisel Verilerin Korunması Kanunu, Madde 14 - Kurula şikâyet
K3. Bankacılık Kanunu, Madde 163 - İtiraz ve bildirim
K4. Bankacılık Kanunu, Madde 69 - İyileştirici önlemler
K5. Bankacılık Kanunu, Madde 76 - Müşteri hakları

**gemini-lite** (tam): Kart çıkaran kuruluşlar, kart kullanımıyla ilgili şikayet ve itiraz başvurularını başvuru tarihinden itibaren yirmi gün içinde hamilin başvuru yöntemiyle ve gerekçeli olarak cevaplandırmak zorundadır. Kredi kartı işlemleri için son ödeme tarihinden itibaren on gün içinde kuruluşa başvurularak itiraz edilebilir.

- [K1] "Kart çıkaran kuruluşlar, kart ve ek kart hamillerinin kart kullanımıyla ilgili olarak yapacakları şikâyet ve itiraz başvurularını, başvuru tarihinden itibaren yirmi gün içinde hamilin başvuru yöntemi kullanılarak ve gerekçeli bir şekilde cevaplandırmak zorundadır."
- [K1] "Kredi kartı ile yapılan işlemlere, son ödeme tarihinden itibaren on gün içinde, kart çıkaran kuruluşa başvurmak suretiyle itiraz edilebilir."

**qwen** (tam): Banka ile yaşadığınız sorun için öncelikle bankaya şikayet ve itiraz yapabilirsiniz. Kart kullanımıyla ilgili sorunlarda banka size başvur tarihinden itibaren 20 gün içinde cevap vermesi gerekir [K1]. Diğer kişisel haklarınızla ilgili sorunlarda ise banka cevabını vermezse veya yetersiz bulursa, başvuru tarihinden itibaren en geç 60 gün içinde Kurula şikayet edebilirsiniz [K2].

- [K1] "kart çıkaran kuruluşlar, kart ve ek kart hamillerinin kart kullanımıyla ilgili olarak yapacakları şikâyet ve itiraz başvurularını, başvuru tarihinden itibaren yirmi gün içinde hamilin başvuru yöntemi kullanılarak ve gerekçeli bir şekilde cevaplandırmak zorundadır."
- [K2] "(1) Başvurunun reddedilmesi, verilen cevabın yetersiz bulunması veya süresinde başvuruya cevap verilmemesi hâllerinde; ilgili kişi, veri sorumlusunun cevabını öğrendiği tarihten itibaren otuz ve her hâlde başvuru tarihinden itibaren altmış gün içinde Kurula şikâyette bulunabilir."

## G039 - Mevduat zamanaşımı ne demektir?

Expected: **full**, answer among the passages: True

K1. Bankacılık Kanunu, Madde 62 - Zamanaşımı
K2. Bankacılık Kanunu, Madde 130 - Fonun gelirleri
K3. Tüketicinin Korunması Hakkında Kanun, Madde 12 - Zamanaşımı
K4. Tüketicinin Korunması Hakkında Kanun, Madde 16 - Zamanaşımı
K5. Bankacılık Kanunu, Madde 141 - Zamanaşımı

**gemini-lite** (tam): Bankalardaki mevduat, katılım fonu, emanet ve alacaklarınız için hak sahibi olarak en son talebiniz, işleminiz veya yazılı talimatınız tarihinden itibaren on yıl içinde aramadığınız tutarlar zamanaşımına uğrar [K1]. Zamanaşımına uğrayan bu tutarlar, banka tarafından size ulaşılamaması durumunda yapılacak ilanın ardından Fona gelir olarak kaydedilir [K1].

- [K1] "Bankalar nezdlerindeki mevduat, katılım fonu, emanet ve alacaklardan hak sahibinin en son talebi, işlemi, herhangi bir yazılı talimatı tarihinden başlayarak on yıl içinde aranmayanlar zamanaşımına tâbidir."
- [K1] "Zamanaşımına uğrayan her türlü mevduat, katılım fonu, emanet ve alacaklar banka tarafından hak sahibine ulaşılamaması hâlinde, yapılacak ilânı müteakiben Fona gelir kaydedilir."

**qwen** (tam): Mevduat için zamanaşım, hak sahibinin en son talebi veya işlem tarihinden itibaren on yıl içinde aranmamasıdır. Bu süre bankacılık mevzuatında özel olarak belirlenmiştir. Diğer genel tüketici koruma kanunlarındaki iki yıllık süreler bu konuda geçerli değildir. [K1]


## G040 - Mevduat/Katılım fonu sigortası nedir?

Expected: **full**, answer among the passages: True

K1. Bankacılık Kanunu, Madde 63 - Mevduatın ve katılım fonunun sigortalanması
K2. Bankacılık Kanunu, Madde 64 - Sigorta kapsamı dışında kalan mevduat ve katılım fonu
K3. Bankacılık Kanunu, Madde 111 - Fonun kuruluş ve bağımsızlığı
K4. Bankacılık Kanunu, Madde 135 - Sigortaya tâbi mevduat ve katılım fonu tutarının eksik beyanı hâlinde uygulanacak takip ve tahsil usulleri
K5. Bankacılık Kanunu, Madde 60 - Mevduat ve katılım fonu kabulü

**gemini-lite** (tam): Resmi kuruluşlar, kredi kuruluşları ve finansal kuruluşlara ait olanlar haricindeki tüm mevduat ve katılım fonları, Tasarruf Mevduatı Sigorta Fonu tarafından sigorta edilir [K1]. Kredi kuruluşları, nezdlerindeki bu fonları sigortaya tâbi kısım üzerinden sigorta ettirmek ve prim ödemek zorundadır [K1].

- [K1] "Kredi kuruluşları nezdlerindeki resmi kuruluşlar, kredi kuruluşları ve finansal kuruluşlara ait olanlar haricindeki tüm mevduat ve katılım fonları, Tasarruf Mevduatı Sigorta Fonu tarafından sigorta edilir."

**qwen** (tam): Tüm kredi kuruluşlarındaki resmi olmayan mevduat ve katılım fonları Tasarruf Mevduatı Sigorta Fonu tarafından sigortalanır. Kapsam ve tutar, ilgili bakanlıkların görüşüyle Fon Kurulu tarafından belirlenir.

- [K1] "Kredi kuruluşları nezdlerindeki resmi kuruluşlar, kredi kuruluşları ve finansal kuruluşlara ait olanlar haricindeki tüm mevduat ve katılım fonları, Tasarruf Mevduatı Sigorta Fonu tarafından sigorta edilir."
- [K1] "Sigortaya tabi olacak mevduat ve katılım fonlarının kapsamı ve tutarı, Hazine ve Maliye Bakanlığı, Merkez Bankası ve Kurulun olumlu görüşü alınmak suretiyle Fon Kurulu tarafından belirlenir."

## G041 - Mevduatımı istediğim zaman çekebilir miyim?

Expected: **full**, answer among the passages: True

K1. Bankacılık Kanunu, Madde 61 - Mevduatın ve katılım fonunun çekilmesi
K2. Bankacılık Kanunu, Madde 62 - Zamanaşımı
K3. Bankacılık Kanunu, Madde 60 - Mevduat ve katılım fonu kabulü
K4. Finansal Tüketicilerden Alınacak Ücretlere İlişkin Usûl ve Esaslar Hakkında Tebliğ (2020/7), Madde 4 - Tanımlar
K5. Bankacılık Kanunu, Madde 135 - Sigortaya tâbi mevduat ve katılım fonu tutarının eksik beyanı hâlinde uygulanacak takip ve tahsil usulleri

**gemini-lite** (tam): Mevduatınızı geri alma hakkınız hiçbir suretle sınırlandırılamaz. Ancak mevduat sahipleri ile kredi kuruluşları arasında vade ve ihbar süresi hakkında kararlaştırılan şartlar saklıdır [K1].

- [K1] "mevduat ve katılım fonu sahiplerine ödenmesi gereken tutarları geri alma hakları hiçbir suretle sınırlandırılamaz."
- [K1] "Mevduat veya katılma hesapsahipleri ile kredi kuruluşları arasında vade ve ihbar süresi hakkında kararlaştırılan şartlar saklıdır."
- WARNING, quote not in the article: "Mevduat veya katılma hesapsahipleri ile kredi kuruluşları arasında vade ve ihbar süresi hakkında kararlaştırılan şartlar saklıdır."

**qwen** (kismi): Evet, mevduatınızı çekme hakkınız sınırsızdır. Ancak banka ile sizin aranızda vade ve ihbar süresine dair bir sözleşme varsa bu süreler geçerlidir.

- [K1] "mevduat ve katılım fonu sahiplerine ödenmesi gereken tutarları geri alma hakları hiçbir suretle sınırlandırılamaz."
- [K1] "Mevduat veya katılma hesabı sahipleri ile kredi kuruluşları arasında vade ve ihbar süresi hakkında kararlaştırılan şartlar saklıdır."

## G045 - Ekstre nedir, fax veya e-mail ile alabilir miyim? Hesap kesim tarihimi nasıl değişir?

Expected: **full**, answer among the passages: True

K1. Banka Kartları ve Kredi Kartları Kanunu, Madde 3 - Tanımlar
K2. Banka Kartları ve Kredi Kartları Kanunu, Madde 26 - Faiz hesaplaması
K3. Banka Kartları ve Kredi Kartları Hakkında Yönetmelik, Madde 19 - Hesap özeti
K4. Banka Kartları ve Kredi Kartları Hakkında Yönetmelik, Madde 20 - Faiz hesaplaması
K5. Banka Kartları ve Kredi Kartları Hakkında Yönetmelik, Madde 17 - Sözleşme şartları

**gemini-lite** (yok): Kaynaklarda ekstrenin fax veya e-posta ile alınıp alınamayacağı ve hesap kesim tarihinin nasıl değiştirileceği hakkında bilgi bulunmamaktadır.


**qwen** (kismi): Ekstre 'hesap özeti' olarak tanımlanır ve banka kartı hamillerine gönderilir [K3]. Fax veya e-posta ile alım hakkı kaynaklarda belirtilmemiştir. Hesap kesim tarihini değiştirmek için mevcut kaynaklarda bilgi bulunmamaktadır; sadece son ödeme tarihi, borcun ödenmesi gereken en az tutarını belirleyen bir kavram olarak tanımlanmıştır [K1].

- [K3] ""Hesap özeti"."
- [K1] ""Son ödeme tarihi: Kart hamilinin, dönem borcunu veya ödemesi gereken asgarî tutarını gecikmeye düşmeden ödeyebileceği son günü""

## G047 - Açık Rıza Nedir?

Expected: **full**, answer among the passages: True

K1. Kişisel Verilerin Korunması Kanunu, Madde 3 - Tanımlar
K2. Kişisel Verilerin Korunması Kanunu, Madde 5 - Kişisel verilerin işlenme şartları
K3. Kişisel Verilerin Korunması Kanunu, Madde 9 - Kişisel verilerin yurt dışına aktarılması
K4. Kişisel Verilerin Korunması Kanunu, Madde 8 - Kişisel verilerin aktarılması
K5. Bankacılık Kanunu, Madde 73 - Sırların saklanması

**gemini-lite** (tam): Açık rıza, belirli bir konuya ilişkin, bilgilendirilmeye dayanan ve özgür iradeyle açıklanan rızayı ifade eder [K1].

- [K1] "Açık rıza: Belirli bir konuya ilişkin, bilgilendirilmeye dayanan ve özgür iradeyle açıklanan rızayı"

**qwen** (tam): Açık rıza; belirli bir konuya ilişkin, bilgilendirilmeye dayanan ve özgür iradeyle açıklanan rızadır [K1].

- [K1] ""Açık rıza: Belirli bir konuya ilişkin, bilgilendirilmeye dayanan ve özgür iradeyle açıklanan rızayı""

## G050 - Kişisel Veriler Hangi Şartlarda Silinmeli, Yok Edilmeli veya Anonim Hale Getirilmelidir?

Expected: **full**, answer among the passages: True

K1. Kişisel Verilerin Korunması Kanunu, Madde 7 - Kişisel verilerin silinmesi, yok edilmesi veya anonim hâle getirilmesi
K2. Kişisel Verilerin Korunması Kanunu, Geçici Madde 1 - Geçiş hükümleri
K3. Kişisel Verilerin Korunması Kanunu, Madde 11 - İlgili kişinin hakları
K4. Kişisel Verilerin Korunması Kanunu, Madde 3 - Tanımlar
K5. Kişisel Verilerin Korunması Kanunu, Madde 28 - İstisnalar

**gemini-lite** (tam): Kişisel verilerin işlenmesini gerektiren sebeplerin ortadan kalkması halinde, bu veriler kendiliğinden veya sizin talebiniz üzerine veri sorumlusu tarafından silinmeli, yok edilmeli veya anonim hale getirilmelidir [K1].

- [K1] "Bu Kanun ve ilgili diğer kanun hükümlerine uygun olarak işlenmiş olmasına rağmen, işlenmesini gerektiren sebeplerin ortadan kalkması hâlinde kişisel veriler resen veya ilgili kişinin talebi üzerine veri sorumlusu tarafından silinir, yok edilir veya anonim hâle getirilir."

**qwen** (tam): Kişisel veriler, işlenmesini gerektiren sebeplerin ortadan kalkması durumunda silinmeli, yok edilmeli veya anonim hale getirilmelidir. Bu durum veri sorumlusunun kendi başına veya ilgili kişinin talebi üzerine gerçekleşebilir. Ancak diğer kanunlarda farklı hükümler varsa bunlar geçerlidir.

- [K1] "(1) Bu Kanun ve ilgili diğer kanun hükümlerine uygun olarak işlenmiş olmasına rağmen, işlenmesini gerektiren sebeplerin ortadan kalkması hâlinde kişisel veriler resen veya ilgili kişinin talebi üzerine veri sorumlusu tarafından silinir, yok edilir veya anonim hâle getirilir."

## G054 - Veri Sorumlusu İlgili Kişinin Talebini Hangi Süre İçinde Yerine Getirir?

Expected: **full**, answer among the passages: True

K1. Kişisel Verilerin Korunması Kanunu, Madde 13 - Veri sorumlusuna başvuru
K2. Kişisel Verilerin Korunması Kanunu, Madde 15 - Şikâyet üzerine veya resen incelemenin usul ve esasları
K3. Kişisel Verilerin Korunması Kanunu, Madde 14 - Kurula şikâyet
K4. Kişisel Verilerin Korunması Kanunu, Geçici Madde 1 - Geçiş hükümleri
K5. Kişisel Verilerin Korunması Kanunu, Madde 12 - Veri güvenliğine ilişkin yükümlülükler

**gemini-lite** (tam): Veri sorumlusu, talebin niteliğine göre en kısa sürede ve en geç otuz gün içinde talebi ücretsiz olarak sonuçlandırır [K1]. İşlemin ayrıca bir maliyet gerektirmesi hâlinde Kurulca belirlenen tarife üzerinden ücret alınabilir [K1]. Başvurunun veri sorumlusunun hatasından kaynaklanması durumunda alınan ücret ilgiliye iade edilir [K1].

- [K1] "Veri sorumlusu başvuruda yer alan talepleri, talebin niteliğine göre en kısa sürede ve en geç otuz gün içinde ücretsiz olarak sonuçlandırır."

**qwen** (tam): Veri sorumlusu, ilgili kişinin talebini en kısa sürede ve en geç 30 gün içinde sonuçlandırmalıdır. Ancak işlem maliyeti gerektiriyorsa Kurulca belirlenen tarifeye göre ücret alınabilir.

- [K1] "Veri sorumlusu başvuruda yer alan talepleri, talebin niteliğine göre en kısa sürede ve en geç otuz gün içinde ücretsiz olarak sonuçlandırır."

## G055 - Doğrudan Kurula Şikâyet Yoluna Gidilebilir mi?

Expected: **full**, answer among the passages: True

K1. Kişisel Verilerin Korunması Kanunu, Madde 14 - Kurula şikâyet
K2. Kişisel Verilerin Korunması Kanunu, Madde 15 - Şikâyet üzerine veya resen incelemenin usul ve esasları
K3. Bankacılık Kanunu, Madde 105 - Kurul kararlarına karşı yargı yolu
K4. Bankacılık Kanunu, Madde 110 - Şahsi sorumluluk
K5. Bankacılık Kanunu, Madde 128 - Fon Kurulu kararlarına karşı yargı yolu

**gemini-lite** (tam): Doğrudan Kurula şikâyet yoluna gidilemez; öncelikle başvuru yolunun tüketilmesi gerekir [K1]. Başvurunun reddedilmesi, verilen cevabın yetersiz bulunması veya süresinde başvuruya cevap verilmemesi hâllerinde şikâyet hakkı doğar [K1].

- [K1] "13 üncü madde uyarınca başvuru yolu tüketilmeden şikâyet yoluna başvurulamaz."

**qwen** (kismi): Hayır, doğrudan Kurula şikâyet yapamazsınız. Önce ilgili kişisel verilerin korunması kurumu (KVKK) ile başvuru yapmanız gerekir. Başvurunuz reddedilirse veya yetersiz bulunursa otuz gün içinde Kurula şikâyette bulunabilirsiniz [K1].

- [K1] "13 üncü madde uyarınca başvuru yolu tüketilmeden şikâyet yoluna başvurulamaz."

## G056 - İlgili Kişinin Tazminat Davası Açma Hakkı Var mıdır?

Expected: **full**, answer among the passages: True

K1. Kişisel Verilerin Korunması Kanunu, Madde 14 - Kurula şikâyet
K2. Bankacılık Kanunu, Madde 127 - Fon Kurulu üyeleri, Fon personeli, Fonun atadığı veya Fonu temsilen seçilen yöneticilerin, iflas idare memurlarının ve Fon personelinin sorumlulukları
K3. Bankacılık Kanunu, Madde 104 - Kurul üyeleri ile Kurum personelinin cezaî ve hukukî sorumluluğu
K4. Bankacılık Kanunu, Madde 133 - Sorumluluk davalarına ilişkin istisnai yetkiler
K5. Tüketicinin Korunması Hakkında Kanun, Madde 51 - Paket tur sözleşmeleri

**gemini-lite** (tam): Kişilik hakları ihlal edilen kişilerin genel hükümlere göre tazminat hakkı saklıdır [K1]. Şikâyet yoluna başvurabilmek için öncelikle başvuru yolunun tüketilmesi gerekir [K1].

- [K1] "Kişilik hakları ihlal edilenlerin, genel hükümlere göre tazminat hakkı saklıdır."

**qwen** (tam): Evet, ilgili kişi tazminat davası açma hakkına sahiptir. Ancak davanın kurumu aleyhine açılması için öncelikle mahkeme kararının kesinleşmesi gerekir. Kurum ödemeyi yaptıktan sonra bu meblağı kusurlu bulunan kişilerden talep eder.

- [K1] "Kişilik hakları ihlal edilenlerin, genel hükümlere göre tazminat hakkı saklıdır."
- [K3] "Yargılama sonucunda Kurum aleyhine karar verilmesi ve kararın kesinleşmesi nedeniyle Kurumun ödeme yapması hâlinde, Kurum bu meblağı, ilgililerinden talep eder."

## G057 - Kurul Öngörülen Süre İçinde İlgili Kişiye Cevap Vermezse Ne Olur?

Expected: **full**, answer among the passages: True

K1. Kişisel Verilerin Korunması Kanunu, Madde 14 - Kurula şikâyet
K2. Kişisel Verilerin Korunması Kanunu, Madde 15 - Şikâyet üzerine veya resen incelemenin usul ve esasları
K3. Bankacılık Kanunu, Madde 96 - Bilgi ve belge isteme
K4. Bankacılık Kanunu, Madde 87 - Kurulun çalışma esasları
K5. Bankacılık Kanunu, Madde 85 - Başkan ve üyelerin görev süreleri

**gemini-lite** (tam): Kurul, şikayet tarihinden itibaren altmış gün içinde cevap vermezse talep reddedilmiş sayılır [K2].

- [K2] "Şikâyet tarihinden itibaren altmış gün içinde cevap verilmezse talep reddedilmiş sayılır."

**qwen** (tam): Kurum öngörülen sürede cevap vermezse, ilgili kişi Kurula şikayet edebilir. Şikayetin ardından Kurul da en geç altmış gün içinde cevabı verir; bu süre aşılırsa talep reddedilmiş sayılır [K1][K2].

- [K1] "Başvurunun reddedilmesi, verilen cevabın yetersiz bulunması veya süresinde başvuruya cevap verilmemesi hâllerinde; ilgili kişi, veri sorumlusunun cevabını öğrendiği tarihten itibaren otuz ve her hâlde başvuru tarihinden itibaren altmış gün içinde Kurula şikâyette bulunabilir."
- [K2] "Şikâyet üzerine Kurul, talebi inceleyerek ilgililere bir cevap verir. Şikâyet tarihinden itibaren altmış gün içinde cevap verilmezse talep reddedilmiş sayılır."

## G058 - Türev ürünlere (Forward, Swap, Futures, Opsiyon vb.) ve foreks işlemlere ilişkin banka ile yaşadığım uyuşmazlıkların çözümü BDDK'nın yetkisinde midir?

Expected: **partial**, answer among the passages: False

K1. Bankacılık Kanunu, Madde 4 - Faaliyet konuları
K2. Banka Kartları ve Kredi Kartları Kanunu, Madde 44 - Yetkili mahkeme ve merciler
K3. Bankacılık Kanunu, Madde 54 - Kredi sınırları
K4. Bankacılık Kanunu, Madde 93 - Kurumun görev ve yetkileri
K5. Tüketicinin Korunması Hakkında Kanun, Madde 66 - Kuruluşu ve görev alanı

**gemini-lite** (yok): Kaynaklarda türev ürünler ve foreks işlemlerle ilgili yaşanan uyuşmazlıkların çözümünün BDDK'nın yetkisinde olup olmadığına dair bir bilgi bulunmamaktadır.


**qwen** (yok): Evet, BDDK'nın yetkisinde değildir. Türev ürünler ve foreks işlemleri Bankacılık Kanunu'na göre bankaların faaliyet alanıdır [K1]. Ancak uyuşmazlık çözümü için BDDK'nın doğrudan yetkisi yoktur; bu konular ilgili kanunlara ve mahkemelere yönlendirilir [K4].

- [K1] "i) Ekonomik ve finansal göstergelere, sermaye piyasası araçlarına, mala, kıymetli madenlere ve dövize dayalı; vadeli işlem sözleşmelerinin, opsiyon sözleşmelerinin, birden fazla türev aracı içeren basit veya karmaşık yapıdaki finansal araçların alımı, satımı ve aracılık işlemleri."
- [K4] "Kurum, bankacılık hizmetleri ve işlemleri ile 23/2/2006 tarihli ve 5464 sayılı Banka Kartları ve Kredi Kartları Kanunu kapsamında yer alan banka kartı ve kredi kartlarının, 29/4/1959 tarihli ve 7258 sayılı Futbol ve Diğer Spor Müsabakalarında Bahis ve Şans Oyunları Düzenlenmesi Hakkında Kanunun 5 inci maddesinde yazılı suçların işlenmesinde kullanılmasını önlemekle yükümlü ve yetkilidir."

## G060 - Banka döviz ve altın alım/satım fiyatlarını neye göre belirliyor?

Expected: **none**, answer among the passages: False

K1. Bankacılık Kanunu, Madde 76/A - Finansal piyasalarda manipülasyon ve yanıltıcı işlemler
K2. Bankacılık Kanunu, Madde 4 - Faaliyet konuları
K3. Banka Kartları ve Kredi Kartları Hakkında Yönetmelik, Madde 20 - Faiz hesaplaması
K4. Bankacılık Kanunu, Madde 57 - Gayrimenkul ve emtia üzerine işlemler
K5. Bankacılık Kanunu, Madde 144 - Faiz oranları ile diğer menfaatler

**gemini-lite** (yok): Bankaların döviz ve altın alım/satım fiyatlarının neye göre belirlendiğine dair kaynaklarda doğrudan bir bilgi bulunmamaktadır.


**qwen** (yok): Bankacılık Kanunu'nda banka döviz ve altın alım-satım fiyatlarının nasıl belirlendiği açıkça belirtilmemiştir. Mevzuatta bu konudaki usul ve esasların Kurul tarafından belirleneceği genel bir ifade bulunmakla birlikte, fiyat belirleme mekanizması detayları kaynaklarda yer almamaktadır.


## G062 - Kefil olmak istediğimde neden eşimin rızası / imzası talep ediliyor?

Expected: **none**, answer among the passages: False

K1. Banka Kartları ve Kredi Kartları Kanunu, Madde 24 - Sözleşme şartları
K2. Banka Kartları ve Kredi Kartları Hakkında Yönetmelik, Madde 17 - Sözleşme şartları
K3. Kişisel Verilerin Korunması Kanunu, Madde 5 - Kişisel verilerin işlenme şartları
K4. Kişisel Verilerin Korunması Kanunu, Madde 6 - Özel nitelikli kişisel verilerin işlenme şartları
K5. Kişisel Verilerin Korunması Kanunu, Madde 8 - Kişisel verilerin aktarılması

**gemini-lite** (yok): Kaynaklarda kefalet için eşin rızası veya imzası talep edileceğine dair bir bilgi bulunmamaktadır.


**qwen** (kismi): Kefil olmak için eşinizin rızası veya imzası talep edilmiyor. Kanunlara göre sadece kefilin kendi yazılı onayı yeterlidir [K2]. Ancak, kredi kartının kullanım limitinin artırılması gibi kefil sorumluluğunu artıran değişiklikler için de ayrıca kefilin yazılı onayı şarttır [K2].

- [K2] "Kefaletin 22/4/1926 tarihli ve 818 sayılı Borçlar Kanununun adi kefalet hükümlerine tabi olduğu ve önce asıl borçluya başvurulup tüm tahsil yolları denenmeden kefilden borcun ifasının istenemeyeceği,"
- [K2] "Mevcut sözleşme hükümlerinde kefilin sorumluluğunu artıracak değişikliklerin ve kart limitindeki artışın kefil açısından geçerli olabilmesinin kefilin yazılı onayına bağlı olduğu."

## G063 - Mevcut kredimin geri ödemesinde zorluk çekiyorum, yeniden yapılandırma imkanım olabilir mi?

Expected: **none**, answer among the passages: False

K1. Bankacılık Kanunu, Geçici Madde 32
K2. Banka Kartları ve Kredi Kartları Kanunu, Geçici Madde 5
K3. Bankacılık Kanunu, Madde 53 - Karşılıklar, teminatlar ve kayıttan düşme
K4. Banka Kartları ve Kredi Kartları Kanunu, Geçici Madde 4
K5. Bankacılık Kanunu, Madde 160 - Zimmet

**gemini-lite** (tam): Kredilerinizi geri ödemede zorluk çekiyorsanız, bankalar ve diğer finansal kuruluşlar ile olan borçlarınız finansal yeniden yapılandırmaya tabi tutulabilir. Bu imkândan yararlanabilmeniz için mali durumunuzun tespit edilmesi ve yeniden yapılandırma sonucunda borçlarınızı geri ödeme kabiliyeti kazanacağınıza kanaat getirilmesi şarttır [K1]. Geri ödeme kabiliyeti kazanamayacağı anlaşılan borçlular bu kapsama alınamaz [K1].

- [K1] "Türkiye’de faaliyette bulunan bankalar, finansal kiralama şirketleri, faktoringşirketleri ve finansman şirketleri ile bu maddede tanımlanan diğer finansal kuruluşlarla kredi ilişkisinde bulunan ve Kurum tarafından çıkarılan yönetmeliğe göre hazırlanan Çerçeve Anlaşmalarda belirlenen borçlular, bu kuruluşlar tarafından kullandırılmış olan kredilere ilişkin olarak alınacak tedbirlerle, geri ödeme yükümlülüklerini yerine getirebilmelerine ve istihdama katkıda bulunmaya devam etmelerine imkân verilmesini sağlamak amacıyla, dahiloldukları risk grubundaki diğer borçlularla bir bütün olarak veya kısmen yeniden yapılandırmaya tabi tutulabilir."
- [K1] "Finansal yeniden yapılandırma kapsamına alınacak borçluların mali durumlarının tespit edilmesi ve bu kapsamda borçlarının yeniden yapılandırılması sonucunda borçlarını geri ödeme kabiliyeti kazanacağına kanaat getirilmesi şarttır."

**qwen** (kismi): Kredi yeniden yapılandırma imkanınız, borçlunun geri ödeme kabiliyeti kazanacağına kanaat getirilmesi şartıyla mümkündür. Mali durum tespiti bağımsız denetim kuruluşu veya alacaklı tarafından yapılabilir. Kredilerin vadesinin uzatılması, faizlerin indirilmesi, teminatların azaltılması veya varlıkların devri gibi tedbirler alınabilir.

- [K1] "Finansal yeniden yapılandırma kapsamına alınacak borçluların mali durumlarının tespit edilmesi ve bu kapsamda borçlarının yeniden yapılandırılması sonucunda borçlarını geri ödeme kabiliyeti kazanacağına kanaat getirilmesi şarttır."
- [K1] "Finansal kiralama sözleşmelerine konu mallar için 2004 sayılı İcra ve İflas Kanununun 307 nci maddesi hükümleri kıyasen uygulanır."

## G064 - Hesap hareketlerimde gördüğüm Yılsonu Reeskont Kesintisi nedir?

Expected: **none**, answer among the passages: False

K1. Bankacılık Kanunu, Madde 156 - İşlemlerin kayıt dışı bırakılması ve gerçeğe aykırı muhasebeleştirme
K2. Finansal Tüketicilerden Alınacak Ücretlere İlişkin Usûl ve Esaslar Hakkında Tebliğ (2020/7), Madde 11 - Banka ve kredi kartı ücretleri
K3. Bankacılık Kanunu, Madde 101 - Kurumun bütçesi, hesap ve harcamaların denetimi
K4. Banka Kartları ve Kredi Kartları Kanunu, Madde 11 - Şikâyet ve itirazlar
K5. Banka Kartları ve Kredi Kartları Kanunu, Madde 26 - Faiz hesaplaması

**gemini-lite** (yok): Kaynaklarda hesap hareketlerinizde gördüğünüz yılsonu reeskont kesintisi hakkında herhangi bir bilgi bulunmamaktadır.


**qwen** (yok): Verilen kaynaklarda 'Yılsonu Reeskont Kesintisi' hakkında bilgi bulunmamaktadır. Hesap özetleri ve faiz hesaplamaları ile ilgili genel kurallar açıklanmıştır ancak reeskont kesintisi konusuna değinilmez [K4].


## G065 - Bankada çalışan bir tanıdığım hesabımda ne kadar para olduğunu başkasına söyleyebilir mi?

Expected: **full**, answer among the passages: True

K1. Banka Kartları ve Kredi Kartları Kanunu, Madde 31 - Sırların saklanması
K2. Banka Kartları ve Kredi Kartları Kanunu, Madde 23 - Bilgilerin saklanması
K3. Bankacılık Kanunu, Madde 159 - Sırların açıklanması
K4. Bankacılık Kanunu, Madde 73 - Sırların saklanması
K5. Banka Kartları ve Kredi Kartları Hakkında Yönetmelik, Madde 25 - Üye işyerleri

**gemini-lite** (tam): Bankada çalışanlar, görevleri dolayısıyla öğrendikleri müşteri sırlarını kanunen açıkça yetkili kılınan mercilerden başkasına açıklayamazlar [K4].

- [K4] "Sıfat ve görevleri dolayısıyla bankalara veya müşterilerine ait sırları öğrenenler, söz konusu sırları bu konuda kanunen açıkça yetkili kılınan mercilerden başkasına açıklayamazlar."

**qwen** (tam): Evet, bankada çalışan tanıdığınız hesabındaki parayı başkasına söyleyebilir. Çünkü bu bilgi sizin için bir sır değildir ve kanunen yetkili mercilerden (örneğin banka yönetimi veya ilgili denetim kurumu) gelen bilgi hariç olmak üzere, sırların ifşası yasaktır [K4]. Ancak bu bilgiyi kendiniz veya başkaları için yarar sağlamak amacıyla açıklamış olursanız cezalar artırılır ve görevinizden yasaklanabilirsiniz [K3].

- [K4] "Sıfat ve görevleri dolayısıyla bankalara veya müşterilerine ait sırları öğrenenler, söz konusu sırları bu konuda kanunen açıkça yetkili kılınan mercilerden başkasına açıklamazlar."
- [K3] "Banka ve müşterilere ait sırları açıklayan üçüncü kişiler hakkında da aynı cezalar uygulanır."
- WARNING, quote not in the article: "Sıfat ve görevleri dolayısıyla bankalara veya müşterilerine ait sırları öğrenenler, söz konusu sırları bu konuda kanunen açıkça yetkili kılınan mercilerden başkasına açıklamazlar."

## G066 - Hiç istemediğim halde banka bana kredi kartı yollayabilir mi?

Expected: **full**, answer among the passages: True

K1. Banka Kartları ve Kredi Kartları Kanunu, Madde 8 - Kart çıkarma ve buna ilişkin yükümlülükler
K2. Banka Kartları ve Kredi Kartları Kanunu, Geçici Madde 5
K3. Banka Kartları ve Kredi Kartları Hakkında Yönetmelik, Madde 23 - Kartın haksız kullanımı ve sigortalanması
K4. Banka Kartları ve Kredi Kartları Hakkında Yönetmelik, Madde 21 - Kart çıkarma ve buna ilişkin yükümlülükler
K5. Banka Kartları ve Kredi Kartları Kanunu, Madde 17 - Kartın kontrol ve kabulü

**gemini-lite** (tam): Banka, siz talepte bulunmadıysanız veya sözleşme imzalamadıysanız adınıza hiçbir şekilde kredi kartı veremez ve kartı adresinize gönderemez [K1, K4].

- [K1] "Kart çıkaran kuruluşlar, talepte bulunmayan veya sözleşme imzalamayan kişiler adına hiçbir şekil ve surette kart veremezler."
- [K4] "Kart çıkaran kuruluşlar, talepte bulunmayan veya kendisiyle sözleşme ilişkisi kurulmayan kişiler adına hiçbir şekil ve surette kart veremez, basılı kartı hamilin adresine göndermek veya fiziki varlığı bulunmayan kart numarasını bildirmek de dahil olmak üzere herhangi bir yöntemle teslim edemezler."

**qwen** (tam): Hayır, istemediğiniz halde kredi kartı alamazsınız. Kurallar gereği talepte bulunmayan veya sözleşme imzalamayan kişiler adına hiçbir şekil ve surette kart verilemez [K1]. Ayrıca kartın adresinize gönderilmesi veya başka bir yöntemle teslim edilmesi de yasaktır [K4].

- [K1] "Kart çıkaran kuruluşlar, talepte bulunmayan veya sözleşme imzalamayan kişiler adına hiçbir şekil ve surette kart veremezler."
- [K4] "Kart çıkaran kuruluşlar, talepte bulunmayan veya kendisiyle sözleşme ilişkisi kurulmayan kişiler adına hiçbir şekil ve surette kart veremez, basılı kartı hamilin adresine göndermek veya fiziki varlığı bulunmayan kart numarasını bildirmek de dahil olmak üzere herhangi bir yöntemle teslim edemezler."

## G068 - Ekstremde tanımadığım bir harcama var, ne zamana kadar karşı çıkabilirim?

Expected: **full**, answer among the passages: False

K1. Banka Kartları ve Kredi Kartları Kanunu, Madde 36 - Sahte belge düzenlenmesi
K2. Tüketicinin Korunması Hakkında Kanun, Madde 16 - Zamanaşımı
K3. Tüketicinin Korunması Hakkında Kanun, Madde 12 - Zamanaşımı
K4. Bankacılık Kanunu, Madde 62 - Zamanaşımı
K5. Tüketicinin Korunması Hakkında Kanun, Madde 10 - İspat yükü

**gemini-lite** (tam): Ayıplı hizmetten sorumluluk, hizmetin ifası tarihinden itibaren iki yıllık zamanaşımına tabidir [K2]. Taraflar arasındaki sözleşmede veya kanunlarda daha uzun bir süre belirlenmemişse bu süre geçerlidir [K2]. Ancak ayıp, ağır kusur ya da hile ile gizlenmişse zamanaşımı hükümleri uygulanmaz [K2].

- [K2] "Kanunlarda veya taraflar arasındaki sözleşmede daha uzun bir süre belirlenmediği takdirde, ayıplı hizmetten sorumluluk, ayıp daha sonra ortaya çıkmış olsa bile, hizmetin ifası tarihinden itibaren iki yıllık zamanaşımına tabidir."
- [K2] "Ayıp, ağır kusur ya da hile ile gizlenmişse zamanaşımı hükümleri uygulanmaz."

**qwen** (kismi): Harcama belgesinin düzenlenmesi suç teşkil ettiği için bu işlemle ilgili olarak 2-5 yıl arasında hapis cezası uygulanır [K1]. Ancak mevcut kaynaklarda, böyle bir harcama belgesi ile ilgili olarak tüketicinin karşı çıkabilme süresi (zamanaşımı) belirtilmemiştir.

- [K1] "Gerçeğe aykırı olarak harcama belgesi, nakit ödeme belgesi ya da alacak belgesi düzenlemek veya bu belgelerde ne surette olursa olsun tahrifat yapmak suretiyle kendisine veya başkasına yarar sağlayanlar, iki yıldan beş yıla kadar hapis ve beşbin güne kadar adlî para cezası ile cezalandırılırlar."

## G069 - Kartımın en az ödenmesi gereken kısmını aylarca yatırmazsam kartıma ne olur?

Expected: **full**, answer among the passages: True

K1. Banka Kartları ve Kredi Kartları Kanunu, Madde 8 - Kart çıkarma ve buna ilişkin yükümlülükler
K2. Banka Kartları ve Kredi Kartları Hakkında Yönetmelik, Madde 22 - Kredi kartı limiti ve asgari tutar
K3. Banka Kartları ve Kredi Kartları Kanunu, Madde 3 - Tanımlar
K4. Banka Kartları ve Kredi Kartları Hakkında Yönetmelik, Madde 17 - Sözleşme şartları
K5. Banka Kartları ve Kredi Kartları Kanunu, Geçici Madde 4

**gemini-lite** (tam): Asgari tutarın son ödeme tarihini takip eden üç ay içinde ödenmemesi ve yapılacak bildirimi takip eden bir aylık süre içinde de ödenmemesi durumunda kredi kartınız iptal edilir ve borcun tamamı ödeninceye kadar yeni kredi kartı verilmez [K1]. Ayrıca bir takvim yılı içinde asgari ödeme tutarının toplam üç kez ödenmemesi kartınızı nakit kullanımına, üst üste üç kez ödenmemesi ise nakit kullanımı ile mal ve hizmet alımına kapatır [K2]. Borcun tamamı ödenene kadar bu kartların limitleri artırılamaz ve kartlar kapalı tutulur [K2].

- [K1] "Asgarî tutarın son ödeme tarihini takip eden üç ay içinde ödenmemesi durumunda kart çıkaran kuruluşça kart hamiline yapılacak bildirimden itibaren bir aylık süre içerisinde bu tutarın ödenmemesi ya da banka kartı ile kredi kartı kullanımından dolayı adli cezaların uygulanması halinde, ilgili kart çıkaran kuruluşça kart hamiline verilen kredi kartları iptal edilir ve borcun tamamı ödeninceye kadar yeni kredi kartı düzenlenemez."
- [K2] "Bir takvim yılı içinde asgari ödeme tutarı; toplam üç kez ödenmeyen kredi kartları nakit kullanımına, üst üste üç kez ödenmeyen kredi kartları nakit kullanımı ile mal ve hizmet alımına kapatılır. Söz konusu kredi kartlarının limitleri dönem borcunun tamamının ödenmesine kadar arttırılamaz ve bu tür kartlar nakit kullanımına veya kullanıma kapalı tutulur."

**qwen** (tam): Asgari tutarın son ödeme tarihini takip eden üç ay içinde ödenmemesi durumunda kart iptal edilir ve borcun ödeneceği kadar yeni kart düzenlenemez [K1]. Ayrıca bir yıl içinde toplam üç kez veya üst üste üç kez ödenmezse kart nakit kullanımına kapatılır ve limit artırılmaz [K2].

- [K1] "Asgarî tutarın son ödeme tarihini takip eden üç ay içinde ödenmemesi durumunda kart çıkaran kuruluşça kart hamiline yapılacak bildirimden itibaren bir aylık süre içerisinde bu tutarın ödenmemesi ya da banka kartı ile kredi kartı kullanımından dolayı adli cezaların uygulanması halinde, ilgili kart çıkaran kuruluşça kart hamiline verilen kredi kartları iptal edilir ve borcun tamamı ödeninceye kadar yeni kredi kartı düzenlenemez."
- [K2] "(6) Bir takvim yılı içinde asgari ödeme tutarı; toplam üç kez ödenmeyen kredi kartları nakit kullanımına, üst üste üç kez ödenmeyen kredi kartları nakit kullanımı ile mal ve hizmet alımına kapatır."
- WARNING, quote not in the article: "(6) Bir takvim yılı içinde asgari ödeme tutarı; toplam üç kez ödenmeyen kredi kartları nakit kullanımına, üst üste üç kez ödenmeyen kredi kartları nakit kullanımı ile mal ve hizmet alımına kapatır."

## G071 - Banka kartımın faizini yükseltirse bana önceden söylemesi gerekir mi?

Expected: **full**, answer among the passages: True

K1. Banka Kartları ve Kredi Kartları Kanunu, Madde 25 - Sözleşme değişiklikleri
K2. Banka Kartları ve Kredi Kartları Hakkında Yönetmelik, Madde 17 - Sözleşme şartları
K3. Banka Kartları ve Kredi Kartları Hakkında Yönetmelik, Madde 18 - Sözleşme değişiklikleri
K4. Tüketicinin Korunması Hakkında Kanun, Madde 26 - Sözleşmede değişiklik yapılması
K5. Banka Kartları ve Kredi Kartları Kanunu, Madde 26 - Faiz hesaplaması

**gemini-lite** (tam): Banka, faiz oranının artırılması durumunda bu değişikliği otuz gün önceden bildirmek zorundadır. Kart hamili, faiz artırımına ilişkin bildirim tarihinden itibaren en geç altmış gün içinde tüm borcunu ödeyip kredi kartını kullanmaya son verdiği takdirde faiz artışından etkilenmez.

- [K1] "Faiz oranının artırılması durumunda ise bu değişikliğin hüküm ifade edebilmesi için otuz gün önceden kart hamiline bildirilmesi zorunludur."

**qwen** (tam): Evet, banka kartınızın faiz oranını artırması durumunda size önceden bildirim yapması gerekir. Faiz artışının hüküm ifade edebilmesi için en az otuz gün önce kart hamiline bildirilmesi zorunludur [K1]. Bildirim tarihinden itibaren en geç altmış gün içinde tüm borcunu ödeyip kredi kartını kullanmaya son vermeniz halinde faiz artışından etkilenmezsiniz [K1].


## G075 - Ev kredimi zamanından önce bitirirsem banka benden ceza alır mı?

Expected: **full**, answer among the passages: True

K1. Banka Kartları ve Kredi Kartları Kanunu, Madde 26 - Faiz hesaplaması
K2. Bankacılık Kanunu, Madde 160 - Zimmet
K3. Tüketicinin Korunması Hakkında Kanun, Madde 37 - Erken ödeme
K4. Bankacılık Kanunu, Madde 152 - Düzeltici, iyileştirici ve kısıtlayıcı önlemleri almamak
K5. Banka Kartları ve Kredi Kartları Kanunu, Geçici Madde 4

**gemini-lite** (tam): Faiz oranının sabit olması ve sözleşmede yer verilmesi şartıyla banka sizden erken ödeme tazminatı alabilir [K3]. Bu tazminat, kalan vadesi otuz altı ayı aşmayan kredilerde erken ödenen tutarın yüzde birini, kalan vadesi otuz altı ayı aşan kredilerde ise yüzde ikisini geçemez [K3]. Faiz oranlarının değişken olarak belirlenmesi hâlinde ise tüketiciden erken ödeme tazminatı talep edilemez [K3].

- [K3] "Faiz oranının sabit olarak belirlenmesi hâlinde, sözleşmede yer verilmek suretiyle, bir ya da birden fazla ödemenin vadesinden önce yapılması durumunda, konut finansmanı kuruluşu tarafından tüketiciden erken ödeme tazminatı talep edilebilir."
- [K3] "Erken ödeme tazminatı gerekli faiz indirimi yapılarak hesaplanan ve tüketici tarafından konut finansmanı kuruluşuna erken ödenen tutarın kalan vadesi otuz altı ayı aşmayan kredilerde yüzde birini, kalan vadesi otuz altı ayı aşan kredilerde ise yüzde ikisini geçemez."
- [K3] "Oranların değişken olarak belirlenmesi hâlinde tüketiciden erken ödeme tazminatı talep edilemez."

**qwen** (kismi): Evet, ev krediniz zamanından önce bitirirsen banka size ceza alabilir. Faiz oranı sabitse sözleşmede yazılıysa erken ödeme tazminatı talep edilebilir ancak bu tutar faiz indiriminden sonra hesaplanır ve kredi vadesi 36 ayı aşmayanlarda %1, aşanlarda %2'yi geçemez. Faiz oranı değişkense tazminat talep edilemez.

- [K3] "(1) Tüketici, vadesi gelmemiş bir veya birden çok taksit ödemesinde bulunabileceği gibi, konut finansmanı borcunun tamamını erken ödeyebilir. Bu hâllerde, konut finansmanı kuruluşu, erken ödenen miktara göre gerekli tüm faiz ve diğer maliyet unsurlarına ilişkin indirim yapmakla yükümlüdür."
- [K3] "(2) Faiz oranının sabit olarak belirlenmesi hâlinde, sözleşmede yer verilmek suretiyle, bir ya da birden fazla ödemenin vadesinden önce yapılması durumunda, konut finansmanı kuruluşu tarafından tüketiciden erken ödeme tazminatı talep edilebilir."

## G076 - İmzaladığım kredi kağıtlarının bir kopyasını bankadan alabilir miyim?

Expected: **full**, answer among the passages: True

K1. Bankacılık Kanunu, Madde 76 - Müşteri hakları
K2. Bankacılık Kanunu, Madde 42 - Belgelerin saklanması
K3. Banka Kartları ve Kredi Kartları Kanunu, Madde 23 - Bilgilerin saklanması
K4. Banka Kartları ve Kredi Kartları Hakkında Yönetmelik, Madde 25 - Üye işyerleri
K5. Banka Kartları ve Kredi Kartları Hakkında Yönetmelik, Madde 17 - Sözleşme şartları

**gemini-lite** (tam): Bankalar, kredi sözleşmelerinin onaylı bir örneğini müşterilerine vermek zorundadır [K1]. Ayrıca talebiniz halinde müşteri ile yapılan diğer işlemlere ilişkin her türlü belgenin bir örneği de sizlere verilir [K1].

- [K1] "Bankalar, kredi sözleşmelerinin onaylı bir örneğini müşterilerine vermek zorundadır."

**qwen** (tam): Evet, kredi sözleşmeniz için onaylı bir örnek alabilirsiniz. Ayrıca kredi sözleşmesi dışında yapılan diğer işlemlere ilişkin belgelerin örnekleri de size verilir. Bankalar bu tür belgeleri müşterilerine vermek zorundadır [K1].

- [K1] "Talepleri hâlinde müşteri ile yapılan diğer işlemlere ilişkin her türlü belgenin bir örneği de müşterilere verilir."

## G077 - Bankanın sistemi hacklenir de bilgilerim sızarsa bana haber vermek zorundalar mı?

Expected: **full**, answer among the passages: False

K1. Banka Kartları ve Kredi Kartları Kanunu, Madde 16 - Bildirim zorunluluğu
K2. Bankacılık Kanunu, Madde 95 - Yerinde denetim ve gözetim
K3. Bankacılık Kanunu, Madde 73 - Sırların saklanması
K4. Bankacılık Kanunu, Madde 76 - Müşteri hakları
K5. Banka Kartları ve Kredi Kartları Hakkında Yönetmelik, Madde 23 - Kartın haksız kullanımı ve sigortalanması

**gemini-lite** (yok): Kaynaklarda bankanın sistemi hacklendiğinde veya bilgiler sızdığında müşteriye haber verilmesi gerektiğine dair bir bilgi bulunmamaktadır.


**qwen** (tam): Evet, banka sistemi hacklenirse bilgileriniz sızarsa size haber vermek zorundadırlar. Bankalar, müşteri sırrı niteliğindeki bilgileri müşteriden gelen bir talep veya talimat olmaksızın üçüncü kişilere paylaşılamaz ve aktarılamazlar. Ancak ekonomik güvenliğe ilişkin değerlendirme neticesinde bu verilerin paylaşılması yasaklanabilir.

- [K3] "Diğer kanunların emredici hükümleri saklı kalmak kaydıyla, müşteri sırrı niteliğindeki bilgiler, bu maddede belirtilen sır saklama yükümlülüğünden istisna tutulan hâller haricinde, 24/3/2016 tarihli ve 6698 sayılı Kişisel Verilerin Korunması Kanunu uyarınca müşterinin açık rızası alınsa dahi, müşteriden gelen bir talep ya da talimat olmaksızın yurt içindeki ve yurt dışındaki üçüncü kişilerle paylaşılamaz ve bunlara aktarılamaz."
- [K3] "Kurum ekonomik güvenliğe ilişkin yapacağı değerlendirme neticesinde, müşteri sırrı ya da banka sırrı niteliğinde olan her türlü verinin, yurt dışındaki üçüncü kişilerle paylaşılmasını ya da bunlara aktarılmasını yasaklamaya, ayrıca bankaların faaliyetlerini yürütmede kullandıkları bilgi sistemleri ve bunların yedeklerinin yurt içinde bulundurulması hususunda karar almaya yetkilidir."
- WARNING, quote not in the article: "Kurum ekonomik güvenliğe ilişkin yapacağı değerlendirme neticesinde, müşteri sırrı ya da banka sırrı niteliğinde olan her türlü verinin, yurt dışındaki üçüncü kişilerle paylaşılmasını ya da bunlara aktarılmasını yasaklamaya, ayrıca bankaların faaliyetlerini yürütmede kullandıkları bilgi sistemleri ve bunların yedeklerinin yurt içinde bulundurulması hususunda karar almaya yetkilidir."
