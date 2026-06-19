import os
from flask import Flask, request

app = Flask(__name__)

@app.route('/')
def index():
    # استخراج عنوان الـ IP الخاص بالهدف
    user_ip = request.remote_addr
    # استخراج معلومات المتصفح والجهاز
    user_agent = request.headers.get('User-Agent')
    
    # طباعة البيانات في شاشة Termux الخاصة بك
    print(f"\n[!] تم الاتصال!")
    print(f"[+] IP: {user_ip}")
    print(f"[+] Device: {user_agent}\n")
    
    return "<h1>404 Not Found</h1>"

if __name__ == '__main__':
    # تشغيل الأداة على المنفذ 8080
    print("[*] الأداة جاهزة للعمل...")
    app.run(port=8080)
