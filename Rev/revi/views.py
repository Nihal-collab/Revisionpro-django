from django.shortcuts import render, HttpResponse,redirect
from .models import *
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .serializers import *

def get_mov(request):
    obj=Movies.objects.all()
    context={"movies":obj}
    return render(request,"movietab.html",context)

def update_mov(request,id):
    obj=Movies.objects.get(id=id)
    obj.re_date="2012-08-09"
    obj.save()
    return redirect("get_mov")


def delete_mov(request,id):
    obj=Movies.objects.get(id=id)
    obj.delete()
    return redirect("get_mov")

def create_mov(request):
    if request.method=="POST":
        name=request.POST["name"]
        genre=request.POST["genre"]
        rating=request.POST["rating"]
        language=request.POST["language"]
        re_date=request.POST["re_date"]
        
        Movies.objects.create(name=name,genre=genre,rating=rating,language=language,re_date=re_date)
        return redirect("get_mov")

    return render(request,"movform.html")



def update_mov(request,id):
    obj=Movies.objects.get(id=id)
    if request.method=="POST":
        obj.name=request.POST["name"]
        obj.genre=request.POST["genre"]
        obj.rating=request.POST["rating"]
        obj.language=request.POST["language"]
        obj.re_date=request.POST["re_date"]
        obj.save()
        return redirect("get_mov")

    return render(request,"updatemov.html",{'movies':obj})


def delete_mov(request,id):
    obj=Movies.objects.get(id=id)
    obj.delete()
    return redirect("get_mov")

@api_view(["GET"])
def get_mov_ser(request):
    data=Movies.objects.all()
    ser=MovieSerializers(data,many=True)
    return Response(ser.data)

@api_view(["POST"])
def post_mov(request):
   create=MovieSerializers(data=request.data)
   if create.is_valid():
    movie = create.save()
    return Response(MovieSerializers(movie).data)
   return Response(create.errors)

@api_view(["PUT"])
def put_mov(request,id):
    obj=Movies.objects.get(id=id)
    update=MovieSerializers(obj,data=request.data,partial=True)
    if update.is_valid():
        update.save()
        return Response(update.data)
    return Response(update.errors)

@api_view(["DELETE"])
def delete_mov(request,id):
    obj=Movies.objects.get(id=id)
    obj.delete()
    return Response("DELETE")

@api_view(["GET"])
def get_coll_ser(request):
    data=Collection.objects.all()
    ser=Collection_Ser(data,many=True)
    return Response(ser.data)

@api_view(["POST"])
def post_col(request):
   create=Collection_Ser(data=request.data)
   if create.is_valid():
    create.save()
    return Response(create.data)
   return Response(create.errors)


@api_view(["GET"])
def get_di(request):
    data=Director.objects.all()
    ser=Director_Ser(data,many=True)
    return Response(ser.data)

@api_view(["POST"])
def post_di(request):
    create=Director_Ser(data=request.data)
    if create.is_valid():
        create.save()
        return Response(create.data)
    return Response(create.errors)