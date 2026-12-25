from django.shortcuts import render
from django.views.generic.list import ListView
from django.views import View

# Create your views here.

class ListaProdutos(ListView):
    ...

class DetalheProduto(View):
    ...

class AddCarrinho(View):
    ...

class RemoveCart(View):
    ...

class Carrinho(View):
    ...

class Finalizar(View):
    ...