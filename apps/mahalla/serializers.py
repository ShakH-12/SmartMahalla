from rest_framework import serializers
from apps.rayon.serializers import RayonSerializer
from .models import Mahalla, AholiVaBandlik, InfratuzulmaTaxlili


class MahallaSerializer(serializers.ModelSerializer):
    rayon = RayonSerializer(read_only=True)
    class Meta:
        model = Mahalla
        fields = "__all__"


class UpdateMahallaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Mahalla
        fields = ["plot"]


class AholiVaBandlikSerializer(serializers.ModelSerializer):
    mahalla = MahallaSerializer(read_only=True)
    class Meta:
        model = AholiVaBandlik
        fields = "__all__"


class InfratuzulmaTaxliliSerializer(serializers.ModelSerializer):
    mahalla = MahallaSerializer(read_only=True)
    class Meta:
        model = InfratuzulmaTaxlili
        fields = "__all__"