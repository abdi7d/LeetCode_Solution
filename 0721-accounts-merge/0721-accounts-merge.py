class UnionFind:

  def __init__(self, n: int):
    self.parent = list(range(n))
    self.rank = [1] * n

  def find(self, x: int) -> int:
    if self.parent[x] != x:
      self.parent[x] = self.find(self.parent[x])
    return self.parent[x]

  def union(self, x: int, y: int) -> None:
    root_x = self.find(x)
    root_y = self.find(y)
    if root_x != root_y:
      if self.rank[root_x] < self.rank[root_y]:
        root_x, root_y = root_y, root_x
      self.parent[root_y] = root_x
      self.rank[root_x] += self.rank[root_y]


class Solution:

  def accountsMerge(self, accounts: List[List[str]]) -> List[List[str]]:
    uf = UnionFind(len(accounts))
    email_to_acc = {}

    # 1. Union accounts that share a common email
    for i, account in enumerate(accounts):
      for email in account[1:]:
        if email in email_to_acc:
          uf.union(i, email_to_acc[email])
        else:
          email_to_acc[email] = i

    # 2. Group unique emails under their root account index
    merged_emails = defaultdict(list)
    for email, acc_idx in email_to_acc.items():
      root = uf.find(acc_idx)
      merged_emails[root].append(email)

    # 3. Sort emails and prepend the owner's name
    result = []
    for root, emails in merged_emails.items():
      name = accounts[root][0]
      result.append([name] + sorted(emails))

    return result
