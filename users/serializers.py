from rest_framework import serializers
from .models import User, Payment


class PaymentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Payment
        fields = '__all__'


class UserSerializer(serializers.ModelSerializer):
    payments = PaymentSerializer(many=True, read_only=True)

    class Meta:
        model = User
        fields = ['id', 'email', 'phone', 'city', 'avatar', 'payments', 'is_active', 'is_staff']

    def create(self, validated_data):
        password = validated_data.pop('password', None)
        user = User(**validated_data)
        if password:
            user.set_password(password)
        user.save()
        return user


class PublicUserSerializer(serializers.ModelSerializer):
    """Для просмотра чужого профиля: без пароля, фамилии, платежей"""
    class Meta:
        model = User
        fields = ['id', 'email', 'phone', 'city', 'avatar']
