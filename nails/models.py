from django.db import models
from django.contrib.auth.models import User

class sellerregister(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    full_name = models.CharField(max_length=255)
    email = models.EmailField()
    shop_name = models.CharField(max_length=255)
    business_category = models.CharField(max_length=255)

    def __str__(self):
        return self.shop_name
    

class addproduct(models.Model):
    seller = models.ForeignKey(
           sellerregister,
           on_delete=models.CASCADE,
           null=True,
           blank=True
      )

    product_name = models.CharField(max_length=255)
    brand_name = models.CharField(max_length=255)
    category = models.CharField(max_length=255)
    category_type = models.CharField(max_length=244)
    product_description = models.TextField()
    product_quantity = models.IntegerField()
    product_color = models.CharField(max_length=255)
    product_price = models.IntegerField()
    product_image = models.ImageField(upload_to="addproduct/")
    product_image2 = models.ImageField(
        upload_to='addproduct/',
        blank=True,
        null=True
    )

class Cart(models.Model):

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    product = models.ForeignKey(
        addproduct,
        on_delete=models.CASCADE
    )

    quantity = models.PositiveIntegerField(
        default=1
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return f"{self.user.username} - {self.product.product_name}"
    
class Wishlist(models.Model):

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    product = models.ForeignKey(
        addproduct,
        on_delete=models.CASCADE
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    class Meta:
        unique_together = ('user', 'product')

    def __str__(self):
        return f"{self.user.username} - {self.product.product_name}"
    
class Order(models.Model):

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    razorpay_order_id = models.CharField(
        max_length=200,
        unique=True
    )

    razorpay_payment_id = models.CharField(
        max_length=200,
        blank=True,
        null=True
    )

    amount = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    status = models.CharField(
        max_length=20,
        default='Pending'
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    customer_name = models.CharField(
    max_length=255,
    blank=True,
    null=True
)

    email = models.EmailField(
    blank=True,
    null=True
)

    phone = models.CharField(
    max_length=20,
    blank=True,
    null=True
)

    address = models.TextField(
    blank=True,
    null=True
)

    payment_method = models.CharField(
    max_length=20,
    default='Razorpay'
)

    order_id = models.CharField(
    max_length=100,
    unique=True,
    blank=True,
    null=True
)

    def __str__(self):
        return self.razorpay_order_id

class OrderItem(models.Model):

    order = models.ForeignKey(
        Order,
        on_delete=models.CASCADE
    )

    product = models.ForeignKey(
        addproduct,
        on_delete=models.CASCADE
    )

    quantity = models.PositiveIntegerField()

    price = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    def __str__(self):
        return self.product.product_name