from django.shortcuts import get_object_or_404, redirect, render
from .models import Commande, Product
from .forms import CommandeForm

# TP 4: List all products
def afficher_produits(request):
    produits = Product.objects.all()
    return render(request, "index.html", {"products": produits})

# TP 5: Search products (with Level 2 ingredient bonus)
def rechercher_produits(request):
    produits = None
    produits_par_ingredient = None
    query = None

    if request.method == "GET":
        query = request.GET.get('search')
        if query:
            produits = Product.objects.filter(Prd_Name__contains=query)
            if not produits.exists():
                produits_par_ingredient = Product.objects.filter(
                    ingredients__Ing_Name__contains=query
                ).distinct()

    return render(request, 'search.html', {
        'products': produits,
        'products_by_ingredient': produits_par_ingredient,
        'query': query
    })

# TP 6: Insert a new order (Commande)
def commander_prd(request):
    if request.method == 'POST':
        form = CommandeForm(request.POST)
        if form.is_valid():
            form.save()
            form = CommandeForm()
            mssg = 'Order submitted. You can enter another one.'
            return render(request, "commande.html", {"form": form, "message": mssg})
    else:
        form = CommandeForm()
        mssg = 'Please fill in all the fields!'

    return render(request, "commande.html", {"form": form, "message": mssg})

def afficher_cmd(request):
    cmds = Commande.objects.all()
    return render(request, "CmdList.html", {"commandes": cmds})

def edit_cmd(request, pk):
    cmd = get_object_or_404(Commande, id=pk)
    if request.method == 'POST':
        form = CommandeForm(request.POST, instance=cmd)
        if form.is_valid():
            form.save()
            return redirect("CmdList")
    else:
        form = CommandeForm(instance=cmd)

    return render(request, 'CmdEdit.html', {"form": form})

def deletecmd(request, id):
    cmd = get_object_or_404(Commande, id=id)
    cmd.delete()
    return redirect("CmdList")