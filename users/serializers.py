from rest_framework import serializers
from users.models import MyUser

class MyUserCreateSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = MyUser
        fields = ['email', 'username', 'password']

    def create(self, validated_data):
        user = MyUser.objects.create_user(**validated_data)
        return user