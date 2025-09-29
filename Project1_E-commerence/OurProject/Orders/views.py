from django.shortcuts import render, redirect, get_object_or_404
from Products.models import Product
from .models import Order, OrderItem
from django.contrib import messages
from Authentication.models import CustomUser
from django.contrib.auth.decorators import login_required
from decimal import Decimal
from django.db import transaction


def add_to_cart(request, product_id):
    user_id = request.session.get('user_id')
    user = CustomUser.objects.get(id=user_id)
    product = get_object_or_404(Product, id=product_id)

    if product.status != "In Stock":
        messages.error(request, f"Sorry, {product.name} is out of stock.")
        return redirect("view_products")

    cart_key = f"cart_{user.id}"
    cart = request.session.get(cart_key, {})

    if str(product_id) in cart:
        cart[str(product_id)]["quantity"] += 1
    else:
        cart[str(product_id)] = {
            "name": product.name,
            "price": float(product.price),
            "quantity": 1,
        }

    request.session[cart_key] = cart
    messages.success(request, f"{product.name} added to cart!")
    return redirect("view_products")


def view_cart(request):
    user_id = request.session.get('user_id')
    user = CustomUser.objects.get(id=user_id)
    cart_key = f"cart_{user.id}"
    cart = request.session.get(cart_key, {})

    # Handle remove item
    if request.method == "POST":
        if "remove_item" in request.POST:
            product_id = request.POST.get("remove_item")
            if product_id in cart:
                del cart[product_id]
                request.session[cart_key] = cart
                messages.success(request, "Item removed from cart.")
            return redirect("cart")

        # Handle clear cart
        if "clear_cart" in request.POST:
            request.session[cart_key] = {}
            messages.success(request, "Cart cleared successfully.")
            return redirect("cart")

    # Prepare cart items for template
    cart_items = []
    total_price = Decimal("0.00")
    for product_id, item in cart.items():
        subtotal = Decimal(str(item["price"])) * int(item["quantity"])
        total_price += subtotal
        cart_items.append({
            "id": product_id,
            "name": item["name"],
            "price": item["price"],
            "quantity": item["quantity"],
            "subtotal": subtotal,
        })

    context = {
        "user": user,
        "cart_items": cart_items,
        "total_price": total_price,
    }
    return render(request, "Customer/Cart.html", context)


def finalize_order(request):
    user_id = request.session.get('user_id')
    user = get_object_or_404(CustomUser, id=user_id)
    cart_key = f"cart_{user.id}"
    cart = request.session.get(cart_key, {})

    if not cart:
        messages.error(request, "Your cart is empty.")
        return redirect("cart")

    # Calculate total price from cart
    total_price = sum(Decimal(str(item["price"])) * int(item["quantity"]) for item in cart.values())

    # Create order
    order = Order.objects.create(
        customer=user,
        customer_name=user.userName,
        phone=user.phone,
        email=user.email,
        status="Pending",
        total_price=total_price
    )   

    # Create order items
    for product_id, item in cart.items():
        product = get_object_or_404(Product, id=product_id)
        OrderItem.objects.create(
            order=order,
            product_item=product,
            quantity=item["quantity"],
            total_price=Decimal(str(item["price"])) * int(item["quantity"])
        )
        product.stock -=1
        product.save()

    # Clear cart
    request.session[cart_key] = {}
    messages.success(request, "Your order has been placed successfully!")
    return redirect("CustomerDashboard")


def view_orders(request):
    # Get user from session or request.user
    user_id = request.session.get('user_id')
    if not user_id:
        return redirect('login')

    user = get_object_or_404(CustomUser, id=user_id)

    # Get all orders for this user
    orders = Order.objects.filter(customer=user).order_by('-created_at')

    context = {
        "user": user,
        "orders": orders,
    }

    return render(request, "Customer/ViewOrders.html", context)