from rest_framework.views import APIView
from users.models import MyUser
from rest_framework.response import Response
from django.http import HttpRequest
from rest_framework import generics
from users.serializers import MyUserCreateSerializer
from rest_framework_simplejwt.tokens import RefreshToken
from drf_spectacular.utils import extend_schema, OpenApiParameter, OpenApiExample


class MeView(APIView):
    def get(self, request: HttpRequest):
        if request.user.is_authenticated:
            return Response({
                'message': 'Siz tizimga kirgansiz',
                'user': request.user.email
            }, status=200)
        return Response({
            'message': 'Siz tizimga kirmagansiz'
        }, status=400)
    

class RegisterView(generics.CreateAPIView):
    serializer_class = MyUserCreateSerializer
    
    @extend_schema(
            summary='Register new user',
            description='Yangi user ro\'yxatga yosish. Otp kerak emas',
            responses={200: MyUserCreateSerializer}
    )
    def post(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        user = serializer.save()
        token = RefreshToken.for_user(user)

        return Response({
            'user': MyUserCreateSerializer(user).data,
            'refresh': str(token),
            'access': str(token.access_token)
        }, status=201)