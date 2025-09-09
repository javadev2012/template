from django.urls import path

from .views import all_new,detail,home_page_view

urlpatterns=[
    path('',home_page_view ,name='home_page_view '),
    path('news/',all_new,name='all_new'),
    path('news/<int:id>/', detail, name='detail')

]