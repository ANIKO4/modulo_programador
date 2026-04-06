from rest_framework.views import APIView
from rest_framework.response import Response
from .models import User
from .serializers import UserSerializer

class UserView(APIView):
    def get(self, request):
        # Buscamos todos los usuarios de la base de datos
        usuarios = User.objects.all()
        # Los pasamos por el serializador para convertirlos a JSON
        serializer = UserSerializer(usuarios, many=True)
        # Devolvemos la respuesta
        return Response(serializer.data)