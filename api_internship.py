#!/usr/bin/env python3
# """
# api_internship.py
# Small CLI to fetch JSONPlaceholder /posts and /users, cache them locally,
# list posts with filters, and show post details by ID.

# Usage examples:
#   python api_internship.py list --limit 5 --title-contains todo
#   python api_internship.py list --user-id 3
#   python api_internship.py show 10
#   python api_internship.py refresh
# """

import argparse
import json
import os
import sys
import textwrap
from typing import Dict, List, Any

import requests

CACHE_FILE = "cache.json"
BASE_URL = "https://jsonplaceholder.typicode.com"
TIMEOUT = 6  # seconds


class APIError(Exception):
    pass


def fetch_endpoint(path: str) -> Any:
    url = f"{BASE_URL}{path}"
    try:
        resp = requests.get(url, timeout=TIMEOUT)
    except requests.exceptions.Timeout:
        raise APIError(f"Request to {url} timed out after {TIMEOUT}s.")
    except requests.exceptions.RequestException as e:
        raise APIError(f"Network error when requesting {url}: {e}")

    if resp.status_code != 200:
        raise APIError(f"Unexpected status code {resp.status_code} for {url}")

    try:
        data = resp.json()
    except ValueError:
        raise APIError(f"Response from {url} is not valid JSON.")

    return data


def validate_posts(posts: List[Dict]):
    if not isinstance(posts, list):
        raise APIError("Posts response is not a list.")
    required = {"userId", "id", "title", "body"}
    for i, p in enumerate(posts):
        if not required.issubset(p.keys()):
            raise APIError(f"Post at index {i} missing required fields: {required - set(p.keys())}")


def validate_users(users: List[Dict]):
    if not isinstance(users, list):
        raise APIError("Users response is not a list.")
    required = {"id", "name", "username", "email"}
    for i, u in enumerate(users):
        if not required.issubset(u.keys()):
            raise APIError(f"User at index {i} missing required fields: {required - set(u.keys())}")


def fetch_and_cache(force: bool = False) -> Dict[str, Any]:
    # """
    # Fetch posts and users, validate, then save combined data to CACHE_FILE.
    # Returns the combined data as a dict { "posts": ..., "users": ... }
    # """
    if os.path.exists(CACHE_FILE) and not force:
        try:
            with open(CACHE_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
            # Basic sanity check
            if "posts" in data and "users" in data:
                return data
            else:
                # fallthrough to re-fetch if cache malformed
                print("Cache malformed, re-fetching...", file=sys.stderr)
        except Exception as e:
            print(f"Failed to read cache: {e}. Re-fetching...", file=sys.stderr)

    # Fetch endpoints
    posts = fetch_endpoint("/posts")
    users = fetch_endpoint("/users")

    validate_posts(posts)
    validate_users(users)

    combined = {"posts": posts, "users": users}
    try:
        with open(CACHE_FILE, "w", encoding="utf-8") as f:
            json.dump(combined, f, ensure_ascii=False, indent=2)
    except Exception as e:
        raise APIError(f"Failed to write cache file: {e}")

    return combined


def find_user(users: List[Dict], user_id: int) -> Dict:
    for u in users:
        if u.get("id") == user_id:
            return u
    return {}


def filter_posts(posts: List[Dict], users: List[Dict], user_id: int = None, title_contains: str = None) -> List[Dict]:
    res = posts
    if user_id is not None:
        res = [p for p in res if p.get("userId") == user_id]
    if title_contains:
        s = title_contains.lower()
        res = [p for p in res if s in (p.get("title") or "").lower()]
    # enrich with username
    for p in res:
        user = find_user(users, p.get("userId"))
        p["_username"] = user.get("username", "unknown")
    return res


def cmd_list(args):
    try:
        data = fetch_and_cache(force=args.refresh_cache)
    except APIError as e:
        print(f"Error fetching data: {e}", file=sys.stderr)
        sys.exit(1)

    posts = data["posts"]
    users = data["users"]

    try:
        uid = int(args.user_id) if args.user_id is not None else None
    except ValueError:
        print("user-id must be an integer", file=sys.stderr)
        sys.exit(1)

    filtered = filter_posts(posts, users, user_id=uid, title_contains=args.title_contains)
    # sort by id
    filtered.sort(key=lambda x: x.get("id", 0))

    limit = args.limit or 20
    to_show = filtered[:limit]

    if not to_show:
        print("No posts matched your filters.")
        return

    for p in to_show:
        print(f"ID: {p.get('id')}  |  userId: {p.get('userId')} ({p.get('_username')})")
        title = p.get("title", "")
        print(f"Title: {title}")
        body = textwrap.fill(p.get("body", ""), width=80)
        print(f"{body}")
        print("-" * 80)


def cmd_show(args):
    post_id = args.id
    try:
        data = fetch_and_cache()
    except APIError as e:
        print(f"Error fetching data: {e}", file=sys.stderr)
        sys.exit(1)

    posts = data["posts"]
    users = data["users"]

    try:
        pid = int(post_id)
    except ValueError:
        print("Post id must be an integer", file=sys.stderr)
        sys.exit(1)

    post = next((p for p in posts if p.get("id") == pid), None)
    if not post:
        print(f"No post found with id {pid}")
        sys.exit(1)

    user = find_user(users, post.get("userId"))

    print(json.dumps({
        "id": post.get("id"),
        "userId": post.get("userId"),
        "username": user.get("username", ""),
        "user_name": user.get("name", ""),
        "user_email": user.get("email", ""),
        "title": post.get("title"),
        "body": post.get("body")
    }, indent=2, ensure_ascii=False))


def cmd_refresh(args):
    try:
        data = fetch_and_cache(force=True)
    except APIError as e:
        print(f"Error refreshing cache: {e}", file=sys.stderr)
        sys.exit(1)
    print(f"Cache refreshed and saved to {CACHE_FILE}. Posts: {len(data['posts'])}, Users: {len(data['users'])}")


def main():
    parser = argparse.ArgumentParser(prog="api_internship.py", description="Small API integration CLI for Global Trend internship assignment")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_list = sub.add_parser("list", help="List posts with optional filters")
    p_list.add_argument("--user-id", help="Filter by userId (integer)", required=False)
    p_list.add_argument("--title-contains", help="Filter posts whose title contains this substring", required=False)
    p_list.add_argument("--limit", type=int, help="Limit number of results (default 20)", required=False)
    p_list.add_argument("--refresh-cache", action="store_true", help="Force re-fetch and refresh local cache")
    p_list.set_defaults(func=cmd_list)

    p_show = sub.add_parser("show", help="Show detailed view for a single post by id")
    p_show.add_argument("id", help="Post id to show")
    p_show.set_defaults(func=cmd_show)

    p_refresh = sub.add_parser("refresh", help="Force refresh of the cache")
    p_refresh.set_defaults(func=cmd_refresh)

    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
