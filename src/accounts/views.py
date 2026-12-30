from django.shortcuts import render
from rest_framework.decorators import api_view,permission_classes
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework.authtoken.models import Token
from .serializer import registerSerializer, loginSerializer
# Create your views here.


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def profile_view(request):
    user = request.user
    serializer = registerSerializer(user)
    return Response(serializer.data)




@api_view(['POST'])
@permission_classes([AllowAny])
def login_view(request):
    if request.method == 'POST':
        serializer = loginSerializer(data=request.data)
        data = {}
        if serializer.is_valid():
            account = serializer.validated_data['account']
            data['response'] = "Inicio de sesión exitoso"
            data['username'] = account.username
            data['email'] = account.email
            jwt_tokens = RefreshToken.for_user(account)
            data['refresh'] = str(jwt_tokens)
            data['access'] = str(jwt_tokens.access_token)

        else:
            data = serializer.errors
        return Response(data)


@api_view(['POST'])
@permission_classes([AllowAny])
def register_view(request):
    if request.method == 'POST':
        serializer = registerSerializer(data=request.data)
        data = {}
        if serializer.is_valid():
            account = serializer.save()
            data['response'] = "Registro exitoso"
            data['username'] = account.username
            data['email'] = account.email
            data['first_name'] = account.first_name
            data['last_name'] = account.last_name
            data['age'] = account.age
            jwt_tokens = RefreshToken.for_user(account)
            data['refresh'] = str(jwt_tokens)
            data['access'] = str(jwt_tokens.access_token)

        else:
            data = serializer.errors
        return Response(data)
    