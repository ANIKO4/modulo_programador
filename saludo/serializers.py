from rest_framework import serializers
from .models import Role, User

class RoleSerializer(serializers.ModelSerializer):
    class Meta:
        model = Role
        fields = '__all__' # Esto incluye todos los campos del Rol

class UserSerializer(serializers.ModelSerializer):
    # Esto es para que cuando veas al usuario, también veas los datos de su rol
    role_data = RoleSerializer(source='role', read_only=True)

    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'role', 'role_data']