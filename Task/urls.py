from django.urls import path
from . import views

urlpatterns = [
    path('', views.tong_quan, name='tong-quan'),
    path('viec-cua-toi/', views.viec_cua_toi, name='viec-cua-toi'),
    path('hom-nay/', views.hom_nay, name='hom-nay'),
    path('lich/', views.lich, name='lich'),
    path('du-an/', views.du_an, name='du-an'),
    path('chi-tiet-du-an/', views.chi_tiet_du_an, name='chi-tiet-du-an'),
    path('thanh-vien/', views.thanh_vien, name='thanh-vien'),
    path('cai-dat/', views.cai_dat, name='cai-dat'),
    path('ho-tro/', views.ho_tro, name='ho-tro'),
]