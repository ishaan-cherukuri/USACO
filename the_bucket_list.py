def buckets(used, free, option, buckets):
    if option:
        if buckets <= free:
            used += buckets
            free -= buckets
        else:
            used += (buckets - free)
            free = 0
    else:
        free += used
        used = 