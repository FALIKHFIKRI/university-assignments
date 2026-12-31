package respository;

import java.util.Scanner;
import java.util.ArrayList;


class Book {
    private String title;
    private String author;
    private double price;
    private int quantityInStock;
    
    private static final int MAX_QUANTITY_IN_STOCK = 1000;
    private static int totalNumberOfBooks = 0;
    
    public Book(String title, String author, double price, int quantityInStock) {
        this.title = title;
        this.author = author;
        this.price = price;
        this.quantityInStock = quantityInStock;
        totalNumberOfBooks++;
    }
    
    public String getTitle() {
        return title;
    }
    
    public void setTitle(String title) {
        this.title = title;
    }
    
    public String getAuthor() {
        return author;
    }
    
    public void setAuthor(String author) {
        this.author = author;
    }
    
    public double getPrice() {
        return price;
    }
    
    public void setPrice(double price) {
        this.price = price;
    }
    
    public int getQuantityInStock() {
        return quantityInStock;
    }
    
    public void setQuantityInStock(int quantityInStock) {
        this.quantityInStock = quantityInStock;
    }
    
    public static int getMaxQuantityInStock() {
        return MAX_QUANTITY_IN_STOCK;
    }
    
    public static int getTotalNumberOfBooks() {
        return totalNumberOfBooks;
    }
}

class Cart {
    private Book[] books;
    
    public Cart() {
        books = new Book[0];
    }
    
    public Book[] getBooks() {
        return books;
    }
    
    public void setBooks(Book[] books) {
        this.books = books;
    }
    
    public void addBook(Book book) {
        Book[] newBooks = new Book[books.length + 1];
        for (int i = 0; i < books.length; i++) {
            newBooks[i] = books[i];
        }
        newBooks[books.length] = book;
        books = newBooks;
    }
    
    public void removeBook(Book book) {
        int index = -1;
        for (int i = 0; i < books.length; i++) {
            if (books[i].equals(book)) {
                index = i;
                break;
            }
        }
        if (index != -1) {
            Book[] newBooks = new Book[books.length - 1];
            for (int i = 0, j = 0; i < books.length; i++) {
                if (i != index) {
                    newBooks[j++] = books[i];
                }
            }
            books = newBooks;
        }
    }
    
    public double getTotalPrice() {
        double totalPrice = 0.0;
        for (int i = 0; i < books.length; i++) {
            totalPrice += books[i].getPrice();
        }
        return totalPrice;
    }
}

class Order {
    private ArrayList<Book> books;
    private String customerName;
    private String customerAddress;
    private String paymentInfo;

    public Order(String customerName, String customerAddress, String paymentInfo) {
        books = new ArrayList<Book>();
        this.customerName = customerName;
        this.customerAddress = customerAddress;
        this.paymentInfo = paymentInfo;
    }

    public ArrayList<Book> getBooks() {
        return books;
    }

    public void setBooks(ArrayList<Book> books) {
        this.books = books;
    }

    public String getCustomerName() {
        return customerName;
    }

    public void setCustomerName(String name) {
        this.customerName = name;
    }

    public String getCustomerAddress() {
        return this.customerAddress;
    }

    public void setCustomerAddress(String address) {
        this.customerAddress = address;
    }

    public String getCustomerPaymentInfo() {
        return this.paymentInfo;
    }

    public void setCustomerPaymentInfo(String paymentInfo) {
        this.paymentInfo = paymentInfo;
    }

    public void addBookToOrder(Book book) {
        this.books.add(book);
    }

    public void removeBookFromOrder(Book book) {
        this.books.remove(book);
    }

    public double getTotalPrice() {
        double totalPrice = 0;
        for (Book book : this.books) {
            totalPrice += book.getPrice();
        }
        return totalPrice;
    }
}






public class Booksystem {
	
	public static void main(String[] args) {
        Scanner input = new Scanner(System.in);

        // Create some books
        Book book1 = new Book("The Great Gatsby", "F. Scott Fitzgerald", 9.99, 10);
        Book book2 = new Book("To Kill a Mockingbird", "Harper Lee", 8.99, 15);
        Book book3 = new Book("1984", "George Orwell", 7.99, 20);

        // Add the books to a cart
        Cart cart = new Cart();
        cart.addBook(book1);
        cart.addBook(book2);
        cart.addBook(book3);

        // Display the total price of the books in the cart
        System.out.println("Total price in cart: $" + cart.getTotalPrice());

        // Place an order for the books in the cart
        System.out.println("Enter your name: ");
        String name = input.nextLine();
        System.out.println("Enter your address: ");
        String address = input.nextLine();
        System.out.println("Enter your payment information: ");
        String paymentInfo = input.nextLine();

        Order order = new Order(name, address, paymentInfo);
        for (Book book : cart.getBooks()) {
            order.addBookToOrder(book);
        }

        // Display the total price of the books in the order
        System.out.println("Total price of order: $" + order.getTotalPrice());

        // Remove a book from the order
        order.removeBookFromOrder(book2);

        // Display the updated total price of the order
        System.out.println("Updated total price of order: $" + order.getTotalPrice());
    }

}
