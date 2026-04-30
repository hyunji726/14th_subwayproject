from django.shortcuts import render, redirect, get_object_or_404
from .models import StoryPost, StoryComment
from .forms import StoryModelForm, CommentForm
from django.core.paginator import Paginator

def stories(request):
    # posts = StoryPost.objects.all().order_by('-created_at')
    return render(request, 'products.html')

def story_list(request):
    stories = StoryPost.objects.all().order_by('-created_at')
    my_paginator = Paginator(stories, 5)
    page_num = request.GET.get('page')
    stories = my_paginator.get_page(page_num)
    return render(request, "story_list.html", {"stories": stories})

def story_detail(request, story_id):
    stories = get_object_or_404(StoryPost, id=story_id)
    comment_form = CommentForm()
    context = {
        'story': stories,
        'comment_form': comment_form
    }
    return render(request, 'story_detail.html', context)

def story_update(request, story_id):
    stories = get_object_or_404(StoryPost, pk=story_id)

    if request.method == 'POST' or request.method == 'FILES':
        form = StoryModelForm(request.POST, instance=stories)
        if form.is_valid():
            form.save()
            return redirect('story_list')
    else:
        form = StoryModelForm(instance=stories)
    return render(request, 'form_create.html', {'form': form})
#게시글 삭제
def story_delete(request, story_id):
    story = StoryPost.objects.get(pk=story_id)
    story.delete()
    return redirect('story_list')

def story_create(request):
    if request.method == 'POST' or request.method == 'FILES':    
        form = StoryModelForm(request.POST, request.FILES) 
        if form.is_valid():       
            # form.save() 
            unfinished_form = form.save(commit=False)
            unfinished_form.author = request.user
            unfinished_form.save()
            return redirect('main') 
    else: # GET 요청일 때
        form = StoryModelForm() 
    return render(request, 'story_create.html', {'form':form})

# blogProject/posts/views.py

# 댓글 작성
def story_create_comment(request, id):
    filled_form = CommentForm(request.POST)
    if filled_form.is_valid():
        finished_form = filled_form.save(commit=False)
        finished_form.article = get_object_or_404(StoryPost, pk=id)
        finished_form.author = request.user
        finished_form.save()
    return redirect('story_detail', id)

# 댓글 수정
def story_update_comment(request, story_id, com_id):
    comment = StoryComment.objects.get(id=com_id)
    
    if request.method == "POST": # 사용자가 수정 후 POST 요청을 보냈을 때
        updated_form = CommentForm(request.POST, instance=comment)
        if updated_form.is_valid():
            updated_form.save()
            return redirect('story_detail', story_id)
    else: # GET 요청일 때
            comment_form = CommentForm(instance=comment)
            context = {'comment_form' : comment_form}
            return render(request, 'comment_update.html', context)
    
# 댓글 삭제
def story_delete_comment(request, story_id, com_id):
    comment = StoryComment.objects.get(id=com_id)
    comment.delete()
    return redirect('story_detail', story_id)