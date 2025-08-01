from django.shortcuts import render
from rest_framework.decorators import api_view,permission_classes
from rest_framework.views import APIView
from rest_framework.response import Response
from home.serializers import  RegisterSerializer,LogsSerializer
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from home.models import Logs
from django.utils import timezone
from datetime import timedelta
from django.db.models import F, Sum, ExpressionWrapper, IntegerField


# Create your views here.
class RegisterAPI(APIView):
    def post(self,request):
        data=request.data
        serializer=RegisterSerializer(data=data)
        if not serializer.is_valid():
            return Response(
                {
                    "status":False,
                    "message":serializer.errors
                    },status.HTTP_400_BAD_REQUEST
            )
        serializer.save()
        return Response({
            "status":True,
            "message":"user created"
        },status.HTTP_201_CREATED)
class ProtectedView(APIView):
    permission_classes=[IsAuthenticated]
    def get(self,request):
        return Response({
            "message":f"Welcome ,{request.user.username}!",
        })
class LogsView(APIView):

    permission_classes=[IsAuthenticated]
    def get(self,request):
        Log=request.user.logs.all()
        serializer=LogsSerializer(Log,many=True)
        return Response({
            "status":True,
            "logs":serializer.data
        },status.HTTP_200_OK)
    
    def post(self,request):
        data=request.data
        serializer=LogsSerializer(data=data)
        if not serializer.is_valid():
            return Response(serializer.errors,status.HTTP_400_BAD_REQUEST)
        serializer.save(user=request.user)#request.user is the user who is logged in other users cannot access this
        return Response(serializer.data,status.HTTP_201_CREATED)
    
class LogsDetailView(APIView):
    permission_classes=[IsAuthenticated]

    def get (self,request,log_id):#logs/<int:log_id>/ will be passed in the url
        try:
            Log=Logs.objects.get(id=log_id,user=request.user)
        except Exception as e:
            return Response({"message":"Log not found"},status.HTTP_404_NOT_FOUND)
        serializer=LogsSerializer(Log)
        return Response(serializer.data,status.HTTP_200_OK)
    
    def patch (self,request,log_id):
        try:
            Log=Logs.objects.get(id=log_id,user=request.user)
        except Exception as e:
            return Response({"message":"Log not found"},status.HTTP_404_NOT_FOUND)
        data=request.data
        serializer=LogsSerializer(Log,data=data,partial=True)
        if not serializer.is_valid():
            return Response(serializer.errors,status.HTTP_400_BAD_REQUEST)
        serializer.save()
        return Response(serializer.data,status.HTTP_200_OK)
    
    def delete(self,request,log_id):
        try:
            Log=Logs.objects.get(id=log_id,user=request.user)
        except Exception as e:
            return Response({"message":"Log not found"},status.HTTP_404_NOT_FOUND)
        Log.delete()
        return Response({
            "message":"Log deleted successfully "
        })
    
@api_view(['GET'])
@permission_classes([IsAuthenticated])
def weekly_summary(request):
    today=timezone.now().date()
    week_ago=today-timedelta(days=6)#timedelta is used to get the date 6 days ago
    logs=Logs.objects.filter(user=request.user,timestamp__date__range=[week_ago,today])
    summary={}
    for i in range (7):
        day=week_ago+timedelta(days=i)
        daily_logs=logs.filter(timestamp__date=day)
        day_logs={}
        for log in daily_logs:
            wt= log.workout_type
            day_logs[wt]=day_logs.get(wt,0)+(log.reps or 0)#day_logs.get(wt,0) if previously calculated for wt 
        if day_logs:
            summary[str(day)]=day_logs
    return Response(summary)

#getting top 3 wrokouts 
@api_view(['GET'])
@permission_classes([IsAuthenticated])
def top_workouts(request):
    logs=Logs.objects.filter(user=request.user)
    top=(logs.values('workout_type').annotate(total_reps=Sum(ExpressionWrapper(F('reps') * F('sets'), output_field=IntegerField()))).order_by('-total_reps')[:3])#annotate groups the logs by workout_type and sums the reps 
    if not top:
        return Response({"message": "No workouts found."}, status=200)
    return Response(top)
# F('reps') * F('sets')
# This tells Django:

# “Multiply the value of the reps field by the value of the sets field for each row, in the database.”








    

    

    