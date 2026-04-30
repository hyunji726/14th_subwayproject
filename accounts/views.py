# accounts/views.py
from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login as auth_login, logout as auth_logout

def signup(request):
    if request.method=='POST':
        if request.POST['password'] == request.POST['repeat']:
            # 🔥 추가 (중복 체크)
            if User.objects.filter(username=request.POST['username']).exists():
                return render(request, 'signup.html', {'error': '이미 존재하는 아이디'})
            
            new_user = User.objects.create_user(
				username=request.POST['username'], 
				password=request.POST['password'])
								
            print('회원가입 성공')
            return redirect('main')
        
        # 🔥 추가 (비밀번호 틀릴 때)
        else:
            return render(request, 'signup.html', {'error': '비밀번호 불일치'})

    else :
		    return render(request, 'signup.html')
    
def login(request):
    if request.method=='POST':
        username=request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password = password)
        if user is not None:
            auth_login(request, user)
            print('로그인 성공')
            return redirect('main')
        else: 
            error_message = "아이디 또는 비밀번호가 잘못되었습니다."  # 에러 메시지 설정
            return render(request, 'login.html', {'error_message': error_message})
    else:
        return render(request, 'login.html')
    
def logout(request):
    auth_logout(request)
    print('로그아웃 성공')
    return redirect('main')