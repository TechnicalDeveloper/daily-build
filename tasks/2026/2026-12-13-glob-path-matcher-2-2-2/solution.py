import fnmatch

def match_glob(pattern, path):
    """Return True if path matches glob pattern."""
    if pattern == '':
        return path == ''
    if path == '':
        return pattern == '**' or pattern == ''

    pat_parts = [p for p in pattern.split('/') if p != '']
    path_parts = [p for p in path.split('/') if p != '']

    def _match(pp, tp):
        while pp < len(pat_parts):
            part = pat_parts[pp]
            if part == '**':
                # '**' can match zero or more path components
                for k in range(tp, len(path_parts) + 1):
                    if _match(pp + 1, k):
                        return True
                return False
            else:
                if tp >= len(path_parts):
                    return False
                if not fnmatch.fnmatch(path_parts[tp], part):
                    return False
                pp += 1
                tp += 1
        return tp == len(path_parts)

    return _match(0, 0)
