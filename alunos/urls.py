from django.urls import path

from .views import alunos_list, alunos_lista, alunos_novo, alunos_detalhe
app_name = 'alunos'

urlpatterns = [
    path('', alunos_list, name='list'),
    path('lista/', alunos_lista, name='lista'),
    path('novo/', alunos_novo, name='nome'),
    path('detalhe/', alunos_detalhe, name='detalhe'),
]