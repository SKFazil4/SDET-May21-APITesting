import pytest

from utils.common import *
from validator.post_validator import *
from api.post_api import *

class TestPostsAPI:
    def test_get_all_posts(self):
        response = get_all_posts()
        assert response.status_code == 200
        validate_posts_response(response.json())


    def test_get_post_by_id(self):
        response = get_post_by_id(POST_ID)
        assert response.status_code == 200
        validate_post_response(response.json())


    def test_get_post_comments_by_id(self):
        response = get_post_comments_by_id(POST_ID)
        assert response.status_code == 200
        validate_post_comments_response(response.json(), POST_ID)


    def test_get_post_comments_by_param_id(self):
        response = get_post_comments_by_param_id(POST_ID)
        assert response.status_code == 200
        validate_post_comments_response(response.json(), POST_ID)


    def test_post_new_post_creation(self):
        response = post_new_post()
        assert response.status_code == 201
        validate_post_response(response.json())


    def test_put_update_post(self):
        response = put_post_update(POST_ID)
        assert response.status_code == 200
        validate_post_response(response.json(), POST_ID)


    def test_patch_update_post(self):
        response = patch_post_update(POST_ID)
        assert response.status_code == 200
        validate_post_response(response.json(), POST_ID)

    def test_delete_post(self):
        response = delete_post_update(POST_ID)
        assert response.status_code == 200