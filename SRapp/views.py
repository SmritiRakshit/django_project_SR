from django.shortcuts import render, redirect, get_object_or_404
from .models import UserProfile, profile_create, productmodel
from django.db.models import Q
# Create your views here.
# page Redirection function
def landingpage(request):
    return render(request, 'index.html')
def next(request):
    return render(request, 'join.html' )
def about(request):
    return render(request, 'about.html' )
def forth(request):
    return render(request, 'forth.html' )
def User_login(request):
    return render(request, 'login.html' )
def home(request):
    return render(request, 'home.html' )
def register(request):
    return render(request, 'register.html')
def header(request):
    return render(request, 'header.html')
def footer(request):
    return render(request, 'footer.html')
def slider(request):
    return render(request, 'ImageSlider.html')



# Logical function
def user_registration(request):
    if request.method == "POST":
        UserProfile.objects.create(
        fname = request.POST.get("name"),
        email = request.POST.get("email"),
        username = request.POST.get("username"),
        passward = request.POST.get("passward")
        )

        return render(request, 'home.html')
    return render(request, 'index.html')

def user_login(request):
    if request.method == "POST":
        username = request.POST.get('username').strip() 
        passward = request.POST.get('passward').strip() 
        try:
            user=UserProfile.objects.get(username=username)
            if user.passward==passward:
                request.session['user_id'] = user.id
                request.session['username'] = user.username
                request.session['name'] = user.name
                return render(request, 'home.html',{'fname': user.fname})
            else:
                 return render(request, 'login.html',{'error': 'wrong password'})

            
        except UserProfile.DoesNotExist:
            return render(request, 'login.html',{'error': 'user doesnot exist'})
    return render(request, 'login.html')

def user_logout(request):
    request.session.flush()
    return redirect('/User_login')

def file_upload(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        image = request.FILES.get('image')
        cv = request.FILES.get('cv')

        profile_create.objects.create(
            name = name,
            image = image,
            cv = cv
        )

        return redirect('/show_data')
    return render(request, register.html)

def show_data(request):
    allprofile = profile_create.objects.all()
    return render(request, 'show_data.html', {'allprofile': allprofile})

#search item
def search_data(request):
    query = request.GET.get('searchdata')
    products = []

    if query:
        products = productmodel.objects.filter(
            Q(pname__icontains=query) | Q(pbrand__icontains=query)
        )

    return render(request, 'home.html', {'products': products, 'query': query})

#edit data
def edit_data(request, id):
    product = get_object_or_404(productmodel, id=id)

    if request.method == "POST":
        product.pname = request.POST.get('pname')
        product.pprice = request.POST.get('pprice')

        product.save()

        return redirect('/home')
    return render(request, 'modify_product.html', {'product': product})

def delete_data(request, id):
    product = get_object_or_404(productmodel, id=id)
    product.delete()

    return redirect('/home')
    
            