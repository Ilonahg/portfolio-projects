from rest_framework import serializers
from django.contrib.auth import get_user_model

User = get_user_model()


class UserRegisterSerializer(serializers.ModelSerializer):
    """
Serializer for registering a new user.

The password is hidden from output (write_only)

Username is not required (it is generated automatically from the email)
    """
    password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ("id", "email", "username", "password")
        extra_kwargs = {
            "username": {"required": False, "allow_blank": True},
        }

    def create(self, validated_data):
        """
Creating a user with password hashing.
If a username is not provided, the email is used instead.
        """
        username = validated_data.get("username")
        if not username:
            username = validated_data["email"]
            validated_data["username"] = username

        user = User.objects.create_user(
            email=validated_data["email"],
            username=username,
            password=validated_data["password"]
        )
        return user
