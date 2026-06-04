from django.contrib.auth.hashers import make_password
from rest_framework import serializers
from django.contrib.auth.models import User


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = "__all__"


class UserResponseSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ["id", "username", "is_active", "is_staff", "is_superuser"]


class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, min_length=8, max_length=32)
    password2 = serializers.CharField(write_only=True, min_length=8, max_length=32)
    class Meta:
        model = User
        fields = "__all__"

    def validate(self, attrs):
        password = attrs.get("password")
        password2 = attrs.get("password2")
        if password != password2:
            raise serializers.ValidationError({"detail": "passwords did not match"})
        attrs.pop("password2")
        return attrs

    def create(self, validated_data):
        # validated_data["password"] = make_password(validated_data["password"])
        return User.objects.create_user(**validated_data)