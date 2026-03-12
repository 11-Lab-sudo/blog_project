from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib import auth
from django.contrib.auth.decorators import login_required


# ==============================
# 用户注册
# ==============================
def register(request):

    if request.method == "POST":

        username = request.POST.get("username")
        password = request.POST.get("password")
        password2 = request.POST.get("password2")

        # 判断两次密码是否一致
        if password != password2:
            return render(request, "accounts/register.html", {
                "error": "两次密码不一致"
            })

        # 判断用户名是否存在
        if User.objects.filter(username=username).exists():
            return render(request, "accounts/register.html", {
                "error": "用户名已存在"
            })

        # 创建用户
        user = User.objects.create_user(
            username=username,
            password=password
        )

        user.save()

        return redirect("login")

    return render(request, "accounts/register.html")


# ==============================
# 用户登录
# ==============================
def user_login(request):

    if request.method == "POST":

        username = request.POST.get("username")
        password = request.POST.get("password")

        user = auth.authenticate(
            username=username,
            password=password
        )

        if user is not None:
            auth.login(request, user)
            return redirect("/")  # 登录成功跳首页
        else:
            return render(request, "accounts/login.html", {
                "error": "用户名或密码错误"
            })

    return render(request, "accounts/login.html")


# ==============================
# 用户退出
# ==============================
@login_required
def user_logout(request):

    auth.logout(request)
    return redirect("/")