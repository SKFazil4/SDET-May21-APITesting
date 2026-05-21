def validate_post_response(post:dict, post_id:int|None = None):
    post_validation = {
        "userId":int,
        "id":int,
        "title":str,
        "body":str
    }

    if post_id:
        assert post["id"] == post_id

    assert isinstance(post,dict)

    for key, val in post.items():
        assert key in post
        assert isinstance(val, post_validation[key])

def validate_posts_response(posts:list):
    assert isinstance(posts, list)

    for post in posts:
        validate_post_response(post)

def validate_post_comment_response(comment:dict):
    comment_validation = {
        "postId": int,
        "id": int,
        "name": str,
        "email": str,
        "body": str
    }

    for key, val in comment.items():
        assert key in comment_validation
        assert isinstance(val, comment_validation[key])

def validate_post_comments_response(post:list, post_id:int):
    assert isinstance(post, list)

    for comment in post:
        assert comment["postId"] == post_id
        validate_post_comment_response(comment)
