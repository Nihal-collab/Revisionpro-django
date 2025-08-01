from django.urls import path
from .views import *


urlpatterns=[
    path("get_mov/",get_mov,name="get_mov"),
    path("update_mov/<int:id>/",update_mov),
    path("delete_mov/<int:id>/",delete_mov),
    path("create_mov/",create_mov, name='create_mov'),
    path("update_mov/<int:id>",update_mov, name='update_mov'),
    path("delete_mov/<int:id>",delete_mov, name='delete_mov'),
    path("get_mov_ser/",get_mov_ser,name="get_mov_ser"),
    path("post_mov/",post_mov,name="post_mov"),
    path("put_mov/<int:id>/",put_mov,name="put_mov"),
    path("delte_mov/<int:id>/",delete_mov,name="delete_mov"),
    path("get_coll_ser/",get_coll_ser,name="get_coll_ser"),
    path("post_col/",post_col,name="post_col"),
     path("get_di/",get_di,name="get_di"),
    path("post_di/",post_di,name="post_di")
]
