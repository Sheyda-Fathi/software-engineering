def simplify_path(path):
    """return the canonical form of an absolute Unix path"""
    stack = []
    for part in path.split("/"):
        if part == "" or part == ".":
            continue
        if part == "..":
            if stack:
                stack.pop()
        else:
            stack.append(part)
    return "/" + "/".join(stack)


assert simplify_path("/home/") == "/home"
assert simplify_path("/home//foo/") == "/home/foo"
assert simplify_path("/../") == "/"
assert simplify_path("/a/./b/../../c/") == "/c"
assert simplify_path("/") == "/"
assert simplify_path("/a/../../b/../c//.//") == "/c"
print("ok")