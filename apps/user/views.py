from rest_framework import generics, permissions
from django.contrib.auth.models import User
from rest_framework.response import Response
from rest_framework.views import APIView

from .permissions import IsMe
from .serializers import (
    UserSerializer,
    UserResponseSerializer,
    RegisterSerializer
)


class ListRegisterUserAPView(generics.ListCreateAPIView):
    queryset = User.objects.all()

    def get_serializer_class(self):
        if self.request.method == "POST":
            return RegisterSerializer # register
        return UserResponseSerializer # list

    def get_permissions(self):
        if self.request.method == "POST":
            return [permissions.AllowAny()]
        return [permissions.IsAdminUser()]


class UserDetailAPIView(generics.RetrieveUpdateAPIView):
    queryset = User.objects.all()
    serializer_class = UserResponseSerializer

    def get_permissions(self):
        if self.request.method == "GET":
            return [permissions.DjangoModelPermissions()]
        return [IsMe()]


class WhoIAmAPIView(APIView):
    permission_classes = [permissions.IsAuthenticated]
    def get(self, request):
        return Response(UserResponseSerializer(request.user).data)