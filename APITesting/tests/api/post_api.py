from payload.post_payload import *
from utils.api_client import *

def get_all_posts():
    response = send_get_request(
        endpoint = "/posts"
    )
    return response

def get_post_by_id(post_id:int):
    response = send_get_request(
        endpoint = f"/posts/{post_id}"
    )

    return response

def get_post_comments_by_id(post_id:int):
    response = send_get_request(
        endpoint = f"/posts/{post_id}/comments"
    )

    return response

def get_post_comments_by_param_id(post_id:int):
    response = send_get_request(
        endpoint = "/comments",
        params = {
            "postId":post_id
        }
    )

    return response

def post_new_post():
    payload = new_post_payload()
    headers = {
        "Content-Type": "application/json"
    }

    response = send_post_request(
        endpoint = "/posts",
        payload = payload,
        headers = headers
    )

    return response

def put_post_update(post_id:int):
    payload = new_post_payload()
    headers = {
        "Content-Type": "application/json"
    }

    response = send_put_request(
        endpoint = f"/posts/{post_id}",
        payload = payload,
        headers = headers
    )

    return response

def patch_post_update(post_id:int):
    payload = patch_post_payload()
    headers = {
        "Content-Type": "application/json"
    }

    response = send_patch_request(
        endpoint = f"/posts/{post_id}",
        payload = payload,
        headers = headers
    )

    return response

def delete_post_update(post_id:int):
    response = send_delete_request(
        endpoint = f"/posts/{post_id}"
    )

    return response