import hashlib
import os
from datetime import datetime
import json
from django.http import JsonResponse, HttpResponse
from .models import *
import random
import string
from openpyxl import Workbook

def mdd5(password):
    # 创建一个 MD5 加密对象
    md5 = hashlib.md5()

    # 更新加密对象的内容（通常是字节数据）
    md5.update(password.encode('utf-8'))

    # 获取 MD5 加密后的结果
    return md5.hexdigest()


def login_html(request):
    if request.method == 'POST':
        # 获取POST请求中的参数
        data = json.loads(request.body)
        username = data.get('username')
        password = data.get('password')

        try:
            # 尝试从数据库中获取用户数据
            user = User.objects.get(username=username)
            # 验证用户密码是否匹配
            if user.password == mdd5(password):
                # 登录成功，重定向到主页面
                return JsonResponse({'code': 200, 'message': '登录成功'})
            else:
                # 密码不正确，显示错误消息
                return JsonResponse({'code': 400, 'message': '密码不正确'})

        except:
            # 用户不存在，显示错误消息
            return JsonResponse({'code': 400, 'message': '用户名不存在'})


def register_html(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        username = data.get('username')
        password = data.get('password')

        if not username or not password:
            return JsonResponse({'code': 400, 'message': '用户名或密码不能为空'})

        if User.objects.filter(username=username).exists():
            return JsonResponse({'code': 400, 'message': '用户名存在'})
            # 检查ID是否在Order表中存在
        User.objects.create(username=username, password=mdd5(password), )
        return JsonResponse({'code': 200, 'message': '注册成功'})


def upload_html(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        coordinates = data.get('coordinates', [])

        if len(coordinates) > 0:
            day = datetime.now()  # 在循环外计算时间
            info_objects = []  # 创建一个列表来存储 Info 对象

            # 构建 Info 对象列表
            for coordinate in coordinates:
                x = coordinate['x']
                y = coordinate['y']
                z = coordinate['z']
                info_objects.append(Info(x=x, y=y, z=z, dayTime=day))

            # 使用 bulk_create 批量插入
            Info.objects.bulk_create(info_objects)

            return JsonResponse({'code': 200, 'message': 'Data uploaded successfully.'})
    return JsonResponse({'code': 400, 'message': 'Data upload failed.'})




def generate_share_link():
    """生成一个随机分享链接"""
    return ''.join(random.choices(string.ascii_letters + string.digits, k=10))


def share_coordinates(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        coordinates = data.get('coordinates', [])

        if not coordinates:
            return JsonResponse({'error': 'No coordinates provided'}, status=400)

        # 生成一个唯一的分享链接
        share_link = generate_share_link()

        # 生成Excel文件并返回文件路径
        file_path = generate_excel_file(coordinates, share_link)


        ShareLink.objects.create(share_link=share_link, file_path=file_path,)

        # 返回分享链接（用于下载文件）
        return JsonResponse({'link': f'/download/{share_link}'})
    else:
        return JsonResponse({'error': 'Invalid request method'}, status=405)


def generate_excel_file(coordinates, share_link):
    """生成 Excel 文件并返回文件路径"""
    wb = Workbook()
    ws = wb.active
    ws.title = "Coordinates"

    # 添加表头
    ws.append(['X', 'Y', 'Z'])

    # 写入坐标数据到 Excel
    for coord in coordinates:
        ws.append([coord['x'], coord['y'], coord['z']])

    # 将 Excel 文件保存到本地
    file_directory = 'generated_excel_files'  # 定义文件存储目录
    os.makedirs(file_directory, exist_ok=True)
    file_path = os.path.join(file_directory, f'{share_link}.xlsx')
    wb.save(file_path)

    return file_path


def download_excel(request, share_link):
    """提供Excel文件的下载功能"""
    try:
        share_link_obj = ShareLink.objects.get(share_link=share_link)

        if not os.path.exists(share_link_obj.file_path):
            return JsonResponse({'error': 'File not found'}, status=404)

        with open(share_link_obj.file_path, 'rb') as fh:
            response = HttpResponse(fh.read(),
                                    content_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet")
            response['Content-Disposition'] = f'attachment; filename={os.path.basename(share_link_obj.file_path)}'
            return response
    except ShareLink.DoesNotExist:
        return JsonResponse({'error': 'Invalid or expired share link'}, status=404)