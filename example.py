def queries(posts, preload=False):
    if posts < 0:
        raise ValueError("negative count")
    return 1 + (min(posts, 1) if preload else posts)


if __name__ == "__main__":
    assert queries(0, True) == 1
    assert queries(10) == 11
    assert queries(10, True) == 2
    print("All examples passed")
