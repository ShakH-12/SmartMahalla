from rest_framework import generics, permissions
from rest_framework.response import Response

from .models import Rayon
from .permissions import IsRayonCreator
from .serializers import RayonSerializer, CreateRayonSerializer


class RayonListCreateAPIView(generics.ListCreateAPIView):
    queryset = Rayon.objects.all()
    # permission_classes = [permissions.IsAdminUser] # [permissions.DjangoModelPermissions] # IsAdminUser так как должен создаваться от имени Super Staff

    def get_permissions(self):
        if self.request.method == "GET":
            return [permissions.DjangoModelPermissions()]
        return [permissions.IsAdminUser()]

    def get_serializer_class(self):
        if self.request.method == "POST":
            return CreateRayonSerializer
        return RayonSerializer

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save(creator=self.request.user)
        return Response(serializer.data, status=201)


class RayonDetailAPIView(generics.RetrieveUpdateAPIView):
    queryset = Rayon.objects.all()
    serializer_class = CreateRayonSerializer

    def get_permissions(self):
        if self.request.method == "GET":
            return [permissions.DjangoModelPermissions()]
        return [IsRayonCreator()]