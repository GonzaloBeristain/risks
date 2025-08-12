from rest_framework import serializers
from .models import User, Riesgo, Control
from libs.abstract_serializers import ExcludeDeletedListSerializer

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'password']
        extra_kwargs = {'password': {'write_only': True}}

    def create(self, validated_data):
        user = User(**validated_data)
        user.set_password(validated_data['password'])  # hash automático con Django
        user.save()
        return user

    def update(self, instance, validated_data):
        password = validated_data.pop('password', None)

        for attr, value in validated_data.items():
            setattr(instance, attr, value)

        if password:
            instance.set_password(password)

        instance.save()
        return instance

class ControlSerializer(serializers.ModelSerializer):
    riesgo = serializers.PrimaryKeyRelatedField(queryset=Riesgo.objects.all())
    
    class Meta:
        model = Control
        fields = ['id', 'nombre', 'descripcion', 'riesgo']
        list_serializer_class = ExcludeDeletedListSerializer

class RiesgoListSerializer(serializers.ModelSerializer):
    controles = ControlSerializer(many=True, read_only=True)
    
    class Meta:
        model = Riesgo
        fields = ['id', 'nombre', 'descripcion', 'controles']

class RiesgoDetailSerializer(serializers.ModelSerializer):
    controles = ControlSerializer(many=True, read_only=True)

    class Meta:
        model = Riesgo
        fields = ['id', 'nombre', 'descripcion', 'controles']