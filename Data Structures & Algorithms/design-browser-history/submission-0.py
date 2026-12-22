class ListNode:
    def __init__(self,val, prev=None, next = None):
        self.val = val
        self.next = next
        self.prev = prev

class BrowserHistory:

    def __init__(self, homepage: str):
        self.cur = ListNode(homepage)
        self.head = self.cur

    def visit(self, url: str) -> None:
        node = ListNode(url,prev=self.cur)
        self.cur.next = node
        self.cur = self.cur.next      

    def back(self, step: int) -> str:
        while self.cur.prev != None and step > 0:
            step-=1
            self.cur=self.cur.prev
        return self.cur.val
        

    def forward(self, step: int) -> str:
        # self.cur = self.head
        while self.cur.next is not None and step > 0:
            step-=1
            self.cur=self.cur.next
        return self.cur.val        
        


# Your BrowserHistory object will be instantiated and called as such:
# obj = BrowserHistory(homepage)
# obj.visit(url)
# param_2 = obj.back(steps)
# param_3 = obj.forward(steps)