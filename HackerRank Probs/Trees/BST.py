class node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

def newNode():
    temp =  node(-1)
    temp.left = None
    temp.right = None

    return(temp);

""" Node is defined as
class node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None
"""

def checkBST(root):
    # I guess we can go through each node and check immediate children, then propogate prob down to the children? 
    # but also need to check that maybe the children of the children violates being smaller / bigger? 
    
    def validate(node, low = float("-inf"), high = float("inf")):
        if not node:
            return True

        # strict inequality to prevent duplicates
        if not (low < node.data < high):
            return False

        return validate(node.left, low, node.data) and validate(node.right, node.data, high)
        # moving left, keeps low bound and tightens high to node.data, and vice versa

    return validate(root)

ht = int(input())
cnt = 0
values = list(map(int, input().split(' ')))
root  = newNode()
def inorder(root, ht):
    global cnt
    global values
    if cnt == len(values):
        return
    else:
        if(ht>0):
            root.left = newNode();
            inorder(root.left, ht-1);
        root.data = values[cnt];
        cnt += 1
        if ht > 0:
            root.right = newNode();
            inorder(root.right, ht-1);
inorder(root, ht);
if(checkBST(root)):
    print("Yes")
else:
    print("No")