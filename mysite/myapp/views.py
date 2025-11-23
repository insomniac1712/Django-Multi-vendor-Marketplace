from django.shortcuts import render, get_object_or_404,redirect
from django.urls import reverse
from .models import Product,OrderDetail
from django.conf import settings
from django.views.decorators.csrf import csrf_exempt
import razorpay,json
from django.http import JsonResponse, HttpResponseBadRequest,HttpResponseNotFound
from .forms import ProductForm

# Create your views here.
def index(request):
    products = Product.objects.all()
    return render(request,'myapp/index.html',{'products':products})

def detail(request, id):
    product = get_object_or_404(Product, id=id)
    return render(request, 'myapp/detail.html', {
        'product': product,
        'razorpay_key_id': settings.RAZORPAY_KEY_ID,
    })


@csrf_exempt
def create_checkout_session(request, id):
    if request.method != "POST":
        return HttpResponseBadRequest("POST required")
    try:
        data = json.loads(request.body.decode("utf-8"))
        product = Product.objects.get(id=id)
    except (Product.DoesNotExist, json.JSONDecodeError):
        return HttpResponseBadRequest("Invalid product or JSON")
    client = razorpay.Client(auth=(settings.RAZORPAY_KEY_ID, settings.RAZORPAY_KEY_SECRET))
    order = client.order.create({
        "amount": int(product.price * 100),  # paise
        "currency": "INR",
        "receipt": f"order_{product.id}",
        "notes": {"product_name": product.name, "customer_email": data.get("email", "")},
        "payment_capture": 1
    })
    
    OrderDetail.objects.create(
        customer_email=data.get("email", ""),
        product=product,
        amount=order["amount"],
        razorpay_order_id=order["id"],
    )
    
    return JsonResponse({
        "order_id": order["id"],
        "key_id": settings.RAZORPAY_KEY_ID,
        "amount": order["amount"],
        "currency": order["currency"],
        "product_name": product.name
    })
    
    
def payment_success_view(request):
    order_id = request.GET.get('id')  
    if order_id is None:
        return HttpResponseNotFound()

    client = razorpay.Client(auth=(settings.RAZORPAY_KEY_ID, settings.RAZORPAY_KEY_SECRET))
    order = get_object_or_404(OrderDetail, razorpay_order_id=order_id)
    order.has_paid = True
    order.save()
    
    return render(request, 'myapp/payment_success.html', {'order': order})


def payment_failed_view(request):
    return render(request,'myapp/failed.html')

def create_product(request):
    if request.method=='POST':
        product_form = ProductForm(request.POST,request.FILES)
        if product_form.is_valid():
            new_product = product_form.save()
            return redirect('index')
            
    product_form = ProductForm
    return render(request,'myapp/create_product.html',{
        'product_form':product_form
    })
    
def product_edit(request,id):
    product = Product.objects.get(id=id)
    product_form = ProductForm(request.POST or None, request.FILES or None,instance=product)
    if request.method=='POST':
        if product_form.is_valid():
            product_form.save()
            return redirect('index')
    return render(request,'myapp/product_edit.html',{
        'product_form':product_form ,
        'product':product,   
    })
    
def product_delete(request,id):
    product = Product.objects.get(id=id)
    if request.method == 'POST':
        product.delete()
        return redirect('index')
    return render(request,'myapp/delete.html',{'product':product})