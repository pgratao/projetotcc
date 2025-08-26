from django.urls import path
from . import views

urlpatterns = [
    # Patrimônio
    path('patrimonios/', views.patrimonio_list, name='patrimonio_list'),
    path('patrimonios/novo/', views.patrimonio_create, name='patrimonio_create'),
    path('patrimonios/<int:pk>/editar/', views.patrimonio_update, name='patrimonio_update'),
    path('patrimonios/<int:pk>/excluir/', views.patrimonio_delete, name='patrimonio_delete'),

    # Ambiente
    path('ambientes/', views.ambiente_list, name='ambiente_list'),
    path('ambientes/novo/', views.ambiente_create, name='ambiente_create'),
    path('ambientes/<int:pk>/editar/', views.ambiente_update, name='ambiente_update'),
    path('ambientes/<int:pk>/excluir/', views.ambiente_delete, name='ambiente_delete'),

    # Movimentação
    path('movimentacoes/', views.movimentacao_list, name='movimentacao_list'),
    path('movimentacoes/novo/', views.movimentacao_create, name='movimentacao_create'),
    path('movimentacoes/<int:pk>/editar/', views.movimentacao_update, name='movimentacao_update'),
    path('movimentacoes/<int:pk>/excluir/', views.movimentacao_delete, name='movimentacao_delete'),
]