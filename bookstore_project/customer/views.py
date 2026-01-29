from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.hashers import make_password, check_password
import uuid
from .models import Customer, Address
from .dao import CustomerDAO


def register(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')
        phone = request.POST.get('phone', '')

        if password != confirm_password:
            messages.error(request, 'Mat khau xac nhan khong khop!')
            return render(request, 'register.html')

        if Customer.objects.filter(email=email).exists():
            messages.error(request, 'Email da duoc su dung!')
            return render(request, 'register.html')

        customer_id = str(uuid.uuid4())[:8]
        customer = CustomerDAO.register(
            id=customer_id, name=name, email=email,
            password=password, phone=phone,
        )

        # Add address if provided
        num = request.POST.get('num')
        street = request.POST.get('street')
        city = request.POST.get('city')
        if street and city:
            CustomerDAO.add_address(customer_id, num=num or '', street=street, city=city, is_default=True)

        messages.success(request, 'Dang ky thanh cong! Vui long dang nhap.')
        return redirect('login')

    return render(request, 'register.html')


def login(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')
        customer = CustomerDAO.login(email, password)

        if customer:
            request.session['customer_id'] = customer.id
            request.session['customer_name'] = customer.name
            messages.success(request, f'Chao mung {customer.name}!')
            return redirect('home')
        else:
            messages.error(request, 'Email hoac mat khau khong dung!')

    return render(request, 'login.html')


def logout(request):
    request.session.flush()
    messages.success(request, 'Dang xuat thanh cong!')
    return redirect('home')


def profile(request):
    customer_id = request.session.get('customer_id')
    if not customer_id:
        return redirect('login')
    customer = CustomerDAO.get_by_id(customer_id)
    addresses = CustomerDAO.get_addresses(customer_id)
    return render(request, 'customer/profile.html', {
        'customer': customer, 'addresses': addresses,
    })


def update_profile(request):
    customer_id = request.session.get('customer_id')
    if not customer_id:
        return redirect('login')

    if request.method == 'POST':
        name = request.POST.get('name')
        phone = request.POST.get('phone')
        CustomerDAO.update_profile(customer_id, name=name, phone=phone)
        request.session['customer_name'] = name
        messages.success(request, 'Cap nhat ho so thanh cong!')
    return redirect('profile')


def change_password(request):
    customer_id = request.session.get('customer_id')
    if not customer_id:
        return redirect('login')

    if request.method == 'POST':
        old_password = request.POST.get('old_password')
        new_password = request.POST.get('new_password')
        confirm_password = request.POST.get('confirm_password')

        customer = CustomerDAO.get_by_id(customer_id)
        if not customer.check_password(old_password):
            messages.error(request, 'Mat khau cu khong dung!')
        elif new_password != confirm_password:
            messages.error(request, 'Mat khau moi khong khop!')
        else:
            customer.set_password(new_password)
            messages.success(request, 'Doi mat khau thanh cong!')
    return redirect('profile')


def add_address(request):
    customer_id = request.session.get('customer_id')
    if not customer_id:
        return redirect('login')

    if request.method == 'POST':
        CustomerDAO.add_address(
            customer_id,
            num=request.POST.get('num', ''),
            street=request.POST.get('street', ''),
            ward=request.POST.get('ward', ''),
            district=request.POST.get('district', ''),
            city=request.POST.get('city', ''),
            is_default=request.POST.get('is_default') == 'on',
        )
        messages.success(request, 'Them dia chi thanh cong!')
    return redirect('profile')


def delete_address(request, address_id):
    customer_id = request.session.get('customer_id')
    if not customer_id:
        return redirect('login')
    address = get_object_or_404(Address, id=address_id, customer_id=customer_id)
    address.delete()
    messages.success(request, 'Xoa dia chi thanh cong!')
    return redirect('profile')
