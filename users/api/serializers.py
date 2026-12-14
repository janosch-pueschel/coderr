from rest_framework import serializers

from users.models import User


class RegistrationSerializer(serializers.ModelSerializer):
    repeated_password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = [
            "id",
            "username",
            "email",
            "password",
            "repeated_password",
            "type",
        ]
        read_only_fields = ["id"]
        extra_kwargs = {"password": {"write_only": True}}

    def validate(self, data):
        if data["repeated_password"] != data["password"]:
            raise serializers.ValidationError(
                "Repeated password does not match password"
            )
        return data

    def validate_email(self, value):
        if User.objects.filter(email=value):
            raise serializers.ValidationError("Email address already in use")

        return value

    def create(self, validated_data):
        validated_data.pop("repeated_password")

        return User.objects.create_user(**validated_data)
