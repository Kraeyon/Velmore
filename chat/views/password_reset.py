from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib import messages
from chat.models import UserSecurityQuestion


def password_reset_security(request):
    """Step 1: Enter username to get security question"""
    if request.user.is_authenticated:
        return redirect('chat:homepage')
    
    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        
        try:
            user = User.objects.get(username=username)
            security_q = UserSecurityQuestion.objects.get(user=user)
            
            # Store username in session for next step
            request.session['reset_username'] = username
            return redirect('chat:password_reset_answer')
            
        except User.DoesNotExist:
            messages.error(request, 'Username not found.')
        except UserSecurityQuestion.DoesNotExist:
            messages.error(request, 'No security question set for this account. Please contact support.')
    
    return render(request, 'chat/password_reset_security.html')


def password_reset_answer(request):
    """Step 2: Answer security question"""
    if request.user.is_authenticated:
        return redirect('chat:homepage')
    
    username = request.session.get('reset_username')
    if not username:
        return redirect('chat:password_reset')
    
    try:
        user = User.objects.get(username=username)
        security_q = UserSecurityQuestion.objects.get(user=user)
    except (User.DoesNotExist, UserSecurityQuestion.DoesNotExist):
        return redirect('chat:password_reset')
    
    # Get the question text
    question_text = dict(UserSecurityQuestion.SECURITY_QUESTIONS).get(security_q.question, security_q.question)
    
    if request.method == 'POST':
        answer = request.POST.get('answer', '').strip()
        
        if security_q.check_answer(answer):
            # Answer correct - allow password reset
            request.session['reset_verified'] = True
            return redirect('chat:password_reset_new')
        else:
            messages.error(request, 'Incorrect answer. Please try again.')
    
    return render(request, 'chat/password_reset_answer.html', {
        'username': username,
        'question': question_text
    })


def password_reset_new(request):
    """Step 3: Set new password"""
    if request.user.is_authenticated:
        return redirect('chat:homepage')
    
    username = request.session.get('reset_username')
    verified = request.session.get('reset_verified')
    
    if not username or not verified:
        return redirect('chat:password_reset')
    
    try:
        user = User.objects.get(username=username)
    except User.DoesNotExist:
        return redirect('chat:password_reset')
    
    if request.method == 'POST':
        password1 = request.POST.get('password1', '')
        password2 = request.POST.get('password2', '')
        
        if len(password1) < 8:
            messages.error(request, 'Password must be at least 8 characters.')
        elif password1 != password2:
            messages.error(request, 'Passwords do not match.')
        else:
            user.set_password(password1)
            user.save()
            
            # Clear session
            del request.session['reset_username']
            del request.session['reset_verified']
            
            messages.success(request, 'Password reset successful! You can now login.')
            return redirect('chat:login')
    
    return render(request, 'chat/password_reset_new.html', {'username': username})
