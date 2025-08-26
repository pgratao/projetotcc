from django.shortcuts import render, redirect, get_object_or_404
from django.utils import timezone
from .models import Patrimonio, Ambiente, Movimentacao
from .forms import PatrimonioForm, AmbienteForm, MovimentacaoForm

# ------------------ Patrimônio ------------------
def patrimonio_list(request):
    patrimonios = Patrimonio.objects.all().order_by('numero_patrimonio')
    return render(request, 'patrimonio/patrimonio_list.html', {'patrimonios': patrimonios})

def patrimonio_create(request):
    if request.method == 'POST':
        form = PatrimonioForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('patrimonio_list')
    else:
        form = PatrimonioForm()
    return render(request, 'patrimonio/patrimonio_form.html', {'form': form})

def patrimonio_update(request, pk):
    patrimonio = get_object_or_404(Patrimonio, pk=pk)
    if request.method == 'POST':
        form = PatrimonioForm(request.POST, instance=patrimonio)
        if form.is_valid():
            form.save()
            return redirect('patrimonio_list')
    else:
        form = PatrimonioForm(instance=patrimonio)
    return render(request, 'patrimonio/patrimonio_form.html', {'form': form})

def patrimonio_delete(request, pk):
    patrimonio = get_object_or_404(Patrimonio, pk=pk)
    if request.method == 'POST':
        patrimonio.delete()
        return redirect('patrimonio_list')
    return render(request, 'patrimonio/patrimonio_confirm_delete.html', {'patrimonio': patrimonio})


# ------------------ Ambiente ------------------
def ambiente_list(request):
    ambientes = Ambiente.objects.all()
    return render(request, 'ambiente/ambiente_list.html', {'ambientes': ambientes})

def ambiente_create(request):
    if request.method == 'POST':
        form = AmbienteForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('ambiente_list')
    else:
        form = AmbienteForm()
    return render(request, 'ambiente/ambiente_form.html', {'form': form})

def ambiente_update(request, pk):
    ambiente = get_object_or_404(Ambiente, pk=pk)
    if request.method == 'POST':
        form = AmbienteForm(request.POST, instance=ambiente)
        if form.is_valid():
            form.save()
            return redirect('ambiente_list')
    else:
        form = AmbienteForm(instance=ambiente)
    return render(request, 'ambiente/ambiente_form.html', {'form': form})

def ambiente_delete(request, pk):
    ambiente = get_object_or_404(Ambiente, pk=pk)
    if request.method == 'POST':
        ambiente.delete()
        return redirect('ambiente_list')
    return render(request, 'ambiente/ambiente_confirm_delete.html', {'ambiente': ambiente})


# ------------------ Movimentação ------------------
def movimentacao_list(request):
    movimentacoes = Movimentacao.objects.all()
    return render(request, 'movimentacao/movimentacao_list.html', {'movimentacoes': movimentacoes})

def movimentacao_create(request):
    if request.method == 'POST':
        form = MovimentacaoForm(request.POST)
        if form.is_valid():
            movimentacao = form.save(commit=False)
            movimentacao.data = timezone.now().date()  # data atual
            movimentacao.save()
            return redirect('movimentacao_list')
    else:
        form = MovimentacaoForm()
    return render(request, 'movimentacao/movimentacao_form.html', {'form': form})

def movimentacao_update(request, pk):
    movimentacao = get_object_or_404(Movimentacao, pk=pk)
    if request.method == 'POST':
        form = MovimentacaoForm(request.POST, instance=movimentacao)
        if form.is_valid():
            movimentacao = form.save(commit=False)
            movimentacao.data = timezone.now().date()  # atualiza para a data atual
            movimentacao.save()
            return redirect('movimentacao_list')
    else:
        form = MovimentacaoForm(instance=movimentacao)
    return render(request, 'movimentacao/movimentacao_form.html', {'form': form})

def movimentacao_delete(request, pk):
    movimentacao = get_object_or_404(Movimentacao, pk=pk)
    if request.method == 'POST':
        movimentacao.delete()
        return redirect('movimentacao_list')
    return render(request, 'movimentacao/movimentacao_confirm_delete.html', {'movimentacao': movimentacao})