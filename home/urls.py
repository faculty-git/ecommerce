from django.urls import path
from . import views
#Child Routes has been configured
urlpatterns = [
    path("",views.home,name='home_page'),
    path("show",views.send,name='show'),
    path("numbers",views.sendNumber,name='numbers'),
    path("users",views.sendUsersInfo,name='users'),
    path("signup/",views.form_view),
    path("submit/",views.submit,name='submit_handler')
]