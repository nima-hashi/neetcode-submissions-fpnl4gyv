class UnionFind:
    def __init__(self, n):
        self.parent = list(range(n))
        self.rank = [1] * n
    
    def find(self, x):
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x] 

    def union(self, x, y):
        rootX, rootY = self.find(x), self.find(y)

        if rootX == rootY:
            return False

        if self.rank[rootX] < self.rank[rootY]:
            rootX, rootY = rootY, rootX 
        
        self.parent[rootY] = rootX

        if self.rank[rootX] == self.rank[rootY]:
            self.rank[rootX] += 1
        
        return True

class Solution:
    def accountsMerge(self, accounts: List[List[str]]) -> List[List[str]]:

        # Step 1: Connect accounts that share emails
        DSU = UnionFind(len(accounts))

        emailToUser = {}

        for i, account in enumerate(accounts):
            for email in account[1:]:
                if email in emailToUser:
                    DSU.union(i, emailToUser[email])
                else:
                    emailToUser[email] = i


        # Step 2: Group emails by their account's root
        merged = {}
        for email, user in emailToUser.items():
            root = DSU.find(user)
            if root not in merged:
                merged[root] = []
            merged[root].append(email)
        
        # Step 3: Group emails by their account's root

        res = []
        for user, emails in merged.items():
            res.append([accounts[user][0]] + sorted(emails))
        
        return res








