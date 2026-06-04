from rest_framework import serializers
from apps.user.serializers import UserSerializer
from .models import Rayon


class RayonSerializer(serializers.ModelSerializer):
    creator = UserSerializer(read_only=True)
    class Meta:
        model = Rayon
        fields = "__all__"


class CreateRayonSerializer(serializers.ModelSerializer):
    creator = serializers.CharField(read_only=True)
    class Meta:
        model = Rayon
        fields = "__all__"

    # def validate(self, attrs):
    #     name = attrs["name"]
    #     rayon = Rayon.objects.filter(name=name).first()
    #     if rayon:
    #         raise serializers.ValidationError({"detail": "rayon already exists"})
    #     return attrs