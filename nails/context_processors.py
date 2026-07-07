from .models import sellerregister

def user_role(request):

    seller = None
    is_seller = False

    if request.user.is_authenticated:

        try:
            seller = sellerregister.objects.get(user=request.user)
            is_seller = True

        except sellerregister.DoesNotExist:
            pass

    return {
        'seller': seller,
        'is_seller': is_seller,
    }