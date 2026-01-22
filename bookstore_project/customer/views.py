from django.shortcuts import render, redirect
from django.contrib import messages
import uuid
from .models import Customer, Address
from .dao import CustomerDAO
from cart.models import Cart


def register(request):
    """Đăng ký khách hàng mới"""
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')

        if password != confirm_password:
            messages.error(request, 'Mật khẩu xác nhận không khớp!')
            return render(request, 'register.html')

        if Customer.objects.filter(email=email).exists():
            messages.error(request, 'Email đã được sử dụng!')
            return render(request, 'register.html')

        # Tạo địa chỉ nếu có
        address = None
        num = request.POST.get('num')
        street = request.POST.get('street')
        city = request.POST.get('city')
        if num and street and city:
            address = Address.objects.create(num=num, street=street, city=city)

        # Tạo khách hàng
        customer_id = str(uuid.uuid4())[:8]
        customer = CustomerDAO.register(
            id=customer_id,
            name=name,
            email=email,
            password=password,
            address=address
        )

        messages.success(request, 'Đăng ký thành công! Vui lòng đăng nhập.')
        return redirect('login')

    return render(request, 'register.html')


def login(request):
    """Đăng nhập"""
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')

        try:
            customer = Customer.objects.get(email=email, password=password)
            request.session['customer_id'] = customer.id
            request.session['customer_name'] = customer.name
            messages.success(request, f'Chào mừng {customer.name}!')
            return redirect('home')
        except Customer.DoesNotExist:
            messages.error(request, 'Email hoặc mật khẩu không đúng!')

    return render(request, 'login.html')


def logout(request):
    """Đăng xuất"""
    request.session.flush()
    messages.success(request, 'Đăng xuất thành công!')
    return redirect('home')
