from django.shortcuts import render,redirect, get_object_or_404
from django.contrib.auth.models import User
from django.contrib.auth import authenticate,login,logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from nails.models import *
import razorpay 
from django.conf import settings
from django.views.decorators.csrf import csrf_exempt
import uuid

# Create your views here.
# ================= HOME PAGE =================

def indexpage(request):

    products = addproduct.objects.select_related(
        'seller' 
    ).order_by('?')[:6]

    context = {
        'products' : products
    }

    return render(request, 'index.html', context)


# ================= AUTH PAGE =================

def auth_page(request):

    # ================= LOGIN =================

    if request.method == "POST" and 'login_submit' in request.POST:

        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            login(request, user)

            messages.success(request, "Login Successful")

            # Seller login
            if user is not None:
                login(request, user)
                messages.success(request, "Login Successful")


            # Both customer and seller go to home page
            return redirect('index')

        else:
            messages.error(request, "Invalid Username or Password")
            return redirect('auth_page')

    # ================= USER REGISTER =================

    elif request.method == "POST" and 'user_register' in request.POST:

        full_name = request.POST.get('full_name')
        username = request.POST.get('username')
        email = request.POST.get('email')
        password1 = request.POST.get('password1')
        password2 = request.POST.get('password2')

        # Password check
        if password1 != password2:
            messages.error(request, "Passwords do not match")
            return redirect('auth_page')

        # Username exists
        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists")
            return redirect('auth_page')

        # Email exists
        if User.objects.filter(email=email).exists():
            messages.error(request, "Email already exists")
            return redirect('auth_page')

        # Create User
        user = User.objects.create_user(
            username=username,
            email=email,
            password=password1,
            first_name=full_name
        )

        user.save()

        messages.success(request, "Account Created Successfully. Please Login.")
        return redirect('/auth_page/?login=true')


    # ================= SELLER REGISTER =================

    elif request.method == "POST" and 'seller_register' in request.POST:

        full_name = request.POST.get('full_name')
        username = request.POST.get('username')
        email = request.POST.get('email')
        shop_name = request.POST.get('shop_name')
        business_category = request.POST.get('business_category')

        password1 = request.POST.get('password1')
        password2 = request.POST.get('password2')

        # Password Match
        if password1 != password2:
            messages.error(request, "Passwords do not match")
            return redirect('auth_page')

        # Username exists
        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists")
            return redirect('auth_page')

        # Email exists
        if User.objects.filter(email=email).exists():
            messages.error(request, "Email already exists")
            return redirect('auth_page')

        # Create Django User
        user = User.objects.create_user(
            username=username,
            email=email,
            password=password1,
            first_name=full_name
        )

        user.save()

        # Create Seller Profile
        sellerregister.objects.create(
            user=user,
            full_name=full_name,
            email=email,
            shop_name=shop_name,
            business_category=business_category
        )

        messages.success(request, "Seller Account Created Successfully. Please Login.")
        return redirect('/auth_page/?login=true')

    return render(request, 'login.html')


# ================= DASHBOARD =================

@login_required(login_url='auth_page')
def dashboard(request):

    seller_data = None

    try:
        seller_data = sellerregister.objects.get(user=request.user)
    except sellerregister.DoesNotExist:
        seller_data = None

    context = {
        'seller_data': seller_data
    }

    return render(request, 'dashboard.html', context)


# ================= LOGOUT =================

def user_logout(request):
    logout(request)

    messages.success(request, "Logout Successful")

    return redirect('auth_page')


# ================= OTHER PAGES =================

def header(request):
    return render(request,'header.html')

def footer(request):
    return render(request,'footer.html')

def aboutpage(request):
    return render(request, 'about.html')

def contactpage(request):
    return render(request, 'contact.html')


def addproducts(request):
    return render(request, 'addproduct.html', {
        'hide_auth_buttons': True
    })

@login_required(login_url='auth_page')
def product_data(request):

    if request.method == "POST":

        seller = sellerregister.objects.get(user=request.user)

        product_name = request.POST.get('product_name')
        category = request.POST.get('category')
        category_type = request.POST.get('category_type')
        product_description = request.POST.get('product_description')
        product_quantity = request.POST.get('product_quantity')
        brand_name = request.POST.get('brand_name')
        product_color = request.POST.get('product_color')
        product_price = request.POST.get('product_price')
        product_image = request.FILES.get('product_image')
        product_image2 = request.FILES.get('product_image2')

        insertquery = addproduct(seller=seller,product_name=product_name ,brand_name=brand_name , category=category , category_type=category_type , product_description=product_description ,product_quantity=product_quantity , product_color=product_color , product_price=product_price , product_image=product_image,product_image2=product_image2)

        insertquery.save()
        return redirect('addproducts')
    return render(request,'addproduct.html')

@login_required(login_url='auth_page')
def viewproduct(request):

    seller = sellerregister.objects.get(user=request.user)

    add_product = addproduct.objects.filter(
        seller=seller
    )

    context = {
        "add_pro": add_product
    }

    return render(
        request,
        "viewproduct.html",
        context
    )

@login_required(login_url='auth_page')
def editproduct(request, id):

    seller = sellerregister.objects.get(
        user=request.user
    )

    product = get_object_or_404(
        addproduct,
        id=id,
        seller=seller
    )

    context = {
        "adds": product
    }

    return render(
        request,
        "updateproduct.html",
        context
    )

@login_required(login_url='auth_page')
def updateproduct(request, id):

    seller = sellerregister.objects.get(
        user=request.user
    )

    product = get_object_or_404(
        addproduct,
        id=id,
        seller=seller
    )

    product.product_name = request.POST.get("product_name")
    product.brand_name = request.POST.get("brand_name")
    product.category = request.POST.get("category")
    product.category_type = request.POST.get("category_type")
    product.product_description = request.POST.get("product_description")
    product.product_quantity = request.POST.get("product_quantity")
    product.product_color = request.POST.get("product_color")
    product.product_price = request.POST.get("product_price")

    if request.FILES.get("product_image"):
        product.product_image = request.FILES.get("product_image")

    product.save()

    return redirect("viewproduct")

@login_required(login_url='auth_page')
def deleteproduct(request, id):

    seller = sellerregister.objects.get(
        user=request.user
    )

    product = get_object_or_404(
        addproduct,
        id=id,
        seller=seller
    )

    product.delete()

    return redirect("viewproduct")

def product(request):

    products = addproduct.objects.all().order_by('-id')

    wishlist_products = []

    if request.user.is_authenticated:
        wishlist_products = Wishlist.objects.filter(
            user=request.user
        ).values_list(
            'product_id',
            flat=True
        )

    context = {
        'products': products,
        'wishlist_products': wishlist_products,
    }

    return render(request, 'product.html', context)

def productdetail(request, id):

    product = addproduct.objects.get(id=id)

    wishlist_products = []

    if request.user.is_authenticated:
        wishlist_products = Wishlist.objects.filter(
            user=request.user
        ).values_list(
            'product_id',
            flat=True
        )

    context = {
        'product': product,
        'wishlist_products': wishlist_products
    }

    return render(
        request,
        'productdetail.html',
        context
    )

@login_required(login_url='auth_page')
def add_to_cart(request, id):

    product = get_object_or_404(addproduct, id=id)

    quantity = int(request.POST.get('quantity', 1))

    cart_item = Cart.objects.filter(
        user=request.user,
        product=product
    ).first()

    if cart_item:
        cart_item.quantity += quantity
        cart_item.save()

    else:
        Cart.objects.create(
            user=request.user,
            product=product,
            quantity=quantity
        )

    messages.success(request, "Product added to cart")

    return redirect('cart')

@login_required(login_url='auth_page')
def cart_page(request):

    cart_items = Cart.objects.filter(
        user=request.user
    )

    total = 0

    for item in cart_items:
        total += item.product.product_price * item.quantity

    context = {
        'cart_items': cart_items,
        'total': total
    }

    return render(
        request,
        'add_to_cart.html',
        context
    )


@login_required(login_url='auth_page')
def remove_cart(request, id):

    cart_item = get_object_or_404(
        Cart,
        id=id,
        user=request.user
    )

    if cart_item.quantity > 1:
        cart_item.quantity -= 1
        cart_item.save()

    else:
        cart_item.delete()

    return redirect('cart')

@login_required(login_url='auth_page')
def increase_cart(request, id):

    cart_item = get_object_or_404(
        Cart,
        id=id,
        user=request.user
    )

    cart_item.quantity += 1
    cart_item.save()

    return redirect('cart')

@login_required
def addtowishlist(request, id):

    product = get_object_or_404(
        addproduct,
        id=id
    )

    wishlist_item = Wishlist.objects.filter(
        user=request.user,
        product=product
    )

    if wishlist_item.exists():
        wishlist_item.delete()
    else:
        Wishlist.objects.create(
            user=request.user,
            product=product
        )

    return redirect('wishlist')

@login_required
def wishlist(request):

    wishlist_items = Wishlist.objects.filter(
        user=request.user
    )

    return render(
        request,
        'wishlist.html',
        {
            'wishlist_items': wishlist_items
        }
    )

@login_required
def removewishlist(request, id):

    item = get_object_or_404(
        Wishlist,
        id=id,
        user=request.user
    )

    item.delete()

    return redirect('wishlist')

@login_required(login_url='auth_page')
def checkout_page(request):

    buy_now_product = request.session.get(
        'buy_now_product'
    )

    if buy_now_product:

        product = get_object_or_404(
            addproduct,
            id=buy_now_product
        )

        quantity = request.session.get("buy_now_quantity", 1)

        cart_items = [{
        "product": product,
        "quantity": quantity
}]

        total = product.product_price * quantity
    else:

        cart_items = Cart.objects.filter(
            user=request.user
        )

        total = 0

        for item in cart_items:
            total += item.product.product_price * item.quantity

    context = {
        'cart_items': cart_items,
        'total': total,
        'user': request.user
    }

    return render(
        request,
        'checkout.html',
        context
    )

@login_required(login_url='auth_page')
def buy_now(request, id):

    quantity = int(request.POST.get("quantity", 1))

    request.session["buy_now_product"] = id
    request.session["buy_now_quantity"] = quantity

    return redirect("checkout")

@login_required(login_url='auth_page')
def checkout_from_cart(request):

    request.session.pop(
        'buy_now_product',
        None
    )

    return redirect('checkout')

@login_required(login_url='auth_page')
def save_checkout_data(request):

    if request.method == "POST":

        request.session['customer_name'] = request.POST.get(
            'customer_name'
        )

        request.session['email'] = request.POST.get(
            'email'
        )

        request.session['phone'] = request.POST.get(
            'phone'
        )

        request.session['address'] = request.POST.get(
            'address'
        )

        return redirect('proceed_payment')

    return redirect('checkout')


@login_required(login_url='auth_page')
def place_cod_order(request):

    buy_now_product = request.session.get(
        'buy_now_product'
    )

    order = Order.objects.create(

        user=request.user,

        order_id=f"VLR-{uuid.uuid4().hex[:8].upper()}",

        razorpay_order_id=f"COD-{uuid.uuid4().hex[:10]}",

        amount=0,

        payment_method="COD",

        status="Confirmed",

        customer_name=request.session.get(
            'customer_name'
        ),

        email=request.session.get(
            'email'
        ),

        phone=request.session.get(
            'phone'
        ),

        address=request.session.get(
            'address'
        )
    )

    total = 0

    # BUY NOW FLOW
    if buy_now_product:

        product = get_object_or_404(
            addproduct,
            id=buy_now_product
        )

        quantity = request.session.get("buy_now_quantity", 1)

        OrderItem.objects.create(

    order=order,

    product=product,

    quantity=quantity,

    price=product.product_price
)

        total = product.product_price * quantity

        request.session.pop("buy_now_product", None)
        request.session.pop("buy_now_quantity", None)

    # CART FLOW
    else:

        cart_items = Cart.objects.filter(
            user=request.user
        )

        for item in cart_items:

            OrderItem.objects.create(

                order=order,

                product=item.product,

                quantity=item.quantity,

                price=item.product.product_price
            )

            total += (
                item.product.product_price
                * item.quantity
            )

        cart_items.delete()

    order.amount = total
    order.save()

    return redirect(
        'order_confirmation',
        order.id
    )

@login_required(login_url='auth_page')
def order_confirmation(request, id):

    order = get_object_or_404(
        Order,
        id=id
    )

    items = OrderItem.objects.filter(
        order=order
    )

    for item in items:
        item.total_price = item.price * item.quantity

    context = {
        'order': order,
        'items': items
    }

    return render(
        request,
        'order_confirmation.html',
        context
    )

@login_required(login_url='auth_page')
def proceed_payment(request):

    buy_now_product = request.session.get(
        'buy_now_product'
    )

    if buy_now_product:

        product = get_object_or_404(
            addproduct,
            id=buy_now_product
        )

        quantity = request.session.get("buy_now_quantity", 1)

        cart_items = [{
          "product": product,
         "quantity": quantity
}]

        total = product.product_price * quantity

    else:

        cart_items = Cart.objects.filter(
            user=request.user
        )

        total = 0

        for item in cart_items:
            total += item.product.product_price * item.quantity

    context = {
        'cart_items': cart_items,
        'total': total
    }

    return render(
        request,
        "proceed_to_payment.html",
        context
    )

@login_required(login_url='auth_page')
def razorpay_payment(request):

    buy_now_product = request.session.get(
        'buy_now_product'
    )

    if buy_now_product:

        product = get_object_or_404(
            addproduct,
            id=buy_now_product
        )

        quantity = request.session.get("buy_now_quantity", 1)

        total = product.product_price * quantity
        print("Product Name:", product.product_name)
        print("Product Price:", product.product_price)
        print("Total:", total)

    else:

        cart_items = Cart.objects.filter(
            user=request.user
        )

        total = 0

        for item in cart_items:
            total += (
                item.product.product_price
                * item.quantity
            )

    client = razorpay.Client(
        auth=(
            settings.RAZORPAY_KEY_ID,
            settings.RAZORPAY_KEY_SECRET
        )
    )

    payment = client.order.create({
        "amount": int(total * 100),
        "currency": "INR",
        "receipt": f"VELOURA_{request.user.id}"
    })

    Order.objects.create(
        user=request.user,
        razorpay_order_id=payment['id'],
        order_id=f"VLR-{uuid.uuid4().hex[:8].upper()}",
        amount=total,
        status="Pending",
        customer_name=request.session.get('customer_name'),
        email=request.session.get('email'),
        phone=request.session.get('phone'),
        address=request.session.get('address'),
        payment_method="Razorpay"
    )

    return render(
        request,
        'razorpay_payment.html',
        {
            'payment': payment,
            'total': total,
            'razorpay_key': settings.RAZORPAY_KEY_ID
        }
    )


@csrf_exempt
def payment_success(request):

    print("================================")
    print("PAYMENT SUCCESS HIT")
    print("METHOD:", request.method)
    print("POST DATA:", request.POST)
    print("================================")

    if request.method == "POST":

        payment_id = request.POST.get("razorpay_payment_id")
        razorpay_order_id = request.POST.get("razorpay_order_id")

        print("PAYMENT ID:", payment_id)
        print("ORDER ID:", razorpay_order_id)

        order = Order.objects.get(
            razorpay_order_id=razorpay_order_id
        )

        order.status = "Paid"
        order.razorpay_payment_id = payment_id

        if not order.order_id:
            order.order_id = f"VLR-{uuid.uuid4().hex[:8].upper()}"

        order.save()

        buy_now_product = request.session.get("buy_now_product")

        # ================= BUY NOW =================
        if buy_now_product:

            product = get_object_or_404(
                addproduct,
                id=buy_now_product
            )

            quantity = request.session.get(
                "buy_now_quantity",
                1
            )

            if not OrderItem.objects.filter(
                order=order,
                product=product
            ).exists():

                OrderItem.objects.create(
                    order=order,
                    product=product,
                    quantity=quantity,
                    price=product.product_price
                )

            request.session.pop("buy_now_product", None) 
            request.session.pop("buy_now_quantity", None)

        # ================= CART =================
        else:

            cart_items = Cart.objects.filter(
                user=order.user
            )

            for item in cart_items:

                if not OrderItem.objects.filter(
                    order=order,
                    product=item.product
                ).exists():

                    OrderItem.objects.create(
                        order=order,
                        product=item.product,
                        quantity=item.quantity,
                        price=item.product.product_price
                    )

            cart_items.delete()

        return redirect(
            "order_confirmation",
            order.id
        )

    return redirect("cart")