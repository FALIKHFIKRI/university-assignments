package dsa;

// MUHAMMAD FALIKH FIKRI BIN MOHD FAUZI //
// 2211635

class Node {
    int data;
    Node prev, next;

    public Node(int data) {
        this.data = data;
        this.prev = this.next = null;
    }
}

class QuickSort{
	 Node head;
	    Node tail;

	    public QuickSort() {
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

	    public static Node partition(Node left, Node right) {
	        Node pivot = right;
	        Node i = left.prev;
	        for (Node ptr = left; ptr != right; ptr = ptr.next) {
	            if (ptr.data <= pivot.data) {
	                i = (i == null ? left : i.next);
	                int temp = i.data;
	                i.data = ptr.data;
	                ptr.data = temp;
	            }
	        }
	        i = (i == null ? left : i.next);
	        int temp = i.data;
	        i.data = pivot.data;
	        pivot.data = temp;
	        return i;
	    }

	    public static void QuickSort(Node left, Node right) {
	        if (right != null && left != right && left != right.next) {
	            Node p = partition(left, right);
	            System.out.println("List after iteration:");
	            printDll(left);
	            QuickSort(left, p.prev);
	            QuickSort(p.next, right);
	        }
	    }

	    public static void printDll(Node head) {
	        while (head != null) {
	            System.out.print(head.data + " ");
	            head = head.next;
	        }
	        System.out.println();
	    }
}
public class RecursionSort {
    public static void main(String args[]) {
    	QuickSort dll = new QuickSort();
        dll.addNode(5);
        dll.addNode(4);
        dll.addNode(3);
        dll.addNode(2);
        dll.addNode(1);

        System.out.println("The doubly linked list before sorting: ");
        dll.printDll(dll.head);
        System.out.println("\n");
        dll.QuickSort(dll.head, dll.tail);
        System.out.println("\nThe doubly linked list after sorting: ");
        dll.printDll(dll.head);
    }
}
