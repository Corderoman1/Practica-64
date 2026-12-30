from .models import user
from rest_framework.serializers import ModelSerializer, ValidationError, CharField
from rest_framework import serializers
from django.contrib.auth import get_user_model


class userProfileSerializer(ModelSerializer):
    class Meta:
        model = user
        fields = ["id", "username", "email", "first_name", "last_name", "age"]


class registerSerializer(ModelSerializer):
    password2 = CharField(style={'input_type': 'password'}, write_only=True)

    class Meta:
        model = user
        fields = ['username', 'email', 'first_name', 'last_name', 'age', 'password', 'password2']
        extra_kwargs = {
            'password': {'write_only': True}
        }

    def save(self):

        password = self.validated_data['password']
        password2 = self.validated_data['password2']

        if password != password2:
            raise ValidationError({'error': 'Passwords must match.'})

        email = self.validated_data['email']

        if user.objects.filter(email=email).exists():
            raise ValidationError({'error': 'Email already exists.'})

        username = self.validated_data['username']
        first_name = self.validated_data['first_name']
        last_name = self.validated_data['last_name']
        age = self.validated_data['age']

        account = user(username=username, email=email, first_name=first_name, last_name=last_name, age=age)

        account.set_password(password)
        account.save()
        return account


class loginSerializer(serializers.Serializer):
    email = serializers.EmailField()
    password = serializers.CharField(style={'input_type': 'password'}, write_only=True)

    def validate(self, data):
        email = data.get('email')
        password = data.get('password')

        if email and password:
            try:
                account = user.objects.get(email=email)
            except user.DoesNotExist:
                raise ValidationError({'error': 'Invalid email or password.'})

            if not account.check_password(password):
                raise ValidationError({'error': 'Invalid email or password.'})
        else:
            raise ValidationError({'error': 'Must include "email" and "password".'})

        data['account'] = account
        return data