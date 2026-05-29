from django.http import JsonResponse
from django.views.decorators.http import require_http_methods
from .models import Post
import json

def _post_to_dict(post):
    return {
        'id': post.id,
        'writer': post.writer,
        'title': post.title,
        'content': post.content,
        'created': post.created,
    }

@require_http_methods(["GET", "DELETE"])
def post_detail(request, post_id):
    try:
        post = Post.objects.get(pk=post_id)
    except Post.DoesNotExist:
        return JsonResponse(
            {'status': 404, 'message': '해당 방명록을 찾을 수 없습니다.'},
            status=404,
        )

    if request.method == "GET":
        return JsonResponse(
            {
                'status': 200,
                'message': '방명록 단일 조회 성공',
                'data': _post_to_dict(post),
            }
        )

    if request.method == "DELETE":
        try:
            body = json.loads(request.body.decode('utf-8') or '{}')
        except json.JSONDecodeError:
            return JsonResponse(
                {'status': 400, 'message': '필수 입력값이 누락되었습니다.'},
                status=400,
            )

        password = body.get('password')
        if not password:
            return JsonResponse(
                {'status': 400, 'message': '필수 입력값이 누락되었습니다.'},
                status=400,
            )

        if password != post.password:
            return JsonResponse(
                {'status': 400, 'message': '비밀번호가 일치하지 않습니다.'},
                status=400,
            )

        post.delete()
        return JsonResponse(
            {
                'status': 200,
                'message': '방명록 삭제 성공',
            }
        )


@require_http_methods(["POST", "GET"])
def post_list(request):
    if request.method == "POST":
        try:
            body = json.loads(request.body.decode('utf-8') or '{}')
        except json.JSONDecodeError:
            return JsonResponse(
                {'status': 400, 'message': '필수 입력값이 누락되었습니다.'},
                status=400,
            )

        writer = body.get('writer')
        title = body.get('title')
        content = body.get('content')
        password = body.get('password')

        if not writer or not title or not content or not password:
            return JsonResponse(
                {'status': 400, 'message': '필수 입력값이 누락되었습니다.'},
                status=400,
            )

        if len(password) < 4:
            return JsonResponse(
                {'status': 400, 'message': '비밀번호는 4자 이상이어야 합니다.'},
                status=400,
            )

        new_post = Post.objects.create(
            writer=writer,
            password=password,
            title=title,
            content=content,
        )

        return JsonResponse(
            {
                'status': 201,
                'message': '방명록 작성 성공',
                'data': _post_to_dict(new_post),
            },
            status=201,
        )

    posts = Post.objects.all()
    posts_json = [_post_to_dict(post) for post in posts]

    return JsonResponse(
        {
            'status': 200,
            'message': '방명록 목록 조회 성공',
            'data': posts_json,
        }
    )
    
    
