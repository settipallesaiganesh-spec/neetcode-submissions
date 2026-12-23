class Solution:
    def accountsMerge(self, accounts: List[List[str]]) -> List[List[str]]:
        parent = {}
        rank = {}

        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        def union(x, y):
            rootX = find(x)
            rootY = find(y)

            if rootX == rootY:
                return

            if rank[rootX] < rank[rootY]:
                parent[rootX] = rootY
            elif rank[rootX] > rank[rootY]:
                parent[rootY] = rootX
            else:
                parent[rootY] = rootX
                rank[rootX] += 1

        email_to_name = {}

        # Initialize emails and union shared emails
        for account in accounts:
            name = account[0]

            for email in account[1:]:
                if email not in parent:
                    parent[email] = email
                    rank[email] = 0

                email_to_name[email] = name
                union(account[1], email)

        # Group emails by their root
        groups = {}

        for email in parent:
            root = find(email)

            if root not in groups:
                groups[root] = []

            groups[root].append(email)

        # Build final merged accounts
        result = []

        for root, emails in groups.items():
            name = email_to_name[root]
            result.append([name] + sorted(emails))

        return result
        #time and space is O(N* alpha(E)+ E* logE) and O(E) respectively