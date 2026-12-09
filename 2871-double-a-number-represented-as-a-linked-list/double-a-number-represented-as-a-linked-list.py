
class Solution:
    def doubleIt(self, head: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode(0, head)
        prev = dummy
        current = head

        while current:
            total = current.val * 2
            if total >= 10:
                prev.val += 1
            current.val = total % 10
            prev = current
            current = current.next

        return dummy if dummy.val else head
