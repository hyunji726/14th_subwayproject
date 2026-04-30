from django.shortcuts import render, redirect, get_object_or_404
from .models import VillainPost, VillainComment
from .forms import VillainModelForm, CommentForm
from django.core.paginator import Paginator

def villains(request):
    # posts = VillainPost.objects.all().order_by('-created_at')
    return render(request, 'store.html')

def villain_list(request):
    villains = VillainPost.objects.all().order_by('-created_at')
    my_paginator = Paginator(villains, 5)
    page_num = request.GET.get('page')
    villains = my_paginator.get_page(page_num)
    return render(request, "villain_list.html", {"villains": villains})

def villain_detail(request, villain_id):
    villains = get_object_or_404(VillainPost, id=villain_id)
    comment_form = CommentForm()
    
    context = {
        'villain': villains,
        'comment_form': comment_form
    }
    return render(request, 'villain_detail.html', context)

def villain_update(request, villain_id):
    villains = get_object_or_404(VillainPost, pk=villain_id)

    if request.method == 'POST' or request.method == 'FILES':
        form = VillainModelForm(request.POST, instance=villains)
        if form.is_valid():
            form.save()
            return redirect('villain_list')
    else:
        form = VillainModelForm(instance=villains)

    return render(request, 'form_create.html', {'form': form})
#게시글 삭제
def villain_delete(request, villain_id):
    villain = VillainPost.objects.get(pk=villain_id)
    villain.delete()
    return redirect('villain_list')

def villain_create(request):
    if request.method == 'POST' or request.method == 'FILES':    
        form = VillainModelForm(request.POST, request.FILES) 
        if form.is_valid():       
            # form.save() 
            unfinished_form = form.save(commit=False)
            unfinished_form.author = request.user
            unfinished_form.save()
            return redirect('main') 
    else: # GET 요청일 때
        form = VillainModelForm() 
    return render(request, 'villain_create.html', {'form':form})

# 댓글 작성
def villain_create_comment(request, id):
    filled_form = CommentForm(request.POST)
    if filled_form.is_valid():
        finished_form = filled_form.save(commit=False)
        finished_form.article = get_object_or_404(VillainPost, pk=id)
        finished_form.author = request.user
        finished_form.save()
    return redirect('villain_detail', id)

# 댓글 수정
def villain_update_comment(request, villain_id, com_id):
    comment = VillainComment.objects.get(id=com_id)
    
    if request.method == "POST": # 사용자가 수정 후 POST 요청을 보냈을 때
        updated_form = CommentForm(request.POST, instance=comment)
        if updated_form.is_valid():
            updated_form.save()
            return redirect('villain_detail', villain_id)
    else: # GET 요청일 때
            comment_form = CommentForm(instance=comment)
            context = {'comment_form' : comment_form}
            return render(request, 'comment_update.html', context)
    
# 댓글 삭제
def villain_delete_comment(request, villain_id, com_id):
    comment = VillainComment.objects.get(id=com_id)
    comment.delete()
    return redirect('villain_detail', villain_id)