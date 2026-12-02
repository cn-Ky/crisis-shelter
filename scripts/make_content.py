"""content/guides.json dosyasını üretir. Rehberleri burada düzenleyin."""
import json, pathlib

SOURCES = {
 "cdc-water": ["CDC: How to Make Water Safe in an Emergency", "https://cdc.gov/water-emergency/about"],
 "cdc-store": ["CDC: Emergency Water Supply", "https://cdc.gov/water-emergency/about/how-to-create-and-store-an-emergency-water-supply.html"],
 "epa": ["EPA: Emergency Disinfection of Drinking Water", "https://www.epa.gov/ground-water-and-drinking-water/emergency-disinfection-drinking-water"],
 "sodis": ["Wikipedia: Solar water disinfection", "https://en.wikipedia.org/wiki/Solar_water_disinfection"],
 "rc-cpr": ["American Red Cross: CPR Steps", "https://www.redcross.org/take-a-class/cpr/performing-cpr/cpr-steps"],
 "rc-child": ["American Red Cross: Child & Baby CPR", "https://www.redcross.org/take-a-class/cpr/performing-cpr/child-baby-cpr"],
 "aha25": ["AHA 2025 güncellemeleri (Family & Friends CPR)", "https://www.heart.org/en/-/media/CPR-Files/Courses-and-Kits/CPR-First-Aid-Anywhere/KJ2004-2025-GL-Update-Family-_-Friends_260407_FINAL.pdf"],
 "aha-fa": ["AHA/Kızılhaç 2024 İlk Yardım Kılavuzu özeti", "https://cpr.heart.org/-/media/CPR2-Files/Tools-and-Resources/Training-Updates/2024-Training-Updates/2024Guidelines_on_FA_241106_FINAL.pdf"],
 "nhs-burn": ["NHS: Burns and scalds", "https://www.nhs.uk/conditions/burns-and-scalds/treatment/"],
 "nhs-stroke": ["NHS: Stroke symptoms", "https://www.nhs.uk/conditions/stroke/symptoms"],
 "ors": ["Rehydration Project: Homemade ORS", "https://rehydrate.org/solutions/homemade.htm"],
 "cdc-power": ["CDC: Power outage safety", "https://www.cdc.gov/natural-disasters/response/what-to-do-protect-yourself-during-a-power-outage.html"],
 "cdc-quake": ["CDC: Stay safe during an earthquake", "https://cdc.gov/earthquakes/safety/stay-safe-during-an-earthquake.html"],
}

G = []
def guide(id, cat, title, summary, sections, sources=(), warnings=(), level="kaynakli"):
    G.append(dict(id=id, category=cat, title=title, summary=summary,
        sections=[dict(heading=h, steps=s) for h, s in sections],
        sources=list(sources), warnings=list(warnings), level=level))

# ---------- İLK YARDIM ----------
guide("cpr-yetiskin","İlk yardım","Yetişkinde temel yaşam desteği (CPR)","Tepki vermiyor ve normal nefes almıyorsa (ya da yalnızca iç çeker gibi soluyorsa).",[
 ("Adımlar",["Ortamın güvenli olduğundan emin ol.","Omzuna vurup seslen. Nefesine en fazla 10 saniye bak.","112'yi ara veya birine arat. Varsa otomatik defibrilatör (OED) istet.","Kişiyi sert, düz zemine sırtüstü yatır.","İki elini göğsün ortasına koy, dirseklerin düz olsun. En az 5 cm derinliğe, dakikada 100-120 hızla bas. Her basıdan sonra göğüs tamamen yükselsin.","30 basıdan sonra başı geriye, çeneyi yukarı al, burnu kapat ve her biri yaklaşık 1 saniye süren 2 nefes ver. Yalnızca göğüs yükselecek kadar üfle.","30 bası + 2 nefes döngüsünü sürdür. OED gelince hemen kullan ve sesli talimatlarını izle. Basılara 10 saniyeden uzun ara verme."]),
],["rc-cpr","aha25"],["Uygulamalı ilk yardım eğitiminin yerini tutmaz."])

guide("cpr-cocuk","İlk yardım","Çocuk ve bebekte CPR","Tepki yok ve nefes yok (veya yalnızca iç çekme).",[
 ("Ortak",["Tepkiye en fazla 10 saniye bak: çocukta omzuna, bebekte ayak tabanına dokunup seslen.","112'yi arat ve OED istet.","30 bası + 2 nefes. Hız dakikada 100-120. Her nefes yaklaşık 1 saniye, göğüs yükselmeli."]),
 ("Çocuk",["Göğsün ortasına iki el (küçük çocukta tek el), yaklaşık 5 cm derinlik.","Başı nötr konumun biraz gerisine al."]),
 ("Bebek",["Göğsün ortasında, meme çizgisinin hemen altında yan yana iki başparmak; diğer parmaklar göğsü sarar. Yaklaşık 4 cm derinlik.","Göğsü saramıyorsan veya derinliğe ulaşamıyorsan tek elin topuğunu kullan. İki parmak tekniği artık önerilmiyor.","Başı nötr konumda tut.","Yalnızsan yaklaşık 2 dakika (5 döngü) CPR yap, sonra 112'yi ara."]),
],["rc-child","aha25"])

guide("tikanma","İlk yardım","Boğulma (soluk yolu tıkanması)","Ağır tıkanma: konuşamıyor, etkili öksüremiyor, nefes alamıyor.",[
 ("Yetişkin ve çocuk",["5 kez sırta (kürek kemikleri arasına) vur.","Ardından 5 kez karından bastırma (Heimlich) yap.","Cisim çıkana veya kişi tepkisizleşene kadar dönüşümlü sürdür."]),
 ("Bebek",["5 sırt vuruşu ve 5 GÖĞÜS basısı (tek elin topuğuyla) dönüşümlü. Bebekte karından bastırma yapma."]),
 ("Tepkisizleşirse",["112'yi ara ve CPR'a başla."]),
],["aha25"])

guide("kanama","İlk yardım","Şiddetli kanama","Hayatı tehdit eden dış kanamada ilk iş doğrudan bası.",[
 ("Bası",["112'yi ara.","Yaranın üzerine temiz bezle güçlü, kesintisiz, doğrudan bası uygula.","Kanama durduktan sonra basınçlı sargı yardımcı olabilir."]),
 ("Turnike (yalnızca kol/bacak, bası yetmiyorsa)",["Kanama durana kadar sık. Hazır ticari turnike tercih edilir.","Doğaçlama turnike en az 5 cm genişliğinde olmalı.","Genel uygulama: yaranın 5-7 cm üstüne, eklem üzerine gelmeyecek şekilde koy; saatini yaz; sağlık ekibi gelene kadar gevşetme."]),
],["aha-fa"],["Turnikenin yeri, saat notu ve gevşetmeme adımı yaygın eğitim bilgisidir; yukarıdaki kaynak özetinde yer almaz."])

guide("yanik","İlk yardım","Yanıklar","Önce soğut.",[
 ("Yap",["Mümkün olan en kısa sürede (3 saat içinde) serin akan suyla 20 dakika soğut. Akan su yoksa serin şişe suyu veya ıslak havlu kullan.","Yakındaki takı ve giysileri çıkar; yapışanı çekme.","Soğuduktan sonra streç filmle gevşekçe ört, uzvun etrafına dolama."]),
 ("Yapma",["Krem, yağ, tereyağı, diş macunu sürme.","Su toplayan kabarcıkları patlatma. Yapışan bant kullanma.","Çocuğu soğuturken tüm vücudunu üşütme."]),
 ("Acil yardım",["Yanık çok büyük veya derinse; yüz, genital bölge veya kalçadaysa; kimyasal ya da elektrik kaynaklıysa 112."]),
],["nhs-burn","aha-fa"])

guide("hipotermi","İlk yardım","Hipotermi (donma tehlikesi)","Vücut ısısı 35 °C altı acil durumdur.",[
 ("Yap",["Sıcak ortama al, ıslak giysileri çıkar, battaniyelerle yalıt.","Taşıyamıyorsan yerden yalıt, baş ve boynu ört, kuru yalıtımın dışına rüzgâr kesen naylon veya folyo sar.","Tepkisi azalmışsa 112."]),
 ("Yapma",["Kol ve bacakları ovma, masaj yapma, doğrudan ısı uygulama.","Orta-ağır hipotermide sıcak duş veya sıcak suya sokma."]),
],["aha-fa","cdc-power"])

guide("sicak-carpmasi","İlk yardım","Sıcak çarpması","Sıcakta bilinç değişikliği: kafa karışıklığı, tuhaf davranış, bayılma.",[
 ("Hemen",["112'yi ara. Serin yere al, fazla giysileri çıkar.","Mümkünse boyundan aşağısını serin veya soğuk suya daldır: 15 dakika ya da bilinç düzelene kadar. Başı su üstünde tut, yalnız bırakma.","Daldıramıyorsan soğuk duş, ıslak soğuk havlu, buz paketi veya ıslatıp yelpazeleme.","Yutabiliyorsa serin sıvı ver."]),
],["aha-fa"])

guide("nobet","İlk yardım","Nöbet","Kişiyi tutma, ağzına hiçbir şey koyma.",[
 ("Yap",["Yere indir, çevreyi boşalt, yan (derlenme) pozisyonuna getir, yanında kal.","Süreyi tut."]),
 ("Yapma",["Hareketlerini zorla durdurma. Ağzına nesne, yiyecek, sıvı veya ilaç verme."]),
 ("112 ara",["İlk nöbetse, 5 dakikayı geçerse, art arda tekrarlarsa, suda olduysa.","Yaralanma, solunum güçlüğü veya tıkanma varsa; 6 aydan küçük bebek veya gebeyse; 5-10 dakikada kendine gelmezse."]),
],["aha-fa"])

guide("kalp-inme","İlk yardım","Kalp krizi şüphesi ve inme","Zaman kritik: hemen 112.",[
 ("Göğüs ağrısı (yetişkin)",["112'yi ara, kişiyi dinlendir.","Bilinci açık yetişkin, aspirin alerjisi yoksa ve bir sağlık çalışanı yasaklamadıysa 162-325 mg aspirini çiğneyip yutabilir. En küçük şüphede verme, ekibi bekle."]),
 ("İnme: yüz, kol, konuşma",["Yüzün bir yanı sarkıyor mu?","İki kolunu kaldırıp tutabiliyor mu?","Konuşması bozuk ya da anlamsız mı?","Biri bile varsa hemen 112. Belirtiler geçse de yardım al. Başlangıç saatini not et. İnme şüphesinde aspirin verme."]),
],["aha-fa","nhs-stroke"],["İnmede aspirin vermeme ve saat notu genel ilk yardım bilgisidir."])

guide("alerji-yilan","İlk yardım","Ağır alerji, yılan ısırığı, kimyasal teması","",[
 ("Anafilaksi",["Adrenalin oto-enjektörü varsa hemen kullanılmalı (kişiye yardım et).","112'yi ara."]),
 ("Yılan ısırığı",["112'yi ara. Isırılan uzvu hareketsiz tut, kişiyi mümkün olduğunca az hareket ettir.","Yüzük ve sıkan eşyaları çıkar.","Kesme, emme, buz, elektrik, turnike veya basınçlı sargı UYGULAMA."]),
 ("Kimyasal",["Kirli giysi ve takıları çıkar. Deriyi akan suyla en az 15 dakika yıka.","Gözü 15 dakika musluk suyuyla yıka; diğer göze bulaştırma."]),
],["aha-fa"])

guide("ishal-ors","İlk yardım","İshal ve sıvı kaybı: evde ağızdan sıvı çözeltisi","Hazır ORS paketi varsa onu paket talimatıyla kullan.",[
 ("Tarif",["1 litre temiz (kaynatılıp soğutulmuş) suya 6 SİLME çay kaşığı şeker ve YARIM silme çay kaşığı tuz. (Kaşık ölçüsü yaklaşık 5 ml.)","Dikkatli ölç: fazla tuz tehlikelidir. Karışımı kaynatma. 24 saatten sonra yenisini hazırla."]),
 ("Ne kadar",["Her sulu dışkıdan sonra: 2 yaş altı 60-125 ml; 2 yaş ve üstü 125-250 ml.","Yetişkin: iyileşene kadar günde en az 3 litre sıvı.","Kusarsa 10 dakika bekle, küçük yudumlarla sürdür. Bebeği emzirmeyi sürdür."]),
 ("Tıbbi yardım",["Bebeklerde, ağır susuzlukta (uyku hali, içememe, idrar yapmama), kanlı dışkıda, süren kusmada gecikmeden sağlık kuruluşuna başvur.","İshal ağırlaşırsa veya 3 günü geçerse yardım al."]),
],["ors"],["Kaynak, WHO değil Rehydration Project'tir. Emzirme ve alarm belirtilerinin bir kısmı genel bilgidir. Böbrek veya kalp hastalarında sıvı miktarı için hekime danışın."])

# ---------- SU ----------
guide("su-aritma","Su","Suyu içilebilir yapmak","Kaynatma ilk tercih. Yakıt, zehirli kimyasal veya radyoaktif madde bulaşmış su kaynatmayla ya da dezenfeksiyonla GÜVENLİ OLMAZ.",[
 ("1. Ön hazırlık",["Bulanık suyu dinlendir veya temiz bez, kâğıt havlu ya da kahve filtresinden süz."]),
 ("2. Kaynatma",["Fokur fokur en az 1 dakika kaynat. Yüksekte 3 dakika. (CDC eşiği yaklaşık 2000 m; temkinli olmak için 1000 m üstünde 3 dakika uygula.)","Kapaklı temiz kapta soğut ve sakla."]),
 ("3. Çamaşır suyu (kaynatamıyorsan)",["Yalnızca kokusuz, katkısız, etiketinde sodyum hipoklorit oranı yazan ürün.","%5-9: litre başına 2 damla. %1: litre başına 10 damla.","Su bulanık, renkli veya çok soğuksa dozu iki katına çıkar.","Karıştır, en az 30 dakika bekle. Hafif klor kokusu yoksa dozu bir kez tekrarla ve 15 dakika daha bekle."]),
 ("Tentürdiyot %2",["Litreye 5 damla (bulanıksa 10), 30 dakika bekle.","Gebeler, tiroit hastaları ve iyot alerjisi olanlar kullanmasın. Kimse birkaç haftadan uzun süre iyotlu su içmesin."]),
 ("Filtre",["Taşınabilir filtreler virüsleri tutmaz; sonrasında dezenfekte et.","Bakteri için mutlak gözenek 0,3 mikron veya altı; parazit için 1 mikron veya altı.","Klor ve iyot Cryptosporidium'u öldürmez; klor dioksit doğru kullanılırsa öldürür."]),
],["cdc-water","epa"])

guide("sodis","Su","Güneşle dezenfeksiyon (SODIS)","Yakıt ve kimyasal yoksa. Kimyasalları ve ağır metalleri gidermez.",[
 ("Yöntem",["Renksiz, şeffaf, en fazla 2 litrelik PET veya cam şişe kullan (polikarbonat olmaz).","Su berrak olmalı: dolu şişenin arkasından gazete başlığı okunabilmeli.","Güneşli havada en az 6 saat; bulutlu havada (%50'den fazla bulut) en az 2 gün güneşte yatır.","Sürekli yağmurda kullanma; yağmur suyu topla ve ayrıca arıt.","Arıtılan suyu aynı kapalı şişede tut ve bekletmeden tüket."]),
],["sodis"])

guide("su-depolama","Su","Su depolama","Kişi başı günde en az 3,8 litre; en az 3 gün, mümkünse 2 hafta.",[
 ("Depola",["Gebe, hasta, evcil hayvan ve sıcak iklim için fazlasını ayır.","Gıdaya uygun, sıkı kapanan kap. Daha önce kimyasal konmuş kabı asla kullanma."]),
 ("Kabı temizle",["Sabunla yıka. 1 litre suya 1 çay kaşığı (yaklaşık 5 ml) %5-9 kokusuz çamaşır suyu karıştır.","Tüm iç yüzeye değecek şekilde çalkala, en az 30 saniye beklet, dök, havada kurut."]),
 ("Yenile",["Doldurduğun musluk suyunu 6 ayda bir değiştir; kabın üstüne tarih yaz. Hazır suda son kullanma tarihine uy."]),
],["cdc-store"])

# ---------- GIDA / ENERJİ ----------
guide("gida","Gıda","Elektrik kesintisinde gıda ve ilaç güvenliği","Kapıları kapalı tut.",[
 ("Süreler",["Buzdolabı: en fazla 4 saat.","Dolu derin dondurucu: yaklaşık 48 saat; yarı dolu: yaklaşık 24 saat."]),
 ("Karar",["4 saati aşan kesintide buzdolabındaki bozulabilir gıdaları at.","Dondurucudaki buz kristalli ve buzdolabı kadar soğuk gıda yeniden dondurulabilir veya pişirilebilir.","Tadarak kontrol etme."]),
 ("Soğukta saklanan ilaç",["Kesinti 1 gün veya daha uzunsa, etiket aksini söylemedikçe yenile.","Hayati ilaçsa yenisi gelene kadar kullan ve en kısa sürede değiştir. Planını önceden hekim veya eczacıyla yap."]),
],["cdc-power"])

guide("stok","Gıda","Uzun süreli gıda stoğu ve yabani gıda","",[
 ("Stok",["Pişirmeden yenebilen konserve, kuru meyve, kuruyemiş, bisküvi.","Az su ve yakıt isteyen: bulgur, mercimek, yulaf, makarna, pirinç.","Bebek maması, özel diyet gıdaları, evcil hayvan maması, elle açacak.","Evde yediğin şeyleri stokla; eskiden yeniye tüket (ilk giren ilk çıkar)."]),
 ("Yabani gıda",["Kesin tanımadığın hiçbir mantarı ve bitkiyi yeme. Bir uygulama veya fotoğrafla tanımlamaya güvenme.","Şişmiş, sızdıran veya paslı konserveyi tatmadan at."]),
],level="genel")

guide("karbonmonoksit","Enerji ve ısınma","Karbonmonoksit: sessiz tehlike","Gaz renksiz ve kokusuzdur.",[
 ("Kurallar",["Jeneratör ve benzinli motorları ev, bodrum, garaj gibi kapalı alanda ASLA çalıştırma; kapı pencere açık olsa bile.","Jeneratörü kapı, pencere ve havalandırmadan en az 6 metre uzakta tut.","Mangal, kamp ocağı ve kömürle içeride ısınma.","Pilli CO dedektörü bulundur."]),
 ("Belirtiler",["Baş ağrısı, baş dönmesi, halsizlik, bulantı, kusma, göğüs ağrısı, bilinç bulanıklığı.","Hemen temiz havaya çık, sonra 112'yi ara. Uyuyanlar belirti göstermeden ölebilir."]),
],["cdc-power"],["Mangal ve kamp ocağı uyarısı genel güvenlik bilgisidir."])

guide("enerji","Enerji ve ısınma","Enerji, aydınlatma, ısınma","",[
 ("Güç",["Önceliği sıraya koy: tıbbi cihaz, haberleşme, ışık, harita.","Dolu powerbank ve araç şarj kablosu bulundur. Güneş panelini kesintiden önce dene.","Telefonda uçak modu ve düşük güç modu; GPS'i yalnızca gerektiğinde aç.","Aracı kapalı garajda şarj için çalıştırma."]),
 ("Işık ve ısı",["Mum yerine el feneri veya kafa lambası.","Tek odada toplan, katman katman giyin, yerden yalıtım sağla.","Ateş yaktıysan başında biri olsun, söndürme suyu hazır dursun."]),
],level="genel")

# ---------- AFET ----------
guide("deprem","Afet","Deprem: sırasında ve sonrasında","Çök, kapan, tutun.",[
 ("İçerideysen",["Sağlam bir masanın altına çök, başını koru, tutun. İçeride kal; camlardan ve düşebilecek eşyalardan uzak dur. Kapı eşiğinde durma.","Yataktaysan kal, başını yastıkla koru.","Tekerlekli sandalyedeysen tekerlekleri kilitle, baş ve boynunu koru.","Asansör kullanma."]),
 ("Dışarıda / araçta / kıyıda",["Dışarıda: bina, direk, tel ve gaz hatlarından uzakta açık alanda alçal.","Araçta: köprü, üst geçit ve tellerden uzakta dur, el frenini çek, içeride kal.","Kıyıda güçlü sarsıntı 20 saniye veya daha uzun sürerse hemen YÜRÜYEREK yükseğe (30 m) veya 3 km içeriye git."]),
 ("Sonrası",["Artçılara hazır ol. Hasarlı binaya girme.","Gaz kokusu varsa kıvılcım çıkarma, güvenliyse vanayı kapat ve çık.","Mahsur kalırsan sert veya metal yüzeylere vurarak ses ver."]),
],["cdc-quake"],["'Sonrası' bölümündeki hasarlı bina ve gaz adımları genel bilgidir. AFAD sayfaları hazırlık sırasında açılamadı; afad.gov.tr yönergeleriyle karşılaştırın."])

guide("yangin-sel","Afet","Yangın, sel, kimyasal olay","",[
 ("Yangın",["Dumanın altında alçal. Kapıyı açmadan önce elinin tersiyle sıcaklığına bak. Asansör kullanma. Çıktıysan geri dönme."]),
 ("Sel",["Yükseğe çık. Sel suyunda yürüme veya araç sürme. Sel suyu değen gıdayı tüketme; elektrikten uzak dur."]),
 ("Kimyasal / radyolojik olay",["Resmî talimatı dinle. İçeri gir, kapı pencereyi ve havalandırmayı kapat, pilli radyoyu aç. Tahliye istenirse hemen uy."]),
],level="genel")

# ---------- İLETİŞİM / YÖN ----------
guide("iletisim","İletişim ve yön","İnternet ve şebeke yokken iletişim","",[
 ("Plan (şimdiden yap)",["Aileyle iki buluşma noktası belirle: evin yakını ve mahalle dışı.","Şehir dışından ortak bir irtibat kişisi seç. Numaraları kâğıda yaz.","'Şu saatlerde şu noktada ol' kuralı koy."]),
 ("Araçlar",["Pilli veya kurmalı FM/AM radyo.","Hat zayıfsa arama yerine kısa SMS dene; görüşmeyi kısa tut.","Telsiz kullanmadan önce yasal frekans ve cihaz kurallarını öğren. Amatör telsizcilik için eğitim ve belge gerekir.","Düdük: üçlü işaret yaygın yardım çağrısıdır."]),
],level="genel")

guide("yon","İletişim ve yön","GPS olmadan yön bulma","Uydu konumu internet istemez, ama alıcı (telefon veya USB GNSS) ve açık gökyüzü ister.",[
 ("GNSS",["Telefonların çoğunda GNSS alıcısı vardır; bilgisayarların çoğunda yoktur.","İnternetsiz ilk konum bulma birkaç dakika veya daha uzun sürebilir. Açık alanda, hareketsiz bekle.","GNSS sinyali kesilebilir veya yanıltılabilir; kâğıt harita ve pusula bulundur."]),
 ("Doğal yöntemler (kuzey yarımküre)",["Güneş kabaca doğuda doğar, öğlen güneyde, batıda batar; mevsime göre sapar.","Gölge çubuğu: gölge ucunu işaretle, 15-20 dakika sonra tekrar işaretle. İlk işaret yaklaşık batı, ikincisi doğudur.","Gece Kutup Yıldızı yaklaşık kuzeyi gösterir."]),
],level="genel")

guide("hijyen","Hijyen ve barınma","Hijyen, tuvalet, barınma","",[
 ("Hijyen",["Yemekten önce ve tuvaletten sonra elleri sabunla yıka.","İçme suyu kabına el veya kirli bardak daldırma."]),
 ("Tuvalet",["Şebeke yoksa kapaklı kovaya çift torba geçir; ağzını kapatıp yaşam alanından ayrı tut. Resmî toplama talimatını izle.","Atıkları su kaynaklarından uzak tut."]),
 ("Barınma",["Hasarlı yapıya girme. Dere yatağı, yamaç altı ve devrilebilecek ağaçlardan uzak yer seç.","Önce yerden yalıtım, sonra rüzgâr ve yağmur koruması."]),
],level="genel")

KIT = ["Su (kişi başı günde en az 3,8 L)","Bozulmayan gıda","El feneri ve yedek pil","Pilli radyo","İlk yardım çantası","Düzenli kullanılan ilaçlar ve reçete listesi","Düdük","Powerbank ve kablolar","Kimlik ve belge kopyaları (güvenli, su geçirmez)","Nakit para","Mevsime uygun giysi, battaniye","Hijyen malzemesi","Kâğıt harita ve pusula","Aile irtibat kartı","Elle açacak","CO dedektörü (evde)"]

out = pathlib.Path(__file__).resolve().parent.parent/"content"/"guides.json"
out.write_text(json.dumps(dict(checked="2026-11-30", sources=SOURCES, guides=G, kit=KIT), ensure_ascii=False, indent=1), encoding="utf-8")
print(len(G), "rehber")
