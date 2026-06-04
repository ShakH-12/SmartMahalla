from apps.mahalla.models import AholiVaBandlik, InfratuzulmaTaxlili

avb = AholiVaBandlik.objects.all()
infra = InfratuzulmaTaxlili.objects.all()

print(f"\n\n\n{dir(avb[0])}")

unemployment = [i.ishsizlar_soni for i in avb]
total = [i.aholi_soni for i in avb]
poor_family = [i.kambagal_oylalar_soni for i in avb]
households = [i.honadonlar_soni for i in avb]
employed = sum(total) - sum(unemployment)
mehnat_resurslar = [i.mehnat_resurslari for i in avb]
norasmi_sektorda_bandlik = [i.norasmi_sektorda_bandlik for i in avb]
horiijga_ketkan_migrantlar = [i.horiijga_ketkan_migrantlar for i in avb]
bola_nafaqa_oluvchilar = [i.bola_nafaqa_oluvchilar for i in avb]
ijtimoyi_himoyaga_muqtoj_aholi = [i.ijtimoyi_himoyaga_muqtoj_aholi for i in avb]
kam_taminlangan_oylalar = [i.kam_taminlangan_oylalar for i in avb]
nogironlar_soni_va_bandligi = [i.nogironlar_soni_va_bandligi for i in avb]

yollar_uzunligi = [i.yollar_uzunligi for i in infra]
toza_ichimlik_suv_taminoti = [i.toza_ichimlik_suv_taminoti for i in infra]
gaz_bilantaminlanganlar = [i.gaz_bilantaminlanganlar for i in infra]
elektr_uzulishlari = [i.elektr_uzulishlari for i in infra]

body = {
    "aholivabandlik": {
        "total": sum(total),
        "unemployment": sum(unemployment),
        "poor_families": sum(poor_family),
        "employed": employed,
        "households": sum(households),
        "mehnat_resurslar": sum(mehnat_resurslar),
        "norasmi_sektorda_bandlik": sum(norasmi_sektorda_bandlik),
        "horiijga_ketkan_migrantlar": sum(horiijga_ketkan_migrantlar),
        "bola_nafaqa_oluvchilar": sum(bola_nafaqa_oluvchilar),
        "ijtimoyi_himoyaga_muqtoj_aholi": sum(ijtimoyi_himoyaga_muqtoj_aholi),
        "kam_taminlangan_oylalar": sum(kam_taminlangan_oylalar),
        "nogironlar_soni_va_bandligi": nogironlar_soni_va_bandligi,
    },
    "infratuzulma": {
        "yollar_uzunligi": sum(yollar_uzunligi),
        "toza_ichimlik_suv_taminoti": sum(toza_ichimlik_suv_taminoti),
        "gaz_bilantaminlanganlar": sum(gaz_bilantaminlanganlar),
        "elektr_uzulishlari": sum(elektr_uzulishlari),
    }
}


txt = """
O‘zbekistondagi barcha asosiy sohalarda xotin-qizlar faoliyati
1. Tikuvchilik va to‘qimachilik
Bu sohada xotin-qizlar eng ko‘p:
Atele va moda studiyalari ochish
Maktab formasi, milliy kiyimlar tikish
Qo‘l mehnati buyumlari (so‘zana, kada, uloq, qo‘lda to‘qish)
Oilaviy sexlarda ishlab chiqarish
2. Ovqatlanish, konditerlik va Catering
Ko‘plab xotinlar:
Tort, shirinliklar, pishiriqlar tayyorlash
Oshxona, mini-kafe ochish
Tuy, tadbirlar uchun xizmat ko‘rsatish
Milliy taomlar tayyorlab onlayn sotish
3. Go‘zallik sohasi (Beauty)
Bu yo‘nalish eng tez rivojlanayotganlardan:
Salonlar (parikmaxer, vizajist, brovist, manikyur)
Kosmetologiya (masaj, parvarish, chizmakarlik)
Byuti kurslar ochish
Kosmetika sotish va brending qilish
4. Mahsulot ishlab chiqarish
Xotin-qizlarning katta qismi:
Sun’iy va tabiiy hidlar (aromatlar)
Somon, gilam, qolinchak ishlab chiqarish
Suvenirlar, bijuteriya, qo‘lda yasalgan buyumlar
Organik krem, sovun, shampunlar ishlab chiqarish
5. Qishloq xo‘jaligi va chorvachilik
Qishloqlarda xotin-qizlar:
Tovuq, qoramol, echki, qo‘y boqish
Asalchilik
Gulchilik va parvarish
Ipak qurti parvarishi
Sabzavot, poliz mahsulotlari yetishtirish
6. Ta’lim va o‘quv xizmatlari
O‘qituvchi va trener sifatida:
Bolalarga repetitorlik
Til kurslari
Kompyuter, dizayn, SMM kurslari
Psixologiya va bolalar rivoji markazlari
7. Savdo va onlayn biznes
Ayollar bu sohada juda faol:
Instagram, Telegram orqali sotuv
Uy-ro‘zg‘or, kosmetika, kiyim-kechak savdosi
Marketpleyslarda (Uzum, Wildberries) savdo qilish
Xitoydan tovar olib kelib sotish
8. Xizmat ko‘rsatish sohalari
Xotin-qizlar:
Klining xizmatlari (uy yuvish, ofis yuvish)
Ta’lim markazlari va bolalar bog‘chalari
Ijara xizmatlari (kostyum, bayram xizmatlari)
Fotograf va videograf xizmatlari
Tadbir tashkil qilish
9. Iqtisod va boshqaruv (ofis sohalari)
Bank, buxgalteriya va IT sohalarida ham ko‘pchilik:
Buxgalterlik firmalari
HR va kadrlar agentligi
Yuristik xizmatlar
IT (SMM, grafik dizayn, veb-razrabotka)
10. Madaniyat, sport va san’at
Juda ko‘p ayollar:
Xoreografiya studiyalari
Musiqa darslari
Rassomlik, qo‘l mehnati
Fitnes, yoga, pilates studiyalari
Xulosa
O‘zbekistonda xotin-qizlar deyarli barcha sohalarda tadbirkorlik qilayapti:
Tikuvchilik
Konditerlik
Byuti
Onlayn savdo
Qishloq xo‘jaligi
Ta’lim
Xizmat ko‘rsatish
Sport, madaniyat
IT va oflayn bizneslar
"""
