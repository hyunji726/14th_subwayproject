from django.shortcuts import render, redirect, get_object_or_404
from .models import CrowdPost, CrowdComment
from .forms import CrowdModelForm, CommentForm
from django.core.paginator import Paginator

def crowds(request):
    # posts = CrowdPost.objects.all().order_by('-created_at')
    return render(request, 'about.html')

def crowd_list(request):
    crowds = CrowdPost.objects.all().order_by('-created_at')
    my_paginator = Paginator(crowds, 5)
    page_num = request.GET.get('page')
    crowds = my_paginator.get_page(page_num)
    return render(request, "crowd_list.html", {"crowds": crowds})

def crowd_detail(request, crowd_id):
    crowds = get_object_or_404(CrowdPost, id=crowd_id)
    comment_form = CommentForm()
    context = {
        'crowd': crowds,
        'comment_form': comment_form
    }
    return render(request, 'crowd_detail.html', context)

def crowd_update(request, crowd_id):
    crowds = get_object_or_404(CrowdPost, pk=crowd_id)

    if request.method == 'POST' or request.method == 'FILES':
        form = CrowdModelForm(request.POST, instance=crowds, )
        if form.is_valid():
            form.save()
            return redirect('crowd_list')
    else:
        form = CrowdModelForm(instance=crowds)
    return render(request, 'form_create.html', {'form': form})

#게시글 삭제
def crowd_delete(request, crowd_id):
    crowd = CrowdPost.objects.get(pk=crowd_id)
    crowd.delete()
    return redirect('crowd_list')

def crowd_create(request):
    if request.method == 'POST' or request.method == 'FILES':    
        form = CrowdModelForm(request.POST, request.FILES) 
        if form.is_valid():       
            # form.save() 
            unfinished_form = form.save(commit=False)
            unfinished_form.author = request.user
            unfinished_form.save()
            return redirect('main') 
    else: # GET 요청일 때
        form = CrowdModelForm() 
    return render(request, 'crowd_create.html', {'form':form})

# blogProject/posts/views.py

# 댓글 작성
def crowd_create_comment(request, id):
    filled_form = CommentForm(request.POST)
    if filled_form.is_valid():
        finished_form = filled_form.save(commit=False)
        finished_form.article = get_object_or_404(CrowdPost, pk=id)
        finished_form.author = request.user
        finished_form.save()
    return redirect('crowd_detail', id)

# 댓글 수정
def update_comment(request, crowd_id, com_id):
    comment = CrowdComment.objects.get(id=com_id)
    
    if request.method == "POST": # 사용자가 수정 후 POST 요청을 보냈을 때
        updated_form = CommentForm(request.POST, instance=comment)
        if updated_form.is_valid():
            updated_form.save()
            return redirect('crowd_detail', crowd_id)
    else: # GET 요청일 때
            comment_form = CommentForm(instance=comment)
            context = {'comment_form' : comment_form}
            return render(request, 'comment_update.html', context)
# 댓글 삭제
def delete_comment(request, crowd_id, com_id):
    comment = CrowdComment.objects.get(id=com_id)
    comment.delete()
    return redirect('crowd_detail', crowd_id)