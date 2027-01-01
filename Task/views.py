from django.shortcuts import render

def tong_quan(request):
    return render(request, 'Task/tong-quan.html')

def viec_cua_toi(request):
    return render(request, 'Task/viec-cua-toi.html')

def hom_nay(request):
    return render(request, 'Task/hom-nay.html')

def lich(request):
    return render(request, 'Task/lich.html')

def du_an(request):
    return render(request, 'Task/du-an.html')

def chi_tiet_du_an(request):
    return render(request, 'Task/chi-tiet-du-an.html')

def thanh_vien(request):
    return render(request, 'Task/thanh-vien.html')

def cai_dat(request):
    return render(request, 'Task/cai-dat.html')

def ho_tro(request):
    return render(request, 'Task/ho-tro.html')