from django.shortcuts import render, redirect, get_object_or_404
from .models import Patrimonio
from .form import PatrimonioForm

# Listar patrimônios
def patrimonio_list(request):
    patrimonios = Patrimonio.objects.all()
    return render(request, 'patrimonio_list.html', {'patrimonios': patrimonios})

# Criar novo patrimônio
def patrimonio_create(request):
    if request.method == 'POST':
        form = PatrimonioForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('patrimonio_list')
    else:
        form = PatrimonioForm()
    return render(request, 'patrimonio_form.html', {'form': form})

# Editar patrimônio existente
def patrimonio_update(request, pk):
    patrimonio = get_object_or_404(Patrimonio, pk=pk)
    if request.method == 'POST':
        form = PatrimonioForm(request.POST, instance=patrimonio)
        if form.is_valid():
            form.save()
            return redirect('patrimonio_list')
    else:
        form = PatrimonioForm(instance=patrimonio)
    return render(request, 'patrimonio_form.html', {'form': form})

# Deletar patrimônio
def patrimonio_delete(request, pk):
    patrimonio = get_object_or_404(Patrimonio, pk=pk)
    if request.method == 'POST':
        patrimonio.delete()
        return redirect('patrimonio_list')
    return render(request, 'patrimonio_confirm_delete.html', {'patrimonio': patrimonio})