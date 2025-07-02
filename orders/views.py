# orders/views.py

from django.shortcuts import render
from django.contrib.auth.decorators import login_required

@login_required
def index(request):
    # 你可以传入一些订单相关数据到模板，暂时先简单返回
    return render(request, 'orders/index.html')
