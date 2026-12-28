from django.urls import path
from . import views

app_name = 'produto'

urlpatterns = [
    path('', views.ListaProdutos.as_view(), name='lista'),
    # path('<slug>', views.DetalheProduto.as_view(), name='detalhe'),
    path('addcarrinho/', views.AddCarrinho.as_view(), name='addcarrinho'),
    path('carrinho/', views.Carrinho.as_view(), name='carrinho'),
    path('removecart/', views.RemoveCart.as_view(), name='removecart'),
    path('resumodacompra/', views.ResumoDaCompra.as_view(), name='resumodacompra'),
    path('<slug>/', views.DetalheProduto.as_view(), name='detalhe'),
]
