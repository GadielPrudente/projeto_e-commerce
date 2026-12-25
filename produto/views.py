from django.shortcuts import render
from django.views.generic.list import ListView
from django.views import View
from . import models

# Create your views here.

class ListaProdutos(ListView):
    model = models.Produto
    template_name = 'produto/lista.html'
    context_object_name = 'produtos'
    paginate_by = 10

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