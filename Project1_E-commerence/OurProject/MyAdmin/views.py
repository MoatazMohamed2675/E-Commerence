from django.shortcuts import render , redirect
from Authentication.models import CustomUser
from django.contrib import messages
from Products.models import Product
from Notifications.models import Notification
from django.shortcuts import get_object_or_404
from django.views.decorators.http import require_POST
from Orders.models import Order
from django.db.models import Sum
############# Admin Functions###############
def AdminDashboard(request):
    user_id = request.session.get('user_id')
    user = CustomUser.objects.filter(id=user_id)
    TotalUsers=CustomUser.objects.filter(role='user').count()
    TotalProductsInstock=Product.objects.filter(status ='In Stock').count
    TotalProductsOutstock =Product.objects.filter(status ='Out Stock').count
    TotalOrders=Order.objects.count
    orders = Order.objects.all().order_by('-created_at')
    total_revenue = orders.aggregate(total=Sum('total_price'))['total'] or 0
    context = {"user": user , 'total_users':TotalUsers , 'totalProductsInStock' : TotalProductsInstock, 'totalProductsOutStock' : TotalProductsOutstock ,'totalOrders' : TotalOrders , 'totalRevenue': total_revenue}
    if user_id:
        user = CustomUser.objects.get(id=user_id)
        return render(request, "MyAdmin/Home.html",{"user": user , 'total_users':TotalUsers , 'totalProductsInStock' : TotalProductsInstock, 'totalProductsOutStock' : TotalProductsOutstock ,'totalOrders' : TotalOrders , 'totalRevenue': total_revenue})
    else:
        return redirect("login")

def AdminLogout(request):
    try:
        del request.session['user_id']
    except KeyError:
        pass
    return redirect("login")

##########user functions#####################

def view_users(request):
    user_id = request.session.get('user_id')
    if not user_id:
        return redirect("login")
    
    user = CustomUser.objects.get(id=user_id)
    notifications = Notification.objects.filter(user=user).order_by('-created_at')[:10]

    users = CustomUser.objects.all()
    return render(request, "MyAdmin/ViewUsers.html", {"users": users , "user": user, "notifications": notifications} )

def add_user(request):
    if request.method == "POST":
        first_name = request.POST.get("first_name")
        last_name = request.POST.get("last_name")
        email = request.POST.get("email")
        password = request.POST.get("password")
        phone = request.POST.get("phone")
        role = request.POST.get("role")
        photo = request.FILES.get("photo")

        # Create user
        user = CustomUser.objects.create(
            first_name=first_name,
            last_name=last_name,
            email=email,
            password=password,  
            phone=phone,
            role=role,
            photo=photo
        )
        user.save()

        # Success message
        messages.success(request, f"User {first_name} {last_name} added successfully!")

        return redirect("view_users")

    return render(request, "MyAdmin/ViewUsers.html")

def delete_user(request, user_id):
    user_id_session = request.session.get('user_id')
    if not user_id_session:
        return redirect("login")
    
    try:
        user_to_delete = CustomUser.objects.get(id=user_id)
        user_to_delete.delete()
        messages.success(request, f"User '{user_to_delete.first_name} {user_to_delete.last_name}' deleted successfully!")
    except CustomUser.DoesNotExist:
        messages.error(request, "User not found.")

    return redirect("view_users")

def update_user(request, user_id):
    user_id_session = request.session.get('user_id')
    if not user_id_session:
        return redirect("login")
    
    try:
        user_to_edit = CustomUser.objects.get(id=user_id)
    except CustomUser.DoesNotExist:
        messages.error(request, "User not found.")
        return redirect("view_users")

    if request.method == "POST":
        # Normalize input
        email = request.POST.get("email", "").strip().lower()

        # ✅ Check uniqueness only for other users
        if CustomUser.objects.filter(email=email).exclude(id=user_to_edit.id).exists():
            messages.error(request, "Email already in use by another account.")
            return redirect("view_users")

        # Update fields
        user_to_edit.first_name = request.POST.get("first_name", "").strip()
        user_to_edit.last_name = request.POST.get("last_name", "").strip()
        user_to_edit.email = email
        user_to_edit.phone = request.POST.get("phone", "").strip()
        user_to_edit.role = request.POST.get("role", "").strip()

        if 'photo' in request.FILES:
            user_to_edit.photo = request.FILES['photo']

        user_to_edit.save()
        messages.success(request, f"User '{user_to_edit.first_name} {user_to_edit.last_name}' updated successfully!")
        return redirect("view_users")

    return render(request, "MyAdmin/ViewUsers.html", {"user_to_edit": user_to_edit})

#######product functions###########

def add_product(request):
    if request.method == "POST":
        name = request.POST.get("Iname")
        description = request.POST.get("Idescription")
        price = request.POST.get("Iprice")
        stock = request.POST.get("Istock")
        available = request.POST.get("Iavailable") == 'true'
        size = request.POST.get("Isize")
        color = request.POST.get("Icolor")
        category = request.POST.get("Icategory")
        status = request.POST.get("Istatus")
        photo = request.FILES.get("Iphoto")
        type = request.POST.get("Itype")
        

        # Create product
        product = Product.objects.create(
            name=name,
            description=description,
            price=price,
            stock=stock,
            available=available,
            size=size,
            color=color,
            category=category,
            status=status,
            photo=photo,
            type=type
        )
        product.save()

        # Success message
        messages.success(request, f"Product {name} added successfully!")

        return redirect("view_products")

    return render(request, "MyAdmin/ViewProducts.html")

def delete_product(request, product_id):
    user_id_session = request.session.get('user_id')
    if not user_id_session:
        return redirect("login")
    
    try:
        product_to_delete = Product.objects.get(id=product_id)
        product_to_delete.delete()
        messages.success(request, f"Product '{product_to_delete.name}' deleted successfully!")
    except Product.DoesNotExist:
        messages.error(request, "Product not found.")

    return redirect("view_products")

def update_product(request, product_id):
    user_id_session = request.session.get('user_id')
    if not user_id_session:
        return redirect("login")
    
    try:
        product_to_edit = Product.objects.get(id=product_id)
    except Product.DoesNotExist:
        messages.error(request, "Product not found.")
        return redirect("view_products")

    if request.method == "POST":
        name = request.POST.get("name")
        description = request.POST.get("description")
        price = request.POST.get("price")
        stock = request.POST.get("stock")
        available = request.POST.get("available") == 'true'
        size = request.POST.get("size")
        color = request.POST.get("color")
        category = request.POST.get("category")
        status = request.POST.get("status")
        type = request.POST.get("type")

        product_to_edit.name = name
        product_to_edit.description = description
        product_to_edit.price = price
        product_to_edit.stock = stock
        product_to_edit.available = available
        product_to_edit.size = size
        product_to_edit.color = color
        product_to_edit.category = category
        product_to_edit.status = status
        product_to_edit.type = type
        
        
        if 'photo' in request.FILES:
            product_to_edit.photo = request.FILES['Iphoto']

        product_to_edit.save()
        messages.success(request, f"Product '{product_to_edit.name}' updated successfully!")
        return redirect("view_products")
         
    return render(request, "MyAdmin/ViewProducts.html", {"product_to_edit": product_to_edit})

#######Notifications functions ######
def send_notification(request):
    if request.method == "POST":
        user_id = request.POST.get("user_id")
        title = request.POST.get("title")
        message = request.POST.get("message")

        if not user_id or not title or not message:
            messages.error(request, "All fields are required.")
            return redirect("send_notification")

        user = get_object_or_404(CustomUser, id=user_id)

        Notification.objects.create(
            user=user,
            title=title,
            message=message
        )

        messages.success(request, f"Notification sent to {user.first_name} {user.last_name}.")
        return redirect("view_users")

    users = CustomUser.objects.all()
    return render(request, "MyAdmin/ViewUsers", {"users": users}) 


@require_POST
def delete_notification(request, notification_id):
    user_id_session = request.session.get('user_id')
    if not user_id_session:
        return redirect("login")

    try:
        notification_to_delete = Notification.objects.get(id=notification_id)
        notification_to_delete.delete()
        messages.success(request, "Notification deleted successfully!")
    except Notification.DoesNotExist:
        messages.error(request, "Notification not found.")

    return redirect("view_users")


############orders functions #######

#orders functions 
def delete_order(request, order_id):
    order = get_object_or_404(Order, id=order_id)
    order.delete()
    messages.success(request, "Order deleted successfully!")
    return redirect('view_ordersA') 

def view_ordersA(request):
    # Get user from session or request.user
    user_id = request.session.get('user_id')
    if not user_id:
        return redirect("login")
    
    user = get_object_or_404(CustomUser, id=user_id)

    # Get all orders for this user
    orders = Order.objects.all()

    context = {
        "user": user,
        "orders": orders,
    }

    return render(request, "MyAdmin/ViewOrders.html", context)

def edit_order_status(request, order_id):
    order = get_object_or_404(Order, id=order_id)

    if request.method == 'POST':
        new_status = request.POST.get('status')
        if new_status:
            order.status = new_status
            order.save()
            messages.success(request, f"Order #{order.id} status updated to {new_status}!")
    return redirect('view_ordersA')