def ft_filter(function, iterable):
    """Renvoie un par un les éléments de iterable pour lesquels function est
    vraie. Si function est None, renvoie les éléments qui sont vrais."""
    for item in iterable:
        if function is None:
            if item:
                yield item
        elif function(item):
            yield item
