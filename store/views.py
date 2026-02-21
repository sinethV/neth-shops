from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models import Q, Sum
from django.http import JsonResponse
from .models import Product, Category, Cart, CartItem, Order, OrderItem, Review
from .forms import UserRegistrationForm, UserLoginForm, ProductForm, ReviewForm, CheckoutForm
from decimal import Decimal

def home(request):
    products = Product.objects.filter(stock__gt=0)[:8]  # Featured products
    categories = Category.objects.all()
    return render(request, 'store/home.html', {
        'products': products,
        'categories': categories
    })

def product_list(request):
    products = Product.objects.filter(stock__gt=0)
    categories = Category.objects.all()

    # Search
    query = request.GET.get('q')
    if query:
        products = products.filter(Q(name__icontains=query) | Q(description__icontains=query))

    # Filter by category
    category_id = request.GET.get('category')
    if category_id:
        products = products.filter(category_id=category_id)

    # Filter by price range
    min_price = request.GET.get('min_price')
    max_price = request.GET.get('max_price')
    if min_price:
        products = products.filter(price__gte=min_price)
    if max_price:
        products = products.filter(price__lte=max_price)

    # Pagination
    paginator = Paginator(products, 12)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    return render(request, 'store/product_list.html', {
        'page_obj': page_obj,
        'categories': categories,
        'query': query,
        'selected_category': category_id,
        'min_price': min_price,
        'max_price': max_price,
    })

def product_detail(request, pk):
    product = get_object_or_404(Product, pk=pk)
    reviews = Review.objects.filter(product=product)

    if request.method == 'POST' and request.user.is_authenticated:
        form = ReviewForm(request.POST)
        if form.is_valid():
            review = form.save(commit=False)
            review.user = request.user
            review.product = product
            review.save()
            messages.success(request, 'Review added successfully!')
            return redirect('product_detail', pk=pk)
    else:
        form = ReviewForm()

    return render(request, 'store/product_detail.html', {
        'product': product,
        'reviews': reviews,
        'form': form,
    })

@login_required
def add_to_cart(request, product_id):
    product = get_object_or_404(Product, pk=product_id)
    cart, created = Cart.objects.get_or_create(user=request.user)

    cart_item, created = CartItem.objects.get_or_create(
        cart=cart,
        product=product,
        defaults={'quantity': 1}
    )

    if not created:
        cart_item.quantity += 1
        cart_item.save()

    if request.headers.get('x-requested-with') == 'XMLHttpRequest':
        return JsonResponse({'success': True, 'cart_count': cart.items.count()})
    else:
        messages.success(request, f'{product.name} added to cart!')
        return redirect('product_list')

@login_required
def cart_view(request):
    cart, created = Cart.objects.get_or_create(user=request.user)
    cart_items = CartItem.objects.filter(cart=cart)

    total = sum(item.total_price for item in cart_items)

    return render(request, 'store/cart.html', {
        'cart_items': cart_items,
        'total': total,
    })

@login_required
def update_cart(request, item_id):
    cart_item = get_object_or_404(CartItem, pk=item_id, cart__user=request.user)

    if request.method == 'POST':
        quantity = int(request.POST.get('quantity', 1))
        if quantity > 0:
            cart_item.quantity = quantity
            cart_item.save()
        else:
            cart_item.delete()

    return redirect('cart')

@login_required
def remove_from_cart(request, item_id):
    cart_item = get_object_or_404(CartItem, pk=item_id, cart__user=request.user)
    cart_item.delete()
    messages.success(request, 'Item removed from cart!')
    return redirect('cart')

@login_required
def checkout(request):
    cart, created = Cart.objects.get_or_create(user=request.user)
    cart_items = CartItem.objects.filter(cart=cart)

    if not cart_items:
        messages.error(request, 'Your cart is empty!')
        return redirect('cart')

    total = sum(item.total_price for item in cart_items)

    if request.method == 'POST':
        form = CheckoutForm(request.POST)
        if form.is_valid():
            # Create order
            order = Order.objects.create(
                user=request.user,
                total_amount=total,
                shipping_address=form.cleaned_data['shipping_address'],
                status='pending'
            )

            # Create order items and update stock
            for cart_item in cart_items:
                OrderItem.objects.create(
                    order=order,
                    product=cart_item.product,
                    quantity=cart_item.quantity,
                    price=cart_item.product.price
                )
                # Reduce stock
                cart_item.product.stock -= cart_item.quantity
                cart_item.product.save()

            # Clear cart
            cart_items.delete()

            messages.success(request, f'Order #{order.id} placed successfully!')
            return redirect('order_history')
    else:
        form = CheckoutForm()

    return render(request, 'store/checkout.html', {
        'cart_items': cart_items,
        'total': total,
        'form': form,
    })

@login_required
def order_history(request):
    orders = Order.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'store/order_history.html', {'orders': orders})

def register(request):
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Registration successful!')
            return redirect('home')
    else:
        form = UserRegistrationForm()
    return render(request, 'store/register.html', {'form': form})

def user_login(request):
    if request.method == 'POST':
        form = UserLoginForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('home')
    else:
        form = UserLoginForm()
    return render(request, 'store/login.html', {'form': form})

def user_logout(request):
    logout(request)
    return redirect('home')

@login_required
def profile(request):
    return render(request, 'store/profile.html')

# Admin views
@login_required
def admin_dashboard(request):
    if not request.user.is_admin:
        messages.error(request, 'Access denied!')
        return redirect('home')

    total_products = Product.objects.count()
    total_orders = Order.objects.count()
    total_users = User.objects.filter(is_customer=True).count()
    total_sales = Order.objects.filter(status='delivered').aggregate(
        total=models.Sum('total_amount')
    )['total'] or 0

    recent_orders = Order.objects.order_by('-created_at')[:5]

    return render(request, 'store/admin_dashboard.html', {
        'total_products': total_products,
        'total_orders': total_orders,
        'total_users': total_users,
        'total_sales': total_sales,
        'recent_orders': recent_orders,
    })

@login_required
def admin_products(request):
    if not request.user.is_admin:
        messages.error(request, 'Access denied!')
        return redirect('home')

    products = Product.objects.all()
    return render(request, 'store/admin_products.html', {'products': products})

@login_required
def admin_add_product(request):
    if not request.user.is_admin:
        messages.error(request, 'Access denied!')
        return redirect('home')

    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'Product added successfully!')
            return redirect('admin_products')
    else:
        form = ProductForm()
    return render(request, 'store/admin_add_product.html', {'form': form})

@login_required
def admin_edit_product(request, pk):
    if not request.user.is_admin:
        messages.error(request, 'Access denied!')
        return redirect('home')

    product = get_object_or_404(Product, pk=pk)
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES, instance=product)
        if form.is_valid():
            form.save()
            messages.success(request, 'Product updated successfully!')
            return redirect('admin_products')
    else:
        form = ProductForm(instance=product)
    return render(request, 'store/admin_edit_product.html', {'form': form, 'product': product})

@login_required
def admin_delete_product(request, pk):
    if not request.user.is_admin:
        messages.error(request, 'Access denied!')
        return redirect('home')

    product = get_object_or_404(Product, pk=pk)
    if request.method == 'POST':
        product.delete()
        messages.success(request, 'Product deleted successfully!')
        return redirect('admin_products')
    return render(request, 'store/admin_delete_product.html', {'product': product})

@login_required
def admin_orders(request):
    if not request.user.is_admin:
        messages.error(request, 'Access denied!')
        return redirect('home')

    orders = Order.objects.all().order_by('-created_at')
    return render(request, 'store/admin_orders.html', {'orders': orders})

@login_required
def admin_users(request):
    if not request.user.is_admin:
        messages.error(request, 'Access denied!')
        return redirect('home')

    users = User.objects.filter(is_customer=True)
    return render(request, 'store/admin_users.html', {'users': users})
