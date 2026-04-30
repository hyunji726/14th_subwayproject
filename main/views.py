from django.shortcuts import render, redirect
from villains.forms import VillainModelForm
from crowds.forms import CrowdModelForm
from stories.forms import StoryModelForm

# 메인
def main(request):
    return render(request, 'index.html')


# ------------------ 군중 ------------------
def crowd_list(request):
    return render(request, 'about.html')

def create_crowd(request):
    if request.method == 'POST':
        form = CrowdModelForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('main')   # 메인으로 돌아감
    else:
        form = CrowdModelForm()

    return render(request, 'form_create.html', {'form': form})


# ------------------ 빌런 ------------------
def villain_list(request):
    return render(request, 'store.html')

def create_villain(request):
    if request.method == 'POST':
        form = VillainModelForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('main')
    else:
        form = VillainModelForm()

    return render(request, 'form_create.html', {'form': form})


# ------------------ 스토리 ------------------
def story_list(request):
    return render(request, 'products.html')

def create_story(request):
    if request.method == 'POST':
        form = StoryModelForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('main')
    else:
        form = StoryModelForm()

    return render(request, 'form_create.html', {'form': form})