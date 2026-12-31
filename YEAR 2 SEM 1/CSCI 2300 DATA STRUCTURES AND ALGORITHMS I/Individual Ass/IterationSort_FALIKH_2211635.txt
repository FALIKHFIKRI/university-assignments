package dsa;
// MUHAMMAD FALIKH FIKRI BIN MOHD FAUZI //
// 2211635//


 class Node {
    int data;
    Node next;
    Node prev;

    Node(int data) {
        this.data = data;
        this.next = null;
        this.prev = null;
    }
}

 class bubbleSort {
    Node head;
    Node tail;

    public bubbleSort() {
        this.head = null;
        this.tail = null;
    }

    public void addNode(int data) {
        Node newNode = new Node(data);
        if (head == null) {
            head = tail = newNode;
        } else {
            tail.next = newNode;
            newNode.prev = tail;
            tail = newNode;
        }
    }

    public void printDLL() {
        Node current = head;
        if (current == null) {
            System.out.println("The Linked list is found to be empty, Please add some data.");
        }
        while (current != null) {
            System.out.print(current.data + " ");
            current = current.next;
        }
    }

    public void bubble() {
        if (head == null)
            return;

        boolean flag = false;
        Node ptr1, ptr2;
        
        int outerIteration = 1;

        while (!flag) {
            flag = true;
            ptr1 = head;
            ptr2 = head.next;
            
            int innerIteration = 1;

            while (ptr2 != null) {
                if (ptr1.data > ptr2.data) {
                    int temp = ptr1.data;
                    ptr1.data = ptr2.data;
                    ptr2.data = temp;
                    flag = false;
                }

                ptr1 = ptr1.next;
                ptr2 = ptr2.next;
                
                // Print each iteration //
                System.out.print("\nDoubly linked list after outer iteration " + outerIteration + " and inner iteration " + innerIteration + ": ");
                printDLL();
                innerIteration++;
            }

            outerIteration++;
        }
    }
}
 public class IterationSort {
	 public static void main(String[] args) {
    	bubbleSort dll = new bubbleSort();
        dll.addNode(5);
        dll.addNode(4);
        dll.addNode(3);
        dll.addNode(2);
        dll.addNode(1);
        System.out.println("The doubly linked list before sorting: ");
        dll.printDLL();
        dll.bubble();
        System.out.println("\nThe doubly linked list after sorting: ");
        dll.printDLL();
    }
}
