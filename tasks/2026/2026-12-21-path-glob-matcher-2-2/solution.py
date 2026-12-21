def match(pattern: str, path: str) -> bool:
    if pattern == "":
        return path == ""
    p_parts = pattern.split('/')
    s_parts = path.split('/')
    return _match_parts(p_parts, s_parts)

def _match_parts(p_parts, s_parts):
    if not p_parts:
        return not s_parts
    if p_parts[0] == '**':
        if _match_parts(p_parts[1:], s_parts):
            return True
        if s_parts and _match_parts(p_parts, s_parts[1:]):
            return True
        return False
    else:
        if not s_parts:
            return False
        if not _match_segment(p_parts[0], s_parts[0]):
            return False
        return _match_parts(p_parts[1:], s_parts[1:])

def _match_segment(pattern, string):
    if not pattern:
        return not string
    if pattern[0] == '*':
        if _match_segment(pattern[1:], string):
            return True
        if string and _match_segment(pattern, string[1:]):
            return True
        return False
    elif pattern[0] == '?':
        if string and _match_segment(pattern[1:], string[1:]):
            return True
        return False
    else:
        if string and pattern[0] == string[0]:
            return _match_segment(pattern[1:], string[1:])
        return False
