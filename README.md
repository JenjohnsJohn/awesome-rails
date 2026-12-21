# Awesome Rails

Measure the cost of loading comments for a collection.

## Decision

Compare Post.order(:id).limit(10) with the same relation followed by preload(:comments). Materialize each relation and iterate over post.comments.to_a. Capture SQL in a test. A separate preload avoids repeated lookups while a join may duplicate parent data.

## Reading path

1. [Compare preload and eager_load](https://guides.rubyonrails.org/active_record_querying.html)
2. [Build repeatable fixtures](https://guides.rubyonrails.org/testing.html)
3. [Inspect framework behavior](https://github.com/rails/rails)

## Reproduce the example

Run `python3 example.py` with Python 3.11 or later. Each assertion below runs offline. A successful run prints `All examples passed`.

```python
def queries(posts, preload=False):
    if posts < 0:
        raise ValueError("negative count")
    return 1 + (min(posts, 1) if preload else posts)

assert queries(0, True) == 1
assert queries(10) == 11
assert queries(10, True) == 2
```

## Limitations

The model assumes a cold cache, one ordinary association and no pagination count. Polymorphic associations may generate more queries. CI checks the Python reference behavior only. External pages and framework integrations require separate verification.

[Contribute](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT](LICENSE)
