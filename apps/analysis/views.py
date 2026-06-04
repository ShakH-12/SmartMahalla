from rest_framework import permissions
from rest_framework.views import APIView
from rest_framework.response import Response

from apps.rayon.models import Rayon
from apps.mahalla.models import Mahalla, AholiVaBandlik, InfratuzulmaTaxlili

from apps.rayon.serializers import RayonSerializer
from apps.mahalla.serializers import MahallaSerializer, AholiVaBandlikSerializer, InfratuzulmaTaxliliSerializer


class PopStatsAPIView(APIView):
    permission_classes = [permissions.DjangoModelPermissions]
    queryset = Rayon.objects.all()

    def get(self, request):
        avb = AholiVaBandlik.objects.all()
        infra = InfratuzulmaTaxlili.objects.all()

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
        return Response(body)


class ByMahallaPopStatsAPIView(APIView):
    permission_classes = [permissions.DjangoModelPermissions]
    queryset = Rayon.objects.all()

    def get(self, request):
        mahallas = Mahalla.objects.all()
        body = {}
        for i in mahallas:
            avb = AholiVaBandlikSerializer(AholiVaBandlik.objects.filter(mahalla=i), many=True)
            infra = InfratuzulmaTaxliliSerializer(InfratuzulmaTaxlili.objects.filter(mahalla=i), many=True)
            body[i.name] = {"aholivabandlik": avb.data, "infratuzulma": infra.data}

        return Response(body)