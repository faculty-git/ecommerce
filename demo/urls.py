from django.urls import path
from . import views
urlpatterns = [
    path("",views.demo),
    path("showall",views.showall,name='showall'),
    path("submit",views.submit_handler,name='submitRoute'),
    path("show/<tid>",views.show,name='showRoute'),
    path("update/<tid>",views.updateTask,name='updateRoute'),
    path("delete/<tid>",views.deleteTask,name='deleteRoute')
]