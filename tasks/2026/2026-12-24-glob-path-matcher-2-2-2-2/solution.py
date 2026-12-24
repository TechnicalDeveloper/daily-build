def glob_match(path: str, pattern: str) -> bool:
    # Return True if path matches the glob pattern.
    path_segments = path.split('/')
    pattern_segments = pattern.split('/')

    def match_segment(segment: str, pat: str) -> bool:
        # Match a single path segment against a pattern segment.
        if not pat:
            return not segment
        if pat[0] == '*':
            for i in range(len(segment) + 1):
                if match_segment(segment[i:], pat[1:]):
                    return True
            return False
        if pat[0] == '?':
            if segment:
                return match_segment(segment[1:], pat[1:])
            return False
        if segment and segment[0] == pat[0]:
            return match_segment(segment[1:], pat[1:])
        return False

    def match_segments(si: int, pi: int) -> bool:
        # Match path segments starting at si against pattern segments starting at pi.
        if pi == len(pattern_segments):
            return si == len(path_segments)
        if pattern_segments[pi] == '**':
            # ** matches zero or more path segments.
            if match_segments(si, pi + 1):
                return True
            if si < len(path_segments):
                return match_segments(si + 1, pi)
            return False
        if si < len(path_segments) and match_segment(path_segments[si], pattern_segments[pi]):
            return match_segments(si + 1, pi + 1)
        return False

    return match_segments(0, 0)
