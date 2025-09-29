from django.shortcuts import render , redirect
from Authentication.models import CustomUser
from Products.models import Product

# Create your views here.
def view_products(request):

    user_id = request.session.get('user_id')
    if not user_id:
        return redirect("login")
    
    user = CustomUser.objects.get(id=user_id)
    TotalProductsInstock=Product.objects.filter(status ='In Stock').count
    TotalProductsOutstock =Product.objects.filter(status ='Out Stock').count
    TotalProducts=Product.objects.all().count()
    products = Product.objects.all()
    categories = ["Clothing", "Books", "Electronics", "Home&garden"]
    context1={"products": products , "user": user , 'TotalProducts':TotalProducts , 'totalProductsInStock' : TotalProductsInstock, 'totalProductsOutStock' : TotalProductsOutstock }
    if user.role == 'admin':
        return render(request, "MyAdmin/ViewProducts.html", context1)
    else:
        return render(request, "Customer/ViewProducts.html", {"products": products , "user": user  , "categories": categories})
    