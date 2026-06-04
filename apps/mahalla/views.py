from rest_framework import generics, permissions

from .models import Mahalla, AholiVaBandlik, InfratuzulmaTaxlili
from .permissions import IsMahallaStaff, IsRayonCreator
from .serializers import MahallaSerializer, AholiVaBandlikSerializer, InfratuzulmaTaxliliSerializer, \
    UpdateMahallaSerializer


class MahallaListCreateView(generics.ListCreateAPIView):
    serializer_class = MahallaSerializer

    def get_queryset(self, *args, **kwargs):
        rayon = self.request.GET.get("rayon")
        if rayon:
            return Mahalla.objects.filter(rayon_id=rayon).all()
        return Mahalla.objects.all()

    # def get_permissions(self):
    #     if self.request.method == "GET":
    #         return [permissions.DjangoModelPermissions()]
    #     return [IsRayonCreator()]


class MahallaDetailView(generics.RetrieveUpdateAPIView):
    queryset = Mahalla.objects.all()

    def get_serializer_class(self):
        if self.request.method == "GET":
            return MahallaSerializer
        return UpdateMahallaSerializer

    def get_permissions(self):
        if self.request.method == "GET":
            return [permissions.DjangoModelPermissions()]
        return [permissions.DjangoModelPermissions()] # [IsMahallaStaff()]


class AholiVaBandlikListCreateView(generics.ListCreateAPIView):
    queryset = AholiVaBandlik.objects.all()
    serializer_class = AholiVaBandlikSerializer

    def get_permissions(self):
        if self.request.method == "GET":
            return [permissions.DjangoModelPermissions()]
        return [IsMahallaStaff()]


class InfratuzulmaListCreateView(generics.ListCreateAPIView):
    queryset = InfratuzulmaTaxlili.objects.all()
    serializer_class = InfratuzulmaTaxliliSerializer

    def get_permissions(self):
        if self.request.method == "GET":
            return [permissions.DjangoModelPermissions()]
        return [IsMahallaStaff()]