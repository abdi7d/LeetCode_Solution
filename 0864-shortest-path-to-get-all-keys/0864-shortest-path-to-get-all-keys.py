class Solution:
    def shortestPathAllKeys(self, grid: list[str]) -> int:
        rows, cols = len(grid), len(grid[0])
        start_r = start_c = 0
        total_keys = 0
        
        # Locate the starting point and count total keys
        for r in range(rows):
            for c in range(cols):
                cell = grid[r][c]
                if cell == '@':
                    start_r, start_c = r, c
                elif 'a' <= cell <= 'f':
                    total_keys += 1
                    
        target_mask = (1 << total_keys) - 1
        
        # Queue stores: (row, col, current_keys_mask, steps)
        queue = deque([(start_r, start_c, 0, 0)])
        visited = {(start_r, start_c, 0)}
        
        directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]
        
        while queue:
            r, c, mask, steps = queue.popleft()
            
            # If all keys are collected, return steps immediately (BFS guarantees shortest path)
            if mask == target_mask:
                return steps
                
            for dr, dc in directions:
                nr, nc = r + dr, c + dc
                
                # Check grid boundaries and walls
                if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] != '#':
                    cell = grid[nr][nc]
                    new_mask = mask
                    
                    # If it's a lock, check if we have the matching key
                    if 'A' <= cell <= 'F':
                        if not (mask & (1 << (ord(cell) - ord('A')))):
                            continue
                            
                    # If it's a key, add it to our bitmask
                    elif 'a' <= cell <= 'f':
                        new_mask |= (1 << (ord(cell) - ord('a')))
                        
                    state = (nr, nc, new_mask)
                    if state not in visited:
                        visited.add(state)
                        queue.append((nr, nc, new_mask, steps + 1))
                        
        return -1
