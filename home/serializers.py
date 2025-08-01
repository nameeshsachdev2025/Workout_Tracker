from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Logs

class RegisterSerializer(serializers.Serializer):
    username= serializers.CharField()
    email= serializers.EmailField()
    password=serializers.CharField(write_only=True)
    def validate(self,data):
        if data['username']:
            if User.objects.filter(username=data['username']).exists():
                raise serializers.ValidationError('Username is taken')
        if data['email']:
            if User.objects.filter(email=data['email']).exists():
                raise serializers.ValidationError('Email is taken')
        return data 
    def create(self,validated_data):
        user=User.objects.create(username=validated_data['username'],email=validated_data['email'])
        user.set_password(validated_data['password'])
        user.save()
        return validated_data 
class LogsSerializer(serializers.ModelSerializer):
    class Meta:
        model=Logs
        fields="__all__"
        read_only_fields = ['user', 'timestamp']
        def validate(self,data):
            if data['reps'] and data['sets']:
                if data['reps'] <= 0 or data['sets'] <= 0:
                    raise serializers.ValidationError("Reps and sets must be greater than zero.")
            if data['duration']  and data['duration'] < 0:
                raise serializers.ValidationError("Duration cannot be negative.")
            return data 
