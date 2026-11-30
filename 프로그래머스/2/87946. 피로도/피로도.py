def solution(k, dungeons):
    n = len(dungeons)
    visited = [False] * n
    answer = 0
    
    def dfs(fatigue):
        best = 0
        for i in range(n):
            need, cost = dungeons[i]
            if not visited[i] and fatigue >= need:
                visited[i] = True
                best = max(best, 1 + dfs(fatigue - cost))
                visited[i] = False
        return best
    
    return dfs(k)