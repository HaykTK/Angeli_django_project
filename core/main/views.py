from django.shortcuts import render
from rest_framework import viewsets
from .models import Robot
from .serializers import RobotSerializer

# Create your views here.
class RobotViewSet(viewsets.ModelViewSet):
    queryset = Robot.objects.all()
    serializer_class = RobotSerializer
